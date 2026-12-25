"""Build the single-folder Skill ZIP and its standalone chat attachment."""
import json
import os
import re
from contextlib import contextmanager
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills" / "jinkai-design"
OUTPUT = ROOT / "dist"
# An explicit list keeps working documents and other unreviewed files out of the ZIP.
FILES = (
    "SKILL.md",
    "agents/openai.yaml",
    "references/brand-guide.md",
    "assets/nyocor-horizontal.png",
    "assets/nyocor-stacked.png",
    "assets/nyocor-stacked.pdf",
    "assets/nyocor.thmx",
    "assets/nyocor.css",
    "assets/tokens.json",
)
CHAT = "金开设计.txt"
ZIP = f"{SKILL.name}.zip"


def chat_text(files):
    """Reuse the native instructions, guide and CSS without requiring a filesystem."""
    entry = files["SKILL.md"].decode("utf-8").replace("\r\n", "\n")
    _, header, body = entry.split("---\n", 2)
    if f"name: {SKILL.name}" not in header.splitlines():
        raise ValueError("技能名称与文件夹不一致")
    version = re.search(r'^metadata:\n(?:  .+\n)*?  version: "(\d+\.\d+\.\d+)"$', header, re.M)
    if not version:
        raise ValueError("请在 SKILL.md 的 metadata.version 中填写三段式版本号")
    short, resources = body.split("\n## 配套文件\n")
    if not short.strip() or not resources.strip() or "](" in short:
        raise ValueError("简版须能单独使用，请检查 SKILL.md")
    short = re.sub(r"^#+ ", "", short.strip(), flags=re.M).replace("**", "")

    guide = files["references/brand-guide.md"].decode("utf-8")
    guide = re.sub(r'^<img src="\.\./assets/.*$', "", guide, flags=re.M)
    guide = re.sub(r"\[([^\]]+)\]\(\.\./assets/([^)]+)\)",
                   lambda m: m[1] if m[1] == m[2] else f"{m[1]}（{m[2]}）", guide)
    if "../assets/" in guide:
        raise ValueError("文字版中仍有本地素材链接")
    css = files["assets/nyocor.css"].decode("utf-8")
    return version[1], f"""【简版】技能包 {version[1]}　可直接复制本段到「简版结束」，再写下任务。也可以将整个文件作为附件。
{short}
【简版结束】

【详细规范】
以下内容可直接查阅，无需打开链接。标志图片、矢量稿和 PowerPoint 主题需另附原件。
文中的“本包”和“随附”指完整技能包。网页示例中的文件名仅供接入时使用，CSS 变量全文见文末。
仅供获准人员在授权范围内使用。只报告实际完成的工作和检查。

{guide.strip()}

【网页样式变量 · nyocor.css】
{css.strip()}
""".encode("utf-8")


@contextmanager
def output_lock():
    """Lock the same byte across processes. Closing the handle releases it even on exit."""
    # Keep the lock file in place; removing it would let another process lock a new file.
    with (OUTPUT.parent / ".jinkai-design.lock").open("a+b") as lock:
        lock.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as error:
            raise BlockingIOError("无法取得打包锁，请等当前打包完成后重试") from error
        yield


def digest(path):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError(f"输出目标不是普通文件 {path}")
    return sha256(path.read_bytes()).hexdigest() if path.exists() else None


def restore(pending, restored):
    """Resume an interrupted rollback. Never discard a backup while recovery is blocked."""
    if pending.resolve() != pending or not pending.is_dir():
        raise ValueError(f"请核对恢复目录 {pending}")
    try:
        if any(p.name not in {"pair.json", CHAT, ZIP} or p.is_symlink() or not p.is_file()
               for p in pending.iterdir()):
            raise ValueError("恢复目录包含其他文件")
        changes = json.loads((pending / "pair.json").read_text(encoding="utf-8"))
        if not isinstance(changes, dict) or set(changes) != {CHAT, ZIP}:
            raise ValueError("恢复记录无效")
        for name in (ZIP, CHAT):
            target, backup = OUTPUT / name, pending / name
            before, after = changes[name]
            current = digest(target)
            if current == before:
                continue
            if current not in (None, after) or digest(backup) != before:
                raise ValueError(f"文件内容与本次打包不符，已保留现场 {name}")
            if before is None:
                target.unlink()
            else:
                backup.replace(target)
        if any(digest(OUTPUT / name) != changes[name][0] for name in (CHAT, ZIP)):
            raise OSError("原文件核对失败")
        pending.rename(restored)
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise RuntimeError(f"恢复受阻，备份及恢复信息保存在 {pending}，请解除占用后重试") from error


def publish(archive=None, text=None):
    """Validate the pair first, then retire both old files before installing either new file."""
    OUTPUT.mkdir(exist_ok=True)
    if OUTPUT.resolve() != OUTPUT:
        raise ValueError("输出目录超出项目范围")
    pending = OUTPUT.parent / ".jinkai-design.pending"
    with output_lock(), TemporaryDirectory(dir=OUTPUT.parent) as tmp:
        temp = Path(tmp)
        if pending.exists() or pending.is_symlink():
            restore(pending, temp / "recovered")
        if archive is None and text is None:
            archive, text = build_pair()
        (temp / ZIP).write_bytes(archive)
        (temp / CHAT).write_bytes(text)
        with ZipFile(temp / ZIP) as check:
            if check.testzip() or check.read(f"{SKILL.name}/{CHAT}") != (temp / CHAT).read_bytes():
                raise ValueError("打包校验失败，请核对 ZIP 和文字版")

        changes = {}
        for name in (CHAT, ZIP):
            target = OUTPUT / name
            changes[name] = (digest(target), digest(temp / name))
            if target.exists() and (target.stat().st_mode & 0o222) == 0:
                raise PermissionError(f"输出文件只读 {target}")

        # Keep the recovery plan and old files outside the disposable staging directory.
        plan = temp / "plan"
        plan.mkdir()
        (plan / "pair.json").write_text(json.dumps(changes), encoding="utf-8")
        plan.rename(pending)
        try:
            for name, (before, _) in changes.items():
                if before is not None:
                    (OUTPUT / name).replace(pending / name)
            for name in (ZIP, CHAT):
                (temp / name).replace(OUTPUT / name)
            if any(digest(OUTPUT / name) != after for name, (_, after) in changes.items()):
                raise OSError("成品内容核对失败")
            pending.rename(temp / "committed")
        except BaseException:
            if pending.exists():
                restore(pending, temp / "rolled-back")
            raise


def build_pair():
    files = {}
    for name in FILES:
        path = SKILL / name
        if not path.resolve(strict=True).is_relative_to(SKILL) or not path.stat().st_size:
            raise ValueError(f"文件无效或超出技能目录 {name}")
        files[name] = path.read_bytes()

    version, files[CHAT] = chat_text(files)
    intro, _ = (ROOT / "README.md").read_text(encoding="utf-8").split("\n## 文件和版本\n")
    intro = re.sub(r"技能包 \d+\.\d+\.\d+", f"技能包 {version}", intro, count=1)
    intro = re.sub(r"^(?:#+ |> )", "", intro, flags=re.M).replace("**", "").replace("`", "")
    files["先读我.txt"] = (intro.strip() + "\n").encode("utf-8")

    archive = BytesIO()
    with ZipFile(archive, "w") as package:
        for name, data in files.items():
            info = ZipInfo(f"{SKILL.name}/{name}")
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            package.writestr(info, data, compress_type=ZIP_DEFLATED)
    return archive.getvalue(), files[CHAT]


def main():
    publish()


if __name__ == "__main__":
    main()

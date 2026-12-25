"""Offline regression tests for the two files shared with coworkers."""
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import package_skill as pkg


class PackageTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        shutil.copy2(pkg.ROOT / "README.md", root)
        shutil.copy2(pkg.__file__, root / "package_skill.py")
        skill = shutil.copytree(pkg.SKILL, root / "skills" / "jinkai-design")
        paths = patch.multiple(pkg, ROOT=root, SKILL=skill, OUTPUT=root / "dist")
        paths.start()
        self.addCleanup(paths.stop)
        self.zip = pkg.OUTPUT / pkg.ZIP
        self.text = pkg.OUTPUT / pkg.CHAT
        self.pending = root / ".jinkai-design.pending"

    def snapshot(self):
        return {p.name: p.read_bytes() for p in pkg.OUTPUT.iterdir()}

    def change_source(self):
        with (pkg.SKILL / "assets/nyocor.css").open("a", encoding="utf-8") as css:
            css.write("\n/* test change */\n")

    def test_standalone_copy_and_version(self):
        entry = pkg.SKILL / "SKILL.md"
        content = re.sub(r'(?m)^  version: ".*"$', '  version: "8.7.6"', entry.read_text(encoding="utf-8"))
        entry.write_text(content, encoding="utf-8")
        (pkg.SKILL / "unrelated.pdf").write_bytes(b"exclude me")
        pkg.main()
        with ZipFile(self.zip) as z:
            self.assertEqual(z.read("jinkai-design/金开设计.txt"), self.text.read_bytes())
            self.assertIn("技能包 8.7.6", z.read("jinkai-design/先读我.txt").decode("utf-8"))
            self.assertEqual([p for p in z.namelist() if p.endswith("/SKILL.md")], ["jinkai-design/SKILL.md"])
            self.assertNotIn("jinkai-design/unrelated.pdf", z.namelist())
        short = self.text.read_text(encoding="utf-8").split("【简版结束】")[0]
        self.assertIn("8.7.6", short.splitlines()[0])
        self.assertIn("不向真实设备发指令", short)
        self.assertNotIn("](", short)

    def test_read_only_output_and_retry(self):
        pkg.main()
        for target in (self.text, self.zip):
            with self.subTest(target=target.name):
                before = self.snapshot()
                self.change_source()
                mode = target.stat().st_mode
                target.chmod(stat.S_IREAD)
                try:
                    with self.assertRaises(PermissionError):
                        pkg.main()
                    self.assertEqual(before, self.snapshot())
                finally:
                    target.chmod(mode)
                pkg.main()
                self.assertNotEqual(self.zip.read_bytes(), before[pkg.ZIP])
                self.assertNotEqual(self.text.read_bytes(), before[pkg.CHAT])

    def test_second_replace_fails_on_first_build_and_upgrade(self):
        replace = Path.replace

        def block_text(src, dest):
            if dest == self.text and src.parent != self.pending:
                self.assertTrue(self.zip.exists())
                self.assertNotEqual(before.get(pkg.ZIP), self.zip.read_bytes())
                raise PermissionError("simulated occupied file")
            return replace(src, dest)

        pkg.OUTPUT.mkdir()
        for case in ("first", "upgrade"):
            with self.subTest(case=case):
                before = self.snapshot()
                self.change_source()
                with patch.object(Path, "replace", block_text), self.assertRaises(PermissionError):
                    pkg.main()
                self.assertEqual(before, self.snapshot())
                pkg.main()
                with ZipFile(self.zip) as z:
                    self.assertEqual(z.read("jinkai-design/金开设计.txt"), self.text.read_bytes())

    def test_blocked_restore_retains_originals_and_retries(self):
        pkg.main()
        before = self.snapshot()
        self.change_source()
        replace = Path.replace

        def block_new_text_and_old_zip(src, dest):
            if dest == self.text or (dest == self.zip and src.parent == self.pending):
                raise PermissionError("simulated double lock")
            return replace(src, dest)

        with patch.object(Path, "replace", block_new_text_and_old_zip):
            with self.assertRaisesRegex(RuntimeError, "恢复受阻"):
                pkg.main()
        for name, data in before.items():
            self.assertEqual((self.pending / name).read_bytes(), data)
        self.assertTrue((self.pending / "pair.json").is_file())
        # Recover before reading inputs, even if the new build has a missing asset.
        with patch.object(pkg, "build_pair", side_effect=FileNotFoundError("missing asset")):
            with self.assertRaises(FileNotFoundError):
                pkg.main()
        self.assertFalse(self.pending.exists())
        self.assertEqual(before, self.snapshot())
        pkg.main()
        self.assertNotEqual(before[pkg.CHAT], self.text.read_bytes())

    def test_competing_process_cannot_interleave(self):
        pkg.main()
        replace = Path.replace
        attempts = []

        def launch_during_update(src, dest):
            result = replace(src, dest)
            if dest == self.zip:
                self.change_source()
                attempts.append(subprocess.run(
                    [sys.executable, "-I", "-S", "-B", str(pkg.ROOT / "package_skill.py")],
                    capture_output=True, timeout=15))
            return result

        with patch.object(Path, "replace", launch_during_update):
            pkg.main()
        self.assertEqual(len(attempts), 1)
        self.assertNotEqual(attempts[0].returncode, 0)
        self.assertIn(b"BlockingIOError", attempts[0].stderr)
        first = self.text.read_bytes()
        with ZipFile(self.zip) as z:
            self.assertEqual(z.read("jinkai-design/金开设计.txt"), first)
        pkg.main()
        self.assertNotEqual(self.text.read_bytes(), first)
        with ZipFile(self.zip) as z:
            self.assertEqual(z.read("jinkai-design/金开设计.txt"), self.text.read_bytes())

    def test_mismatched_pair_is_rejected(self):
        pkg.main()
        before = self.snapshot()
        with self.assertRaises(ValueError):
            pkg.publish(before[pkg.ZIP], b"different text")
        self.assertEqual(before, self.snapshot())

# 金开新能设计风格 · jinkai-design

**技能包 1.2.0 · 设计规范 1.2**　只需分享 `jinkai-design.zip`。同事无需 GitHub 账号、命令行或指定模型。请只在获准的工具和工作空间内使用。

## 拿到文件后怎么用

- **能读压缩包**　将 ZIP 和任务一起发给助手。可以直接说「请读压缩包里 jinkai-design/SKILL.md 和相关素材，按金开风格完成这次任务」。
- **能读附件**　发 `金开设计.txt` 和任务。这个文件也在 ZIP 里，解压就能找到。
- **只能聊天**　复制 `金开设计.txt` 开头到「简版结束」，再写下任务。开始新会话时，重新提供文字或附件。
- **经常使用**　在技能管理页导入原始 `jinkai-design.zip` 并启用。只接受文件夹时，选择解压后直接含有 `SKILL.md` 的 `jinkai-design` 文件夹。只接受单个 `SKILL.md` 时，上传它即可使用核心规则。

需要标志或 PowerPoint 主题时，从 `assets` 按需另附助手读不到的文件。横标用 `nyocor-horizontal.png`，窄版用 `nyocor-stacked.png`，主题用 `nyocor.thmx`。无法插入原件时先留位并说明。对外使用须核实品牌授权，印刷时另核正式完稿。

例如，提供规则和月报后，可以直接说

> 请按金开新能设计规范（jinkai-design），把我提供的月报整理成一页领导汇报。保留原数据、单位和指定母版，突出结论和关键数字。

## 常用助手

- **WorkBuddy**　打开「技能 → 添加技能 → 上传技能」，选择原始 ZIP，在本次任务使用的工作空间确认已启用。
- **千问工作 / 千问办公（QwenWork）**
  - 国内桌面版建议先解压，把完整的 `jinkai-design` 文件夹复制到 `~/.qwenworkcn/skills/`。也可通过「扩展 → 技能 → 安装技能」导入 `SKILL.md` 和辅助文件。如果选择器无法保留子目录，请用文件夹复制方式。
  - 企业托管智能体请由有权限的人员在目标工作空间的「技能库 → 上传技能」选择原始 ZIP，再进入目标 Agent 的编辑页，在「技能 → 添加技能」中选中 `jinkai-design` 并保存。
- **Claude 网页版或桌面版**　先确认账号允许使用技能、代码执行和文件创建。按侧栏显示的名称选择下列入口，上传原始 ZIP，再在技能列表中确认已启用 `jinkai-design`。
  - 侧栏显示 Plugins 时，走「Plugins → Add → Upload plugin」。
  - 侧栏显示 Customize 时，走「Customize → Skills → + → Create skill → Upload a skill」。
- **Claude Code**　将完整文件夹放到项目的 `.claude/skills/` 或个人的 `~/.claude/skills/`。
- **Antigravity**
  - 桌面应用、命令行和 IDE 将完整文件夹放到项目的 `.agents/skills/` 或个人的 `~/.gemini/config/skills/`。
  - 使用云端个人技能时，先解压 ZIP。在获准的账号中打开「Plugins → Skills → + Add Skill」。如果界面显示「Customizations → Skills」，从那里添加技能。上传直接包含 `SKILL.md` 的整个 `jinkai-design` 文件夹。当前包共 11 个文件，解压后小于 1 MiB。
  - 在网页端或移动端用同一账号进入云端会话，输入 `/` 并选择 `jinkai-design`。云端也会载入已连接仓库中的 `.agents/skills/`。使用远程控制会话时，请在配对电脑上安装。
- **Codex**　将完整文件夹放到项目的 `.agents/skills/` 或个人的 `~/.agents/skills/`。
- **其他助手**　支持 Agent Skills 时按产品说明导入。只能读工作目录时，将文件夹放入获准目录，告诉助手「请读取 jinkai-design/SKILL.md 及相关附件，按金开风格完成本次任务」。没有技能入口时用文字版。

`~` 代表个人用户目录，Windows 资源管理器中可用 `%USERPROFILE%`。复制后应看到 `技能目录/jinkai-design/SKILL.md`。同一助手能同时看到项目版和个人版时，只保留一份。手工升级前将旧文件夹移到技能目录外备份，回退时再换回。1.2 增补了前端间距、工作区布局和窄屏验收。沿用原有品牌色、标志、办公主题和界面模式。

## 试一下

新开会话，选中技能或附上文字版，发送下面这句话。

> 请按金开设计规范，只回答个人工作台、生产监控、设备台账分别选什么模式，以及浅色界面小白字按钮的底色。不要改文件。

预期依次为 **B+ 轻玻璃、B 标准、B 紧凑**，按钮底色为 **#006E98**。答对表示这组规则可用。需要核实安装来源时，另在技能列表或文件目录检查实际载入的版本。未提供文件或规则的普通聊天不会自动获得这套规范。

也可以用下面的问题核对新版布局规则。

> 生产监控页有四项指标。窗口宽 1440 px，常驻导航占 240 px。再打开一个占宽 240 px 的工具栏，前后各排几列，模式会变吗？

工作区从 1200 px 变成 960 px，四项指标由一行四项变成两行、每行两项，继续用 B 标准。工具栏若只悬浮在内容之上，工作区宽度不变。

## 文件和版本

- 本仓库为私有仓库。经授权取得的成品 `jinkai-design.zip` 顶层只有一个 `jinkai-design` 文件夹。GitHub 的源码压缩包和[旧版 1.1 安装包](https://github.com/JerryOu10124/jinkai-design/releases/tag/v1.1)包含额外目录，不能当作该上传包。已有源码时请用 `skills/jinkai-design` 目录。
- 技能包版本见 [SKILL.md](skills/jinkai-design/SKILL.md) 的 `metadata.version`。设计规范版本见 [tokens.json](skills/jinkai-design/assets/tokens.json) 的 `version`。升级不会改写既有项目或已复制的文件。
- `agents/openai.yaml` 仅供相应客户端展示，核心规则由 `SKILL.md` 提供。是否支持自动触发、编辑文件、渲染预览，取决于助手和当前权限。助手不能读附件时，把简版粘贴到对话中。

### 安装参考

[Agent Skills 规范](https://agentskills.io/specification) · [WorkBuddy](https://wb.tencentbuddy.com/docs/workbuddy/From-Beginner-to-Expert-Guide/FAQ) · [千问办公](https://help.aliyun.com/zh/qwenwork/skills-3) · [千问托管智能体](https://help.aliyun.com/zh/qwenwork/cn-enterprise-managed-agent) · [千问技能包结构](https://docs.open.qwenwork.cn/zh/capabilities/skills) · [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Claude Code](https://code.claude.com/docs/en/skills) · [Antigravity](https://antigravity.google/docs/skills/) · [Antigravity 云端个人技能](https://antigravity.google/docs/remote-agents/#rules-and-skills) · [Codex](https://learn.chatgpt.com/docs/build-skills)

### 可选命令行安装

以下示例从仓库根目录安装到当前用户的 Claude Code。安装到 Codex 或 Antigravity 时，把 `claude-code` 换成 `codex` 或 `antigravity`。仅此方式需要 npm、Node.js 22.20.0 及以上和 [skills CLI](https://github.com/vercel-labs/skills)。可先用 `node --version` 检查环境。安装前核对目标和现有同名技能的备份。

```sh
npx --yes skills@1.12.2 add ./skills/jinkai-design -g -a claude-code --copy -y --no-telemetry
```

解压成品包后，在含 `jinkai-design` 文件夹的上一级运行时，将路径换成 `./jinkai-design`。Codex 仍支持用 `$jinkai-design` 显式指定，其余工具可从各自的技能列表选择。

### 维护者打包

在仓库根目录用 Python 3.10 或更高版本运行 `python package_skill.py`。脚本从同一份技能、指南和 CSS 生成 `dist/jinkai-design.zip` 和 `dist/金开设计.txt`，无需第三方依赖。只分发获准的成品，不要将整个仓库打包。更新前先保留需要的旧版产物。

同一目录一次只允许一个打包进程写入。若目标只读、被占用或另一次打包尚未结束，请等文件恢复可写，再运行原命令。若提示恢复受阻，请保留仓库里的 `.jinkai-design.pending` 目录。关闭占用程序后重试，脚本会先恢复上次的文件并核对内容。只在命令成功后分发 `dist` 里的两个文件。运行 `python -B -m unittest test_package_skill` 可在临时目录验证打包、错误恢复和重试。

## 使用示例

直接描述页面用途即可。无需先记模式名称。

> 按照金开的设计风格，做一个有个人工作台、生产监控和批量告警处置的系统。保留现场告警颜色、权限和确认步骤。

| 页面任务 | 自动选择 | 主要表现 |
| --- | --- | --- |
| 监控、值班、经营分析或用途未明确的业务页 | B 标准 | 关键数、趋势、异常和更新时间清楚可见 |
| 门户、领导摘要、移动概览、只读详情 | B+ 轻玻璃 | 导航、控件和浮层少量透光，数据区用实底 |
| 设备台账、批量录入、审批、告警处置 | B 紧凑 | 便于逐行比对，保留操作目标和确认步骤 |
| 展厅迎宾、纯参观展示 | C+ 展示 | 轻量展示，仅明确指定 C Pro 或要求强化折射时使用动态光效 |

值班与参观共用的屏幕仍以值班任务为先。领导用手机处理告警时也按处置任务选型。用户可直接指定某一页的模式，已批准的业务规则和正式模板仍需保留。

| 任务 | 可以直接复制的提示词 |
| --- | --- |
| 指定模式 | 按金开风格做领导驾驶舱，首页用 B+，下钻分析用 B。数字和图表区保持实底。 |
| 改造旧系统 | 只按金开风格优化页面外观，保留查询按钮、跳转方式、数据和全部操作流程。 |
| 交互验收 | 按金开准则检查筛选后查看详情再返回的流程，核对滚动位置、键盘焦点、断网提示和恢复结果。 |
| 汇报与办公 | 用金开风格整理经营月报。保留指定母版、公式、数据和原单位，突出关键结论。 |

### 已有网页如何接入

如果项目已使用 `nyocor.css`，先比对本地定制，再引入所需的新变量。在页面根节点同时设置 `data-nyocor` 与 `data-ny-mode`。取值为 `B`、`B+`、`compact`、`C+` 或 `C Pro`。助手在设计时判断任务，CSS 通过属性应用参数。

```html
<main data-nyocor data-ny-mode="B" data-scheme="dark">
  <aside data-nyocor data-ny-mode="B+" data-scheme="dark" data-ny-solid>
    <div class="ny-toolbar">场站详情</div>
    <div class="ny-readout">实时功率</div>
  </aside>
</main>
```

上例是深色监控页里的只读侧栏。嵌套组件单独声明 `data-nyocor` 时，同步设置明暗主题与实底偏好。背景复杂时加 `data-ny-solid`。例如浅色控件以 70% 白色叠在品牌深蓝上，交互蓝小字对比度约为 3.14∶1，低于 4.5∶1，需改用实底并复测。

按[界面模式与交互验收](skills/jinkai-design/references/brand-guide.md#按页面任务选择界面模式)中的 CSS 示例把变量接入实际组件，核对明暗、窄屏、减少动效和减少透明度。

1.2 的[前端布局与间距](skills/jinkai-design/references/brand-guide.md#前端布局与间距)给出排栏表、业务示例和可复制的 HTML 与 CSS。工作区设置 `container: ny-work / inline-size`，在带 `data-ny-grid` 的直接子层读取布局变量。未接入示例的旧页面保持原布局。使用其他组件库时，可按 `ui.layout` 对照现有栅格。

## 包内内容

- [技能说明](skills/jinkai-design/SKILL.md)与[品牌应用指南](skills/jinkai-design/references/brand-guide.md)包含标志净空、配色、字号、图表、排版与交付检查。
- [横式一 PNG](skills/jinkai-design/assets/nyocor-horizontal.png)、[横式二 PNG](skills/jinkai-design/assets/nyocor-stacked.png)和[横式二矢量 PDF](skills/jinkai-design/assets/nyocor-stacked.pdf)保留两种完整彩色组合。
- [PowerPoint 主题](skills/jinkai-design/assets/nyocor.thmx)包含 11 种原生版式和 1 种 16∶9 品牌图文页。已有指定母版时沿用原版。4∶3 避免套用品牌图文页，以免压扁标志。
- [CSS 变量](skills/jinkai-design/assets/nyocor.css)与[设计参数 JSON](skills/jinkai-design/assets/tokens.json)提供明暗配色、字体、尺寸与可复用参数。

## 使用范围

这份技能整理自金开新能项目设计标准 1.2，供项目应用参考。标志来自品牌宣传物料。未附公司原始手册、照片、字体文件、业务样稿或经营数据。印刷前请核对正式完稿和实物打样。

仓库和安装包仅供获准人员按授权范围使用。取得仓库访问权限不代表获得金开新能商标、标志或品牌背书的使用授权。对外使用相关素材前，请确认适用的品牌规范与授权范围。

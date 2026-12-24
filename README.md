# 金开新能设计风格 · jinkai-design

**1.1 版 · 私有仓库**　让 Codex 按金开新能的品牌规范制作汇报、文档和数字产品。在同一套系统里，助手会根据每一页要完成的工作选择设计模式。

[升级到 1.1](#升级到-11) · [首次安装](#首次安装) · [离线安装](#离线安装) · [使用示例](#使用示例) · [品牌应用指南](skills/jinkai-design/references/brand-guide.md)

## 访问权限

请登录已获得本仓库读取权限的 GitHub 账号，再打开 [v1.1 发布页](https://github.com/JerryOu10124/jinkai-design/releases/tag/v1.1)。如果显示 404，请核对当前账号和仓库访问权限。无需把账号凭据写入安装命令或提示词。

首次安装和从 1.0 升级使用同一个安装包。请在发布页的 Assets 中选择 `jinkai-design-v1.1.zip`。如果已经安装了 1.1，本次仅更新说明，无需重新安装。

## 升级到 1.1

**已经安装 1.0 的用户**，如果改过本机的技能文件，请先把 `~/.agents/skills/jinkai-design` 复制到技能目录以外备份。升级会替换该技能的本地文件。不要把备份留在 `skills` 目录中，以免助手发现两份同名技能。

1. 登录 GitHub，下载 [jinkai-design-v1.1.zip](https://github.com/JerryOu10124/jinkai-design/releases/download/v1.1/jinkai-design-v1.1.zip) 并解压。进入同时包含 `README.md` 和 `skills` 文件夹的目录。
2. 在这个目录打开终端，执行以下命令。它只更新当前用户的 Codex 金开技能。需要 npm 和 Node.js 22.20.0 或更高版本。不能访问 npm 时请用[离线安装](#离线安装)。

```sh
npx --yes skills@1.12.2 add ./skills/jinkai-design -g -a codex -y --no-telemetry
```

3. [确认安装结果](#确认安装结果)，再新开 Codex 会话。`1.12.2` 是安装工具版本，金开技能版本为 `1.1`。

### 这次升级带来什么

- 1.0 的标志、色值、字体、办公模板及原有 CSS 变量保持不变。新增 B、B+ 等界面模式，支持按页面任务自动选择和手动指定。
- 将 Apple 人机界面指南中的布局、反馈、动效和可访问性原则落实到场站详情、筛选返回、断流恢复等操作中。具体色值、尺寸与模式由金开项目定义。
- 增加轻玻璃控件、实底回退和减少动效的样式变量。升级只影响后续调用，既有项目不会被自动重写。之前复制到项目内的 CSS 和 JSON 需要在项目中单独比对、按需更新。

## 首次安装

按[升级到 1.1](#升级到-11)的三个步骤操作，首次安装无需备份。安装一次后，当前用户各个 Codex 项目均可使用。可用 `node --version` 和 `npm --version` 确认环境。

如果已通过授权的 Git 客户端把仓库克隆到本机，也可以在对应版本的仓库根目录运行同一条命令。安装工具为 [Vercel Labs 的 skills CLI](https://github.com/vercel-labs/skills)。

## 离线安装

适用于换机、不能连接 GitHub 的电脑或需要固定版本的项目。先在可联网的电脑登录有权限的 GitHub 账号，下载 [jinkai-design-v1.1.zip](https://github.com/JerryOu10124/jinkai-design/releases/download/v1.1/jinkai-design-v1.1.zip)，按授权范围把压缩包带到目标电脑。以下步骤不需要 Node.js。

1. 解压后，进入含有本说明文件的仓库根目录，找到 `skills/jinkai-design`。确认文件夹内直接包含 `SKILL.md`、`agents`、`assets` 和 `references`。
2. 打开用户技能目录。Windows 在资源管理器地址栏输入 `%USERPROFILE%\.agents\skills`，macOS 或 Linux 使用 `~/.agents/skills`。没有该目录时先创建。
3. 若已有同名技能，先将旧文件夹完整移到技能目录之外留作备份。把第 1 步中的 `jinkai-design` 文件夹复制到用户技能目录。确认路径为 `~/.agents/skills/jinkai-design/SKILL.md`，中间没有多套一层仓库目录。
4. 按下面的步骤检查版本。需要回退时，把新文件夹移出技能目录，放回原备份，再开新会话。

## 确认安装结果

Windows PowerShell 可直接读取安装版本。

```powershell
(Get-Content -LiteralPath "$HOME\.agents\skills\jinkai-design\assets\tokens.json" -Raw -Encoding UTF8 | ConvertFrom-Json).version
```

固定安装本版时应显示 `1.1`。其他系统也可直接打开上述 `tokens.json`，查看顶层 `version` 字段。

**新开一个 Codex 会话**，输入下面这句话即可检查模式选择，不需要修改项目文件。

> $jinkai-design 请只说明个人工作台、生产监控、设备台账分别采用什么设计模式，暂不改文件。

预期依次得到 **B+ 轻玻璃、B 标准、B 紧凑**。如果仍然读到旧版，检查项目内是否还有同名技能，并核对实际读取的 `SKILL.md` 路径。若自然语言没有触发，可在提示词开头加上 `$jinkai-design`。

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

## 包内内容

- [技能说明](skills/jinkai-design/SKILL.md)与[品牌应用指南](skills/jinkai-design/references/brand-guide.md)包含标志净空、配色、字号、图表、排版与交付检查。
- [横式一 PNG](skills/jinkai-design/assets/nyocor-horizontal.png)、[横式二 PNG](skills/jinkai-design/assets/nyocor-stacked.png)和[横式二矢量 PDF](skills/jinkai-design/assets/nyocor-stacked.pdf)保留两种完整彩色组合。
- [PowerPoint 主题](skills/jinkai-design/assets/nyocor.thmx)包含 11 种原生版式和 1 种 16∶9 品牌图文页。已有指定母版时沿用原版。4∶3 避免套用品牌图文页，以免压扁标志。
- [CSS 变量](skills/jinkai-design/assets/nyocor.css)与[设计参数 JSON](skills/jinkai-design/assets/tokens.json)提供明暗配色、字体、尺寸与可复用参数。

## 使用范围

这份技能整理自金开新能项目设计标准 1.1，供项目应用参考。标志来自品牌宣传物料。未附公司原始手册、照片、字体文件、业务样稿或经营数据。印刷前请核对正式完稿和实物打样。

仓库和安装包仅供获准人员按授权范围使用。取得仓库访问权限不代表获得金开新能商标、标志或品牌背书的使用授权。对外使用相关素材前，请确认适用的品牌规范与授权范围。

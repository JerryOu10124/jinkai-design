# 金开新能设计风格 · jinkai-design

在新项目里说「按照金开的设计风格来」，让支持 Agent Skills 的助手按同一套标准处理标志、配色、字体和版式。适合汇报、办公文件、门户、业务系统、集控大屏与宣传物料。

## 安装到 Codex

请先运行 `node --version`。下方命令使用的 `skills@1.12.2` 要求 **Node.js 22.20.0 或更高版本**。请确认已安装 npm 和 Git，并能访问 npm 和 GitHub。

在终端执行这一行，安装到当前用户，所有项目共用。

```sh
npx --yes skills@1.12.2 add JerryOu10124/jinkai-design -g -a codex -y --no-telemetry
```

开一个新会话，直接说出任务。例如「按照金开的设计风格来，调整这个系统的顶栏和数据表，保留现有告警颜色和全部交互。」如果助手没有自动选中，可在 Codex 中输入 `$jinkai-design` 明确调用。

使用其他支持的助手时，运行 `npx skills add JerryOu10124/jinkai-design`，按提示选择助手和安装范围。安装工具为 [Vercel Labs 的 skills CLI](https://github.com/vercel-labs/skills)。本仓库只提供 Skill 和配套素材，无需单独注册或登录本仓库。

## 可以这样用

| 任务 | 可直接说的话 |
| --- | --- |
| 汇报 | 用金开风格整理这页经营分析。保留当前母版和数字，让本期结论更醒目。 |
| 系统 | 按金开新能 VI 做浅色和深色两种顶栏。检查手机上 Logo 的净空和按钮可读性。 |
| 办公 | 按金开的设计风格调整汇总表，保留公式、打印区域与小数位。 |
| 检查 | 对照金开规范检查这个封面，逐项列出必须修正的地方和建议。 |

## 包内内容

- [技能说明](skills/jinkai-design/SKILL.md)与[品牌应用指南](skills/jinkai-design/references/brand-guide.md)包含标志净空、配色、字号、图表、排版与交付检查。
- [横式一 PNG](skills/jinkai-design/assets/nyocor-horizontal.png)、[横式二 PNG](skills/jinkai-design/assets/nyocor-stacked.png)和[横式二矢量 PDF](skills/jinkai-design/assets/nyocor-stacked.pdf)保留两种完整彩色组合。
- [PowerPoint 主题](skills/jinkai-design/assets/nyocor.thmx)包含 11 种原生版式和 1 种 16∶9 品牌图文页。已有指定母版时沿用原版。4∶3 避免套用品牌图文页，以免压扁标志。
- [CSS 变量](skills/jinkai-design/assets/nyocor.css)与[设计参数 JSON](skills/jinkai-design/assets/tokens.json)提供明暗配色、字体、尺寸与可复用参数。

## 使用范围

这份技能整理自金开新能项目设计标准 1.0 修订 1，供项目应用参考。标志来自品牌宣传物料。未附公司原始手册、照片、字体文件、业务样稿或经营数据。印刷前请核对正式完稿和实物打样。

任何人都可以下载安装。公开下载不代表获得金开新能商标、标志或品牌背书的使用授权。对外使用相关素材前，请确认适用的品牌规范与授权范围。

---
version: alpha
name: Blue-White Design
description: Dual-theme (Deep & Light) blue-and-white visual design system for executive reports, long-form proposals, single-file HTML deliverables, and editable PPTX slides.
---

# Blue-White Design System (v3.4)

## Overview

本设计系统服务于同一技能内的两套独立蓝白视觉体系：**深蓝白（Deep）** 与 **浅蓝白（Light）**，严禁跨套混搭首屏、字色、结论块或收尾区：

- **深蓝白 / Deep（重点汇报展示型）**：建立「首尾深蓝、中间白浮」的秩序感——以深海蓝渐变首屏配反白结论卡强力定调，以白浮卡片与精细表格展开正文，以深蓝行动区收尾，适合成果总览、高管重点汇报与竞品结论展示。
- **浅蓝白 / Light（长文方案与一页纸阅读型）**：建立「浅蓝开场、白浮长文、浅蓝收尾」的克制阅读感——以清晨天蓝至纯白首屏配墨蓝标题，承接单层磨砂导航边界，展开无装饰条的缎面白浮卡片与连续渐变对照列，收于浅蓝柔和底盘，适合技术方案、一页纸架构图与既有 PPT 局部美化。

> 规范工程补充与完整中文细则见 `@references/design-spec.md`；PPTX 工程规范与既有母版保护指南见 `@references/pptx-guide.md`。

## Colors

色彩以「墨蓝 ink 替代纯黑、蓝色系阴影替代灰黑影、高对比语义标签成对出现」为核心原则：

- **Primary Accent (`{colors.primary}` / `#1D6EF5`)**：结构强调线、图形箭头、图标与活跃描边，不直接用作浅蓝底小字。
- **Interactive Link (`{colors.link}` / `#1554B0`)**：按钮、链接与浅蓝底标签文字，确保在纯白与 `#E8F1FF` 浅底上均满足 WCAG AA（≥ 4.5:1）。
- **Ink & Muted (`{colors.ink}` / `#0F2A52`、`{colors.muted}` / `#3B5B8F`)**：全系正文与次级说明色；在浅天蓝渐变顶区（`{colors.light-column-sky}`）上次级说明加深至 `{colors.light-sky-sub}`（`#1E447A`）。禁止使用低对比 `#7D90AD` 小字。
- **Deep / Light 命名隔离**：`deep-*` 前缀令牌仅用于深蓝白套装（含深墨蓝保护遮罩 `deep-strong-scrim` 防止白字落入亮蓝端）；`light-*` 前缀令牌仅用于浅蓝白套装（含多列对照连续渐变与三方角色底色）。

```yaml
colors:
  primary: "#1D6EF5"
  ink: "#0F2A52"
  muted: "#3B5B8F"
  link: "#1554B0"
  surface: "#FFFFFF"
  tint: "#E8F1FF"
  tint-pressed: "#C6DCFA"
  line: "#DBE7F7"
  success: "#146A45"
  success-bg: "#E6F7EE"
  warning: "#895B11"
  warning-bg: "#FFF3E0"
  danger: "#B42335"
  danger-bg: "#FFECEC"
  finance-up: "#C82834"
  finance-up-bg: "#FFF1F1"
  finance-red: "#E64545"
  finance-green: "#1FA663"
  deep-hero-start: "#0B3EA8"
  deep-hero-end: "#4F9CFF"
  deep-on-strong: "#FFFFFF"
  deep-ink-pressed: "#082247"
  deep-strong-scrim: "rgba(15, 42, 82, 0.50)"
  deep-glass-fill: "rgba(255, 255, 255, 0.72)"
  deep-glass-stroke: "rgba(255, 255, 255, 0.70)"
  light-page-edge: "#EEF4FD"
  light-page-mid: "#F7FAFD"
  light-hero-start: "#DEEDFF"
  light-hero-mid: "#F0F7FF"
  light-card-end: "#F3F8FF"
  light-closing-start: "#E1EEFF"
  light-closing-line: "#BBD6FB"
  light-column-sky: "#A8CCFF"
  light-column-sky-alt: "#9EC6FF"
  light-sky-sub: "#1E447A"
  light-champagne-surface: "#FFEFD6"
  light-slate-surface: "#ECEFF6"
  light-glass-fill: "rgba(255, 255, 255, 0.55)"
  light-glass-stroke-soft: "rgba(15, 42, 82, 0.12)"
```

## Typography

字体栈统一采用系统无衬线中文栈（`-apple-system, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif`）；PPTX 交付时每个 text run 显式声明 `<a:ea>` 与 `<a:latin>` 均为 `Microsoft YaHei`。字阶成组引用，禁止临时拼凑字号与行高：

- **首屏标题**：在 `760px` 以下至桌面宽屏间连续插值（`clamp(26px, 3.15vw, 34px)`，对应 `{typography.hero-sm}` `26px` 与 `{typography.hero-lg}` `34px`），行高 `1.29`，唯一允许 `1px` 字距。
- **正文区分**：Deep 采用紧凑 `14px / 24px`（`{typography.body-deep}`），Light 采用舒展 `15px / 28px`（`{typography.body-light}`）。
- **数字排版**：所有统计数字、金额、百分比与日期必须启用 `tabular-nums`，避免对齐抖动。

```yaml
typography:
  hero-sm:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 26px
    fontWeight: 800
    lineHeight: 1.29
    letterSpacing: 1px
  hero-lg:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 34px
    fontWeight: 800
    lineHeight: 1.29
    letterSpacing: 1px
  h2:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 24px
    fontWeight: 800
    lineHeight: 36px
  h3:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 28px
  lead:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 32px
  body-deep:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  body-light:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 28px
  table:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  button:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 24px
  section-no-deep:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 14px
    fontWeight: 800
    lineHeight: 24px
  section-no-light:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 14px
    fontWeight: 700
    lineHeight: 36px
  caption:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 24px
  tag:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 20px
  stat:
    fontFamily: "system-ui, -apple-system, PingFang SC, Hiragino Sans GB, Microsoft YaHei, sans-serif"
    fontSize: 40px
    fontWeight: 800
    lineHeight: 48px
```

## Layout

遵循唯一 `4px` 倍增间距阶梯与逻辑方向属性（`border-inline-start`、`padding-inline-start`、`text-align: start`、`inset-inline-start`）：

- **HTML 报告容器**：居中最大宽度 `1080px`；桌面外层内边距 `32px 24px 64px`（手机 `16px 16px 40px`），卡片内边距 `24px`（手机 `16px`），网格间距固定 `16px`，章距 Deep `56px`、Light `40px`。
- **响应式断点**：`760px` 以下双栏转单栏、流程最多两栏；设 `1024px` 中间宽度检查点（仅调整内边距与列数，不改字号）；`200%` 缩放按整页缩放验收（等效视口减半），仅表格容器内部允许局部横向滚动。
- **PPTX 版式尺度**：支持标准 `16:9`（`13.333" × 7.5"`）或企业宽屏母版（`20" × 11.25"`），保留既有母版底纹与动态页码占位符，多列对照采用贯穿列隙的浅蓝虚线辅助扫读。

```yaml
spacing:
  xs: 4px
  sm: 8px
  sm-md: 12px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 40px
  3xl: 48px
  4xl: 56px
  5xl: 64px
  gutter: 16px
  container-max: 1080px
```

## Elevation & Depth

层次通过**蓝色系弥散投影、三段式缎面微渐变与克制的单层磨砂玻璃**建立，严禁使用默认灰黑阴影：

- **三档蓝色阴影**：Light 采用柔和蓝影（`s: 0 10px 30px rgba(29,110,245,.07)`、`m: 0 12px 34px rgba(29,110,245,.09)`、`l: 0 20px 50px rgba(29,110,245,.086)`）；Deep 的 `m / l` 增强至 `rgba(15,42,82,.16)` 与 `rgba(29,110,245,.28)`。
- **缎面与连续渐变质感**：Light 白浮卡片采用三段缎面渐变（`#FFFFFF → #FAFCFF → #EEF5FF`）配精细浅蓝描边；多列对照重点列采用一体化五段连续纵向渐变（`#A8CCFF → #C7DFFF → #E1EEFF → #ECF4FF → #E2EEFF`），不做生硬深蓝冠头切块。
- **局部玻璃层（仅限渐变/交界短信息层）**：先有高可读半透明白底（Deep `.72`、Light `.55`），再叠加 `backdrop-filter: blur(16px)` 与 `-webkit-` 前缀，内部文字全用 `{colors.ink}`。Deep 全页最多 3 层，Light 仅保留跨首屏浮动导航条 1 层，结论主块、正文、表格与六态控件绝不玻璃化。必须提供 `@supports` 降级底（`rgba(255,255,255,.88)`）、打印纯白回退与 `forced-colors: active` 实色去模糊回退。
- **PPTX 阴影卫生**：必须将 `<p:style><a:effectRef>` 的 `idx` 置为 `"0"`，再按需写入 `#1D6EF5` 蓝色 `<a:outerShdw>`，彻底清除主题默认灰影。

## Shapes

全系统严格收敛为三档矩形圆角与两种几何例外，PPTX 中统一按短边等比公式 `min(0.5, r / min(w, h))` 换算：

- **小件 / 按钮 / 内部子卡**：`{rounded.sm}`（`12px`）。
- **正文卡片 / 玻璃条 / 总结区**：`{rounded.md}`（`24px`）。
- **首屏 Hero 容器**：`{rounded.lg}`（`32px`）。
- **形状例外**：胶囊标签与筛选按钮使用 `{rounded.full}`（`9999px`）；徽章、序号点与立体图标底座使用正圆（`50%`，配 `1.2pt` 纯白描边与浅蓝渐变底）。

```yaml
rounded:
  sm: 12px
  md: 24px
  lg: 32px
  full: 9999px
```

## Motion & Micro-interaction

动效遵循「快速、克制、非装饰」原则：

- **禁止循环装饰动画**：首屏光晕、背景、卡片严禁持续呼吸/漂浮循环动画；仅交互状态变化（悬停/按下）与原生折叠展开使用极短过渡。
- **时序节奏**：状态切换（悬停/按下/焦点）：`120ms ease-out`；面板或折叠展开：`200ms cubic-bezier(0.2, 0, 0, 1)`，无弹性过冲。
- **无障碍动效回退**：系统启用 `prefers-reduced-motion: reduce` 时，所有过渡与动画折叠为 `0ms`，并隐藏加载态静态圆环，仅保留“处理中…”可聚焦文字提示。

```css
/* Motion & Reduced-Motion Baseline */
.interactive { transition: background-color 120ms ease-out, border-color 120ms ease-out; }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { transition-duration: 0ms !important; animation-duration: 0ms !important; }
}
```

## Voice & Content Strategy

- **表达基调**：冷静、专业、结论先行；首屏即给出核心结论与依据口径，避免感叹号、空洞营销修辞或“现代/高端”等自夸形容词。
- **行动文案**：按钮使用明确的动宾短语（如“查看依据”“导出明细”），禁止模糊的“确定”“提交”。
- **六态与可访问性文案**：
  - 禁用态：使用原生 `disabled` 并明确说明“暂不可用”；
  - 加载态：**禁用原生 `disabled`**，改用 `aria-disabled="true"` + `aria-busy="true"` 保持可聚焦，显示“处理中…”并配 `role="status" aria-live="polite"`；
  - 错误态：红底提示配合明确原因与 `aria-describedby` 关联；
  - 空态（`.empty`）：采用「一句原因 + 一句边界 + 一个下一动作」三段起始对齐（`text-align: start`），写清“暂无内容 / 无登记不等于无产出”，`0` 与 `未知` 严禁混写；静态空态不加 `role="status"`。
- **数值、日期与金融语义**：日期统一规范格式，数字启用 `tabular-nums`，金融涨跌（红涨绿跌）必须同时配合 `+` / `-` 号或 `▲` / `▼` 箭头，不单独靠颜色传达含义；无真实统计数据时绝不虚构 KPI 卡片。

## Components

完整离线 HTML 模板与可编辑 PPTX 实现指引（路径均相对本 `DESIGN.md` 所在目录）：

- **深蓝白 HTML 模板**：`@assets/blue-white-report-template.html`（规范说明 `@references/deep-blue-white.md`）
- **浅蓝白 HTML 模板**：`@assets/blue-white-light-report-template.html`（规范说明 `@references/light-blue-white.md`）
- **PPTX 工程指南**：`@references/pptx-guide.md`
- **完整中文治理规范**：`@references/design-spec.md`

```yaml
components:
  hero-deep:
    backgroundColor: "{colors.deep-hero-start}"
    textColor: "{colors.deep-on-strong}"
    typography: "{typography.hero-lg}"
    rounded: "{rounded.lg}"
    padding: "{spacing.2xl}"
  hero-deep-scrim:
    backgroundColor: "{colors.deep-strong-scrim}"
    textColor: "{colors.deep-on-strong}"
    typography: "{typography.lead}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  hero-light:
    backgroundColor: "{colors.light-hero-start}"
    textColor: "{colors.ink}"
    typography: "{typography.hero-lg}"
    rounded: "{rounded.lg}"
    padding: "{spacing.2xl}"
  hero-light-mobile:
    backgroundColor: "{colors.light-hero-start}"
    textColor: "{colors.ink}"
    typography: "{typography.hero-sm}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  hero-light-subtitle:
    backgroundColor: "{colors.light-hero-mid}"
    textColor: "{colors.muted}"
    typography: "{typography.caption}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm}"
  page-shell-light:
    backgroundColor: "{colors.light-page-mid}"
    textColor: "{colors.ink}"
    typography: "{typography.body-light}"
    padding: "{spacing.xl}"
  page-edge-band-light:
    backgroundColor: "{colors.light-page-edge}"
    textColor: "{colors.ink}"
    typography: "{typography.body-light}"
    padding: "{spacing.xl}"
  card-surface:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body-light}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  card-light-satin:
    backgroundColor: "{colors.light-card-end}"
    textColor: "{colors.ink}"
    typography: "{typography.body-light}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  card-divider-line:
    backgroundColor: "{colors.line}"
    height: 1px
  accent-stripe:
    backgroundColor: "{colors.primary}"
    width: 4px
    rounded: "{rounded.full}"
  closing-light:
    backgroundColor: "{colors.light-closing-start}"
    textColor: "{colors.ink}"
    typography: "{typography.lead}"
    rounded: "{rounded.md}"
    padding: "{spacing.lg}"
  closing-divider-light:
    backgroundColor: "{colors.light-closing-line}"
    height: 1px
  column-light-sky:
    backgroundColor: "{colors.light-column-sky}"
    textColor: "{colors.ink}"
    typography: "{typography.h3}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  column-light-sky-subtext:
    backgroundColor: "{colors.light-column-sky-alt}"
    textColor: "{colors.light-sky-sub}"
    typography: "{typography.caption}"
    rounded: "{rounded.sm}"
    padding: "{spacing.sm}"
  role-champagne-card:
    backgroundColor: "{colors.light-champagne-surface}"
    textColor: "{colors.warning}"
    typography: "{typography.h3}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md}"
  role-slate-card:
    backgroundColor: "{colors.light-slate-surface}"
    textColor: "{colors.ink}"
    typography: "{typography.h3}"
    rounded: "{rounded.sm}"
    padding: "{spacing.md}"
  section-no-badge-deep:
    backgroundColor: "{colors.link}"
    textColor: "{colors.deep-on-strong}"
    typography: "{typography.section-no-deep}"
    rounded: "{rounded.sm}"
    size: 40px
  section-no-label-light:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.link}"
    typography: "{typography.section-no-light}"
    padding: "{spacing.xs}"
  glass-bar-deep:
    backgroundColor: "{colors.deep-glass-fill}"
    textColor: "{colors.ink}"
    typography: "{typography.body-deep}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm-md}"
  glass-nav-light:
    backgroundColor: "{colors.light-glass-fill}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm-md}"
  glass-stroke-deep-ref:
    backgroundColor: "{colors.deep-glass-stroke}"
    height: 1px
  glass-stroke-light-ref:
    backgroundColor: "{colors.light-glass-stroke-soft}"
    height: 1px
  button-deep:
    backgroundColor: "{colors.link}"
    textColor: "{colors.deep-on-strong}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm-md}"
    height: 44px
  button-deep-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.deep-on-strong}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm-md}"
    height: 44px
  button-deep-pressed:
    backgroundColor: "{colors.deep-ink-pressed}"
    textColor: "{colors.deep-on-strong}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm-md}"
    height: 44px
  button-light:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.link}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm-md}"
    height: 44px
  button-light-hover:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.link}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm-md}"
    height: 44px
  button-light-pressed:
    backgroundColor: "{colors.tint-pressed}"
    textColor: "{colors.ink}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm-md}"
    height: 44px
  button-error:
    backgroundColor: "{colors.danger-bg}"
    textColor: "{colors.danger}"
    typography: "{typography.button}"
    rounded: "{rounded.full}"
    padding: "{spacing.sm-md}"
    height: 44px
  badge-success:
    backgroundColor: "{colors.success-bg}"
    textColor: "{colors.success}"
    typography: "{typography.tag}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs}"
  badge-warning:
    backgroundColor: "{colors.warning-bg}"
    textColor: "{colors.warning}"
    typography: "{typography.tag}"
    rounded: "{rounded.full}"
    padding: "{spacing.xs}"
  badge-finance-up:
    backgroundColor: "{colors.finance-up-bg}"
    textColor: "{colors.finance-up}"
    typography: "{typography.tag}"
    rounded: "{rounded.sm}"
    padding: "{spacing.xs}"
  finance-chart-up-swatch:
    backgroundColor: "{colors.finance-red}"
    size: 8px
  finance-chart-down-swatch:
    backgroundColor: "{colors.finance-green}"
    size: 8px
  deep-hero-end-swatch:
    backgroundColor: "{colors.deep-hero-end}"
    size: 8px
```

## Do's and Don'ts

- **Do** strictly isolate `deep` and `light`: pick one palette per deliverable and keep hero, body, closing strip, and text colors consistent throughout.
- **Do** keep every text/background pair at WCAG AA (`>= 4.5:1` body/tags, `>= 3:1` large display) and measure glass contrast on the **composited** backdrop (gradient + halo + scrim + white alpha).
- **Do** use continuous sky-to-ice-blue vertical gradients for peer columns in `light` mode, and clear `<p:style><a:effectRef idx="0">` on every PPTX shape before adding custom blue shadows.
- **Do** run `designmd lint DESIGN.md` and `180 DPI` PPTX visual checks before delivery.
- **Don't** mix `deep` dark headers/white-text glass cards into a `light` deliverable, or turn `deep` into an all-dark page.
- **Don't** add left or top accent stripes to every dense card or matrix row — rely on 3-stop satin gradients, hairline borders, blue shadows, and white-rimmed icon medallions.
- **Don't** contrast peer columns with jarring burnt-orange vs pale-peach headers, or hard-cut dark-blue crowns in `light` mode.
- **Don't** use `#7D90AD` small captions, gray drop shadows, rainbow avatars, purple AI badges, or gradient body text.
- **Don't** apply `backdrop-filter` glass to long body prose, tables, `details`, or interactive 6-state buttons, or replace `backdrop-filter` with `filter: blur()`.
- **Don't** flatten a PPTX slide into a single raster image or overwrite user-preserved regions when restyling an existing presentation.

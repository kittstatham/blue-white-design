# 变更记录

记录蓝白双风格规范与模板的变更。版本号与 `references/design-spec.md` 的 frontmatter 保持一致。

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，日期为规范定稿日。

## v3.4 — 2026-12-07

### 新增

- **Google `DESIGN.md` 机读契约**：新增根目录 `DESIGN.md`，全面对齐 Google `DESIGN.md` 规范，提供深蓝白（`deep`）与浅蓝白（`light`）双套隔离的机读 Token（含浅香槟暖角色底色与拆分后的 `section-no-deep` / `section-no-light` 字阶）及正反约束。
- **`@google/design.md` 工具链校验与导出**：通过 `designmd lint`（`0 errors, 0 warnings`），支持 `dtcg`、`css-tailwind`、`json-tailwind` 三种格式导出，实现「Skill 工作流 + `DESIGN.md` 机读契约」双轨协同。
- **自动化校验与 CI**：新增零依赖静态检查脚本 `scripts/validate.py` 与 `.github/workflows/ci.yml`，每次 push / PR 自动执行 8 文件一致性、CSS 变量/回退检查及 `designmd lint / export`。

### 变更

- `SKILL.md` 升级至 v3.4：更新双轨协同目标、选型表及 HTML / PPTX 工作流，要求先读根目录 `DESIGN.md`。
- `references/design-spec.md` 升级至 v3.4，附录 A 新增 `VR-06` 实测验证记录。
- `references/deep-blue-white.md`、`references/light-blue-white.md`、`references/pptx-guide.md` 与两套 HTML 模板头部版本号同步至 v3.4；全库胶囊圆角统一为 `9999px`，浅蓝白 HTML 模板卡片升级为三段式缎面微渐变（`#FFFFFF → #FAFCFF → #EEF5FF`）。
- 同步更新 `README.md` 版本号、目录结构与双源维护顺序说明。

## v3.3 — 2026-12-05

### 新增

- **可编辑 PPTX 设计与工程执行指南**：新增 `references/pptx-guide.md`，覆盖一页纸架构图、高管汇报单页及既有企业 `.pptx` 局部美化全流程，强制交付原生可编辑形状与文本框，禁止整页贴图。
- **既有 PPT 局部美化与母版保护**：明确「保母版、守边界、清残留」流程——基于原文件加载以保留原画布尺寸、企业母版与原生动态页码占位符，锁定不改区域并做 XML 逐字节校验，清理画布外孤立锚点与排版粗糙点。
- **浅蓝白多列对照与卡片质感规则**（HTML 与 PPTX 共用，写入 `design-spec.md` §4.4 与 `light-blue-white.md`）：
  - 同级重点列权重对等，采用五段连续纵向渐变（浅天蓝 `#A8CCFF`/`#9EC6FF` → 浅冰蓝 `#ECF4FF`/`#E2EEFF`），替代深蓝硬切冠头与悬殊冷暖对比；新增浅天蓝底次级说明色 `#1E447A`（对比度 ≥ 5.5:1）。
  - 信息密集页普通卡片默认不叠加左侧/上侧装饰色条，改由「三段式缎面微渐变（`#FFFFFF → #FAFCFF → #EEF5FF`）+ 精细浅蓝描边 + `#1D6EF5` 蓝色弥散柔影 + 白边圆形线性图标徽章」建立层次。
  - 新增三方角色低饱和色系：白瓷蓝（核心/平台）、浅香槟暖（分支/协同）、冷珠灰蓝（基层/兜底），并在表头配齐图例。
- **OOXML / `python-pptx` 工程避坑与双闭环验收**（写入 `design-spec.md` §6.5 与 `pptx-guide.md` §4–§5）：
  - 显式清零 `<p:style><a:effectRef idx="0">` 消除 PowerPoint 主题默认灰影；严格遵循 `<p:spPr>` 子节点顺序避免打开报修复；每个文本 run 同时声明 `<a:latin>`/`<a:ea>`/`<a:cs>` 中文字体；圆角按短边等比换算 `min(0.5, r / min(w, h))`。
  - 建立「脚本结构与 XML 校验 + LibreOffice 导出 180 DPI PNG 实图目视走查」双闭环验收口径。

### 变更

- `SKILL.md` 升级至 v3.3：扩展目标、选型表、PPTX 汇报与局部美化工作流、共享硬规则、最小自检项，以及 7 文件成套维护清单。
- `references/deep-blue-white.md`、`references/light-blue-white.md` 与两套 HTML 模板头部版本号同步至 v3.3；`design-spec.md` 附录 A 新增 `VR-05` 实测验证记录。

### 仓库与文档

- 采用 MIT 许可，新增 `LICENSE`，README 补充授权说明。
- 新增 `assets/preview-deep.png` 与 `assets/preview-light.png`，README 增加「效果预览」章节，用真实模板渲染图说明两套风格的适用边界。

## v3.2 — 2026-11-19

### 修复

- 锚点与折叠控件补齐按下态：`deep` 新增 `--tint-pressed`，两套的锚点与 `summary` 按下统一使用该色，且必须比悬停更深。
- 加载态改用 `aria-disabled="true"` + `aria-busy="true"`，保持按钮可聚焦；原生 `disabled` 只用于真正的禁用态。
- 静态空态不再声明 `role="status"`，只有异步返回、确实需要播报的空态才进入 live region。
- 新增 `@media (forced-colors: active)` 回退：关闭玻璃模糊、描边改用 `CanvasText`、去掉阴影。
- 明确跨双色交界的导航条保留白描边属已知取舍，控件识别由条内白底胶囊承担，不为 `deep` 新增软描边 token。
- 明确 200% 缩放按整页缩放验收（等效视口减半），窄屏须用设备指标覆写，不以浏览器「仅放大字体」作为通过标准。

### 文档

- 规范 §5 六态表按按钮 / 锚点 / 折叠分列，新增「加载不是禁用」，空态改为起始对齐。
- 附录 A 增加设备指标覆写与媒体模拟的实测记录；附录 B 续编至 P3-3。
- 校验口径从「字符串是否存在」升级为「选择器 × 状态」。

## v3.1 — 2026-11-19

### 修复

- `deep` 按下态补 `--ink-pressed: #082247`，与悬停 `--ink` 明确区分。
- `deep` 玻璃节点由 5 个合并为 3 个模糊层：收尾改为一个玻璃容器 + 三张不透明内卡。
- `light` 保留跨首屏玻璃导航条，规范 §2.4 写入唯一例外，消除与 §4.3 的相反表述。
- 字阶改为 `--type-*` 成组引用，首屏标题使用 `clamp(26px, 3.15vw, 34px)`。
- 新增 `.empty` 空态、`aria-live` 加载提示、`.finance` 金融数值组件。
- 方向属性改为逻辑属性（`border-inline-start`、`padding-inline-start`、`text-align: start`）。
- 新增 1024px 中间宽度检查点。
- 全部文档与模板去除设备路径、账号与外部链接。

## v3 — 2026-11-04

### 新增

- 局部玻璃层：`.55` / `.72` 白底、16px 背景模糊、白高光与墨蓝软描边、`.88` 降级底、实白打印底。
- `deep` 3 处玻璃落点、`light` 1 处；结论主块、正文、表格与六态控件保持不透明。
- `@supports` 降级与打印回退。
- 明确 `filter: blur()` 不能替代 `backdrop-filter`，透明度只写在背景 alpha 上。

## v2 — 2026-10-23

### 变更

- 同一技能内拆分为深蓝白（`deep`）与浅蓝白（`light`）两套独立风格，不再以深色模板加覆盖的方式实现浅色方案。
- 两套各自提供轻量执行规范与独立 HTML 模板。

## v1 — 2026-09-17

### 新增

- 初版深蓝白报告规范：深蓝首尾、受保护的反白结论、白浮卡片、蓝色阴影与圆角梯度。

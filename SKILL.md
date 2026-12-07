---
name: blue-white-design
description: 蓝白报告与汇报设计技能，提供符合 Google DESIGN.md 规范的机读契约（DESIGN.md）以及深蓝白（deep，重点汇报展示）与浅蓝白（light，长文方案与一页纸阅读）两套分开的轻量设计规范、单文件 HTML 模板与可编辑 PPTX 设计工程指南；v3.1 加入局部玻璃层，v3.2 补全交互态与回退口径，v3.3 新增浅蓝白多列连续渐变、无装饰条缎面卡片质感、既有 PPT 局部美化母版保护与 OOXML 避坑验收，v3.4 全面对齐 Google DESIGN.md 规范并通过官方 designmd lint / export 校验。用于报告、周报、竞品分析、方案、待办清单、工作汇报、dashboard 及 PPT/PPTX 单页重设计与美化。用户提到蓝白风格、深蓝白、浅蓝白、浅色蓝白、报告HTML、PPT美化、按DESIGN规范时使用；按所选套装生成，不混用深浅首尾与文字配色。
agent_created: true
---

# 蓝白双风格设计 · v3.4

## 目标

提供「**Skill 工作流 + Google `DESIGN.md` 机读契约**」双轨协同：既可直接生成可离线打开的报告类单文件 HTML 或原生可编辑的 PowerPoint（`.pptx`），也可被支持 `DESIGN.md` 的 Agent 与 `@google/design.md` 工具链直接解析、Lint 校验及导出 Tailwind / DTCG Token。在同一技能内分别维护 **深蓝白 / deep** 与 **浅蓝白 / light**，不拆成两个安装包，不把浅色方案降为深色模板的零散覆盖。玻璃层是两套各自配方内的局部增强，不是第三套风格；deep 最多 3 个模糊层，light 保留 1 条玻璃导航条。

## 选型（先执行）

| 指令或使用场景 | 套装 / 形态 | 必读规范 | 模板或指南 |
|---|---|---|---|
| 工具链机读 Token / 跨 Agent 协作 | `DESIGN.md` 双套契约 | `DESIGN.md`（根目录，通过 `designmd lint`） | 支持 `dtcg` / `css-tailwind` / `json-tailwind` 导出 |
| 深蓝白、深蓝首屏、重点展示/成果汇报（HTML） | deep | `references/deep-blue-white.md` | `assets/blue-white-report-template.html` |
| 浅蓝白、浅色蓝白、长文/阅读方案（HTML） | light | `references/light-blue-white.md` | `assets/blue-white-light-report-template.html` |
| 汇报单页、一页纸架构图、既有 PPT 美化（`.pptx`） | deep 或 light + PPTX | 对应风格规范 + `references/pptx-guide.md` | 基于原 `.pptx` 母版或 16:9 原生构建 |

优先服从明确指令；没有指定但明确长文阅读或一页纸轻量汇报时用 light；仅说“蓝白”且无其他线索时用 deep 兼容旧用法并说明选型。若选型存在实质歧义，只问一个问题。

## 工作流

### HTML 报告路径

1. 读取根目录 `DESIGN.md`（获取机读 Token 与正反约束）及所选套装的轻量规范；需要完整参数、玻璃 token 或维护规范时再读 `references/design-spec.md`。
2. 复制对应独立模板到交付文件；保留 `data-blue-white-style="deep|light"` 标记，替换标题/内容插槽。只复制本套组件，不从另一套借首屏、反白字、收尾区或玻璃配方。
3. 结论先行，根据真实内容挑选章节；deep 推荐结论/总览/发现/明细/风险/下一步，light 推荐结论/导航/方案/流程/待办/依据。不为凑骨架编造统计、人员或任务。
4. 引用语义 CSS 变量；字阶用 `--type-*` 成组引用，采用共享 4px 间距梯度及三档圆角/阴影；金融数值用 `.finance` 组件实现红涨绿跌，不把金融涨跌和任务好坏混为同义。
5. 玻璃层按「先可读面板、再模糊背后」处理：只在渐变/光晕/双色交界上的短信息面板使用 `.glass`，面板内文字一律 `--ink`，并保留 `@supports` 降级与打印回退。deep 的并列节点卡共用一个玻璃容器，内卡不透明；light 只保留跨首屏的玻璃导航条。结论主块、正文、表格、六态控件不玻璃化。
6. 六态必须用独立 token 区分：按钮按下 deep `--ink-pressed`、light `--tint-pressed`；锚点与折叠控件的按下两套都用 `--tint-pressed`，且都要有悬停反馈。补 `.empty` 空态（静态不加 live region）、加载态用 `aria-disabled="true"` + `aria-busy="true"` + `role="status" aria-live="polite"` 与“处理中…”文字，减少动效下隐藏静态 spinner。
7. 方向使用逻辑属性（`border-inline-start` / `padding-inline-start` / `text-align:start`），标题用字阶表内的 `clamp()` 两端值，另看 1024px 中间宽度；200% 缩放按整页缩放验收（等效视口减半），窄屏用设备指标覆写而不是直接缩窗口。
8. 用当前环境允许的浏览器方式渲染宽屏及窄屏（390px/360px），另看一次不支持 `backdrop-filter` 的回退效果；核对首/中/尾、长内容、表格滚动、键盘和焦点。遵循环境截图政策，不绑定命令行浏览器或写截图到固定目录。无法完成的验证如实披露。
9. 按下列清单验收并交付单文件HTML，不以静态检查冒充视觉或交互验收。

### PPTX 汇报与局部美化路径（v3.3 新增）

1. 先读根目录 `DESIGN.md`、所选套装轻量规范与 `references/pptx-guide.md`。若是美化既有 `.pptx`，直接加载原文件，完整保留原画布尺寸、企业母版底图、原生动态页码占位符与用户指定不改的区域，并清理画布外残留锚点。
2. 浅蓝白多列对照采用同级对等的浅天蓝→浅冰蓝连续纵向渐变，不做生硬深蓝冠头切块，也不用“深橙 vs 浅桃”悬殊对比；普通卡片默认不加左侧/上侧装饰色条，靠三段式缎面微渐变、浅蓝描边、蓝色柔影与白边圆形图标徽章呈现质感；多方职责用白瓷蓝 / 浅香槟 / 冷珠灰蓝区分并在表头配齐图例。
3. 工程生成遵守 OOXML 硬规则：清零 `<p:style><a:effectRef idx="0">` 杜绝默认灰影；按 `xfrm → prstGeom → fill → ln → effectLst` 顺序操作 `<p:spPr>`；每个 run 同时声明 `<a:ea>`/`<a:latin>` 中文字体；圆角按短边等比换算 `min(0.5, r / min(w, h))`。严禁整页贴大图冒充可编辑 PPT。
4. 执行「脚本校验文案与保留区 XML + LibreOffice 导出 180 DPI PNG 实图走查」双闭环，逐项消除灰影、贴边裁切、断字与渐变断层后再交付。

## 共享硬规则

- 正文 ink `#0f2a52`，说明 muted `#3b5b8f`（浅天蓝底次级说明加深至 `#1e447a`）；链接/按钮/浅蓝标签文字用 `#1554b0`。不再用 `#7d90ad` 做来源小字。
- 颜色集中在 token，组件引用变量；每套只声明自己用到的 token，不留静默未使用变量。蓝色系阴影，不用灰影、彩虹头像、紫色AI标签或渐变正文。
- 间距：4/8/12/16/24/32/40/48/56/64px；圆角：12/24/32px，胶囊9999px、正圆50%为形状例外；每套阴影仅s/m/l三档。
- 字阶成组：组件用 `font:var(--type-*)`，不散写 `font-size` + `line-height` 对；首屏标题 `clamp(26px,3.15vw,34px)`，两端落在字阶表内。
- deep：首尾深蓝、受保护的反白文字；保留原渐变，但以墨蓝保护层保证白字对比。不把整页做成暗色。
- light：浅蓝首屏、墨蓝正文、浅蓝收尾；不使用反白玻璃卡、深色大容器与深蓝硬切冠头；普通卡片默认不叠加左/顶装饰色条；**HTML 跨首屏浮动导航条保留玻璃，不改实白底**。
- 玻璃：半透明白底 `.55`（深底默认提至 `.72`）、`backdrop-filter:blur(16px)` 且带 `-webkit-` 前缀、白色高光描边（近白底换深色软描边）、复用 24px 圆角与 shadow-s。玻璃内只用 `--ink`；只一层，只放短信息。不得用 `filter:blur()` 替代，透明度只写在 `background` 的 alpha，不给面板整体加 `opacity<1`。
- 玻璃禁区：结论主块、长段落、表格、折叠区、按钮六态、语义标签、纯白或近纯白底；light 唯一例外见上条。打印与无模糊支持时回退到高不透明或实底。
- 强制色彩模式（`forced-colors:active`）下关闭玻璃模糊、描边改用 `CanvasText`、去阴影；系统接管颜色时不追加半透明回退。
- 正文/标签对比度≥4.5:1，大字≥3:1，必要控件轮廓≥3:1；玻璃须按「渐变+光晕+保护层+白色玻璃底」合成后测量，不只测原色。
- 可点区域≥44×44px，焦点可见，不只靠颜色传达状态；空态写清“暂无内容 / 无登记≠无产出”，0 与未知分开。
- 交互组件覆盖默认/悬停/按下/禁用/加载/错误；锚点类只需四态。错误附文案，加载附 aria-busy + aria-live，禁用用原生 disabled。
- HTML 单文件无外部脚本/字体/资源依赖；PPTX 全量原生可编辑、清零主题默认灰影、无设备绝对路径或外部链接。

## 最小自检

- 选型标记与首屏、字色、结论、收尾是否一致？
- 修改规范后是否通过 `npx -p @google/design.md designmd lint DESIGN.md`（`0 errors, 0 warnings`）？
- 字阶是否成组引用、间距/圆角/阴影是否遵循选定套装、是否有未使用 token？
- 浅底标签、辅助文字、浅天蓝渐变顶区、深底最亮区域、玻璃合成底的实际对比度是否达标？
- HTML：玻璃是否只出现在允许位置、层数是否在上限内、内部文字全为 ink，且有降级与打印回退？
- HTML：hover 与 active 是否不同色（按钮、锚点、折叠分别看）？静态空态是否没有冒充 live region、加载态是否可聚焦并带 aria-live、减少动效下是否仍有加载文字？强制色彩模式、44px 触区、360/390/1024px 与 200% 缩放是否均无溢出？
- PPTX：是否原生可编辑、清零 `<a:effectRef idx="0">` 无灰影、同级重点列连续渐变自然无硬切、无多余卡片左/顶装饰条？局部美化是否保留原母版、页码及不改区（XML 逐字节校验）？是否已完成 180 DPI 实图目视检查，确认无截断、无贴边、无异常断字？
- 交付文件是否无未替换槽位、无外依赖、无设备绝对路径？

## 资源

- `DESIGN.md`：符合 Google `DESIGN.md` 开放规范的机读 Token + 10 节标准设计契约。
- `references/design-spec.md`：完整设计规范，两套详细工程约束、验证记录与维护规则。
- `references/deep-blue-white.md`：深蓝白轻量执行规范。
- `references/light-blue-white.md`：浅蓝白轻量执行规范（含多列连续渐变与卡片质感规则）。
- `references/pptx-guide.md`：PPTX 蓝白设计、既有母版局部美化与 OOXML 工程执行指南。
- `assets/blue-white-report-template.html`：deep 独立模板，保留旧路径兼容调用。
- `assets/blue-white-light-report-template.html`：light 独立模板。

## 维护

先更新 `DESIGN.md` 与 `references/design-spec.md`，执行 `designmd lint` 与三格式 `export` 校验，再同步三份参考执行页、本入口与两份模板，保持 8 个文件成套一致；交付前复制分发副本并逐字节核对。目录结构使用相对路径，不写设备绝对路径、账号、仓库地址或外部链接。发布到共享技能库、跨设备同步与版本回执按对应授权单独执行，不以发布授权代替结果验收。

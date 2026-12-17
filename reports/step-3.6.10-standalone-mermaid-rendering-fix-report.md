# Step 3.6.10 — Standalone HTML Mermaid Rendering Fix Report

- **日期：** 2026-12-17
- **项目：** AI Engineering Knowledge Atlas
- **工作类型：** Standalone HTML Mermaid 流程图未渲染缺陷修复、全仓校验防回归、文档与公开导出同步
- **环境：** Windows 11，PowerShell 7.6.4，Python 3.13.16；Chrome DevTools MCP 直接打开本地 `file://` 规范产物
- **Source 修复提交与规范产物提交：** 见 `reports/verification/verification-ledger.yaml` 的 `baseline-2026-12-17-b` / `baseline-2026-12-17-c` 与对应变更记录

## 1. 结论

Standalone HTML 中 Mermaid 代码块未渲染为图形的问题已修复。全仓 18 篇 Module 的 18 个 `mermaid` 围栏（17 个 `flowchart LR`、1 个 `flowchart TD`）在构建期被解析为 18 幅确定性静态内联 SVG，产物中不再残留 `language-mermaid` 原始代码块，也不引入 Mermaid.js、Node 运行时、CDN 或任何外部资源。

GitHub Markdown 确实自带 Mermaid 围栏渲染器，因此源 Markdown 保持 `mermaid` 围栏不变即可在 GitHub 上直接渲染；但 Standalone HTML 是离线单文件、不能依赖 GitHub 或 CDN，所以必须在自有构建管线中实现渲染。两者并非重复：GitHub 渲染源文档，Standalone 构建期渲染静态 SVG。

## 2. 问题现象与根因

- **现象：** 在 Standalone HTML 的工程实践等章节中，Mermaid 流程图显示为 `flowchart LR ...` 原始文本代码块，而非图形。
- **根因：** 原渲染器 `build/scripts/render.py` 只注册了 Markdown 基础规则、链接化、表格包装等规则，没有处理 `mermaid` 围栏；标准 Markdown 解析器将 `mermaid` 围栏输出为 `<pre><code class="language-mermaid">`，Standalone 模板与 CSS/JS 也没有加载或执行任何 Mermaid 渲染库。
- **全仓范围：** 扫描 118 篇 Module 正文，共 18 个 `mermaid` 围栏，全部为简单 `flowchart`：17 个 `LR`、1 个 `TD`（`KA-N-000033`）；节点形状仅 `[label]`、`{label}`、`[(label)]`；边仅 `-->` 与 `-->|label|`，含少量跨层边与回边。

## 3. 方案取舍

| 方案 | 结果 | 原因 |
|---|---|---|
| 在 HTML 中内嵌 Mermaid.js 运行时并从 CDN 加载 | 未采用 | 破坏离线单文件要求；会引入 `https://` 外部引用，违反 V6 自包含与离线检查 |
| 将 Mermaid.js 压缩后内嵌 | 未采用 | 第三方压缩包约 2.66 MB，显著膨胀产物，并会把内嵌脚本中的占位符/URL 样式内容带入 V6 扫描与第三方授权边界 |
| 构建期纯 Python 解析并输出静态内联 SVG | **采用** | 零运行时、零外部依赖、确定性输出、产物可复现；布局可控，可在 V5/V6 阶段校验与防回归 |

Markdown 源中的 `mermaid` 围栏**保留不改**：GitHub 原生渲染器可继续直接渲染；Standalone HTML 则在构建期将同一围栏转换为 `<figure class="mermaid-diagram" data-mermaid-direction="LR|TD">` 内联 SVG。因支持范围是明确子集，遇到超出子集的语法会直接报错并阻断构建，不会静默退化为原始代码块。

## 4. 实现摘要

- **新增 `build/scripts/mermaid.py`：**
  - 解析 `flowchart` / `graph` 的 `LR`、`TD`、`TB` 方向（`RL` / `BT` 明确报不支持）；节点形状支持矩形、圆角、体育场、圆形、菱形、圆柱；边支持 `-->`、`-.->`、`==>`，含 `|label|` 与链式边；支持 `%%` 注释；严格校验不支持语法并抛出 `MermaidError`。
  - 确定性分层布局：DFS 标记回边、Kahn 最长路径分层、每层一次 barycenter 排序；LR/TD 两方向；按显示宽度（中文按 2 计）估算节点尺寸；动态 `gap_x` 容纳 inline 边标签；跳层边与回边/同层边分别绕行上/下/左/右 lane；无外部引用、无 `id` 属性，带有 `data-mermaid-node`、`aria-label` 与 `<title>`。
  - 输出 `<figure class="mermaid-diagram">` + 内联 `<svg class="mermaid-svg">`；`viewBox` 宽度超过 980 时附加宽图标记与“可横向滚动查看完整流程图”提示。
- **`build/scripts/render.py`：** 保存默认 fence 规则并注册自定义 `render_fence`，当围栏 info 首词为 `mermaid` 时调用渲染器；解析错误转换为带 Markdown 行号的 `ValueError`；其他围栏继续走默认规则。
- **`build/validators/content_validator.py`：** 新增 `check_mermaid_diagrams(body)`，复用 `find_mermaid_blocks` 与 `parse_flowchart`；可发布内容中的非法 Mermaid 语法报 V5 ERROR，否则 WARNING。
- **`build/validators/artifact_validator.py`：** 新增未渲染 Mermaid 检测：拦截残留 `<pre><code class="language-mermaid">`，并校验每个 Mermaid figure 都包含 `mermaid-svg` 与节点元素。
- **`build/assets/css/atlas.css`：** 增加 Mermaid 图容器滚动/边框/背景、节点六类形状、边/箭头/边标签样式；SVG 使用 `width:auto; max-width:100%; height:auto`，宽图取消 `max-width` 并在容器内横向滚动，避免窄图被放大。
- **测试：** `test_content.py` 新增 Mermaid 语法校验用例；`test_build_pipeline.py` 新增渲染器静态 SVG 输出、18 个围栏全部渲染、V5 非法 Mermaid 阻断、V6 未渲染块检测用例；同步 `test_repository_finalization.py` 与 `test_release_archive.py` 的规范产物哈希/结构与授权路径断言。

## 5. 验证证据

### 5.1 构建与结构统计（固定日期 `2026-12-17T00:00:00Z` Production）

| 项目 | 结果 |
|---|---|
| 规范 HTML | `dist/AI-Engineering-Knowledge-Atlas.html`，3,070,733 bytes，SHA-256 `7575bbd2ec46742b1e4790c49980ed45e6789de3fb319af4df1fd92e0026805a` |
| 内容 | 121 篇文章、318 个表格、144 个 `<pre>` 代码块、18 个 `figure.mermaid-diagram`、18 个 `mermaid-svg` |
| Mermaid 完整性 | 原始 `language-mermaid` 0；11 个宽图附带滚动提示；TD 图 `KA-N-000033` 为 368×714 CSS px；标签字号 10.6–13 CSS px |
| 离线自包含 | 无 `http://` / `https://` 引用；Chrome 仅 1 条 `file://` 200 文档请求 |
| 几何自检 | 18 图均无路径穿过非端点节点、无边标签与节点/其他标签重叠；已修复 `KA-N-000036` 跳层边穿节点与标签覆盖、`KA-N-000069` 边标签间距不足问题 |

### 5.2 浏览器实测（Windows Chromium，Chrome DevTools MCP，`file://`）

- 18 个 `figure.mermaid-diagram` 均含 `svg.mermaid-svg`，原始 `pre code.language-mermaid` 为 0。
- 11 个宽图容器满足 `scrollWidth > clientWidth` 且显示横向滚动提示。
- 页面控制台消息 0，网络请求仅 1 条 `file://` 200 文档请求。
- 当前产物上复核 TOC：点击 `KA-N-000054` 的 `#sec-KA-N-000054-2` 平滑滚动至目标标题（最终视口位置 top=16px），目标归属正确；全页重复 `id` 0，越界 TOC 目标 0，未渲染表格段落 0。
- 截图确认 `KA-N-000036` 的流程图节点、标签、箭头与中文文本显示正常，无截断。
- Edge、Firefox、Safari 未复测，在 `reports/browser-verification.json` 中保持 `not_evaluated` 与限制说明。

### 5.3 自动化与文档

- 全量 pytest 结果、三模式 `validate.py`、hygiene、ledger、clean-clone 构建与 Public Export 同步结果记录在 `reports/verification/verification-ledger.yaml` 的 `baseline-2026-12-17-c` 与对应变更记录。
- 同步更新：`README.md`、`CHANGELOG.md`、`CODE-LICENSE-MAP.md`（35 → 36 个工程文件，登记 `build/scripts/mermaid.py`）、`docs/license-decision.md`、`docs/html-artifact-policy.md`、`docs/architecture-overview.md`、`docs/repository-guide.md`、`build/README.md`、`reports/browser-verification.json`、验证台账与变更记录索引。

## 6. 边界与后续注意

1. **Mermaid 语法子集：** 当前仅支持 `flowchart` / `graph` 的 `LR`、`TD`、`TB`、六类节点形状与 `-->` / `-.->` / `==>` 边（含 `|label|`）；`subgraph`、`classDef`、`click`、`RL`/`BT` 等会导致 V5 报错并阻断发布。新增复杂图表前需扩展解析器与几何测试，或另行决策是否改变离线渲染方案。
2. **静态图：** 输出为静态 SVG，不含 Mermaid.js 交互能力（如点击节点、缩放、主题切换）；宽图依赖容器横向滚动。
3. **历史归档：** `releases/` 为只追加不可变归档，未改写；已扫描历史归档中不存在 Mermaid 围栏或流程图代码，当前规范产物是唯一受控阅读器。
4. **浏览器覆盖：** 本修订仅实测 Windows Chromium；其他浏览器兼容性不得推断。
5. **GitHub 显示：** 源 Markdown 围栏保留，GitHub 将按自身 Mermaid 渲染器展示；GitHub 对复杂语法的支持与本地 Standalone 的声明子集相互独立。
# Step 3.6.11 — ASCII-Art Flowcharts to Mermaid Report

- **日期：** 2026-12-17
- **项目：** AI Engineering Knowledge Atlas
- **工作类型：** 已发布正文中非 Mermaid 字符画/制表符流程图的系统性转换、全仓防回归测试、文档同步、规范产物重建与公开导出同步
- **环境：** Windows 11，PowerShell 7.6.4，Python 3.13.16；Chrome DevTools MCP 与无头 Chrome 直接打开本地 `file://` 临时 Production 产物
- **Source 修复提交与规范产物提交：** 见 `reports/verification/verification-ledger.yaml` 的 `baseline-2026-12-17-d` 与对应变更记录

## 1. 结论

用户指出的“非 Mermaid、纯字符画/制表符画的图”在 GitHub 与 Standalone HTML 中都不会被自动转换成图形，只会作为等宽文本代码块显示。本轮已完成全仓已发布内容的系统性治理：

- 扫描 121 篇已发布内容（118 个 Module + 3 个 Topic），在 **22 篇内容中识别出 23 个非 Mermaid 字符画/文本图示代码块**，全部替换为 **23 个语义等价的 `mermaid` `flowchart` 块**；加上既有 Mermaid 图，全仓共 **41 幅 Mermaid 图**。
- 其中 `KA-N-000076` 原一个字符画块拆为 2 幅 Mermaid（Grid → Block → Warp 层次与寄存器/共享内存/L1-L2/HBM 内存层次），其访存对比文本块改为 GFM 表格（3 行 × 3 列），使规范产物表格总数由 318 变为 319、`<pre>` 代码块由 144 变为 121。
- 所有 22 篇内容 `content_version` 由 `1.0.0` 升至 `1.0.1`，`updated_at` 统一为 `2026-12-17`，并追加统一修订摘要；`last_reviewed_at` 不变。
- GitHub 对源 Markdown 的 `mermaid` 围栏原生渲染；Standalone HTML 仍由既有 `build/scripts/mermaid.py` 在构建期渲染为静态内联 SVG，不依赖 CDN 或第三方运行时。

## 2. 问题现象与根因

- **现象：** 用户在 Standalone HTML 看到 `KA-N-000026/027/028/030` 等正文区域以等宽代码块显示决策层/能力层/状态层、`tool_call` 链路、工作流执行引擎节点、RAG 入库与召回重排等字符画。
- **根因：** 这些图原本不是 `mermaid` 围栏，而是以 `text` 围栏或纯文本段落写成的 Unicode 制表符/箭头字符画；Markdown（GitHub 或本地解析器）没有把任意制表符文本自动识别为图形的标准语义，因此源 Markdown 和 Standalone HTML 都只能按代码块显示。Step 3.6.10 只解决了已有 `mermaid` 围栏的渲染，没有覆盖这批非 Mermaid 字符画。

## 3. 方案与转换范围

| 方案 | 结果 | 原因 |
|---|---|---|
| 保留字符画，仅在 Standalone HTML 中做 OCR/模式识别转 SVG | 未采用 | 字符画缺乏统一语法，启发式识别不可靠；GitHub 端仍只能显示代码块，两端不一致 |
| 逐块人工语义重写为 Mermaid `flowchart`，源 Markdown 保持 `mermaid` 围栏 | **采用** | GitHub 原生渲染；Standalone 构建期用确定性解析器输出静态 SVG；源与产物语义一致、可校验、可回归防呆 |

共转换 **22 篇已发布内容、23 个代码块**：

- **Topics（3 篇）：** `KA-N-000127`（Agent 循环含终态与回边）、`KA-N-000128`（RAG 文档解析/切分/向量化/索引/召回/重排/生成）、`KA-N-000129`（GPU Grid/Block/Warp/Thread 层次）。
- **Modules（19 篇）：** `KA-N-000024`、`025`、`026`、`027`、`028`、`030`、`031`、`037`、`039`、`043`、`044`、`045`、`050`、`064`、`066`、`076`、`086`、`103`、`117`。
- **特殊处理：**
  - `KA-N-000031`：重排 `Pack --> Call` 与 `Pack --> Trim` 的声明顺序，使 `Trim` 位于最右侧，回边不再穿过 `Call`。
  - `KA-N-000066`：原 TD 布局的回边标签与 `Reward` 节点重叠，改为 `LR` 布局并重跑几何检查通过。
  - `KA-N-000076`：一个字符画块拆成 2 幅 Mermaid；访存对比文本块改为 GFM 表格。
- **未改写：** `README.md`、`build/README.md`、`docs/` 与 `resources/README.md` 中的目录树/架构说明类代码块保留为代码块（非流程性图示）；历史 `releases/` 归档与历史报告不改写。

## 4. 实现与防回归

- **内容：** 22 篇正文中 23 个非 Mermaid 字符画代码块 → 23 个 `mermaid` `flowchart` 块；1 个文本对比块 → GFM 表格；22 篇 Frontmatter `content_version: 1.0.1`、`updated_at: 2026-12-17` 与 `修订摘要（1.0.1）`；版本分布变为 `1.0.0: 18`、`1.0.1: 103`。
- **测试：**
  - `build/tests/test_content.py` 新增 `test_published_content_has_no_ascii_art_diagram_code_blocks`：扫描所有已发布 Markdown 的非 `mermaid` 围栏，若含 >=2 个制表符/框线字符，或纯文本围栏含 >=2 个箭头字符且非代码语言，即失败；并新增 `test_published_ascii_diagrams_are_now_mermaid` 在代表性文件上断言 Mermaid 围栏与 1.0.1 修订摘要。
  - `build/tests/test_publication.py`：更新 `updated_at` 允许 `last_reviewed_at` 或修订日 `2026-12-17`；版本分布断言更新为 `1.0.0: 18` / `1.0.1: 103`。
  - `build/tests/test_content_batch_1.py`：Batch 1 的 6 篇已转换文件版本断言更新为 `1.0.1` 并同时要求 1.0.0/1.0.1 修订摘要。
  - `build/tests/test_build_pipeline.py`：全量 Mermaid 围栏统计范围扩展到 `tracks/**/modules/*.md` + `topics/**/KA-N-*.md`，断言 `source_blocks == 41` 且渲染 figure/svg 数一致。
  - `build/tests/test_repository_finalization.py` / `test_release_archive.py`：规范产物哈希与结构统计（41 figures）更新到新基线。
- **文档：** 同步 `README.md`、`CHANGELOG.md`、`docs/content-lifecycle-and-review.md`、`docs/architecture-overview.md`、`docs/html-artifact-policy.md`、`build/README.md`、`reports/browser-verification.json`；本报告、变更记录与验证台账同步更新。

## 5. 验证证据

### 5.1 构建与结构统计（固定日期 `2026-12-17T00:00:00Z` Production）

| 项目 | 结果 |
|---|---|
| 规范 HTML | `dist/AI-Engineering-Knowledge-Atlas.html`，3,127,846 bytes，SHA-256 `b9d62c0664992b65823c527e936f8e021ea56c9f45356c9ba0f8beaab9630334` |
| 内容 | 121 篇文章、319 个表格、121 个 `<pre>` 代码块、41 个 `figure.mermaid-diagram`、41 个内联 `mermaid-svg` |
| Mermaid 完整性 | 原始 `language-mermaid` 0；13 个宽图附带滚动提示；标签字号统一 13 CSS px；最大 SVG 尺寸 1251 × 922 |
| 留存量扫描 | 已发布内容非 Mermaid 字符画/制表符代码块 0；无原始竖线表格段落 0；重复 `id` 0 |
| 几何自检 | 41 图 `problems=0`；节点标签 262 个、边标签 56 个，Canvas 文本宽度检查 0 溢出 |
| 离线自包含 | 无 `http://` / `https://` 引用；Chrome `file://` 仅加载本地单文件 |

### 5.2 浏览器实测（Windows Chromium，`file://`）

- Chrome DevTools MCP 打开临时 Production 产物直接 `evaluate_script` 得到：`articles=121`、`figures=41`、`svgs=41`、`rawMermaid=0`、`tables=319`、`rawPipe=0`、`wide=13`、`hints=13`、`duplicateIds=0`、`minFont=13`、`maxFont=13`、`maxSvgW=1251`、`maxSvgH=922`。
- 使用无头 Chrome 对渲染后的独立图形截图并人工查看 `KA-N-000028`、`KA-N-000031`、`KA-N-000043`、`KA-N-000076`（两幅）、`KA-N-000127`：节点、边、箭头、回边标签与中文文字均完整显示；宽图按设计在容器内横向滚动并显示提示。
- Edge、Firefox、Safari 未复测，在 `reports/browser-verification.json` 中保持 `not_evaluated` 与限制说明。

### 5.3 自动化与文档

- 全量 pytest、三模式 `validate.py`、hygiene、ledger、clean-clone 构建与 Public Export 同步结果记录在 `reports/verification/verification-ledger.yaml` 的 `baseline-2026-12-17-d` 与 `reports/verification/change-records/2026-12-17-ascii-art-diagrams-to-mermaid.md`。

## 6. 边界与后续注意

1. **字符画判定范围：** 仅治理已发布正文中作为流程/结构示意的字符画；README、架构文档与资源说明中的目录树、文件树等说明性代码块保留代码块是合理表达，不属于流程图渲染缺陷。
2. **Mermaid 语法子集：** 仍受 `build/scripts/mermaid.py` 声明子集约束（`flowchart` / `graph` 的 `LR`/`TD`/`TB`、六类节点、`-->`/`-.->`/`==>` 与 `|label|`）；超出子集会在 V5 阻断。
3. **静态图：** 输出为静态内联 SVG，不含 Mermaid.js 交互；宽图依赖容器横向滚动。
4. **历史归档：** `releases/` 只追加不改写；历史报告保持原始事实。
5. **浏览器覆盖：** 仅实测 Windows Chromium；其他浏览器兼容性不得推断。
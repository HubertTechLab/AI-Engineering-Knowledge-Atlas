# Step 3.6.8 — Standalone HTML Navigation & Table Rendering Fix Report

- **日期：** 2026-12-17
- **项目：** AI Engineering Knowledge Atlas
- **工作类型：** 缺陷修复 — Standalone HTML 目录跳转与 Markdown 表格渲染
- **基线：** 分支 `main`，HEAD `a81ab3fcc1df5f21c2c672ed2b09b8e423bd05aa`；工作树包含本工作包与另一项已在 `main` 之上引入的 Repository Change Verification Protocol 未提交改动
- **受影响产物：** `dist/AI-Engineering-Knowledge-Atlas.html` 及其 `.sha256`、`manifest.json`
- **环境：** Windows 11，PowerShell 7.6.4，项目 `.venv`（Python 3.13.16，依赖按 `requirements.txt` 锁定）

## 1. 问题现象

1. **章节 TOC 全部跳回首篇文章。** 在 Standalone HTML 中点击任意子节点（如“世界模型”`KA-N-000054`、“大模型架构研究”`KA-N-000059`）的任意目录项（如 `What Is This Module?`、`关键机制与工程权衡`），页面不跳转到该节点内的章节，而是跳回第一篇 `00.01 数学与统计`（`KA-N-000009`）的对应内容。
2. **表格被渲染为普通正文。** 多篇 Module 的 `4.2 关键机制与工程权衡`、`4.3 评估指标与常见失效` 表格在 HTML 中显示为带原始 `|` 的段落文本，没有表格结构。

## 2. 根因

### 2.1 章节锚点重复

`build/scripts/render.py` 的 `render_document()` 为每篇文章独立生成标题锚点 `sec-{section_index}`。每篇的 `section_index` 都从 1 递增，121 篇文章内联在同一个 HTML 后产生大量重复 `id`（如多个 `sec-1`）。浏览器解析 fragment 时只命中 DOM 中第一个匹配元素，因此所有文章的 TOC 链接都落到首篇 `00.01 数学与统计` 的对应元素上。

### 2.2 表格缺少 GFM 表头分隔行

`content_validator` 的旧规则未检查 Markdown 表格结构。81 篇 Module 的上述两处表格（每处 4 行 × 3 列，共 162 块）在表头行之后缺少 `|---|---|---|` 分隔行；markdown-it 按 CommonMark 将其解析为普通段落，原样保留竖线字符。两处之外的历史报告表格也存在同类格式问题。

## 3. 修复内容

### 3.1 渲染器与前端

| 文件 | 修复 |
|---|---|
| `build/scripts/render.py` | `render_document()` 提前取得 `node_id`（`frontmatter.canonical_id`，缺失时回退为文件名），章节锚点改为全局唯一的 `sec-{node_id}-{section_index}`（保留 `sec-` 前缀兼容既有测试）；为 markdown-it 增加 `table_open` / `table_close` 规则，将表格包进 `<div class="table-wrap">` |
| `build/assets/css/atlas.css` | 文章标题设置 `scroll-margin-top: 16px`；`.article-body .table-wrap` 启用横向滚动；表格设置 `width: 100%`、`min-width: 560px`、`border-collapse: collapse`、14px 字号、单元格 `overflow-wrap: anywhere` 与 `tbody` 偶行斑马纹 |
| `build/assets/js/atlas.js` | `markActive()` 将 `#sec-KA-N-xxxxxx-...` 映射回模块 ID，章节跳转时保持侧栏对应节点高亮；未加入任何改写 `location.hash` 的逻辑 |

### 3.2 内容与报告数据修复

- **81 篇 Module：** 为 162 块缺失表头分隔行的 4×3 表格补上 `|---|---|---|`；`content_version` 由 `1.0.0` 升至 `1.0.1`，文末追加修订摘要说明仅修复表格语法、正文技术内容与引用未变。
- **6 个 Track README：** 将对应 81 行内容版本标注更新为 `Published（1.0.1）`；未受影响的 Track 与 Module 保持 `1.0.0`。
- **3 份历史报告：** 修复 `reports/step-3.6.2-production-log.md`、`reports/step-3.6.5-final-repository-acceptance-report.md` 中的表格语法；`reports/step-3.5.5-phase-b-remediation.md` 使用合法的 GFM 转义竖线 `\|`，由解析规则正确识别，未改正文。
- **仓库级 Markdown 扫描：** 373 个 `.md` 文件，表格结构问题 0。

修复后内容版本分布（121 篇 Published）：

| 内容版本 | 数量 | 构成 |
|---|---:|---|
| `1.0.0` | 40 | 37 篇 Module + 3 篇 Topic |
| `1.0.1` | 81 | 81 篇 Module（表格语法修复） |

### 3.3 校验器与测试

| 文件 | 增强 |
|---|---|
| `build/validators/content_validator.py` | 新增 `check_markdown_tables(body)`：忽略围栏代码块，检查缺失表头分隔行、分隔行列数与表头不一致、数据行列数与表头不一致；支持 GFM 转义 `\|`；单行表格不再触发 `IndexError`；publishable 文档报 `error`，其他文档报 `warning` |
| `build/validators/artifact_validator.py` | `ID_PATTERN` 仅匹配真实 `id` 属性（不把 `data-node-id` 当 id）；新增全局重复 `id` 检测；提取每篇文章 `<details class="toc">` 并验证所有 fragment 目标位于当前 `<article>` 内；检测未渲染的含竖线表格段落（`<p>` 以 `|` 开头结尾且竖线数 ≥ 2） |
| `build/tests/test_build_pipeline.py` | 新增 7 个回归测试：全局 id 唯一、TOC 归属、表格渲染、V5 表格语法错误、V6 重复 id、TOC 越界、未渲染表格 |
| `build/tests/test_content.py` | 新增 2 个表格校验单元测试：转义竖线、单行缺分隔行 |
| `build/tests/test_publication.py` | `TABLE_SYNTAX_FIX_VERSION = "1.0.1"`，断言内容版本分布为 `1.0.0: 40` / `1.0.1: 81`，并核对 Production HTML 与磁盘 frontmatter |
| `build/tests/test_repository_finalization.py` | 更新规范 HTML 预期 SHA-256 为 `865c2647…0467a` |
| `build/tests/test_release_archive.py` | 浏览器验证记录哈希断言同步到当前产物 |

## 4. 验证结果

### 4.1 修复后工作树（提交前）

| 检查项 | 命令 | 结果 |
|---|---|---|
| 全量 pytest | `python -m pytest build/tests -q` | **359 passed, 3 skipped** |
| V1–V5 development | `python build/scripts/validate.py --mode development` | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| V1–V5 validation | `python build/scripts/validate.py --mode validation` | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| V1–V5 production | `python build/scripts/validate.py --mode production` | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| 仓库卫生 | `python build/scripts/check_repo_hygiene.py --include-untracked` | PASS；files considered=457 / scanned=453 / skipped=4 |
| 固定日期 Production 构建 | `python build/scripts/build.py --mode production --build-date 2026-12-17T00:00:00Z --out <临时规范文件名>` | PASSED；V6 ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1；HTML 3,025,073 bytes，SHA-256 `865c2647d8db7a8fe9624fa94e0a3d3b36de865e4a18c015e69d720ef4e0467a` |

### 4.2 真实浏览器验证

验证记录见 `reports/browser-verification.json`，在 Windows Chromium（Playwright MCP）中分别经本地 HTTP 服务与 `file://` 离线打开验证：

- `KA-N-000054`“世界模型”：点击 `#sec-KA-N-000054-2` 后 hash 正确，标题 `1.1 What Is This Module?` 可见且位于视口顶部（top=16），文章归属 `KA-N-000054`，侧栏 active 保持 `#KA-N-000054`，文章内 3 个表格正常。
- `KA-N-000059`“大模型架构研究”：点击 `#sec-KA-N-000059-15` 后标题 `4.2 关键机制与工程权衡` 正确显示，原竖线段落数 0，表格表头与行数符合预期。
- `file://` 离线模式：协议 `file:`，点击 TOC 后定位正确，资源请求数 0，无外部脚本；Chrome DevTools 控制台 0 error。
- 本地 HTTP 模式仅有 1 条 `favicon.ico` 404（测试服务器未提供 favicon），无脚本错误。
- 产物结构统计：121 篇文章，318 个表格，162 个围栏代码块，重复 id 0，TOC 越界 0，未渲染表格段落 0。Firefox、Safari、Edge 本修订未复测，在记录中标记为 `not_evaluated` 并写明限制。

## 5. 规范产物同步

`dist/AI-Engineering-Knowledge-Atlas.html` 由固定日期 Production 构建重建，并同步更新：

- `dist/AI-Engineering-Knowledge-Atlas.html.sha256`：`865c2647d8db7a8fe9624fa94e0a3d3b36de865e4a18c015e69d720ef4e0467a  AI-Engineering-Knowledge-Atlas.html`
- `dist/manifest.json`：`content_versions` 为 `1.0.1: 81` / `1.0.0: 40`
- `README.md`、`docs/html-artifact-policy.md`、`docs/architecture-overview.md`、`docs/content-lifecycle-and-review.md`、`docs/taxonomy-and-canonical-id.md`、`docs/maintenance-and-contribution.md`、`build/README.md`、`CHANGELOG.md`：同步锚点方案、表格样式、版本分布、校验能力、基线大小与哈希、维护与浏览器抽检要求
- `reports/browser-verification.json`：更新到本修订产物与实测结果

## 6. 遗留与后续

- 规范产物最终字节以在干净 HEAD 上以相同固定日期执行 Production 构建的结果复核（HTML 内容哈希不依赖 Git 元数据，预期保持 `865c2647…0467a`）；`manifest.json` 的 `provenance` 在最终干净提交后重建并提交。
- 除 Chrome 外的浏览器平台未在本修订复测，已在 `reports/browser-verification.json` 披露。
- 按 Repository Change Verification Protocol 在提交后执行 L2 并追加台账基线与工作包变更记录。
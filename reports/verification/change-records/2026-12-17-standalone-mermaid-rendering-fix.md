# Change Record — Standalone HTML Mermaid 流程图渲染修复、文档与公开导出一致性同步

- **日期：** 2026-12-17
- **工作包：** 修复 Standalone HTML 中 Mermaid 流程图未渲染的问题，补齐构建期渲染器、V5/V6 校验与回归测试，重建规范产物，更新文档与验证记录，并同步 Public Export
- **台账基线：** `baseline-2026-12-17-c`（Source 规范产物提交 `2a047c98e990128af8cd74ae1346cd1348feba31`，clean；Source 代码/文档修复提交 `947159b99239c088c0a641a616c0641214ed21b3`；Public 导出一致性快照提交 `c72e8807f4d7f231805bef2d16980870f1897dc5`，单根提交、clean）

## 1. 目标与变更范围

1. **问题结论与方案：**
   - GitHub Markdown 原生渲染 `mermaid` 代码围栏，因此源 Markdown 保持围栏不变即可在 GitHub 正常显示。
   - Standalone HTML 是离线单文件，不能依赖 GitHub 或 CDN，也没有内嵌 Mermaid.js 运行时，所以此前 18 篇 Module 中的 18 个流程图（17 个 `flowchart LR`、1 个 `flowchart TD`）被原样显示为 `language-mermaid` 代码块。
   - 采用 **构建期纯 Python 解析并为每幅流程图输出静态内联 SVG** 的方案：不引入 Node、不加载 CDN、不内嵌 Mermaid.js，不产生外部 URL 或脚本占位符，产物保持确定性与离线自包含。
2. **新增/修改：**
   - 新增 `build/scripts/mermaid.py`：解析 `flowchart` / `graph` 的 `LR`、`TD`、`TB` 方向、六类节点形状（矩形、圆角、体育场、圆形、菱形、圆柱）、`-->` / `-.->` / `==>` 边与 `|label|`、链式边和 `%%` 注释；严格拒绝不支持语法；确定性分层与绕行布局；输出 `<figure class="mermaid-diagram">` + 内联 `<svg class="mermaid-svg">`，宽图带横向滚动提示且不输出 `id`/`xmlns`/外部引用。
   - `build/scripts/render.py`：注册自定义 `render_fence`，仅当围栏 info 首词为 `mermaid` 时用上述渲染器，解析错误带 Markdown 行号抛出；其他围栏保持默认规则。
   - `build/validators/content_validator.py`：新增 `check_mermaid_diagrams`，可发布内容中的非法 Mermaid 语法报 V5 ERROR，否则 WARNING。
   - `build/validators/artifact_validator.py`：新增残留 `<pre><code class="language-mermaid">` 与缺少 `mermaid-svg` / 节点的 Mermaid figure 检测。
   - `build/assets/css/atlas.css`：Mermaid 图容器滚动、节点/边/标签样式；SVG `width:auto; max-width:100%` 避免窄图放大；宽图取消最大宽度并在容器内滚动。
   - 测试：`test_content.py` 新增 3 个 Mermaid 语法校验用例；`test_build_pipeline.py` 新增渲染器、18 图全量渲染、V5 阻断、V6 未渲染块检测等回归；同步 `test_repository_finalization.py` 与 `test_release_archive.py` 的新哈希与 36 个授权路径断言。
3. **规范产物重建：** 从干净克隆（`947159b`）以固定日期 `2026-12-17T00:00:00Z` 构建 Production HTML，产出 `dist/AI-Engineering-Knowledge-Atlas.html`、`.sha256`、`manifest.json` 并以 `2a047c9` 提交；Public Export 的 `dist/manifest.json` 按公开导出约定将 `provenance` 置为 `null / null`。
4. **文档同步：** 更新 `README.md`、`CHANGELOG.md`、`CODE-LICENSE-MAP.md`（35 → 36 个工程文件，登记 `build/scripts/mermaid.py`）、`docs/license-decision.md`、`docs/html-artifact-policy.md`、`docs/architecture-overview.md`、`docs/repository-guide.md`、`build/README.md`、`reports/browser-verification.json`；新增 `reports/step-3.6.10-standalone-mermaid-rendering-fix-report.md`、本变更记录并更新本目录索引与验证台账。
5. **Public Export 同步：** 将 Source 完整跟踪文件快照同步到公开导出仓库，保持单根提交、通用项目提交身份、无 Remote/Tag/Stash、`manifest.json` provenance 为 `null / null`；公开导出与 Source 的差异仅限该 provenance 字段。

未改写：`releases/v0.1.0-20261215`、`releases/v0.1.0-20261216` 只追加不可变归档；已扫描历史归档，其中不存在 Mermaid 围栏或流程图代码。

## 2. 修改前基线

- 旧基线 `baseline-2026-12-17-b`：Source `main` HEAD `7e78f197fc66733a229780e5807ea0f0ca1899a9`（其中最近代码/规范产物基线为 `2537f1f`，规范 HTML 3,025,073 bytes、SHA-256 `865c2647d8db7a8fe9624fa94e0a3d3b36de865e4a18c015e69d720ef4e0467a`，359 passed / 3 skipped）。
- 本轮修复提交 `947159b99239c088c0a641a616c0641214ed21b3`（代码、测试、文档与报告）；规范产物提交 `2a047c98e990128af8cd74ae1346cd1348feba31`（在干净克隆中构建，provenance 指向 `947159b` 且 `git_dirty: false`）。
- Public Export 基线：`c72e8807f4d7f231805bef2d16980870f1897dc5` 为同步 Source `2a047c9` 后的单根提交快照（462 个跟踪路径，clean）。本记录与台账追加后 Source 与 Public Export 均为 463 个跟踪路径。

## 3. 执行的验证与结果

级别：**L1 + L2 + L3（Public Readiness）**。下表实测在干净 Source `2a047c9` 上执行，并同步在 Public Export 与 clean clone 上复核。

| 台账条目 | 状态 | 结果 |
|---|---|---|
| `diff-review` | Valid | 工作树 clean；变更范围限 Mermaid 渲染、校验、样式、测试、文档、报告与规范产物；`git diff --check` 通过 |
| `hygiene` | Valid | PASS；Source 基线 files considered=462 / scanned=458 / skipped=4；隐私命中 0；规范 HTML sha256 与 `.sha256`、`manifest.json` 一致；Source、Public Export 与 clean clone 均通过 |
| `ledger` | Valid | PASS；entries=16 / baselines=3（当前 `baseline-2026-12-17-c` 与历史归档 a/b） |
| `validate-development` | Valid | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| `validate-validation` | Valid | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| `validate-production` | Valid | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| `pytest` | Valid | 366 passed, 3 skipped（Source、Public Export 与 Public clean clone 一致） |
| `build-reproducibility` | Valid | Source 干净克隆与 Public clean clone 固定日期构建均为 `7575bbd2ec46742b1e4790c49980ed45e6789de3fb319af4df1fd92e0026805a`、3,070,733 bytes，与规范产物一致 |
| `docs-links` | Valid | `test_repository_finalization.py` 16 passed |
| `license-scope` | Valid | `-k license` 3 passed；`CODE-LICENSE-MAP.md` 36 个路径全部存在、无重复，含 `build/scripts/mermaid.py` |
| `clean-clone-build` | Valid | Public clean clone 独立 `.venv`：`pip install -r requirements.txt` 退出码 0；三模式 PASSED；pytest 366 passed / 3 skipped；hygiene PASS；ledger PASS；固定日期构建哈希与规范产物一致 |
| `ci` | Blocked | 尚未配置 GitHub Remote、未 Push，远端 Actions 无运行记录；本地已执行全部等价 CI 检查 |
| `history-privacy` | Valid | Public Export：单根提交、463 个跟踪路径/blob，全部 blob 内容规则命中 0；仅提交元数据中的通用 noreply 占位地址被通用邮箱正则提示 2 条（非个人邮箱，无个人姓名）；`git fsck --full --strict` 通过；无 Remote/Tag/Stash |
| `license-boundary` | Valid | Apache-2.0 与官方文本 SHA-256 一致；36 个工程文件清单一致；Mermaid 第三方包未 vendor/内嵌；CONTENT-RIGHTS / THIRD-PARTY-NOTICES 齐全；Public Export 独立、无私有历史；未做逐篇第三方法律审计（已披露） |
| `standalone-offline` | Valid | Windows Chromium `file://`：18 个 Mermaid figure 均含 SVG、原始 `language-mermaid` 0、11 个宽图可横向滚动并带提示；控制台 0 消息、仅 1 条 `file://` 文档请求；TOC 目标归属正确且滚动至 top=16px、重复 id 0、未渲染表格段落 0；Edge/Firefox/Safari 标记 `not_evaluated` |
| `release-gate` | Not Run | 本次不是正式 Release，未创建 Tag/Release，未执行 D-21 门槛 |

构造与几何核查补充：

- 规范 HTML：121 篇文章、318 个表格、144 个 `<pre>`、18 个 `figure.mermaid-diagram`、18 个 `mermaid-svg`、0 个原始 `language-mermaid`、11 个宽图滚动提示、0 个 `http://` / `https://` 引用。
- 几何自检覆盖全部 18 图：无路径穿过非端点节点、无边标签与节点/其他标签重叠；TD 图 `KA-N-000033` 为 368×714 CSS px；标签字号 10.6–13 CSS px。
- Public Export 合法性：单根提交（`git rev-list --parents -n 1 HEAD` 仅自身）、最终 463 个跟踪路径、`git fsck --full --strict` 通过、无 Remote/Tag/Stash；Source 与 Public Export 差异仅为 `dist/manifest.json` provenance 的 `null / null` 公开约定，HTML 与 `.sha256` 逐字节一致。

## 4. 构建哈希

- 规范产物：`dist/AI-Engineering-Knowledge-Atlas.html`，3,070,733 bytes，SHA-256 `7575bbd2ec46742b1e4790c49980ed45e6789de3fb319af4df1fd92e0026805a`。
- `.sha256` 第二列为 `AI-Engineering-Knowledge-Atlas.html`；`manifest.json` 的 `content_versions` 仍为 `1.0.0: 40` / `1.0.1: 81`，`published_documents 121`、`search_entries 128`，`artifact.bytes` 与哈希已同步为上述新值。
- 旧规范产物（本轮修复前）：3,025,073 bytes，SHA-256 `865c2647d8db7a8fe9624fa94e0a3d3b36de865e4a18c015e69d720ef4e0467a`，已由本轮替换。

## 5. 未解决问题与风险

1. **台账自引用（chicken-egg）：** 本记录与更新后的台账提交会改变 Source/Public Export 的 HEAD；按协议第 5.2 节，`baseline-2026-12-17-c` 的 Valid 条目相对最新 HEAD 变为待重跑（Stale），直到下一工作包重跑并登记新基线。本次未在记录提交后声称 `--require-current-head` 通过；代码与产物的完整实测结果保持在 `2a047c9` / `c72e880` 基线，最终记录提交仅改 `reports/verification/**`，并在最终导出提交上复核测试、校验与卫生。
2. **无远端与未 Push：** Source 与 Public Export 均无 Remote，`ci` 为 Blocked；Push 前需维护者提供 Public GitHub 仓库地址并完成认证。未创建 Tag/Release。
3. **Mermaid 语法子集：** 当前仅支持声明子集（`flowchart` / `graph` 的 `LR`/`TD`/`TB`、六类节点、`-->`/`-.->`/`==>` 与 `|label|`）；`subgraph`、`classDef`、`RL`/`BT` 等会由 V5 阻断。未来引入这类语法前必须扩展解析器与几何测试。
4. **静态图能力：** 输出为静态 SVG，不含 Mermaid.js 交互能力；宽图通过容器横向滚动查看。
5. **浏览器平台覆盖：** 仅实测 Windows Chromium；Edge/Firefox/Safari 未复测并在 `reports/browser-verification.json` 中标记 `not_evaluated`。
6. **第三方内容法律审计：** 按 `THIRD-PARTY-NOTICES.md` 披露未逐篇审计；未发现整篇复制或打包的第三方附件。
7. **Public 提交元数据占位邮箱：** 单根提交 author/committer 元数据使用通用 noreply 占位域地址，被通用邮箱正则提示 2 条，非个人身份；内容 blob 0 命中。

## 6. 对旧验证的影响

- `baseline-2026-12-17-a` 与 `baseline-2026-12-17-b` 全部条目保留为历史记录，不再作为当前状态引用；其失败项与旧缺陷已由本工作包解决。
- `baseline-2026-12-17-c` 取代其成为当前基线；代码、内容与规范产物修复在 Source `2a047c9` 与 Public Export `c72e880` 上重新执行并记录了 L1/L2 与 L3 结果。
- 本记录与台账更新提交后，按规则 `baseline-2026-12-17-c` 的 Valid 条目相对新 HEAD 变为待重跑（Stale），不沿用旧结论声称新 HEAD 已通过；下一工作包应重跑受影响检查并登记新基线。
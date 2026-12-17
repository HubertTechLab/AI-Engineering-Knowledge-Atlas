# Change Record — 已发布内容字符画流程图转 Mermaid、防回归测试、文档与公开导出同步

- **日期：** 2026-12-17
- **工作包：** 将已发布内容中的非 Mermaid 字符画/制表符流程图转换为 Mermaid `flowchart`，重建规范产物，补齐防回归测试与文档，并同步 Public Export
- **台账基线：** `baseline-2026-12-17-d`（Source 代码/内容/文档/测试修复提交 `e794f370dc2377351868d1f0c0661bdc95ebee3e`；Source 规范产物提交 `a8a52780a9be9af8b8b60012583e05713e8b3fcc`，clean；Public 一致性快照提交 `24ed5af5e78cfd1c53ab201e8af4e05caa371e48`，单根提交、clean）

## 1. 目标与变更范围

1. **问题结论与方案：**
   - 非 Mermaid、纯制表符/Unicode 方框与箭头绘制的字符画没有通用 Markdown 图形语义，GitHub 与 Standalone HTML 都只能把它显示为等宽代码块。
   - 逐块人工按原语义改写为 `mermaid` `flowchart`，保留源 Markdown 的 Mermaid 围栏：GitHub 原生渲染；Standalone HTML 仍由既有 `build/scripts/mermaid.py` 在构建期渲染为确定性静态内联 SVG。
2. **内容转换（22 篇内容、23 个代码块 → 23 个 Mermaid 块）：**
   - Topics：`KA-N-000127`、`KA-N-000128`、`KA-N-000129`。
   - Modules：`KA-N-000024`、`025`、`026`、`027`、`028`、`030`、`031`、`037`、`039`、`043`、`044`、`045`、`050`、`064`、`066`、`076`、`086`、`103`、`117`。
   - `KA-N-000076`：原一个字符画块拆为 2 幅 Mermaid（Grid→Block→Warp 层次、寄存器/共享内存/L1-L2/HBM 内存层次），原访存对比文本块改为 GFM 表格（3 行 × 3 列）。
   - `KA-N-000031` 调整 `Pack --> Call` 与 `Pack --> Trim` 声明顺序避免回边穿节点；`KA-N-000066` 由 TD 改 LR 避免回边标签覆盖 `Reward`。
   - 22 篇内容 `content_version: 1.0.0 → 1.0.1`、`updated_at: 2026-12-17`，追加统一 `修订摘要（1.0.1）`；`last_reviewed_at` 不变。内容版本分布更新为 `1.0.0: 18`、`1.0.1: 103`；全仓 Mermaid 图 18 → 41。
3. **测试：**
   - `test_content.py` 新增 `test_published_content_has_no_ascii_art_diagram_code_blocks`（扫描所有已发布 Markdown 非 Mermaid 围栏，禁止残留字符画/制表符流程图代码块）与 `test_published_ascii_diagrams_are_now_mermaid`。
   - 同步 `test_publication.py`（`updated_at` 允许 `last_reviewed_at` 或修订日、版本分布 18/103）、`test_content_batch_1.py`（Batch 1 已转换文件版本 1.0.1）、`test_build_pipeline.py`（全量 Mermaid 围栏统计覆盖 tracks+topics，`source_blocks == 41`）、`test_repository_finalization.py`（41 figures、新哈希）与 `test_release_archive.py`（浏览器证据新哈希）。
4. **规范产物重建：** 在干净克隆（`e794f37`）中以固定日期 `2026-12-17T00:00:00Z` 构建 Production HTML，三件套提交为 `a8a5278`；Public Export 的 `dist/manifest.json` 按公开导出约定将 `provenance` 置为 `null / null`。
5. **文档同步：** 更新 `README.md`、`CHANGELOG.md`、`docs/content-lifecycle-and-review.md`、`docs/architecture-overview.md`、`docs/html-artifact-policy.md`、`build/README.md`、`reports/browser-verification.json`；新增 `reports/step-3.6.11-ascii-art-diagrams-to-mermaid-report.md`、本变更记录并更新本目录索引与验证台账。
6. **Public Export 同步：** 将 Source 完整跟踪文件快照同步到公开导出仓库，保持单根提交、通用项目提交身份、无 Remote/Tag/Stash、`manifest.json` provenance 为 `null / null`；公开导出与 Source 的差异仅限该 provenance 字段。

未改写：`releases/v0.1.0-20261215`、`releases/v0.1.0-20261216` 只追加不可变归档；历史报告与 `reports/step-3.6.10-*` 保留历史事实；README/docs/build README/resources 中的目录树与架构说明块不属于流程图，保留为代码块。

## 2. 修改前基线

- 旧基线 `baseline-2026-12-17-c`：Source `main` HEAD `44d67ca10c4d6c80a6ce6175d324a11f3728b588`，clean；规范 HTML 3,070,733 bytes、SHA-256 `7575bbd2ec46742b1e4790c49980ed45e6789de3fb319af4df1fd92e0026805a`，18 幅 Mermaid 图、318 tables、144 `<pre>`、366 passed / 3 skipped；Public 单根提交 `0faafcb4b7d904ec2c17e65a4532a34b3945bc6f`，463 个跟踪路径。
- 本轮修复提交 `e794f370dc2377351868d1f0c0661bdc95ebee3e`（22 篇内容、测试、文档、证据与 Step 3.6.11 报告）；规范产物提交 `a8a52780a9be9af8b8b60012583e05713e8b3fcc`（干净克隆构建，provenance 指向 `e794f37` 且 `git_dirty: false`）。
- Public Export 一致性快照 `24ed5af5e78cfd1c53ab201e8af4e05caa371e48`：同步 Source `a8a5278` 后的单根提交（464 个跟踪路径，clean）。本记录与台账追加后 Source 与 Public Export 最终为 465 个跟踪路径。

## 3. 执行的验证与结果

级别：**L1 + L2 + L3（Public Readiness）**。下表实测在 Source `a8a5278` 上执行，并将在 Public Export 与 clean clone 上复核。

| 台账条目 | 状态 | 结果 |
|---|---|---|
| `diff-review` | Valid | Source 基线 `a8a5278` 工作树 clean；变更范围限 22 篇已发布内容、测试、文档、报告、浏览器证据与规范产物；`git diff --check` 通过 |
| `hygiene` | Valid | PASS；Source 基线 files considered=464 / scanned=460 / skipped=4；隐私命中 0；规范 HTML sha256 与 `.sha256`、`manifest.json` 一致；Source、Public Export 与 clean clone 均通过 |
| `ledger` | Valid | PASS；entries=16 / baselines=4（当前 `baseline-2026-12-17-d` 与历史归档 a/b/c） |
| `validate-development` | Valid | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| `validate-validation` | Valid | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| `validate-production` | Valid | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| `pytest` | Valid | 368 passed, 3 skipped（Source、Public Export 与 Public clean clone 一致） |
| `build-reproducibility` | Valid | Source 干净克隆（`e794f37`）与 Public clean clone 固定日期构建均为 `b9d62c0664992b65823c527e936f8e021ea56c9f45356c9ba0f8beaab9630334`、3,127,846 bytes，与规范产物一致 |
| `docs-links` | Valid | `test_repository_finalization.py` passed |
| `license-scope` | Valid | `-k license` 3 passed；`CODE-LICENSE-MAP.md` 36 个路径全部存在、无重复（含 `build/scripts/mermaid.py`） |
| `clean-clone-build` | Valid | Public clean clone 独立 `.venv`：`pip install -r requirements.txt` 退出码 0；三模式 PASSED；pytest 368 passed / 3 skipped；hygiene PASS；ledger PASS；固定日期构建哈希与规范产物一致 |
| `ci` | Blocked | 尚未配置 GitHub Remote、未 Push，远端 Actions 无运行记录；本地已执行全部等价 CI 检查 |
| `history-privacy` | Valid | Public Export：单根提交（最终 465 个跟踪路径/blob），全部 blob 内容规则命中 0；仅提交元数据中的通用 noreply 占位地址被通用邮箱正则提示 2 条（非个人邮箱、无个人姓名）；`git fsck --full --strict` 通过；无 Remote/Tag/Stash |
| `license-boundary` | Valid | Apache-2.0 与官方文本 SHA-256 一致；36 个工程文件清单一致；Mermaid 第三方包未 vendor/内嵌；CONTENT-RIGHTS / THIRD-PARTY-NOTICES 齐全；Public Export 独立、无私有历史；未做逐篇第三方法律审计（已披露） |
| `standalone-offline` | Valid | Windows Chromium `file://`：41 个 Mermaid figure 均含 SVG、原始 `language-mermaid` 0、非 Mermaid 字符画代码块 0、13 个宽图可横向滚动并带提示；控制台 0 消息；重复 id 0、原始竖线表格段落 0、表格 319、`<pre>` 121；Edge/Firefox/Safari 标记 `not_evaluated` |
| `release-gate` | Not Run | 本次不是正式 Release，未创建 Tag/Release，未执行 D-21 门槛 |

构造与几何核查补充：

- 规范 HTML：121 篇文章、319 个表格、121 个 `<pre>`、41 个 `figure.mermaid-diagram`、41 个 `mermaid-svg`、0 个原始 `language-mermaid`、13 个宽图滚动提示、0 个 `http://` / `https://` 引用。
- 几何自检覆盖全部 41 图：`problems=0`；节点标签 262、边标签 56，Canvas 文本宽度检查 0 溢出；最大 SVG 1251 × 922，字号统一 13 CSS px。
- 无头 Chrome 对独立渲染图形截图人工查看 `KA-N-000028/031/043/076`（两图）`/127`，节点、标签、箭头与回边完整显示。
- Public Export 合法性：单根提交（`git rev-list --parents -n 1 HEAD` 仅自身）、`git fsck --full --strict` 通过、无 Remote/Tag/Stash；Source 与 Public Export 差异仅为 `dist/manifest.json` provenance 的 `null / null` 公开约定，HTML 与 `.sha256` 逐字节一致。

## 4. 构建哈希

- 规范产物：`dist/AI-Engineering-Knowledge-Atlas.html`，3,127,846 bytes，SHA-256 `b9d62c0664992b65823c527e936f8e021ea56c9f45356c9ba0f8beaab9630334`。
- `.sha256` 第二列为 `AI-Engineering-Knowledge-Atlas.html`；`manifest.json` 的 `content_versions` 为 `1.0.0: 18` / `1.0.1: 103`，`published_documents 121`、`search_entries 128`，`artifact.bytes` 与哈希已同步为新值，provenance 为 `e794f370dc2377351868d1f0c0661bdc95ebee3e` / `git_dirty: false`。
- 旧规范产物（本轮修复前）：3,070,733 bytes，SHA-256 `7575bbd2ec46742b1e4790c49980ed45e6789de3fb319af4df1fd92e0026805a`，已由本轮替换。

## 5. 未解决问题与风险

1. **台账自引用（chicken-egg）：** 本记录与更新后的台账提交会改变 Source/Public Export 的 HEAD；按协议第 5.2 节，`baseline-2026-12-17-d` 的 Valid 条目相对最新 HEAD 变为待重跑（Stale），直到下一工作包重跑并登记新基线。本次未在记录提交后声称 `--require-current-head` 通过；代码与产物的完整实测结果保持在 `a8a5278` / `24ed5af` 基线，最终记录提交仅改 `reports/verification/**`，并在最终导出提交上复核测试、校验与卫生。
2. **无远端与未 Push：** Source 与 Public Export 均无 Remote，`ci` 为 Blocked；Push 前需维护者提供 Public GitHub 仓库地址并完成认证。未创建 Tag/Release。
3. **Mermaid 语法子集：** 当前仅支持声明子集（`flowchart` / `graph` 的 `LR`/`TD`/`TB`、六类节点、`-->`/`-.->`/`==>` 与 `|label|`）；`subgraph`、`classDef`、`RL`/`BT` 等会由 V5 阻断。未来引入这类语法前必须扩展解析器与几何测试。
4. **静态图能力：** 输出为静态 SVG，不含 Mermaid.js 交互能力；宽图通过容器横向滚动查看。
5. **浏览器平台覆盖：** 仅实测 Windows Chromium；Edge/Firefox/Safari 未复测并在 `reports/browser-verification.json` 中标记 `not_evaluated`。
6. **第三方内容法律审计：** 按 `THIRD-PARTY-NOTICES.md` 披露未逐篇审计；未发现整篇复制或打包的第三方附件。
7. **Public 提交元数据占位邮箱：** 单根提交 author/committer 元数据使用通用 noreply 占位域地址，被通用邮箱正则提示 2 条，非个人身份；内容 blob 0 命中。

## 6. 对旧验证的影响

- `baseline-2026-12-17-a`、`baseline-2026-12-17-b`、`baseline-2026-12-17-c` 全部条目保留为历史记录，不再作为当前状态引用。
- `baseline-2026-12-17-d` 取代其成为当前基线；内容、规范产物与文档修复在 Source `a8a5278` 与 Public Export `24ed5af` 上重新执行并记录了 L1/L2 与 L3 结果。
- 本记录与台账更新提交后，按规则 `baseline-2026-12-17-d` 的 Valid 条目相对新 HEAD 变为待重跑（Stale），不沿用旧结论声称新 HEAD 已通过；下一工作包应重跑受影响检查并登记新基线。
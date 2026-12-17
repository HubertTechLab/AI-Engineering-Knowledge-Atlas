# Change Record — HTML 导航与表格渲染修复、Public Repository 就绪与同步

- **日期：** 2026-12-17
- **工作包：** 修复 Roadmap / Standalone HTML 章节跳转与表格渲染缺陷，清理全仓同类问题，补齐校验与回归测试，重建规范产物，更新文档与管理记录，并同步公开导出仓库
- **台账基线：** `baseline-2026-12-17-b`（Source commit `2537f1f79b4a9f3918e3a1755acfcbd90ee7cd3f`，clean；Public 导出 commit `ccb8d9b2e77ac10419187aabe523a69268c62280`，clean）

## 1. 目标与变更范围

解决用户报告的两类严重缺陷并全仓排查同类问题，确保无遗留：

1. **TOC 跳转错误**：点击任意子节点文章的目录项都回到首篇 `00.01 数学与统计`。
   - 根因：`build/scripts/render.py::render_document()` 为每篇文档从 1 重新生成章节锚点 `sec-{section_index}`，121 篇内联到同一 HTML 后产生 121 组重复 `id`；浏览器 fragment 定位恒命中 DOM 中第一个同 `id` 元素。
   - 修复：锚点改为 `sec-{node_id}-{section_index}`（`node_id = frontmatter.canonical_id or path.stem`），保持 `sec-` 前缀；`build/assets/js/atlas.js` 的 `markActive()` 按 `^sec-(KA-N-[0-9]{6})-` 还原模块高亮；`build/assets/css/atlas.css` 为章节增加 `scroll-margin-top: 16px`。
2. **Markdown 表格被渲染为含原始 `|` 的纯文本**：
   - 根因：81 篇 Module 正文共 162 处 4×3 表格缺少 GFM 表头分隔行（`|---|---|---|`），markdown-it 将其解析为普通段落。
   - 修复：补齐 81 篇全部表格分隔行，`content_version` 由 `1.0.0` 升至 `1.0.1` 并追加修订摘要；同步 6 个 Track README 的版本标注为 `1.0.1`；修复 `reports/step-3.6.2-production-log.md`、`reports/step-3.6.5-final-repository-acceptance-report.md` 的表格语法；保留 `reports/step-3.5.5-phase-b-remediation.md` 中合法的 GFM 转义 `\|`。
   - 渲染与样式：`render.py` 新增 `table_open` / `table_close` 规则包裹 `<div class="table-wrap">`，CSS 增加 `.table-wrap` 横向滚动、`table` 最小宽度、斑马纹与单元格换行。
3. **校验与测试防回归**：
   - `build/validators/content_validator.py` 新增 `check_markdown_tables(body)`：忽略围栏代码块，检测缺失分隔行、列数不一致，支持 GFM `\|`，`publishable` 报 error、其余报 warning；修复单行表格导致的 `IndexError`。
   - `build/validators/artifact_validator.py`：`ID_PATTERN` 排除 `data-node-id`，新增全局重复 `id` 检测、逐文章 `<details class="toc">` fragment 目标必须位于当前 `<article>` 内、未渲染表格 `<p>` 检测。
   - 新增/更新回归测试：`test_build_pipeline.py` 7 项、`test_content.py` 2 项，并同步 `test_publication.py`、`test_repository_finalization.py`、`test_release_archive.py` 的版本分布与产物哈希断言。
4. **规范产物重建**：从干净 clone（`4061bbb`）按固定日期构建，得到 `dist/AI-Engineering-Knowledge-Atlas.html`、`.sha256`、`manifest.json`；Public Export 中 `dist/manifest.json` 的 `provenance` 按公开导出约定设为 `null / null`。
5. **文档与报告同步**：更新 `README.md`、`docs/html-artifact-policy.md`、`docs/architecture-overview.md`、`build/README.md`、`docs/content-lifecycle-and-review.md`、`docs/taxonomy-and-canonical-id.md`、`docs/maintenance-and-contribution.md`、`CHANGELOG.md`、`reports/browser-verification.json`；新增 `reports/step-3.6.8-html-navigation-and-table-rendering-fix-report.md` 与 `reports/step-3.6.9-public-repository-readiness-and-sync-report.md`；更新本目录索引。
6. **Public Export 同步**：向独立公开导出仓库 `ai-engineering-knowledge-atlas-public` 同步全部最终 460 个跟踪路径，保持单根提交、通用项目提交身份、无 Remote/Tag/Stash、`manifest.json` provenance 为 `null / null`。

未改写：`releases/v0.1.0-20261215`、`releases/v0.1.0-20261216` 历史只追加不可变归档（其旧锚点问题已在 Step 3.6.9 报告披露，因政策约束不修改历史文件）。

## 2. 修改前基线

- 初始台账基线 `baseline-2026-12-17-a`：Source `main` HEAD `a81ab3fcc1df5f21c2c672ed2b09b8e423bd05aa`，工作树 dirty（109 个已跟踪脏文件），包含进行中的修复与 RCVP 引入。该基线上 `pytest` 与 `build-reproducibility` 为 Failed，其余为 Valid/Not Run。
- 本次修复提交后，Source 干净基线为 `2537f1f79b4a9f3918e3a1755acfcbd90ee7cd3f`；Public 导出基线为 `ccb8d9b2e77ac10419187aabe523a69268c62280`（单根提交，459 个跟踪文件）。随后记录提交追加验证台账/变更记录并对报告计数订正，最终跟踪文件为 460 个。

## 3. 执行的验证与结果

级别：**L1 + L2 + L3（Public Readiness）**。下列实测均在干净 Source S4（`2537f1f…`）与干净 Public P4（`ccb8d9b…`）上完成。

| 台账条目 | 状态 | 结果 |
|---|---|---|
| `diff-review` | Valid | 工作树 clean，无意外删除/覆盖；`git diff --check` 通过 |
| `hygiene` | Valid | PASS；files considered=459 / scanned=455 / skipped=4；隐私命中 0；HTML sha256 与 `.sha256`、`manifest.json` 一致（Source、Public、clean clone 均通过） |
| `ledger` | Valid | PASS；entries=16 / baselines=2（当前 `baseline-2026-12-17-b` 与历史归档 `baseline-2026-12-17-a`） |
| `validate-development` | Valid | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| `validate-validation` | Valid | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| `validate-production` | Valid | PASSED；ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| `pytest` | Valid | 359 passed, 3 skipped（Source S4、Public P4、Public clean clone 一致） |
| `build-reproducibility` | Valid | Source S4 与 Public clean clone 固定日期 Production 构建均为 `865c2647d8db7a8fe9624fa94e0a3d3b36de865e4a18c015e69d720ef4e0467a`、3,025,073 bytes，与规范产物一致 |
| `docs-links` | Valid | `test_repository_finalization.py` 16 passed |
| `license-scope` | Valid | `-k license` 3 passed；`CODE-LICENSE-MAP.md` 35 个路径全部存在、无重复 |
| `clean-clone-build` | Valid | Public clean clone 独立 `.venv`：`pip install -r requirements.txt` 退出码 0；三模式 PASSED；pytest 359 passed / 3 skipped；hygiene PASS；ledger PASS；固定日期构建哈希与规范产物一致 |
| `ci` | Blocked | 尚未配置 GitHub Remote、未 Push，远端 Actions 无运行记录；本地已执行全部等价 CI 检查 |
| `history-privacy` | Valid | Public P4：commits=1、blobs=459，全部 blob 内容规则命中 0；仅提交元数据中的通用 noreply 占位地址被通用邮箱正则提示 2 条（非个人邮箱，无个人姓名）；`git fsck --full --strict` 通过；无 Remote/Tag/Stash；公开导出工作树报告已避免邮箱字面量，确保卫生扫描 0 命中 |
| `license-boundary` | Valid | Apache-2.0 与官方文本 SHA-256 一致；35 个工程文件授权清单一致；CONTENT-RIGHTS / THIRD-PARTY-NOTICES 齐全；Public Export 独立、无私有历史；未做逐篇第三方法律审计（已披露） |
| `standalone-offline` | Valid | Windows Chromium HTTP 与 `file://` 验证：TOC 定位到目标文章章节、侧栏高亮正确、重复 id 0、原始竖线表格段落 0、3 个表格正常渲染；离线无外部资源请求、控制台 0 脚本错误；Edge/Firefox/Safari 标记 `not_evaluated` |
| `release-gate` | Not Run | 本次不是正式 Release，未创建 Tag/Release，未执行 D-21 门槛 |

其他核查结果：

- 121 篇 Published（118 Module + 3 Topic）、7 Track、128 条搜索条目、129 个节点；内容版本分布 `1.0.0`: 40、`1.0.1`: 81。
- 规范 HTML：121 篇文章、318 个表格、162 个代码块/`pre`，重复 `id` 0，未渲染表格段落 0。
- 全仓 373 个 `.md` 文件扫描：表格语法问题 0。
- Public Export 合法性：单根提交（`git rev-list --parents -n 1 HEAD` 仅自身）、最终 460 个跟踪路径、`git fsck --full --strict` 退出码 0、无 Remote/Tag/Stash、无仅存在于 Public 的额外文件。
- Source 与 Public Export 的差异仅为 Public 的 `dist/manifest.json` provenance 置 `null / null`（公开导出约定），HTML 字节与 `.sha256` 逐字节一致。

## 4. 构建哈希

- 规范产物：`dist/AI-Engineering-Knowledge-Atlas.html`，3,025,073 bytes，SHA-256 `865c2647d8db7a8fe9624fa94e0a3d3b36de865e4a18c015e69d720ef4e0467a`。
- `.sha256` 第二列为 `AI-Engineering-Knowledge-Atlas.html`；`manifest.json` 的 `content_versions` 为 `1.0.1: 81` / `1.0.0: 40`。
- 旧规范产物（修复前）：2,884,339 bytes，SHA-256 `1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`，本工作包已替换。

## 5. 未解决问题与风险

1. **台账自引用（chicken-egg）**：本记录与更新后的台账本身作为后续提交进入 Git 后，HEAD 将从已验证的 S4/P4 前移。按协议第 5.2 节，台账中 `Valid` 条目的基线将不再等于最新 HEAD，`check_verification_ledger.py --require-current-head` 在记录提交后预期提示 `Stale`，直到下一工作包重跑并登记新基线。本次未在记录提交后声称 `--require-current-head` 通过；S4/P4 的完整实测结果保持不变，记录提交仅改动 `reports/verification/**`。
2. **无远端与未 Push**：Source 与 Public Export 均无 Remote，`ci` 为 Blocked；Push 前需维护者提供 Public GitHub 仓库地址并完成认证。未创建 Tag/Release。
3. **历史归档旧锚点**：`releases/v0.1.0-20261215` 与 `releases/v0.1.0-20261216` 按只追加不可变政策保留，不修改其历史 HTML；当前规范阅读器已修复，旧归档不作为当前阅读产物。
4. **浏览器平台覆盖**：仅实测 Windows Chromium（HTTP 与 `file://`）；Firefox、Safari、Edge 未复测并在 `reports/browser-verification.json` 中标记 `not_evaluated`。
5. **第三方内容法律审计**：按 `THIRD-PARTY-NOTICES.md` 披露未逐篇审计；当前未发现整篇复制或打包的第三方附件。
6. **Public 提交元数据占位邮箱**：单根提交 author/committer 元数据使用通用 noreply 占位域地址，被通用邮箱正则提示 2 条，非个人身份；内容 blob 0 命中。

## 6. 对旧验证的影响

- `baseline-2026-12-17-a` 上的全部条目因 HEAD 与工作树变化已失效，不再作为当前状态引用；保留该基线作为历史记录，并在台账笔记中说明其 Failed 项已由本工作包解决。
- `baseline-2026-12-17-b` 取代其为当前基线；S4/P4 上重新执行并记录了 L1/L2 与 L3 结果。
- 本记录与台账更新提交后，按规则 `baseline-2026-12-17-b` 的 Valid 条目相对新 HEAD 变为待重跑（Stale），不沿用旧结论声称新 HEAD 已通过；下一工作包应重跑受影响检查并登记新基线。
# Step 3.5.6 — Pilot Preview Readiness Assessment（P7 最终实施与验收报告）

- **日期：** 2026-12-15
- **基线：** D-20～D-27 Revised Decision Baseline（用户已批准实施，**未批准发布**）
- **Atlas Version：** 0.1.0（未变更）
- **Release Type：** preview
- **Production 产物：** 349 251 B / `16fe1849db487999bab69684a304d57be2888811d328a6ac95348a74b8953c78`
- **分发包：** `AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip`，108 337 B / `681b5176d52a27c1e12499ec5931d3879ab1e6b6ab9281b0ef7ddd2642f35302`
- **本次结论：** **Conditional Go（Pilot Preview，10 篇）**，附带 3 项生效条件；**No-Go（Atlas 1.0 完整版）**；**Deferred（D-16 加密包）**

---

## 1. 摘要

Step 3.5.6 的授权实施已按 P0→P7 完成。本轮交付的是**发布治理基础设施**，不是一次发布：版本语义从"概念重叠"收敛为单一来源、Manifest 升到 v2 并受 Schema 约束、发布产物第一次拥有只追加归档和仓库外独立备份、分发包可一次产出并双层校验、发布资格由脚本逐项检查并留证、回滚/勘误/热修有了书面流程。

关键事实：

- **十篇已发布内容、Production 产物字节、Taxonomy Baseline、D-13/D-14/D-17/D-19 全部未变**；Production HTML 哈希与 Phase B 完全一致（`16fe1849…3c78`）。
- **全量测试 194 passed**，`build/tests` 中无任何 `skip` / `xfail`。
- **发布门槛判定 `PASS WITH LIMITATIONS`**：9 项 PASS、1 项 WARN（Firefox / Safari 未实测）。
- **未创建 Release Tag、未创建正式 Release Record、未对外投递、未加密、未宣布 Production Ready。**

---

## 2. 实施总结与实际顺序

| 阶段 | 计划内容 | 实际结果 |
|---|---|---|
| P0 | Registry 版本语义核对 | 完成；新增 `governance/registry-version-semantics.md`，10 行字段映射；**未改任何版本值** |
| P2 | Manifest v2 与 Release Notes 模板 | 完成；Schema + 构建期校验 + 8 个测试 |
| P1 | 发布归档与独立备份 | 完成；首个候选条目 + `index.json` + 仓库外备份 + 恢复验证 + 干净检出校验 |
| P4 | ZIP 打包与用户文档 | 完成；未加密 ZIP、双层哈希、拒绝覆盖 |
| P3 | 发布门槛 | 完成；10 项门槛脚本 + 逐项证据 JSON |
| P5 | 浏览器兼容性 | Chrome、Edge 实测通过；Firefox、Safari `not_evaluated` |
| P6 | 回滚/勘误/热修流程 | 完成；`releases/RELEASE-PROCESS.md` |
| P7 | 最终验收报告 | 本文件 |

**与批准顺序的偏差（需记录）**：实际执行顺序为 P0 → **P2** → P1 → P4 → P3 → P5 → P6 → P7，即把 P2（Manifest v2）提到 P1（归档）之前。

- 原因：P1 的归档条目要把 `manifest.json` 作为归档件之一。若先归档再改 Manifest 契约，首个归档条目里会永久留着一份 v1 Manifest，与 D-22 要求的 v2 契约并存，形成"归档内容与当前契约不一致"的历史包袱。
- 影响：无负面。依赖关系（P2 依赖 P0、P1 依赖 P0）仍然满足；P3/P4 依赖 P1、P2 也仍然满足。批准文档中 P2 标注的依赖是 "P0"，并未声明必须在 P1 之后，故该调整不改变任何已批准决策。
- 结论：首个归档条目的 `manifest_version` 即为 `2.0`，不存在 v1/v2 混装问题。

---

## 3. D-20～D-27 对照表

| 决策 | 落地物 | 证据 | 状态 |
|---|---|---|---|
| D-20 版本分层语义 | `governance/registry-version-semantics.md`、`config/atlas.yaml` 注释、`release.release_type` | 字段映射表 10 行；`release.release_type: "preview"` | 已实施；R-1（`registry_version` 升 1.1.0）待批准 |
| D-21 发布资格门槛 | `build/scripts/release_gate.py` | 10 项门槛，`PASS WITH LIMITATIONS`，`dist/reports/release-gate.json` | 已实施 |
| D-22 Manifest v2 与 Release Notes | `schemas/manifest.schema.json`、`release.py`、`releases/_template/release-notes.md` | 构建期 Schema 校验；8 个治理测试 | 已实施 |
| D-23 默认分发包 | `build/scripts/package.py`、`dist/AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip` | 5 个文件、未加密、双层 SHA-256、回读校验 | 已实施 |
| D-24 加密暂缓 | `config/build.yaml` 的 `encrypted_archive: false` / `deferred` | 未生成任何加密包；Release Notes 明示未加密 | 保持暂缓 |
| D-25 归档与完整性 | `releases/`、`release_archive.py`、仓库外 `releases-backup/`、`.gitattributes` | 条目哈希 + 恢复往返 + 干净检出 `verify` 通过 | 已实施 |
| D-26 终端用户文档 | `开始使用.txt`、`release-notes.md`（归档内 + 模板） | 门槛第 8 项逐节检查 | 已实施 |
| D-27 回滚/勘误/热修 | `releases/RELEASE-PROCESS.md` | 状态流转、撤回、hotfix、泄露处置、哈希追踪 | 已实施 |

未触碰项（逐项确认）：Atlas Version 仍 0.1.0；无 Git tag；无正式 Release Record；十篇 Frontmatter 未改；`registry/nodes.yaml`、`registry/taxonomy.yaml` 未改版本值；D-13/D-14/D-17/D-19 未改；公开字段范围未扩大。

---

## 4. Registry Version 字段映射（P0 结果）

| 字段 | 位置 | 当前值 | 语义 |
|---|---|---|---|
| `atlas_version` | `config/atlas.yaml` | 0.1.0 | 唯一对外发布版本 |
| `roadmap_version` | `config/atlas.yaml` | 1.1 | 路线图基线版本 |
| `node_specification_version` | `config/atlas.yaml` | 1.1 | 节点数据规范版本 |
| `registry_version` | `config/atlas.yaml` | 1.0.0 | **整个 Registry 数据集**的版本 |
| `registry_schema_version` | `config/atlas.yaml` | 1.0 | Registry 数据结构规范版本 |
| `content_template_version` | `config/atlas.yaml` | 1.0 | 内容模板版本 |
| `taxonomy_version` | `registry/taxonomy.yaml` | 1.1 | **分类体系**版本 |
| `version`（节点记录级） | `registry/nodes.yaml` 每条记录 | 1.0.0 | 单条 Knowledge Node 记录版本 |

核实结论：

1. `registry/nodes.yaml` 顶层**没有** `version` 字段；此前报告中出现的"Registry 1.1"是把 `taxonomy_version` 误读为 Registry 版本，属**口径错误**，不是数据冲突。
2. 八个版本标识各自只有一个来源，`build.py` 从 `config/atlas.yaml` 与 `registry/taxonomy.yaml` 读取，不存在硬编码副本；`test_release_governance.py` 对"单一来源"和"Manifest 与来源一致"加了断言。
3. 待批准：`registry_version` 是否随 `taxonomy_version` 升到 `1.1.0`（R-1）。本轮按"不擅自改版本"处理，`registry_version` 保持 `1.0.0`。

---

## 5. Manifest v2 示例与 Schema

`schemas/manifest.schema.json`（JSON Schema 2020-12，`additionalProperties: false`）约束以下结构，构建时若字段缺失或类型不符直接失败（下例为 `dist/manifest.json` 的真实片段，仅截断 `coverage.included_node_ids`）：

```json
{
  "manifest_version": "2.0",
  "release": {
    "atlas_version": "0.1.0",
    "release_type": "preview",
    "roadmap_version": "1.1",
    "node_specification_version": "1.1",
    "registry_version": "1.0.0",
    "registry_schema_version": "1.0",
    "taxonomy_version": "1.1",
    "content_template_version": "1.0",
    "mode": "production",
    "build_date": "2026-12-15T13:59:00Z",
    "build_id": "production-0.1.0-20261215T135900Z"
  },
  "content": {
    "published_documents": 10,
    "published_modules": 7,
    "published_topics": 3,
    "unpublished_modules": 111,
    "content_versions": { "1.0.0": 10 }
  },
  "provenance": { "git_commit": "f38dda2…", "git_dirty": true },
  "build": {
    "tool": "build.py",
    "tool_versions": { "python": "3.13.16", "PyYAML": "6.0.2", "jsonschema": "4.23.0", "markdown-it-py": "3.0.0", "Jinja2": "3.1.4" },
    "source_validation": { "ERROR": 0, "CRITICAL": 0, "WARNING": 0, "INFO": 2 }
  },
  "coverage": {
    "tracks": 7,
    "modules_total": 118,
    "modules_with_content": 7,
    "search_entries": 128,
    "included_node_ids": ["KA-N-000026", "…", "KA-N-000129"],
    "excluded_node_ids": []
  },
  "artifact": {
    "filename": "AI-Engineering-Knowledge-Atlas.html",
    "bytes": 349251,
    "sha256": "16fe1849…3c78",
    "encoding": "utf-8",
    "standalone": true,
    "embedding": ["css", "javascript", "search-index"]
  },
  "validation": { "source_v1_v5": "passed", "artifact_v6": "passed" },
  "notes": []
}
```

与 v1 的关键差异：版本标识逐项分列；删除含糊的 `release.schema_version`；内容统计按 Frontmatter 的 `content_status == "Published"` 统计（与构建模式无关，因此三种模式的统计口径一致）；新增 Git provenance。测试覆盖"无重复概念字段""统计真实""provenance 存在"。

---

## 6. 发布归档与恢复验证（P1）

归档结构：

```text
releases/
├── index.json                       # 只追加索引（index_version 1.0）
├── README.md                        # 归档规则与当前条目说明
├── RELEASE-PROCESS.md               # 回滚 / 勘误 / 热修流程
├── _template/{release-notes.md,start-here.txt}
└── v0.1.0-20261215/
    ├── AI-Engineering-Knowledge-Atlas.html   349 251 B  16fe1849…3c78
    ├── manifest.json                         4a25ca45…bd57
    ├── release-notes.md
    ├── 开始使用.txt
    ├── build-record.json
    └── SHA256SUMS.txt
```

首条目身份：`status=candidate`、`identity="Step 3.5.5 Phase B production pilot build; not a published release"`、`origin=built`。它记录的是 Phase B 的既有产物，**不追认为已发布 Release**。

规则落实：`create` 拒绝覆盖同名目录；`index.json` 只追加；`verify` 逐条比对 `SHA256SUMS.txt`（`LISTED_FILES` 不含自身）；`status` 枚举 `candidate|released|superseded|withdrawn`。

备份与恢复证据：

- 独立备份（仓库外）：独立备份目录，1 个条目 + `backup-record.json`，备份索引 SHA-256 `2ce8ac41…45eb`。
- 恢复验证：`restore` 到临时目录，恢复件 SHA-256 `16fe1849…3c78` 与原件一致。

**换行保真问题与修复（本轮额外发现）**：归档目录里是 CRLF 字节，而仓库 `.gitattributes` 的 `* text=auto eol=lf` 会在 checkout 时把 CRLF 转成 LF，导致干净克隆里 `SHA256SUMS.txt` 全部失效——归档"可恢复"会退化为"恢复后不可校验"。修复方式：追加 `releases/** -text -diff` 与 `reports/browser-evidence/** binary`，让归档目录不参与任何换行转换。

修复后的验证（`git worktree add --detach` 到 `%TEMP%`，模拟干净检出）：

```text
archive verified: 1 entr(y/ies)
  v0.1.0-20261215  candidate  16fe1849db487999bab69684a304d57be2888811d328a6ac95348a74b8953c78
克隆中的 HTML: 349251 B / 16fe1849db487999bab69684a304d57be2888811d328a6ac95348a74b8953c78
```

---

## 7. ZIP 打包与完整性（P4）

| 项 | 值 |
|---|---|
| 文件名 | `AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip`（ASCII 命名） |
| 大小 | 108 337 B |
| SHA-256 | `681b5176d52a27c1e12499ec5931d3879ab1e6b6ab9281b0ef7ddd2642f35302` |
| 压缩 | ZIP / DEFLATE level 9（标准 zipfile，无第三方解压工具依赖） |
| 加密 | 否（`encrypted: false`，D-24） |
| 内含 | HTML、`manifest.json`、`开始使用.txt`、`release-notes.md`、`SHA256SUMS.txt` |
| 内层哈希 | HTML 349 251 B / `16fe1849…3c78` |

保护机制：打包前校验 manifest 记录的 HTML 哈希；拒绝覆盖已存在的 zip；打包后回读每个条目重新计算哈希并与 `SHA256SUMS.txt` 比对；额外输出 sidecar `.sha256`。中文文件名在 zip 内保留（用 .NET `ZipFile` 读取确认）。

---

## 8. 终端用户文档（D-26）

`开始使用.txt` 覆盖：下载与解压、如何打开 HTML、导航与搜索用法、当前内容覆盖范围、灰色未发布节点的含义、离线要求、常见问题与故障排查、反馈渠道。`release-notes.md` 覆盖：发布日期与版本类型、内容覆盖、新增修改、Taxonomy 变化、已验证环境、完整性信息、已知限制（含 Firefox/Safari 未实测、未加密）、升级与旧版本处理。

文档面向普通用户：不需要 Python、Git、开发环境或本地服务器，双击 HTML 即可离线使用。门槛第 8 项对这些章节做存在性与内容检查。

---

## 9. Release Eligibility Gate 结果（P3，D-21）

`python build\scripts\release_gate.py --version v0.1.0-20261215 --package dist\…-preview.zip` → `PASS WITH LIMITATIONS`

| # | 门槛 | 结果 | 证据摘要 |
|---|---|---|---|
| 1 | 三模式 V1–V6 | PASS | development / validation / production 全部 PASSED |
| 2 | 全量测试、无未解释 skip/xfail | PASS | 194 passed；`build/tests` 无 skip/xfail 标记 |
| 3 | 确定性重建 | PASS | 同 build_date 重建得同一 SHA-256 `16fe1849…3c78` |
| 4 | Manifest 与产物一致 | PASS | 349 251 B、哈希一致、manifest v2.0 |
| 5 | 内容披露 | PASS | 10 篇（7 Module + 3 Topic）、111 未发布 Module |
| 6 | 归档校验 | PASS | `v0.1.0-20261215` 校验通过，`status=candidate` |
| 7 | 版本语义 | PASS | atlas 0.1.0 / registry 1.0.0 / taxonomy 1.1 / node spec 1.1 |
| 8 | 用户文档 | PASS | release-notes 与 开始使用 章节齐备 |
| 9 | 浏览器兼容 | **WARN** | 已验证 Chrome、Edge；Firefox、Safari 未实测并在 Release Notes 披露 |
| 10 | 分发包 | PASS | 108 337 B、`681b5176…5302`、未加密 |

唯一 WARN 已按 D-21 的要求记录理由（环境不具备）、影响（部分桌面浏览器未经实机验证）与披露方式（Release Notes 已知限制）。**没有把未实测平台写成"已支持"。**

---

## 10. 浏览器兼容性（P5）

| 环境 | 版本 | 方法 | 结果 |
|---|---|---|---|
| Chrome Desktop | 158.0.8127.38 | DevTools MCP 全量交互 | 通过：10 篇文章、10 个徽章、`data-content-status` 全为 `Published`、111 个 `nav-missing`、26 张表、35 个代码块、0 外链、搜索"终止条件"命中 127/026、`#KA-N-000026` / `#KA-N-000129` 锚点 `scrollTop=0`、控制台 0 消息、网络仅 1 条 `file://` 200 |
| Edge Desktop | 158.0.4370.61 | 无头截图 | 通过：渲染正常、中文排版正确、徽章不含 priority/depth 字段 |
| Firefox Desktop | — | — | `not_evaluated`（未安装） |
| Safari macOS | — | — | `not_evaluated`（无 macOS 环境） |

证据：`reports/browser-verification.json`、`reports/browser-evidence/edge.png`（174 670 B）。

方法论限制（如实记录）：Edge 的 `--dump-dom` 在两种 headless 模式下均返回 0 字节，因此 Edge 使用截图核验而非 DOM 断言；Chrome 的锚点跳转带平滑滚动，测量需等待 ≥1.5 s 才能读到 `scrollTop=0`。这些不改变"已渲染、已可离线打开"的结论，但说明 Edge 的断言强度低于 Chrome。

---

## 11. 回滚 / 勘误 / 热修（P6，D-27）

`releases/RELEASE-PROCESS.md` 规定：Release 状态 `candidate → released → superseded / withdrawn`；同版本产物禁止静默替换，任何修改必须产生可追溯的新版本；撤回时保留历史归档并标记状态；Hotfix 必须附修复内容、影响范围、根因与新的 SHA-256；内容事实性修正需重新走内容审核；未发布内容或敏感信息泄露时优先撤回分发并启动事件处置，不以固定时限替代安全处理；重建件必须标注 `origin=reconstructed`。

---

## 12. 全量测试与校验结果

| 项 | 结果 |
|---|---|
| pytest（`build/tests`） | **194 passed**（≈18 s） |
| 新增测试文件 | `test_release_governance.py`（8）、`test_release_archive.py`（9） |
| skip / xfail | 0 |
| V1–V6 development | PASSED |
| V1–V6 validation | PASSED |
| V1–V6 production | PASSED |
| 归档 `verify` | 通过（含干净检出场景） |
| 打包回读校验 | 通过 |

---

## 13. Git 提交记录与工作树状态

本轮新增提交（线性历史，无 amend / rebase / squash / force push）：

```text
f38dda2  docs(report): add Step 3.5.6 production readiness review
236789e  docs(governance): document registry version semantics (P0 / D-20)
7c36dec  feat(release): manifest v2 with schema validation (P2 / D-22)
84adcc2  feat(release): append-only release archive with backup (P1 / D-25)
cb01355  feat(release): distribution packaging and eligibility gate (P4 / P3)
94f38d0  test(release): cover archive, packaging and gate (P3 / P4)
9fe8d12  docs(report): record browser compatibility verification (P5)
c80b803  build(git): keep release archives byte-for-byte through checkout
```

本报告的提交哈希见 `git log -1 --format=%H -- reports/step-3.5.6-pilot-preview-readiness.md`。

工作树：提交完成后 `git status --porcelain` 为空；`dist/` 按既有 `.gitignore` 保持忽略（构建产物不入库，归档件入 `releases/`）。

---

## 14. 剩余风险与已知限制

1. **Firefox / Safari 未实测**（WARN）。在补齐实测前，这两个平台的兼容性不能对外声称"已支持"。
2. **加密未实现**（D-24 保持暂缓）。分发包可被任意转发，没有任何 DRM 或复制保护。
3. **归档条目的 provenance 为 `f38dda2` + `git_dirty: true`**：归档发生在 P0/P2/P1 提交之前，manifest 如实记录当时的 HEAD 与脏工作树。产物字节本身与已提交的归档件一致（干净检出 `verify` 通过），但正式 Release 的归档应在提交后创建，以获得干净 provenance。本轮不修改归档内容（append-only）。
4. **`registry_version` 仍为 1.0.0**，与 `taxonomy_version` 1.1 的对应关系（R-1）待批准；批准后需一次显式的版本升版动作，并重算受影响的产物哈希。
5. **归档件含 CRLF**：为 Windows 用户用记事本打开中文说明保留，代价是跨平台 diff 不友好（已用 `-text -diff` 声明）。
6. **单一维护者场景**：`index.json` 的冲突合并没有自动化，多人同时归档需人工协调。
7. **构建可复现依赖固定 `--build-date`**：不同时间戳会产生不同哈希，复现必须复用 `build-record.json` 里的 `build_date`。

---

## 15. 最终建议

**Conditional Go — Pilot Preview（10 篇）**

生效条件（全部满足后方可创建正式 Release Record 并对外投递）：

1. 用户明确批准发布（本轮未获授权，未执行任何投递动作）。
2. Firefox 与 Safari 完成实机核验，或将 WARN 以"未验证"措辞固定写入 Release Notes 并由用户接受。
3. 正式归档条目在全部提交完成后创建，`git_dirty=false`，并按 D-25 保留独立备份。

**No-Go — Atlas 1.0 完整版**：111 个 Module 仍为未发布状态，内容覆盖不具备 Stable Release 资格；具体覆盖率门槛需另行批准。

**Deferred — 加密分发包**：D-16 继续暂缓，未生成任何加密包。

以上建议不构成发布授权。等待用户审批后方可进入发布动作。

---

**End of P7 Report**
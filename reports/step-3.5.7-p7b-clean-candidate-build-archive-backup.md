# Step 3.5.7 — P7-B Clean Candidate Build, Archive & Backup Verification Report

- **日期：** 2026-12-16
- **状态：** 已执行，提交用户与 ChatGPT 审查；**不代表正式发布**
- **前置：** D-20～D-28；Step 3.5.7 P7-A 已 Accepted；`registry_version: 1.1.0` 已生效
- **当前候选：** `v0.1.0-20261216`（`status: candidate`，Atlas `0.1.0` / `preview`）
- **最终候选资格建议：** **具备提交验收条件（PASS WITH LIMITATIONS）**；仍需用户决定是否接受 Pilot Preview 最终候选资格及是否另行授权正式投递

---

## 1. 治理文档同步结果（P7-B-A）

| 文件 | 变更 | 提交 |
|---|---|---|
| `governance/release-policy.md` | Registry Version 定义对齐 D-28.2 宽口径（Nodes / Relationships / Resources / Resource Links / Taxonomy Events；纯格式调整不触发；与 Registry Schema Version 独立）；删除“加密 ZIP / 7z + 密码独立渠道”旧现行表述，明确默认未加密 ZIP（D-23）、加密按 D-16 / D-24 延期、无 DRM；补齐 D-21 / D-22 / D-25 口径 | `0f43f0d926da215b7a032ecb6ef8e32599b9367c` |
| `releases/_template/start-here.txt` | 浏览器支持改为显式占位符（已验证 / 未实测分别填写），不再默认声称 Firefox、Safari 可用；“右侧本页目录”更正为“上方” | `167bee8671919e18ebdd66e82efdffe69d74ad45` |
| `README.md` | 当前阶段/状态更新为 P7-B 候选；§6 移除“加密推迟至 Step 3.5.6”“Phase B 待验收”等陈旧表述，补 D-20～D-28 口径与未完成清单 | `9f1abc2f7f3b9fbfc3a5ae884a62df0e80314ecb` |
| `CHANGELOG.md` | 新增 Step 3.5.7 P7-B 条目（治理同步、干净构建、归档、ZIP、备份恢复、Release Gate） | `9f1abc2f7f3b9fbfc3a5ae884a62df0e80314ecb` |
| `releases/README.md` | 目录树与“当前条目”表加入 `v0.1.0-20261216` | `9f1abc2f7f3b9fbfc3a5ae884a62df0e80314ecb` |
| `build/README.md`、`build/config/production.yaml`（仅注释） | 加密包表述更新为 D-16 / D-24 延期、默认未加密 ZIP；未改任何配置值 | `9f1abc2f7f3b9fbfc3a5ae884a62df0e80314ecb` |
| 文档库 `01-决策记录/项目决策记录.md`（仓库外，不进 Git） | 追加 §12.8 D-28 四项决策、P7-A 实施记录与 P7-B 待办；P7-B 报告副本将同步至 `05-验证记录/` | — |

历史报告与旧归档保持原样，未回改。`releases/RELEASE-PROCESS.md` 未发现与现行规则冲突，未修改。

## 2. 最终版本映射

| 版本标识 | 值 | 本轮是否变化 |
|---|---|---|
| Atlas Version | `0.1.0` | 否 |
| Release Type | `preview` | 否 |
| **Registry Version** | **`1.1.0`** | P7-A（D-28）已由 `1.0.0` 升版；本轮写入候选 Manifest 与归档 |
| Registry Schema Version | `1.0` | 否 |
| Taxonomy Version | `1.1` | 否 |
| Roadmap Version | `1.1` | 否 |
| Node Specification Version | `1.1` | 否 |
| Content Template Version | `1.0` | 否 |
| Node Record Version（`nodes.yaml` `version`） | `1.0.0` | 否 |
| 文档 Content Version（十篇） | `1.0.0` | 否 |

配置来源 `config/atlas.yaml` 与候选 `manifest.json` 的 `release` 字段逐项一致；`taxonomy_version` 与 `registry/taxonomy.yaml` 一致。

## 3. Git 起点、终点与提交哈希

- **本轮构建起点：** `0f43f0d926da215b7a032ecb6ef8e32599b9367c`（`docs(governance): align release policy with D-28 registry scope and D-24 encryption deferral`），构建时工作树干净；Manifest v2 `provenance.git_commit = 0f43f0d…`，`git_dirty = false`。
- **本轮提交链（线性，无 amend / rebase / squash / force push，无 Tag）：**

| 顺序 | Commit Hash | 日期（+08:00） | 主题 |
|---|---|---|---|
| 1 | `0f43f0d926da215b7a032ecb6ef8e32599b9367c` | 2026-12-16T15:11:21 | `docs(governance): align release policy with D-28 registry scope and D-24 encryption deferral` |
| 2 | `3d787c5d47fb5cffc11a99aac623b5981ad1c0bb` | 2026-12-16T15:14:59 | `docs(evidence): re-verify browser compatibility on P7-B candidate artifact` |
| 3 | `167bee8671919e18ebdd66e82efdffe69d74ad45` | 2026-12-16T15:15:56 | `docs(release): leave browser support as explicit placeholder in start-here template` |
| 4 | `9f1abc2f7f3b9fbfc3a5ae884a62df0e80314ecb` | 2026-12-16T15:18:52 | `docs(release): add v0.1.0-20261216 candidate archive and sync P7-B docs` |
| 5 | 本报告提交（见 Git 历史） | 2026-12-16 | `docs(report): submit P7-B clean candidate build, archive and backup report` |

- 提交 1～4 后 `git status --porcelain` 为空；本报告提交后工作树干净；无未提交文件、无 Tag。
- 干净检出验证：用 `git worktree add --detach` 在临时目录检出 HEAD 并运行 `release_archive.py verify`，2 个条目均校验通过（新条目 `160d7b04…b33c`），随后移除临时 worktree。

## 4. 全量测试与 V1–V6 三模式结果

- **pytest：** `194 passed in 20.61s`；`build/tests` 中无 `skip/skipif/xfail` 标记（Release Gate 自动扫描确认）。本轮未删除测试、未放宽断言、未新增测试；仅把浏览器证据固定哈希断言更新为新候选 HTML 哈希 `160d7b04…b33c`（旧证据保留在 Git 历史）。
- **V1–V6 校验：**

| 模式 | ERROR | CRITICAL | WARNING | INFO | 结果 |
|---|---|---|---|---|---|
| development | 0 | 0 | 0 | 1 | PASSED |
| validation | 0 | 0 | 0 | 1 | PASSED |
| production | 0 | 0 | 0 | 2 | PASSED |

INFO 为既有的“module documents present: 7/118”和 production 的“111 modules have no document yet … omitted”。

- **Manifest v2 Schema：** `dist/manifest.json` 通过 `schemas/manifest.schema.json` 校验；`release.registry_version = "1.1.0"`，`manifest_version = "2.0"`。

## 5. Production HTML、Manifest、ZIP 大小与 SHA-256

| 产物 | 路径 | 大小 | SHA-256 |
|---|---|---|---|
| Production HTML | `dist/AI-Engineering-Knowledge-Atlas.html`（同 `releases/v0.1.0-20261216/AI-Engineering-Knowledge-Atlas.html`） | 349 251 B | `160d7b04d4a9bef3580c5ef2221491b5fecfcce428a1fa3a0a16521ba121b33c` |
| Manifest v2 | `dist/manifest.json`（同归档 `manifest.json`） | 1 937 B | `e4e549c88326d0683bf136384b275e09a67ffc8edca0bdf5fb9a39cc8be39046` |
| 未加密 ZIP | `dist/v0.1.0-20261216/AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip` | 108 958 B | `4077e165d30c311bf68a31658d6b0833879033d59203184a84469aadb10686f4` |
| ZIP sidecar | 同上 `.zip.sha256` | 117 B | 内容 `4077e165…86f4  AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip` |

- 构建身份：`build_date 2026-12-16T07:10:00Z`，`build_id production-0.1.0-20261216T071000Z`。
- ZIP 采用未加密 DEFLATE 9，含 5 个文件：`AI-Engineering-Knowledge-Atlas.html`、`manifest.json`、`开始使用.txt`、`release-notes.md`、`SHA256SUMS.txt`；`zipfile.testzip()` 返回 `None`，打包后回读校验通过。
- **未覆盖旧产物：** 旧 ZIP `dist/AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip` 仍为 108 337 B / SHA-256 `681b5176d52a27c1e12499ec5931d3879ab1e6b6ab9281b0ef7ddd2642f35302`；旧归档 `releases/v0.1.0-20261215/` 的 HTML 仍为 `16fe1849…3c78`、manifest 仍如实保留 `registry_version: 1.0.0`。

## 6. 新归档条目与 index 记录（P7-B-C）

- 新条目路径：`releases/v0.1.0-20261216/`
  - `AI-Engineering-Knowledge-Atlas.html`（349 251 B）
  - `manifest.json`（1 937 B）
  - `release-notes.md`（3 623 B）
  - `开始使用.txt`（3 258 B）
  - `build-record.json`（983 B）
  - `SHA256SUMS.txt`（437 B）
- `build-record.json`：`version v0.1.0-20261216`，`status candidate`，`identity "P7-B clean candidate build after D-28 (registry_version 1.1.0); not a published release"`，`git_commit 0f43f0d…`，`archived_at 2026-12-16T07:16:10Z`，`artifact.origin built`。
- `releases/index.json` 由 1 条追加为 2 条：既有 `v0.1.0-20261215` 条目未修改；新条目记录 `atlas_version 0.1.0`、`release_type preview`、`status candidate`、`build_id production-0.1.0-20261216T071000Z`、`artifact_sha256 160d7b04…b33c`、`artifact_bytes 349251`、`manifest_sha256 e4e549c8…39046`、`git_commit 0f43f0d…`、`origin built`。
- `release_archive.py verify`：`archive verified: 2 entries`（旧 `v0.1.0-20261215` 与新 `v0.1.0-20261216` 均通过）。`create` 拒绝覆盖已有条目，未修改旧归档任何文件。
- 新 `release-notes.md` 与 `开始使用.txt` 使用真实版本值，明确候选身份、`Registry Version 1.1.0`、未加密限制、覆盖率 8.3%、移动端未验证，以及 **Firefox / Safari 未实测、不声明兼容**。

## 7. 独立备份与恢复验证（P7-B-D）

- 备份目录：仓库外 `<repo-parent>eleases-backup\`（`release_archive.py backup --target ..\releases-backup`）。
- `backup-record.json`：`created_at 2026-12-16T07:16:28Z`，`entries 2`，`index_sha256 501ffbb95f16f40205e44b7a85efd366f8036027beab9da4a7610c23bd503a59`。
- 恢复：`release_archive.py restore --backup ..\releases-backup --version v0.1.0-20261216 --to %TEMP%\atlas-restore-verify-20261216` → 恢复至独立临时目录 `<temp>tlas-restore-verify-20261216\v0.1.0-20261216`。
- 逐文件 SHA-256 比对：仓库归档 = 备份副本 = 恢复副本（6/6 文件一致）：
  - `AI-Engineering-Knowledge-Atlas.html` 349 251 B `160d7b04d4a9bef3580c5ef2221491b5fecfcce428a1fa3a0a16521ba121b33c`
  - `manifest.json` 1 937 B `e4e549c88326d0683bf136384b275e09a67ffc8edca0bdf5fb9a39cc8be39046`
  - `release-notes.md` 3 623 B `652c9905e83f94cca6f40b36e30cf742ff22289c28ef10b035be7cdf7af92238`
  - `开始使用.txt` 3 258 B `689caeb0818c999d65698c1a7d46a1304e1996be969b035fcb2f92f6e32099c8`
  - `build-record.json` 983 B `849735377a8b077e06c35ab66364748e45d8e87b45f6774e907cbb60580dffa6`
  - `SHA256SUMS.txt` 437 B `1ae5ea047708c5321cd6ff404904719b075abca70da16deaf16c90dad4e9dc4c`
- 恢复件 `SHA256SUMS.txt` 与恢复后实际文件逐一吻合；`restore` 命令输出 artifact sha256 `160d7b04…b33c`。
- 未启用加密、未生成密码。

## 8. Release Gate 完整结果（P7-B-E）

针对新归档条目 `v0.1.0-20261216` 与未加密 ZIP 运行 `build/scripts/release_gate.py`（JSON 报告：`dist/reports/release-gate-v0.1.0-20261216.json`，`generated 2026-12-16T07:19:24Z`）：

| # | Gate | 结果 | 证据摘要 |
|---|---|---|---|
| 1 | V1-V6 three modes | PASS | development / validation / production 均 `Result: PASSED` |
| 2 | Full test suite | PASS | `194 passed in 20.61s`；无 skip/xfail 标记 |
| 3 | Deterministic rebuild | PASS | 同 `build_date 2026-12-16T07:10:00Z` 重建 SHA-256 = `160d7b04…b33c` |
| 4 | Manifest / artifact consistency | PASS | 349 251 B，SHA-256 一致，manifest v2.0 |
| 5 | Content disclosure | PASS | 10 published（7 Module + 3 Topic），111 unpublished modules |
| 6 | Release archive | PASS | `v0.1.0-20261216 verified; status=candidate` |
| 7 | Version semantics | PASS | atlas 0.1.0 / registry 1.1.0 / taxonomy 1.1 / node spec 1.1 |
| 8 | User documentation | PASS | `release-notes.md` + `开始使用.txt` 覆盖必需章节 |
| 9 | Browser compatibility | **WARN** | verified: Chrome Desktop, Edge Desktop; not evaluated: Firefox Desktop, Safari macOS（已在 release notes 披露） |
| 10 | Distribution package | PASS | ZIP 108 958 B，sha256 `4077e165…86f4`，未加密，文件清单正确 |

**Verdict：PASS WITH LIMITATIONS（pass 9, warn 1, fail 0），exit code 0。**

- 无 Critical / Error / Fail；未降低门槛。
- **工具覆盖说明：** 现有 `release_gate.py` 的 10 项检查不含“独立备份与恢复”项；该要求已通过第 7 节单独执行并留证（仓库归档 = 备份 = 恢复，6/6 哈希一致），不将其表述为 gate 自动通过项。

## 9. 浏览器兼容性、Registry 完整性与遗留风险

**浏览器兼容性（如实记录）：**

| 环境 | 版本 | 状态 | 说明 |
|---|---|---|---|
| Chrome Desktop / Windows 11 | 158.0.8127.38 | verified（2026-12-16 重验新产物） | `file://` 打开；10 articles、全部 `Published`；搜索“终止条件”命中 `KA-N-000127` / `KA-N-000026`；`#KA-N-000026`、`#KA-N-000129` 锚点定位 `rect.top=0`；console 0 消息；network 仅 1 条 `file://` 200；0 外链；26 表 / 35 代码块 / 111 个 `.nav-missing` |
| Edge Desktop / Windows 11 | 158.0.4370.61 | verified（渲染） | 无头渲染截图成功（`reports/browser-evidence/edge.png`，172 599 B），页头显示“版本 0.1.0 · production / 构建 2026-12-16T07:10:00Z”，中文排版与徽章正常；**仅渲染验证，非交互验证** |
| Firefox Desktop | — | **not_evaluated** | 本机未安装；不声明兼容 |
| Safari macOS | — | **not_evaluated** | 需 macOS 主机；不声明兼容 |

证据文件：`reports/browser-verification.json`（date 2026-12-16，artifact sha `160d7b04…b33c`）与 `reports/browser-evidence/edge.png`，提交 `3d787c5`。

**Registry / Taxonomy 完整性：**

| 项 | 数量 | 文件 SHA-256（前 16 位） |
|---|---|---|
| Nodes | 129 | `391f6d0cb048c34f` |
| Relationships | 26 | `63ea7ea2128da907` |
| Resources | 15 | `f42636ba8d3a5095` |
| Resource Links | 22 | `901a345654e2b196` |
| Taxonomy Events | 3 | `2770fdaa26ce6936` |
| Taxonomy（`taxonomy_version 1.1`） | — | `11c0bf082c7e1679` |

六份 Registry Schema（`node` / `relationship` / `resource` / `resource_link` / `taxonomy` / `taxonomy_event`）与 `manifest.schema.json` 均未修改；Taxonomy Baseline、十篇已发布正文、Registry 记录内容与数量均未改变。三个 Topic（`KA-N-000127`–`KA-N-000129`）及其 Taxonomy Events（`KA-EVT-000001`–`000003`）保持原样。

**遗留风险 / 限制：**

1. Firefox / Safari 未实测，浏览器兼容性 WARN 保留；`开始使用.txt` 与 `release-notes.md` 已如实说明。
2. 移动端视口未验证。
3. 覆盖率约 8.3%（7/118 Module + 3/3 Topic = 10 篇已发布，111 个 Module 仅有分类元数据）。
4. ZIP 未加密（D-24 延期），不提供 DRM / 复制保护。
5. Release Gate 脚本不含独立备份检查项，备份/恢复以单独证据补足。
6. 候选归档为 `status: candidate`，未创建正式 Release Tag / Release Record；`releases/index.json` 中无 `released` 条目。
7. 旧归档 `v0.1.0-20261215` 的 Manifest 永久保留 `registry_version: 1.0.0`（当时真实值），对旧条目运行 Release Gate 的 Version semantics 会 FAIL，属预期，不应回改旧归档。

## 10. 发布审批边界遵守声明

本轮**未**执行以下任何动作：

- 未创建正式 Git Release Tag、未创建正式 Release Record；
- 未对外发布、投递或宣布 Production Ready；
- 未升级 Atlas Version `0.1.0`，未将 `preview` 改为 `stable`；
- 未启用加密、未生成密码；
- 未修改十篇已发布正文、未修改 Taxonomy Baseline、未修改 Registry 数据、未修改 Roadmap / Node Specification / Registry Schema；
- 未修改 D-13、D-14、D-17、D-19、D-20～D-27 既有决策（D-28 执行依据已获批准）；
- 未修改旧归档 `releases/v0.1.0-20261215/` 或旧 ZIP；未回改历史报告；
- 未修改 Manifest v2 Schema 或删除/放宽测试；未创建任何 Release Record 或 Tag。

## 11. 最终候选资格建议

建议用户与 ChatGPT 接受 **`releases/v0.1.0-20261216/`** 作为当前 Pilot Preview 的候选归档，前提是确认接受“Firefox / Safari 未实测（WARN）”与“未加密 / 覆盖率 8.3%”等已披露限制。该候选满足 Release Gate（9 PASS / 1 WARN / 0 FAIL）、完整测试与三模式校验、独立备份与恢复哈希一致、Git 干净可追溯。

此建议不构成正式发布授权；后续是否创建正式 Release Record、Tag 或对外投递，等待用户另行决定。
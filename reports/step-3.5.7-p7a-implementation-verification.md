# Step 3.5.7 — P7-A Implementation & Verification Report

- **日期：** 2026-12-16
- **决策：** D-28（D-28.1 – D-28.4）Approved
- **执行模式：** Controlled Implementation + Verification（P7-A）
- **当前 Atlas Version：** 0.1.0（未变）
- **当前 Registry Version：** **1.1.0**（由 1.0.0 升版）
- **前置基线提交：** `668837a89d71df581634d7a8cac4f50ff639440a`（Step 3.5.7 只读调查报告）
- **实施提交：** `9fdaa8da102b02951a0bcd238e2b1c1acc27b564`
- **最终结论：** D-28 四项决策已全部落地并通过验证；未执行任何 P7-B 动作，未触碰任何发布审批边界。

---

## 1. D-28 四项决策实施结果

| 决策 | 批准内容 | 实施结果 | 证据 |
|---|---|---|---|
| **D-28.1** Registry Version | `config/atlas.yaml` 的 `registry_version` 由 `"1.0.0"` 更新为 `"1.1.0"`，属向后兼容的 MINOR 升版；依据 D-17 已 Accepted 的 1.0 → 1.1 与初始冻结后的纯增量扩展；不由 `taxonomy_version` 推导 | **已完成** | `config/atlas.yaml` 第 22 行现为 `registry_version: "1.1.0"`；临时隔离构建的 Manifest v2 `release.registry_version` = `"1.1.0"` |
| **D-28.2** Registry Version Semantics | 版本化范围 = 整个 Registry 数据集：Nodes、Relationships、Resources、Resource Links、Taxonomy Events；影响实际内容或语义的变更须评估升版；纯格式、注释、不影响含义的排版不触发；与 Registry Schema Version 独立管理 | **已完成** | `governance/registry-version-semantics.md` §1、§3 已按宽口径重写并写入触发规则 |
| **D-28.3** Historical Documentation Correction | 撤回 “Taxonomy Version 在新增三个 Topic 时由 1.0 升至 1.1” 的表述并准确记录：`taxonomy_version: 1.1` 自初始提交起即存在，本次 Topic 扩展未改该值；更正增量为 Nodes 3 / Relationships 17 / Resources 8 / Resource Links 14 / Taxonomy Events 3 | **已完成** | `governance/registry-version-semantics.md` §4（含来源提交与新增 ID 区间） |
| **D-28.4** Version Independence | Atlas 0.1.0、Taxonomy 1.1、Roadmap 1.1、Node Specification 1.1、Registry Schema 1.0、Node Record 1.0.0 全部保持不变 | **已核实** | 配置读取脚本逐项比对 `versions match expected: True`；`taxonomy_version: 1.1`；129 条节点 `version` 全为 `1.0.0` |

---

## 2. 修改文件及具体变更

本轮共修改 3 个文件（均为 D-28 授权范围内），未修改测试、未修改脚本、未修改 Registry 数据或 Schema。

### 2.1 `config/atlas.yaml`

```diff
-  registry_version: "1.0.0"           # version of the whole registry dataset
+  registry_version: "1.1.0"           # version of the whole registry dataset (D-28: MINOR, D-17 change)
```

其余五个版本值与 `release.release_type: "preview"` 未动。

### 2.2 `governance/registry-version-semantics.md`

- 标题与状态更新为「D-20 P0 核对 + D-28 实施记录」，`Status: Implemented（D-28.1 已执行）`，日期 2026-12-16。
- §1 字段映射表：`registry_version` 当前值改为 `1.1.0`，变更时机改为「上述数据集的实际内容或语义发生变化时」。
- 新增 §2「四个易混版本的边界」：明确区分 Registry Version、Taxonomy Version、Registry Schema Version、Node Record Version。
- 新增 §3「Registry Version 的版本化范围与触发规则（D-28.2）」：五类数据集合、纯格式不触发、与 Schema Version 独立、MINOR/MAJOR 语义。
- 新增 §4「历史事实核对（D-28.3 更正）」：
  - 撤回“Taxonomy 1.0 → 1.1 源于新增 3 个 Topic”的表述，写明 `taxonomy_version: 1.1` 自 `cae9a19` 起即存在、`beab788` 未改该值、`5e522fc` 只改描述文字；
  - 通过表格给出初始冻结以来五类 Registry 记录的真实增量（3 / 17 / 8 / 14 / 3）与新增 ID 区间、来源提交；并说明既有记录逐字段未变。
- 新增 §5「D-28.1 升版记录」：变更前后值、三条依据（D-17 Accepted、纯增量扩展、非由 taxonomy 推导）、未变化的版本清单、说明这是已批准决定的执行落实而非新增 Taxonomy 变更。
- §6 约束与回归：保留 Schema 未改、V1–V6 未改、治理测试覆盖说明；补充历史产物 `releases/v0.1.0-20261215/` 中 `registry_version: 1.0.0` 按 D-25 保持不改。
- 删除原 §4「迁移建议（待用户批准）」中的 R-1 建议文本与“待用户批准前按 1.0.0 输出”的过渡说明。

### 2.3 `CHANGELOG.md`

在 `## [Unreleased]` 下新增 `### Step 3.5.7 — Registry Version Upgrade（D-28）` 条目，记录：

- `registry_version` 1.0.0 → 1.1.0（MINOR，向后兼容），并明确它是 D-17 已 Accepted 的 1.0 → 1.1 的执行落实与文档纠偏，不是新增 Taxonomy 变更，也不由 `taxonomy_version` 推导；
- 升版依据与五类记录的实际增量统计；
- `governance/registry-version-semantics.md` 的更新要点；
- 保持不变的六个版本与其他未改范围；
- Deferred to P7-B 事项与旧归档保留 `1.0.0` 的说明。

---

## 3. 最终版本字段映射

| 版本标识 | 位置 | 最终值 | 本轮是否变化 |
|---|---|---|---|
| `registry_version` | `config/atlas.yaml` → `versions` | **`1.1.0`** | **是（1.0.0 → 1.1.0）** |
| `atlas_version` | `config/atlas.yaml` → `versions` | `0.1.0` | 否 |
| `roadmap_version` | `config/atlas.yaml` → `versions` | `1.1` | 否 |
| `node_specification_version` | `config/atlas.yaml` → `versions` | `1.1` | 否 |
| `registry_schema_version` | `config/atlas.yaml` → `versions` | `1.0` | 否 |
| `content_template_version` | `config/atlas.yaml` → `versions` | `1.0` | 否 |
| `release_type` | `config/atlas.yaml` → `release` | `preview` | 否 |
| `taxonomy_version` | `registry/taxonomy.yaml` → `items[0]` | `1.1` | 否 |
| 各 Registry 文件顶层 `schema_version` | 六份 `registry/*.yaml` | `1.0` | 否 |
| Node Record `version` | `registry/nodes.yaml` 每条 item | `1.0.0`（129 条） | 否 |
| `content_version` | 十篇已发布文档 Frontmatter | `1.0.0` | 否 |

**Manifest v2 读取验证（隔离临时构建）：** 在 `%TEMP%\atlas-p7a-verify\` 运行 `build.py --mode production --build-date 2026-12-15T13:59:00Z --out <临时路径>`，生成的 `manifest.json` 经 `schemas/manifest.schema.json` 校验通过，`release` 块为：

```json
{
  "atlas_version": "0.1.0",
  "release_type": "preview",
  "roadmap_version": "1.1",
  "node_specification_version": "1.1",
  "registry_version": "1.1.0",
  "registry_schema_version": "1.0",
  "taxonomy_version": "1.1",
  "content_template_version": "1.0",
  "mode": "production",
  "build_date": "2026-12-15T13:59:00Z",
  "build_id": "production-0.1.0-20261215T135900Z"
}
```

临时构建的 HTML 为 349 251 B / SHA-256 `16fe1849db487999bab69684a304d57be2888811d328a6ac95348a74b8953c78`——沿用同一 `build_date` 且 HTML 不内嵌 `registry_version`，字节与既有候选产物一致。临时目录与 `dist/` 隔离，未写入、未覆盖 `dist/` 或 `releases/`。

**硬编码旧值扫描：** 对 `*.md` / `*.yaml` / `*.json` / `*.py`（排除历史报告 `reports/` 与归档 `releases/`）检索 `registry_version … 1.0.0`：配置与现行治理文档中已无旧值；命中项均为 CHANGELOG 对升版前历史的描述、治理文档的变更前后对照、历史报告与注释。无脚本硬编码 `registry_version` 值（`release.py` 从配置读取；`release_gate.py` 从归档 manifest 读取并与当前 config 比对）。

---

## 4. 全量 pytest 结果

```text
.\.venv\Scripts\python.exe -m pytest build/tests -q
194 passed in 21.36s
```

- 预期 194 项，实际 **194 项全部通过**；未新增测试（`test_release_governance.py` 的 `test_manifest_versions_match_their_sources` 已自动按 `config/atlas.yaml` 校验 `registry_version: 1.1.0`，不存在需要新增的验证缺口）。
- 未删除、未跳过、未放宽任何断言；`build/tests` 中无 skip / xfail。

---

## 5. V1–V6 三模式校验结果

命令：`.\.venv\Scripts\python.exe build\scripts\validate.py --mode <mode>`

| 模式 | ERROR | CRITICAL | WARNING | INFO | 最终结果 |
|---|---:|---:|---:|---:|---|
| development | 0 | 0 | 0 | 1 | **PASSED** |
| validation | 0 | 0 | 0 | 1 | **PASSED** |
| production | 0 | 0 | 0 | 2 | **PASSED** |

- development / validation 的 INFO 为 V5「7/118 Module 文档存在，其余按设计延后」；
- production 的 INFO 为 V5 同上 + V6「111 个 Module 尚无文档，发布时省略」。
- 隔离临时构建内部校验：Source V1–V5 `ERROR 0, CRITICAL 0, WARNING 0, INFO 2`；Artifact V6 `ERROR 0, CRITICAL 0, WARNING 0, INFO 2`；`Result: PASSED`。

---

## 6. Registry Integrity 检查结果

| 检查项 | 结果 |
|---|---|
| Knowledge Nodes 总数 | **129**（Domain 1 / Track 7 / Module 118 / Topic 3）——未变 |
| `registry/nodes.yaml` | 129 条，`schema_version: 1.0`；工作区相对 HEAD 无变更 |
| `registry/relationships.yaml` | 26 条，`schema_version: 1.0`；无变更 |
| `registry/resources.yaml` | 15 条，`schema_version: 1.0`；无变更 |
| `registry/resource_links.yaml` | 22 条，`schema_version: 1.0`；无变更 |
| `registry/taxonomy_events.yaml` | 3 条，`schema_version: 1.0`；无变更 |
| `registry/taxonomy.yaml` | `taxonomy_version: 1.1`、`status: Active`、`schema_version: 1.0`；无变更 |
| 三个 Topic | `KA-N-000127`（父 `KA-N-000026`）、`KA-N-000128`（父 `KA-N-000030`）、`KA-N-000129`（父 `KA-N-000076`），均 `Active`、`version: 1.0.0`——未变 |
| 三条 Taxonomy Events | `KA-EVT-000001` / `000002` / `000003`，均 `Created`、`version: 1.0.0`，分别对应三个 Topic——未变 |
| 六份 Registry Schema（`schemas/*.schema.json`） | 工作区无变更（`git status --porcelain -- registry schemas` 为空） |
| 节点记录版本 | 129 条全部 `1.0.0`——未变 |
| Taxonomy Baseline | 未变（118 Module 基线 + 3 Topic） |

---

## 7. Git 记录与工作树状态

**修改前：**

- HEAD：`668837a89d71df581634d7a8cac4f50ff639440a`
- 工作树：干净（`git status --porcelain` 为空）

**本轮提交（线性历史，无 amend / rebase / squash / force push）：**

| 顺序 | 完整 Commit Hash | 说明 |
|---|---|---|
| 1 | `9fdaa8da102b02951a0bcd238e2b1c1acc27b564` | `feat(config): bump registry version to 1.1.0 and correct semantics doc (D-28)` —— 3 files changed, 66 insertions(+), 25 deletions(-) |
| 2 | 见下（本报告提交） | `docs(report): submit P7-A D-28 implementation and verification report` |

本报告提交哈希可用以下命令查询：`git log -1 --format=%H -- reports/step-3.5.7-p7a-implementation-verification.md`。

**修改后状态：**

- 修改文件清单：`config/atlas.yaml`、`governance/registry-version-semantics.md`、`CHANGELOG.md`（另新增本报告文件）。
- 最终 HEAD：本报告提交后的 HEAD（实现提交为 `9fdaa8da102b02951a0bcd238e2b1c1acc27b564`）。
- 未提交文件：无（报告提交后 `git status --porcelain` 为空）。
- Git Tag：无（`git tag` 无输出）。

---

## 8. 未解决问题、风险或偏差

1. **`dist/` 与既有归档仍为升版前的值（预期，P7-B 处理）。** `dist/manifest.json` 与 `releases/v0.1.0-20261215/manifest.json` 仍记录 `registry_version: 1.0.0`，因为它们是在 D-28 之前构建/归档的候选产物，本轮按要求未重建、未覆盖、未修改归档。因此在这两个位置看到 `1.0.0` 属历史真实值；当前配置与未来候选构建的值为 `1.1.0`。P7-B 执行干净候选构建与新归档后才会产生记录 `1.1.0` 的新候选产物。
2. **旧归档与当前 config 的版本不一致是设计使然。** `release_gate.py --version v0.1.0-20261215` 的 “Version semantics” 检查以归档 manifest 对照当前 config，升版后对旧条目运行会 FAIL；门槛应针对 P7-B 新建归档条目运行。本轮按要求未运行最终 Release Gate。
3. **发现一处未修改的旧治理表述（超出本轮授权文件清单，留待用户决定）。** `governance/release-policy.md` 第 13 行仍写 “Registry Version | 节点与关系记录变化”，未包含 Resources / Resource Links / Taxonomy Events，与 D-28.2 的宽口径不完全一致；同文件第 33 行仍写“加密 ZIP / 7z，密码通过独立渠道发送”，早于 D-24（加密暂缓）。因该文件不在本轮“允许修改”清单内，未擅自改动，建议后续治理清理时一并更新。
4. **历史报告保留原文。** `reports/step-3.5.6-pilot-preview-readiness.md`、`reports/step-3.5.7-registry-version-historical-verification.md` 中提到“`registry_version` 仍为 1.0.0 / R-1 待批准”以及旧的口径表述，属当时事实的历史记录，未回改；当前权威说明以更新后的 `governance/registry-version-semantics.md` 与 `CHANGELOG.md` 为准。
5. **文档库未同步。** 本轮只修改仓库内授权文件并写入报告；`文档库/01-决策记录/项目决策记录.md` 未追加 D-28 条目（文档库不在 Git 内），仅同步本报告的文档库副本。如需追加请确认。
6. **临时验证构建文件位于 `%TEMP%\atlas-p7a-verify\`**（HTML、manifest、sidecar、build-summary），不属交付物，可按需删除；`dist/` 未被触碰。
7. **既有风险沿用**：Firefox / Safari 仍为 `not_evaluated`（与 D-28 无关）；加密保持暂缓（D-24）。本轮未引入新风险。

---

## 9. 发布审批边界遵守声明

本轮严格遵守所有边界：

- **未**升级 Atlas Version（保持 `0.1.0`）；**未**将 Preview 改为 Stable。
- **未**对外发布、投递或宣布 Production Ready。
- **未**启用或实现加密。
- **未**修改十篇已发布正文及其 Frontmatter。
- **未**修改 Roadmap、Taxonomy Baseline、Node Specification 或任何 Registry Schema。
- **未**修改 D-13、D-14、D-17、D-19、D-20 至 D-27 的既有决策内容。
- **未**创建新 Release Archive 条目、**未**修改 `releases/index.json`、**未**覆盖或修改任何既有归档（`releases/v0.1.0-20261215/` 与仓库外 `releases-backup/` 均未动）。
- **未**执行新的 ZIP 候选打包或备份；**未**运行以新归档条目为目标的最终 Release Gate。
- **未**创建 Git Tag 或正式 Release Record；未使用 amend / rebase / squash / force push。
- 一切验证构建仅在隔离临时目录进行，未覆盖 `dist/` 既有正式候选产物。

**End of Step 3.5.7 — P7-A Implementation & Verification Report**

已停止，等待用户与 ChatGPT 审查；不自行开始 P7-B。
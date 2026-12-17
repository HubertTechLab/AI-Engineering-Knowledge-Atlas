# Step 3.5.7 — P7-A Registry Version Historical Verification

- **日期：** 2026-12-16
- **类型：** 只读调查与建议（未修改任何版本值、Registry 记录、产物或归档）
- **当前 Atlas Version：** 0.1.0
- **当前 `registry_version`：** 1.0.0
- **当前 `taxonomy_version`：** 1.1
- **调查范围：** `config/atlas.yaml`、`registry/nodes.yaml`、`registry/taxonomy.yaml` 及其余全部 Registry 文件、历史提交、Taxonomy Events、Phase A 报告与决策记录、版本语义治理文件
- **结论：** 建议把 `registry_version` 从 `1.0.0` 升为 **`1.1.0`**。依据不是"taxonomy 是 1.1"，而是 **D-17 已 Accepted 并书面记录"Registry Version 1.0 → 1.1"，且 Registry 数据集确实发生了纯增量变化，但仓库配置漏改**。等待用户批准后再实施。

---

## 1. 历史时间线（Git 实证）

全仓库当前 36 个提交，其中触及 `config/atlas.yaml` 或 `registry/` 的只有以下 5 个（另加一次仅加注释的提交）：

| 时间（+0800） | 提交 | 变更文件 | 实际变化 |
|---|---|---|---|
| 2026-12-15 01:27:02 | `cae9a19872eca4a57a37fd559fc8adcec1483f83` | 初始提交 `chore: initialize knowledge atlas repository (Step 3.5.3)` | `config/atlas.yaml` 首次写入 `registry_version: "1.0.0"`、`registry_schema_version: "1.0"`；`registry/nodes.yaml` 126 节点（`KA-N-000001`–`KA-N-000126`）；`relationships.yaml` 9、`resources.yaml` 7、`resource_links.yaml` 8、`taxonomy_events.yaml` 空表；`taxonomy.yaml` 的 `taxonomy_version` **已是 `1.1`** |
| 2026-12-15 01:46:59 | `5dd3dbf5fbf36ba53605dece1f4bd68ac2dec491` | `config/atlas.yaml` | 仅新增 `atlas.description`；**未动任何版本值** |
| 2026-12-15 17:38:28 | `beab7881b4a80ab634f2b6cbc88c95f239538e9c` | `registry/nodes.yaml`、`relationships.yaml`、`resources.yaml`、`resource_links.yaml`、`taxonomy_events.yaml`（及 `config/build.yaml`、Track README） | 新增 3 个 Topic 节点 `KA-N-000127`–`KA-N-000129`；新增 17 条关系、6 条资源、12 条资源链接、3 条 Taxonomy Event `KA-EVT-000001`–`KA-EVT-000003`。**全部纯新增，零删除、零改写** |
| 2026-12-15 18:03:20 | `5e522fcd474a317dc580431620ed4a37f82a2a40` | `registry/resources.yaml`、`registry/resource_links.yaml`、`registry/taxonomy.yaml` | 新增 2 条资源 `KA-R-000014`（LLaVA）、`KA-R-000015`（BLIP-2）与 2 条资源链接 `KA-RL-000021`、`KA-RL-000022`；`taxonomy.yaml` 只改 `description` 文字（补充 3 个 Topic 说明），**`taxonomy_version` 仍为 `1.1`，未升版** |
| 2026-12-15 22:29:01 | `236789eeacb8f00c660b0bf571cfedf08fc0cfcf` | `config/atlas.yaml`、`governance/registry-version-semantics.md` | P0：为版本字段加注释、新增 `release.release_type: "preview"`；**未改任何版本值** |
| 2026-12-15 之后 | 至 `8fa1c3e4a6c91d5eed671aa7911713fc7e4f182e` | — | `config/atlas.yaml` 与 `registry/` **再无任何提交** |

### 记录层时间线（文档库，不在 Git 内）

| 时间 / 来源 | 记录 |
|---|---|
| Phase A 验收（2026-12-15） | `文档库/01-决策记录/项目决策记录.md` §12.1：**D-17 Topic Baseline Extension — Accepted**，"Knowledge Node 总数由 126 扩为 129；**Registry Version 1.0 → 1.1**" |
| Phase A 验收 | `文档库/02-分类与身份/Canonical-ID-Registry-V1.0.md` 新增 §9「Registry V1.1 — 已批准的 Topic 基线扩展（D-17）」，§9.1 写明：Registry Version `1.0 → 1.1`，Roadmap / Node Spec / Registry Schema 不变 |
| Phase A 报告 | `文档库/05-验证记录/Step-3.5.5-Phase-A-Review-and-Remediation.md` 第 106、112、125 行：本次**唯一按既有约定上升的是注册表层的 Registry Version（1.0 → 1.1）** |
| Phase A 报告 | 同报告第 80 行：`taxonomy.yaml` 描述同步，"`taxonomy_version` 仍为 1.1，未因本次描述同步而升版本" |
| P0（`236789e`） | `governance/registry-version-semantics.md`：把 `registry_version` 语义定为"**整个 Registry 数据集**的版本"；同时记录建议 R-1（升 `1.1.0`） |

**关键发现：** 文档层在 Phase A 已经形成并验收了"Registry Version 1.0 → 1.1"的决定，但仓库执行层只改了文档与 `taxonomy.yaml` 的描述文字，**`config/atlas.yaml` 的 `registry_version` 从未被改过**。仓库里唯一一个 `1.1` 是 `taxonomy_version`，而它在仓库初始化时（`cae9a19`）就已经是 `1.1`。因此"文档说 1.1、配置写 1.0.0"不是两个数据互相矛盾，而是**已批准变更未落到配置**。

---

## 2. Registry 1.0.0 的原始口径（问题 A）

1. **首次引入时间与位置：** 2026-12-15 01:27:02 +0800，初始提交 `cae9a19`，`config/atlas.yaml` 的 `versions.registry_version: "1.0.0"`。
2. **它标识的数据集：** 与 `文档库/02-分类与身份/Canonical-ID-Registry-V1.0.md` 对齐的**初始冻结数据集**——126 个节点（`KA-N-000001`–`KA-N-000126`：1 Domain / 7 Tracks / 118 Modules），加当时的 9 条关系、7 条资源、8 条资源链接、0 条 Taxonomy Event。仓库 `CHANGELOG.md`（初始版本）写明"Canonical ID 与 Registry V1.0 完全一致"。
3. **代表完整数据集还是仅代表其 Schema：**
   - 不是 Schema——Schema 契约有独立字段 `registry_schema_version: "1.0"` 与各 Registry 文件顶层 `schema_version: "1.0"`。
   - 历史文档 `Canonical-ID-Registry-V1.0.md` §7「版本边界」的定义是：**Registry Version = 节点身份注册表版本**（即节点身份注册表，而非关系/资源等文件的整体）。
   - 2026-12-15 的 P0 文件 `governance/registry-version-semantics.md`（提交 `236789e`）把它**扩展定义**为"整个 Registry 数据集（nodes + relationships + resources + resource_links + taxonomy_events）的整体状态"。
   - 这是本轮调查发现的**语义漂移**：历史口径较窄（仅节点身份），现行治理口径较宽（整个数据集）。两种口径下本次都应升版（因为节点确实增加了），但后续触发条件不同，需要用户确认采用哪一种。
4. **当时是否已有版本策略：**
   - 文档库 `Canonical-ID-Registry-V1.0.md` §7 已有书面规则："新增节点可更新 Registry Version，但不自动升级 Roadmap 主版本；各版本不得混用"。
   - 仓库内最初**没有**单独的 registry 版本策略文件；仓库层面的成文规则直到 `236789e` 的 `governance/registry-version-semantics.md` 才出现。
   - 仓库 `registry/nodes.yaml` 文件头注释只说明"Initial registry: KA-N-000001..KA-N-000126"，未声明 registry 版本规则。

---

## 3. 后续 Registry 变更清单（问题 B）

### 3.1 数量变化（逐提交实测）

| 文件 | `cae9a19`（1.0.0 冻结） | `beab788` | `5e522fc` | HEAD | 净变化 |
|---|---:|---:|---:|---:|---:|
| `registry/nodes.yaml` | 126 | 129 | 129 | 129 | **+3** |
| `registry/relationships.yaml` | 9 | 26 | 26 | 26 | **+17**（`KA-REL-000010`–`KA-REL-000026`） |
| `registry/resources.yaml` | 7 | 13 | 15 | 15 | **+8**（`KA-R-000008`–`KA-R-000015`） |
| `registry/resource_links.yaml` | 8 | 20 | 22 | 22 | **+14**（`KA-RL-000009`–`KA-RL-000022`） |
| `registry/taxonomy_events.yaml` | 0 | 3 | 3 | 3 | **+3**（`KA-EVT-000001`–`KA-EVT-000003`） |
| `registry/taxonomy.yaml` | `taxonomy_version: 1.1` | 1.1（未变） | 1.1（仅改描述） | 1.1 | 描述文字更新，版本值不变 |

### 3.2 是否有既有记录被修改或删除

逐字段比对 `cae9a19` 与 HEAD：原有 126 个节点、9 条关系、7 条资源、8 条资源链接**全部逐字段一致**；新增记录之外没有删除、改写或迁移。

- `nodes.yaml` 在 `beab788` 中**无任何删除行**，只有 `KA-N-000127`–`KA-N-000129` 三个新节点（`node_type: Topic`，`version: 1.0.0`，`status: Active`）。
- `relationships.yaml`、`resources.yaml`、`resource_links.yaml` 在 `beab788` 中同样**无删除行**。
- `5e522fc` 对 `resources.yaml` / `resource_links.yaml` 的两行"删除"是文件末尾换行修正（`created_at` / `last_verified_at` 补 `\ No newline at end of file`），不是内容变更。

### 3.3 三个 Topic 对应的 Taxonomy Event

均在 `beab788` 写入 `registry/taxonomy_events.yaml`（`event_type: Created`，`effective_at: 2026-12-15T00:00:00Z`，`version: 1.0.0`）：

| Event ID | 节点 | Display Code | 父 Module | 对应提交 |
|---|---|---|---|---|
| `KA-EVT-000001` | `KA-N-000127` Agent 循环与终止条件 | 01.1.03.01 | `KA-N-000026` | `beab788` |
| `KA-EVT-000002` | `KA-N-000128` 文档切分与索引策略 | 01.1.07.01 | `KA-N-000030` | `beab788` |
| `KA-EVT-000003` | `KA-N-000129` CUDA 执行模型与内存层次 | 02.2.02.01 | `KA-N-000076` | `beab788` |

事件文件头注释本身写明："The initial freeze of 126 nodes is recorded by Registry V1.0 plus the repository CHANGELOG, so this registry starts empty: the first post-freeze structural change produces KA-EVT-000001." —— 三条事件的存在即证明 126 节点之后发生了**冻结后第一次结构变更**。

### 3.4 是否向后兼容、是否已由其他版本标识表达

- **向后兼容：是。** 纯增量：未改任何既有 Canonical ID、Display Code、父链或 Schema 字段；`schema_version` 六个文件均仍为 `"1.0"`。
- **是否已由其他版本标识表达：没有。**
  - `taxonomy_version` 在初始提交时就是 `1.1`，两个后续提交都未修改它；`5e522fc` 只改描述文字，Phase A 报告第 80 行明确"未因本次描述同步而升版本"。
  - 三个新节点的记录级 `version` 为 `1.0.0`（与所有既有节点相同），记录级版本不承担数据集版本职责。
  - 只有文档库里的 Registry 文档写成了 1.1，仓库字段未变。

---

## 4. Registry / Taxonomy / Schema / Node Record 版本映射

| 版本标识 | 唯一来源 | 当前值 | 历史语义 | 本次变化中的表现 |
|---|---|---|---|---|
| `registry_version` | `config/atlas.yaml` → `versions.registry_version` | `1.0.0` | 历史：节点身份注册表版本；P0 扩展：整个 Registry 数据集版本 | 数据集已变，字段未变（**唯一缺口**） |
| `taxonomy_version` | `registry/taxonomy.yaml` → `items[0].taxonomy_version` | `1.1` | 分类体系版本 | 初始提交即为 1.1；未因新增 Topic 改变（仅描述文字同步） |
| `registry_schema_version` | `config/atlas.yaml` → `versions.registry_schema_version` | `1.0` | Registry 数据契约版本 | 未变（无字段变更） |
| 各 Registry 文件顶层 `schema_version` | 六个 `registry/*.yaml` | `1.0` | 遵循的 Schema 契约版本，与上一行同源 | 未变 |
| Node Record `version` | `registry/nodes.yaml` → 每条 `items[].version` | `1.0.0`（全部 129 条） | 单条节点记录版本 | 未变（3 个新节点也为 1.0.0） |
| `atlas_version` | `config/atlas.yaml` | `0.1.0` | 唯一对外发布版本 | 本轮不因 registry 升版而自动变化 |
| `roadmap_version` | `config/atlas.yaml` | `1.1` | 路线图结构基线 | 未变（§7：新增节点不自动升级 Roadmap） |
| `node_specification_version` | `config/atlas.yaml` | `1.1` | 节点规范版本 | 未变 |

`taxonomy_version` 与 `registry_version` 是**两个独立字段**：前者在初始提交即为 1.1，后者初始为 1.0.0 且之后未更新。把 `registry_version` 升到与 `taxonomy_version` 相同的 `1.1` 形态容易让读者误以为两者绑定，这正是 D-20 禁止的"相互推导"观感；因此建议采用与仓库三段式惯例一致的 `1.1.0`。

---

## 5. SemVer 兼容性分析（问题 C）

按 D-20 §2.2 语义（`0.x.y` preview；PATCH 只修错不改结构与范围；MINOR 为向后兼容的内容/结构扩展；MAJOR 为不兼容变更）：

| 候选 | 是否符合 | 评估 |
|---|---|---|
| 保持 `1.0.0` | 不符合 | 与 D-17 已 Accepted 的书面记录"Registry Version 1.0 → 1.1"冲突；与数据集实际变化（+3 节点、+8 资源、+17 关系、+14 链接、+3 事件）冲突；会在 Manifest v2 中持续输出一个与文档验收结论不符的版本 |
| 升 `1.0.1`（PATCH） | 不符合 | 变化不是"修正"，而是节点身份集合与数据集范围扩大，超出 PATCH 语义 |
| 升 `1.1.0`（MINOR） | **符合** | 纯增量、向后兼容、无既有身份/字段/结构破坏；满足 D-17 记录中的 MINOR 级升版；三段式与现有 `1.0.0` 书写惯例一致 |
| 升 `2.0.0`（MAJOR） | 不符合 | 没有破坏兼容性：无节点删除、无 ID 复用、无 Schema 破坏、无父链变更 |

**关于 `1.1` 与 `1.1.0`：** 文档库 D-17 与 §9 写的是两段式 `1.1`；仓库 `registry_version` 现行值是三段式 `1.0.0`，Manifest Schema 的 `version` pattern 为 `^[0-9]+\.[0-9]+(\.[0-9]+)?$`，两者都合法。建议取 **`1.1.0`**，即"把 D-17 的 1.0 → 1.1 增量用仓库既有三段式规范表达"，并在 CHANGELOG 说明二者是同一次变更的两种写法，不另造新决定。

**必须明确的因果关系：** 升到 `1.1.0` 的依据是"Registry 数据集在 1.0.0 冻结后发生了登记变更（尤其是新增 3 个 Topic 节点），且 D-17 已记录升版"，**不是**"因为 `taxonomy_version` 是 1.1"。即使 `taxonomy_version` 是其他值，本次也应升版。

**策略层面的未决点：** P0 把 `registry_version` 的语义从"节点身份注册表版本"扩为"整个 Registry 数据集版本"。如果沿用 P0 的宽口径，则今后每次资源/关系/链接的增删都会触发升版；如果沿用历史窄口径，则只在节点身份集合变化时升版。本轮建议用户在批准升版的同时明确采用哪一种触发口径（见 §7 的 R-1 附加建议）。

---

## 6. 建议（问题 C 结论）

**建议：将 `registry_version` 由 `1.0.0` 升为 `1.1.0`。**

理由归纳：

1. **有已批准依据：** D-17（Accepted）及其文档记录明确写了 Registry Version 1.0 → 1.1；Phase A 报告也写明这是当时唯一上升的版本。
2. **有数据集事实：** 126 → 129 节点，且伴随 8 条资源、17 条关系、14 条资源链接、3 条 Taxonomy Event 的纯增量登记。
3. **符合 SemVer MINOR：** 增量、向后兼容、无破坏。
4. **修复口径不一致：** 不升版会让 Manifest v2 持续输出 `1.0.0`，与已验收的文档、CHANGELOG 说明、`governance/registry-version-semantics.md` 的建议相冲突。
5. **不绑定 taxonomy：** 升版理由是数据集变化，不是复制 `taxonomy_version`；选择三段式 `1.1.0` 还可在形态上与两段式 `1.1` 区分。

**备选（不推荐）：** 保持 `1.0.0` 并把 D-17 的"Registry Version 1.0 → 1.1"解释为仅指文档标题 / 口头口径。但这样会留下两处需要永久解释的矛盾（D-17 记录 vs 配置值），且无法解释为何数据集变化不触发升版，故不推荐。

---

## 7. 影响分析与实施计划（问题 D，审批后执行）

### 7.1 需要修改的文件

| 文件 | 修改内容 | 风险 |
|---|---|---|
| `config/atlas.yaml` | `registry_version: "1.0.0"` → `"1.1.0"`（同步更新行内注释） | 低；唯一版本值改动点 |
| `governance/registry-version-semantics.md` | 更新映射表中的当前值与"已实施"状态；修正两处与 Git 事实不符的表述（见 §8） | 低；只改文档 |
| `CHANGELOG.md` | 新增一条变更记录：升版依据（D-17、数据集增量）、旧值/新值、生效提交 | 低 |
| `releases/<新条目>/release-notes.md`、`开始使用.txt` | 若随新构建归档，其中版本说明按实际值书写（现有归档条目不改） | 低 |
| 新归档条目 `releases/v0.1.0-<新日期>/` 及 `releases/index.json` | 新建条目（append-only 追加），不修改 `v0.1.0-20261215/` | 低；遵守 D-25 |
| 不需要修改 | `schemas/manifest.schema.json`（pattern 已接受 `1.1.0`）；六份 Registry JSON Schema；`registry/*.yaml`（节点、资源、事件等数据均不动）；`config/build.yaml`；`build/scripts/*.py`（版本从配置读取，无硬编码） | — |

### 7.2 受影响的测试 / 产物 / 文档

- **测试：** `build/tests/test_release_governance.py` 的 `test_manifest_versions_match_their_sources` 会自动使用新值；全部测试中**没有**硬编码 `registry_version == "1.0.0"` 的断言；预期 194 项测试无需改动即可通过。`build/tests` 中的 `"1.0.0"` 字样均与节点记录版本 / 内容版本有关，不涉及 `registry_version`。
- **Manifest v2：** 仅 `release.registry_version` 值变化，Schema 与字段集合不变。
- **Production HTML：** HTML 中 `registry_version` 出现 0 次，不内嵌 Registry 版本。若**沿用同一 `--build-date 2026-12-15T13:59:00Z`** 重建，HTML 字节应保持不变（SHA-256 仍 `16fe1849…3c78`），manifest.json 的哈希改变；若使用**新的 build_date**，则内嵌在 HTML 中的 `build_date` / `build_id` 会变化，HTML 哈希随之改变，形成新的构建身份。
- **ZIP：** 内含 `manifest.json`，因此无论哪种 build_date，ZIP 的字节与 SHA-256 都会变化，需要重新打包并输出新的 sidecar `.sha256`。
- **Atlas Version：** **不自动变化**，仍为 `0.1.0`；`release_type` 仍为 `preview`。
- **现有归档条目 `releases/v0.1.0-20261215/`：** **不修改、不覆盖**（D-25 append-only）。其中 `manifest.json` 的 `registry_version` 将永远保留 `1.0.0`，如实反映其构建时状态。注意：`release_gate.py` 的 "Version semantics" 检查会用**归档条目的 manifest** 与**当前 config** 比对，因此升版后对旧条目运行门槛会 FAIL——这是预期行为；门槛应针对新建的归档条目运行。
- **发布门槛：** 新条目需要重新运行 `release_gate.py`，并生成新 `dist/reports/release-gate.json`；预期仍为 `PASS WITH LIMITATIONS`（Firefox / Safari 未实测的 WARN 不变）。
- **独立备份：** 按 D-25 对新归档条目补充备份并做一次恢复校验。

### 7.3 建议实施步骤（待批准后）

1. 修改 `config/atlas.yaml` 的 `registry_version` → `"1.1.0"`，并提交（不改其他版本值）。
2. 同步 `governance/registry-version-semantics.md` 与 `CHANGELOG.md`，修正 §8 列出的两处不准确表述。
3. 跑三模式 `validate.py`、全量 pytest（预期 194 passed）。
4. 以固定 `--build-date`（沿用原值或经批准采用新值）构建 production，重算并记录新的 HTML / manifest 哈希；验证 Manifest v2 Schema 通过。
5. 使用 `release_archive.py create` 新建归档条目（新版本目录名，不覆盖旧条目），追加 `releases/index.json`，并执行 `backup` 与 `restore` 验证。
6. 使用 `package.py` 重新打包并生成新的 `.sha256`。
7. 对**新条目**运行 `release_gate.py`，保存新的门槛报告。
8. 提交并记录新提交哈希与工作树状态；不创建 Git tag、不创建正式 Release Record、不对外投递。

### 7.4 回退

若升版后需回退：恢复 `config/atlas.yaml` 的 `registry_version` 为 `1.0.0` 并 revert 对应提交；新产生的归档条目按 D-25 不删除，可标记为 `withdrawn`（但其 HTML/清单本身仍自洽）。

---

## 8. 不确定性与历史证据缺口

1. **P0 治理文件 `governance/registry-version-semantics.md` 两处与 Git 事实不符（本次查实）：**
   - §2 写"Taxonomy 已从 1.0 走到 1.1（新增 3 个 Topic）"——Git 中 `taxonomy_version` 自初始提交 `cae9a19` 起就是 `1.1`，从未有提交把它从 1.0 改为 1.1，也未因 Topic 新增而改值；`5e522fc` 只改了描述文字。Phase A 报告第 80 行也确认"未因本次描述同步而升版本"。
   - §4 写"新增 3 个节点、2 条资源、2 条资源链接，并新增 3 条 Taxonomy Event"——只计入了 Phase A 整改提交 `5e522fc` 的 2 条资源 / 2 条链接；从 1.0.0 冻结以来实际新增的是 **3 节点、8 资源、17 关系、14 资源链接、3 事件**。
   建议在用户批准升版后一并修正，本轮未改。
2. **`registry_version` 的语义有两种历史口径：** 文档库 `Canonical-ID-Registry-V1.0.md` §7 定义为"节点身份注册表版本"，P0 治理文件定义为"整个 Registry 数据集版本"。Git 只能证明字段值何时写入，不能证明最初设置该字段时的意图；语义扩展是 2026-12-15 P0 的成文行为。需要用户确认采用宽口径还是窄口径作为今后的升版触发规则。
3. **`taxonomy_version: 1.1` 的来源早于本仓库：** 它随初始文档基线（Taxonomy 冻结）进入仓库，仓库内没有从 1.0 到 1.1 的提交证据；其历史只能在文档库外的早期记录中寻找，本次调查无法进一步验证。
4. **D-17 的"Registry Version 1.0 → 1.1"为何未落到 `config/atlas.yaml`：** 没有提交、Issue 或日志解释；从 Git 事实只能判断为 Phase A 实施时只更新了文档、Registry 数据与 `taxonomy.yaml` 描述，漏改配置字段。属于执行遗漏而非数据冲突，无进一步证据可补。
5. **`文档库/02-分类与身份/Canonical-ID-Registry-V1.0.md` 不在 Git 管理下：** 其 Accepted 时间与修改历史无法用提交哈希逐条追溯，只能以文档正文所载的 "Status: Accepted" 与 `项目决策记录.md` §12.1 的 D-17 Accepted 记录为凭。

---

## 9. 本轮只读约束确认

- 未修改任何版本值（`config/atlas.yaml`、`registry/*.yaml`、`schemas/` 全部未动）。
- 未修改 Registry 记录与 Taxonomy Baseline。
- 未重新构建、未覆盖 `dist/` 产物、未修改 Manifest v2。
- 未修改或新增归档条目（`releases/v0.1.0-20261215/` 原样保留）。
- 未创建 Release Record 或 Git Tag，未对外发布。
- 本次唯一写入：本报告文件及其文档库副本。

---

**End of Step 3.5.7 Report — 等待用户决定是否实施 `registry_version` → `1.1.0`。**
# Registry Version Semantics（D-20 P0 核对 + D-28 实施记录）

**Status:** Implemented（D-28.1 已执行：1.0.0 → 1.1.0；Step 3.6.2 按 D-28.2 累积升至 1.19.0；当前值以 `config/atlas.yaml` 为准）
**Date:** 2026-12-16
**Decisions:** D-20 Versioning & Version Semantics；D-28 Registry Version Upgrade & Semantics

本文件说明仓库里那些看起来像“Registry 版本”的数字各自代表什么、如何独立管理，以及 `registry_version` 从 `1.0.0` 累积到当前 `1.19.0` 的升版记录（当前值以 `config/atlas.yaml` 为唯一来源）。

## 1. 字段映射

| 字段 | 位置 | 当前值 | 语义 | 变更时机 |
|---|---|---|---|---|
| `versions.registry_version` | `config/atlas.yaml` | `1.19.0` | **整个 Registry 数据集**的版本（Nodes + Relationships + Resources + Resource Links + Taxonomy Events 的整体状态，D-28.2） | 上述数据集的实际内容或语义发生变化时 |
| `taxonomy_version` | `registry/taxonomy.yaml` → `items[0]` | `1.1` | **Taxonomy 分类体系**的版本（分类结构、域/Track/Module/Topic 划分） | 分类结构变化时 |
| Node Record `version` | `registry/nodes.yaml` 每条 item | `1.0.0` | **单条 Knowledge Node 记录**的版本 | 该节点的登记字段变化时 |
| `registry_schema_version` | `config/atlas.yaml` | `1.0` | Registry 数据结构的 **JSON Schema 契约**版本 | Schema 文件变更时 |
| `schema_version` | 各 `registry/*.yaml` 顶层 | `1.0` | 该文件遵循的 Schema 契约版本，与上一行同源 | 同上 |
| `node_specification_version` | `config/atlas.yaml` | `1.1` | Node Specification 规范文档版本 | 规范文档改版时 |
| `roadmap_version` | `config/atlas.yaml` | `1.1` | Roadmap 结构基线版本 | 路线图结构变化时 |
| `content_template_version` | `config/atlas.yaml` | `1.0` | 文档模板版本 | 模板变化时 |
| `atlas_version` | `config/atlas.yaml` | `0.1.0` | **唯一对外发布版本** | 发布决策（D-20） |
| `content_version` | 每篇 Markdown Frontmatter | `1.0.0`（121 篇已发布内容） | 单篇内容的版本 | 内容修订（D-20 / content-lifecycle） |

## 2. 四个易混版本的边界（D-28.3）

| 版本 | 管什么 | 不管什么 |
|---|---|---|
| **Registry Version**（`registry_version`） | 整个 Registry 数据集的版本：Nodes、Relationships、Resources、Resource Links、Taxonomy Events | 不管数据契约结构（那是 Registry Schema Version），不管分类体系（那是 Taxonomy Version），不管单条节点记录（那是 Node Record Version） |
| **Taxonomy Version**（`taxonomy_version`） | 分类体系版本（分类结构、域 / Track / Module / Topic 划分） | 不随 Registry 数据集变化而自动变化；也不用于推导 Registry Version |
| **Registry Schema Version**（`registry_schema_version` / `schema_version`） | Registry 数据结构的 JSON Schema 契约 | 与 Registry Version 独立管理；数据内容变化不改变契约版本 |
| **Node Record Version**（`nodes.yaml` 每条记录的 `version`） | 单条 Knowledge Node 记录的版本 | 不是 Registry Version，也不是 Node Specification 版本 |

`registry/nodes.yaml` 顶层没有 `version` 字段；文件中出现的 `version: 1.0.0` 全部位于 `items[]` 内，是节点记录级版本（`KA-N-000001` 起每条一份）。

## 3. Registry Version 的版本化范围与触发规则（D-28.2）

采用**整个 Registry 数据集**作为版本化范围，包含五类数据：

- Nodes（`registry/nodes.yaml`）
- Relationships（`registry/relationships.yaml`）
- Resources（`registry/resources.yaml`）
- Resource Links（`registry/resource_links.yaml`）
- Taxonomy Events（`registry/taxonomy_events.yaml`）

规则：

1. 影响上述数据集合**实际内容或语义**的变更，均须评估 Registry Version 是否升级。
2. 纯格式、注释和不影响数据含义的排版调整**不触发**升版。
3. Registry Version 与 Registry Schema Version 独立管理；与 Taxonomy Version、Atlas Version、Roadmap Version、Node Specification Version、Node Record Version 均互不推导。
4. 升级级别遵循 D-20 语义：向后兼容的增量采用 MINOR，破坏兼容性的变更采用 MAJOR。

## 4. 历史事实核对（D-28.3 更正）

1. **`taxonomy_version` 自初始提交 `cae9a19`（2026-12-15 01:27:02 +0800）起就是 `1.1`。** 仓库 Git 历史中没有任何提交把 `taxonomy_version` 从 `1.0` 改为 `1.1`；新增三个 Topic 的提交（`beab788`）没有改变该值，`5e522fc` 只同步了 `taxonomy.yaml` 的描述文字（`taxonomy_version` 仍为 `1.1`）。此前“Taxonomy 在新增 3 个 Topic 时由 1.0 升至 1.1”的表述不准确，已撤回。
2. **初始冻结（`cae9a19`，`registry_version: 1.0.0`，126 节点）以来的 Registry 实际增量：**

   | Registry 类型 | 新增数量 | 新增标识 | 来源提交 |
   |---|---:|---|---|
   | Nodes | 3 | `KA-N-000127`–`KA-N-000129`（Topic） | `beab788` |
   | Relationships | 17 | `KA-REL-000010`–`KA-REL-000026` | `beab788` |
   | Resources | 8 | `KA-R-000008`–`KA-R-000015` | `beab788`（6）+ `5e522fc`（2） |
   | Resource Links | 14 | `KA-RL-000009`–`KA-RL-000022` | `beab788`（12）+ `5e522fc`（2） |
   | Taxonomy Events | 3 | `KA-EVT-000001`–`KA-EVT-000003`（Created） | `beab788` |

   以上均为**纯新增**：既有 126 节点、9 关系、7 资源、8 资源链接逐字段未变，零删除、零改写。此前“新增 3 节点、2 资源、2 资源链接”的统计只计入了 `5e522fc` 的整改改动，已更正。

## 5. D-28.1 升版记录（2026-12-16）

- **变更：** `config/atlas.yaml` → `versions.registry_version`: `1.0.0` → **`1.1.0`**（MINOR，向后兼容）。
- **依据：**
  1. D-17 已 Accepted，明确批准 **Registry Version 1.0 → 1.1**（见文档库 `项目决策记录.md` §12.1 与 `Canonical-ID-Registry-V1.0.md` §9.1）；文档层已记录升版，但仓库配置当时漏改。
  2. 初始冻结后 Registry 数据集发生了纯增量扩展（见 §4 统计）。
  3. 本次升版**不是**根据 `taxonomy_version` 推导——`taxonomy_version` 始终为 `1.1`，与本次变更无因果关系；采用三段式 `1.1.0` 亦在书写形态上与两段式 `1.1` 区分。
- **未变化：** Atlas Version `0.1.0`、Taxonomy Version `1.1`、Roadmap Version `1.1`、Node Specification Version `1.1`、Registry Schema Version `1.0`、Node Record Version `1.0.0`。
- **说明：** 本次是已批准版本决定（D-17 / D-28）的执行落实，不是新增 Taxonomy 变更，也不修改任何 Registry 数据记录。

## 6. 约束与回归

- 六份 Registry JSON Schema 未改；各 `registry/*.yaml` 顶层 `schema_version: "1.0"` 未动。
- V1–V6 校验语义未改。
- `build/tests/test_release_governance.py` 固定“版本字段唯一来源”“Manifest 版本字段与来源一致”“不存在重复概念的版本字段”，会随 `config/atlas.yaml` 自动验证当前 `registry_version`（现为 `1.19.0`）的输出。
- 历史产物（`releases/v0.1.0-20261215/`）中记录的 `registry_version: 1.0.0` 为其构建时的真实值，按 D-25 append-only 规则保持不改。

## 7. D-28.2 累积数据变更升版记录：1.1.0 → 1.2.0（2026-12-16，Step 3.6.2）

- **变更：** `config/atlas.yaml` → `versions.registry_version`: `1.1.0` → **`1.2.0`**（MINOR，向后兼容）。
- **依据：** Step 3.6.1 在 Registry 数据集中新增 32 条 Resources（`KA-R-000016`–`KA-R-000047`）与 46 条 Resource Links（`KA-RL-000023`–`KA-RL-000068`），既有记录未删除、未改写。按 D-28.2，Resources 与 Resource Links 属于 Registry 数据集版本化范围，纯增量扩展应评估并执行 MINOR 升版。Step 3.6.1 结束时漏改版本号，本次在继续内容生产前补齐。
- **未变化：** Atlas Version `0.1.0`、Taxonomy Version `1.1`、Roadmap Version `1.1`、Node Specification Version `1.1`、Registry Schema Version `1.0`、Node Record Version `1.0.0`；六份 Registry JSON Schema、各 Registry 文件顶层 `schema_version: "1.0"`、十篇已发布正文均未改。
- **后续规则：** Step 3.6.2 及后续每批次新增 Resources / Resource Links 后，按同一规则评估 Registry Version；内容由 Missing 进入 Draft 不改变 Registry 数据记录，不单独触发 Registry Version 变化；Atlas Version 仅在正式发布决策时变化。

## 8. D-28.2 累积数据变更升版记录：1.2.0 → 1.3.0（2026-12-16，Step 3.6.2 Batch 2–3）

- **变更：** `config/atlas.yaml` → `versions.registry_version`: `1.2.0` → **`1.4.0`**（MINOR，向后兼容）。
- **依据：** Step 3.6.2 Batch 2 新增 14 条 Resources（`KA-R-000048`–`KA-R-000061`）与 40 条 Resource Links（`KA-RL-000069`–`KA-RL-000108`）；Batch 3 新增 8 条 Resources（`KA-R-000062`–`KA-R-000069`）与 26 条 Resource Links（`KA-RL-000109`–`KA-RL-000134`）。两批均为纯增量，未删除、未改写既有记录。按 D-28.2，Resources 与 Resource Links 属于 Registry 数据集版本化范围，累积增量应执行 MINOR 升版；本次将 Batch 2 与 Batch 3 的累积变更合并为一次 `1.4.0` 升版。
- **未变化：** Atlas Version `0.1.0`、Taxonomy Version `1.1`、Roadmap Version `1.1`、Node Specification Version `1.1`、Registry Schema Version `1.0`、Node Record Version `1.0.0`；六份 Registry JSON Schema、各 Registry 文件顶层 `schema_version: "1.0"`、既有 Published 正文均未改。
- **后续规则：** 后续批次新增 Resources / Resource Links 后继续按同一规则评估 Registry Version；内容由 Missing 进入 Draft 不单独触发版本变化。

## 9. D-28.2 增量变更升版记录：1.3.0 → 1.4.0（2026-12-16，Step 3.6.2 Batch 4）

- **变更：** `registry_version`: `1.3.0` → **`1.4.0`**（MINOR）。
- **依据：** Batch 4 复用既有 Resources，新增 23 条 Resource Links（`KA-RL-000135`–`KA-RL-000157`），属于 Registry 数据集纯增量变更。
- **未变化：** Schema / Taxonomy / Atlas Version 与所有既有 Published 正文。


## 10. 1.4.0 → 1.5.0（2026-12-16，Step 3.6.2 Batch 5）

Batch 5 新增 6 篇 Module Draft（KA-N-000063、065、067、068、069、072），复用既有 Resources，不新增 Resource；新增 22 条 Resource Links（KA-RL-000158–KA-RL-000179）。依据 D-28，Registry Version 由 1.4.0 升至 1.5.0。Registry Schema Version 保持 1.0，Taxonomy Version 保持 1.1，Atlas Version 保持 0.1.0。


## 11. 1.5.0 → 1.6.0（2026-12-16，Step 3.6.2 Batch 6）

Batch 6 新增 6 篇 Module Draft（KA-N-000059、060、070、071、073、074），复用既有 Resources，新增 21 条 Resource Links（KA-RL-000180–KA-RL-000200）。依据 D-28，Registry Version 由 1.5.0 升至 1.6.0；Schema 1.0、Taxonomy 1.1、Atlas 0.1.0 不变。


## 12. 1.6.0 → 1.7.0（2026-12-16，Step 3.6.2 Batch 7）

Batch 7 新增 6 篇 Module Draft（KA-N-000046–000049、000051、000052），新增 16 条 Resource Links（KA-RL-000201–KA-RL-000216），复用既有 Resources。Registry Version 1.6.0 → 1.7.0。


## 13. 1.7.0 → 1.8.0（2026-12-16，Step 3.6.2 Batch 8）

Batch 8 新增 6 篇 Module Draft（KA-N-000053–000058），新增 22 条 Resource Links（KA-RL-000217–KA-RL-000238），复用既有 Resources。Registry Version 1.7.0 → 1.8.0。


## 14. 1.8.0 → 1.9.0（2026-12-16，Step 3.6.2 Batch 9）

Batch 9 新增 6 篇 Module Draft（KA-N-000075/079/080/083/084/077），新增 18 条 Resource Links（KA-RL-000239–KA-RL-000256），复用既有 Resources。Registry Version 1.8.0 → 1.9.0。

## 15. 1.9.0 → 1.10.0（2026-12-16，Step 3.6.2 Batch 10）

Batch 10 新增 6 篇 Module Draft（KA-N-000078/081/082/085/087/088），新增 18 条 Resource Links（KA-RL-000257–KA-RL-000274），复用既有 Resources。Registry Version 1.9.0 → 1.10.0。

## 16. 1.10.0 → 1.19.0（2026-12-17，Step 3.6.2 Batch 11–19）

Batch 11–19 完成剩余 51 篇 Missing Module Draft，每批新增 Resource Links（复用既有 Resources），Registry Version 按批 MINOR 递增至 1.19.0。D-30 的 17 条 Title Collision Allowlist 记录属于独立治理注册表变更，不改变 Registry Version。

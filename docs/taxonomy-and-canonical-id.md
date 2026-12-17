# Taxonomy 与 Canonical ID

本文说明知识地图的分类结构、身份规则、Display Code、层级关系与治理约束。修改这些内容前必须先阅读 `governance/` 中的相关规则与决策。

## 1. 节点类型与当前基线

| 类型 | 数量 | 说明 |
|---|---:|---|
| Domain | 1 | 根领域 `KA-N-000001`，唯一的根节点 |
| Track | 7 | 领域内的一级组织单元，共 7 个 Track |
| Module | 118 | Track 下的知识模块，是内容建设与审查的主要单元 |
| Topic | 3 | 特定 Module 下的独立专题，不等同于新增 Track |
| **合计** | **129** | Registry 中的全部 Knowledge Node |

7 个 Track 及 Module 数量：

| Display Code | Track | Canonical ID | Module 数 | Topic 数 |
|---|---|---|---:|---:|
| 00 | 跨领域共同技术底座 | `KA-N-000002` | 15 | 0 |
| 01.1 | AI 应用与 Agent 系统工程 | `KA-N-000003` | 19 | 2 |
| 01.2 | 多模态与生成式模型 | `KA-N-000004` | 16 | 0 |
| 02.1 | 大模型算法与后训练 | `KA-N-000005` | 16 | 0 |
| 02.2 | AI 训练与推理系统 / Infra | `KA-N-000006` | 19 | 1 |
| 03.1 | 具身智能、机器人与自动驾驶 | `KA-N-000007` | 21 | 0 |
| 03.2 | 工业 AI 应用 | `KA-N-000008` | 12 | 0 |
| **合计** | | | **118** | **3** |

3 个 Topic：

| Display Code | Topic | Canonical ID | 父 Module |
|---|---|---|---|
| 01.1.03.01 | Agent 循环与终止条件 | `KA-N-000127` | `KA-N-000026` Agent 架构 |
| 01.1.07.01 | 文档切分与索引策略 | `KA-N-000128` | `KA-N-000030` RAG 与知识系统 |
| 02.2.02.01 | CUDA 执行模型与内存层次 | `KA-N-000129` | `KA-N-000076` GPU 计算与 CUDA 基础 |

该基线已由 Taxonomy Governance 与 D-17 批准，并在 `config/build.yaml` 的 `expected_counts` 中固化。V3 校验会拒绝偏离；不得通过修改安全基线来吸收未经批准的新增节点。

## 2. Canonical ID

- 格式：`KA-N-XXXXXX`，六位数字，从 `000001` 起顺序分配。
- **唯一且永久：** 节点创建时分配；改名、移动、翻译或调整 Display Code 都不改变 Canonical ID。
- **不得重用：** 即使节点被标记为 Deprecated 或合并，其 ID 仍保留，不分配给新节点。
- **文件名即身份：** Module 文档名与 Topic 文档名均为 `<canonical_id>.md`，Frontmatter 的 `canonical_id` 必须与文件名一致。
- 资源与其它实体使用独立前缀：Resource `KA-R-XXXXXX`、Resource Link `KA-RL-XXXXXX`、Relationship `KA-REL-XXXXXX`、Taxonomy Event `KA-EVT-XXXXXX`、标题碰撞例外 `KA-TC-XXXXXX`。

V3 校验检查 ID 唯一性、前缀、父子类型合法性与数量基线；V4 校验检查正文与 Registry 中出现的引用是否指向已存在节点。

## 3. Display Code

Display Code 是展示与稳定排序用的层级编码，不是身份：

- Domain 使用 `ROOT`。
- Track 使用 `00`–`03.2` 等后缀编码；Module 为 `<track-code>.<nn>`（如 `01.1.03`）；Topic 为 `<parent-module-code>.<nn>`（如 `01.1.03.01`）。
- V3 检查 Display Code 前缀是否与父链一致；展示层（Track README、HTML 导航、搜索索引）从 Registry 读取，不另行维护第二份映射。
- 修改 Display Code 属于治理变更，不能与普通内容编辑混在同一提交，且不得改变 Canonical ID。

## 4. 层级与父子导航

- `parent_id` 是层级的唯一权威字段；不存储冗余的 `domain_id` 或 `track_id`。
- Domain 的 `parent_id` 为 `null`；Track 的父节点必须是 Domain；Module 的父节点必须是 Track；Topic 的父节点必须是 Module。
- 禁止循环父子链；V3 校验执行父节点存在性、类型匹配与循环检查。
- 派生导航（Track README、HTML 侧栏/导航、搜索索引的 `order`）必须与 Registry 的 `parent_id` 与 `display_code` 一致。当前 7 个 Track README 的 Module 列表状态列与 118 篇 Module 文档一致：81 篇表格修复修订为 `Published（1.0.1）`，其余 37 篇为 `Published（1.0.0）`。
- Topic 不是独立 Track；在 HTML 导航中挂在其父 Module 之下，并在搜索索引中紧随父 Module。

## 5. 三类关系不要混淆

| 关系类型 | 存储位置 | 语义 | 示例 |
|---|---|---|---|
| 父子层级 | `registry/nodes.yaml` 的 `parent_id` | 分类归属，每个节点只有一个主归属 | Module 属于 Track，Topic 属于 Module |
| 语义关系 | `registry/relationships.yaml` | 节点间的依赖、相关、应用关系 | `Depends-On`、`Related-To`、`Applied-In` |
| 资源覆盖 | `registry/resource_links.yaml` | 资源对节点的支撑关系 | `Covers`、`Explains`、`Implements`、`Evaluates`、`Demonstrates` |

- 当前 26 条语义关系：13 条 `Related-To`、10 条 `Depends-On`、3 条 `Applied-In`，全部为 `Active`，端点和自引用由 V4 校验。
- 跨 Track 的语义关系与正文交叉引用共同表达跨领域关联；当前正文含 558 处节点引用（其中 200 处跨 Track），全部指向 Registry 中已存在的节点。
- 资源关联记录不重复资源元数据；一条 Resource Link 由 `(resource_id, node_id, link_type)` 唯一确定，当前 424 条均无重复且端点存在。

## 6. 资源与证据字段

- Resource 记录在 `registry/resources.yaml`；证据等级 `evidence_level` 为 `E1`（一手论文、官方规范/文档、标准等）、`E2`（高质量二手资料/课程）、`E3`（工程文章/教程等实践来源）。当前 69 条资源：65 条 E1、2 条 E2、2 条 E3。
- `quality_level` 为质量分级（如 `A`/`B`）；当前 `KA-R-000006`（MCP Specification）标注“质量等级待编辑评估”，是显式保留的待评估项，不得臆造等级。
- 所有 121 个已发布内容节点至少有一条 Resource Link，且至少有一条 E1 资源关联；正文中出现的 413 个资源引用均存在对应 Resource Link。
- 证据等级高不等于正文引用充分；审查时仍需检查资源与所支撑论断的相关性。

## 7. 公开可见性决策（D-13 / D-14 / D-19）

- **D-13：** Production 公开分类结构（包括未发布但符合条件的 Module 标题），但不暴露未发布正文。
- **D-14：** Production 搜索分 `taxonomy` 与 `content` 两层；未发布正文不进入搜索索引；无正文条目标注“内容尚未发布”且不可点击。
- **D-19：** Production 公开符合条件的 Active Module 与 Active Topic 的分类元数据（名称、英文名、Display Code、别名等）；内部审查字段、Summary/Definition 的未批准公开部分不暴露。
- 当前所有 118 个 Module 与 3 个 Topic 均已发布，Production 中 121 条 content 搜索条目均对应已发布正文；7 条 Track 条目为 `taxonomy` 层且 `navigable: true`。

## 8. 标题碰撞治理（D-29 / D-30）

- 当未发布 Module 的规范标题与已发布正文中的通用技术术语精确碰撞时，必须通过 D-29 / D-30 治理流程显式登记 allowlist；不得自动放宽 V6。
- `registry/title_collision_allowlist.yaml` 保留 20 条已批准记录。当前所有涉及节点均已通过正常审查变为 `Published`，生命周期感知的碰撞校验将已满足的例外视为过期/满足；新增例外仍需要新的明确批准。
- V6 仍阻止非发布节点标题/正文泄漏为 article；allowlist 仅处理“标题被已发布正文作为术语提及”的窄范围场景。

## 9. 修改约束清单

修改 Taxonomy 或身份数据前，确认：

1. 是否已有对应治理决策与 Taxonomy Event（如涉及结构变化）？
2. 是否保持 Canonical ID 与既有节点文件不变？
3. 是否同步更新 `registry/nodes.yaml`、必要的关系/关联记录、Track README 与测试基线？
4. 是否运行了 V3/V4 校验、全量 pytest 与三模式 validate？
5. 是否避免把治理变更与普通内容/文档修改混为一个提交？
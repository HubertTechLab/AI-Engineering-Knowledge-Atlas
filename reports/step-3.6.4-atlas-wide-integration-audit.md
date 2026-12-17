# Step 3.6.4 — Atlas-wide Integration Audit Report

- **日期：** 2026-12-17
- **审计对象：** AI Engineering Knowledge Atlas（本地仓库，最终仓库根目录以仓库自身为准）
- **审计基线 HEAD：** `63a83a1`（Step 3.6.3 最终交接提交）；`registry_version: 1.19.0`
- **方法：** 只读脚本直接从 `registry/*.yaml`、`tracks/`、`topics/`、`config/*.yaml`、`governance/`、`reports/step-3.6.1-content-production-backlog.*` 与 Production HTML 读取并交叉核对；仅对确凿的集成/维护缺陷做最小修复。
- **约束遵守：** 未修改 Taxonomy Baseline、Canonical ID、Display Code、已发布正文、生命周期与质量门槛、V1–V6 规则；未创建 Release Record / Git Tag；未加密；未推送 GitHub；未删除 Standalone HTML。

## 1. 结论摘要

**集成审计通过。** 当前 Atlas 的 7 个 Track、118 个 Published Module、3 个 Published Topic（共 121 篇发布内容、129 个 Knowledge Node）在 Registry、内容元数据、Backlog、Track 导航与 Production HTML 之间保持一致。发现并修复了 5 类确凿的集成/维护缺陷（均为派生导航、配置注释、过时文档、报告中的本机路径与校验提示语，不涉及正文内容或身份数据），无未解决 Critical 问题。

| 核对项 | 期望 | 实际 | 结果 |
|---|---:|---:|---|
| Track | 7 | 7 | 通过 |
| Published Module | 118 | 118 | 通过 |
| Published Topic | 3 | 3 | 通过 |
| 已发布内容文档 | 121 | 121 | 通过 |
| 缺失文档 / 孤儿发布内容 | 0 | 0 | 通过 |
| Knowledge Node | 129 | 129（1 Domain + 7 Track + 118 Module + 3 Topic） | 通过 |
| 全部节点状态 | Active | `Active: 129` | 通过 |
| Canonical ID 唯一数 | 129 | 129 | 通过 |
| Display Code 唯一数 | 129 | 129 | 通过 |
| 资源 | 69 | 69 | 通过 |
| Resource Links | 424 | 424 | 通过 |
| Relationships | 26 | 26 | 通过 |
| Production HTML `<article>` | 121 | 121，全部 `Published` | 通过 |
| Search index 条目 | 128 | 128（7 Track + 118 Module + 3 Topic） | 通过 |

## 2. Taxonomy 与层级

- **节点类型：** Domain 1、Track 7、Module 118、Topic 3，合计 129；全部为 `Active`。
- **唯一性：** Canonical ID 与 Display Code 各 129 个且均唯一。
- **层级合法性：** 无父子类型错误、无循环、无孤立节点；3 个 Topic 的目录路径均匹配其父 Module。
- **各 Track 分布：**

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

- **Topic 父子对应：** `KA-N-000127` → `KA-N-000026`；`KA-N-000128` → `KA-N-000030`；`KA-N-000129` → `KA-N-000076`，路径与父 Module 一致。
- **Taxonomy Events：** 3 条 Topic Created 事件保留；未修改 `registry/taxonomy_events.yaml`。

## 3. 内容文档与元数据

- **文档数量：** 121 篇（118 Module + 3 Topic），无缺失、无重复、无孤儿文档。
- **Frontmatter 状态：** `content_status: Published` 121；`review_status: Reviewed` 121；`content_version: 1.0.0` 121。
- **审查日期：** `last_reviewed_at` 为 2026-12-17 的 111 篇（Step 3.6.3 审查发布），2026-12-15 的 10 篇（既有已发布内容，未改动）。
- **类型一致性：** 所有文档的 `content_type` 与 Registry 节点类型一致（Module 文档为 `module`，Topic 文档为 `topic`）。审计脚本早期曾误用 `node_type` 字段读取文档 Frontmatter 而产生假警报，核实后确认文档契约字段为 `content_type`，**不是缺陷**，未修改文档。
- **已发布正文：** Step 3.6.4 未改写任何已发布正文。

## 4. 关系、资源与 Resource Links

### 4.1 语义关系（26 条）

| 关系类型 | 数量 |
|---|---:|
| Related-To | 13 |
| Depends-On | 10 |
| Applied-In | 3 |
| **合计** | **26** |

- 全部 `Active`，端点存在，无自引用、无重复；跨 Track 语义关系 7 条。
- Depends-On 依赖链（10 条）端点均为有效 Module；无循环依赖报告。

### 4.2 资源（69 条）

| 维度 | 分布 |
|---|---|
| 类型 | Research Paper 49、Documentation 13、Tutorial 2、Course 1、Dataset 1、Repository 1、Article 1、Technical Report 1 |
| 证据等级 | E1 65、E2 2、E3 2 |
| 质量等级 | A 67、B 1、未评估（`null`）1 |
| 状态 | Active 69 |

- `quality_level: null` 的 1 条为 `KA-R-000006`（MCP Specification），其说明明确标注质量等级待编辑评估，Schema 校验通过；保留为显式待评估项，未臆造等级。
- 2 条 E2（`KA-R-000007` CS229、`KA-R-000034` The Annotated Transformer）与 2 条 E3（`KA-R-000018` The Illustrated Transformer、`KA-R-000028` Anthropic context engineering）元数据与证据等级保持一致。

### 4.3 Resource Links（424 条）

| 维度 | 分布 |
|---|---|
| 关联类型 | Explains 384、Covers 29、Implements 7、Evaluates 3、Demonstrates 1 |
| 覆盖程度 | Partial 409、Full 10、Introductory 5 |
| 节点类型 | Module 421、Topic 3 |

- 无重复 `(resource_id, node_id, link_type)` 三元组，无外键断裂。
- 121 个已发布内容节点均至少有 1 条 Resource Link，且均至少有 1 条 E1 资源关联。
- 69 个资源均至少被 1 条 Link 引用。
- 正文共出现 413 个唯一资源 ID，全部存在于 `registry/resources.yaml` 且已关联到对应节点；另有 11 条既有 Resource Link 未在正文重复列出（旧 Pilot 初始关联），仍然有效，不视为缺陷。
- 未新增或重复分配 Resource / Resource Link ID。

## 5. 交叉引用与依赖引用

- **正文节点引用：** 总数 558，全部指向 Registry 中存在的节点；跨 Track 正文引用 200 处。
- **HTML 内部链接：** 4,157 个 `href="#..."`，157 个唯一锚点，缺失目标 0；784 个正文 `.node-ref` 链接全部可解析；121 个导航链接全部可解析。
- **未发布 / 无正文节点引用：** 0（所有内容均已发布）。
- **跨领域索引：** `indexes/04-cross-domain-knowledge-index/README.md` 原先声称存在由 tags/relationships 自动生成的独立索引，实际并无该产物；已改为如实说明当前跨领域关系由 `relationships.yaml` 与正文引用表达，未伪造索引文件。

## 6. 导航、搜索索引与显示一致性

- **7 个 Track README：** 原先把 118 行 Module 全部标为 `待编写`（111）或 `初稿（In Review）`（7），与全部 `Published` 不一致。已按 Registry 的 Display Code、名称与正文状态批量修正为 `Published（1.0.0）`，共 118 行；核对代码/名称与 Registry 无差异。
- **Production HTML：**
  - `dist/AI-Engineering-Knowledge-Atlas.html` 大小 2,884,339 bytes，SHA-256 `1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`。
  - 121 个 `<article>` 全部 `data-content-status="Published"`。
  - 搜索索引 128 条：content 层 121（118 Module + 3 Topic）、taxonomy 层 7（7 Track）；ID 唯一 128 个；Display Code / 标题与 Registry 全部匹配（0 处不一致）。
  - 无外部 script/link、CSS 无远程 `url()`；`<!DOCTYPE html>`、`lang="zh-CN"`、搜索输入框存在。
  - 浏览器实测（Playwright MCP，对本地静态 HTTP 服务加载单文件）：文章 121、published 121、搜索条目 128、导航链接 121、无 `.nav-missing`；搜索“强化学习”返回 19 个匹配并展示前 12 个，首条链接 `#KA-N-000066` 点击后目标存在；点击正文节点引用 `#KA-N-000010` 后目标存在；页面内所有 `a[href^="#"]`（4,157）缺失目标 0；外部 script/link 0；网络请求仅文档自身 1 个。仅本地测试服务器自动请求 `favicon.ico` 返回 404，属于浏览器默认请求而非 HTML 引用缺陷，无应用脚本错误。

## 7. 跨文档状态一致性

| 记录 | 当前描述 | 与 121/121 一致 |
|---|---|---|
| `registry/nodes.yaml` 等 7 个 Registry 文件 | 129 节点、69 资源、424 Link、26 关系、版本 1.19.0 | 通过 |
| Article Frontmatter（121 篇） | Published / Reviewed / 1.0.0 | 通过 |
| `reports/step-3.6.1-content-production-backlog.yaml` 与 `.md` | Module Published 118、Accepted 0、Draft 0、Missing 0；Topic 3（不计入 118 Module Backlog） | 通过（无需改动） |
| 7 个 Track README（派生导航） | 118 行全部 `Published（1.0.0）` | 修复后通过 |
| Production HTML 与 Manifest | 121 published documents、118 modules、3 topics、unpublished 0、search 128 | 通过 |
| `governance/registry-version-semantics.md` | 顶部原仍写 1.4.0/十篇；已更新为当前 1.19.0 / 121 篇并保留历史章节 | 修复后通过 |
| `config/atlas.yaml` | `atlas_version 0.1.0`、`registry_version 1.19.0`、`roadmap_version 1.1`、`encryption false` / `encrypted_archive_status deferred` | 修复后通过 |
| Roadmap | 仓库内没有独立 Roadmap 文件；仓库以其可执行落实（config、governance、registry、build）为准，`config/atlas.yaml` 记录 `roadmap_version: 1.1`，与 governance 一致 | 无不一致 |

## 8. 发现并修复的集成/维护缺陷

| # | 缺陷 | 证据 | 修复 | 性质 |
|---|---|---|---|---|
| 1 | 7 个 Track README 导航状态列陈旧（118 行显示待编写/初稿） | 与 118 篇 Published 文档和 Registry 状态矛盾 | 仅更新状态列为 `Published（1.0.0）`，保留 Display Code、名称与顺序 | 派生导航缺陷 |
| 2 | `config/atlas.yaml` 的 `distribution.encrypt_archive: true` 与 D-16/D-24 及 `build/config/production.yaml` 的 `encrypted_archive: false` / `deferred` 矛盾 | D-16/D-24 明确加密延期；代码未直接读取该字段 | 改为 `false` 并加 `encrypted_archive_status: "deferred"` 与治理注释；未启用加密 | 配置一致性缺陷 |
| 3 | `config/build.yaml` 的 Pilot 注释仍称 “118 documents are still NOT created” | 当前 118/118 已完成 | 改为历史 Pilot 回归基线说明，未改任何基线列表 | 过时注释 |
| 4 | `governance/registry-version-semantics.md` 顶部当前值仍是 1.4.0 / 十篇 | 当前 Registry 1.19.0 / 121 篇 | 更新顶部状态、字段表与示例描述，保留历史章节 | 治理文档陈旧 |
| 5 | `indexes/04-cross-domain-knowledge-index/README.md` 声称会自动生成独立索引产物 | 仓库无该产物 | 如实说明当前无独立索引，跨领域关系由 `relationships.yaml` 与正文引用表达 | 文档与实现不符 |
| 6 | 受跟踪历史报告含本机绝对路径，`reports/step-3.6.3-production-build.json` 含本机绝对文件路径 | 卫生与 GitHub 就绪扫描发现 | 将 7 个受跟踪报告/JSON 中的本机路径替换为 `<repo-root>`/`<repo-parent>`/`<temp>` 或仓内相对路径；仅改路径表述 | 敏感路径清理 |
| 7 | V5 INFO 消息在 118/118 时仍追加 “(remaining modules intentionally deferred)” | 校验输出与完成状态矛盾 | 仅在覆盖未完成时保留该短语；118/118 时输出 “all modules covered” | 校验提示语（未改校验逻辑） |

以上修复对应提交 `d53a043`（修复项），并已通过全量测试与三模式校验复验。

## 9. 保留的治理与内容事实（未改动）

- Taxonomy Baseline（1 Domain / 7 Track / 118 Module / 3 Topic）未变；Canonical ID 与 Display Code 未变。
- 121 篇已发布正文、Frontmatter 内容状态/版本/审查信息未变。
- D-13、D-14、D-17、D-19、D-20 至 D-30 语义未变；`registry/title_collision_allowlist.yaml` 的 20 条记录原样保留；所有相关节点均已 Published，生命周期感知校验仍有效。
- `releases/` 既有历史 candidate 未变；未创建新的 Release Record 或 Git Tag。

## 10. 结论与后续

Atlas 集成状态一致、无断链、无孤儿内容、无 Draft/Missing 残留；Production HTML 与源数据一致且可离线运行。无需要人工裁决的治理/许可冲突阻塞本次集成收尾。仅有一个非阻塞的发布决策待用户确认：项目 License 与 GitHub 公开范围（见 `reports/step-3.6.4-github-readiness-assessment.md` 与 `docs/license-decision.md`）。
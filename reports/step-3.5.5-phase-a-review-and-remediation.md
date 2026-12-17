# Step 3.5.5 — Phase A Review & Remediation（复审与整改报告）

**项目：** AI Engineering Knowledge Atlas
**仓库：** `<repo-root>`
**阶段：** Step 3.5.5 Phase A Review & Remediation  
**验收状态：** **Phase A Accepted（2026-12-15）**  
**授权基线：** D-17、D-18、D-19 已 Accepted；Phase B 十篇 Pilot 发布已授权，但不属于本报告的执行范围  
**执行日期：** 2026-12-15  
**结论：** Phase A 工作项、R-01 至 R-05 澄清及最终验收均已完成；十篇复审为 `PASS — Recommend Acceptance`。截至本报告验收及后续基线同步时，十篇文档仍全部为 `In Review` / `Pending Review` / `last_reviewed_at: null`，尚未执行 Phase B 状态转换或发布。

> **复审性质声明：** 本轮复审为**模型独立复审**（单独 pass、先打分后整改、不复用原自评分），**不构成人类同行评审**。所有评分是可复核的判断，不是专家认证。十个文档的 `content_status` 与 `review_status` 全程冻结，复审结论只写入本报告。

---

## 0. Audit & Acceptance Clarification（R-01 – R-05 审计与验收澄清）

本节记录 Phase A 报告提交后的**审计与验收澄清**结果。澄清只修正报告表述、统计口径与治理依据归属，不改内容、不改生命周期、不改校验器与生产代码。

| 项 | 澄清问题 | 核查结论 | 处理 |
|---|---|---|---|
| R-01 | F.4 中“128（taxonomy 118 + content 10）”口径不清 | 数字正确，但标签有歧义：dev 的 118 是 **7 Track + 111 Module**，与“118 个 Module”数值相同纯属巧合；报告未给分层分类型明细 | 重写 F.4 统计表（见 F.4），并新增统计回归断言 `test_search_index_composition_is_one_entry_per_node` |
| R-02 | A.4 的“Registry Schema Version 仍为 1.0”可能被误读 | 规范版本、注册表版本与数据版本字段被混写；六份 Schema 文件本身无文件级版本字段，`$id` 不含版本段 | 重写 A.4 并新增 A.4.1 三层七项对照（见 A.4.1）；**未升级任何 Schema 或 Registry 版本** |
| R-03 | H 部分提交链不完整 | `5e522fc` 的父为 `8ab4fda`，`7905de1` 的父为 `5e522fc`；两条提交的改动面与审计前的 clean 状态均已核对 | 重写 H，记录完整提交链（含完整哈希、父子关系、diffstat、HEAD、clean 状态） |
| R-04 | Production 展示三个 Active Topic 的标题与分类信息是否属于已批准的公开分类范围 | **审计时没有既有明确授权**：D-13 只到 “eligible Active **Module** 的标题”，D-14 只界定搜索条目字段，D-17 只批准基线计数。后续用户选择 B，正式形成 **D-19** | 原待决项 `R-04-P1` 已由 D-19 关闭；Topic 可见性的授权依据是 **D-19，而非 D-13 原文**；当前构建行为无需改变 |
| R-05 | A.4.1 标题“四个版本维度”与表格七行不一致 | 版本标识共 **7 项**，分属**规范层 / 注册表层 / 数据字段与文件层**三层；原“四个/三个版本维度”表述不准确 | 标题改为「规范版本、注册表版本与数据版本字段的区分」，正文与汇总术语统一（见 A.4.1） |

**审计带来的唯一代码改动：** 新增 1 个测试（统计正确性回归，不改任何生产代码）。测试总数 158 → **159**。

### 0.1 R-04 — D-13 与 Topic 生产可见性（治理依据取证）

逐条取证（原文位置均为文档库内可核对文件）：

1. **D-13 原文**（`01-决策记录/项目决策记录.md` §9）：“生产产物必须展示公开分类结构，包含**全部 eligible Active Module 的标题**，即使其正文尚未发布。未发布**内容**不得暴露。分类可见性与内容发布是两件事。”——字面范围是 **Module**，未出现 Topic。
2. **D-14 原文**（同节）：层一搜索范围为“节点名称、英文名、别名、Display Code、其他明确批准的公开分类元数据”，用“节点”泛指、未限定 `node_type`；层二为已发布内容。→ 这最多为 Topic 进入**搜索结果**提供间接依据，不等于“分类结构展示”的授权。
3. **D-17 批准记录**（`02-分类与身份/Canonical-ID-Registry-V1.0.md` §9）：“纯增量纳入 3 个 Topic 节点，Knowledge Node 总数 129”——全文未涉及生产可见性、导航展示或搜索可见性。→ 不能作为 Topic 生产可见的依据。
4. **既有实现（事实陈述，不是授权）**：production 产物中 Topic 出现在两处——Topic 导航条（3 条，仅标题 + Display Code，不可点）、搜索索引 taxonomy 层条目（`content_state: unpublished`，结果标注“内容尚未发布”，无链接、无 `summary`、无 `text`）。
5. **未发布内容隔离仍成立**：production content 层为空（F.4 统计表 + `test_search_index_composition_is_one_entry_per_node` 已固定）。

**审计时点的结论：** “Production 展示三个 Active Topic 的标题与分类元数据”**没有** D-13 / D-14 / D-17 的明确授权，曾登记为待确认补充决策 `R-04-P1`。该结论保留为审计事实，不追溯改写。

**最终处置（D-19，Accepted）：** 用户随后明确选择 **B — Module + Topic**。Production 现获授权公开符合公开条件的 Active Module 与 Active Topic 的标题、英文名、Display Code、Aliases 及其他明确批准的分类元数据；未发布正文、Summary、Definition、内部审查信息和内部维护元数据仍不得公开。未发布节点必须标注“内容尚未发布”且不生成正文链接。

**授权归属：** Topic 分类元数据的 Production 可见性依据是 **D-19**，不是 D-13 原文，也不是 D-17 的自动延伸。完整正式记录见 `01-决策记录/项目决策记录.md` §12.3。`R-04-P1` 已关闭。

**原待确认事项与最终裁决：**

- 原确认项：Production 的公开分类范围仅 Module，还是包含 Topic。→ 已选择 **Module + Topic**，形成 D-19。
- 可见面：Topic 导航条条目、搜索索引中的 Topic 条目（标题 / `title_en` / `code` / `aliases`），现已由 D-19 明确授权。
- 不可见面不变：Topic 正文、`summary` 定义文本、内部审查信息及任何未发布内容。
- 构建处置：现有行为已符合 D-19，**无需修改**；产物与哈希未变。

---

## A. Taxonomy Baseline Report（分类基线）

### A.1 基线核对结果

| 项目 | 期望（D-17） | 实际（`registry/nodes.yaml`） | 结论 |
|---|---|---|---|
| Domain | 1 | 1 | 一致 |
| Track | 7 | 7 | 一致 |
| Module | 118 | 118 | 一致 |
| Topic | 3 | 3 | 一致 |
| Knowledge Node 合计 | 129 | 129 | 一致 |

三个 Topic 记录字段核对（`nodes.yaml`）：

| Canonical ID | Display Code | name_zh | parent_id | 父节点类型 | status | version |
|---|---|---|---|---|---|---|
| KA-N-000127 | 01.1.03.01 | Agent 循环与终止条件 | KA-N-000026 | Module | Active | 1.0.0 |
| KA-N-000128 | 01.1.07.01 | 文档切分与索引策略 | KA-N-000030 | Module | Active | 1.0.0 |
| KA-N-000129 | 02.2.02.01 | CUDA 执行模型与内存层次 | KA-N-000076 | Module | Active | 1.0.0 |

父链符合 Node Specification V1.1（Topic 的直接父节点必须是 Module），Display Code 为父 Module 的扩展码，未被当作身份使用。

### A.2 配置同步

- `config/build.yaml` 的 `expected_counts` = Domain 1 / Track 7 / Module 118 / Topic 3，与 Registry 一致；V3 基线校验以该文件为准，偏差会记 CRITICAL。
- `config/build.yaml` 的 `pilot.module_documents` 为 7 个 Pilot Module。
- `registry/taxonomy.yaml` 的描述已从“1 根领域 + 7 Track + 118 Module”改为同时说明 Module 基线与 129 总节点两个口径（`taxonomy_version` 仍为 1.1，未因本次描述同步而升版本）。

### A.3 Taxonomy Event 核对

三条 Created 事件已存在且未重复创建：

| Event ID | Event Type | Node | effective_at |
|---|---|---|---|
| KA-EVT-000001 | Created | KA-N-000127 | 2026-12-15T00:00:00Z |
| KA-EVT-000002 | Created | KA-N-000128 | 2026-12-15T00:00:00Z |
| KA-EVT-000003 | Created | KA-N-000129 | 2026-12-15T00:00:00Z |

`KA-EVT-000001` 的 `notes` 中留有“需经用户批准”的过程性表述。按“不改写历史事件”的原则，该备注保持原文，D-17 的批准事实记录在 Registry 文档的扩展章节中，不做回填。

### A.4 Canonical ID Registry 文档同步（版本处理）

文档库 `02-分类与身份/Canonical-ID-Registry-V1.0.md` 原为 126 节点口径，且 §5 仍称资源/关系/关联/事件“尚无正式记录”。处理方式：

- **§1–§8 保持原样**（V1.0 历史记录），仅在 §8 统计表后加一行指向 §9 的说明。
- **新增 §9「Registry V1.1 — 已批准的 Topic 基线扩展（D-17）」**，包含：版本处理、三个新增节点表、事件对照、129 统计、两个口径的区分说明、对象命名空间实际记录数、未决事项。
- 版本处理依据既有 §7「新增节点可更新 Registry Version，但不自动升级 Roadmap 主版本」，**未新造治理机制**。

#### A.4.1 规范版本、注册表版本与数据版本字段的区分（R-02 澄清 / R-05 术语统一）

原表述“Registry Schema Version 仍为 1.0”容易被读成“JSON Schema 文件升级到 1.0”或“Node Specification 是 1.0”。本报告实际涉及 **7 项**版本标识，分属 **3 层**：规范层（2 项，定义数据模型与校验契约的文档版本）、注册表层（1 项，节点身份注册表版本）、数据字段与文件层（4 项，Schema 文件与数据文件里的版本字段/标识）。原“四个版本维度”“三个版本维度”的写法与表格行数不一致，现统一如下：

本次**全部未变**的判定针对规范层与数据字段层；唯一按既有约定上升的是**注册表层**的 Registry Version（1.0 → 1.1），以及内容文档自身的 `content_version`（整改 PATCH 上升）。

| 层级 | 版本标识 | 本次取值 | 载体 | 是否因本阶段改变 |
|---|---|---|---|---|
| 规范层 | Node Specification Version | **V1.1**（Status: Finalized，Stage Step 3.5.1） | 文档库 `03-架构与数据规范/Node-Specification-V1.1.md` | 否。D-17 只新增 Topic 节点，未改节点数据模型；Topic—Module 父链本就写在 V1.1 中 |
| 规范层 | Registry Schema & Data Model Specification Version | **V1.0**（Status: Accepted，Stage Step 3.5.2） | 文档库 `03-架构与数据规范/Registry-Schema-Data-Model-V1.0.md` | 否。本阶段无任何字段增删 |
| 注册表层 | Registry Version（节点身份注册表版本） | **1.0 → 1.1** | 文档库 `Canonical-ID-Registry-V1.0.md` 新增 §9 | **是**。唯一按既有约定上升的版本（纯增量新增 3 个 Topic） |
| 数据字段与文件层 | JSON Schema Draft Version | **draft 2020-12** | 六份 `schemas/*.schema.json` 的 `$schema` 字段 | 否 |
| 数据字段与文件层 | 数据文件契约版本（envelope） | **`schema_version: "1.0"`** | 六份 Registry YAML 的顶层字段 | 否 |
| 数据字段与文件层 | 节点记录版本（单条记录） | **`version: "1.0.0"`** | `nodes.yaml` 每条节点 | 三个新 Topic 为 1.0.0；既有节点未改 |
| 数据字段与文件层 | 内容版本 | `content_version`（0.1.1 / 0.2.1） | 十篇 Markdown frontmatter | 是（整改升 PATCH） |

**层级关系的读法：** 规范层文档规定“字段长什么样、版本如何管理”（Node Specification V1.1 定义 `version` 字段语义，Registry Schema & Data Model V1.0 把它落成可执行契约）；注册表层记录“有哪些节点、身份是否已分配”（Registry Version）；数据字段与文件层是落到文件里的具体标识（draft 版本、envelope、单条记录的 `version`、`content_version`）。三者不可互相替代，也不可跨层引用。

需要特别说明的两点，都是审计中确认的事实：

1. **六份 JSON Schema 文件没有“文件版本”字段。** 它们只有 `$schema`（draft 标识）与 `$id`（`https://example.org/ai-engineering-knowledge-atlas/schemas/<name>.schema.json`，不含版本段）。因此“JSON Schema 文件版本 1.0”这一说法本身不成立——1.0 指的是**拥有它们的规范文档**（Registry Schema & Data Model V1.0）与**数据文件的 envelope 字段**。
2. **节点 `version: "1.0.0"` 不是规范版本。** Node Specification V1.1 §2 明确：`version` 是“Node 记录 / 规范版本，不是 Atlas Release Version”的独立字段，且节点版本、Roadmap、Registry、Content、Atlas Release 五类版本分别管理（V1.1 §6）。把 `1.0.0` 读成“Node 规范 1.0.0”是误读。

**结论：** 本阶段未升级任何 Schema、未升级 Node Specification V1.1、未升级 Registry Schema & Data Model V1.0；仅按既有约定把 **Registry Version** 从 1.0 升到 1.1，并新增 §9 扩展记录。版本号与管理规则均未改变，本节只澄清术语。

---

## B. Ten Individual Review Reports（逐篇复审）

评分口径：Q1 准确性 25 / Q2 覆盖度 20 / Q3 范围 15 / Q4 结构 15 / Q5 证据 15 / Q6 可维护性 10。强制下限：Q1 ≥ 15、Q2 ≥ 12、Q3 ≥ 9、Q5 ≥ 9。推荐阈值：总分 ≥ 80。

初始分是在**不看原自评分**的情况下独立给出的；整改后重新通读全文再复评。

### B.1 KA-N-000026 — Agent 架构（01.1.03）

- **路径：** `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000026.md`
- **复审范围：** 全文（10 节，3 表 / 4 代码块 / 1 ASCII 图 / 11 个节点引用）

**初始评分：** Q1 18 / Q2 16 / Q3 13 / Q4 13 / Q5 9 / Q6 8 → **77（未达阈值）**

**Critical：** 无。

**Major：**
1. §4.2 循环骨架的分支逻辑错误：`if decision.action in state["failed_actions"]` 命中后又 `append` 同一动作并 `continue`，等于把重复写入失败集合并把“被拒绝”变成静默跳过，模型无法从状态得知原因；连续命中时该分支会持续消耗步数而不产生新信息。
2. §7 资源描述写“公开规范类资源”，但实际关联的是 ReAct 研究论文（非规范），属于对资源性质的错误陈述。
3. §9 把 KA-N-000032 标为“依赖”，而关系注册表中该边为 `Related-To`，正文与“以 Registry 为权威”的自我声明冲突。

**Minor：** §4.3 的延迟/成本倍数（3–20×、5–50×）未标注估计性质；§5.1 的“80% 输入覆盖”被写成判据；“Agent Loop 与终止条件”与节点正式名“Agent 循环与终止条件”不一致。

**证据缺口：** 全文无行内引用；成本倍数无可追溯来源。

**整改要求：** 修代码分支、改资源描述、修正关系表述、为数值加限定、统一 Topic 名称并在 §4.4 指向 Topic。

**整改内容：** 见 D.1。**复评：** Q1 21 / Q2 16 / Q3 13 / Q4 13 / Q5 10 / Q6 9 → **82**

**最终建议：** `PASS — Recommend Acceptance`（保留：成本倍数仍为经验量级，无实测数据）。

### B.2 KA-N-000030 — RAG 与知识系统（01.1.07）

- **路径：** `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000030.md`
- **复审范围：** 全文（2 表 / 3 代码块 / 1 链路图 / 9 个节点引用）

**初始评分：** Q1 18 / Q2 17 / Q3 13 / Q4 13 / Q5 9 / Q6 8 → **78（未达阈值）**

**Critical：** 无。

**Major：**
1. “切分是 RAG 中收益最高、也最容易被忽视的环节”——最高级表述无来源，且与“各环节互相制约”的正文自身张力。
2. “注意力衰减（中间位置信息更易被忽略）”以定律口吻陈述，实际是特定研究条件下、随模型与位置编码变化的现象。
3. RRF 的 `k=60` 与“加权求和通常优于 RRF”均未标注来源与适用范围。

**Minor：** 块长/重叠默认值未标经验性质；§9 的 KA-N-000009 未在关系注册表登记。

**证据缺口：** RRF 原始文献未关联；长上下文位置效应未关联。

**整改内容：** 见 D.2。**复评：** Q1 20 / Q2 17 / Q3 14 / Q4 13 / Q5 10 / Q6 9 → **83**

**最终建议：** `PASS — Recommend Acceptance`（保留：RRF 与加权求和的对比结论仍属工程经验）。

### B.3 KA-N-000050 — 视觉语言模型（01.2.08）

- **路径：** `tracks/01-2-multimodal-generative-models/modules/KA-N-000050.md`
- **复审范围：** 全文（4 表 / 3 代码块 / 12 个节点引用），并按指令做强制证据审查

**初始评分：** Q1 15 / Q2 15 / Q3 12 / Q4 12 / Q5 7 / Q6 7 → **68（未达阈值，且 Q5 低于强制下限）**

**Critical：** §4.1 标题“两条技术路线的分野”，表格实为三行（对比学习 / 编码器-投影-LLM / 原生多模态）——结构性事实错误，会让读者误判分类维度。

**Major（逐条证据审查）：**

| # | 原文关键陈述 | 现有证据 | 是否充分 | 处理 |
|---|---|---|---|---|
| 1 | “阶段顺序不可随意调换：跳过对齐直接指令微调，常见结果是模型忽略图像” | 无来源，属开源配方经验 | 不足 | 收窄为“开源两阶段配方的典型展开”，并补 LLaVA / BLIP-2 依据；补单阶段联合训练的反例 |
| 2 | “冻结 LLM，只训练投影层”被写成阶段定义 | 无来源 | 不足 | 限定为 LLaVA-1.0 / BLIP-2 一类配方；说明“第三阶段（偏好优化）属较新实践，配方差异大” |
| 3 | 失效模式“成因”单因归因（语言先验压过视觉证据、缺乏逐实例定位、池化丢失位置） | 物体幻觉与语言先验有较多文献；计数/空间成因多为推断 | 部分不足 | 明确“成因列是解释性归因，计数与空间关系属合理推断”，缓解对策改为“工程上先试的顺序” |
| 4 | “CLIP 类模型在计数、空间关系、文字识别上表现有限” | 无来源 | 不足 | 补“CLIP 原始论文在局限性讨论中报告了计数与细粒度分类不足；空间关系与文字识别为后续工作的普遍观察” |
| 5 | “原生多模态：统一 token 化训练”作为并列路线 | 公开架构细节少 | 不足 | 表格加“公开的架构与训练细节较少”；表后说明路线对比用于理解取舍，不用于给模型贴标签 |
| 6 | “1024×1024 按 14×14 patch 约产生 5000+ patch” | 可算术复核，但受预处理影响 | 部分 | 改为显式换算（73×73≈5300，2×2 池化≈1300），并说明实际 token 数由预处理策略决定 |

**Minor：** §5.1 代码把“逐 patch 投影后拼接”与 Q-Former 式重采样混为一谈；§7 声称关联“开源 VLM 来源”但当时注册表只有 CLIP。

**整改内容：** 见 D.3，并新增两条一手资源（LLaVA、BLIP-2）。**复评：** Q1 20 / Q2 16 / Q3 12 / Q4 13 / Q5 11 / Q6 9 → **81**

**最终建议：** `PASS — Recommend Acceptance`（保留：幻觉率、token 成本无实测量级；未引入 KaTeX，公式仍为文本块）。

### B.4 KA-N-000066 — 大模型强化学习（02.1.08）

- **路径：** `tracks/02-1-llm-algorithms-post-training/modules/KA-N-000066.md`
- **复审范围：** 全文（2 表 / 5 代码块 / 11 个节点引用）

**初始评分：** Q1 16 / Q2 15 / Q3 13 / Q4 13 / Q5 10 / Q6 8 → **75（未达阈值）**

**Critical：** 无。

**Major：**
1. §5.1 训练骨架中 `logp_old` **从未定义**即参与比值计算——照抄会得到 `NameError`，或按“每轮重算”理解则比值恒为 1、策略梯度失效。
2. 方差判定顺序错误：先 `group_normalize` 再判 `adv.abs().max()`，而全对/全错的组标准差为 0，归一化先除零。
3. 组内优势的形状与“token 级比值”的广播关系未说明，`adv` 与 `ratio` 直接相乘在真实张量形状下不成立。

**Minor：** KL 项写为单个 `KL(...)` 未说明按 token 累积，导致 β 跨实现比较失真；“可验证奖励效果显著”无归属；缺“何时用 DPO、何时用在线 RL”的判断。

**证据缺口：** 具体框架（verl / OpenRLHF / TRL 一类）对序列级优势与 KL 的处理差异未核实。

**整改内容：** 见 D.4。**复评：** Q1 20 / Q2 17 / Q3 13 / Q4 13 / Q5 11 / Q6 9 → **83**

**最终建议：** `PASS — Recommend Acceptance`（保留：框架级实现差异仍为证据缺口，正文已明确要求核对代码）。

### B.5 KA-N-000076 — GPU 编程（02.2.02）

- **路径：** `tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000076.md`
- **复审范围：** 全文（3 表 / 4 个 CUDA 与 Python 代码块 / 层次图）

**初始评分：** Q1 20 / Q2 16 / Q3 13 / Q4 14 / Q5 10 / Q6 8 → **81（达阈值）**

**Critical：** 无。

**Major：**
1. §4.2 内存层次延迟（1 / 20–30 / 30 / 200 / 400–800 周期）以确定口径呈现，无来源、无“量级估计”标注。
2. §5.2 分块 GEMM 隐含 `blockDim = (32,32) = 1024` 线程的前提未说明；`N` 非 TILE 整数倍时 `C[row*N+col]` 越界，正文只提了 `K`。

**Minor：** §9 中 KA-N-000075 / 000079 / 000080 未在关系注册表登记；与 Topic KA-N-000129 的内存层次表存在双份数值，缺单一维护口径。

**整改内容：** 见 D.5。**复评：** Q1 22 / Q2 16 / Q3 14 / Q4 14 / Q5 11 / Q6 9 → **86**

**最终建议：** `PASS — Recommend Acceptance`（保留：未覆盖 Hopper/Blackwell 的 cp.async/TMA 细节）。

### B.6 KA-N-000103 — 视觉-语言-动作模型（03.1.10）

- **路径：** `tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000103.md`
- **复审范围：** 全文（3 表 / 3 代码块 / 8 个节点引用）

**初始评分：** Q1 16 / Q2 16 / Q3 13 / Q4 13 / Q5 10 / Q6 8 → **76（未达阈值）**

**Critical：** 无。

**Major：**
1. §5.1 缓冲逻辑缺陷：`if len(self.buffer) < self.exec_steps` 会**每步都触发新推理**，且把整块塞入缓冲区，导致缓冲区无界增长（16 → 23 → 39 …）并执行越来越旧的观测对应的动作，与“解耦推理频率与控制频率”的论述相反。
2. 流匹配“1–10 步即可”“因此在高频控制场景更受欢迎”把经验区间写成结论，且“更受欢迎”无依据。
3. “实践共识：数据多样性比数据量更重要”以共识口吻陈述，缺范围与程度限定。

**Minor：** §4.1 “将动作视为外语输出”未给代表工作；§4.3 的时间集成只有文字，无伪代码。

**整改内容：** 见 D.6。**复评：** Q1 20 / Q2 16 / Q3 13 / Q4 13 / Q5 10 / Q6 9 → **81**

**最终建议：** `PASS — Recommend Acceptance`（保留：成功率对比依赖硬件与任务设置，本模块刻意不给横向数字）。

### B.7 KA-N-000117 — 工业计算机视觉（03.2.03）

- **路径：** `tracks/03-2-industrial-ai-applications/modules/KA-N-000117.md`
- **复审范围：** 全文（2 表 / 3 代码块 / 8 个节点引用）

**初始评分：** Q1 18 / Q2 14 / Q3 13 / Q4 12 / Q5 9 / Q6 8 → **74（未达阈值）**

**Critical：** 无。

**Major：**
1. §5.1 用内置 `hash(image)` 作为“图像哈希”做追溯：CPython 对字符串按进程随机加盐，重启后同一图得到不同值与不同长度，追溯链不可用。
2. 覆盖度缺口：§3.2 断言“成像质量决定问题难度上限”，但正文没有任何成像/照明/精度换算式的内容，属于“提出前提却不给方法”。
3. 成本公式中的两个单价被当作已知量；数据量“每类数百起”、节拍“留 20% 余量”均为无标注经验值。

**Minor：** 三段算法路线表“代表”缺失；§9 有 4 个节点未登记关系。

**整改内容：** 见 D.7。**复评：** Q1 21 / Q2 17 / Q3 13 / Q4 13 / Q5 10 / Q6 9 → **83**

**最终建议：** `PASS — Recommend Acceptance`（保留：光学选型、标定流程、真实产线节拍数据仍缺）。

### B.8 KA-N-000127 — Agent 循环与终止条件（01.1.03.01，Topic）

**初始评分：** Q1 17 / Q2 16 / Q3 12 / Q4 13 / Q5 8 / Q6 8 → **74（未达阈值，Q5 低于强制下限）**

**Major：**
1. “绝大多数 Agent 线上事故不是能力不足，而是循环没有正确的退出条件”——数量级断言无任何统计依据。
2. §5 骨架只累计 `result.tokens`，漏计策略侧 token，预算判定会系统性偏松。
3. 预算分级（3–5 步 / 10–20 步）与 §7 的“步数上限 8”以结论口吻给出。

**Minor：** §4 的“必须同时存在”过于绝对；§10 只写“暂无专属资源”，未说明父模块资源能支撑到哪一层。

**与父模块一致性：** 三类终止判据与 026 §4.4 有重叠，但 127 提供了进展信号的四种可操作定义与完整骨架，具备独立学习价值；026 原先没有指向 Topic，形成“双份维护”隐患。

**整改内容：** 见 D.8。**复评：** Q1 20 / Q2 16 / Q3 13 / Q4 13 / Q5 9 / Q6 9 → **80**

**最终建议：** `PASS — Recommend Acceptance`（保留：预算数值无实证依据；未涉及流式输出的提前终止）。

### B.9 KA-N-000128 — 文档切分与索引策略（01.1.07.01，Topic）

**初始评分：** Q1 16 / Q2 16 / Q3 12 / Q4 13 / Q5 8 / Q6 8 → **73（未达阈值，Q5 低于强制下限）**

**Major：**
1. §5 重叠实现按**字符**切片（`text[-overlap:]`），与全文的 token 预算口径不一致。
2. 重叠在章节切换时同样生效，会把上一节结尾塞进下一节，破坏结构感知切分的前提。
3. `pack_paragraphs(section, max_tokens)` 未扣重叠预算，实际块长可超上限。
4. `upsert` 直接 `chunks[0]`，空文档或全部解析失败时抛异常/误删。
5. 块长口径与父模块冲突（本主题 200–800，父模块 300–800）。

**Minor：** §7 法规场景 800–1200 无标注；§10 未说明父模块资源的支撑边界。

**整改内容：** 见 D.9。**复评：** Q1 20 / Q2 16 / Q3 13 / Q4 13 / Q5 9 / Q6 9 → **80**

**最终建议：** `PASS — Recommend Acceptance`（保留：参数推荐值缺实测数据）。

### B.10 KA-N-000129 — CUDA 执行模型与内存层次（02.2.02.01，Topic）

**初始评分：** Q1 16 / Q2 16 / Q3 12 / Q4 14 / Q5 9 / Q6 8 → **75（未达阈值）**

**Major：**
1. §5 C 片段中 `num_blocks`、`max_threads_per_sm`、`shmem_bytes` **均未声明**，直接编译失败；占用率公式用 API 推荐 block 大小与“实际启动 block 大小”混用。
2. 内存层次表称 L1 与共享内存为并列层级，未说明 Volta 之后二者共享同一物理存储、配置此消彼长——这会误导“同时最大化两者”的优化判断。
3. 与 076 §4.2 的延迟表数值完全相同而无主从约定，形成双份真相。

**Minor：** §6 “>50%”占用率为经验值（表头已标“经验”，可保留）；§3 “最多 1024 线程”未标注为单 block 上限。

**整改内容：** 见 D.10。**复评：** Q1 20 / Q2 16 / Q3 13 / Q4 14 / Q5 10 / Q6 9 → **82**

**最终建议：** `PASS — Recommend Acceptance`（保留：延迟倍数为量级估计；未覆盖 Hopper 及之后架构特性）。

---

## C. Consolidated Quality Assessment（汇总）

| Node | 文档 | 初始总分 | 复评总分 | Q1 | Q2 | Q3 | Q5 | 强制下限 | Critical | 结论 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| KA-N-000026 | Agent 架构 | 77 | **82** | 21 | 16 | 13 | 10 | 通过 | 无 | PASS |
| KA-N-000030 | RAG 与知识系统 | 78 | **83** | 20 | 17 | 14 | 10 | 通过 | 无 | PASS |
| KA-N-000050 | 视觉语言模型 | 68 | **81** | 20 | 16 | 12 | 11 | 初始 Q5 未达标 → 已修复 | 标题与表行数不符（已修） | PASS |
| KA-N-000066 | 大模型强化学习 | 75 | **83** | 20 | 17 | 13 | 11 | 通过 | 无 | PASS |
| KA-N-000076 | GPU 编程 | 81 | **86** | 22 | 16 | 14 | 11 | 通过 | 无 | PASS |
| KA-N-000103 | VLA | 76 | **81** | 20 | 16 | 13 | 10 | 通过 | 无 | PASS |
| KA-N-000117 | 工业计算机视觉 | 74 | **83** | 21 | 17 | 13 | 10 | 通过 | 无 | PASS |
| KA-N-000127 | Agent 循环与终止条件 | 74 | **80** | 20 | 16 | 13 | 9 | 初始 Q5 未达标 → 已修复 | 无 | PASS |
| KA-N-000128 | 文档切分与索引策略 | 73 | **80** | 20 | 16 | 13 | 9 | 初始 Q5 未达标 → 已修复 | 无 | PASS |
| KA-N-000129 | CUDA 执行模型与内存层次 | 75 | **82** | 20 | 16 | 13 | 10 | 通过 | 无 | PASS |

**观察：** 初始仅 1 篇（076）达 80；9 篇未达，主要拖累项为 Q1（代码/公式/因果表述缺陷）与 Q5（无行内引用）。整改后 10 篇全部达阈值，但 **Q5 仍是全组最弱维度（9–11/15）**，属于模板层缺行内引用机制导致的结构性欠账，不应被 80 分掩盖。

**重要提醒：** 上述 PASS 是**复审建议**，不是生命周期变更。十个文档仍为 `In Review` / `Pending Review`，`last_reviewed_at` 仍为 `null`。

---

## D. Remediation Log（整改日志）

所有改动均为定向修改（不改章节骨架、不重写全文），版本按既有约定升 PATCH 位，`updated_at` 保持 2026-12-15。

### D.1 KA-N-000026（0.2.0 → 0.2.1）

| 问题 | 改动 | 理由 |
|---|---|---|
| 循环分支重复写入失败集合、不回报拒绝 | 命中已失败动作时改为写一条 `skipped` 步骤记录并跳过执行 | 让模型能从状态看到“为何被拦下”，同时不再污染失败集合 |
| 代码被当作可直接运行 | 补“结构示意”说明（`model.decide`/`tools.call`/`summarize` 需替换） | 避免误用 |
| 延迟/成本倍数无性质标注 | 表后加“量级区间估计、非受控测量” | 防止跨项目照搬 |
| 资源章节称“公开规范类资源” | 改为“代表性论文（ReAct）”并说明其支撑边界 | 修正资源性质 |
| KA-N-000032 标为“依赖” | 改为“相关”，并注明注册表中为 Related-To | 与关系注册表一致 |
| Topic 名称不一致 | 统一为“Agent 循环与终止条件”，§4.4 加下沉指引 | 与节点正式名一致，减少双份维护 |

### D.2 KA-N-000030（0.2.0 → 0.2.1）

“收益最高”改为条件性表述并指向 Topic KA-N-000128；块长/重叠标注为工程起点；RRF 的 `k=60` 说明其来源性质，“加权求和更优”标注为工程经验；位置效应改写为有条件的经验描述；§9 加阅读建议与正式关系的区分说明，并注明 KA-N-000009 未登记。

### D.3 KA-N-000050（0.1.0 → 0.1.1）

§4.1 标题“两条”改“三条”；路线表补“公开配方而非单一模型”的适用范围，并在表后补 CLIP 能力边界的一手依据；§4.2 token 数改为可复核的几何换算并说明由预处理决定；§4.3 训练阶段从“不可调换的顺序”改为“开源两阶段配方的典型展开”，补 LLaVA/BLIP-2 依据与单阶段联合训练反例，第三阶段（偏好优化）标为较新实践；§4.4 明确“成因”为解释性归因；§5.1 说明投影接口差异；§7 分项标注三类来源及其支撑范围；新增资源 KA-R-000014（LLaVA）、KA-R-000015（BLIP-2）与关联 KA-RL-000021/000022；§9 加关系说明；§10 补缺口边界（数据配比归 071、幻觉评测归 057）。

### D.4 KA-N-000066（0.2.0 → 0.2.1）

§5.1 训练骨架重写：`logp_old` 在 epoch 循环前置计算并 `detach`；方差判定移到归一化之前并加 `1e-4` 稳定项；优势按 `adv[..., None]` 广播到 token 维；补三条易错点说明。§4.1 补 KL 按 token 累积、β 跨实现不可比的说明；§4.2 增加 DPO 与在线 RL 的分工判断（并标注为经验）；§4.3 为“可验证奖励效果显著”补 GRPO 原始工作的归属，混合奖励结论标为经验判断；§9 加关系说明。

### D.5 KA-N-000076（0.1.0 → 0.1.1）

§4.2 为延迟表补“量级估计、非本仓库实测”，并指定 Topic KA-N-000129 为该表的维护主版本（冲突时以 Topic 为准）；§5.2 补两个隐含前提（`blockDim` 必须为 32×32=1024 线程、`N` 非 TILE 整数倍时的越界裁剪与不分化写法）；§9 加关系说明并列出未登记的三个节点。

### D.6 KA-N-000103（0.1.0 → 0.1.1）

§5.1 缓冲逻辑重写为“缓冲区空才重规划 + 只执行新块前 `exec_steps` 步”，并说明两种必须避免的写法（每步重规划导致无界增长、整块入队导致执行过期动作）；§4.2 把“1–10 步 / 更受欢迎”改为带标定要求的权衡表述；§4.4 “实践共识”改为经验判断并说明缺量化结论；§9 加关系说明。

### D.7 KA-N-000117（0.1.0 → 0.1.1）

新增 §4.1「成像前提与精度换算」（视野/分辨率/照明三要素表 + `mm/px` 与“可测最小特征 ≈ 精度 × 3~5”换算式 + 选型反推示例），后续小节顺延为 4.2–4.6；§5.1 的 `hash(image)` 改为 `hashlib.sha256(image.tobytes())` 并说明原因；成本公式标注单价须由业务方给定；数据量与节拍余量改为带条件的经验表述；§9 加关系说明；§10 缺口改为与新增小节一致的表述。

### D.8 KA-N-000127（0.1.0 → 0.1.1）

“绝大多数线上事故”改为有边界的风险提示并声明公开归因数据不足；“三类判据必须同时存在”改为工程建议；§5 骨架补 `action.tokens` 计入，并补第 5 条说明 helper 需自行实现；预算分级与 §7 示例标注为经验/示意值；§10 说明父模块 ReAct 资源只支撑循环结构本身。

### D.9 KA-N-000128（0.1.0 → 0.1.1）

块长口径由 200–800 统一为 300–800；§5 切分实现改为 token 级重叠、仅同标题路径内重叠、`pack_paragraphs` 预留重叠预算；`upsert` 增加空输入保护；补三条实现要点说明；§7 法规场景块长标为经验；§10 说明父模块资源支撑边界。

### D.10 KA-N-000129（0.1.0 → 0.1.1）

内存层次表补两点限定（相对延迟为经验量级；Volta 之后 L1 与共享内存共享同一物理存储、配置此消彼长）；§5 C 片段补齐 `num_blocks`、`max_threads_per_sm`、`shmem_bytes` 声明并加入 `cudaDeviceGetAttribute` 取硬件上限，说明该值只是特定配置下的理论上限；§10 指定父模块 CUDA 指南为机制性结论来源并声明数值部分不受其背书。

### D.11 非内容改动

| 文件 | 改动 |
|---|---|
| `registry/resources.yaml` | 新增 KA-R-000014（LLaVA，arXiv 2304.08485）、KA-R-000015（BLIP-2，arXiv 2301.12597）；`published_at` 分别写为 2023-04-17、2023-01-30（arXiv v1 提交日，已在 arXiv 页面核对） |
| `registry/resource_links.yaml` | 新增 KA-RL-000021/000022（节点均为 KA-N-000050） |
| `registry/taxonomy.yaml` | 描述同步为“118 Module 基线 + 3 Topic = 129 节点”，版本仍 1.1 |
| `build/tests/test_content.py` | 新增 4 组共 27 个用例（见 F.1） |
| `README.md` | 阶段状态、节点计数（129）、资源/关联计数、测试数（158，审计后 159）、D-17 批准状态、复审性质声明 |
| `CHANGELOG.md` | 新增本阶段条目 |
| 文档库 `Canonical-ID-Registry-V1.0.md` | 新增 §9 扩展记录（§1–§8 未改） |

**未改动：** 任何 `content_status` / `review_status` / `last_reviewed_at`；任何 Canonical ID、Display Code、父子链；任何既有 Relationship（26 条保持原样）。

---

## E. Evidence Audit（证据审计）

### E.1 新增来源

| 资源 | 依据的正文主张 | 证据等级 | 元数据核验 |
|---|---|---|---|
| KA-R-000014 LLaVA《Visual Instruction Tuning》 | §4.2 线性投影、§4.3 两阶段配方 | E1 | arXiv 页面已核对：题名、四位作者、v1 提交 2023-04-17 |
| KA-R-000015 BLIP-2 | §4.2 Q-Former 重采样、§4.3 “冻结编码器与大模型” | E1 | arXiv 页面已核对：题名、四位作者、v1 提交 2023-01-30 |

### E.2 更正来源

- KA-N-000026 §7 原称资源为“公开规范类资源”，实际为研究论文 → 已更正描述（资源记录本身未改）。

### E.3 移除或判定无效

- 无资源被移除。既有 13 条资源的题名、URL、作者与正文引用一致性抽查未发现错误；`published_at` 为 `null` 的记录保持原样（未确证不编造）。

### E.4 未解决的证据缺口

| 缺口 | 位置 | 需要的证据 |
|---|---|---|
| 架构模式的延迟/成本倍数 | 026 §4.3 | 多项目可比测量或公开基准 |
| RRF 与加权求和的对比 | 030 §4.3 | RRF 原始论文 + 受控对比实验 |
| 长上下文位置效应 | 030 §4.4 | 原始研究 + 说明适用模型范围 |
| 幻觉率、token 成本量级 | 050 §4.2/§4.4 | 具体模型的技术报告 |
| 流匹配积分步数与成功率 | 103 §4.2 | 公开消融实验 |
| 框架级 RL 实现差异（优势广播、KL 口径） | 066 §4.1 | 各框架源码级核对 |
| GPU 各层延迟周期数 | 076 §4.2 / 129 §3 | 官方微基准或架构文档 |
| 切分参数推荐值 | 030 §4.2 / 128 §7 | 分文档类型的实测数据 |
| 工业过杀/漏检成本参数、节拍余量 | 117 §4.3/§5.2 | 真实项目数据（涉及商业信息，短期不可得） |

### E.5 来源核验的限制

- 仅对本次新增的两条资源做了在线核验；其余资源的 URL 可达性未逐条抓取（`validation.check_external_urls: false`，构建保持离线可复现）。
- 未实现全局脚注或行内引用机制，正文与资源的对应关系靠章节文字说明与 Resource Link 表达，属于机制层缺口（见 G）。

---

## F. Validation and Build Report（验证与构建）

### F.1 测试

```
.\.venv\Scripts\python.exe -m pytest build/tests -q
```

**结果：159 passed（12.8 s）**。基线 131 → 158 为内容契约测试；审计澄清阶段（R-01）再追加 1 个统计回归用例，现为 159：

| 新增用例 | 作用 |
|---|---|
| `test_topic_frontmatter_is_well_formed`（3 个参数化用例） | 补上 Topic 未被 V5 覆盖的 frontmatter 契约：必填字段、状态词、版本格式、`last_reviewed_at` 必须为 `null` |
| `test_documents_declare_revision_history`（10 个） | 每篇必须有修订摘要且出现当前 `content_version`，防止版本升了而变更记录没写 |
| `test_pilot_related_knowledge_defers_to_the_registry`（7 个） | 每篇必须显式声明“以 `registry/relationships.yaml` 为准”，防止正文关系与注册表再次漂移 |
| `test_every_pilot_module_has_a_primary_source`（7 个） | 每个 Pilot Module 至少一条资源关联且至少一条 E1，为证据维度建立回归底线 |
| `test_search_index_composition_is_one_entry_per_node`（1 个，R-01 追加） | 固定索引构成为“一节点一条目”：总数 128、类型分布 7/118/3、dev 层分布 taxonomy 118 + content 10、production 仅 taxonomy 层且可导航者只有 Track |

**测试是否被削弱：** 无。既有 131 个用例未修改，仅追加。因基线变化（129 节点、7 个 pilot、版本号升位）而无需调整任何断言——既有断言使用 `0.\d+.\d+` 与 129 节点集合，天然兼容。

### F.2 V1–V6

| 模式 | Source V1–V5 | Artifact V6 | 结果 |
|---|---|---|---|
| development | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 2 | PASSED |
| validation | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 | PASSED |
| production | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 9 | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 | PASSED |

production 的 9 条 INFO 均为“`In Review` 状态被排除出生产构建”的逐篇提示（7 篇）+ “111 个 Module 尚无文档”的提示 + 1 条汇总提示，属预期行为，不是警告。

### F.3 构建与产物

固定构建日期 `--build-date 2026-12-15T00:00:00Z`，两次连续构建产物哈希一致（确定性构建仍成立）。

| 产物 | 大小 | SHA-256 |
|---|---:|---|
| `dist/dev/AI-Engineering-Knowledge-Atlas.dev.html` | 347 238 B | `ecda6434639559f8908133e468b218dfc0b06fae602812b11988ea271608c767` |
| `dist/validation/AI-Engineering-Knowledge-Atlas.validation.html` | 81 979 B | `de63271bf0f2e359396b9f94b2227206a057db30f9a2b41ed91d86cd2d1a113d` |
| `dist/AI-Engineering-Knowledge-Atlas.html`（production） | 81 979 B | `d1ef3a89dc967a4daf6d98cb30da54a2f3910b0418b1e0ed1debf6d16ae59119` |

说明：development 产物因正文改动而变大（319 009 → 347 238 B）；validation 与 production 大小与哈希**未变**，因为本轮没有任何内容进入 `Accepted` / `Published`，生产产物本就不含正文——这是“隔离规则生效”的旁证，不是构建未生效。

### F.4 渲染与交互检视

**产物静态检查（Python 解析 HTML）：**

| 指标 | development | validation | production |
|---|---:|---:|---:|
| `<article>` 数 | 10 | 0 | 0 |
| 表格数 | 26 | 0 | 0 |
| 代码块数 | 35 | 0 | 0 |
| Topic 导航组 | 3 条（`#KA-N-000127/128/129`，可点） | 3 条（不可点） | 3 条（不可点） |
| 搜索条目总数 | 128 | 128 | 128 |
| 可导航条目 | 17 | 7 | 7 |
| taxonomy 层带 `text` 的条目 | 0 | 0 | 0 |
| content 层带 `summary` 的条目 | 0 | 0 | 0 |

**搜索索引构成（R-01 澄清后的完整口径）：**

| 层 | 类型 | development | validation | production |
|---|---|---:|---:|---:|
| taxonomy | Track | 7 | 7 | 7 |
| taxonomy | Module | 111 | 118 | 118 |
| taxonomy | Topic | 0 | 3 | 3 |
| content | Module | 7 | 0 | 0 |
| content | Topic | 3 | 0 | 0 |
| **合计** | | **128** | **128** | **128** |

**口径说明（原报告此处表述有歧义，现更正）：**

1. **128 的来源是“一节点一条目”，不是某一层的结果**：`128 = 7 Track + 118 Module + 3 Topic`。Root Domain 不进入搜索索引，因此不是 129。
2. **development 的“taxonomy 118”是 7 Track + 111 Module，与“118 个 Module”数值相同纯属巧合**，二者不可互换引用。原报告写作“128（taxonomy 118 + content 10）”虽算术无误，但未区分类型，容易被误读为“118 个 Module 在 taxonomy 层”。
3. **分层随发布状态迁移**：development 中 10 篇文档（7 Module + 3 Topic）已渲染并有正文，因此以 `layer: content` 出现（`content_state: published`，`navigable: true`），对应节点不再在 taxonomy 层重复出现；validation 与 production 无任何已发布内容，全部 128 条都在 `layer: taxonomy`，`content_state` 为 `unpublished`（Module/Topic）或 `not_applicable`（Track）。
4. **production 的 content 层必须为空**：这是 D-14 的直接推论（未发布内容不进索引），现已由新增测试固定（`test_search_index_composition_is_one_entry_per_node`），不再只靠人工核对。
5. **可导航数 17 / 7 的差异**：development 的 17 = 7 Track + 10 有正文的文档；production 的 7 = 仅 Track 概览页，Module 与 Topic 条目标注“内容尚未发布”且无链接。

**真实 Chrome（`file://`）复核：**

- development：`10` 篇文章、`26` 张表、`35` 个 `<pre>`；3 个 Topic 导航链接目标均存在（`#KA-N-000127` 解析到 `<article>`）；页面内 `href="#..."` 无失效锚点（0 个缺失目标）；搜索“终止条件”返回 2 条结果（Topic + Module，含正文摘要）。
- production：`0` 篇文章、`0` 个 `<pre>`；搜索“GPU 编程”返回 1 条 `Module · 02.2.02 — 内容尚未发布` 且**无链接**；搜索“CUDA”返回 `Topic · 02.2.02.01 — 内容尚未发布`；搜索仅存在于正文的词“注意力”返回 **0 条**（正文未进入生产索引）。
- 控制台：0 条消息；网络请求：仅 1 条 `file://` 文档请求（无外部依赖）。

### F.5 回归结论

- D-13（分类可见性）：生产展示 118 个 Module 的标题，正文为空 → 保持，属 D-13 明文范围。
- Topic 在生产中的可见性：3 个 Active Topic 的标题与 Display Code 出现在生产产物中。审计时已确认其不在 D-13 明文范围内；后续 **D-19 已正式批准 Module + Topic 分类元数据公开**，`R-04-P1` 关闭。当前行为符合 D-19，无需修改。
- D-14（两层搜索）：taxonomy 层不带正文、content 层不带分类摘要；未发布节点结果标注“内容尚未发布”且不可导航 → 保持。
- 交叉引用与资源链接：V4 校验 0 错误；渲染层 0 个失效锚点。
- 未发布内容隔离：生产 0 篇文章、正文词搜索 0 结果 → 成立（Topic 正文同样未暴露）。

---

## G. Remaining Risks and Recommendations（剩余风险与建议）

### G.1 结构性缺口（需单独决策，本轮未改）

1. **模板层没有行内引用机制**。Q5 全组最高仅 11/15，根因是证据只能挂在“资源”章节，无法标到具体断言。建议在 Step 3.5.6 或独立设计中讨论轻量约定（例如 `[R-000008]` 形式的行内标记 + 渲染为锚点），涉及模板与渲染契约，本轮不实现。
2. **正文关系与关系注册表是两套表述**。本轮用“阅读建议 / 正式关系”的显式声明隔离，但没有强制二者一致的校验。可选后续：V4 增加“正文出现的关系型措辞必须能在注册表找到对应边”的弱检查（先做 warning）。
3. **Topic 文档未被 V5 覆盖**。详见 G.2。

### G.2 Topic 模板与校验评估（Workstream F 结论）

| 比较项 | 现状 |
|---|---|
| Topic 模板章节 | 12 节：Overview / Core Concepts / Technical Mechanism / Methods / Implementation / Evaluation & Trade-offs / Applications / Learning / Related / Resources / Further Reading / Maintenance |
| 实际三篇 | 与模板一致（§1–§12 齐全），且每篇均有表格、代码块与权衡小节 |
| 现有校验 | V1 只校验“目录=父 Module ID、文件名=Topic 节点、`parent_id` 匹配”；V5 **完全不含 Topic**（`documents` 只装 Module）；Topic 的 frontmatter 契约此前仅靠 3 个测试兜底 |

**可机械校验的部分：** 章节齐全、frontmatter 必填与状态词、版本格式、`last_reviewed_at` 与状态一致性、占位符扫描、H1 存在、代码块语言标注、表格数量下限。
**不可机械校验的部分：** 技术正确性、与父模块的口径一致性、独立维护价值、内容重复度。

**风险判断：** 当前 3 个 Topic 的唯一防线是测试而非 V1–V6 闸门，若新增 Topic 而测试未同步，坏的 frontmatter 会被静默接受。风险有限但真实存在。

**建议：** 扩 V5 覆盖 Topic（读 `topics/`、按 `content_type: topic` 分支、章节清单进 `config/build.yaml` 的 `required_topic_sections`）。这是一个约 20–30 行的最小改动，但会修改已验收的 V5 契约，**本轮按指令不实施**，作为 Step 3.5.6 的候选提案；本轮已用测试（F.1）临时补齐 frontmatter 与修订记录的防线。

### G.3 内容层未解决问题

- 050 的失效模式仍以解释性归因呈现，缺受控实验支撑；幻觉率无数量级。
- 066 的框架级实现差异仍是空白（正文已要求核对代码，但没有对照表）。
- 076 / 129 未覆盖 Hopper 及之后架构的 cp.async / TMA 与 SM 结构变化。
- 117 的光学选型、标定流程、真实产线节拍数据缺失。
- 030 / 128 的切分参数只有工程起点，无分文档类型的实测。

### G.4 基础设施限制

- 无 KaTeX/MathJax：公式以 ```text 代码块呈现，可复制但不可排版。
- 无外部链接可达性校验（离线优先），资源链接的可用性依赖人工核查。
- `dist/` 被 `.gitignore` 忽略，产物不进版本库，只能通过哈希与报告追溯。

### G.5 需单独授权的事项

- Phase B：**已获十篇 Pilot 的明确发布授权，尚待执行与验收**；任务书见 `06-实施交接/Publication-Handoff-Phase-B-Step-3.5.5.md`。
- Step 3.5.6：加密包（D-16 推迟项）、CI 流水线、V5 扩 Topic、行内引用机制。
- **D-19 / R-04-P1：已关闭。** 用户已选择 Module + Topic，Production 公开 Active Module 与 Active Topic 的分类元数据；不公开未发布正文、Summary、Definition 或内部审查信息。现有构建行为符合该决策。正式记录见决策记录 §12.3。

---

## H. Git Report（Git 状态）

### H.1 提交链（截至整理本报告时，线性、未改写）

| # | 提交（完整哈希） | 父提交 | 内容 | diffstat |
|---|---|---|---|---|
| 1 | `beab788` | —（Step 3.5.5 Phase A 起点） | 七个 Pilot Module + 三个 Topic 节点 | — |
| 2 | `48b00d8` | `beab788` | 渲染 Topic、拆分搜索 `summary`/`text` | — |
| 3 | `8ab4fda89727012aac97562e1f231950459c0fb4` | `48b00d8` | Phase A 验证报告 | — |
| 4 | `5e522fcd474a317dc580431620ed4a37f82a2a40` | `8ab4fda89727012aac97562e1f231950459c0fb4` | `docs(content): Step 3.5.5 Phase A review and remediation` | 17 files, +888 −80 |
| 5 | `7905de11e7cf8eab620fb0f6a7dc53d7d011d876` | `5e522fcd474a317dc580431620ed4a37f82a2a40` | `docs: record the finalization commit hash and working-tree status in the phase A report` | 1 file, +17 −3 |
| 6 | `5b2aed543c6efa908df203f72e786b1729a4e6b3` | `7905de11e7cf8eab620fb0f6a7dc53d7d011d876` | `docs(audit): clarify search index counts, schema versions and commit chain (R-01/R-02/R-03)` | 4 files, +144 −29 |
| 7 | 回填提交（`80fc43cf58b54aa45dccb410ece05020e644edb4`） | `5b2aed543c6efa908df203f72e786b1729a4e6b3` | `docs: record the audit commit hash in the phase A report`——把第 6 条哈希写入本表 | 1 file, +11 −4 |
| 8 | `ca9fd84b1814de2a7b0a61cd3e475c5a1ffa046f` | `80fc43cf58b54aa45dccb410ece05020e644edb4` | `docs(audit): clarify D-13 topic visibility and version terminology (R-04/R-05)` | 3 files, +70 −21（零代码） |
| 9 | `da9d1de9dc7e66d4b72c413e0b692ae7fc9c1f90` | `ca9fd84b1814de2a7b0a61cd3e475c5a1ffa046f` | `docs: record the R-04/R-05 clarification commit hash` | 1 file, +3 −3 |
| 10 | `30d0bc33abe130619d5d7ea96772113f3180cd74` | `da9d1de9dc7e66d4b72c413e0b692ae7fc9c1f90` | `docs: record phase A acceptance, D-19 and phase B authorization` | 3 files, +80 −21（零代码） |
| 11 | 回填提交（HEAD，哈希见 `git log -1`） | 第 10 条 | 把第 10 条哈希写入 H.1 / H.5 | 1 file（本报告） |

### H.2 两条既有提交的逐项核对（R-03）

**`5e522fc`（整改 + 报告）**——17 个文件，+888 / −80：

- 内容（10）：`tracks/01-1-*/modules/KA-N-000026.md`、`KA-N-000030.md`；`tracks/01-2-*/modules/KA-N-000050.md`；`tracks/02-1-*/modules/KA-N-000066.md`；`tracks/02-2-*/modules/KA-N-000076.md`；`tracks/03-1-*/modules/KA-N-000103.md`；`tracks/03-2-*/modules/KA-N-000117.md`；`topics/KA-N-000026/KA-N-000127.md`、`topics/KA-N-000030/KA-N-000128.md`、`topics/KA-N-000076/KA-N-000129.md`
- 注册与配置（3）：`registry/resources.yaml`（+2 资源：KA-R-000014 LLaVA、KA-R-000015 BLIP-2）、`registry/resource_links.yaml`（+2 关联：KA-RL-000021/000022）、`registry/taxonomy.yaml`（描述更新为“118 Module 基线 + 3 Topic = 129”）
- 测试（1）：`build/tests/test_content.py`（+27 用例）
- 文档（3）：`README.md`、`CHANGELOG.md`、`reports/step-3.5.5-phase-a-review-and-remediation.md`（报告仓库副本，529 行新增）

**`7905de1`（回填哈希）**——1 个文件，+17 / −3：仅改 `reports/step-3.5.5-phase-a-review-and-remediation.md`，把 `5e522fc` 的提交哈希与 clean 状态写进报告 H 节。无代码、无内容、无注册表改动。

**父子关系核对：** `rev-list --parents` 显示 `7905de1 → 5e522fc → 8ab4fda → 48b00d8`，单父链，无 merge，无孤儿提交。

**工作树核对（审计开始时）：** `git status --short` 为空，即 `5e522fc` 与 `7905de1` 落盘后工作树干净。

### H.3 本轮审计澄清提交（R-01 / R-02 / R-03）

**提交：`5b2aed543c6efa908df203f72e786b1729a4e6b3`**（父 `7905de11e7cf8eab620fb0f6a7dc53d7d011d876`，4 files，+144 / −29）

- 改动文件：
  - `build/tests/test_pilot_pipeline.py`（+1 测试 `test_search_index_composition_is_one_entry_per_node`，无生产代码改动）
  - `reports/step-3.5.5-phase-a-review-and-remediation.md`（本报告：新增 §0，重写 A.4、F.1、F.4、H，补“附”节声明）
  - `README.md`、`CHANGELOG.md`（测试数 158 → 159，记录审计澄清事项）
- 提交信息：`docs(audit): clarify search index counts, schema versions and commit chain (R-01/R-02/R-03)`
- **未包含**：`tracks/` 与 `topics/` 下任何文件（`git diff --stat -- tracks topics` 输出为空），即十篇文档正文与 frontmatter 生命周期字段零改动。
- 紧随其后一条**回填提交**只把上述哈希写入 H.1 / H.3，是 HEAD；这是本轮唯一的两条提交，仍为线性历史。

**审计后重建核验（证明产物未漂移）：** 三模式重新构建，字节数与 SHA-256 与 F.3 完全一致（dev 347 238 B `ecda6434…c767`；validation 81 979 B `de63271b…113d`；production 81 979 B `d1ef3a89…11919`）；三模式 V1–V6 仍为 `ERROR 0 / CRITICAL 0 / WARNING 0`，`Result: PASSED`。

### H.4 R-04 / R-05 验收澄清提交

**提交：`ca9fd84b1814de2a7b0a61cd3e475c5a1ffa046f`**（父 `80fc43cf58b54aa45dccb410ece05020e644edb4`，3 files，+70 / −21）

- 改动文件：
  - `reports/step-3.5.5-phase-a-review-and-remediation.md`（本报告：§0 增补 R-04 / R-05、新增 §0.1 治理取证、重写 A.4.1、修正 F.5 与 G.5、补 H.4 与“附”节声明）
  - `README.md`（新增“待确认的公开范围（R-04-P1）”说明）
  - `CHANGELOG.md`（记录 R-04 / R-05 为纯文档澄清）
- 提交信息：`docs(audit): clarify D-13 topic visibility and version terminology (R-04/R-05)`
- **本轮零代码改动**：未改 `build/`、`schemas/`、`registry/`、`tracks/`、`topics/` 任一文件；`git diff --stat -- build schemas registry tracks topics` 应为空。
- 紧随其后一条**回填提交**只把上述哈希写入 H.1 / H.4，是 HEAD。

### H.5 Phase A 验收、D-19 与 Phase B 授权基线同步

**提交：`30d0bc33abe130619d5d7ea96772113f3180cd74`**（父 `da9d1de9dc7e66d4b72c413e0b692ae7fc9c1f90`，3 files，+80 / −21）

- `reports/step-3.5.5-phase-a-review-and-remediation.md`：补充 Phase A Accepted、D-19 对 R-04-P1 的关闭，以及 Phase B 已授权但未执行的状态。
- `README.md`：当前阶段改为 Phase B Authorized / Not Yet Executed，公开范围改为 D-19。
- `CHANGELOG.md`：登记 Phase A 验收、D-19 与十篇发布授权。
- 文档库同步：`README.md`、`01-决策记录/项目决策记录.md` §12、新增 `06-实施交接/Publication-Handoff-Phase-B-Step-3.5.5.md`；这些文件位于仓库外，不进入本提交。
- **零代码、零 Registry、零 Pilot 内容改动**；未执行任何生命周期转换或发布。

### H.6 仓库卫生与历史完整性

- **未改写历史**：本轮无 `rebase`、无 `squash`、无 `amend`、无 `force push`；`5e522fc` 与 `7905de1` 的哈希在审计前后一致（`git rev-parse` 复核）。
- **`dist/` 不入库**：被 `.gitignore` 忽略，三份产物仅通过 F.3 的字节数与 SHA-256 追溯。
- **文档库不在版本控制内**：`../文档库/` 下的 `Canonical-ID-Registry-V1.0.md` 与本报告正式版位于仓库之外，改动只在本机落盘；仓库内 `reports/` 副本与其保持逐字一致。
- **提交时的 CRLF→LF 警告**：`registry/resources.yaml`、`registry/resource_links.yaml` 出现行尾转换提示，`git diff` 显示仅行尾差异，内容无变化。
- **最终状态**：本轮提交完成后 `git status --short` 为空（clean），HEAD 指向本轮最后一条提交。

---

## 附：本轮明确未做的事

- **生命周期未变（明确声明）**：十个文档仍然全部为 `content_status: In Review`、`review_status: Pending Review`、`last_reviewed_at: null`，内容版本保持整改后的 PATCH 值（026/030/066 = 0.2.1，050/076/103/117/127/128/129 = 0.1.1）。审计澄清阶段未触碰任何文档正文或 frontmatter 生命周期字段。
- 未改动任何 `content_status` / `review_status` / `last_reviewed_at`，未创建审查人身份，未创建 Accepted / Published 状态，未创建发布记录。
- 未发布任何内容，未生成加密包，未改变 D-16 决议。
- 未新增 Module 或 Topic（第 130 号节点保留未分配）。
- 未修改 V1–V6 任一校验器，未削弱任何测试，唯一的测试变更是新增 1 个统计回归用例（158 → 159）。
- 未升级任何 Schema、未升级 Node Specification V1.1、未升级 Registry Schema & Data Model V1.0；仅 Registry Version 按既有约定由 1.0 升为 1.1。
- 未改变 Production 对 3 个 Topic 的可见性。R-04 审计时仅澄清依据；后续用户选择 B 并形成 **D-19**，现已明确授权 Topic 分类元数据公开，但仍未发布 Topic 正文。
- Phase A 已 Accepted，十篇 Phase B 发布已获授权；本报告只记录 Phase A，**未执行 Phase B 状态转换、发布或发布验证**。
- 未改写历史提交（无 rebase / squash / amend），未开始 Step 3.5.6。

---

## I. 验收后文档库同步与进度核验（2026-12-15）

**核验性质：** 根据用户提供的最新验收对话补充文档基线，并直接读取本机仓库复核。不是新一轮 Phase A 内容审计，也不是 Phase B 执行。

### I.1 文档库补齐

- `文档库/README.md`：从 Step 3.5.4 的旧进度更新到 Phase A Accepted / Phase B Authorized, Not Yet Executed，补齐验证报告与 Phase B 交接书导航。
- `01-决策记录/项目决策记录.md`：新增 §12，正式记录 D-17、D-18、Phase A 验收、D-19 与十篇 Phase B 发布授权。
- `06-实施交接/Publication-Handoff-Phase-B-Step-3.5.5.md`：新增已授权但未执行的 Phase B 任务书。
- 本报告及仓库副本：将 R-04-P1 的历史待决状态更新为由 D-19 关闭；保留“D-13 原文未授权 Topic”的审计事实。
- 文档库首页 15 个导航链接逐一 `Test-Path`，全部存在。

### I.2 实际仓库复核

| 项目 | 实测结果 |
|---|---|
| Knowledge Nodes | Domain 1 / Track 7 / Module 118 / Topic 3，共 **129** |
| Registry 记录 | resources 15 / relationships 26 / resource_links 22 / taxonomy_events 3 |
| Pilot 文档 | 10 篇；全部 `In Review` / `Pending Review` / `last_reviewed_at: null` |
| pytest | **159 passed（12.44 s）** |
| V1–V6 | development / validation / production 全部 `ERROR 0 / CRITICAL 0 / WARNING 0`，`PASSED` |
| Production 搜索索引 | 128 条，全部 taxonomy：Track 7 + Module 118 + Topic 3；content 层 0 |
| Production Topic | 3 条均 `unpublished`、`navigable: false`、`text` 与 `summary` 均为空，符合 D-19 分类可见与正文隔离边界 |
| 现有产物 | dev 347 238 B `ecda6434…c767`；validation 81 979 B `de63271b…113d`；production 81 979 B `d1ef3a89…11919`，与 F.3 一致 |

### I.3 当前唯一正确的阶段判断

1. **Phase A：Accepted。**
2. **R-04-P1 / D-19：Accepted（Option B），已关闭。**
3. **Phase B：十篇全部已授权，但尚未执行。** 不得把授权当作 Accepted / Published 状态或 Production 发布结果。
4. **Step 3.5.5 整体：尚未完成。** 等待 Phase B 实际执行与验收。
5. **Step 3.5.6：未启动、未授权。**

# Step 3.6.1 — First Batch Selection Report

日期：2026-12-16  
范围：118 个 Module 中尚无 Published 正文的候选；本批选择 **6 个 Module**（要求 5–8 个）。  
状态边界：6 篇均为 `Draft` / `Not Reviewed` / `0.1.0`，不修改十篇已 Published 正文，不自动发布。

## 1. 选择逻辑

本批不按 Track 数量平均分配，而是按以下标准综合选择：

1. 是否能直接承接已 Published 的 7 篇 Module 和 3 篇 Topic，形成可阅读的知识网络。
2. 是否覆盖 AI Engineering 的核心工作流：应用接口与上下文 → 工具调用 → 模型骨干 → 后训练 → 推理系统。
3. 是否有稳定的 E1 原始论文、官方文档与权威教材足以支撑关键技术结论。
4. 是否包含可解释的机制、工程决策与 Trade-off，而不是术语清单。
5. 是否能在同一批内形成“基础 → 应用 → 训练 → 推理”的交叉引用，提升后续 Module 的复用价值。
6. 是否避免首批全部集中在同一细分方向；同时不为了 Track 均衡牺牲实际价值。

最终主题覆盖：应用层 3 篇（024、027、031）、多模态/模型骨干 1 篇（044）、后训练算法 1 篇（064）、推理/Infra 1 篇（086）。其中 044 同时为已发布 026/030/050 等提供前置支撑，064 为已发布 066 提供前置支撑，086 为 Infra 主线提供核心框架。

## 2. 选定清单与定位

| 顺序 | Canonical ID | Module | Track | 目标读者 | 核心学习目标 | 预计深度 / 规模 |
|---:|---|---|---|---|---|---|
| 1 | KA-N-000024 | LLM 基础与应用 | 01.1 AI 应用与 Agent 系统工程 | 应用工程师、转型 AI 的软件工程师 | 理解 API 调用、Token/上下文窗口、解码参数与能力边界；能估算成本与延迟 | Applied / Core；约 1.05 万字符，10 节 |
| 2 | KA-N-000027 | 工具使用与函数调用 | 01.1 AI 应用与 Agent 系统工程 | 应用/Agent 工程师 | 理解工具 schema、调用循环、参数校验、并行调用与安全边界 | Applied / Core；约 1.02 万字符，10 节 |
| 3 | KA-N-000031 | 上下文工程 | 01.1 AI 应用与 Agent 系统工程 | LLM 应用与 Agent 工程师 | 掌握上下文预算、位置效应、压缩、缓存与评测 | Core；约 1.03 万字符，10 节 |
| 4 | KA-N-000044 | Transformer 与基础模型 | 01.2 多模态与生成式模型 | 算法工程师、准备面试的工程师 | 理解 Attention、位置编码、架构家族、Scaling Laws 与 KV Cache | Core；约 1.16 万字符，10 节 |
| 5 | KA-N-000064 | 监督微调 | 02.1 大模型算法与后训练 | 算法工程师、后训练工程师 | 理解 SFT 目标、loss mask、指令数据、LoRA/QLoRA 与评测回归 | Core；约 0.97 万字符，10 节 |
| 6 | KA-N-000086 | 推理架构 | 02.2 AI 训练与推理系统 / Infra | 推理/平台工程师、Infra 候选人 | 理解 Prefill/Decode、KV Cache 估算、Continuous Batching、PagedAttention 与 SLA | Core；约 1.08 万字符，10 节 |

## 3. 逐篇选择理由

### 3.1 KA-N-000024 — LLM 基础与应用

- **选择理由：** 所有应用与 Agent 内容的共同入口；已发布 026 在 Registry 中正式登记 Depends-On 024（`KA-REL-000005`），补齐后可以让 Agent 架构正文的前置不再悬空；招聘中 API 工程、Token 成本、上下文与解码参数是高频基础问题。
- **依赖节点：** 044 Transformer 与基础模型；040 AI 应用后端（后续阅读）；026 Agent 架构。
- **主要章节：** 模块概览、范围与边界、知识结构、核心知识（调用语义、Token、上下文窗口、采样参数、结构化输出、成本/延迟）、工程实践、学习导航、知识资源、技术演进、相关知识、维护说明。
- **主要资源（9 条）：** GPT-3、InstructGPT、tiktoken、Illustrated Transformer、OpenAI API 文档、Lost in the Middle、LongBench、LLMLingua、Attention Is All You Need。
- **主要缺口/边界：** 不绑定具体厂商模型版本与价格；读者需要后续 027/031 形成工具调用与上下文工程的完整实践。

### 3.2 KA-N-000027 — 工具使用与函数调用

- **选择理由：** Agent 从“会说话”走向“能做事”的关键接口；已发布 026 需要它作为行动能力的落地点；工程价值高且适配面试中的 function calling 设计题。
- **依赖节点：** 024 LLM 基础、026 Agent 架构、034 Agent 协议与互操作（互操作扩展）。
- **主要章节：** 工具 schema 与调用协议、调用循环、并行调用与错误处理、参数校验、安全与最小权限、MCP 等互操作协议。
- **主要资源（6 条）：** OpenAI Function Calling 指南、Anthropic Tool use、Toolformer、Gorilla、ReAct、MCP Specification。
- **主要缺口/边界：** 协议版本与厂商字段变化快，正文强调机制与通用契约；具体 SDK 代码以所用版本文档为准。

### 3.3 KA-N-000031 — 上下文工程

- **选择理由：** 长上下文与 Agent 普及后的核心工程能力；已发布 030 在 Registry 中登记 Related-To 031（`KA-REL-000016`）；能把 Token 预算、位置偏差、压缩与提示缓存组织成可落地的方法论。
- **依赖节点：** 024 LLM 基础、030 RAG 与知识系统、032 Agent 记忆系统（扩展）。
- **主要章节：** 上下文预算模型、信息组织、长上下文位置效应、压缩与摘要、提示缓存、上下文评测。
- **主要资源（6 条）：** Lost in the Middle、LongBench、LLMLingua、Anthropic Prompt caching、Anthropic Effective context engineering、RAG 原始论文。
- **主要缺口/边界：** 上下文窗口与缓存实现迭代快；正文强调预算模型和评测方法，不承诺固定性能数值。

### 3.4 KA-N-000044 — Transformer 与基础模型

- **选择理由：** 模型骨干知识是 026/030/050 等内容的共同支撑；已发布 050 在 Registry 中 Depends-On 044（`KA-REL-000010`）；同时服务算法、应用、Infra 与面试准备。
- **依赖节点：** 013 深度学习基础、009 数学与统计；后续 050 视觉语言模型、059 大模型架构研究、064 监督微调、086 推理架构。
- **主要章节：** 缩放点积注意力与多头机制、位置编码（RoPE）、Encoder/Decoder-only 与 Diffusion 对照、Scaling Laws、FlashAttention、KV Cache 与 GQA。
- **主要资源（11 条）：** Attention Is All You Need、BERT、ViT、Scaling Laws、RoFormer、FlashAttention、Annotated Transformer、GPT-3、InstructGPT、Illustrated Transformer、GQA。
- **主要缺口/边界：** 不展开 MoE/SSM 完整推导；这些留给 059 大模型架构研究。

### 3.5 KA-N-000064 — 监督微调

- **选择理由：** 后训练是模型从“续写”变为“助手”的核心环节；已发布 066 在 Registry 中 Depends-On 064（`KA-REL-000013`）；同时与 069 模型适配与压缩、072 模型评估交叉。
- **依赖节点：** 044 Transformer 与基础模型、061 预训练、013 深度学习基础。
- **主要章节：** SFT 目标与 loss mask、指令数据构造与质量、chat template、全参/LoRA/QLoRA、训练配置、失败模式、评测与上线门槛。
- **主要资源（7 条）：** FLAN、InstructGPT、Scaling Instruction-Finetuned Language Models、LIMA、LoRA、QLoRA、TRL SFTTrainer 文档。
- **主要缺口/边界：** 不展开 DPO/RLHF（065）与大规模分布式训练系统（079/080）；正文提供最小代码与工程排查表。

### 3.6 KA-N-000086 — 推理架构

- **选择理由：** AI 工程落地的成本与延迟核心；已发布 076 在 Registry 中 Applied-In 087（`KA-REL-000020`），086 是理解 087/088/089 的系统框架；承接 044 的 KV Cache 概念，形成“模型 → 系统”的闭环。
- **依赖节点：** 044 Transformer 与基础模型、075 AI 硬件与加速器、079 并行计算、016 系统与计算。
- **主要章节：** Prefill/Decode 计算特征、KV Cache 与显存估算、Continuous Batching、PagedAttention、MQA/GQA、张量并行与解耦、TTFT/TPOT/Goodput 与故障排查。
- **主要资源（8 条）：** Efficiently Scaling Transformer Inference、Orca、PagedAttention/vLLM、MQA、GQA、Splitwise、vLLM 文档、FlashAttention。
- **主要缺口/边界：** 不展开投机解码算法与量化推理细节（087）；具体性能数字需按目标硬件实测。

## 4. 建设顺序与依赖关系

建议阅读/生产顺序：**024 → 027 → 031 → 044 → 064 → 086**，但实际引用关系允许跳读：

- 024 是 027、031 的应用基础；027 在 024 的模型接口之上引入外部工具。
- 031 与 024、030 共享上下文与检索边界；读 031 前应了解 Token/窗口。
- 044 是 024 的机制底座，也是 064、086 的前置；建议与 024 交叉阅读。
- 064 依赖 044 的自回归架构；086 依赖 044 的 KV Cache 与 Attention 结构。
- 027/031/064 的 Agent/Tool/评测内容可与已发布 026/030/066 互链，形成后续内容复用的锚点。

## 5. 证据策略与模板适配建议

- 新增 32 条 Resources（KA-R-000016 至 KA-R-000047）与 46 条 Resource Links（KA-RL-000023 至 KA-RL-000068）；资源证据等级以 E1 原始论文与官方文档为主，E2/E3 仅作入门与工程补充。
- 正文在关键技术结论处使用 `[KA-R-xxxxxx]` 行内引用，并在第 7 节提供“证据对照”，使引用与来源对应；每个 `KA-R-` 引用均必须存在于该 Module 的 Resource Link 中（已由 `test_content_batch_1.py` 强制验证）。
- **最小、向后兼容的模板改进建议：** 现有模板已可容纳文内 `[KA-R-xxxxxx]` 引用与证据对照；若未来希望自动校验“每段至少一条来源”，可在模板中增加可选的 `Evidence Map` 小节或 YAML `claim_evidence` 元数据，但本批不修改模板或 Schema，仅引用现有字段与正文惯例。

## 6. 不选入首批的说明（节选）

- **KA-N-000025 提示工程、KA-N-000037 AI 应用评测、KA-N-000039 AI 安全与防护：** 价值高，排在 Backlog 7–18，下一批优先；本批先建立 024/027/031 的共同底座。
- **KA-N-000087 大模型推理优化：** 与 086 强相关，但需要先理解 Prefill/Decode 与 KV Cache，安排在 Backlog 更后位置。
- **Harness/机器人/工业应用：** 方向重要但依赖物理系统与领域数据，先完成通用 AI Engineering 主线再扩展。
- **低优先级 Awareness 模块（如 034 之外的部分 P3）：** 有明确价值但当前复用面窄或资料成熟度较低，Backlog 给出较低生产顺序并说明理由，不删除节点。
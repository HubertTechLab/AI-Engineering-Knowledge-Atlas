# Content Production Backlog（全部 118 个 Module）

生成日期：2026-12-16  
数据源：`registry/nodes.yaml`、`registry/resource_links.yaml` 与当前内容目录；完整结构化记录见 `reports/step-3.6.1-content-production-backlog.yaml`。

> 本 Backlog 是内容生产计划，不修改 Taxonomy Baseline、Canonical ID、节点层级或 Registry Schema。Topic 节点不计入 118 Module。

## 1. 状态总览

| Content Status | 数量 | 说明 |
|---|---:|---|
| Published | 118 | 已发布正文（内容版本 1.0.0） |
| Accepted | 0 | 已通过独立复审、待发布 |
| Draft | 0 | 待独立复审 |
| Missing | 0 | 尚无知识正文 |
| **Total** | **118** | |

排序方法：已 Published 顺序 0；其余保持原 Production Priority；节点原 `priority` 仅作参考。

最近更新：Step 3.6.3 Batch 19 将 4 篇内容状态推进为 Published。

## 2. 各 Track 状态分布

| Track | Published | Accepted | Draft | Missing | Total |
|---|---:|---:|---:|---:|---:|
| 00 跨领域共同技术底座 | 15 | 0 | 0 | 0 | 15 |
| 01.1 AI 应用与 Agent 系统工程 | 19 | 0 | 0 | 0 | 19 |
| 01.2 多模态与生成式模型 | 16 | 0 | 0 | 0 | 16 |
| 02.1 大模型算法与后训练 | 16 | 0 | 0 | 0 | 16 |
| 02.2 AI 训练与推理系统 / Infra | 19 | 0 | 0 | 0 | 19 |
| 03.1 具身智能、机器人与自动驾驶 | 21 | 0 | 0 | 0 | 21 |
| 03.2 工业 AI 应用 | 12 | 0 | 0 | 0 | 12 |
| **Total** | **118** | **0** | **0** | **0** | **118** |

## 3. 全部 118 个 Module 明细

### 00 跨领域共同技术底座

| 顺序 | Canonical ID | Code | Module | Status | Priority | Depth | 资源 | Dependencies | 完成批次 |
|---|---|---|---|---|---|---|---:|---|---|
| 0 | KA-N-000009 | 00.01 | 数学与统计（Mathematics & Statistics） | Published | P1 | Core | KA-R-000007, KA-R-000009, KA-R-000031 | 本科线性代数、概率论基础 | Step 3.6.3 |
| 0 | KA-N-000010 | 00.02 | 优化（Optimization） | Published | P1 | Core | KA-R-000003, KA-R-000004, KA-R-000009 | KA-N-000009 | Step 3.6.3 |
| 0 | KA-N-000011 | 00.03 | 编程与计算机科学（Programming & Computer Science） | Published | P1 | Core | KA-R-000005, KA-R-000019, KA-R-000068 | 无（编程入门） | Step 3.6.3 |
| 0 | KA-N-000012 | 00.04 | 机器学习基础（Machine Learning Fundamentals） | Published | P1 | Core | KA-R-000007, KA-R-000016, KA-R-000029 | KA-N-000009；KA-N-000011 | Step 3.6.3 |
| 0 | KA-N-000013 | 00.05 | 深度学习基础（Deep Learning Fundamentals） | Published | P1 | Core | KA-R-000001, KA-R-000029, KA-R-000033 | KA-N-000010；KA-N-000012 | Step 3.6.3 |
| 0 | KA-N-000014 | 00.06 | 数据工程基础（Data Engineering Fundamentals） | Published | P1 | Core | KA-R-000002, KA-R-000025, KA-R-000067 | KA-N-000011；KA-N-000020 | Step 3.6.3 |
| 0 | KA-N-000015 | 00.07 | 软件工程（Software Engineering） | Published | P1 | Applied | KA-R-000006, KA-R-000062, KA-R-000068 | KA-N-000011 | Step 3.6.3 |
| 0 | KA-N-000016 | 00.08 | 系统与计算（Systems & Computing） | Published | P1 | Core | KA-R-000005, KA-R-000033, KA-R-000062 | KA-N-000011 | Step 3.6.3 |
| 0 | KA-N-000017 | 00.09 | 研究与技术实践（Research & Technical Practice） | Published | P1 | Applied | KA-R-000054, KA-R-000057, KA-R-000061 | KA-N-000011；KA-N-000012 | Step 3.6.3 |
| 0 | KA-N-000018 | 00.10 | 信号处理（Signal Processing） | Published | P2 | Applied | KA-R-000030, KA-R-000032, KA-R-000033 | KA-N-000009；KA-N-000010 | Step 3.6.3 |
| 0 | KA-N-000019 | 00.11 | 控制理论与动态系统（Control Theory & Dynamical Systems） | Published | P2 | Applied | KA-R-000003, KA-R-000010, KA-R-000011 | KA-N-000009；KA-N-000010 | Step 3.6.3 |
| 0 | KA-N-000020 | 00.12 | 数据库与数据系统（Databases & Data Systems） | Published | P2 | Applied | KA-R-000043, KA-R-000062, KA-R-000067 | KA-N-000011 | Step 3.6.3 |
| 0 | KA-N-000021 | 00.13 | 计算机网络与云计算（Computer Networks & Cloud Computing） | Published | P2 | Applied | KA-R-000027, KA-R-000056, KA-R-000062 | KA-N-000016 | Step 3.6.3 |
| 0 | KA-N-000022 | 00.14 | 网络安全与隐私（Cybersecurity & Privacy） | Published | P2 | Applied | KA-R-000056, KA-R-000057, KA-R-000058 | KA-N-000016；KA-N-000021 | Step 3.6.3 |
| 0 | KA-N-000023 | 00.15 | 数值计算（Numerical Computing） | Published | P2 | Applied | KA-R-000005, KA-R-000009, KA-R-000033 | KA-N-000009；KA-N-000011 | Step 3.6.3 |

### 01.1 AI 应用与 Agent 系统工程

| 顺序 | Canonical ID | Code | Module | Status | Priority | Depth | 资源 | Dependencies | 完成批次 |
|---|---|---|---|---|---|---|---:|---|---|
| 0 | KA-N-000026 | 01.1.03 | Agent 架构（Agent Architecture） | Published | P0 | Core | KA-R-000013 | KA-N-000024 | — |
| 0 | KA-N-000030 | 01.1.07 | RAG 与知识系统（RAG & Knowledge Systems） | Published | P0 | Core | KA-R-000002 | KA-N-000020 | — |
| 0 | KA-N-000024 | 01.1.01 | LLM 基础与应用（LLM Fundamentals & Application） | Published | P0 | Applied | KA-R-000001, KA-R-000016, KA-R-000017, KA-R-000018, KA-R-000019, KA-R-000022, KA-R-000024, KA-R-000025, KA-R-000026 | 同 Track 前置阅读 | Step 3.6.3 |
| 0 | KA-N-000027 | 01.1.04 | 工具使用与函数调用（Tool Use & Function Calling） | Published | P0 | Applied | KA-R-000006, KA-R-000013, KA-R-000020, KA-R-000021, KA-R-000022, KA-R-000023 | KA-N-000025；KA-N-000026 | Step 3.6.3 |
| 0 | KA-N-000031 | 01.1.08 | 上下文工程（Context Engineering） | Published | P0 | Core | KA-R-000002, KA-R-000024, KA-R-000025, KA-R-000026, KA-R-000027, KA-R-000028 | KA-N-000029；KA-N-000030 | Step 3.6.3 |
| 0 | KA-N-000025 | 01.1.02 | 提示工程（Prompt Engineering） | Published | P0 | Applied | KA-R-000016, KA-R-000017, KA-R-000024, KA-R-000027, KA-R-000035, KA-R-000036, KA-R-000037, KA-R-000052, KA-R-000053 | KA-N-000024；KA-N-000037 | Step 3.6.3 |
| 0 | KA-N-000037 | 01.1.14 | AI 应用评测（AI Application Evaluation） | Published | P0 | Core | KA-R-000025, KA-R-000054, KA-R-000055, KA-R-000060, KA-R-000061 | KA-N-000024；KA-N-000026；KA-N-000031 | Step 3.6.3 |
| 0 | KA-N-000039 | 01.1.16 | AI 安全与防护（AI Safety & Security） | Published | P0 | Core | KA-R-000006, KA-R-000022, KA-R-000023, KA-R-000056, KA-R-000057, KA-R-000058 | KA-N-000024；KA-N-000026；KA-N-000027 | Step 3.6.3 |
| 0 | KA-N-000028 | 01.1.05 | Agent 工作流与编排（Agent Workflow & Orchestration） | Published | P0 | Applied | KA-R-000013, KA-R-000022, KA-R-000023, KA-R-000027, KA-R-000028, KA-R-000059 | KA-N-000026；KA-N-000027 | Step 3.6.3 |
| 0 | KA-N-000038 | 01.1.15 | Agent 可观测性与可靠性（Agent Observability & Reliability） | Published | P0 | Applied | KA-R-000056, KA-R-000057, KA-R-000062, KA-R-000063 | KA-N-000026；KA-N-000037 | Step 3.6.3 |
| 0 | KA-N-000032 | 01.1.09 | Agent 记忆系统（Agent Memory Systems） | Published | P1 | Applied | KA-R-000024, KA-R-000028, KA-R-000064, KA-R-000065 | KA-N-000026；KA-N-000030 | Step 3.6.3 |
| 0 | KA-N-000033 | 01.1.10 | Agent 运行时与执行（Agent Runtime & Execution） | Published | P1 | Applied | KA-R-000006, KA-R-000013, KA-R-000022, KA-R-000023, KA-R-000067 | KA-N-000026；KA-N-000039 | Step 3.6.3 |
| 0 | KA-N-000029 | 01.1.06 | 多 Agent 系统（Multi-Agent Systems） | Published | P1 | Applied | KA-R-000013, KA-R-000023, KA-R-000059, KA-R-000066 | KA-N-000026；KA-N-000028 | Step 3.6.3 |
| 0 | KA-N-000040 | 01.1.17 | AI 应用后端（AI Application Backend） | Published | P1 | Applied | KA-R-000022, KA-R-000023, KA-R-000027, KA-R-000047, KA-R-000056, KA-R-000068 | KA-N-000024；KA-N-000020；KA-N-000021 | Step 3.6.3 |
| 0 | KA-N-000034 | 01.1.11 | Agent 协议与互操作（Agent Protocols & Interoperability） | Published | P1 | Awareness | KA-R-000006, KA-R-000022, KA-R-000023, KA-R-000069 | KA-N-000027；KA-N-000028 | Step 3.6.3 |
| 0 | KA-N-000035 | 01.1.12 | 长时运行与有状态 Agent（Long-running & Stateful Agents） | Published | P1 | Applied | KA-R-000013, KA-R-000028, KA-R-000067 | KA-N-000026；KA-N-000032；KA-N-000033 | Step 3.6.3 |
| 0 | KA-N-000036 | 01.1.13 | 人机交互与协同（Human-Agent Interaction） | Published | P1 | Applied | KA-R-000028, KA-R-000050, KA-R-000056, KA-R-000057 | KA-N-000026；KA-N-000039 | Step 3.6.3 |
| 0 | KA-N-000041 | 01.1.18 | AI 应用部署（AI Application Deployment） | Published | P1 | Applied | KA-R-000027, KA-R-000047, KA-R-000056, KA-R-000068 | KA-N-000040；KA-N-000021；KA-N-000086 | Step 3.6.3 |
| 0 | KA-N-000042 | 01.1.19 | AI 产品工程（AI Product Engineering） | Published | P1 | Applied | KA-R-000027, KA-R-000028, KA-R-000055, KA-R-000056 | KA-N-000037；KA-N-000036 | Step 3.6.3 |

### 01.2 多模态与生成式模型

| 顺序 | Canonical ID | Code | Module | Status | Priority | Depth | 资源 | Dependencies | 完成批次 |
|---|---|---|---|---|---|---|---:|---|---|
| 0 | KA-N-000050 | 01.2.08 | 视觉语言模型（Vision-Language Models） | Published | P1 | Core | KA-R-000008, KA-R-000014, KA-R-000015 | KA-N-000044；KA-N-000051 | — |
| 0 | KA-N-000044 | 01.2.02 | Transformer 与基础模型（Transformer & Foundation Models） | Published | P0 | Core | KA-R-000001, KA-R-000016, KA-R-000017, KA-R-000018, KA-R-000029, KA-R-000030, KA-R-000031, KA-R-000032, KA-R-000033, KA-R-000034, KA-R-000045 | KA-N-000043 | Step 3.6.3 |
| 0 | KA-N-000043 | 01.2.01 | 生成式 AI 基础（Generative AI Fundamentals） | Published | P0 | Core | KA-R-000001, KA-R-000016, KA-R-000048, KA-R-000049, KA-R-000050 | KA-N-000044；KA-N-000045 | Step 3.6.3 |
| 0 | KA-N-000045 | 01.2.03 | 文本生成（Text Generation） | Published | P0 | Core | KA-R-000001, KA-R-000016, KA-R-000022, KA-R-000023, KA-R-000033, KA-R-000044, KA-R-000045, KA-R-000047, KA-R-000051 | KA-N-000044；KA-N-000024 | Step 3.6.3 |
| 0 | KA-N-000049 | 01.2.07 | 多模态理解（Multimodal Understanding） | Published | P1 | Core | KA-R-000001, KA-R-000010, KA-R-000011 | KA-N-000044；KA-N-000050 | Step 3.6.3 |
| 0 | KA-N-000051 | 01.2.09 | 多模态表示与融合（Multimodal Representation & Fusion） | Published | P1 | Applied | KA-R-000001, KA-R-000008 | KA-N-000044；KA-N-000050 | Step 3.6.3 |
| 0 | KA-N-000046 | 01.2.04 | 图像生成（Image Generation） | Published | P1 | Applied | KA-R-000048, KA-R-000049, KA-R-000050 | KA-N-000043；KA-N-000044 | Step 3.6.3 |
| 0 | KA-N-000047 | 01.2.05 | 视频生成（Video Generation） | Published | P1 | Applied | KA-R-000001, KA-R-000048, KA-R-000050 | KA-N-000046；KA-N-000044 | Step 3.6.3 |
| 0 | KA-N-000048 | 01.2.06 | 音频与语音生成（Audio & Speech Generation） | Published | P2 | Applied | KA-R-000001, KA-R-000031, KA-R-000050 | KA-N-000043；KA-N-000018 | Step 3.6.3 |
| 0 | KA-N-000052 | 01.2.10 | 生成模型适配（Generative Model Adaptation） | Published | P1 | Applied | KA-R-000038, KA-R-000039, KA-R-000040 | KA-N-000069；KA-N-000046 | Step 3.6.3 |
| 0 | KA-N-000057 | 01.2.15 | 生成模型评测（Generative Model Evaluation） | Published | P1 | Applied | KA-R-000050, KA-R-000054, KA-R-000055, KA-R-000061 | KA-N-000050；KA-N-000037 | Step 3.6.3 |
| 0 | KA-N-000058 | 01.2.16 | 生成模型部署（Generative Model Deployment） | Published | P1 | Applied | KA-R-000027, KA-R-000041, KA-R-000047, KA-R-000056 | KA-N-000086；KA-N-000069 | Step 3.6.3 |
| 0 | KA-N-000053 | 01.2.11 | 3D 与空间生成（3D & Spatial Generation） | Published | P2 | Awareness | KA-R-000001, KA-R-000049, KA-R-000050 | KA-N-000046；KA-N-000051 | Step 3.6.3 |
| 0 | KA-N-000054 | 01.2.12 | 世界模型（World Models） | Published | P2 | Awareness | KA-R-000010, KA-R-000011, KA-R-000050 | KA-N-000043；KA-N-000047 | Step 3.6.3 |
| 0 | KA-N-000055 | 01.2.13 | 实时多模态系统（Real-time Multimodal Systems） | Published | P2 | Awareness | KA-R-000027, KA-R-000041, KA-R-000046, KA-R-000047 | KA-N-000048；KA-N-000050 | Step 3.6.3 |
| 0 | KA-N-000056 | 01.2.14 | 数字人与虚拟角色（Digital Humans & Avatars） | Published | P3 | Awareness | KA-R-000001, KA-R-000048, KA-R-000049, KA-R-000050 | KA-N-000053；KA-N-000055 | Step 3.6.3 |

### 02.1 大模型算法与后训练

| 顺序 | Canonical ID | Code | Module | Status | Priority | Depth | 资源 | Dependencies | 完成批次 |
|---|---|---|---|---|---|---|---:|---|---|
| 0 | KA-N-000066 | 02.1.08 | 大模型强化学习（Reinforcement Learning for LLMs） | Published | P1 | Specialized | KA-R-000003, KA-R-000009 | KA-N-000010；KA-N-000064 | — |
| 0 | KA-N-000064 | 02.1.06 | 监督微调（Supervised Fine-tuning） | Published | P0 | Core | KA-R-000017, KA-R-000035, KA-R-000036, KA-R-000037, KA-R-000038, KA-R-000039, KA-R-000040 | KA-N-000062；KA-N-000063 | Step 3.6.3 |
| 0 | KA-N-000061 | 02.1.03 | 预训练（Pre-training） | Published | P1 | Specialized | KA-R-000017, KA-R-000031, KA-R-000037, KA-R-000041 | KA-N-000044；KA-N-000062 | Step 3.6.3 |
| 0 | KA-N-000062 | 02.1.04 | 训练数据工程（Training Data Engineering） | Published | P1 | Core | KA-R-000017, KA-R-000031, KA-R-000037, KA-R-000040 | KA-N-000014；KA-N-000024 | Step 3.6.3 |
| 0 | KA-N-000065 | 02.1.07 | 偏好优化（Preference Optimization） | Published | P1 | Core | KA-R-000003, KA-R-000004, KA-R-000017 | KA-N-000064；KA-N-000066 | Step 3.6.3 |
| 0 | KA-N-000067 | 02.1.09 | 推理与测试时扩展（Reasoning & Test-time Scaling） | Published | P1 | Specialized | KA-R-000031, KA-R-000052, KA-R-000053 | KA-N-000044；KA-N-000066 | Step 3.6.3 |
| 0 | KA-N-000068 | 02.1.10 | 对齐与安全训练（Alignment & Safety Training） | Published | P1 | Core | KA-R-000003, KA-R-000017, KA-R-000056, KA-R-000057 | KA-N-000064；KA-N-000065 | Step 3.6.3 |
| 0 | KA-N-000069 | 02.1.11 | 模型适配与压缩（Model Adaptation & Compression） | Published | P1 | Applied | KA-R-000038, KA-R-000039, KA-R-000041, KA-R-000047 | KA-N-000044；KA-N-000064 | Step 3.6.3 |
| 0 | KA-N-000072 | 02.1.14 | 模型评估与基准（Model Evaluation & Benchmarking） | Published | P0 | Core | KA-R-000050, KA-R-000053, KA-R-000054, KA-R-000055, KA-R-000061 | KA-N-000037；KA-N-000044 | Step 3.6.3 |
| 0 | KA-N-000063 | 02.1.05 | 合成数据与自我改进（Synthetic Data & Self-improvement） | Published | P1 | Specialized | KA-R-000017, KA-R-000031, KA-R-000037, KA-R-000040 | KA-N-000062；KA-N-000064 | Step 3.6.3 |
| 0 | KA-N-000060 | 02.1.02 | 分词与词表（Tokenization & Vocabulary） | Published | P2 | Applied | KA-R-000016, KA-R-000031, KA-R-000044 | KA-N-000044；KA-N-000024 | Step 3.6.3 |
| 0 | KA-N-000059 | 02.1.01 | 大模型架构研究（LLM Architecture Research） | Published | P1 | Specialized | KA-R-000001, KA-R-000033, KA-R-000044, KA-R-000045 | KA-N-000044 | Step 3.6.3 |
| 0 | KA-N-000070 | 02.1.12 | 持续学习（Continual Learning） | Published | P2 | Awareness | KA-R-000037, KA-R-000038, KA-R-000039, KA-R-000040 | KA-N-000064；KA-N-000062 | Step 3.6.3 |
| 0 | KA-N-000071 | 02.1.13 | 多模态模型训练（Multimodal Model Training） | Published | P2 | Specialized | KA-R-000001, KA-R-000010, KA-R-000011, KA-R-000031 | KA-N-000050；KA-N-000062 | Step 3.6.3 |
| 0 | KA-N-000073 | 02.1.15 | 可解释性与机制分析（Interpretability & Mechanistic Analysis） | Published | P2 | Awareness | KA-R-000052, KA-R-000055, KA-R-000057 | KA-N-000044；KA-N-000072 | Step 3.6.3 |
| 0 | KA-N-000074 | 02.1.16 | 模型扩展与算力分配（Model Scaling & Compute Allocation） | Published | P2 | Specialized | KA-R-000031, KA-R-000041, KA-R-000042, KA-R-000046 | KA-N-000061；KA-N-000044 | Step 3.6.3 |

### 02.2 AI 训练与推理系统 / Infra

| 顺序 | Canonical ID | Code | Module | Status | Priority | Depth | 资源 | Dependencies | 完成批次 |
|---|---|---|---|---|---|---|---:|---|---|
| 0 | KA-N-000076 | 02.2.02 | GPU 编程（GPU Programming） | Published | P2 | Specialized | KA-R-000005 | KA-N-000016 | — |
| 0 | KA-N-000086 | 02.2.12 | 推理架构（Inference Architecture） | Published | P1 | Core | KA-R-000033, KA-R-000041, KA-R-000042, KA-R-000043, KA-R-000044, KA-R-000045, KA-R-000046, KA-R-000047 | KA-N-000084；KA-N-000085 | Step 3.6.3 |
| 0 | KA-N-000075 | 02.2.01 | AI 硬件与加速器（AI Hardware & Accelerators） | Published | P1 | Core | KA-R-000001, KA-R-000033, KA-R-000041 | KA-N-000016 | Step 3.6.3 |
| 0 | KA-N-000079 | 02.2.05 | 并行计算（Parallel Computing） | Published | P1 | Core | KA-R-000033, KA-R-000041, KA-R-000046 | KA-N-000016；KA-N-000075 | Step 3.6.3 |
| 0 | KA-N-000080 | 02.2.06 | 分布式训练系统（Distributed Training Systems） | Published | P1 | Core | KA-R-000041, KA-R-000046, KA-R-000047 | KA-N-000079；KA-N-000020 | Step 3.6.3 |
| 0 | KA-N-000083 | 02.2.09 | 训练框架与运行时（Training Frameworks & Runtime） | Published | P1 | Applied | KA-R-000033, KA-R-000040, KA-R-000047 | KA-N-000079；KA-N-000011 | Step 3.6.3 |
| 0 | KA-N-000084 | 02.2.10 | 训练性能优化（Training Performance Optimization） | Published | P1 | Applied | KA-R-000033, KA-R-000038, KA-R-000041 | KA-N-000075；KA-N-000080 | Step 3.6.3 |
| 0 | KA-N-000077 | 02.2.03 | 算子工程（Kernel Engineering） | Published | P2 | Specialized | KA-R-000001, KA-R-000033, KA-R-000047 | KA-N-000076；KA-N-000075 | Step 3.6.3 |
| 0 | KA-N-000078 | 02.2.04 | AI 编译器与图优化（AI Compiler & Graph Optimization） | Published | P2 | Specialized | KA-R-000033, KA-R-000041, KA-R-000047 | KA-N-000076；KA-N-000077 | Step 3.6.3 |
| 0 | KA-N-000081 | 02.2.07 | 高速互联与网络（High-speed Interconnect & Networking） | Published | P2 | Applied | KA-R-000033, KA-R-000041, KA-R-000047 | KA-N-000021；KA-N-000075 | Step 3.6.3 |
| 0 | KA-N-000082 | 02.2.08 | 分布式系统工程（Distributed Systems Engineering） | Published | P2 | Applied | KA-R-000033, KA-R-000041, KA-R-000047 | KA-N-000016；KA-N-000021 | Step 3.6.3 |
| 0 | KA-N-000085 | 02.2.11 | AI 存储与数据系统（AI Storage & Data Systems） | Published | P2 | Applied | KA-R-000033, KA-R-000041, KA-R-000047 | KA-N-000020；KA-N-000080 | Step 3.6.3 |
| 0 | KA-N-000087 | 02.2.13 | 大模型推理优化（LLM Inference Optimization） | Published | P1 | Core | KA-R-000033, KA-R-000041, KA-R-000047 | KA-N-000086；KA-N-000044 | Step 3.6.3 |
| 0 | KA-N-000088 | 02.2.14 | 推理服务与调度（Inference Serving & Scheduling） | Published | P1 | Applied | KA-R-000033, KA-R-000041, KA-R-000047 | KA-N-000086；KA-N-000087；KA-N-000021 | Step 3.6.3 |
| 0 | KA-N-000089 | 02.2.15 | 推理解耦（Inference Disaggregation） | Published | P2 | Awareness | KA-R-000042, KA-R-000046, KA-R-000047 | KA-N-000086；KA-N-000087 | Step 3.6.3 |
| 0 | KA-N-000090 | 02.2.16 | AI 基础设施可观测性（AI Infrastructure Observability） | Published | P2 | Applied | KA-R-000056, KA-R-000062, KA-R-000063 | KA-N-000086；KA-N-000016 | Step 3.6.3 |
| 0 | KA-N-000091 | 02.2.17 | 基础设施可靠性与安全（AI Infrastructure Reliability & Security） | Published | P2 | Applied | KA-R-000056, KA-R-000057, KA-R-000062 | KA-N-000086；KA-N-000022 | Step 3.6.3 |
| 0 | KA-N-000092 | 02.2.18 | AI 平台与云工程（AI Platform & Cloud Engineering） | Published | P2 | Applied | KA-R-000042, KA-R-000047, KA-R-000062 | KA-N-000021；KA-N-000083 | Step 3.6.3 |
| 0 | KA-N-000093 | 02.2.19 | 资源管理与成本优化（AI Resource Management & Cost Optimization） | Published | P2 | Applied | KA-R-000041, KA-R-000046, KA-R-000047 | KA-N-000086；KA-N-000021 | Step 3.6.3 |

### 03.1 具身智能、机器人与自动驾驶

| 顺序 | Canonical ID | Code | Module | Status | Priority | Depth | 资源 | Dependencies | 完成批次 |
|---|---|---|---|---|---|---|---:|---|---|
| 0 | KA-N-000103 | 03.1.10 | 视觉语言动作模型（Vision-Language-Action Models） | Published | P1 | Specialized | KA-R-000010, KA-R-000011 | KA-N-000050；KA-N-000105 | — |
| 0 | KA-N-000094 | 03.1.01 | 机器人学基础（Robotics Fundamentals） | Published | P2 | Core | KA-R-000003, KA-R-000010, KA-R-000011 | KA-N-000009；KA-N-000013 | Step 3.6.3 |
| 0 | KA-N-000095 | 03.1.02 | 机器人硬件与系统（Robot Hardware & Systems） | Published | P2 | Applied | KA-R-000005, KA-R-000011, KA-R-000062 | KA-N-000094 | Step 3.6.3 |
| 0 | KA-N-000096 | 03.1.03 | 机器人感知（Robot Perception） | Published | P2 | Core | KA-R-000008, KA-R-000014, KA-R-000030 | KA-N-000018；KA-N-000050 | Step 3.6.3 |
| 0 | KA-N-000097 | 03.1.04 | 传感器融合（Sensor Fusion） | Published | P2 | Applied | KA-R-000010, KA-R-000011, KA-R-000014 | KA-N-000018；KA-N-000096 | Step 3.6.3 |
| 0 | KA-N-000098 | 03.1.05 | 定位与建图（Localization & Mapping） | Published | P2 | Applied | KA-R-000008, KA-R-000010, KA-R-000011 | KA-N-000096；KA-N-000097 | Step 3.6.3 |
| 0 | KA-N-000099 | 03.1.06 | 运动规划（Motion Planning） | Published | P2 | Core | KA-R-000003, KA-R-000010, KA-R-000011 | KA-N-000094；KA-N-000019 | Step 3.6.3 |
| 0 | KA-N-000100 | 03.1.07 | 机器人控制（Robot Control） | Published | P2 | Core | KA-R-000003, KA-R-000010, KA-R-000011 | KA-N-000094；KA-N-000019 | Step 3.6.3 |
| 0 | KA-N-000101 | 03.1.08 | 操作与灵巧交互（Manipulation & Dexterous Interaction） | Published | P2 | Applied | KA-R-000010, KA-R-000011, KA-R-000014 | KA-N-000099；KA-N-000100 | Step 3.6.3 |
| 0 | KA-N-000102 | 03.1.09 | 具身智能（Embodied AI） | Published | P1 | Core | KA-R-000010, KA-R-000011, KA-R-000013 | KA-N-000096；KA-N-000100；KA-N-000103 | Step 3.6.3 |
| 0 | KA-N-000104 | 03.1.11 | 机器人基础模型（Robot Foundation Models） | Published | P2 | Specialized | KA-R-000010, KA-R-000011, KA-R-000014 | KA-N-000103；KA-N-000105 | Step 3.6.3 |
| 0 | KA-N-000105 | 03.1.12 | 机器人学习（Robot Learning） | Published | P2 | Core | KA-R-000003, KA-R-000004, KA-R-000011 | KA-N-000012；KA-N-000013；KA-N-000103 | Step 3.6.3 |
| 0 | KA-N-000106 | 03.1.13 | 示教学习与遥操作（Learning from Demonstration & Teleoperation） | Published | P2 | Applied | KA-R-000010, KA-R-000011, KA-R-000014 | KA-N-000105；KA-N-000101 | Step 3.6.3 |
| 0 | KA-N-000107 | 03.1.14 | 仿真与 Sim-to-Real（Simulation & Sim-to-Real） | Published | P2 | Applied | KA-R-000008, KA-R-000010, KA-R-000011 | KA-N-000105；KA-N-000103 | Step 3.6.3 |
| 0 | KA-N-000108 | 03.1.15 | 机器人世界模型（World Models for Robotics） | Published | P3 | Awareness | KA-R-000010, KA-R-000011, KA-R-000050 | KA-N-000054；KA-N-000102 | Step 3.6.3 |
| 0 | KA-N-000109 | 03.1.16 | 机器人中间件与部署（Robotics Middleware & Deployment） | Published | P3 | Applied | KA-R-000006, KA-R-000062, KA-R-000068 | KA-N-000033；KA-N-000102 | Step 3.6.3 |
| 0 | KA-N-000110 | 03.1.17 | 实时机器人系统（Real-time Robotics Systems） | Published | P2 | Applied | KA-R-000005, KA-R-000062, KA-R-000068 | KA-N-000033；KA-N-000100 | Step 3.6.3 |
| 0 | KA-N-000111 | 03.1.18 | 机器人安全与验证（Robot Safety & Verification） | Published | P2 | Applied | KA-R-000056, KA-R-000057, KA-R-000062 | KA-N-000039；KA-N-000100 | Step 3.6.3 |
| 0 | KA-N-000112 | 03.1.19 | 自动驾驶系统（Autonomous Driving Systems） | Published | P2 | Core | KA-R-000010, KA-R-000011, KA-R-000013 | KA-N-000097；KA-N-000099；KA-N-000100；KA-N-000050 | Step 3.6.3 |
| 0 | KA-N-000113 | 03.1.20 | 自动驾驶基础设施（Autonomous Driving Infrastructure） | Published | P2 | Applied | KA-R-000043, KA-R-000056, KA-R-000062 | KA-N-000112；KA-N-000021；KA-N-000085 | Step 3.6.3 |
| 0 | KA-N-000114 | 03.1.21 | 具身智能评测（Embodied AI Evaluation） | Published | P2 | Applied | KA-R-000054, KA-R-000055, KA-R-000061 | KA-N-000037；KA-N-000103 | Step 3.6.3 |

### 03.2 工业 AI 应用

| 顺序 | Canonical ID | Code | Module | Status | Priority | Depth | 资源 | Dependencies | 完成批次 |
|---|---|---|---|---|---|---|---:|---|---|
| 0 | KA-N-000117 | 03.2.03 | 工业计算机视觉（Industrial Computer Vision） | Published | P2 | Applied | KA-R-000012 | KA-N-000013 | — |
| 0 | KA-N-000115 | 03.2.01 | 工业 AI 基础（Industrial AI Fundamentals） | Published | P2 | Awareness | KA-R-000012, KA-R-000057, KA-R-000067 | KA-N-000012；KA-N-000014 | Step 3.6.3 |
| 0 | KA-N-000116 | 03.2.02 | 工业数据与时序 AI（Industrial Data & Time-series AI） | Published | P2 | Applied | KA-R-000043, KA-R-000062, KA-R-000067 | KA-N-000014；KA-N-000018 | Step 3.6.3 |
| 0 | KA-N-000118 | 03.2.04 | 预测性维护与故障诊断（Predictive Maintenance & Fault Diagnosis） | Published | P2 | Applied | KA-R-000012, KA-R-000062, KA-R-000067 | KA-N-000116；KA-N-000119 | Step 3.6.3 |
| 0 | KA-N-000119 | 03.2.05 | 工业异常检测（Industrial Anomaly Detection） | Published | P2 | Applied | KA-R-000012, KA-R-000014, KA-R-000057 | KA-N-000013；KA-N-000117 | Step 3.6.3 |
| 0 | KA-N-000120 | 03.2.06 | 工艺与生产优化（Process & Production Optimization） | Published | P3 | Applied | KA-R-000003, KA-R-000043, KA-R-000067 | KA-N-000116；KA-N-000010 | Step 3.6.3 |
| 0 | KA-N-000121 | 03.2.07 | 基于 AI 的智能控制（AI-based Intelligent Control） | Published | P3 | Awareness | KA-R-000003, KA-R-000011, KA-R-000062 | KA-N-000019；KA-N-000116 | Step 3.6.3 |
| 0 | KA-N-000122 | 03.2.08 | 工业生成式 AI 与知识系统（Industrial Generative AI & Knowledge Systems） | Published | P3 | Awareness | KA-R-000002, KA-R-000006, KA-R-000063 | KA-N-000030；KA-N-000031 | Step 3.6.3 |
| 0 | KA-N-000123 | 03.2.09 | 工业 AI Agent（Industrial AI Agents） | Published | P3 | Awareness | KA-R-000006, KA-R-000013, KA-R-000020 | KA-N-000026；KA-N-000027；KA-N-000122 | Step 3.6.3 |
| 0 | KA-N-000124 | 03.2.10 | 工业边缘 AI（Industrial Edge AI） | Published | P2 | Applied | KA-R-000005, KA-R-000012, KA-R-000062 | KA-N-000069；KA-N-000086；KA-N-000117 | Step 3.6.3 |
| 0 | KA-N-000125 | 03.2.11 | 工业 AI 集成（Industrial AI Integration） | Published | P3 | Applied | KA-R-000006, KA-R-000062, KA-R-000068 | KA-N-000021；KA-N-000040；KA-N-000124 | Step 3.6.3 |
| 0 | KA-N-000126 | 03.2.12 | 工业 AI 评测与生命周期（Industrial AI Evaluation & Lifecycle） | Published | P2 | Applied | KA-R-000054, KA-R-000055, KA-R-000057 | KA-N-000037；KA-N-000038；KA-N-000116 | Step 3.6.3 |


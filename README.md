# AI Engineering Knowledge Atlas

> **面向 AI 工程产业的结构化知识地图：7 大技术赛道、118 个核心知识模块、3 个专题深化，提供在线交互检索版与离线单文件 Standalone HTML，开箱即读。**

👉 **[🌐 在线阅读交互版 Knowledge Atlas（GitHub Pages）](https://huberttechlab.github.io/AI-Engineering-Knowledge-Atlas/)** · **[📦 离线单文件版下载](dist/AI-Engineering-Knowledge-Atlas.html)**

---

## 🧭 这个仓库解决什么问题？

AI 工程领域的知识更新极快，传统学习资料往往停留在两个极端：要么是线性死板的“教材目录”，要么是缺乏边界与前置关系的零散文章清单。

**AI Engineering Knowledge Atlas** 用一套稳定、可追溯的知识图谱来组织 AI 工程核心认知——它**不是**强制按顺序打卡的课程大纲，而是一张供学习者与工程师随时定位盲区、梳理前置依赖、对照技术边界的**长期知识地图**：

- **🗺️ 7 个 Track × 118 个 Module × 3 个 Topic**：覆盖从共同工程底座到应用与 Agent、多模态、大模型算法与后训练、训练推理 Infra、具身智能及工业 AI 的完整版图。
- **🔗 重关系，不硬塞概念**：节点间显式区分“先修依赖、组成包含、技术演进”，工具、框架与论文作为精选外部资源挂载在知识节点上，不让流行框架替代底层原理。
- **📦 自包含离线阅读**：除了在 GitHub 直接浏览 Markdown，仓库内置了构建好的 **Standalone HTML**，内置全文搜索与 Mermaid 流程图，下载即可在浏览器离线查阅。

---

## 📖 三种阅读方式

### 方式一：直接在线阅读交互版（最推荐）

点击打开 **[🌐 AI Engineering Knowledge Atlas 在线交互版](https://huberttechlab.github.io/AI-Engineering-Knowledge-Atlas/)**（由 [`.github/workflows/pages.yml`](.github/workflows/pages.yml) 自动将 `dist/` 单文件版本发布至 GitHub Pages）：
- 完整收录 **121 篇**已发布内容（118 个 Module + 3 个 Topic）
- 自带左侧赛道知识树、全局即时搜索与内嵌 SVG 架构图，无需翻找文件编号

### 方式二：下载离线单文件版

直接获取仓库中的 [`dist/AI-Engineering-Knowledge-Atlas.html`](dist/AI-Engineering-Knowledge-Atlas.html)（约 3 MB 单文件 **Standalone HTML**，不依赖外部网络或 CDN），双击用浏览器即可离线使用。

### 方式三：在 GitHub 按 Track 直接浏览

| Track | 赛道名称 | 模块数 | 覆盖范围 |
| :---: | :--- | :---: | :--- |
| **`00`** | [跨领域共同技术底座](tracks/00-cross-domain-foundations/README.md) | 15 | 数学基础、编程、系统与网络、数据工程、软件工程、可观测性与研究方法 |
| **`01.1`** | [AI 应用与 Agent 系统工程](tracks/01-1-ai-applications-agent-systems/README.md) | 19 | Prompt、RAG、上下文工程、Agent 架构与编排、工具协议、沙箱安全、评测与产品交付 |
| **`01.2`** | [多模态与生成式模型](tracks/01-2-multimodal-generative-models/README.md) | 16 | 视觉、音频、视频、跨模态理解、扩散与生成式模型及多模态部署 |
| **`02.1`** | [大模型算法与后训练](tracks/02-1-llm-algorithms-post-training/README.md) | 16 | 模型架构、预训练、SFT/RLHF/DPO/RLVR 后训练、长思维链推理、对齐与评测 |
| **`02.2`** | [AI 训练与推理系统 / Infra](tracks/02-2-ai-training-inference-infrastructure/README.md) | 19 | GPU 与 CUDA、算子优化、并行与分布式训练、推理引擎、KV 调度、Serving 与集群平台 |
| **`03.1`** | [具身智能、机器人与自动驾驶](tracks/03-1-embodied-ai-robotics-autonomous-driving/README.md) | 21 | 感知、定位建图、规划控制、VLA 与世界模型、Sim2Real 及自动驾驶系统栈 |
| **`03.2`** | [工业 AI 应用](tracks/03-2-industrial-ai-applications/README.md) | 12 | 工业视觉质检、时序分析、异常检测、预测性维护与边缘端侧部署 |

<details>
<summary><strong>📑 展开全库 118 个 Module 直达目录（免翻左侧编号，点击中文标题直接阅读）</strong></summary>

#### [00 — 跨领域共同技术底座（Cross-domain Foundations）](tracks/00-cross-domain-foundations/README.md)

- `00.01` [数学与统计（Mathematics & Statistics）](tracks/00-cross-domain-foundations/modules/KA-N-000009.md)（`KA-N-000009`）
- `00.02` [优化（Optimization）](tracks/00-cross-domain-foundations/modules/KA-N-000010.md)（`KA-N-000010`）
- `00.03` [编程与计算机科学（Programming & Computer Science）](tracks/00-cross-domain-foundations/modules/KA-N-000011.md)（`KA-N-000011`）
- `00.04` [机器学习基础（Machine Learning Fundamentals）](tracks/00-cross-domain-foundations/modules/KA-N-000012.md)（`KA-N-000012`）
- `00.05` [深度学习基础（Deep Learning Fundamentals）](tracks/00-cross-domain-foundations/modules/KA-N-000013.md)（`KA-N-000013`）
- `00.06` [数据工程基础（Data Engineering Fundamentals）](tracks/00-cross-domain-foundations/modules/KA-N-000014.md)（`KA-N-000014`）
- `00.07` [软件工程（Software Engineering）](tracks/00-cross-domain-foundations/modules/KA-N-000015.md)（`KA-N-000015`）
- `00.08` [系统与计算（Systems & Computing）](tracks/00-cross-domain-foundations/modules/KA-N-000016.md)（`KA-N-000016`）
- `00.09` [研究与技术实践（Research & Technical Practice）](tracks/00-cross-domain-foundations/modules/KA-N-000017.md)（`KA-N-000017`）
- `00.10` [信号处理（Signal Processing）](tracks/00-cross-domain-foundations/modules/KA-N-000018.md)（`KA-N-000018`）
- `00.11` [控制理论与动态系统（Control Theory & Dynamical Systems）](tracks/00-cross-domain-foundations/modules/KA-N-000019.md)（`KA-N-000019`）
- `00.12` [数据库与数据系统（Databases & Data Systems）](tracks/00-cross-domain-foundations/modules/KA-N-000020.md)（`KA-N-000020`）
- `00.13` [计算机网络与云计算（Computer Networks & Cloud Computing）](tracks/00-cross-domain-foundations/modules/KA-N-000021.md)（`KA-N-000021`）
- `00.14` [网络安全与隐私（Cybersecurity & Privacy）](tracks/00-cross-domain-foundations/modules/KA-N-000022.md)（`KA-N-000022`）
- `00.15` [数值计算（Numerical Computing）](tracks/00-cross-domain-foundations/modules/KA-N-000023.md)（`KA-N-000023`）

#### [01.1 — AI 应用与 Agent 系统工程（AI Applications & Agent Systems Engineering）](tracks/01-1-ai-applications-agent-systems/README.md)

- `01.1.01` [LLM 基础与应用（LLM Fundamentals & Application）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000024.md)（`KA-N-000024`）
- `01.1.02` [提示工程（Prompt Engineering）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000025.md)（`KA-N-000025`）
- `01.1.03` [Agent 架构（Agent Architecture）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000026.md)（`KA-N-000026`）
- `01.1.04` [工具使用与函数调用（Tool Use & Function Calling）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000027.md)（`KA-N-000027`）
- `01.1.05` [Agent 工作流与编排（Agent Workflow & Orchestration）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000028.md)（`KA-N-000028`）
- `01.1.06` [多 Agent 系统（Multi-Agent Systems）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000029.md)（`KA-N-000029`）
- `01.1.07` [RAG 与知识系统（RAG & Knowledge Systems）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000030.md)（`KA-N-000030`）
- `01.1.08` [上下文工程（Context Engineering）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000031.md)（`KA-N-000031`）
- `01.1.09` [Agent 记忆系统（Agent Memory Systems）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000032.md)（`KA-N-000032`）
- `01.1.10` [Agent 运行时与执行（Agent Runtime & Execution）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000033.md)（`KA-N-000033`）
- `01.1.11` [Agent 协议与互操作（Agent Protocols & Interoperability）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000034.md)（`KA-N-000034`）
- `01.1.12` [长时运行与有状态 Agent（Long-running & Stateful Agents）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000035.md)（`KA-N-000035`）
- `01.1.13` [人机交互与协同（Human-Agent Interaction）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000036.md)（`KA-N-000036`）
- `01.1.14` [AI 应用评测（AI Application Evaluation）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000037.md)（`KA-N-000037`）
- `01.1.15` [Agent 可观测性与可靠性（Agent Observability & Reliability）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000038.md)（`KA-N-000038`）
- `01.1.16` [AI 安全与防护（AI Safety & Security）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000039.md)（`KA-N-000039`）
- `01.1.17` [AI 应用后端（AI Application Backend）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000040.md)（`KA-N-000040`）
- `01.1.18` [AI 应用部署（AI Application Deployment）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000041.md)（`KA-N-000041`）
- `01.1.19` [AI 产品工程（AI Product Engineering）](tracks/01-1-ai-applications-agent-systems/modules/KA-N-000042.md)（`KA-N-000042`）

#### [01.2 — 多模态与生成式模型（Multimodal AI & Generative Models）](tracks/01-2-multimodal-generative-models/README.md)

- `01.2.01` [生成式 AI 基础（Generative AI Fundamentals）](tracks/01-2-multimodal-generative-models/modules/KA-N-000043.md)（`KA-N-000043`）
- `01.2.02` [Transformer 与基础模型（Transformer & Foundation Models）](tracks/01-2-multimodal-generative-models/modules/KA-N-000044.md)（`KA-N-000044`）
- `01.2.03` [文本生成（Text Generation）](tracks/01-2-multimodal-generative-models/modules/KA-N-000045.md)（`KA-N-000045`）
- `01.2.04` [图像生成（Image Generation）](tracks/01-2-multimodal-generative-models/modules/KA-N-000046.md)（`KA-N-000046`）
- `01.2.05` [视频生成（Video Generation）](tracks/01-2-multimodal-generative-models/modules/KA-N-000047.md)（`KA-N-000047`）
- `01.2.06` [音频与语音生成（Audio & Speech Generation）](tracks/01-2-multimodal-generative-models/modules/KA-N-000048.md)（`KA-N-000048`）
- `01.2.07` [多模态理解（Multimodal Understanding）](tracks/01-2-multimodal-generative-models/modules/KA-N-000049.md)（`KA-N-000049`）
- `01.2.08` [视觉语言模型（Vision-Language Models）](tracks/01-2-multimodal-generative-models/modules/KA-N-000050.md)（`KA-N-000050`）
- `01.2.09` [多模态表示与融合（Multimodal Representation & Fusion）](tracks/01-2-multimodal-generative-models/modules/KA-N-000051.md)（`KA-N-000051`）
- `01.2.10` [生成模型适配（Generative Model Adaptation）](tracks/01-2-multimodal-generative-models/modules/KA-N-000052.md)（`KA-N-000052`）
- `01.2.11` [3D 与空间生成（3D & Spatial Generation）](tracks/01-2-multimodal-generative-models/modules/KA-N-000053.md)（`KA-N-000053`）
- `01.2.12` [世界模型（World Models）](tracks/01-2-multimodal-generative-models/modules/KA-N-000054.md)（`KA-N-000054`）
- `01.2.13` [实时多模态系统（Real-time Multimodal Systems）](tracks/01-2-multimodal-generative-models/modules/KA-N-000055.md)（`KA-N-000055`）
- `01.2.14` [数字人与虚拟角色（Digital Humans & Avatars）](tracks/01-2-multimodal-generative-models/modules/KA-N-000056.md)（`KA-N-000056`）
- `01.2.15` [生成模型评测（Generative Model Evaluation）](tracks/01-2-multimodal-generative-models/modules/KA-N-000057.md)（`KA-N-000057`）
- `01.2.16` [生成模型部署（Generative Model Deployment）](tracks/01-2-multimodal-generative-models/modules/KA-N-000058.md)（`KA-N-000058`）

#### [02.1 — 大模型算法与后训练（LLM Algorithms & Post-training）](tracks/02-1-llm-algorithms-post-training/README.md)

- `02.1.01` [大模型架构研究（LLM Architecture Research）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000059.md)（`KA-N-000059`）
- `02.1.02` [分词与词表（Tokenization & Vocabulary）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000060.md)（`KA-N-000060`）
- `02.1.03` [预训练（Pre-training）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000061.md)（`KA-N-000061`）
- `02.1.04` [训练数据工程（Training Data Engineering）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000062.md)（`KA-N-000062`）
- `02.1.05` [合成数据与自我改进（Synthetic Data & Self-improvement）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000063.md)（`KA-N-000063`）
- `02.1.06` [监督微调（Supervised Fine-tuning）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000064.md)（`KA-N-000064`）
- `02.1.07` [偏好优化（Preference Optimization）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000065.md)（`KA-N-000065`）
- `02.1.08` [大模型强化学习（Reinforcement Learning for LLMs）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000066.md)（`KA-N-000066`）
- `02.1.09` [推理与测试时扩展（Reasoning & Test-time Scaling）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000067.md)（`KA-N-000067`）
- `02.1.10` [对齐与安全训练（Alignment & Safety Training）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000068.md)（`KA-N-000068`）
- `02.1.11` [模型适配与压缩（Model Adaptation & Compression）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000069.md)（`KA-N-000069`）
- `02.1.12` [持续学习（Continual Learning）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000070.md)（`KA-N-000070`）
- `02.1.13` [多模态模型训练（Multimodal Model Training）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000071.md)（`KA-N-000071`）
- `02.1.14` [模型评估与基准（Model Evaluation & Benchmarking）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000072.md)（`KA-N-000072`）
- `02.1.15` [可解释性与机制分析（Interpretability & Mechanistic Analysis）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000073.md)（`KA-N-000073`）
- `02.1.16` [模型扩展与算力分配（Model Scaling & Compute Allocation）](tracks/02-1-llm-algorithms-post-training/modules/KA-N-000074.md)（`KA-N-000074`）

#### [02.2 — AI 训练与推理系统 / Infra（AI Training & Inference Infrastructure）](tracks/02-2-ai-training-inference-infrastructure/README.md)

- `02.2.01` [AI 硬件与加速器（AI Hardware & Accelerators）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000075.md)（`KA-N-000075`）
- `02.2.02` [GPU 编程（GPU Programming）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000076.md)（`KA-N-000076`）
- `02.2.03` [算子工程（Kernel Engineering）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000077.md)（`KA-N-000077`）
- `02.2.04` [AI 编译器与图优化（AI Compiler & Graph Optimization）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000078.md)（`KA-N-000078`）
- `02.2.05` [并行计算（Parallel Computing）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000079.md)（`KA-N-000079`）
- `02.2.06` [分布式训练系统（Distributed Training Systems）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000080.md)（`KA-N-000080`）
- `02.2.07` [高速互联与网络（High-speed Interconnect & Networking）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000081.md)（`KA-N-000081`）
- `02.2.08` [分布式系统工程（Distributed Systems Engineering）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000082.md)（`KA-N-000082`）
- `02.2.09` [训练框架与运行时（Training Frameworks & Runtime）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000083.md)（`KA-N-000083`）
- `02.2.10` [训练性能优化（Training Performance Optimization）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000084.md)（`KA-N-000084`）
- `02.2.11` [AI 存储与数据系统（AI Storage & Data Systems）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000085.md)（`KA-N-000085`）
- `02.2.12` [推理架构（Inference Architecture）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000086.md)（`KA-N-000086`）
- `02.2.13` [大模型推理优化（LLM Inference Optimization）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000087.md)（`KA-N-000087`）
- `02.2.14` [推理服务与调度（Inference Serving & Scheduling）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000088.md)（`KA-N-000088`）
- `02.2.15` [推理解耦（Inference Disaggregation）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000089.md)（`KA-N-000089`）
- `02.2.16` [AI 基础设施可观测性（AI Infrastructure Observability）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000090.md)（`KA-N-000090`）
- `02.2.17` [基础设施可靠性与安全（AI Infrastructure Reliability & Security）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000091.md)（`KA-N-000091`）
- `02.2.18` [AI 平台与云工程（AI Platform & Cloud Engineering）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000092.md)（`KA-N-000092`）
- `02.2.19` [资源管理与成本优化（AI Resource Management & Cost Optimization）](tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000093.md)（`KA-N-000093`）

#### [03.1 — 具身智能、机器人与自动驾驶（Embodied AI, Robotics & Autonomous Driving）](tracks/03-1-embodied-ai-robotics-autonomous-driving/README.md)

- `03.1.01` [机器人学基础（Robotics Fundamentals）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000094.md)（`KA-N-000094`）
- `03.1.02` [机器人硬件与系统（Robot Hardware & Systems）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000095.md)（`KA-N-000095`）
- `03.1.03` [机器人感知（Robot Perception）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000096.md)（`KA-N-000096`）
- `03.1.04` [传感器融合（Sensor Fusion）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000097.md)（`KA-N-000097`）
- `03.1.05` [定位与建图（Localization & Mapping）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000098.md)（`KA-N-000098`）
- `03.1.06` [运动规划（Motion Planning）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000099.md)（`KA-N-000099`）
- `03.1.07` [机器人控制（Robot Control）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000100.md)（`KA-N-000100`）
- `03.1.08` [操作与灵巧交互（Manipulation & Dexterous Interaction）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000101.md)（`KA-N-000101`）
- `03.1.09` [具身智能（Embodied AI）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000102.md)（`KA-N-000102`）
- `03.1.10` [视觉语言动作模型（Vision-Language-Action Models）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000103.md)（`KA-N-000103`）
- `03.1.11` [机器人基础模型（Robot Foundation Models）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000104.md)（`KA-N-000104`）
- `03.1.12` [机器人学习（Robot Learning）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000105.md)（`KA-N-000105`）
- `03.1.13` [示教学习与遥操作（Learning from Demonstration & Teleoperation）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000106.md)（`KA-N-000106`）
- `03.1.14` [仿真与 Sim-to-Real（Simulation & Sim-to-Real）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000107.md)（`KA-N-000107`）
- `03.1.15` [机器人世界模型（World Models for Robotics）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000108.md)（`KA-N-000108`）
- `03.1.16` [机器人中间件与部署（Robotics Middleware & Deployment）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000109.md)（`KA-N-000109`）
- `03.1.17` [实时机器人系统（Real-time Robotics Systems）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000110.md)（`KA-N-000110`）
- `03.1.18` [机器人安全与验证（Robot Safety & Verification）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000111.md)（`KA-N-000111`）
- `03.1.19` [自动驾驶系统（Autonomous Driving Systems）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000112.md)（`KA-N-000112`）
- `03.1.20` [自动驾驶基础设施（Autonomous Driving Infrastructure）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000113.md)（`KA-N-000113`）
- `03.1.21` [具身智能评测（Embodied AI Evaluation）](tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000114.md)（`KA-N-000114`）

#### [03.2 — 工业 AI 应用（Industrial AI Applications）](tracks/03-2-industrial-ai-applications/README.md)

- `03.2.01` [工业 AI 基础（Industrial AI Fundamentals）](tracks/03-2-industrial-ai-applications/modules/KA-N-000115.md)（`KA-N-000115`）
- `03.2.02` [工业数据与时序 AI（Industrial Data & Time-series AI）](tracks/03-2-industrial-ai-applications/modules/KA-N-000116.md)（`KA-N-000116`）
- `03.2.03` [工业计算机视觉（Industrial Computer Vision）](tracks/03-2-industrial-ai-applications/modules/KA-N-000117.md)（`KA-N-000117`）
- `03.2.04` [预测性维护与故障诊断（Predictive Maintenance & Fault Diagnosis）](tracks/03-2-industrial-ai-applications/modules/KA-N-000118.md)（`KA-N-000118`）
- `03.2.05` [工业异常检测（Industrial Anomaly Detection）](tracks/03-2-industrial-ai-applications/modules/KA-N-000119.md)（`KA-N-000119`）
- `03.2.06` [工艺与生产优化（Process & Production Optimization）](tracks/03-2-industrial-ai-applications/modules/KA-N-000120.md)（`KA-N-000120`）
- `03.2.07` [基于 AI 的智能控制（AI-based Intelligent Control）](tracks/03-2-industrial-ai-applications/modules/KA-N-000121.md)（`KA-N-000121`）
- `03.2.08` [工业生成式 AI 与知识系统（Industrial Generative AI & Knowledge Systems）](tracks/03-2-industrial-ai-applications/modules/KA-N-000122.md)（`KA-N-000122`）
- `03.2.09` [工业 AI Agent（Industrial AI Agents）](tracks/03-2-industrial-ai-applications/modules/KA-N-000123.md)（`KA-N-000123`）
- `03.2.10` [工业边缘 AI（Industrial Edge AI）](tracks/03-2-industrial-ai-applications/modules/KA-N-000124.md)（`KA-N-000124`）
- `03.2.11` [工业 AI 集成（Industrial AI Integration）](tracks/03-2-industrial-ai-applications/modules/KA-N-000125.md)（`KA-N-000125`）
- `03.2.12` [工业 AI 评测与生命周期（Industrial AI Evaluation & Lifecycle）](tracks/03-2-industrial-ai-applications/modules/KA-N-000126.md)（`KA-N-000126`）

</details>

**已独立成篇的 3 个深入专题（Topics）**：
- [Agent 循环与终止条件](topics/KA-N-000026/KA-N-000127.md)（归属 `01.1.03 Agent 架构`）
- [文档切分与索引策略](topics/KA-N-000030/KA-N-000128.md)（归属 `01.1.07 RAG 与知识系统`）
- [CUDA 执行模型与内存层次](topics/KA-N-000076/KA-N-000129.md)（归属 `02.2 GPU 编程`）

> 💡 **为什么文件名是 `KA-N-xxxxxx.md`？**  
> 本地图为每个知识节点分配了永久唯一的 **Canonical ID**（例如 `KA-N-000030`）。这样即便未来显示编号或目录微调，外部项目、面试题库与个人笔记对节点的引用也永远不会失效。详细约定见 [docs/taxonomy-and-canonical-id.md](docs/taxonomy-and-canonical-id.md)。

---

## 🗂️ 仓库目录一览

```text
ai-engineering-knowledge-atlas/
├── dist/              开箱即用的离线版 Standalone HTML 及其校验清单
├── tracks/            7 个 Track 的导航索引与 118 篇 Module 正文
├── topics/            3 篇专题深化文档（按父 Module ID 分目录）
├── registry/          图谱唯一的权威 YAML 数据（节点、关系、资源、变更事件）
├── schemas/           JSON Schema 数据契约
├── build/             五层校验器（V1–V6）、离线 HTML 构建脚本与测试套件
├── governance/        内容生命周期、质量门槛与变更验证协议
├── docs/              架构说明、仓库导览、搭建与维护指南
└── templates/         新增 Module / Topic / Resource 模板
```

更细的目录职责与系统数据流可参阅 [docs/repository-guide.md](docs/repository-guide.md) 与 [docs/architecture-overview.md](docs/architecture-overview.md)。

---

## 🛠️ 本地校验与重新构建（面向贡献者）

如果你希望修改 Markdown/YAML 源内容并重新生成 `dist/` 中的 Standalone HTML，要求 **Python 3.11+**，依赖锁定在 [`requirements.txt`](requirements.txt) 中：

```powershell
# 1. 创建环境并安装依赖
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 2. 运行校验与全量测试（支持 development / validation / production 三种模式）
.\.venv\Scripts\python.exe build\scripts\validate.py --mode production
.\.venv\Scripts\python.exe -m pytest build/tests -q
.\.venv\Scripts\python.exe build\scripts\check_repo_hygiene.py --include-untracked

# 3. 本地重建可复现的 Standalone HTML（固定构建时间保证产物一致）
.\.venv\Scripts\python.exe build\scripts\build.py --mode production `
    --build-date 2026-12-17T00:00:00Z `
    --out dist\repro\AI-Engineering-Knowledge-Atlas.html
```

Linux / macOS 请将 `.\.venv\Scripts\python.exe` 替换为 `.venv/bin/python`。更多环境排障、构建策略与变更记录，请参阅 [docs/setup-and-build.md](docs/setup-and-build.md)、[docs/html-artifact-policy.md](docs/html-artifact-policy.md) 与 [CHANGELOG.md](CHANGELOG.md)。

---

## 📜 授权与使用边界（Split Licensing）

本仓库采用 **Split Licensing（代码与内容分离授权）**，并非全仓库统一开源协议：

| 资产范围 | 授权方式 | 说明文档 |
| :--- | :--- | :--- |
| **工程工具链代码**（构建脚本、校验器、测试与 CI 配置，共 36 个精确列出文件） | **Apache License 2.0** | [CODE-LICENSE-MAP.md](CODE-LICENSE-MAP.md) · [LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt) |
| **知识地图正文、分类体系、Registry 数据与治理文档** | **All Rights Reserved** | [CONTENT-RIGHTS.md](CONTENT-RIGHTS.md) |
| **Standalone HTML** | **混合授权** | 原创知识内容保留权利（All Rights Reserved）；对应工程脚本部分按文件清单适用 Apache-2.0 |
| **第三方引用材料与依赖** | 原权利人及原许可 | [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) |

`Copyright (c) 2026 AI Engineering Knowledge Atlas. All rights reserved.`

> 完整授权条款见 [LICENSE](LICENSE)，授权决策背景见 [docs/license-decision.md](docs/license-decision.md)。你可以自由阅读学习本知识地图，但未经许可请勿批量搬运、再分发或用于商业汇编。

---

## 🤝 参与贡献与反馈

- **发现内容勘误或提出补充建议**：欢迎通过 Issue 反馈，贡献前请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [docs/maintenance-and-contribution.md](docs/maintenance-and-contribution.md)。
- **内容生命周期与审校规则**：见 [docs/content-lifecycle-and-review.md](docs/content-lifecycle-and-review.md)。
- **社区行为规范与安全披露**：社区准则见 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)；若发现安全漏洞，请按 [SECURITY.md](SECURITY.md) 私下联系维护者，勿在公开 Issue 披露细节。
- **AI Agent 协作规范**：使用自动化工具修改本仓库前，请遵循 [AGENTS.md](AGENTS.md) 及变更验证协议 [governance/repository-change-verification-protocol.md](governance/repository-change-verification-protocol.md)。

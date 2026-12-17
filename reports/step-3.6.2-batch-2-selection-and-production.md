# Step 3.6.2 Batch 2 — Selection & Production Report

日期：2026-12-16  
模式：本地 Agent 自主生产；所有内容仍为 Draft / Not Reviewed / 0.1.0。

## 1. 选择结果与理由

| Backlog 顺序 | Canonical ID | Module | Depth | 内容路径 | 字符数 | 选择理由 |
|---:|---|---|---|---|---:|---|
| 7 | KA-N-000043 | 生成式 AI 基础（Generative AI Fundamentals） | Core | `tracks/01-2-multimodal-generative-models/modules/KA-N-000043.md` | 7288 | 生成式 AI 基础承接已建 Transformer(044)，是文本生成(045)及后续图像/语音生成的共享底座。 |
| 8 | KA-N-000045 | 文本生成（Text Generation） | Core | `tracks/01-2-multimodal-generative-models/modules/KA-N-000045.md` | 7045 | 文本生成把基础模型机制连接到 Prompt、解码参数与评测，是应用工程师最常直接调节的系统层。 |
| 9 | KA-N-000025 | 提示工程（Prompt Engineering） | Applied | `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000025.md` | 6704 | 提示工程是应用层最基础且高频的能力，向上连接 Agent 编排，向下依赖模型行为与上下文窗口特性。 |
| 10 | KA-N-000037 | AI 应用评测（AI Application Evaluation） | Core | `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000037.md` | 6524 | 评测是应用从 Demo 走向可运营系统的必要环节，且与安全、可观测性直接共享测试集与指标方法。 |
| 11 | KA-N-000039 | AI 安全与防护（AI Safety & Security） | Core | `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000039.md` | 6661 | 安全与防护是 LLM 应用进入生产的前置条件，与工具调用、RAG 和 Agent 编排共享风险面。 |
| 12 | KA-N-000028 | Agent 工作流与编排（Agent Workflow & Orchestration） | Applied | `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000028.md` | 6424 | Agent 工作流与编排承接工具调用(027)和 ReAct(013)，把单次调用组织为可恢复、可观测的多步系统。 |

## 2. 顺序与边界说明

按 Step 3.6.1 Backlog 顺序 7–12 执行。六篇全部为 P0 且是 01.1/01.2 的共性基础，能在已建 024/027/031/044 之上形成“生成基础 → 提示与编排 → 评测与安全”的闭环；未额外调整顺序。

所有正文遵循 Module Template V1.0 的 10 节结构，包含行内 `[KA-R-xxxxxx]` 引用、§7 资源表与证据对照；未修改既有 Published 正文、Taxonomy、Schema 或发布边界。

## 3. Resources 与 Resource Links 增量

- 新增 Resources：14 条（KA-R-000048, KA-R-000049, KA-R-000050, KA-R-000051, KA-R-000052, KA-R-000053, KA-R-000054, KA-R-000055, KA-R-000056, KA-R-000057, KA-R-000058, KA-R-000059, KA-R-000060, KA-R-000061）。
- 新增 Resource Links：40 条（KA-RL-000069, KA-RL-000070, KA-RL-000071, KA-RL-000072, KA-RL-000073, KA-RL-000074, KA-RL-000075, KA-RL-000076, KA-RL-000077, KA-RL-000078, KA-RL-000079, KA-RL-000080, KA-RL-000081, KA-RL-000082, KA-RL-000083, KA-RL-000084, KA-RL-000085, KA-RL-000086, KA-RL-000087, KA-RL-000088, KA-RL-000089, KA-RL-000090, KA-RL-000091, KA-RL-000092, KA-RL-000093, KA-RL-000094, KA-RL-000095, KA-RL-000096, KA-RL-000097, KA-RL-000098, KA-RL-000099, KA-RL-000100, KA-RL-000101, KA-RL-000102, KA-RL-000103, KA-RL-000104, KA-RL-000105, KA-RL-000106, KA-RL-000107, KA-RL-000108）。
- 资源复用遵循“先查重、再新增”：复用已有资源时不重复登记；所有新增 URL 在登记前执行可达性检查，检查通过后在 `last_verified_at` 记录日期。

| 新 Resource | 标题 | 类型/等级 | URL |
|---|---|---|---|
| KA-R-000048 | Generative Adversarial Nets | Research Paper / E1 | https://arxiv.org/abs/1406.2661 |
| KA-R-000049 | Auto-Encoding Variational Bayes | Research Paper / E1 | https://arxiv.org/abs/1312.6114 |
| KA-R-000050 | Denoising Diffusion Probabilistic Models | Research Paper / E1 | https://arxiv.org/abs/2006.11239 |
| KA-R-000051 | The Curious Case of Neural Text Degeneration | Research Paper / E1 | https://arxiv.org/abs/1904.09751 |
| KA-R-000052 | Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | Research Paper / E1 | https://arxiv.org/abs/2201.11903 |
| KA-R-000053 | Self-Consistency Improves Chain of Thought Reasoning in Language Models | Research Paper / E1 | https://arxiv.org/abs/2203.11171 |
| KA-R-000054 | Holistic Evaluation of Language Models | Research Paper / E1 | https://arxiv.org/abs/2211.09110 |
| KA-R-000055 | Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | Research Paper / E1 | https://arxiv.org/abs/2306.05685 |
| KA-R-000056 | OWASP Top 10 for LLM Applications | Documentation / E1 | https://genai.owasp.org/llm-top-10/ |
| KA-R-000057 | NIST AI Risk Management Framework (AI RMF 1.0) | Technical Report / E1 | https://www.nist.gov/itl/ai-risk-management-framework |
| KA-R-000058 | Universal and Transferable Adversarial Attacks on Aligned Language Models | Research Paper / E1 | https://arxiv.org/abs/2307.15043 |
| KA-R-000059 | DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines | Research Paper / E1 | https://arxiv.org/abs/2310.03714 |
| KA-R-000060 | RAGAS: Automated Evaluation of Retrieval Augmented Generation | Research Paper / E1 | https://arxiv.org/abs/2309.15217 |
| KA-R-000061 | Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models | Research Paper / E1 | https://arxiv.org/abs/2206.04615 |

## 4. 验证记录

- `pytest build/tests -q`：213 passed。
- `validate.py --mode development`：PASSED（ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1，Module 正文 19/118）。
- `validate.py --mode validation`：PASSED（ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1）。
- `validate.py --mode production`：PASSED（ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 14；全部 Draft 被排除，仅 7 个 Module 有内容）。
- `build.py --mode development`：PASSED（V6 ERROR 0；7 tracks，19/118 modules with content，128 search entries，460.2 KB，外部 `http(s)` 资源引用 0）。
- `build.py --mode production`（独立输出目录）：PASSED（V6 ERROR 0；7 tracks，7/118 modules with content，128 search entries；`data-content-status="Draft"` 出现 0 次；抽查新 Draft 正文短语未进入 Production）；无外部 `http(s)` 脚本/样式/图片依赖。

## 5. 后续

本批完成后按 Backlog 自动进入下一批；不触发发布审批，不创建 Release Record 或 Git Tag。

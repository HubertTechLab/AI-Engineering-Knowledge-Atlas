# AI Engineering Knowledge Atlas

> **面向 AI 工程产业的结构化知识地图：7 大技术赛道、118 个核心知识模块、3 个专题深化，提供单文件离线版 Standalone HTML，开箱检索阅读。**

---

## 🧭 这个仓库解决什么问题？

AI 工程领域的知识更新极快，传统学习资料往往停留在两个极端：要么是线性死板的“教材目录”，要么是缺乏边界与前置关系的零散文章清单。

**AI Engineering Knowledge Atlas** 用一套稳定、可追溯的知识图谱来组织 AI 工程核心认知——它**不是**强制按顺序打卡的课程大纲，而是一张供学习者与工程师随时定位盲区、梳理前置依赖、对照技术边界的**长期知识地图**：

- **🗺️ 7 个 Track × 118 个 Module × 3 个 Topic**：覆盖从共同工程底座到应用与 Agent、多模态、大模型算法与后训练、训练推理 Infra、具身智能及工业 AI 的完整版图。
- **🔗 重关系，不硬塞概念**：节点间显式区分“先修依赖、组成包含、技术演进”，工具、框架与论文作为精选外部资源挂载在知识节点上，不让流行框架替代底层原理。
- **📦 自包含离线阅读**：除了在 GitHub 直接浏览 Markdown，仓库内置了构建好的 **Standalone HTML**，内置全文搜索与 Mermaid 流程图，下载即可在浏览器离线查阅。

---

## 📖 两种阅读方式

### 方式一：下载离线单文件版（推荐阅读体验）

直接获取仓库中的 [`dist/AI-Engineering-Knowledge-Atlas.html`](dist/AI-Engineering-Knowledge-Atlas.html)（约 3 MB 单文件 HTML，不依赖外部网络或 CDN），双击用浏览器打开即可使用：
- 完整收录 **121 篇**已发布内容（118 个 Module + 3 个 Topic）
- 内置全局即时搜索与 7 大赛道树状导航
- 内嵌渲染全部流程与架构图

### 方式二：在 GitHub 按 Track 直接浏览

| Track | 赛道名称 | 模块数 | 覆盖范围 |
| :---: | :--- | :---: | :--- |
| **`00`** | [跨领域共同技术底座](tracks/00-cross-domain-foundations/README.md) | 15 | 数学基础、编程、系统与网络、数据工程、软件工程、可观测性与研究方法 |
| **`01.1`** | [AI 应用与 Agent 系统工程](tracks/01-1-ai-applications-agent-systems/README.md) | 19 | Prompt、RAG、上下文工程、Agent 架构与编排、工具协议、沙箱安全、评测与产品交付 |
| **`01.2`** | [多模态与生成式模型](tracks/01-2-multimodal-generative-models/README.md) | 16 | 视觉、音频、视频、跨模态理解、扩散与生成式模型及多模态部署 |
| **`02.1`** | [大模型算法与后训练](tracks/02-1-llm-algorithms-post-training/README.md) | 16 | 模型架构、预训练、SFT/RLHF/DPO/RLVR 后训练、长思维链推理、对齐与评测 |
| **`02.2`** | [AI 训练与推理系统 / Infra](tracks/02-2-ai-training-inference-infrastructure/README.md) | 19 | GPU 与 CUDA、算子优化、并行与分布式训练、推理引擎、KV 调度、Serving 与集群平台 |
| **`03.1`** | [具身智能、机器人与自动驾驶](tracks/03-1-embodied-ai-robotics-autonomous-driving/README.md) | 21 | 感知、定位建图、规划控制、VLA 与世界模型、Sim2Real 及自动驾驶系统栈 |
| **`03.2`** | [工业 AI 应用](tracks/03-2-industrial-ai-applications/README.md) | 12 | 工业视觉质检、时序分析、异常检测、预测性维护与边缘端侧部署 |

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

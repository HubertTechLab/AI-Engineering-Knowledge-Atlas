# AI Engineering Knowledge Atlas

面向 AI 技术产业的长期知识地图：以 Markdown + YAML 为唯一权威源，通过可复现的校验与构建流程生成单文件、可离线阅读的 Standalone HTML。

## 项目定位与范围

AI Engineering Knowledge Atlas 旨在用稳定、可追溯、可验证的结构组织 AI 工程知识，覆盖从基础理论到应用系统、模型算法、训练推理基础设施、具身智能与工业 AI 的完整技术地图。

- **分类规模：** 1 个 Domain、7 个 Track、118 个 Module、3 个 Topic，共 129 个 Knowledge Node。
- **已发布内容：** 121/121 篇内容文档为 `Published`（118 个 Module + 3 个 Topic），`Draft = 0`、`Missing = 0`；内容版本分布为 `1.0.0` 18 篇（18 个 Module）与 `1.0.1` 103 篇（100 个 Module + 3 个 Topic；含表格表头分隔行修复与将字符画流程图转为语义等价 Mermaid 后追加的修订）。
- **结构化数据：** `registry_version: 1.19.0`；69 条 Resources、424 条 Resource Links、26 条 Relationships。
- **定位：** 长期维护的知识索引与工程参考，不替代课程学习路径、厂商产品手册或岗位认证体系。

## 知识地图：7 个 Track

| Track | 覆盖范围 |
|---|---|
| 跨领域共同技术底座（Cross-domain Foundations） | 数学、编程、系统、数据、软件工程与研究方法等共同基础 |
| AI 应用与 Agent 系统工程（AI Applications & Agent Systems Engineering） | 模型调用、Agent 构建、编排、评测与产品交付链路 |
| 多模态与生成式模型（Multimodal AI & Generative Models） | 文本、图像、视频、音频与 3D 的理解、生成与部署 |
| 大模型算法与后训练（LLM Algorithms & Post-training） | 模型架构、预训练、后训练、推理能力、评测与机制分析 |
| AI 训练与推理系统 / Infra（AI Training & Inference Infrastructure） | 硬件、编程模型、并行分布式系统、推理服务与平台工程 |
| 具身智能、机器人与自动驾驶（Embodied AI, Robotics & Autonomous Driving） | 感知、定位、规划、控制、学习、系统集成与自动驾驶技术栈 |
| 工业 AI 应用（Industrial AI Applications） | 工业视觉、时序分析、异常检测、预测性维护与边缘部署 |

每个 Track 的导航与 Module 正文位于 `tracks/`，3 篇 Topic 正文位于 `topics/`。内容状态、版本与审查信息记录在 Markdown YAML Frontmatter 中；节点身份、层级与分类属性以 `registry/nodes.yaml` 为唯一权威源。

## Standalone HTML 阅读产物

- **阅读入口：** `dist/AI-Engineering-Knowledge-Atlas.html`，单文件、自包含、可离线打开，包含 121 篇已发布正文、41 幅 Mermaid 流程图（构建期渲染为内联 SVG）与 128 条搜索条目（7 Track + 118 Module + 3 Topic）。
- **完整性校验：** `dist/AI-Engineering-Knowledge-Atlas.html.sha256` 与 `dist/manifest.json` 记录并校验同一 HTML；当前规范产物为 3,127,846 bytes，SHA-256 为 `b9d62c0664992b65823c527e936f8e021ea56c9f45356c9ba0f8beaab9630334`。
- **Mermaid 渲染：** Markdown 源中的 `mermaid` 代码围栏保持不变，GitHub 原生渲染；Standalone HTML 由 `build/scripts/mermaid.py` 在构建期解析为静态内联 SVG，不加载 CDN 或第三方运行时。当前支持 `flowchart` / `graph` 的 `LR`、`TD`、`TB` 方向，六类节点形状与 `-->` / `-.->` / `==>` 边（含 `|label|`）；超出子集会在 V5 阻断构建。已发布内容中的字符画/制表符流程图均已转换为 Mermaid，并由回归测试阻止退回纯文本代码块（目录树与架构示意等非流程图文本块保留代码块）。
- **权威关系：** Markdown/YAML 仍是权威源，HTML 是派生阅读产物；不要手工修改 HTML。
- **可复现性：** 使用固定 `--build-date` 重建可得到字节一致的 HTML。维护与替换流程见 [docs/html-artifact-policy.md](docs/html-artifact-policy.md)。

## 仓库结构

```text
ai-engineering-knowledge-atlas/
├── config/            项目与构建配置、术语表
├── registry/          节点、资源、关系、Resource Link、分类事件等 YAML Registry
├── schemas/           JSON Schema Draft 2020-12 数据契约
├── tracks/            7 个 Track 的导航 README 与 118 篇 Module 正文
├── topics/            3 篇 Topic 正文，按父 Module Canonical ID 分目录
├── resources/         内部资源目录说明（外部资源元数据在 registry/）
├── indexes/           跨领域与技术演进索引设计说明
├── governance/        生命周期、质量门槛、证据、审查、发布规则、变更验证协议与 D-13 至 D-30 决策
├── templates/         Module / Topic / Resource / Relationship 模板
├── build/             校验器、构建脚本、模板、静态资源与测试
├── docs/              维护者与贡献者文档
├── reports/           审查、审计、构建验证与阶段交接报告；reports/verification/ 为验证台账与变更记录
├── releases/          只追加发布归档（当前仅历史 candidate）
├── dist/              规范 Production HTML、其 SHA-256 与 manifest
├── requirements.txt   精确锁定的 Python 依赖
├── CHANGELOG.md       仓库级变更记录
└── .github/           GitHub Actions CI 与 Issue / PR 模板
```

更细的目录职责与修改入口见 [docs/repository-guide.md](docs/repository-guide.md)；系统架构、数据流与校验边界见 [docs/architecture-overview.md](docs/architecture-overview.md)。

## 环境与依赖

要求 **Python 3.11+**；当前本地验证环境为 Python 3.13.16。依赖版本在 `requirements.txt` 中精确锁定：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Linux / macOS 使用 `.venv/bin/python`。依赖包括 PyYAML、jsonschema、pytest、markdown-it-py 与 Jinja2；项目未在仓库中复制（vendor）第三方依赖代码，Mermaid 流程图由 `build/scripts/mermaid.py` 在构建期自研解析为静态 SVG。

## 构建与验证

```powershell
# V1–V6 三模式校验
.\.venv\Scripts\python.exe build\scripts\validate.py --mode development
.\.venv\Scripts\python.exe build\scripts\validate.py --mode validation
.\.venv\Scripts\python.exe build\scripts\validate.py --mode production

# 全量测试
.\.venv\Scripts\python.exe -m pytest build/tests -q

# 仓库卫生与隐私检查（含未跟踪文件）
.\.venv\Scripts\python.exe build\scripts\check_repo_hygiene.py --include-untracked

# 验证台账结构校验（Repository Change Verification Protocol）
.\.venv\Scripts\python.exe build\scripts\check_verification_ledger.py

# 以固定时间构建可复现的 Production HTML
.\.venv\Scripts\python.exe build\scripts\build.py --mode production `
    --build-date 2026-12-17T00:00:00Z `
    --out dist\repro\AI-Engineering-Knowledge-Atlas.html
```

- **Development：** 用于本地写作与调试，包含开发范围内容。
- **Validation：** 用于提交前的内容与结构校验。
- **Production：** 发布范围；仅包含已批准公开的内容，产出规范 Standalone HTML。
- **固定日期构建：** 使用 `--build-date 2026-12-17T00:00:00Z` 可复现当前规范 HTML，重建结果应与 `.sha256` 一致。

完整安装、故障排查与 clean clone 验证见 [docs/setup-and-build.md](docs/setup-and-build.md)。

## 测试与 CI 状态

- **本地验证基线：** 全量 pytest 通过（0 failed，保留合理 skipped）；development / validation / production 三模式均为 `0 ERROR / 0 CRITICAL / 0 WARNING`；卫生检查与规范 HTML 哈希通过。
- **CI：** `.github/workflows/ci.yml` 在 push 与 pull request 上对 Python 3.11、3.12、3.13 matrix 执行卫生检查、验证台账结构检查、三模式校验、全量 pytest、固定日期 Production 构建复现检查与自包含检查。
- **变更验证协议：** 每次修改按 [governance/repository-change-verification-protocol.md](governance/repository-change-verification-protocol.md) 执行与影响范围匹配的验证（L1 每次修改、L2 每个工作包、L3 公开前），结果记录在 [reports/verification/verification-ledger.yaml](reports/verification/verification-ledger.yaml)；旧 Commit 的验证结果不得视为当前 HEAD 的结果。AI Agent 入口见 [AGENTS.md](AGENTS.md)。
- **验证范围说明：** 本地环境仅实测 Python 3.13；Python 3.11 / 3.12 由 GitHub Actions 首次远端运行验证。规范 HTML 哈希比较在 3.13 matrix 任务中执行。

## License 与使用限制

本仓库采用 **Split Licensing**，不是全仓库统一开源许可：

| 资产 | 授权 |
|---|---|
| `CODE-LICENSE-MAP.md` 精确列出的 36 个工程文件 | Apache License 2.0 |
| 知识内容（118 Module + 3 Topic）、Taxonomy、Registry、Relationships、资源编排 | All Rights Reserved |
| Governance、Decision Records、Review Records、Reports、Docs、Templates | All Rights Reserved |
| Standalone HTML | 项目原创内容 All Rights Reserved；可识别的工程代码仅按对应源文件清单适用 Apache-2.0 |
| 第三方材料 | 原始权利人及其原始许可 |

`Copyright (c) 2026 AI Engineering Knowledge Atlas. All rights reserved.`

- [LICENSE](LICENSE)：Split Licensing 总说明与使用限制。
- [CODE-LICENSE-MAP.md](CODE-LICENSE-MAP.md)：Apache-2.0 的精确文件级范围；目录名不构成授权。
- [CONTENT-RIGHTS.md](CONTENT-RIGHTS.md)：知识内容与其他项目资料的 All Rights Reserved 声明。
- [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)：第三方资源、依赖与归属边界。
- [LICENSES/Apache-2.0.txt](LICENSES/Apache-2.0.txt)：官方 Apache License 2.0 完整文本。

内容状态 `Published` 仅表示通过项目内部质量门槛并可进入 Production HTML，不构成向公众授予再分发或商业使用许可。第三方论文、官方文档、标准、图片与依赖仍受其原始权利与许可约束。

## 贡献与维护

- 参与贡献前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [docs/maintenance-and-contribution.md](docs/maintenance-and-contribution.md)。
- AI Agent 与自动化工具在修改仓库前必须阅读 [AGENTS.md](AGENTS.md)，并遵循 [governance/repository-change-verification-protocol.md](governance/repository-change-verification-protocol.md)。
- 社区行为规范见 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
- 安全问题请按 [SECURITY.md](SECURITY.md) 私下报告，不要在公开 Issue 中披露利用细节或敏感信息。
- 治理边界：不修改已批准的 Taxonomy Baseline、Canonical ID 或 D-13 至 D-30 决策语义；不通过降低质量门槛或弱化 V1–V6 校验来让测试通过；变更需附带验证证据。

## 当前状态与后续维护

- **Atlas Version：** `0.1.0`（`preview`）；未创建正式 Release Record 或 Git Tag。
- **内容：** 121 篇已发布内容与规范 Production HTML 保持同步；后续维护遵循内容生命周期与质量门槛，详见 [docs/content-lifecycle-and-review.md](docs/content-lifecycle-and-review.md)。
- **发布：** 仓库已按 Public Repository 要求整理；GitHub Remote 配置与首次推送由维护者执行。版本级变化记录于 [CHANGELOG.md](CHANGELOG.md)。
- **授权决策记录：** [docs/license-decision.md](docs/license-decision.md)。
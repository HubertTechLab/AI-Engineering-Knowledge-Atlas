# Step 3.5.5 — End-to-End Pilot Validation · Phase A 报告

**阶段：** Step 3.5.5 — End-to-End Pilot Validation，Phase A（内容与结构 Pilot）
**仓库：** `<repo-root>`
**日期：** 2026-12-15
**状态：** Phase A 完成，等待评审。**Phase B（发布）未开始**，未经显式授权不执行任何生命周期迁移或发布。

---

## 1. 范围与做法

本阶段验证的不是"能不能写七篇文章"，而是内容系统能否承载**技术密度差异很大**的知识，并在真实产物中保持可导航、可检索、可维护：

分类体系 → Node Registry → Module / Topic 内容 → 资源与关系关联 → 内容质量评审 → 构建 → 单文件 HTML → 生产发布（Phase B）。

内容策略：不追求七本教科书，每篇做到"能支撑模板、能被行家挑错"的密度；公式以 ```text 代码块呈现（渲染器无 KaTeX），作为限制记录而非隐瞒。

---

## 2. 交付清单

| 类别 | 文件 |
|---|---|
| Module 正文（7） | `tracks/01-1-.../modules/KA-N-000026.md`、`KA-N-000030.md`；`tracks/01-2-.../KA-N-000050.md`；`tracks/02-1-.../KA-N-000066.md`；`tracks/02-2-.../KA-N-000076.md`；`tracks/03-1-.../KA-N-000103.md`；`tracks/03-2-.../KA-N-000117.md` |
| Topic 文档（3） | `topics/KA-N-000026/KA-N-000127.md`、`topics/KA-N-000030/KA-N-000128.md`、`topics/KA-N-000076/KA-N-000129.md` |
| Registry | `registry/nodes.yaml`、`resources.yaml`、`relationships.yaml`、`resource_links.yaml`、`taxonomy_events.yaml` |
| 配置 | `config/build.yaml`（`expected_counts`、`pilot.module_documents`） |
| 构建代码 | `build/scripts/assemble.py`、`build/validators/artifact_validator.py`、`build/assets/js/atlas.js`、`build/assets/css/atlas.css` |
| 测试 | `build/tests/test_pilot_pipeline.py`（新增）、`test_content.py`、`test_registry.py`、`test_build_pipeline.py`（同步基线） |
| 文档 | `README.md`、`CHANGELOG.md`、`build/README.md`、7 个 Track README 的正文状态列、本报告；同级文档库 `05-验证记录/Pilot-Validation-Phase-A-Step-3.5.5.md` |

---

## 3. 七篇 Pilot Module

全部为 `content_status: In Review`、`review_status: Pending Review`；其中 026 / 030 / 066 为既有初稿改写（0.2.0），050 / 076 / 103 / 117 为首版（0.1.0）。

| Display | Module | 版本 | 规模（字符） | 表格 | 代码/公式块 | 引用节点 |
|---|---|---|---|---|---|---|
| 01.1.03 | Agent 架构（KA-N-000026） | 0.2.0 | 7 586 | 3 | 4 | 11 |
| 01.1.07 | RAG 与知识系统（KA-N-000030） | 0.2.0 | 6 015 | 2 | 3 | 9 |
| 01.2.08 | 视觉语言模型（KA-N-000050） | 0.1.0 | 5 724 | 4 | 3 | 12 |
| 02.1.08 | 大模型强化学习（KA-N-000066） | 0.2.0 | 5 977 | 2 | 5 | 11 |
| 02.2.02 | GPU 编程（KA-N-000076） | 0.1.0 | 6 608 | 1 | 5 | 9 |
| 03.1.10 | 视觉-语言-动作模型（KA-N-000103） | 0.1.0 | 5 388 | 3 | 3 | 8 |
| 03.2.03 | 工业计算机视觉（KA-N-000117） | 0.1.0 | 5 259 | 2 | 3 | 8 |

每篇包含模板的 10 个二级章节（Overview / Scope / Structure / Core Knowledge / Engineering Practice / Learning Navigation / Resources / Evolution / Related / Maintenance），并各自承载不同类型的"硬内容"：

- **026**：6 组件职责表、ReAct 循环 Python 代码、四类架构对比表、终止判据三类、成本超线性公式块、6 类失败模式表、可观测性最低要求。
- **030**：7 环节失效表、4 种切分策略对比、RRF 融合公式、上下文组装 4 条规则、检索+重排最小实现、上线检查清单。
- **050**：CLIP / 编码器-投影-LLM / 原生多模态三路线对比、InfoNCE 公式块、投影层三种做法对比、5 类失效模式、评测维度表。
- **066**：KL 约束目标与 PPO 裁剪目标公式块、GRPO 组内归一化、奖励来源 4 类对比、6 项不稳定信号表、单步训练骨架、成本结构。
- **076**：SIMT 与分支分化、内存层次 5 级表、合并访问与 bank conflict、roofline 公式、向量加法与分块 GEMM 两段 CUDA 代码、Nsight 分析流程。
- **103**：动作表示 3 方案对比、流匹配目标公式、动作分块与时间集成、数据 4 来源对比、6 维评估表、推理循环代码。
- **117**：5 类场景指标表、过杀/漏检成本公式、3 条算法路线对比、小样本 5 种手段、漂移监控、判定逻辑代码、产线集成 5 要点。

技术内容差异覆盖：表格、列表、带语言标识的代码块、公式块、架构描述、交叉引用、资源关联、学习路径、技术对比与取舍。

---

## 4. Topic 层：首批节点与基线变更（**需批准**）

三个 Topic 均按 `templates/topic-template.md` 的 12 节结构撰写，`In Review`：

| Topic | Canonical ID | 父 Module | Display Code | 规模 |
|---|---|---|---|---|
| Agent 循环与终止条件 | KA-N-000127 | KA-N-000026 | 01.1.03.01 | 4 090 字符 / 3 表 / 2 代码块 |
| 文档切分与索引策略 | KA-N-000128 | KA-N-000030 | 01.1.07.01 | 3 277 字符 / 2 表 / 2 代码块 |
| CUDA 执行模型与内存层次 | KA-N-000129 | KA-N-000076 | 02.2.02.01 | 3 686 字符 / 3 表 / 4 代码块 |

**结构变更（需用户批准）：** 节点总数 126 → 129，`config/build.yaml` 的 `expected_counts` 增加 `Topic: 3`；V3 会把它当作基线的一部分，偏差即 CRITICAL。`taxonomy_events.yaml` 记录 `KA-EVT-000001`–`000003`（`Created`）。

- 支持理由：三处内容都具备独立学习价值与独立维护价值，且是父 Module 中"可被其他模块单独引用"的稳定知识块（026 的循环控制会被 033/038 引用；129 会被 077/078 引用）。
- **回退路径（若否决）**：删除 3 个 Topic 节点与文档、移除 3 条 taxonomy event、`expected_counts` 去掉 `Topic`、`pilot` 不动；正文中指向 127/128/129 的三处 Canonical ID 会退回为"无正文纯文本"，V1–V6 仍应全绿（已按此路径设计，无隐藏耦合）。

---

## 5. Registry 扩展

| Registry | 变更 | 内容 |
|---|---|---|
| `resources.yaml` | 7 → 13 | CLIP（2103.00020）、DeepSeekMath/GRPO（2402.03300）、RT-2（2307.15818）、OpenVLA（2406.09246）、MVTec AD（官方数据集页）、ReAct（2210.03629） |
| `relationships.yaml` | 9 → 26 | 新增 17 条：050→044 Depends-On、050→049 Related-To、050→051 Depends-On、066→064 Depends-On、066→065 Related-To、030→020 Depends-On、030→031 Related-To、030→037 Related-To、076→077 Related-To、076→078 Related-To、076→087 Applied-In、103→105 Depends-On、103→107 Related-To、117→013 Depends-On、117→119 Related-To、117→124 Applied-In、026→032 Related-To |
| `resource_links.yaml` | 8 → 20 | 新增 12 条，覆盖 7 个 Pilot Module + 3 个 Topic 中的 8 个节点；每篇 Pilot Module 至少 1 条 `featured` |
| `taxonomy_events.yaml` | 0 → 3 | `KA-EVT-000001`–`000003` |

数据诚实性约束：所有新增资源的 `published_at` 一律为 `null`（未逐条确证投稿日期），不编造作者与日期；作者列表只写公开可核对的第一作者与核心作者。

---

## 6. 构建代码变更

1. **搜索字段契约细化（对应任务书 §5 的要求）**
   - `assemble.py`：新增 `SearchEntry` TypedDict 文档化双字段语义；所有条目新增 `summary`。Track：`summary = definition`、`text = ""`；Module / Topic：未发布时 `summary` 与 `text` 均为空，已发布时正文只进 `text`。
   - `artifact_validator.py`：`ENTRY_KEYS` 增加 `summary`；新增三条规则——taxonomy 层不得带 `text`、content 层不得带 `summary`、Track taxonomy 条目 `summary` 必须非空。
   - `atlas.js`：`scoreEntry` / `snippetFor` 同时读取 `text` 与 `summary`。
2. **Topic 进入构建**
   - `build_track_view` 收集 Active Topic，按父 Module 分组；导航渲染 `<ul class="nav-topics">`（无正文时 `.nav-missing` 纯文本，不产生死锚点）；`build_search_entries` 在父 Module 条目之后输出 Topic 条目（已发布 → content 层；未发布 → taxonomy 层）。
   - 样式新增 `.nav-topics`。
3. **配置**：`expected_counts` 增 `Topic: 3`；`pilot.module_documents` 扩为 7 个。

未改动：渲染层、V1–V5 校验器、release、模板、manifest 结构。

---

## 7. 校验与构建结果

### 7.1 V1–V5（三种模式）

| 模式 | ERROR | CRITICAL | WARNING | INFO | 结果 |
|---|---|---|---|---|---|
| development | 0 | 0 | 0 | 1 | PASSED |
| validation | 0 | 0 | 0 | 1 | PASSED |
| production | 0 | 0 | 0 | 9 | PASSED |

production 的 9 条 INFO 为"未发布 Module 不进入发布""未发布内容被排除"等预期提示，不含任何 ERROR/WARNING。

### 7.2 V6 产物校验

| 模式 | ERROR | CRITICAL | WARNING | INFO | 结果 |
|---|---|---|---|---|---|
| development | 0 | 0 | 0 | 2 | PASSED |
| validation | 0 | 0 | 0 | 1 | PASSED |
| production | 0 | 0 | 0 | 1 | PASSED |

V6 十项全部通过：单一主产物、CSS/JS 内嵌、无外部依赖、搜索索引结构合法、导航目标全部存在、交叉引用全部解析、无 Draft 泄漏、无残留占位符、UTF-8 与文档结构合法、Manifest 与 SHA-256 一致。

### 7.3 产物

固定 `--build-date 2026-12-15T00:00:00Z`：

| 模式 | 路径 | 大小 | 搜索条目 | 正文 | SHA-256 |
|---|---|---|---|---|---|
| development | `dist/dev/AI-Engineering-Knowledge-Atlas.dev.html` | 319 009 B | 128 | 7 Module + 3 Topic | `0a296d03f142192503f5d3fd187ae9548c559176fa382592cef1a93beebf9fa9` |
| validation | `dist/validation/AI-Engineering-Knowledge-Atlas.validation.html` | 81 979 B | 128 | 0 篇 | `de63271bf0f2e359396b9f94b2227206a057db30f9a2b41ed91d86cd2d1a113d` |
| production | `dist/AI-Engineering-Knowledge-Atlas.html` | 81 979 B | 128 | 0 篇 | `d1ef3a89dc967a4daf6d98cb30da54a2f3910b0418b1e0ed1debf6d16ae59119` |

构建摘要同时写入 `dist/reports/build-{development,validation,production}.json`。

---

## 8. 测试

`python -m pytest build/tests -q` → **131 passed**（上一阶段 83，新增 48）。

| 文件 | 用例数 | 覆盖 |
|---|---|---|
| `test_build_pipeline.py` | 54 | 渲染、导航、搜索索引、引用解析、组装、外部依赖、Draft 排除、V6 负向、可复现、D-13/D-14/D-15/D-16 |
| `test_pilot_pipeline.py` | 19（新） | 七篇模板渲染、表格/列表/代码块语言标识、中英混排、目录、Topic 渲染与检索、生产 Topic 排除、分类元数据检索、未发布条目无正文、Topic 引用解析、资源关联完整性、关系/关联去重、production 可复现 |
| `test_content.py` | 33 | 七篇 Frontmatter、章节覆盖、技术密度、Topic 文档与节点对应、taxonomy event |
| `test_registry.py` | 11 | 节点基线 129、ID 连续、Topic 父级、Schema、V3 无阻塞 |
| `test_references.py` / `test_cli.py` | 10 / 4 | 引用校验、CLI 行为（未改动） |

既有 31 个用例的逻辑全部保留；因内容与节点基线变化而同步的断言（节点总数 126→129、Pilot 从 3 篇扩到 7 篇、"Draft" 改为 "In Review"）属于基线更新，不是放宽校验——新增用例同时加严（Topic 层规则、taxonomy 摘要非空、未发布条目双字段为空）。

---

## 9. 浏览器验证（真实 Chrome，`file://`）

**已实际执行**（Chrome DevTools 连接本机 Chrome，加载本地文件）：

| 检查 | 结果 |
|---|---|
| 打开本地产物 | `file:///…/dist/dev/AI-Engineering-Knowledge-Atlas.dev.html` 正常加载 |
| article 数量 | 10（7 Module + 3 Topic） |
| 导航 | 118 个 Module 条目、3 个 Topic 子列表、3 个 Topic 链接 |
| Topic 点击跳转 | `#KA-N-000128` 命中，目标滚动到视口顶部，侧栏对应链接 `aria-current="true"` |
| 搜索 | 输入"切分与索引"→ 2 条结果：Topic 条目（可跳转）+ 父 Module 正文命中；输入"GPU 编程"（production）→ 1 条"内容尚未发布"卡片、无链接 |
| 表格 | 25 个 table 渲染（≤ 34 个代码块，`<pre><code class="language-*">`） |
| 中英文 | 标题与正文中英混排正常，`lang="zh-CN"`，无乱码 |
| 刷新 | 带 hash 重载后仍定位到 Topic，`aria-current` 恢复，索引仍 128 条 |
| 控制台 | 无任何 console message（含 error / warning） |
| 网络 | 仅 1 个请求：文档自身（`file://…html [200]`）；无字体、无 CDN、无 XHR |
| production 产物 | 0 个 article、121 个 nav-missing（118 Module + 3 Topic）、3 个 Topic 子列表、搜索结果带"内容尚未发布" |

**需要区分的两点：**

1. **这不是严格的断网测试**：本机未切断网络，结论是"运行时只发起了文档自身的 1 个 file:// 请求，未观察到任何外部请求"。真正断网/飞行模式下的复验需用户在本机执行（双击产物即可）。
2. **延迟与长文档未测**：当前 development 产物 319 KB，未做滚动性能与大文档（118 篇全量）压力测试。

---

## 10. 内容质量评分（六维 100 分）

自评（**未经过第二人评审**，因此只能代表"作者自评的草稿质量"，不等于 Accepted）：

| Module | 准确性 25 | 覆盖 20 | 范围 15 | 结构 15 | 证据 15 | 可维护 10 | 合计 |
|---|---|---|---|---|---|---|---|
| 01.1.03 Agent 架构 | 20 | 17 | 13 | 14 | 9 | 8 | **81** |
| 01.1.07 RAG | 20 | 17 | 13 | 14 | 10 | 8 | **82** |
| 01.2.08 VLM | 19 | 16 | 13 | 14 | 9 | 8 | **79** |
| 02.1.08 LLM RL | 21 | 17 | 13 | 14 | 11 | 8 | **84** |
| 02.2.02 GPU 编程 | 21 | 18 | 13 | 14 | 11 | 8 | **85** |
| 03.1.10 VLA | 19 | 16 | 13 | 14 | 10 | 8 | **80** |
| 03.2.03 工业 CV | 20 | 16 | 13 | 14 | 9 | 9 | **81** |

- 达到推荐阈值 80 的有 6 篇；**VLM（79）低于阈值**，扣分集中在证据维度：三条训练阶段的顺序结论、失效模式的成因归类都是行业共识式表述，缺少逐条可核对的来源；需在 Phase B 前补 2–3 条一手来源或改为更保守的表述。
- 证据维度普遍偏低（9–11/15）：正文只在"资源"一节做资源关联，没有行内引用；这是当前模板与渲染器共同决定的形态，若要提分需要引入脚注机制（模板变更，需批准）。
- 准确性维度自评偏保守；所有"参数与延迟数值"均标注为量级估计，未伪装成实测。

**状态口径（明确区分）：**

| 状态 | 对象 | 含义 |
|---|---|---|
| 内容已起草 | 7 Module + 3 Topic | 已写完并可构建，未经第二人读过 |
| 内容已评审 | 无 | `review_status` 全部 `Pending Review`，`last_reviewed_at` 为 `null` |
| 内容已接受 | 无 | 没有内容被标记 `Accepted` |
| 内容已发布 | 无 | production 正文数 0/118，这是刻意结果，不是缺陷 |

---

## 11. 已知问题与限制

1. **公式不可排版**：无 KaTeX/MathJax，公式以 ```text 块呈现。引入公式渲染属基础设施决策，本阶段不引入。
2. **Topic 不受 V5 契约约束**：V1 只校验 Topic 文档与节点、父目录的对应关系；Topic 的章节完整性目前靠模板与人工评审保证。若要加校验需扩展 V5（需批准，本阶段未改）。
3. **节点基线扩展需批准**：126 → 129（见 §4）。
4. **证据链薄弱**：无行内引用机制；资源日期字段留 `null`。
5. **检索为前端子串匹配**：中文按字符命中，无分词与排序权重；"切分"能命中，同义改写不能。
6. **未做全量压力测试**：118 篇正文的产物大小与首屏时间未知。
7. **跨平台未验证**：仅在 Windows + 本机 Chrome 验证；Firefox / Safari / 移动端未测。
8. **内容时效**：076 的延迟量级、066 的框架实现差异、103 的具体模型分数等易过时项已在正文标注，但缺少定期复核机制。

---

## 12. Phase B 待批准事项（不自动开始）

Phase B 需要用户明确授权后才能执行：

1. **逐篇确认发布范围**：七篇中哪些进入 `Accepted` → `Published`；建议先发 026 / 076 / 066 三篇（质量分最高、关联资源最完整）。
2. **VLM 的证据补强**：79 分低于阈值，建议补证据后再发布，或降级为"预览版"发布。
3. **生命周期迁移方式**：`content_status` 从 `In Review` → `Accepted` 需同时写 `review_status` 与 `last_reviewed_at`（V5 强制）；审查人字段目前为空数组，需要确认署名口径。
4. **生产产物的对外分发**：D-16 加密包仍推迟至 Step 3.5.6；Phase B 的发布物为公开单文件 HTML，需确认分发渠道。
5. **Topic 是否随父 Module 一起发布**：建议同期发布（127/128/129），否则父 Module 的交叉引用会退化为纯文本。

---

## 13. 结论

Phase A 的验收依据不是"脚本退出码 0"，而是以下四项同时成立：

1. 七个技术方向差异很大的 Module 都能装入同一套模板并保持可读 —— 已成立（10 篇文章、25 表、34 代码块在真实浏览器渲染）。
2. Taxonomy / Topic 层的可见性与内容发布严格分离 —— 已成立（production 0 文章、121 个 nav-missing、搜索仅分类元数据）。
3. 内容系统能承载真实资源与关系，且引用全部可解析 —— 已成立（资源 13、关系 26、关联 20，V4/V6 全绿）。
4. 构建与产物可复现、可校验 —— 已成立（固定 build-date 两次构建字节一致，三种模式 V6 PASSED）。

**仍未完成的部分**：第二人内容评审、发布（Phase B）、公式渲染、Topic 内容校验。这些是 Step 3.5.5 剩余部分或后续阶段的工作，不影响 Phase A 结论。

**Git：**

| 提交 | 内容 |
|---|---|
| `beab788` | `feat(content): add seven pilot modules and three topic nodes` — 七篇正文、三个 Topic、Registry 扩展、`config/build.yaml` 基线、Track README 状态列 |
| `48b00d8` | `feat(build): render topics and split search summary from body text` — 组装层、V6 层规则、前端、测试 |
| 本次文档提交 | `README.md`、`CHANGELOG.md`、`build/README.md`、本报告（文档提交不自我引用哈希，可在 `git log` 中查看） |

工作树在文档提交后应为 clean（`dist/` 已被忽略）。

> 本报告不声称 Step 3.5.5 已 Accepted。Phase A 需评审通过，Phase B 需显式授权后执行。
# Step 3.5.5 Phase B — Publication & Production Pilot

**阶段：** Step 3.5.5 Phase B（Publication & Production Pilot）  
**执行日期：** 2026-12-15（UTC 13:37 构建）  
**治理基线：** Phase A 已 Accepted；D-17 / D-18 / D-19 已 Accepted  
**授权范围：** 十篇 Pilot 文档的 `In Review → Accepted → Published`  
**执行状态：** **已执行并提交报告，等待独立验收**  
**未做：** Step 3.5.5 整体未声明 Accepted；Step 3.5.6 未启动

---

## A. R-04-P1 决策记录（D-19）

### A.1 记录位置

| 载体 | 内容 |
|---|---|
| `文档库/01-决策记录/项目决策记录.md` §12.3 | **D-19 Production Taxonomy Visibility Extension** 正式决策（Status: Accepted，Origin: R-04-P1，Option B） |
| `文档库/01-决策记录/项目决策记录.md` §12.2 | Phase A Accepted 与 R-04-P1 关闭关系 |
| 仓库 `README.md` | “D-19 — Production Taxonomy Visibility Extension（Accepted）”说明 |
| 仓库 `CHANGELOG.md` | Phase A 验收条目中的 D-19 记录 |

### A.2 变更摘要

1. **新增而非改写**：D-19 是独立决策，明确写明“是对 D-13 / D-14 的明确补充，不追溯解释为 D-13 原文已经授权 Topic 公开”。D-13 的 Module 规则原样有效。
2. **公开范围**：Production 公开符合公开条件的 Active Module 与 Active Topic 的标题、英文名、Display Code、Aliases 及其他明确批准的公开分类元数据。
3. **不公开边界**：未发布正文；未发布内容的 Summary / Definition；Draft、In Review 等内部审查信息；内部维护元数据。未发布节点必须标注“内容尚未发布”且不生成正文链接。
4. **范围限制**：只处理分类元数据可见性，**不自动发布 Topic 正文**；Topic 正文的发布仍需单独的生命周期转换（本报告的十篇之一才具备）。
5. **历史保留**：D-13、D-14、D-17 的原始记录未被修改；R-04-P1 在 Phase A 报告 §0.1 的审计结论（“当时无明确授权”）作为历史事实保留。

### A.3 落实结论

现有实现已符合 D-19，**无需修改渲染或索引代码**：

- 导航：Topic 在父 Module 下渲染为子列表；已发布 Topic 为锚点链接，未发布 Topic 为 `.nav-missing` 纯文本。
- 搜索：Topic 未发布时以 `layer: taxonomy` 出现（仅名称、英文名、别名、Display Code），结果标注“内容尚未发布”且无链接；发布后转为 `layer: content` 并携带正文。
- 验证：本次十篇全部发布，因此三个 Topic 在 Production 中均以 content 层出现；其余 111 个 Module 保持 taxonomy 层、无正文，符合 D-13 / D-14 / D-19 的组合约束。

---

## B. 生命周期转换结果（十篇）

### B.1 转换方式

- 采用**两次独立提交**，使中间态 `Accepted` 在 Git 历史中可核验，而不是只在最终文件里写成 `Published`。
- 转换脚本只重写 Frontmatter 的四个生命周期字段；`publish` 阶段额外插入一段 `修订摘要（1.0.0）`，正文其余字节未改。
- 日期使用真实执行日期 2026-12-15，未倒填 Phase A 复审日期。
- 未创建 reviewer 身份；`authors` 保持 `[]`；复审性质在每篇修订摘要中写明“模型复审，非人类同行评审”。

### B.2 提交与证据

| 步骤 | 提交 | 内容 |
|---|---|---|
| 1. Accepted | `4d3ce0a94c8b1e56304572aa0b24340cb3a79730` | 10 files，`content_status: Accepted`、`review_status: Reviewed`、`last_reviewed_at: 2026-12-15` |
| 2. Published | `a509eacd7ec679e0b46ddc08dc632c79980f6607` | 10 files，`content_status: Published`、`content_version: 1.0.0`、新增 `修订摘要（1.0.0）` |

转换前的权威状态为 Phase A 的 `In Review` / `Pending Review` / `last_reviewed_at: null`，见 `reports/step-3.5.5-phase-a-review-and-remediation.md`。

### B.3 逐篇结果

| Canonical ID | Display Code | Phase A 复审分 | Accepted | Published | content_version |
|---|---|---:|---|---|---:|
| KA-N-000026 | 01.1.03 | 82 | 是 | 是 | 1.0.0 |
| KA-N-000030 | 01.1.07 | 83 | 是 | 是 | 1.0.0 |
| KA-N-000050 | 01.2.08 | 81 | 是 | 是 | 1.0.0 |
| KA-N-000066 | 02.1.08 | 83 | 是 | 是 | 1.0.0 |
| KA-N-000076 | 02.2.02 | 86 | 是 | 是 | 1.0.0 |
| KA-N-000103 | 03.1.10 | 81 | 是 | 是 | 1.0.0 |
| KA-N-000117 | 03.2.03 | 83 | 是 | 是 | 1.0.0 |
| KA-N-000127 | 01.1.03.01 | 80 | 是 | 是 | 1.0.0 |
| KA-N-000128 | 01.1.07.01 | 80 | 是 | 是 | 1.0.0 |
| KA-N-000129 | 02.2.02.01 | 82 | 是 | 是 | 1.0.0 |

**未发布的文档数量：** 零篇新增；其余 111 个 Module 仍无文档、无正文。

### B.4 最终 Frontmatter（十篇一致）

```yaml
content_status: "Published"
review_status: "Reviewed"
last_reviewed_at: "2026-12-15"
updated_at: "2026-12-15"
content_version: "1.0.0"
authors: []
```

**版本语义：** `1.0.0` 表示该文档的**首次正式发布版本**，沿用 Release Governance 的 MAJOR.MINOR.PATCH 语义；不是 Atlas 版本、不是 Node Specification 版本，也不是 `schema_version`。

---

## C. Registry 与 Frontmatter 记录

### C.1 未改动的部分（有意为之）

| 对象 | 状态 | 理由 |
|---|---|---|
| `registry/nodes.yaml` | 未改 | 129 节点基线、Canonical ID、Display Code、父链、Active 状态均不变 |
| `registry/relationships.yaml` | 未改 | 发布不改变知识关系 |
| `registry/resources.yaml` / `resource_links.yaml` | 未改 | 未发现发布暴露出的元数据不一致 |
| `registry/taxonomy_events.yaml` | 未改 | 普通发布不产生 Taxonomy Event（避免伪造事件） |
| `schemas/*` | 未改 | 现有契约已能表达发布状态，无需新字段 |
| `config/*.yaml` | 未改 | 生产过滤规则（Accepted / Published 可进入）无需调整 |
| Atlas / Roadmap / Schema / Node Spec 版本 | 未改 | 本次是 Production Pilot 构建，不是正式 Atlas Release |

### C.2 改动的部分

| 对象 | 改动 |
|---|---|
| 十篇 Markdown Frontmatter | 生命周期四字段 + `content_version` |
| 十篇正文维护说明 | 各新增一段 `修订摘要（1.0.0）` |
| `CHANGELOG.md` | 新增 Phase B 条目（范围、版本、构建、哈希、未变更项） |
| `README.md` / `build/README.md` | 当前状态、Phase B 结果、Topic 已发布后的构建行为 |
| `reports/step-3.5.5-phase-b.md` 与文档库同名报告 | 本报告 |

**未新增任何 Frontmatter 字段。** 现有契约（`content_status`、`review_status`、`last_reviewed_at`、`content_version`、`updated_at`）足以表达 Accepted / Published，故未发明 `accepted_at` / `published_at` 等字段；接受的日期证据由 Git 提交时间与本报告承担。

---

## D. Production 构建结果

- 命令：`python build/scripts/build.py --mode production --build-date 2026-12-15T13:37:00Z`
- 产物：`dist/AI-Engineering-Knowledge-Atlas.html`
- 字节数：**350 183 B**
- SHA-256：**`c22f906d6480a59410f7dfd0be245a487aaae84c2022fd1925bf0c54af3c1db2`**
- 旁路校验：`dist/AI-Engineering-Knowledge-Atlas.html.sha256` 与 manifest 一致
- Manifest（`dist/manifest.json`）：`atlas_version 0.1.0`、`roadmap_version 1.1`、`schema_version 1.0`、`build_id production-0.1.0-20261215T133700Z`
- 覆盖：`tracks 7`、`modules_total 118`、`modules_with_content 7`、`search_entries 128`、`included_node_ids` 恰为十篇、`excluded_node_ids` 为空

其余两模式（同一 build-date）：

| 模式 | 字节 | SHA-256 |
|---|---:|---|
| development | 350 302 | `f5838e4383d154a6a5dc06c3c888d83018af7cfd4ee693e8656b3cdfe82a7aef` |
| validation | 350 183 | `5d1347c0b62735364f5308d94fddfc761af1234dcd2a78b29635bd2722389bab` |

构建架构、模板与校验语义未改动；未放宽任何规则（V6 规则数量与判定不变）。

---

## E. V1–V6 校验结果

| 模式 | Source V1–V5 | Artifact V6 | 结论 |
|---|---|---|---|
| development | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 2 | PASSED |
| validation | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 2 | PASSED |
| production | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 2 | ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 2 | PASSED |

INFO 组成：production 的 2 条为“111 个 Module 尚无文档”与内容覆盖汇总；此前“7 篇 In Review 被排除”的 INFO 因发布而消失。development / validation 各 1 条为内容覆盖汇总。

---

## F. pytest 结果

```
176 passed in 13.44s
```

- Phase A 基线 159 → **176**，新增 `build/tests/test_publication.py`（17 个发布回归用例）。
- 更新了 Phase A 的冻结断言（原断言要求十篇保持 `In Review` / `0.x.y` / Production 无文章），改为发布基线；**没有删除任何硬约束**：未发布正文不得进入 Production、索引不得暴露编辑元数据、V6 篡改检测等用例全部保留。
- 具体更新：
  - `test_content.py`：状态、版本、审查字段改为 `Published` / `Reviewed` / `2026-12-15` / `1.0.0`。
  - `test_build_pipeline.py`：Production 包含且仅包含十篇；未发布样本改为无文档的 `KA-N-000024`；D-13 的 118 Module 拆为 7 content + 111 taxonomy；V6 草案泄漏用例改用 `KA-N-000024`。
  - `test_pilot_pipeline.py`：Topic 在 Production 中为已发布内容；索引构成更新为 taxonomy 118（7 Track + 111 Module）+ content 10。
  - `test_references.py`：两个审查元数据负例改为按字段名改写状态，不再依赖字面量 `In Review`。

新增用例覆盖：发布范围恰好十篇、Frontmatter 一致、未发布 Module 仍无文档、Production 渲染全量十篇、文章徽章显示 `Published` 与 1.0.0、未发布节点仅 taxonomy、产物不暴露 reviewer / review_status、已发布正文可检索。

---

## G. Production 搜索索引构成

| 层 | 类型 | 条目数 |
|---|---|---:|
| taxonomy | Track | 7 |
| taxonomy | Module（无文档） | 111 |
| taxonomy | Topic | 0 |
| content | Module（已发布） | 7 |
| content | Topic（已发布） | 3 |
| **合计** | | **128** |

- 总数仍为 128（一节点一条目；Domain 不入索引）。
- content 层 10 条的 `content_state` 均为 `published`、`navigable: true`、`text` 非空、`summary` 为空。
- taxonomy 层 111 个 Module 的 `text` 与 `summary` 均为空、`navigable: false`。
- 索引中不出现 `content_status`、`review_status`、`authors`、`content_version`、`last_reviewed_at`、`source_path`。

---

## H. 浏览器核验

**环境：** 本机 Chrome，真实 `file://` 打开 `dist/AI-Engineering-Knowledge-Atlas.html`（不使用内置预览）。

| 项目 | 观测结果 |
|---|---|
| 页面标题 | AI 工程知识地图（AI Engineering Knowledge Atlas） |
| 文章数 | 10，id 为十篇授权文档，`data-content-status` 全部为 `Published` |
| H1 结构 | 站点标题 + 10 篇文档标题 |
| 表格 / 代码块 | 26 / 35（与 Phase A 一致，正文未改） |
| Topic 导航 | 3 条，均为锚点 `#KA-N-000127/128/129`；点击后目标文章 `top=0`、可视 |
| 未发布 Module 导航 | 111 个 `.nav-missing` 纯文本，无死链接 |
| 交叉引用 | 34 处 `data-node-ref`，8 个不同目标，**0** 个缺失锚点 |
| 页内锚点 | 0 个死锚点（全部 `#` 链接均可解析） |
| 搜索“终止条件” | 2 条：Topic `KA-N-000127`、Module `KA-N-000026`，均可点 |
| 搜索“GPU 编程” | 2 条：`KA-N-000076`、`KA-N-000129`，均可点，带正文摘要 |
| 搜索“注意力” | 2 条正文命中（`KA-N-000030`、`KA-N-000050`），证明正文已入库 |
| 搜索“提示工程” | 2 条：`KA-N-000025` 显示“内容尚未发布”且**无链接**；`KA-N-000127` 为已发布正文命中并带链接 |
| 搜索“CUDA 执行模型” | 2 条：`KA-N-000129`、`KA-N-000076`，均可点 |
| 控制台 | 0 条消息 |
| 网络 | 仅 1 条请求：文档自身 `file://…/AI-Engineering-Knowledge-Atlas.html` |
| 外部依赖 | HTML 中 `http://` / `https://` 出现 0 次；CSS / JS / 索引全部内嵌 |

**限制说明：** 仅在本机 Chrome（Windows）验证；未验证 Safari / Firefox、移动视口、屏幕阅读器与打印样式。搜索交互通过程序读取结果列表验证，未逐字手敲键盘。

---

## I. 未发布内容隔离

| 检查 | 结果 |
|---|---|
| Production `<article>` 数量 | 10，全部为授权文档 |
| 111 个无文档 Module | 仅 taxonomy 元数据；无 `text`、无 `summary`、无锚点、不可导航 |
| 未发布正文语句探测 | 无任何未发布文档正文进入产物（这些文档本身不存在） |
| 内部审查信息 | 产物无 `review_status`、`Pending Review`、`authors`、reviewer 身份；搜索索引无编辑字段 |
| 徽章 | 仅显示 `Published`、Display Code、深度/优先级/成熟度、内容版本、`审查 2026-12-15` |
| 关于“审查日期”的判定 | 渲染层长期展示的 `审查 <date>` 是公开维护元数据（不含审查人、不含内部状态），沿用既有设计，本次未改；如需隐藏应作为独立决策 |

> **勘误（2026-12-15，Governance Remediation 之后）：** 上一条关于“审查日期”的判定已被最终验收推翻。`priority`、`last_reviewed_at`、`depth_level`、`maturity` 均无明确公开授权，现已从 Production 文章元数据中移除；本轮记录保留为历史事实，不代表当前行为。现状见 `Step-3.5.5-Phase-B-Governance-Remediation.md`。

---

## J. 产物与证据

| 证据 | 位置 | 哈希 |
|---|---|---|
| Phase B Production | `dist/AI-Engineering-Knowledge-Atlas.html` | `c22f906d…1db2`（350 183 B） |
| Phase B Development | `dist/dev/AI-Engineering-Knowledge-Atlas.dev.html` | `f5838e43…7aef` |
| Phase B Validation | `dist/validation/AI-Engineering-Knowledge-Atlas.validation.html` | `5d1347c0…9bab` |
| Phase B Manifest | `dist/manifest.json` | 记录同一 SHA-256 |
| Phase A Development（原字节） | `dist/evidence/phase-a/…dev.phase-a.html` | `ecda6434…c767`（347 238 B） |
| Phase A Validation（原字节） | `dist/evidence/phase-a/…validation.phase-a.html` | `de63271b…113d`（81 979 B） |
| Phase A Production（**按 `5e522fc` 重建**） | `dist/evidence/phase-a/…production.phase-a.reconstructed.html` | `d1ef3a89…11919`（81 979 B，与 Phase A 记录一致） |

**关于 Phase A Production 证据的如实说明：** Phase A 的原始 Production 字节在本轮调试构建中被覆盖。为保留证据，使用 `git worktree` 检出 `5e522fc`、以 `--build-date 2026-12-15T00:00:00Z` 重新构建，得到 81 979 B / `d1ef3a89dc967a4daf6d98cb30da54a2f3910b0418b1e0ed1debf6d16ae59119`，与 Phase A 报告记录**逐字节一致**，因此该重建件可视为等价证据；文件已按 `reconstructed` 命名，不冒充原件。

`dist/` 仍被 `.gitignore` 忽略，以上产物与证据不入库，只通过哈希与本报告追溯。

---

## K. 未做 / 剩余问题

**明确未做：**

1. 未发布第十一篇任何文档；未创建 Accepted / Published 之外的任何新状态。
2. 未新建 Taxonomy Event、未改 Registry 记录、未改 Canonical ID / Display Code / 父子关系 / 129 基线。
3. 未升级 Atlas Version（仍 0.1.0）、Roadmap（1.1）、Schema（1.0）、Node Specification（V1.1）、Registry（1.1）。
4. 未实现 D-16 加密包；未生成分发压缩包；未做密码分发。
5. 未启动 Step 3.5.6；未声明 Step 3.5.5 整体 Accepted。

**剩余风险与待决：**

| 项 | 说明 |
|---|---|
| 无人类同行评审 | 十篇的 `review_status: Reviewed` 只表示模型独立复审已完成；不存在专家签字，报告与 Frontmatter 均未暗示有 |
| Q5 Evidence 仍是最弱项（9–11/15） | 模板层缺少行内引用机制，属独立设计决策 |
| V5 不覆盖 Topic 章节契约 | Topic 仍靠测试兜底；扩展 V5 属后续提案 |
| Atlas Release 版本未升 | 本次为 Production Pilot；正式发布版本号、Release Notes 与加密分发的统一决策留给 Step 3.5.6 |
| Phase A Production 原件被覆盖 | 已用确定性重建补齐并标注 `reconstructed`；建议后续在构建脚本中保留带版本号的归档副本 |
| `last_content_review` 字段 | 仍为 `null`；`last_reviewed_at` 已记录 2026-12-15，两者语义未合并（属治理模型设计问题） |
| 浏览器覆盖 | 仅 Chrome / Windows / 桌面视口 |
| 搜索相关性 | 打分是确定性规则（标题 > 代码 > 关键词 > 正文），非语义检索 |

---

## L. 未授权内容声明

**本次未发布任何未授权内容。** 十篇之外没有任何文档进入 `Accepted` 或 `Published`；Production 产物只包含这十篇正文，其余 111 个 Module 仅有公开分类元数据；未创建 Release Record、未生成加密包、未改动任何历史提交。

---

## M. Git 提交链与最终状态

### M.1 提交链（线性，未改写历史）

| # | 提交 | 父提交 | 内容 | diffstat |
|---|---|---|---|---|
| 1 | `4d3ce0a94c8b1e56304572aa0b24340cb3a79730` | `dc4c18e2972032bc031e67d60fa72a03f62668ef` | `content: accept the ten phase B pilot documents` | 10 files，+30 −30 |
| 2 | `a509eacd7ec679e0b46ddc08dc632c79980f6607` | `4d3ce0a94c8b1e56304572aa0b24340cb3a79730` | `content: publish the ten phase B pilot documents` | 10 files，+40 −20 |
| 3 | `70204d3fe1f24a3263d762a79b1a1e3662bccb16` | `a509eacd7ec679e0b46ddc08dc632c79980f6607` | `test: align lifecycle and publication tests with the published baseline` | 5 files，+301 −98（新增 `test_publication.py`） |
| 4 | `616f385cb6371a7d85049ed29c6912cadbd2dc21` | `70204d3fe1f24a3263d762a79b1a1e3662bccb16` | `docs: report the phase B publication and production pilot` | 4 files，+319 −9 |
| 5 | 本提交（回填本表与最终 HEAD，哈希见 `git log -1`） | `616f385cb6371a7d85049ed29c6912cadbd2dc21` | `docs: record the phase B commit chain` | 1 file |

### M.2 历史完整性

- 无 `amend`、`rebase`、`squash`、`force-push`；Phase A 的 `5e522fc`、`7905de1`、`5b2aed5`、`80fc43c`、`ca9fd84`、`da9d1de`、`30d0bc3`、`dc4c18e` 哈希在提交前后一致。
- Phase A 产物取证使用临时 `git worktree` 检出 `5e522fc`，用完即删，未在主工作树留下改动。
- `dist/` 仍被忽略；`dist/evidence/` 仅作本机证据，不入库。

### M.3 最终状态

- 工作树：本提交后 `git status --short` 为空（clean）。
- HEAD：本提交（`docs: record the phase B commit chain`）。
- 未推送远端；仓库为本地仓库，`main` 分支线性推进。
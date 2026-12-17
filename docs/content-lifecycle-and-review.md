# 内容生命周期与审查政策

本文说明 Module / Topic 内容从草稿到发布的状态机、六维质量门槛、独立 AI 辅助审查方法、证据要求与记录保留方式。权威规则位于 `governance/content-lifecycle.md`、`governance/quality-gate.md`、`governance/review-policy.md` 与 `governance/evidence-and-resources.md`；本文是面向维护者的操作说明。

## 1. 内容状态

| 状态 | 含义 | 可进入 Production |
|---|---|---|
| `Draft` | 初稿，尚未完成正式独立审查 | 否 |
| `In Review` | 处于审查/整改流程中 | 否 |
| `Accepted` | 通过质量门槛，等待发布转换 | 是（发布前中间态） |
| `Published` | 已正式发布的内容 | 是 |
| `Needs Review` | 已发布内容因技术演进或证据变化需复审 | 是（构建配置包含，但需明确审查记录） |
| `Superseded` | 被新版本取代 | 否 |

当前基线：121/121 篇内容为 `Published`，`review_status: Reviewed`；内容版本分布为 `1.0.0` 18 篇（18 个 Module）与 `1.0.1` 103 篇（100 个 Module + 3 个 Topic；含表格渲染修复与字符画流程图转 Mermaid 修订）；无 `Draft`、`In Review`、`Accepted` 或缺失文档。

## 2. 生命周期转换

```text
Draft → In Review → Accepted → Published
                         ↑          │
                         └──────────┘（复审后如仍满足可保持；需修订时按版本政策更新）
Needs Review → In Review → Accepted → Published
```

- 每次状态转换必须形成独立、可审计的 Git 提交；`Accepted` 中间态必须保留在历史中，不得把 `Draft → Published` 合并为单步提交。
- 状态变更时同步更新 Frontmatter：`content_status`、`review_status`、`content_version`、`updated_at`、`last_reviewed_at`（审查后适用时）。
- 内容版本遵循语义化版本：首次发布从 `0.x` 进入 `1.0.0`；后续实质修订按 `MAJOR.MINOR.PATCH` 递增，不随意重置或覆盖既有版本。
- 不得伪造人类审查人身份。审查记录必须明确说明是独立 AI 辅助审查；不把模型复审表述为人类同行评审。

## 3. 六维 100 分质量门槛

| 维度 | 权重 | 最低要求 | 检查重点 |
|---|---:|---:|---|
| Q1 Accuracy | 25 | 15/25 | 定义、公式、算法、架构机制、代码/伪代码、版本相关陈述、性能与复杂度、工程权衡 |
| Q2 Coverage | 20 | 12/20 | 覆盖 Module 定义要求，解释核心概念与机制而非仅列名词，包含工程实践与权衡 |
| Q3 Scope | 15 | 9/15 | 保持已批准 Module 边界，避免无关扩张，不靠扩 Taxonomy 容纳内容 |
| Q4 Structure | 15 | — | 完整模板章节、层级清晰、术语一致、表格/图/代码围栏/公式定界符正确、交叉引用有用 |
| Q5 Evidence | 15 | 9/15 | KA-R 引用与资源记录存在且匹配，来源相关、证据等级适当，Resource Link 一致，无发明/断链 |
| Q6 Maintainability | 10 | — | 版本/时效限定、维护说明、可更新结构、避免不可验证的绝对化断言 |

**验收条件：** 总分 ≥ 80；Q1 ≥ 15；Q2 ≥ 12；Q3 ≥ 9；Q5 ≥ 9；无未解决的 Critical 问题、实质性事实错误、严重引用或许可问题。总分达到 80 不能掩盖某个维度的关键短板。

## 4. 独立审查与整改循环

1. **独立初审：** 阅读完整文档，独立于原 Draft 自评给出六维分数与问题清单（Critical / Major / Minor）。不得照抄或改述原评分。
2. **证据核查：** 优先核查一手论文、官方文档、标准与权威工程来源；不发明来源、URL、基准或技术结论。证据不足时降级表述或明确限定，而不是制造确定性。
3. **整改：** 修复能够用可靠证据解决的问题，包括技术错误、边界、引用、结构、公式/代码与可读性；必要时按 ID 治理规则新增 Resource / Resource Link（不重用 ID、不重复登记）。
4. **第二次独立复审：** 重新从完整文档出发评分与核查，确认达到门槛。
5. **循环上限：** 单篇最多三轮重大整改循环；仍不通过则标记 Blocked 并产出 Handoff，不降低门槛强行完成。
6. **转换与提交：** 通过后按 `Draft → In Review → Accepted → Published` 转换，分别提交 Accepted 与 Published 状态，保留审查记录。

Step 3.6.3 已完成 118 个 Module（含 111 篇原 Draft）的独立 AI 辅助审查、整改与发布；逐篇记录位于 `reports/step-3.6.3-review/individual/`，批次报告位于 `reports/step-3.6.3-review/batches/`。当前 Step 3.6.4 不再重复内容审查，只修复具体集成/维护缺陷。

## 5. 证据与资源规则

- 证据等级：`E1` 一手来源（论文、官方规范/文档、标准）、`E2` 高质量二手来源、`E3` 实践文章/教程。重要技术论断优先由 E1 支撑。
- 正文引用资源时使用 `KA-R-XXXXXX`，资源元数据只存在 `registry/resources.yaml`；资源与节点的关联只存在 `registry/resource_links.yaml`。
- 新增 Resource 前先检索是否已有同标题/同 URL 记录；按当前最大编号顺序分配，不重用历史 ID。
- Resource Link 的 `(resource_id, node_id, link_type)` 必须唯一，端点必须存在；正文引用的每个资源应对应至少一条 Link。
- 证据等级或质量等级不确定时应如实体现在记录中（例如 `KA-R-000006` 的 `quality_level: null` 与“待编辑评估”说明），不得臆造。
- 外部链接可达性默认不在构建时检查（`validation.check_external_urls: false`），以保持离线构建；维护时应人工或通过独立检查更新失效链接。

## 6. 审查记录与审计轨迹

每篇被审查内容至少保留：

- 初审分数、维度分数与问题清单；
- 整改内容与证据变化；
- 第二次独立复审分数与结论；
- 最终是否通过、遗留风险/限制；
- 审查方式声明（独立 AI 辅助审查）与日期；
- 对应 Git 提交（Accepted、Published 分离）。

Step 3.6.3 的汇总记录包括：

- `reports/step-3.6.3-review/individual/KA-N-*.md`（111 篇原 Draft 的逐篇记录）
- `reports/step-3.6.3-review/batches/batch-01.md` 至 `batch-19.md`
- `reports/step-3.6.3-final-review-score-summary.md`
- `reports/step-3.6.3-full-content-publication-report.md`
- `reports/step-3.6.3-publication-log.md`

## 7. 已发布内容的维护

- 已发布正文默认保持稳定；只有发现具体事实错误、失效引用、集成缺陷或治理要求时才修订。
- 修订已发布内容应记录修订摘要、理由与证据，更新 `content_version` 与 `updated_at`/`last_reviewed_at`；较大修订需重新走独立审查。
- 不通过修改生成 HTML 来修补正文；所有修改回到 Markdown/YAML 源后重新构建。
- Markdown 表格必须使用标准 GFM 表头与 `|---|---|` 分隔行；V5 在源校验阶段拦截缺失分隔行或列数不一致的表格，V6 再拦截生成 HTML 中带原始竖线的纯文本表格段落。
- 每轮重要变更后重新运行三模式校验、全量 pytest 与固定日期 Production 构建，核对 HTML SHA-256 与搜索/导航/内部链接；涉及渲染或导航时还需在真实浏览器中抽检不同文章与嵌套路径的 TOC 跳转和表格显示。
- 质量门槛、状态机或证据规则的修改属于治理变更，需在 `governance/` 中形成明确决策记录，不得在普通内容提交中悄悄改变。
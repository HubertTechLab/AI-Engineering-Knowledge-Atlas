# Step 3.6.2 Batch 9 生产阻断与 Handoff 记录

日期：2026-12-16

## 触发原因

按 Backlog 顺序 49–54 尝试生产 KA-N-000075/079/080/083/084/077 六篇 Draft 后，全量验证通过 development/validation，但 production 构建触发 V6-artifact 非发布内容泄漏检查：

- `non-publishable content title leaked into an article: 算子工程`
- `non-publishable content title leaked into an article: 并行计算`
- `non-publishable content title leaked into an article: 分布式训练系统`

原因是这些 Missing 模块的规范标题是常见工程术语，已出现在现有 Published 正文中。模块一旦转为 Draft，就进入 `excluded_titles`，而现有已发布正文无法在不修改 Published 正文的前提下移除这些词。

## 处置

- 已回退本次 Batch 9 提交（保留 Batch 8 提交 `0c4c0b1`），确保工作树与验证恢复绿色。
- 未修改任何 Published 正文、Schema、Taxonomy 或 Canonical ID。
- pytest 恢复为 213 passed；development/validation/production 三模式均 PASSED。

## Handoff 条件

当前规则要求“Production 不泄漏 Draft 标题”与“不得修改 Published 正文”同时成立，但后续若干通用命名的模块在转为 Draft 后必然与已有 Published 正文撞词，无法同时满足。需要人工决策以下之一：

1. 为这类标题增加经过治理的精确匹配/术语白名单规则；或
2. 允许对已发布正文做最小化术语消歧修改；或
3. 调整相关模块的规范标题（当前受 Canonical ID/Title 治理约束）。

在人工决策前，继续生产这些节点会阻塞全量质量门槛，因此按任务书 Handoff 机制停止自动批次生产。


## 解决状态

- 状态：已解决（2026-12-17）
- 依据：Governance Decision D-29（见 `governance/decision-d-29-title-collision-allowlist.md`）。
- 处置：新增专用 Title Collision Allowlist 与严格语义校验；V6 仅在已批准、精确匹配且明确许可的 Published 文档范围内豁免通用术语碰撞，其余泄漏检查保持不变。
- 复验：全量 pytest 223 passed；development / validation / production 三模式 V1–V6 校验及构建均为 PASSED；既有 Published 正文未修改。
- 后续：恢复 Batch 9（Backlog 顺序 49–54）生产。

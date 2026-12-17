# Step 3.6.2 Batch 11 生产前治理冲突与 Handoff 报告

日期：2026-12-17

## 当前进度

- D-29 已登记并实现；专项测试 10 passed，全量 pytest 223 passed，V1–V6 三模式 PASSED。
- Batch 9 已按 D-29 恢复完成并提交：Backlog 49–54，6 篇 Draft，Registry 1.9.0。
- Batch 10 已完成并提交：Backlog 55–60，6 篇 Draft，Registry 1.10.0。
- 当前 Module 内容状态：Published 7 / Draft 60 / Missing 51；Resources 69；Resource Links 274；Git 工作树干净（本报告提交后）。

## Handoff 触发原因

按 Backlog 继续进入 Batch 11（顺序 61–66）前，对剩余 51 个 Missing Module 的规范标题与 10 篇 Published 文档（7 Module + 3 Topic）正文做精确字符串扫描，发现除 D-29 已批准的 3 条记录外，还有 **17 个未发布规范标题**会在转为 Draft 后触发 V6 `non-publishable content title leaked into an article`。

其中 Backlog 顺序 66 的 `KA-N-000009`（数学与统计）是 Batch 11 的第 6 篇，将在转为 Draft 后与 Published 文档 `KA-N-000030`、`KA-N-000066`、`KA-N-000117` 的既有正文发生术语碰撞。D-29 第 2.2 节明确禁止自动批准新发现的碰撞，且要求每条异常绑定明确许可的 Published 文档与书面理由；在未获人工批准前，不能自行把以下候选写入 Allowlist，也不能修改 Published 正文、规范标题或弱化 V6。

## 已验证的碰撞候选（需人工决策）

| Backlog 顺序 | 未发布 Node ID | 精确标题 | 出现该标题的 Published 文档 Node IDs |
|---:|---|---|---|
| 66 | KA-N-000009 | 数学与统计 | KA-N-000030, KA-N-000066, KA-N-000117 |
| 67 | KA-N-000010 | 优化 | KA-N-000026, KA-N-000030, KA-N-000050, KA-N-000066, KA-N-000076, KA-N-000103, KA-N-000129 |
| 70 | KA-N-000013 | 深度学习基础 | KA-N-000050, KA-N-000117 |
| 72 | KA-N-000015 | 软件工程 | KA-N-000026 |
| 73 | KA-N-000016 | 系统与计算 | KA-N-000076, KA-N-000129 |
| 77 | KA-N-000020 | 数据库与数据系统 | KA-N-000030, KA-N-000128 |
| 86 | KA-N-000099 | 运动规划 | KA-N-000103 |
| 87 | KA-N-000100 | 机器人控制 | KA-N-000050 |
| 88 | KA-N-000101 | 操作与灵巧交互 | KA-N-000103 |
| 89 | KA-N-000102 | 具身智能 | KA-N-000050, KA-N-000103 |
| 90 | KA-N-000104 | 机器人基础模型 | KA-N-000103 |
| 91 | KA-N-000105 | 机器人学习 | KA-N-000103 |
| 93 | KA-N-000107 | 仿真与 Sim-to-Real | KA-N-000103 |
| 102 | KA-N-000116 | 工业数据与时序 AI | KA-N-000117 |
| 104 | KA-N-000119 | 工业异常检测 | KA-N-000117 |
| 109 | KA-N-000124 | 工业边缘 AI | KA-N-000117 |
| 110 | KA-N-000125 | 工业 AI 集成 | KA-N-000117 |

## 请求的决策

请人工批准为上述 17 条已验证的通用术语碰撞建立 D-29 异常记录（逐条确认精确标题与许可 Published 文档集合），或给出其他不修改 Published 正文、不扭曲知识地图术语体系的处理方式。获批后可先补充 Allowlist 记录与回归校验，再从 Batch 11 顺序 61 恢复连续生产。

在获得决策前，按任务书第 11 节与 D-29 第 5 节停止自动批次生产。


## Resolution

Resolved by D-30 (2026-12-17): all 17 mappings approved and registered as KA-TC-000004–KA-TC-000020. Autonomous Batch 11 production resumed from Backlog sequence 61–66, including KA-N-000009 at sequence 66. See `governance/decision-d-30-batch11-title-collision-approval.md` and `reports/step-3.6.2-d-30-title-collision-implementation.md`.

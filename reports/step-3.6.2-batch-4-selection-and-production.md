# Step 3.6.2 Batch 4 — Selection & Production Report

日期：2026-12-16  
模式：本地 Agent 自主生产；所有内容仍为 Draft / Not Reviewed / 0.1.0。

## 1. 选择结果与理由

| Backlog 顺序 | Canonical ID | Module | Depth | 内容路径 | 字符数 | 选择理由 |
|---:|---|---|---|---|---:|---|
| 19 | KA-N-000035 | 长时运行与有状态 Agent（Long-running & Stateful Agents） | Applied | `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000035.md` | 2474 | Backlog 顺序 19；长时有状态执行是记忆与运行时的下游综合，工程缺口明确。 |
| 20 | KA-N-000036 | 人机交互与协同（Human-Agent Interaction） | Applied | `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000036.md` | 2564 | Backlog 顺序 20；补齐高风险 Agent 的人类监督与交互协作机制。 |
| 21 | KA-N-000041 | AI 应用部署（AI Application Deployment） | Applied | `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000041.md` | 2627 | Backlog 顺序 21；承接 AI 应用后端，补齐交付、模型服务与发布运维。 |
| 22 | KA-N-000042 | AI 产品工程（AI Product Engineering） | Applied | `tracks/01-1-ai-applications-agent-systems/modules/KA-N-000042.md` | 2475 | Backlog 顺序 22；将评测与交互落回产品决策和反馈闭环。 |
| 23 | KA-N-000061 | 预训练（Pre-training） | Specialized | `tracks/02-1-llm-algorithms-post-training/modules/KA-N-000061.md` | 2496 | Backlog 顺序 23；进入大模型算法主线，预训练是后训练与推理的上游基础。 |
| 24 | KA-N-000062 | 训练数据工程（Training Data Engineering） | Core | `tracks/02-1-llm-algorithms-post-training/modules/KA-N-000062.md` | 2606 | Backlog 顺序 24；数据工程决定预训练与后训练可复现性，与预训练成对建设。 |

## 2. 顺序与边界说明

按 Backlog 顺序 19–24 选取，先完成 01.1 应用/Agent 工程剩余高优先级节点（长时运行、人机协同、部署、产品工程），再进入 02.1 大模型算法主线（预训练、训练数据工程），复用既有资源，无新增 Resource。

所有正文遵循 Module Template V1.0 的 10 节结构，包含行内 `[KA-R-xxxxxx]` 引用、§7 资源表与证据对照；未修改既有 Published 正文、Taxonomy、Schema 或发布边界。

## 3. Resources 与 Resource Links 增量

- 新增 Resources：0 条（无）。
- 新增 Resource Links：23 条（KA-RL-000135, KA-RL-000136, KA-RL-000137, KA-RL-000138, KA-RL-000139, KA-RL-000140, KA-RL-000141, KA-RL-000142, KA-RL-000143, KA-RL-000144, KA-RL-000145, KA-RL-000146, KA-RL-000147, KA-RL-000148, KA-RL-000149, KA-RL-000150, KA-RL-000151, KA-RL-000152, KA-RL-000153, KA-RL-000154, KA-RL-000155, KA-RL-000156, KA-RL-000157）。
- 资源复用遵循“先查重、再新增”：复用已有资源时不重复登记；所有新增 URL 在登记前执行可达性检查，检查通过后在 `last_verified_at` 记录日期。

| 新 Resource | 标题 | 类型/等级 | URL |
|---|---|---|---|

## 4. 验证记录

全量 pytest、V1–V6 三模式与独立输出目录 HTML 构建验证记录见提交说明。

## 5. 后续

本批完成后按 Backlog 自动进入下一批；不触发发布审批，不创建 Release Record 或 Git Tag。

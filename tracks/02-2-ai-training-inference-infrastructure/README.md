# 02.2 — AI 训练与推理系统 / Infra（AI Training & Inference Infrastructure）

[← 返回知识地图首页](../../README.md)

**Canonical ID：** `KA-N-000006`
**Module 数量：** 19

本 Track 覆盖支撑 AI 工作负载的硬件、编程模型、并行与分布式系统、推理服务与平台工程，不限于大模型场景。

本文件是导航入口，分类与名称以 `registry/nodes.yaml` 为权威来源；修改分类请改 Registry 并记录 Taxonomy Event，不要只改本文件。

## Module 索引

| Display Code | Module | Canonical ID | 正文状态 |
|---|---|---|---|
| 02.2.01 | [AI 硬件与加速器（AI Hardware & Accelerators）](modules/KA-N-000075.md) | `KA-N-000075` | Published（1.0.1） |
| 02.2.02 | [GPU 编程（GPU Programming）](modules/KA-N-000076.md) | `KA-N-000076` | Published（1.0.0） |
| 02.2.03 | [算子工程（Kernel Engineering）](modules/KA-N-000077.md) | `KA-N-000077` | Published（1.0.1） |
| 02.2.04 | [AI 编译器与图优化（AI Compiler & Graph Optimization）](modules/KA-N-000078.md) | `KA-N-000078` | Published（1.0.1） |
| 02.2.05 | [并行计算（Parallel Computing）](modules/KA-N-000079.md) | `KA-N-000079` | Published（1.0.1） |
| 02.2.06 | [分布式训练系统（Distributed Training Systems）](modules/KA-N-000080.md) | `KA-N-000080` | Published（1.0.1） |
| 02.2.07 | [高速互联与网络（High-speed Interconnect & Networking）](modules/KA-N-000081.md) | `KA-N-000081` | Published（1.0.1） |
| 02.2.08 | [分布式系统工程（Distributed Systems Engineering）](modules/KA-N-000082.md) | `KA-N-000082` | Published（1.0.1） |
| 02.2.09 | [训练框架与运行时（Training Frameworks & Runtime）](modules/KA-N-000083.md) | `KA-N-000083` | Published（1.0.1） |
| 02.2.10 | [训练性能优化（Training Performance Optimization）](modules/KA-N-000084.md) | `KA-N-000084` | Published（1.0.1） |
| 02.2.11 | [AI 存储与数据系统（AI Storage & Data Systems）](modules/KA-N-000085.md) | `KA-N-000085` | Published（1.0.1） |
| 02.2.12 | [推理架构（Inference Architecture）](modules/KA-N-000086.md) | `KA-N-000086` | Published（1.0.0） |
| 02.2.13 | [大模型推理优化（LLM Inference Optimization）](modules/KA-N-000087.md) | `KA-N-000087` | Published（1.0.1） |
| 02.2.14 | [推理服务与调度（Inference Serving & Scheduling）](modules/KA-N-000088.md) | `KA-N-000088` | Published（1.0.1） |
| 02.2.15 | [推理解耦（Inference Disaggregation）](modules/KA-N-000089.md) | `KA-N-000089` | Published（1.0.1） |
| 02.2.16 | [AI 基础设施可观测性（AI Infrastructure Observability）](modules/KA-N-000090.md) | `KA-N-000090` | Published（1.0.1） |
| 02.2.17 | [基础设施可靠性与安全（AI Infrastructure Reliability & Security）](modules/KA-N-000091.md) | `KA-N-000091` | Published（1.0.1） |
| 02.2.18 | [AI 平台与云工程（AI Platform & Cloud Engineering）](modules/KA-N-000092.md) | `KA-N-000092` | Published（1.0.1） |
| 02.2.19 | [资源管理与成本优化（AI Resource Management & Cost Optimization）](modules/KA-N-000093.md) | `KA-N-000093` | Published（1.0.1） |

## 目录说明

- `modules/{canonical-id}.md`：Module 主文档，按 Canonical ID 命名。
- Topic 文档统一放在仓库根目录 `topics/{module-canonical-id}/` 下，不放在 Track 目录内。

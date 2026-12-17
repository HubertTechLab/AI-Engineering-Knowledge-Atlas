# 04 — Cross-domain Knowledge Index

**性质：** 横向索引层，不是第八个 Track，也不计入 118 个 Module。

## 作用

为跨领域的共同主题提供横向入口。例如「量化」同时涉及模型压缩与推理优化，「多模态对齐」同时涉及表示学习与模型训练。索引只提供关联入口，**不复制内容，也不新建节点身份**。

## 规则

1. 索引中的主题必须指向已存在的 Canonical Node ID。
2. 跨领域归属通过 Relationship 与 Tags 表达，不给节点增加第二个 `parent_id`。
3. 同名概念不必然合并：Embedding 的数学基础、RAG 中的文本向量与多模态表示是不同对象，应分别关联。
4. 索引不产生新的 Taxonomy Event，除非确实新增或调整了节点。

## 标签组（草案）

| 标签组 | 典型标签 |
|---|---|
| AI Paradigms | Generative AI、Agentic AI、Predictive AI |
| Model Architecture | Transformer、MoE、Diffusion、SSM |
| Learning Paradigms | Supervised Learning、Self-supervised Learning、RL |
| Data | Synthetic Data、Data Curation、Data Quality |
| Multimodal | Vision、Audio、Video、3D、Spatial |
| Computing | GPU、Distributed Computing、Parallel Computing |
| Engineering | Serving、Deployment、Optimization、Observability |
| System Architecture | RAG、Multi-Agent、Microservices、Distributed Systems |
| Application | Robotics、Autonomous Driving、Industrial AI |
| Evaluation | Benchmark、Reliability、Safety、Performance |

标签组目前是草案，尚未进入 Registry。正式启用前需要确定标签的存储位置（Node `tags` 字段）与校验规则，避免与 `keywords` 混用。

## 主要交叉归属示例

| 知识主题 | 主归属 | 关联方向 |
|---|---|---|
| Transformer Architecture | KA-N-000044 | KA-N-000059 |
| RAG | KA-N-000030 | KA-N-000031、KA-N-000032 |
| Quantization | KA-N-000069 | KA-N-000087 |
| GPU Kernel | KA-N-000077 | KA-N-000076、KA-N-000078 |
| Multimodal Alignment | KA-N-000051 | KA-N-000071 |
| World Models | KA-N-000054 | KA-N-000108 |
| VLM | KA-N-000050 | KA-N-000096、KA-N-000103 |
| VLA | KA-N-000103 | KA-N-000050、KA-N-000104、KA-N-000105 |
| Reinforcement Learning | KA-N-000066 | KA-N-000105 |
| Industrial Anomaly Detection | KA-N-000119 | KA-N-000012、KA-N-000049、KA-N-000117 |

## 状态

当前未生成独立索引产物。跨领域关联由 `registry/relationships.yaml` 的正式关系与各 Module / Topic 正文中的交叉引用表达；本目录只保留索引设计说明，不手工维护第二份节点清单。
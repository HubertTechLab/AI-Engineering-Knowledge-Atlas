# Governance Decision D-29 — Non-publishable Title Collision Handling

- 决策编号：D-29
- 状态：已批准并实施（2026-12-17）
- 适用范围：V6 Artifact 校验中，未发布 Module 规范标题与既有 Published 正文中的通用技术术语发生精确碰撞的情形。

## 决策内容

采用受治理、范围严格受限的 Title Collision Allowlist，区分正常通用技术术语与真实的未发布内容泄漏。不修改既有已发布正文、不重命名知识节点、不变更 Canonical ID / Display Code / Taxonomy Baseline / Node Specification，也不弱化 V6 对未发布正文内容（标题、摘要及其他被禁止字段）的检测。

## 规则

1. 专用登记表为 `registry/title_collision_allowlist.yaml`，Schema 为 `schemas/title_collision.schema.json`，语义校验位于 `build/validators/collision_validator.py`。
2. 每条异常记录必须包含 `collision_id`、`unpublished_node_id`、`exact_title`、`permitted_published_node_ids`、`rationale`、`evidence_or_context`、`approved_status`、`created_at`、`decision_reference`。
3. 异常仅绑定一个精确的未发布 Node ID、一个精确标题字符串以及明确列出的 Published 文档 Node ID；仅在明确许可的 Published 文档正文中豁免。
4. 不支持通配符、正则、部分字符串匹配、全局标题抑制或自动批准；不允许的匹配及许可范围之外的碰撞继续报错。
5. 真实未发布文章标题、摘要或其他受禁内容泄漏仍由既有 V6 检查阻断；既有 D-13、D-14、D-17、D-19 及 D-20–D-28 不变。

## 已验证的初始碰撞登记

- `KA-TC-000001`：`KA-N-000077` / `算子工程`，许可文档 `KA-N-000076`、`KA-N-000129`。
- `KA-TC-000002`：`KA-N-000079` / `并行计算`，许可文档 `KA-N-000076`、`KA-N-000129`。
- `KA-TC-000003`：`KA-N-000080` / `分布式训练系统`，许可文档 `KA-N-000066`、`KA-N-000076`。

未登记的候选不作为异常处理。

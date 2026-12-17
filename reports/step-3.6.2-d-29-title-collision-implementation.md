# D-29 Title Collision Allowlist 实施与验证报告

日期：2026-12-17

## 实施范围

- 新增治理登记表、JSON Schema 与语义校验器，记录必须精确绑定未发布 Node ID、精确标题、许可 Published 文档 Node ID 及理由证据；拒绝通配符、正则、部分匹配、全局抑制和未批准记录。
- V6 对每个 `<article data-node-id="...">` 正文块检查未发布标题；仅当记录 Approved 且 decision_reference 为 D-29、未发布节点与精确标题匹配、且文章节点在 `permitted_published_node_ids` 中时豁免。范围外碰撞、未登记标题及真实未发布文章/锚点泄漏仍报错。
- 登记三条已验证碰撞：KA-TC-000001（KA-N-000077 算子工程 → KA-N-000076/000129）、KA-TC-000002（KA-N-000079 并行计算 → KA-N-000076/000129）、KA-TC-000003（KA-N-000080 分布式训练系统 → KA-N-000066/000076）。
- 既有 Published 正文、Taxonomy Baseline、Canonical ID / Display Code、Node Registry Schema 及既有治理决策均未修改；未创建 Release Record 或 Tag。

## 验证结果

- 专项测试：`pytest build/tests/test_collision_allowlist.py -q` → 10 passed。
- 全量测试：`pytest build/tests -q` → 223 passed。
- 三模式校验：development / validation / production 的 V1–V6 校验均 PASSED（0 ERROR / 0 CRITICAL）。
- 构建验证：development 与 production 构建均 PASSED（V6 ERROR 0）；production 构建保持仅发布 7 篇 Published 内容，Draft 与未发布内容未泄漏。
- 既有 D-13/D-14/D-17/D-19 可见性与 taxonomy 测试随全量回归通过。

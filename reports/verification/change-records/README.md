# Change Records — 工作包变更记录

本目录保存每个完整工作包的简短变更记录，规则见 [governance/repository-change-verification-protocol.md](../../governance/repository-change-verification-protocol.md) 第 7 节。

## 命名

`YYYY-MM-DD-<slug>.md`，例如 `2026-12-17-rcvp-introduction.md`。按文件名顺序即时间顺序；不覆盖既有记录。

## 必含内容

1. 工作包目标与变更范围（文件或 Canonical ID）；
2. 修改前基线（HEAD、工作树状态，引用 `reports/verification/verification-ledger.yaml` 中的基线标识）；
3. 执行的验证级别与结果（引用台账条目 `id`）；
4. 构建哈希（如有重建）；
5. 未解决问题与风险；
6. 哪些旧验证仍然有效、哪些已标记为 `Stale`。

详细的阶段审计报告仍按既有惯例放在 `reports/step-*.md`，本目录只记录与验证协议相关的简短记录。

## 约束

- 不写入本机绝对路径、个人邮箱、账户名或凭证；
- 记录中的命令使用仓库相对路径；
- 记录一旦提交不得改写；如需补充，新增一份记录并说明取代关系。

## 索引

| 日期 | 记录 | 工作包 |
|---|---|---|
| 2026-12-17 | [2026-12-17-rcvp-introduction.md](2026-12-17-rcvp-introduction.md) | 引入 Repository Change Verification Protocol |
| 2026-12-17 | [2026-12-17-html-navigation-table-fix.md](2026-12-17-html-navigation-table-fix.md) | 修复 HTML 章节导航与表格渲染、补齐回归测试、重建规范产物并同步 Public Export |
| 2026-12-17 | [2026-12-17-standalone-mermaid-rendering-fix.md](2026-12-17-standalone-mermaid-rendering-fix.md) | 修复 Standalone HTML Mermaid 流程图渲染、补齐校验与测试、重建规范产物并同步 Public Export |
| 2026-12-17 | [2026-12-17-ascii-art-diagrams-to-mermaid.md](2026-12-17-ascii-art-diagrams-to-mermaid.md) | 将已发布内容字符画/制表符流程图转换为 Mermaid、补齐防回归测试、重建规范产物并同步 Public Export |

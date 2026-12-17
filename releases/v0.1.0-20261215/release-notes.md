# AI 工程知识地图 v0.1.0-20261215（归档候选）

> 这是一个**归档候选（candidate）**，不是对外发布的正式 Release。
> 归档目的：为当前 Production 产物留下不可变证据，防止再次发生产物被覆盖后无法追溯的情况（D-25）。

- **版本类型：** preview（Atlas 0.1.0）
- **归档日期：** 2026-12-15
- **构建 ID：** `production-0.1.0-20261215T135900Z`
- **构建时间：** 2026-12-15T13:59:00Z
- **文件：** `AI-Engineering-Knowledge-Atlas.html`（349 251 字节）
- **HTML SHA-256：** `16fe1849db487999bab69684a304d57be2888811d328a6ac95348a74b8953c78`

## 1. 内容覆盖范围

| 项 | 数量 |
|---|---|
| 已发布 Module | 7 / 118 |
| 已发布 Topic | 3 / 3 |
| 已发布文档合计 | 10 |
| 未发布 Module（仅有分类元数据） | 111 |

本版**不是完整知识地图**。未发布节点在导航中显示为灰色，搜索命中时标注“内容尚未发布”，且不提供正文链接。

## 2. 内容版本

十篇文档均为 `content_version: 1.0.0`、`content_status: Published`，审查依据为 Phase A 独立模型复审（非人类同行评审）。

## 3. Taxonomy

- `taxonomy_version: 1.1`；1 Domain / 7 Track / 118 Module / 3 Topic = 129 节点。
- 本版未新增或删除任何节点。

## 4. 已验证的运行环境

| 环境 | 结论 |
|---|---|
| Chrome Desktop / Windows 11 | 已验证（打开、导航、搜索、Topic 锚点、控制台、离线） |
| Edge / Firefox / Safari | 见 `browser-verification.json`；未实测者标为 Not Yet Evaluated |

## 5. 已知限制

- 不提供加密包（D-24：加密继续推迟）。
- 覆盖率约 8.3%，仅限已发布十篇。
- 移动端视口未验证。
- 未创建 Git Release Tag、未对外投递。

## 6. 校验方式

```text
sha256sum -c SHA256SUMS.txt                                             # Linux / macOS
Get-FileHash .\AI-Engineering-Knowledge-Atlas.html -Algorithm SHA256    # Windows PowerShell
```

## 7. 身份说明

本条目在 `releases/index.json` 中 `status: candidate`。它记录的是 Step 3.5.5 Phase B 的 Production Pilot 产物，**不得被追认或表述为已正式发布的版本**。
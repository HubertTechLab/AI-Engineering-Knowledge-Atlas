# AI 工程知识地图 v0.1.0-20261216（归档候选）

> 这是一个**归档候选（candidate）**，不是对外发布的正式 Release。
> 归档目的：记录 D-28 之后与当前配置完全一致的干净候选构建，保留不可变证据并供 Release Gate 校验（D-25）。

- **版本类型：** preview（Atlas 0.1.0）
- **归档日期：** 2026-12-16
- **构建 ID：** `production-0.1.0-20261216T071000Z`
- **构建时间：** 2026-12-16T07:10:00Z
- **文件：** `AI-Engineering-Knowledge-Atlas.html`（349 251 字节）
- **HTML SHA-256：** `160d7b04d4a9bef3580c5ef2221491b5fecfcce428a1fa3a0a16521ba121b33c`

## 1. 版本映射

| 版本标识 | 值 |
|---|---|
| Atlas Version | 0.1.0（preview） |
| Registry Version | **1.1.0**（D-28：由 1.0.0 升版，MINOR） |
| Taxonomy Version | 1.1 |
| Roadmap Version | 1.1 |
| Node Specification Version | 1.1 |
| Registry Schema Version | 1.0 |
| Content Template Version | 1.0 |
| Node Record Version | 1.0.0 |

## 2. 内容覆盖范围

| 项 | 数量 |
|---|---|
| 已发布 Module | 7 / 118 |
| 已发布 Topic | 3 / 3 |
| 已发布文档合计 | 10 |
| 未发布 Module（仅有分类元数据） | 111 |

本版**不是完整知识地图**。未发布节点在导航中显示为灰色，搜索命中时标注“内容尚未发布”，且不提供正文链接。

## 3. 内容版本

十篇文档均为 `content_version: 1.0.0`、`content_status: Published`，审查依据为 Phase A 独立模型复审（非人类同行评审）。

## 4. 新增与修改内容

- 正文与上一候选 `v0.1.0-20261215` **完全相同**，未新增或修改任何已发布文档。
- 本候选为 D-28 之后的干净重建：Manifest v2 的 `registry_version` 由 `1.0.0` 更新为 `1.1.0`，`build_date` / `build_id` 更新为 2026-12-16 的构建身份。

## 5. Taxonomy 变化

- 无 Taxonomy 变化：`taxonomy_version: 1.1`；1 Domain / 7 Track / 118 Module / 3 Topic = 129 节点。
- D-28 的 Registry Version 升版不是 Taxonomy 变更，也不由 `taxonomy_version` 推导。

## 6. 已验证的运行环境

| 环境 | 版本 | 结论 |
|---|---|---|
| Chrome Desktop / Windows 11 | 158.0.8127.38 | 已验证（打开 file://、导航、搜索、Topic 锚点、控制台 0 消息、离线） |
| Edge Desktop / Windows 11 | 158.0.4370.61 | 已验证（无头渲染截图，中文排版正常） |
| Firefox Desktop | — | **Not Yet Evaluated**（本机未安装，不得推断为已兼容） |
| Safari macOS | — | **Not Yet Evaluated**（需要 macOS 主机，不得推断为已兼容） |

## 7. 已知限制

- 不提供加密包（D-24：加密继续推迟；当前默认未加密 ZIP）。
- 覆盖率约 8.3%，仅限已发布十篇。
- 移动端视口未验证。
- Firefox、Safari 尚未实测，不声明为已支持。
- 本条目是候选归档（`status: candidate`），未创建 Git Release Tag、未创建正式 Release Record、未对外投递。

## 8. 升级与旧版本处理

- 新版本发布后请删除旧文件再解压新包，避免同目录混放多版本导致打开旧版。
- 本候选不替代或修改历史归档 `v0.1.0-20261215`；历史归档只增不改（D-25）。

## 9. 校验方式

```text
sha256sum -c SHA256SUMS.txt                                             # Linux / macOS
Get-FileHash .\AI-Engineering-Knowledge-Atlas.html -Algorithm SHA256    # Windows PowerShell
```

## 10. 身份说明

本条目在 `releases/index.json` 中 `status: candidate`，`identity` 为 P7-B 干净候选构建（D-28 `registry_version: 1.1.0`），**不得被追认或表述为已正式发布的版本**。
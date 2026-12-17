# AI 工程知识地图 {{VERSION}}

> 模板（D-22 / D-26）。发布时复制本文件，替换 `{{...}}` 占位符，删除不适用的行。

- **版本类型：** {{PREVIEW | STABLE | HOTFIX}}
- **发布日期：** {{YYYY-MM-DD}}
- **构建 ID：** {{BUILD_ID}}
- **文件：** `{{ZIP_FILENAME}}`（{{ZIP_BYTES}} 字节）
- **HTML SHA-256：** `{{HTML_SHA256}}`
- **ZIP SHA-256：** `{{ZIP_SHA256}}`

## 1. 内容覆盖范围

| 项 | 数量 |
|---|---|
| 已发布 Module | {{N}} / 118 |
| 已发布 Topic | {{M}} / 3 |
| 未发布 Module（仅有标题与分类信息） | {{K}} |

本版**不是完整知识地图**。未发布节点在导航中显示为灰色，搜索命中时标注“内容尚未发布”，且不提供正文链接。这是刻意的隔离，不是故障。

## 2. 新增与修改内容

- {{模块或 Topic 列表，附 Canonical ID 与 content_version}}

## 3. Taxonomy 变化

- {{无 / 具体变化，附 taxonomy_version}}

## 4. 已验证的运行环境

| 环境 | 版本 | 结论 |
|---|---|---|
| {{Chrome / Windows}} | {{...}} | {{已验证 / 未评估}} |

未列出的环境一律视为 **Not Yet Evaluated**，不得推断为已兼容。

## 5. 已知限制

- {{例如：不提供加密包；覆盖率；仅桌面视口验证}}

## 6. 升级与旧版本处理

- 直接删除旧版文件，下载本版；不要在同一目录保留多个版本。
- 本版不替代任何历史归档，历史归档只增不改。

## 7. 校验方式

```text
sha256sum -c SHA256SUMS.txt          # Linux / macOS
Get-FileHash .\AI-Engineering-Knowledge-Atlas.html -Algorithm SHA256   # Windows PowerShell
```
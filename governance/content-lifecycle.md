# 内容生命周期

**状态：** 生效（对应 Content Governance V1.0）
**权威范围：** Module / Topic 内容状态

## 状态定义

| 状态 | 含义 | 可进入正式发布 |
|---|---|---|
| Draft | 编写与资料整理中 | 否 |
| In Review | 审核中 | 否 |
| Accepted | 通过质量验收 | 是，进入下一次 Release |
| Published | 已包含在某个正式 Release | 是 |
| Needs Review | 可能过期或存在风险，需重新核验 | 按风险决定 |
| Superseded | 已被新内容替代 | 否，保留历史 |

## 规则

1. Accepted 是质量状态，Published 是发布状态，两者不可混用。
2. 内容状态只写在 Markdown Frontmatter 的 `content_status`，Registry 不重复维护。
3. Node 的 `status`（Active / Emerging / Deprecated / Merged / Archived）是分类对象生命周期，与内容状态无关。
4. 草稿可以进入开发构建，但不得进入正式发布构建。
5. Superseded 内容保留在仓库中，不删除，并需在 Frontmatter 或正文说明替代对象。

## 变更流程

Draft → In Review → Accepted → Published。发现错误可退回 In Review；已发布内容出现风险时标记 Needs Review，严重问题阻止下一次 Release。
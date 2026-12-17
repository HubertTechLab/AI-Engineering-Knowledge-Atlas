# 发布与版本治理

**状态：** 生效（对应 Content Governance V1.0 / Build Pipeline V1.0）

## 版本对象

| 版本 | 变化条件 |
|---|---|
| Atlas Version | 整体发布版本，语义化 MAJOR.MINOR.PATCH |
| Roadmap Version | 分类结构变化 |
| Registry Schema Version | 数据契约变化 |
| Node Specification Version | 节点规范变化 |
| Registry Version | Registry 数据集变化（Nodes、Relationships、Resources、Resource Links、Taxonomy Events；D-28.2）。影响实际内容或语义的变更须评估升版；纯格式、注释与不影响含义的排版调整不触发；与 Registry Schema Version 独立管理 |
| Content Version | 单个 Module / Topic 正文变化 |

某一 Module 更新不自动升级 Roadmap；分类调整不自动要求所有正文变更。各版本标识独立管理、互不推导（D-20 / D-28.4）。

## 发布门槛

1. 校验 Error 为 0。
2. Critical 内容风险为 0。
3. Warning 已审核并记录处理决定。
4. 内容达到质量门槛并通过人工验收。
5. 生产构建成功，产物通过离线与导航测试。
6. Release Notes、Manifest、SHA-256 完整。
7. 执行 D-21 的 Release Eligibility Gate 并留存逐项证据；门槛项、豁免与未实测平台须如实披露。

## Release 记录

每次正式发布包含：Atlas Version、Roadmap Version、Registry Version、Registry Schema Version、Taxonomy Version、覆盖范围、新增/修改/废弃摘要、Known Issues、构建日期与产物哈希。记录写入 `CHANGELOG.md` 与 Manifest v2（D-22），不写入各 Module 正文。发布归档遵循 D-25（只追加、独立备份）。

## 分发边界

正式产物为单文件 Standalone HTML，随未加密 ZIP 分发包交付（D-23）。当前 Preview 阶段**默认不加密**，不要求用户安装第三方解压工具；加密（D-16）按 D-24 继续延期，不实现密码管理、轮换或恢复机制，也不声称具备 DRM、复制保护或防止二次传播能力。未来如启用本地归档加密，须按 D-24 的条件另行决策并完成实测兼容性验证。Markdown 源文件默认不对外分发。
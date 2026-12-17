# 证据与资源治理

**状态：** 生效（对应 Content Governance V1.0 / Registry Schema V1.0）

## 证据等级（来源性质）

| 等级 | 来源 | 主要用途 |
|---|---|---|
| E1 | 官方文档、标准、原始论文、官方报告 | 核心技术事实、接口规范、算法定义 |
| E2 | 权威教材、系统综述、专业课程 | 基础理论与系统解释 |
| E3 | 高质量技术文章、工程实践报告 | 架构选择与工程经验 |
| E4 | 社区讨论、个人博客、论坛 | 线索、争议与经验补充 |

## 质量等级（编辑推荐价值）

| 等级 | 含义 |
|---|---|
| A | 可靠且技术价值高，可作 Featured 推荐 |
| B | 有用且合理可靠，可作补充材料 |
| C | 入门、范围窄或优先级较低的参考 |

## 规则

1. 关键技术事实优先 E1/E2；E4 不得单独支撑重要技术结论。
2. Evidence Level 与 Quality Level 含义不同，不可相互替代；`quality_level` 允许为空。
3. 资源元数据只写在 `registry/resources.yaml`，资源与节点的关联只写在 `registry/resource_links.yaml`。
4. 资源状态为 Active / Archived / Superseded，不使用 Deprecated。
5. 记录 `last_verified_at`；链接失效属于资源维护问题，不改变内容质量结论。
6. 争议主题区分已验证事实、研究假设与工程经验，并标注合适的 maturity。
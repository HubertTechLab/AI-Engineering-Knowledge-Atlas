# 架构总览

本文说明 AI Engineering Knowledge Atlas 的权威数据、处理管线、校验分层与发布边界，帮助维护者判断一个问题应当在哪一层解决。

## 1. 设计原则

1. **单一权威来源：** 节点身份在 `registry/nodes.yaml`，资源在 `registry/resources.yaml`，语义关系在 `registry/relationships.yaml`，资源关联在 `registry/resource_links.yaml`。任何展示层（Track README、Standalone HTML、搜索索引）都是派生视图。
2. **身份与展示分离：** Canonical ID 永久标识节点；Display Code 用于导航排序与展示；名称、别名与英文名可维护但不得改变 ID。
3. **源与产物分离：** Markdown + YAML 是权威内容；Standalone HTML 是经过校验的可重建阅读产物，不手工编辑。
4. **校验前移：** V1–V5 在构建前检查源数据，V6 在构建后独立检查生成 HTML；Error 或 Critical 阻断构建，Warning 记录但不静默忽略。
5. **离线优先：** HTML 内嵌 CSS、JavaScript 与搜索索引，不依赖 CDN、Web Font、远程 API 或网络请求。
6. **治理边界明确：** Taxonomy Baseline、Canonical ID、Display Code、内容生命周期、质量门槛与 V1–V6 校验语义只能通过治理决策变更。

## 2. 数据层

| 层 | 位置 | 作用 |
|---|---|---|
| 分类元数据 | `registry/taxonomy.yaml`、`registry/taxonomy_events.yaml` | 分类体系版本、状态与结构变更历史 |
| 节点身份 | `registry/nodes.yaml` | Domain / Track / Module / Topic 的身份、层级、定义、范围、别名、关键词、状态 |
| 资源 | `registry/resources.yaml` | 外部论文、文档、课程、教程等元数据与证据等级 |
| 语义关系 | `registry/relationships.yaml` | `Depends-On`、`Related-To`、`Applied-In` 等跨节点关系 |
| 资源关联 | `registry/resource_links.yaml` | 资源对节点的支撑类型、覆盖范围与质量 |
| 内容文档 | `tracks/*/modules/*.md`、`topics/*/*.md` | 正文与 YAML Frontmatter（状态、版本、审查信息） |
| 决策与规则 | `governance/`、`config/` | 生命周期、质量门槛、证据标准、版本语义、构建配置 |
| 数据契约 | `schemas/*.schema.json` | Registry 与 Manifest 的 JSON Schema（Draft 2020-12） |
| 构建与测试 | `build/` | 渲染、组装、校验、发布辅助与 pytest 回归 |

## 3. 内容类型与层级

```text
Domain (KA-N-000001)
└── Track × 7
    └── Module × 118
        └── Topic × 3（仅挂在指定父 Module 下，不是第八个 Track）
```

- 1 个 Domain、7 个 Track、118 个 Module、3 个 Topic，共 129 个 Knowledge Node。
- 每个 Module 有独立文档，路径为 `tracks/<track-dir>/modules/<canonical-id>.md`。
- Topic 文档路径为 `topics/<parent-module-canonical-id>/<topic-canonical-id>.md`。
- 当前 118 个 Module 与 3 个 Topic 全部为 `Published`，共 121 篇内容文档。

## 4. 构建管线

```text
Registry + Markdown/YAML Frontmatter
        │
        ├─ V1 File          必需文件、目录与文档—节点对应
        ├─ V2 Schema        YAML 对 JSON Schema 校验
        ├─ V3 Identity      节点 ID、父子类型、循环、数量基线、Display Code
        ├─ V4 Reference     关系、Resource Link、正文 Canonical ID 与资源引用
        ├─ V5 Content       Frontmatter 契约、状态、占位符、章节契约
        ├─ 标题碰撞检查     生命周期感知的 D-29/D-30 规则
        │
        ├─ 内容选择          按 build mode 的 include/exclude status 决定
        ├─ 渲染              markdown-it-py；Canonical ID 链接化；`sec-<Canonical ID>-<n>` 章节锚点；GFM 表格包裹 `.table-wrap`；Mermaid 构建期内联 SVG
        ├─ 组装              Jinja2；内嵌 CSS/JS/搜索索引；生成导航
        ├─ 输出              HTML + manifest.json + HTML.sha256
        └─ V6 Artifact      独立检查生成物：自包含、索引、锚点与 id 唯一性、逐文章 TOC、未渲染表格、未渲染 Mermaid、泄漏、哈希、Manifest
```

实现位置：`build/scripts/validate.py`（源校验入口）、`build/scripts/build.py`（构建编排）、`build/validators/`（各层校验器）、`build/scripts/render.py`、`build/scripts/mermaid.py` 与 `build/scripts/assemble.py`（渲染与组装）、`build/scripts/release.py`（Manifest 与哈希）。

## 5. 构建模式

| 模式 | 内容范围 | 默认输出路径 | 用途 |
|---|---|---|---|
| `development` | Draft、In Review、Accepted、Published、Needs Review（排除 Superseded） | `dist/dev/AI-Engineering-Knowledge-Atlas.dev.html` | 本地预览未完成内容 |
| `validation` | 与 production 相同的内容范围 | `dist/validation/AI-Engineering-Knowledge-Atlas.validation.html` | 只检查发布边界，不改变规则 |
| `production` | Accepted、Published、Needs Review（排除 Draft、In Review、Superseded） | `dist/AI-Engineering-Knowledge-Atlas.html` | 生成受控阅读产物 |

`validation` 复用 `production` 的内容规则，避免出现第三份可能分歧的状态清单。当前全部内容为 `Published`，三模式的内容集合一致；`development` 与 `production` 仍在产物标识与提示语上保持区别。

## 6. 校验分层与失败等级

| 层 | 关注点 | 阻断方式 |
|---|---|---|
| V1 File | 必需文件、Track 目录、文档命名与节点对应 | Error |
| V2 Schema | Registry 与 Manifest 的结构契约 | Error |
| V3 Identity & Taxonomy | ID 唯一、父子类型、循环、基线数量、Display Code | Error / Critical |
| V4 Reference | 关系与关联端点、自引用、重复、正文引用、资源引用 | Error |
| V5 Content | Frontmatter、合法状态、占位符、Module 章节契约、Markdown 表格结构、Mermaid 语法子集与审查一致性 | Error / Warning |
| 标题碰撞 | 非发布标题与已发布正文的精确碰撞；D-29 allowlist 生命周期感知 | Error（未获例外时） |
| V6 Artifact | 单文件、内嵌资源、搜索索引、锚点与 id 全局唯一性、逐文章 TOC 归属、未渲染表格段落、未渲染 Mermaid 代码块、交叉引用、非发布泄漏、残留标记、Manifest 与 SHA-256 | Error / Warning |

- **Error / Critical：** 阻断构建或发布；不得通过降低规则来“修复”。
- **Warning：** 记录并需审查，不自动阻断。
- **Info：** 提示性信息（例如历史兼容说明），需结合上下文阅读。
- 校验通过只证明结构与边界正确，不替代技术内容正确性审查。

## 7. Standalone HTML 阅读器

HTML 阅读器由 `build/scripts/build.py` 生成，具备以下结构：

- 单文件内嵌 `<style>`、`<script>` 与 `<script type="application/json" id="atlas-search-index">` 搜索索引。
- 左侧/顶部导航按 Track → Module → Topic 层级生成，遵守 D-13 / D-14 / D-19 的公开可见性规则。
- 正文锚点为 Canonical ID；章节锚点为文档全局唯一的 `sec-<Canonical ID>-<n>`（例如 `sec-KA-N-000059-2`），每篇文章的 TOC 仅指向自身正文，内部 `href="#..."` 由 V6 检查目标存在、`id` 全局唯一且 TOC 目标不越界。
- Markdown GFM 表格由渲染器包裹 `.table-wrap` 以支持横向滚动；V5 在源校验阶段拦截缺失表头分隔行或列数不一致的表格，V6 再检查生成 HTML 中不存在残留原始竖线的 `<p>` 段落。
- Mermaid `flowchart` / `graph` 围栏由 `build/scripts/mermaid.py` 在构建期解析为确定性内联 SVG（无脚本、无外部资源）：支持 `LR` / `TD` / `TB`、矩形/圆角/体育场/圆形/菱形/圆柱节点、`-->` / `-.->` / `==>` 边与 `|label|`；长边与回边绕行节点，宽图在容器内横向滚动。V5 拦截超出子集的语法，V6 拦截任何残留的 `<pre><code class="language-mermaid">` 或缺少 SVG 的图。Markdown 源围栏不删除，GitHub 仍可直接原生渲染。已发布内容中原本以 `text` 围栏呈现的字符画/制表符流程图，已逐块转换为语义等价的 Mermaid `flowchart`（共 22 篇内容、23 个代码块；其中一篇拆为 2 幅图、一个访存对比文本块改为 GFM 表格），由构建期渲染为内联 SVG；回归测试禁止已发布内容残留任何非 Mermaid 字符画代码块。
- 搜索索引分 `taxonomy` 与 `content` 两层：Track 元数据进入 taxonomy 层；已发布正文进入 content 层；未发布正文永不进入 Production 索引。
- 文章头部只渲染已批准公开的元数据（状态徽章、Display Code、内容版本、Canonical ID、英文名），不暴露内部审查字段。
- 模板、CSS 与 JS 位于 `build/templates/` 与 `build/assets/`，不依赖外部运行时资源。

## 8. 治理边界

- **Taxonomy Baseline：** 1 Domain / 7 Track / 118 Module / 3 Topic；修改结构需要治理决策与 Taxonomy Event。
- **D-13 / D-14 / D-19：** 生产分类可见性、搜索分层与公开元数据范围。
- **D-20 / D-28：** 版本标识独立管理；Registry Version 对整组 Registry 数据版本化。
- **D-29 / D-30：** 非发布标题碰撞的窄范围 allowlist；当前 20 条记录保留为治理记录，不自动批准新例外。
- **发布边界：** 内容 `Published` 不等于对外 Release；Atlas Version 为 `0.1.0`（preview），正式 Release Record / Git Tag 需要单独决策。
- **加密：** D-16 / D-24 将加密压缩包与密码分发延期；`build/config/production.yaml` 与 `config/atlas.yaml` 均标记 `encrypt_archive: false`，不实现加密或 DRM。
- **授权边界：** 采用 Step 3.6.6 批准的 Split Licensing；仅 `CODE-LICENSE-MAP.md` 精确列出的工程文件适用 Apache License 2.0，知识内容、Registry、治理记录、报告、文档、模板与 Standalone HTML 中的项目原创内容默认 All Rights Reserved；第三方材料遵循原始许可。详见 [license-decision.md](license-decision.md)。
- **变更验证边界：** 所有修改遵循 [Repository Change Verification Protocol](../governance/repository-change-verification-protocol.md)：每次修改执行 L1，每个工作包执行 L2，公开前执行 L3；验证结果记录在 `reports/verification/verification-ledger.yaml`，只对其记录的 Commit 与工作树状态有效，HEAD 改变后即失效。`build/scripts/check_verification_ledger.py` 校验台账结构，CI 同步执行。

## 9. 相关文档

- 数据与目录：[repository-guide.md](repository-guide.md)
- 分类与身份：[taxonomy-and-canonical-id.md](taxonomy-and-canonical-id.md)
- 生命周期与审查：[content-lifecycle-and-review.md](content-lifecycle-and-review.md)
- 构建与测试：[setup-and-build.md](setup-and-build.md)
- HTML 保留政策：[html-artifact-policy.md](html-artifact-policy.md)
- 授权决策：[license-decision.md](license-decision.md)
- 变更验证协议：[Repository Change Verification Protocol](../governance/repository-change-verification-protocol.md)
# AI Engineering Knowledge Atlas - Build Tooling

本目录包含构建与校验程序。**构建产物必须在本地完整生成**，CI 只作为辅助检查。

## 当前已实现（Step 3.6.4）

```text
build/
├── config/
│   ├── development.yaml     开发构建的内容范围配置
│   └── production.yaml      正式发布的内容范围配置
├── validators/
│   ├── common.py            共用类型、配置加载与报告对象
│   ├── file_validator.py    V1 文件校验
│   ├── schema_validator.py  V2 Schema 校验
│   ├── taxonomy_validator.py V3 身份与分类校验
│   ├── reference_validator.py V4 引用校验
│   ├── content_validator.py V5 内容校验
│   └── artifact_validator.py V6 产物校验
├── scripts/
│   ├── validate.py          V1–V5 校验 CLI
│   ├── build.py             构建 CLI（编排全流程）
│   ├── render.py            Markdown → HTML 渲染
│   ├── assemble.py          选择、导航、搜索索引、HTML 组装
│   ├── release.py           Manifest v2、Git provenance 与 SHA-256
│   ├── release_archive.py   只追加发布归档、独立备份与恢复（D-25）
│   ├── package.py           未加密 ZIP 打包 + 双层哈希（D-23）
│   ├── release_gate.py      发布资格门槛检查（D-21）
│   ├── check_repo_hygiene.py 仓库卫生、受控 HTML 与跟踪文件范围检查
│   └── check_verification_ledger.py 验证台账结构与状态有效性检查（变更验证协议）
├── templates/
│   └── index.html.j2        单页阅读器模板
├── assets/
│   ├── css/atlas.css        内嵌样式（无 @import、无 web font）
│   └── js/atlas.js          内嵌脚本（搜索、快捷键、高亮）
└── tests/                   pytest 测试（当前以 `pytest build/tests -q` 实际输出为准）
```

## 发布相关命令（Step 3.5.6）

```powershell
# 1) 构建生产产物（--build-date 固定时间戳，保证可复现）
.\.venv\Scripts\python.exe build\scripts\build.py --mode production --build-date 2026-12-17T00:00:00Z

# 2) 归档（拒绝覆盖同名条目；index.json 只追加）
.\.venv\Scripts\python.exe build\scripts\release_archive.py create --version v0.1.0-20261215 `
    --artifact dist\AI-Engineering-Knowledge-Atlas.html --manifest dist\manifest.json `
    --notes <release-notes.md> --start-here <开始使用.txt> `
    --status candidate --identity "what this entry actually is"

# 3) 校验 / 备份 / 恢复
.\.venv\Scripts\python.exe build\scripts\release_archive.py verify
.\.venv\Scripts\python.exe build\scripts\release_archive.py backup --target ..\releases-backup
.\.venv\Scripts\python.exe build\scripts\release_archive.py restore --backup ..\releases-backup `
    --version v0.1.0-20261215 --to $env:TEMP\atlas-restore

# 4) 打包（拒绝覆盖已存在的 zip）
.\.venv\Scripts\python.exe build\scripts\package.py --release-dir releases\v0.1.0-20261215 `
    --out dist\AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip

# 5) 发布门槛
.\.venv\Scripts\python.exe build\scripts\release_gate.py --version v0.1.0-20261215 `
    --package dist\AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip
```

发布门槛的输出是 `PASS / WARN / FAIL` 三态：`FAIL` 一定非零退出；`WARN` 表示已知限制（例如未实测的浏览器），必须在 Release Notes 中披露。

### Manifest v2（D-22）

`schemas/manifest.schema.json` 是它的契约。与 v1 的差异：

- 版本标识拆开写：`registry_version`、`registry_schema_version`、`taxonomy_version`、`node_specification_version`、`content_template_version`、`roadmap_version`、`atlas_version`，各自只有一个来源（`config/atlas.yaml` 或 `registry/taxonomy.yaml`）。
- 删除了含糊的 `release.schema_version`，避免“同一概念两个字段名”。
- 新增 `content`（已发布文档数、Module/Topic 拆分、未发布 Module 数、`content_version` 分布）与 `provenance`（`git_commit`、`git_dirty`）。
- 构建时用 JSON Schema 校验，字段缺失或类型错误会让构建直接失败。

## 运行

```powershell
# 依赖（一次性）
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 仅校验源文件
.\.venv\Scripts\python.exe build\scripts\validate.py --mode validation

# 构建（三种模式；示例固定日期）
.\.venv\Scripts\python.exe build\scripts\build.py --mode development --build-date 2026-12-17T00:00:00Z
.\.venv\Scripts\python.exe build\scripts\build.py --mode validation  --build-date 2026-12-17T00:00:00Z
.\.venv\Scripts\python.exe build\scripts\build.py --mode production  --build-date 2026-12-17T00:00:00Z

# 测试
.\.venv\Scripts\python.exe -m pytest build/tests -q

# 仓库卫生（受控 HTML、本地绝对路径、凭证模式、跟踪范围）
.\.venv\Scripts\python.exe build\scripts\check_repo_hygiene.py

# 验证台账结构（governance/repository-change-verification-protocol.md）
.\.venv\Scripts\python.exe build\scripts\check_verification_ledger.py
```

中文输出在 PowerShell 下需要 `$env:PYTHONIOENCODING='utf-8'`。

## 管线

```text
Registry + Markdown
   │
   ├─ V1–V5 源校验（复用 validate.run；有 ERROR/CRITICAL 立即中止构建）
   │
   ├─ 选择（两遍）
   │    第一遍：只读 frontmatter 决定纳入/排除
   │    第二遍：仅渲染纳入项 → 被排除文档从不进入渲染器
   │
   ├─ 渲染（markdown-it-py）
   │    Canonical ID → <a class="node-ref">；未纳入构建的节点 → <span class="node-missing">
   │    章节锚点 sec-<Canonical ID>-<n>（文档全局唯一、ASCII 安全）；节点锚点保留 Canonical ID
   │    GFM 表格包裹 .table-wrap；缺失表头分隔行由 V5 拦截，残留纯文本竖线由 V6 拦截
   │
   ├─ 组装（Jinja2）
   │    内嵌 CSS / JS / 搜索索引；无 CDN、无外部字体、无网络调用
   │
   ├─ 输出 dist/<mode>/<name>.html + manifest.json + <name>.html.sha256
   │
   └─ V6 产物校验（独立于 V1–V5，直接检查生成的 HTML）
```

## 三种构建模式

| 模式 | 内容范围 | 输出 |
|---|---|---|
| development | Draft、In Review、Accepted、Published、Needs Review（排除 Superseded） | `dist/dev/AI-Engineering-Knowledge-Atlas.dev.html` |
| validation | 与 production 完全相同的内容范围 | `dist/validation/AI-Engineering-Knowledge-Atlas.validation.html` |
| production | Accepted、Published、Needs Review（排除 Draft、In Review、Superseded） | `dist/AI-Engineering-Knowledge-Atlas.html` |

`validation` 复用 production 的内容规则，只改变输出路径与 mode 标识，避免出现第三份可能分歧的内容状态清单。

## V6 产物校验（十项）

| # | 检查 | 失败等级 |
|---|---|---|
| 1 | 输出目录内恰好一个主 HTML 产物 | Error |
| 2 | `<style>` 与 `<script>` 已内嵌，脚本引用搜索索引与输入框 | Error |
| 3 | 无外部依赖（外链 script/link、CSS @import、远程 url()、远程媒体、fetch、XHR） | Error |
| 4 | 搜索索引：两层分离（taxonomy / content）、条目数一致、id 唯一且属于本构建、未发布条目不得带正文或锚点、不得暴露编辑元数据 | Error |
| 5 | 所有 `<a href="#…">` 锚点存在；`id` 全局唯一；每篇文章 TOC 仅指向自身 `<article>` 内目标；无未渲染 Markdown 表格的纯文本 `<p>` 段落 | Error |
| 6 | 所有交叉引用锚点存在；未链接的节点提及必须在 Registry 内 | Error |
| 7 | 非发布节点的 id / 标题 / 正文没有泄漏成 article | Error |
| 8 | 无残留构建标记（`{{`、`{%`、TODO、FIXME 等） | Error |
| 9 | UTF-8 可解码、`<!DOCTYPE html>`、`lang="zh-CN"`、charset、闭合标签、体积合理 | Error / Warning |
| 10 | Manifest 与产物 SHA-256、文件名、mode、版本、覆盖面一致；sidecar 一致 | Error / Warning |

## 可复现构建

- `--build-date` 固定时间戳；未提供时读取 `SOURCE_DATE_EPOCH`，再退回当前 UTC 时间。
- `build_id = {mode}-{atlas_version}-{YYYYMMDDTHHMMSSZ}`，不含随机量。
- 固定 `--build-date` 后，同一输入重复构建产出字节级相同的 HTML 与相同 SHA-256（已有测试覆盖）。

## 内容边界（Governance 已决策）

以下四项已由 D-13 至 D-16 明确，不再属于待决事项：

| 决策 | 结论 | 实现位置 |
|---|---|---|
| **D-13 生产产物的分类可见性** | 生产产物展示公开分类结构，包含全部 Active Module 的标题，即使其正文尚未发布；未发布**内容**不暴露 | `build_track_view` 过滤 `ELIGIBLE_STATUSES`；导航中无正文者渲染为 `.nav-missing` |
| **D-14 生产搜索范围** | 搜索分两层：`layer: taxonomy`（名称、英文名、别名、Display Code，分类描述写入独立的 `summary` 字段）与 `layer: content`（已发布标题与正文，写入 `text`）。Draft 等未发布正文永不进入生产索引；无正文的节点结果标注"内容尚未发布"且不可点击 | `build_search_entries`；`atlas.js`；V6 `_check_entry_layers` |
| **D-15 引用无正文节点** | 已存在且无正文 → INFO；不存在的 ID → ERROR；已存在且有正文 → 生成内部链接。不把第一种升级为 WARNING | `render.py` 的 `data-missing-node` / `data-node-ref`；V6 `_check_cross_references` |
| **D-16 加密包** | 推迟到 Step 3.5.6 Production Readiness Review；本仓库不实现密码或加密，不得声称支持加密包 | `build/config/production.yaml` 的 `encrypted_archive: false` + `encrypted_archive_status: "deferred"` |

### 文章公开元数据（允许清单）

Production 文章头部只渲染已被决策批准为公开的字段，其余字段（含 Frontmatter 中仍然存在的内部记录）默认不显示：

| 位置 | 公开内容 | 依据 |
|---|---|---|
| 徽章 | 发布状态（`content_status` 终态）、Display Code、内容版本 | D-14 要求公开区分“已发布 / 内容尚未发布”；D-13 / D-19 批准 Display Code；内容版本属已发布内容元数据 |
| 元数据行 | Canonical ID · 英文名 | Canonical ID 为公开身份；英文名属 D-13 / D-19 公开分类元数据 |

不公开：`priority`（建设优先级）、`depth_level`、`maturity`、`last_reviewed_at`（审查日期）、`review_status`、`authors`、reviewer 身份。回归用例：`test_article_metadata_exposes_no_editorial_or_review_fields`。

### 搜索索引条目结构

```json
{
  "id": "KA-N-000066",
  "type": "Module | Topic",
  "layer": "taxonomy | content",
  "content_state": "published | unpublished | not_applicable",
  "navigable": true,
  "title": "大模型强化学习",
  "title_en": "Reinforcement Learning for LLMs",
  "code": "02.1.08",
  "aliases": [],
  "summary": "",
  "text": "",
  "keywords": ["..."],
  "order": 62
}
```

- `layer: taxonomy` + `content_state: unpublished` → `text` 必须为空、`navigable` 必须为 `false`，V6 双向校验。
- `layer: content` + `content_state: published` → 必须有对应锚点。
- `summary` 只承载**分类元数据**（当前为 Track 的 `definition`），`text` 只承载**已发布正文**；两者互斥，V6 对 taxonomy 层禁止 `text`、对 content 层禁止 `summary`、对 Track 要求 `summary` 非空。
- Track 条目为 `content_state: not_applicable`（Track 层不设正文），可导航到 `#track-<code>`。
- Topic 条目紧跟其父 Module 条目；Topic 未发布时以 `layer: taxonomy` 出现，仍可按名称/别名/Display Code 检索；Phase B 发布后以 `layer: content` 出现并携带正文。
- 编辑类元数据（`content_status`、`review_status`、`authors`、`content_version`、`last_reviewed_at`、`source_path`）不得出现在索引中，V6 会报 Error。

### Topic 的构建行为

- Topic 文档位于 `topics/<父 Module Canonical ID>/<Topic Canonical ID>.md`，与 Module 走同一套内容选择（受 `include_statuses` / `exclude_statuses` 约束）。
- 导航在父 Module 下渲染 `<ul class="nav-topics">`；Topic 未发布（无正文）时渲染为 `.nav-missing` 纯文本，发布后渲染为锚点链接。
- Topic 文档只参与 V1 的文件—节点对应校验，**不受** V5 的 Module 章节契约约束（其章节集合以 `templates/topic-template.md` 为准）。这是当前已知的校验缺口。

## 校验分层

| 层 | 检查内容 | 失败等级 |
|---|---|---|
| V1 File | 必需文件、目录、文档与 Registry 的对应关系、命名 | Error |
| V2 Schema | JSON Schema Draft 2020-12 结构校验 | Error |
| V3 Identity & Taxonomy | ID 唯一、父子类型、循环、数量基线、Display Code 前缀 | Error / Critical |
| V4 Reference | 关系与关联的端点、重复、自引用、正文中的 Canonical ID | Error |
| V5 Content | Frontmatter 契约、状态合法性、占位符、必要章节、Markdown 表格结构、Mermaid 语法子集、审查一致性 | Error / Warning |
| V6 Artifact | 单文件、内嵌资源、离线可用性、索引、锚点与 id 唯一性、逐文章 TOC、未渲染表格、未渲染 Mermaid 代码块、草稿泄漏、Manifest | Error / Warning |

Error 阻止构建；Critical 阻止正式发布；Warning 记录；Info 提示。

## 已知限制

- 单文件 HTML 随内容增长线性变大；当前 121 篇正文（118 Module + 3 Topic）与 41 幅构建期渲染的 Mermaid 内联 SVG 的受控 Production HTML 为 3,127,846 bytes（约 3.13 MB），搜索索引 128 条（7 Track + 118 Module + 3 Topic），单文件离线可用（V6 在超过 8 MB 时给出 Warning）。
- Mermaid 渲染器 `build/scripts/mermaid.py` 仅支持声明子集：`flowchart` / `graph` 的 `LR`、`TD`、`TB`，矩形/圆角/体育场/圆形/菱形/圆柱节点，`-->` / `-.->` / `==>` 边与 `|label|`；`subgraph`、`classDef`、`RL`/`BT` 等语法在 V5 阻断而非静默回退；产物不内嵌 Mermaid.js，宽图使用容器内横向滚动。已发布内容中的字符画/制表符流程图已全部改写为 Mermaid；禁止在已发布正文使用非 Mermaid 的字符画流程图（目录树等说明性代码块除外）。
- 受控 Production HTML 的保留位置、`.gitignore` 白名单与重建流程见 `docs/html-artifact-policy.md`；`dist/` 下仅规范 HTML、其 `.sha256` 与 `manifest.json` 被 Git 跟踪。
- 搜索为前端子串匹配，无分词与排序权重；中文按字符子串命中。
- 未实现增量构建，每次全量重建。
- 渲染器没有数学公式插件：公式以 ```text 代码块呈现，可读可复制但不能排版；引入 KaTeX 属后续基础设施决策。
- Topic 文档不受 V5 章节契约约束（见"Topic 的构建行为"），其结构目前靠模板与评审保证。
- **加密包未实现（D-16 / D-24 延期）**：当前默认交付未加密 ZIP（D-23）；`production.yaml` 显式标记 `encrypted_archive: false` / `deferred`，任何文档或报告都不得描述为已支持加密或 DRM。
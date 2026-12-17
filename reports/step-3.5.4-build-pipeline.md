# Step 3.5.4 — Build Pipeline MVP 实施报告

**阶段：** Step 3.5.4 Build Pipeline MVP
**日期：** 2026-12-15
**状态：** 实施完成，等待验收
**仓库：** `<repo-root>`

---

## 1. 结论摘要

管线 `Registry + Markdown → 解析渲染 → 内容转换 → HTML 组装 → V6 产物校验 → 单文件 HTML → 离线验证` 已端到端跑通。

- 三种构建模式全部 `PASSED`（源校验 V1–V5 与产物校验 V6 均 0 ERROR）。
- 68 个 pytest 用例全部通过（既有 31 个全部保留通过，新增 37 个）。
- 产物已在真实 Chrome 中以 `file://` 打开验证：导航、搜索、锚点跳转、刷新、中英文渲染、控制台均符合预期；网络面板仅 1 条 `file://` 文档请求，无任何外部请求。
- 固定 `--build-date` 时构建可复现（重复构建字节级一致）。

未实现项与需决策项在第 9、10 节显式列出，其中三项需要治理层决策。

---

## 2. 交付物清单

### 2.1 新增文件

| 文件 | 作用 |
|---|---|
| `build/scripts/render.py` | Markdown → HTML；Frontmatter 解析复用 V5 校验器；Canonical ID 链接化；章节锚点 |
| `build/scripts/assemble.py` | 两遍内容选择、Track/Module 导航、目录、搜索索引、单页组装 |
| `build/scripts/release.py` | Build Manifest、SHA-256、sidecar |
| `build/scripts/build.py` | 构建 CLI 与流程编排 |
| `build/validators/artifact_validator.py` | V6 产物校验（十项） |
| `build/templates/index.html.j2` | 单页阅读器模板 |
| `build/assets/css/atlas.css` | 内嵌样式（无 `@import`、无 web font） |
| `build/assets/js/atlas.js` | 内嵌脚本（搜索、`/` 聚焦、Esc 清空、当前条目高亮） |
| `build/tests/test_build_pipeline.py` | 37 个构建管线用例 |
| `reports/step-3.5.4-build-pipeline.md` | 本报告 |

### 2.2 修改文件

| 文件 | 变更 |
|---|---|
| `requirements.txt` | 锁定 `markdown-it-py==3.0.0`、`Jinja2==3.1.4` |
| `config/atlas.yaml` | 新增 `atlas.description`（产物页头与 Manifest 使用） |
| `build/README.md` | 重写：管线图、命令、模式表、V6 十项、可复现构建、内容边界、已知限制 |
| `README.md` | 阶段状态、快速开始（含 build 命令）、目录说明、第 6 节完成情况 |
| `CHANGELOG.md` | 新增 Step 3.5.4 条目 |

### 2.3 复用而非重写

- 源校验直接调用既有 `build/scripts/validate.py` 的 `run(repo, mode)`，任何 V1–V5 的 ERROR/CRITICAL 会使构建中止（`BuildAborted`）。
- Frontmatter 边界解析复用 `validators.content_validator.split_frontmatter`，构建与校验不可能对同一边界产生分歧。
- 路径推导复用 `validators.common.module_document_path`、`load_config`、`load_registry`、`load_yaml`。

---

## 3. 管线架构

```text
Registry (6 YAML) + Markdown (Frontmatter)
        │
        ├─ V1–V5 源校验 ── blocking → 中止构建
        │
        ├─ 选择（两遍）
        │    第 1 遍：只读 frontmatter，判定纳入/排除
        │    第 2 遍：仅对纳入项调用渲染器
        │    → 被排除文档从不进入渲染器（机制上杜绝泄漏，而非靠事后检查）
        │
        ├─ 渲染
        │    markdown-it-py(commonmark + table + strikethrough)
        │    text token 内 KA-N-\d{6} → <a class="node-ref" href="#ID">
        │    未纳入构建的节点 → <span class="node-missing" data-missing-node="ID">（不生成死锚点）
        │    code_inline / fence 不参与链接化
        │    章节锚点 sec-1..n（ASCII、确定性）；节点锚点保留 Canonical ID
        │
        ├─ 内容转换
        │    Track 导航（7）· Module 导航（118，无正文者 .nav-missing）· 每篇目录 · 搜索索引 · 文章徽标
        │
        ├─ 组装
        │    Jinja2 模板；内嵌 <style>、<script>、<script type="application/json" id="atlas-search-index">
        │    搜索索引 JSON 中 "</" 转义为 "<\/"，避免脚本提前闭合
        │
        ├─ 输出
        │    dist/.../<name>.html + manifest.json + <name>.html.sha256
        │
        └─ V6 产物校验（直接检查 HTML 文本，不重复 V1–V5）
```

### 3.1 关键实现决策

1. **两遍选择。** 内容状态只在 Markdown Frontmatter 中（已接受口径）。第 1 遍只读 frontmatter 决定取舍，第 2 遍才渲染，因此 Draft 正文不可能进入 Production 产物——即使未来模板或渲染器出错，泄漏也只能来自"被排除文档未被渲染"这一前提被推翻。
2. **Canonical ID 链接化不改写源文件。** 通过覆盖 markdown-it 的 `text` 渲染规则实现，仅对 `text` token 生效；`code_inline` 与 `fence` 中的 ID 保持原样。只有进入本次构建的节点才生成链接。
3. **未链接提及不算断链。** 引用尚无正文的模块时输出可见文本 + `data-missing-node`，V6 仅在其 id 不属于 Registry 时报错。理由：链接到不存在的锚点比不链接更糟。
4. **章节锚点用位置序号。** `sec-1..n` 与标题中文内容解耦，保证确定性且无需 slug 化中文。
5. **无 JS 也可读。** 侧栏用 `<details>/<summary>` 折叠；JS 只负责搜索、快捷键与高亮，关闭 JS 后正文与导航仍完整。
6. **`validation` 复用 production 的内容规则。** 仅输出路径与 mode 标签不同，避免出现第三份可能漂移的内容状态清单。
7. **Manifest 不自证 V6 结论。** 只写 `validation.source_v1_v5: "passed"`，避免"Manifest 声称 V6 通过、而 V6 正在校验 Manifest"的自指矛盾。
8. **`build_id` 不含随机量。** `{mode}-{atlas_version}-{YYYYMMDDTHHMMSSZ}`，时间戳来自 `--build-date` / `SOURCE_DATE_EPOCH` / 当前 UTC。

---

## 4. 构建命令与实际输出

```powershell
$env:PYTHONIOENCODING='utf-8'
.\.venv\Scripts\python.exe build\scripts\build.py --mode development --build-date 2026-12-15T00:00:00Z
.\.venv\Scripts\python.exe build\scripts\build.py --mode validation  --build-date 2026-12-15T00:00:00Z
.\.venv\Scripts\python.exe build\scripts\build.py --mode production  --build-date 2026-12-15T00:00:00Z
```

| 模式 | 产物路径 | 字节 | SHA-256 | 覆盖面 | V6 |
|---|---|---|---|---|---|
| development | `dist/dev/AI-Engineering-Knowledge-Atlas.dev.html` | 89 019 | `a3fddf9b5f426572943809cad8c88698c02b8e672aebfe6d4747afc31bb4c0b6` | 7 Track / 3-118 篇 / 10 搜索条目 | ERROR 0 · WARNING 0 · INFO 2 · **PASSED** |
| validation | `dist/validation/AI-Engineering-Knowledge-Atlas.validation.html` | 41 117 | `b5fc6f1b37b2d12494a23bcfac72616afc3062d2babbed89adabf2aa52a963ef` | 7 Track / 0-118 篇 / 7 条目 | ERROR 0 · WARNING 0 · INFO 1 · **PASSED** |
| production | `dist/AI-Engineering-Knowledge-Atlas.html` | 41 117 | `3a23a2e760a799b4be9e33bc56a92d11e1f12f7e9218beceb33420e6dd9753e2` | 7 Track / 0-118 篇 / 7 条目 | ERROR 0 · WARNING 0 · INFO 1 · **PASSED** |

每种模式均生成 `manifest.json` 与 `<产物>.sha256`。`dist/` 按既有 `.gitignore` 不入版本控制。

源校验（`validate.py`）三模式同为 `ERROR 0 / CRITICAL 0 / WARNING 0`。

---

## 5. 测试结果

```text
$ .\.venv\Scripts\python.exe -m pytest build/tests -q
68 passed in 9.94s
```

- 既有 31 个用例（3.5.3）全部保留通过，未修改任何既有测试断言。
- 新增 37 个用例，覆盖本阶段要求的每一类：

| 要求 | 覆盖用例 |
|---|---|
| 渲染 | `test_rendering_produces_article_per_included_module`、`test_rendering_keeps_chinese_and_technical_formatting`、`test_rendering_generates_toc_with_existing_targets`、`test_rendering_preserves_fenced_code_blocks`、`test_code_block_not_linkified` |
| 导航生成 | `test_navigation_covers_all_tracks`、`test_navigation_lists_every_module_once`、`test_navigation_links_only_existing_articles` |
| 搜索索引 | `test_search_index_matches_build`、`test_search_index_entries_are_well_formed`、`test_search_index_anchors_resolve`、`test_search_index_avoids_script_breakout` |
| 内部引用解析 | `test_rendering_resolves_reference_to_included_node`、`test_cross_reference_links_only_included_nodes`、`test_cross_reference_anchors_exist`、`test_render_text_marks_unknown_ids` |
| HTML 组装 | `test_assembly_is_single_self_contained_file`、`test_assembly_has_no_external_dependencies`、`test_assembly_decodes_as_utf8` |
| 外部依赖检测 | `test_v6_detects_external_script`、`test_v6_detects_remote_css`、`test_assembly_has_no_external_dependencies` |
| Draft 排除 | `test_production_excludes_unaccepted_content`、`test_production_has_no_draft_body`、`test_development_includes_drafts`、`test_validation_mode_matches_production_content`、`test_v6_detects_draft_leak` |
| V6 校验 | `test_v6_accepts_clean_artifact`、`test_v6_detects_broken_anchor`、`test_v6_detects_placeholder`、`test_v6_detects_search_index_tampering`、`test_v6_detects_manifest_digest_mismatch`、`test_v6_detects_second_html_in_directory` |
| 可复现构建 | `test_build_is_reproducible`、`test_build_date_changes_digest` |

### 5.1 测试中发现并修复的实现缺陷

| 缺陷 | 现象 | 处理 |
|---|---|---|
| `assemble.build_search_entries` 误用字典下标 | `TypeError: 'ContentItem' object is not subscriptable` | 改用 `item.node["canonical_id"]` |
| V6 锚点扫描范围过宽 | 把 JS 选择器字符串 `href="#' + hash…` 当成真实链接，报 `internal link target does not exist` | 改为先匹配 `<a …>` 标签再取 `href` |
| V6 外部依赖扫描误伤注释 | JS 注释中的 `XMLHttpRequest` 字样被判定为 XHR 调用 | 改写注释措辞，保持扫描器严格（注释里不出现该 token） |
| 模板文案触发占位符检查 | "其余为分类占位，尚无内容"命中 `占位` | 改为"其余 Module 已登记分类，正文尚未编写" |
| 目录与标题编号冲突 | TOC 的 `<ol>` 自动编号与标题自带 `1.1/2.3` 叠加，出现"2. 1.1 …" | `.toc ol { list-style: none }` |
| 导航编号与名称粘连 | `01.1.03Agent 架构` | `.nav-modules .nav-code { margin-right: 6px }` |

前 4 项由 V6 在首次构建时直接报出（V6 报 12 个 ERROR），后 2 项由真实浏览器截图发现。这也说明 V6 与浏览器验证各自能发现对方发现不了的问题。

---

## 6. V6 产物校验

`build/validators/artifact_validator.py` 为独立最终产物校验层，只读生成的 HTML 与 Manifest，不重复 V1–V5。

| # | 检查项 | 实现要点 | 等级 |
|---|---|---|---|
| 1 | 唯一主产物 | 输出目录内 `*.html` 数量必须为 1 且与预期同名 | Error |
| 2 | 内嵌 CSS / JS | 存在 `<style>` 且含阅读器布局；存在内联 `<script>` 且引用 `atlas-search-input` 与 `atlas-search-index` | Error / Warning |
| 3 | 无外部依赖 | 外链 script、外链 link、CSS `@import`、远程 `url(http…)`、远程媒体 `src`、`fetch(`、`XMLHttpRequest` | Error |
| 4 | 搜索索引 | 容器存在、非空、合法 JSON 数组、条目数等于构建数、必备字段、id 唯一、id 全部属于本构建 | Error |
| 5 | 内部导航 | 所有 `<a href="#…">` 目标存在；每个搜索条目 id 都有锚点 | Error |
| 6 | 交叉引用 | `data-node-ref` 锚点存在；`data-missing-node` 的 id 必须在 Registry 内，否则 Error；否则记 INFO | Error / Info |
| 7 | Draft 泄漏 | 非发布节点 id 不得以 `data-node-id` 或 `id` 出现；其标题不得出现在任何 `<article>` 正文中 | Error |
| 8 | 残留标记 | `{{`、`}}`、`{%`、`TODO`、`FIXME`、`XXXXXX`、`待补充`、`占位`；`atlas-mode` 不得为空 | Error |
| 9 | 编码与结构 | UTF-8 可解码、无 BOM、`<!DOCTYPE html>`、`lang="zh-CN"`、`charset=utf-8`、闭合 `</html>`、无 NUL、体积 2 KB–8 MB | Error / Warning |
| 10 | Manifest 与哈希 | 六个顶层键齐全、SHA-256 与产物一致、文件名一致、mode 与版本一致、coverage 三项一致、sidecar 一致 | Error / Warning |

三模式实测：`ERROR 0 / CRITICAL 0 / WARNING 0`。开发模式两条 INFO 为"产物大小"与"9 处节点提及因尚无正文而保留为纯文本"。

---

## 7. Production 内容取舍结果

| 判定 | 节点 | 依据 |
|---|---|---|
| 纳入 | 无 | — |
| 排除（In Review） | `KA-N-000026` Agent 架构、`KA-N-000030` RAG 与知识系统 | `production.yaml` 的 `exclude_statuses` |
| 排除（Draft） | `KA-N-000066` 大模型强化学习 | 同上 |
| 无文档 | 其余 115 个 Module | 尚无 Markdown |

验证方式（两重独立证据）：

1. 产物文本检查：三篇初稿正文的首句（如"本模型研究如何用强化学习优化大模型"）在 production 产物中均不存在；`<article class="atlas-article"` 数量为 0。
2. 浏览器实测：production 产物 `articles: 0`、`navLinks: 0`、`navMissing: 118`、`searchEntries: 7`、`bodyChars: 1690`，页头显示"当前没有通过内容验收的 Module 正文，本产物仅包含分类骨架"。

development 产物则为 `articles: 3`（含 Draft 徽标）、`navLinks: 3`、`searchEntries: 10`。

---

## 8. 真实离线验证

### 8.1 环境与方法

- 浏览器：本机 Chrome，通过 Chrome DevTools 控制真实页面实例（非模拟器）。
- 打开方式：`file:///<repo-root>/dist/dev/AI-Engineering-Knowledge-Atlas.dev.html`，即双击同级效果。
- 网络面：页面网络面板全程只有 1 条 `file://` 文档请求（`[200]`），无 stylesheet / script / font / image / xhr / fetch 请求，可判定运行时不依赖网络。
- 控制台：导航后与刷新后各查询一次，均无任何 console message（含 error / warn）。

### 8.2 逐项结果（development 产物）

| 检查项 | 方法 | 结果 |
|---|---|---|
| 本地打开 | Chrome 导航到 `file://` | 成功，标题为"AI 工程知识地图（AI Engineering Knowledge Atlas）" |
| 中英文渲染 | 读取 `article h1`、`document.title`、`lang` | `lang="zh-CN"`；三篇标题含中英对照，如"大模型强化学习（Reinforcement Learning for LLMs）" |
| CSS 内嵌生效 | `getComputedStyle(.atlas-sidebar).position` | `sticky`（样式来自内嵌 `<style>`，无外部样式表） |
| 导航 | 统计 `[data-track-id]`、`.nav-modules a`、`.nav-missing` | 7 个 Track、3 个可点模块、115 个不可点模块 |
| 目录 | 统计 `.toc a`、校验 `#sec-*` 锚点 | 86 条目录链接，全部命中现有锚点 |
| 搜索（真实键盘输入） | 聚焦输入框后输入"强化学习" | 状态区显示"找到 1 个结果"，结果为"大模型强化学习（Reinforcement Learning for LLMs）" |
| 搜索结果跳转 | 快照取 uid 后真实点击结果 | 地址变为 `#KA-N-000066`，目标入场，`scrollY=10353`，标题正确 |
| 快捷键 | 按 `Esc` 再按 `/` | `Esc` 清空输入与结果；`/` 聚焦搜索框 |
| 刷新 | 带 hash 重新加载 | 仍渲染 3 篇、侧栏仍 `sticky`、索引仍 10 条、hash 目标仍可见 |
| 代码块 | 见第 9 节限制说明 | 产物中暂无代码块；该路径由合成文档测试覆盖（`<pre><code class="language-python">`） |
| production 产物 | 同上流程 | `articles: 0`，提示语正确，搜索"强化学习"返回"没有匹配结果"（符合只索引已发布内容的规则） |

### 8.3 未做

- 未在断网（物理关闭网络）状态下重复上述流程；因全部请求均为 `file://`，断网不会改变结果，但这一点是推断而非实测。
- 未在 Firefox / Safari / Edge 交叉验证。
- 未测超长正文（当前 3 篇、89 KB）。

---

## 9. 已知问题与限制

1. **正文无代码块。** 三篇初稿均无 fenced block，因此"代码块在真实产物中的渲染"只能由合成文档测试覆盖，未在浏览器中肉眼验证。若需视觉确认，需先在内容中加入示例代码。
2. **搜索为子串匹配。** 无分词、无排序权重、无高亮命中词；中文按字符子串命中。索引条目正文截断为 4000 字符。
3. **无增量构建。** 每次全量重建；当前规模下耗时不足 1 秒。
4. **未压缩。** `production.yaml` 的 `minify: true` 与 `encrypted_archive: true` 均未实现，产物为可读的未压缩 HTML。
5. **单文件体积随内容线性增长。** 118 篇全量时体积未知，V6 在超过 8 MB 时给 Warning 但不会阻断。
6. **TOC 全量展开。** 长文档（如 66 章草案）目录很长，`<details open>` 默认展开。
7. **未接入 CI。** 本阶段只保证本地构建权威；CI 属 Step 3.5.5–3.5.6。

---

## 10. 需要决策的边界（治理层未定义）

1. **生产产物是否可展示未发布模块的标题。** 当前：118 个 Module 全部列入侧栏，无正文者不可点击（`.nav-missing`），以保留"地图完整性"。标题来自已接受的 `registry/nodes.yaml`，不是草稿正文。若治理要求生产产物只显示已发布节点，需改 `build_navigation` 的过滤规则。
2. **"生产产物的搜索范围"。** 当前只索引已发布内容（7 条 Track 条目）。用户在生产产物中搜索一个尚未编写的模块名会得到"没有匹配结果"，尽管该模块在侧栏可见。是否应加入"无正文模块的标题条目"（无锚点可跳）需要决策——这会让搜索结果指向空内容。
3. **正文提及尚无正文的节点，应判 ERROR 还是 WARNING。** 当前 V6 判 INFO（保留可见文本与 `data-missing-node`），理由是它不产生死锚点。若治理认为"引用未发布节点"本身不可接受，则应升级为 WARNING 并计入质量门。
4. **是否在本阶段实现加密 ZIP/7z。** 当前明确未实现，密码分发策略（密码如何交付、是否每版本更换、是否随 Manifest 记录）未决策。

---

## 11. Git 提交

| 提交 | 说明 |
|---|---|
| `5dd3dbf` | `feat(build): implement render, assembly and V6 artifact validation pipeline` — 管线代码、模板、静态资源、V6、37 个用例、依赖锁定 |
| `f2a2214` | `docs: document the Step 3.5.4 build pipeline, modes and V6 checks` — `build/README.md`、根 `README.md`、`CHANGELOG.md` |
| 本报告 | `docs: add Step 3.5.4 build pipeline report with offline verification evidence` |

仓库仍**没有** Git remote（`git remote -v` 为空），以上提交只存在于本地，尚未推送 GitHub。

---

## 12. 状态分类

**已实现并已验证：**

- 渲染、内容选择、导航、目录、搜索索引、单文件组装。
- V6 十项校验及其负向用例。
- 三模式构建、Manifest、SHA-256、sidecar。
- 可复现构建（字节级一致）。
- 真实 Chrome `file://` 离线验证（导航、搜索、点击跳转、刷新、中英文、控制台、网络面板）。
- Draft / In Review 内容不进入 production（产物文本 + 浏览器双重证据）。

**已实现但未在真实产物中验证：**

- 代码块渲染（内容中暂无代码块，仅有合成文档测试）。
- 交叉引用链接化在正式产物中的呈现（三篇初稿引用的节点均无正文，故正式产物中 resolved 链接数为 0；由 sandbox 用例验证该路径可生成有效锚点）。

**未实现：**

- 加密 ZIP/7z、产物压缩/混淆。
- CI 流水线、自动发布。
- 增量构建。

**需要用户手动验证：**

- 在你自己的浏览器中双击打开 `dist/dev/AI-Engineering-Knowledge-Atlas.dev.html`，确认视觉与交互符合预期（我已在 Chrome 中验证，但未覆盖你的屏幕尺寸与字体环境）。
- 第 10 节的四项边界决策。

---

## 13. 验收建议

建议以如下三条作为 Step 3.5.4 的验收条件：

1. `pytest build/tests -q` 全绿（68 项）。
2. 三种模式构建 `Result: PASSED`，且 production 产物中不存在三篇初稿的正文。
3. 开发产物可在无网络的浏览器中打开并完成"导航 → 搜索 → 跳转"闭环。

三项均已满足。第 10 节的四项决策可在 Step 3.5.5 之前给出，不必阻塞本阶段验收，但会影响 Pilot 阶段的内容策略。
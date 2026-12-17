# Step 3.5.4 — Finalization & Governance Alignment 报告

**阶段：** Step 3.5.4 Finalization（D-13 至 D-16 落地）
**日期：** 2026-12-15
**状态：** 完成，等待验收
**仓库：** `<repo-root>`

---

## 1. 结论

四项治理决策已按字面要求落地，未改动渲染与选择的主结构，只扩展搜索索引契约与 V6 校验规则。

- 全量测试 **83 passed**（原 68 + 新增 15），既有用例除 3 个因索引契约变化同步更新外，其余断言未变。
- V1–V5 三模式 `ERROR 0 / CRITICAL 0 / WARNING 0`。
- V6 三模式 `ERROR 0 / WARNING 0`，`Result: PASSED`。
- 生产搜索现在命中未发布 Module 的公开分类条目，且该结果不可点击、无正文、带"内容尚未发布"标注（真实 Chrome 实测）。
- 加密包在配置层面显式标记为 deferred，无任何实现。

---

## 2. 变更清单

### 2.1 代码

| 文件 | 变更 | 对应决策 |
|---|---|---|
| `build/scripts/assemble.py` | 新增 `ELIGIBLE_STATUSES = ("Active",)`；`build_track_view` 过滤非 Active 节点；`build_search_entries` 重写为两层索引 | D-13、D-14 |
| `build/validators/artifact_validator.py` | 新增 `ENTRY_KEYS`、`PRIVATE_ENTRY_KEYS`；新增 `_check_entry_layers`；`_check_anchors` 区分 navigable；id 白名单改为 `registry_ids ∪ track-*` | D-14、D-15 |
| `build/assets/js/atlas.js` | 评分加入 Display Code 与别名；未发布条目渲染为不可点击卡片 + 徽标 | D-14 |
| `build/assets/css/atlas.css` | 新增 `.result-blocked`、`.result-unpublished` | D-14 |
| `build/config/production.yaml` | `encrypted_archive: false`、`encrypted_archive_status: "deferred"` + D-16 注释 | D-16 |

### 2.2 文档

| 文件 | 变更 |
|---|---|
| `build/README.md` | V6 第 4 项改写；"内容边界"由"待决"改为"已决策"表 + 索引条目结构说明；已知限制补 D-16 |
| `README.md` | 第 6 节补 D-13–D-16 一句口径；用例数 68 → 83；加密包状态 |
| `CHANGELOG.md` | 新增 "Step 3.5.4 — Finalization & Governance Alignment" 条目 |
| `reports/step-3.5.4-finalization.md` | 本报告 |

### 2.3 未改动

渲染（`render.py`）、选择（两遍策略）、组装模板、Manifest、构建 CLI 均未改。D-15 的三种情形在原实现中已成立（链接 / `data-missing-node` + INFO / 非 Registry ID 报 ERROR），本次只补测试，不改行为。

---

## 3. 生产搜索行为（D-14）

### 3.1 索引结构

| 字段 | 说明 |
|---|---|
| `layer` | `taxonomy`（公开分类元数据）或 `content`（已发布内容） |
| `content_state` | `published` / `unpublished` / `not_applicable`（Track） |
| `navigable` | 是否有可跳转正文锚点 |
| `title` / `title_en` / `code` / `aliases` | 分类层可搜索字段 |
| `text` | 仅 `content` 层承载正文；未发布条目恒为空 |
| `keywords` | 名称、英文名、别名、Display Code（内容层另加 scope、keywords） |

### 3.2 生产模式实测

- 条目数：**125**（7 Track + 118 Module），改动前为 7。
- 7 条 Track：`layer: taxonomy`、`content_state: not_applicable`、可导航到 `#track-<code>`、`text` 为 Track 定义。
- 118 条 Module：全部 `layer: taxonomy`、`content_state: unpublished`、`navigable: false`、`text: ""`、`keywords` 含中文名、英文名、Display Code。

具体例子（`KA-N-000066`）：

```json
{"id":"KA-N-000066","type":"Module","title":"大模型强化学习",
 "title_en":"Reinforcement Learning for LLMs","code":"02.1.08","aliases":[],
 "layer":"taxonomy","content_state":"unpublished","navigable":false,"text":"",
 "keywords":["大模型强化学习","Reinforcement Learning for LLMs","02.1.08"],"order":62}
```

### 3.3 真实浏览器验证（Chrome，`file://`）

| 查询 | 模式 | 结果 |
|---|---|---|
| `强化学习` | production | "找到 1 个结果"：`大模型强化学习 Module · 02.1.08`，徽标"内容尚未发布"，**不是链接**（`isLink: false`），无摘要 |
| `02.1.08` | production | 同上 1 条，命中 Display Code |
| `强化学习` | development | "找到 1 个结果"，**是链接** `#KA-N-000066`，无徽标 |
| 控制台 | 两个模式 | 无任何 console message |

即：同一查询在生产中只能得到分类层结果，在开发中（该 Draft 被纳入）才是可读正文——层规则随构建模式正确切换。

### 3.4 开发模式说明

开发模式把 Draft / In Review 视为已纳入，故这 3 篇为 `layer: content` / `published` / `navigable: true`，其余 115 个 Module 为 `unpublished`。这是"开发预览可读草稿"的预期行为，不影响生产约束。

---

## 4. Draft 与私有元数据排除证据

| 检查 | 结果 |
|---|---|
| 生产索引中 `KA-N-000066` / `026` / `030` 的 `text` | 全部为空字符串 |
| 三篇草稿正文首句是否出现在生产索引 JSON | 均不存在 |
| 生产产物中 `data-content-status="Draft"` | 不存在 |
| 索引条目是否含 `content_status` / `review_status` / `authors` / `content_version` / `last_reviewed_at` / `source_path` | 全部不存在（V6 亦作为 Error 检查） |
| 未发布条目是否带锚点 | 全部无锚点，V6 反向校验：`navigable: false` 的 id 若出现锚点即报 Error |

标题、英文名、Display Code 仍可见——按 D-13 属于公开分类结构，不属于未发布内容。

---

## 5. D-15 验证

| 情形 | 期望 | 实现 | 测试 |
|---|---|---|---|
| 已存在且有正文 | 生成内部链接 | `render.py` 输出 `<a class="node-ref" href="#ID">` | `test_reference_to_published_node_links`、`test_rendering_resolves_reference_to_included_node` |
| 已存在但无正文 | INFO，保留可见文本 | `<span data-missing-node="ID">` + V6 INFO | `test_reference_to_existing_unpublished_node_is_info` |
| 不存在的 ID | ERROR | V6 `content references an id outside the Registry` | `test_reference_to_unknown_node_is_error` |

未升级为 WARNING。开发产物中当前有 9 处"已存在但无正文"的提及，V6 记为 1 条 INFO（聚合计数）。

---

## 6. V1–V6 结果

| 层 | development | validation | production |
|---|---|---|---|
| V1–V5（`validate.py`） | 0 ERROR / 0 WARNING | 0 ERROR / 0 WARNING | 0 ERROR / 0 WARNING |
| V6（构建内置） | 0 ERROR / 0 WARNING / INFO 2 | 0 ERROR / 0 WARNING / INFO 1 | 0 ERROR / 0 WARNING / INFO 1 |
| `Result` | PASSED | PASSED | PASSED |

权威构建命令（固定时间戳，保证可复现）：

```powershell
$env:PYTHONIOENCODING='utf-8'
.\.venv\Scripts\python.exe build\scripts\build.py --mode production --build-date 2026-12-15T00:00:00Z
```

---

## 7. 产物与新哈希

| 模式 | 产物 | 字节 | 搜索条目 | SHA-256 |
|---|---|---|---|---|
| development | `dist/dev/AI-Engineering-Knowledge-Atlas.dev.html` | 125 354 | 125 | `538bba6a50ebc1ede4712e1a9dc6836803006e1b844bafffe2ea906fcd49be3b` |
| validation | `dist/validation/AI-Engineering-Knowledge-Atlas.validation.html` | 78 067 | 125 | `307eb0299eae81249f5abfb016e30cd1a3cf54b15f79c06288c87c9b45cc6a82` |
| production | `dist/AI-Engineering-Knowledge-Atlas.html` | 78 067 | 125 | `1f714f4cdfdd37af2cd59e6664c538460aab9000f16a92f212e8a829d9b31877` |

体积增长来自索引从 7 条扩到 125 条（生产 41 KB → 78 KB）。`manifest.json` 与 `.sha256` 同步重建。

---

## 8. 加密包配置（D-16）

`build/config/production.yaml`：

```yaml
  # D-16 (Accepted 2026-12-15): encrypted archive is deferred to Step 3.5.6
  encrypted_archive: false
  encrypted_archive_status: "deferred"
```

- `release.py` 中不存在 `zipfile` / `py7zr` / `pyzipper` 等依赖或调用（有测试断言）。
- `requirements.txt` 未引入加密相关依赖。
- `build/README.md`、`README.md`、`CHANGELOG.md` 均把加密包描述为"未实现 / 推迟至 Step 3.5.6"，不再有任何"待实现于本阶段"的表述。

---

## 9. 新增测试与结果

新增 15 个用例，全量 83 passed（8.76s）：

| 用例 | 覆盖点 |
|---|---|
| `test_production_search_covers_taxonomy_layer` | D-13/D-14：7 Track + 118 Module，全部 taxonomy / unpublished / 不可导航 / 空正文 |
| `test_production_search_finds_unpublished_module` | 已知未发布 Module 可通过中文名、英文名、Display Code 命中 |
| `test_production_search_entry_matches_known_query` | 查询"强化学习"只命中该分类条目，无其他条目 |
| `test_search_indexes_aliases` | 在 sandbox 中给节点加别名，验证别名进入 `aliases` 与 `keywords` |
| `test_production_search_excludes_draft_body` | 三篇草稿/评审中内容的 `text` 为空，正文首句不在索引 JSON |
| `test_search_index_has_no_editorial_metadata` | 索引不含六类编辑元数据键 |
| `test_reference_to_existing_unpublished_node_is_info` | D-15 情形 2：INFO，不阻塞 |
| `test_reference_to_unknown_node_is_error` | D-15 情形 3：非 Registry ID → ERROR |
| `test_reference_to_published_node_links` | D-15 情形 1：链接仅指向已纳入节点 |
| `test_v6_detects_body_text_in_unpublished_entry` | V6 层规则：未发布条目带正文 → Error |
| `test_v6_detects_anchor_on_unpublished_entry` | V6 层规则：未发布条目可导航 / 有锚点 → Error |
| `test_v6_detects_published_entry_marked_unpublished` | V6 层规则：已发布内容被标为未发布 → Error |
| `test_v6_detects_editorial_metadata_in_entry` | V6 层规则：条目暴露 `review_status` → Error |
| `test_production_profile_defers_encrypted_archive` | D-16：`false` + `deferred` |
| `test_no_encryption_implementation_claimed` | D-16：`release.py` 无加密实现痕迹 |

同步更新的既有用例（因契约扩展，非放宽断言）：

- `test_search_index_matches_build`：模块条目由"仅 3 条"改为"118 条，其中 3 条 published"。
- `test_search_index_entries_are_well_formed`：允许未发布条目 `text` 为空，新增 `layer` / `content_state` / `navigable` 断言。
- `test_search_index_anchors_resolve`：只要求 `navigable` 条目有锚点，并反向要求非 navigable 不得有锚点。

---

## 10. Git

| 提交 | 说明 |
|---|---|
| `fd200b4` | `feat(search): align production search with D-13 to D-16` — 索引两层化、V6 层规则、前端呈现、配置与文档、15 个新用例 |
| 本报告 | 单独提交，仅文档 |

工作树干净。仓库仍无 remote，未推送。

---

## 11. 剩余限制

1. **搜索仍为前端子串匹配**，无分词、无排序权重、无命中高亮；125 条索引下性能无问题，118 篇全量正文时需重测体积与匹配速度。
2. **别名机制已实现但没有真实数据**：当前 126 个节点的 `aliases` 全为空，只有 sandbox 测试覆盖。真实别名需内容作者补充。
3. **Track 条目 `text` 为 Track 定义**，属于公开分类元数据；若治理认为 Track 定义不应进入搜索摘要，需要单独决策。
4. **加密包**按 D-16 推迟，Step 3.5.6 前不得声称支持。
5. **未做跨浏览器与物理断网测试**（与上一阶段相同）。

---

## 12. 状态分类

**已实现并已验证：** D-14 两层索引与前端呈现；D-13 Active 过滤与标题可见性；D-15 三种情形；D-16 配置与文档口径；V1–V6 全绿；83 个测试。

**已实现但未在真实产物中验证：** 别名搜索（无真实别名数据，仅 sandbox 测试）；非 Active 节点的排除（当前 126 个节点全部 Active，逻辑由代码实现但无真实样本触发）。

**未实现：** 加密包（D-16 推迟）；CI 与发布自动化。

**需你手动验证：** 在浏览器中搜索任一无正文模块名，确认"内容尚未发布"卡片符合预期；以及是否认可 Track 定义进入搜索摘要。
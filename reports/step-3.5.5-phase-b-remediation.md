# Step 3.5.5 Phase B — Final Governance Remediation

**Status:** Executed — Awaiting Final Acceptance
**Date:** 2026-12-15
**Scope:** Production 公开元数据可见性收敛（评审发现的 metadata visibility conflict）
**Baseline:** Step 3.5.5 Phase B Publication & Production Pilot（HEAD `e1165c2`）

本报告只记录本轮治理整改，不重复 Phase B 全量报告，也不重做 Phase A 复审。

---

## A. 冲突与判定口径

独立验收提出：Production 文章徽章与元数据行同时暴露了 `priority`、`depth_level`、`maturity` 与 `last_reviewed_at`，其中 `priority`（建设优先级）与审查日期属于内部编辑/维护信息，缺少明确的公开依据。

判定采用**允许清单（allow-list）**口径，而非“未列入禁止清单即可公开”：Production 只显示已被决策明确批准为公开的字段，其余字段默认不显示；仓库内的 Frontmatter 与 Registry 值保持不变。

---

## B. 逐字段处理结果与治理依据

| 字段 | 渲染位置 | 本轮处理 | 治理依据 |
|---|---|---|---|
| `priority` | 文章徽章 `优先级 ···` | **移除** | 无任何决策批准其公开；`项目决策记录` §4 只规定 `priority`（建设优先级）与 `status`/`maturity`/`depth_level` 各自独立管理，属内部建设用字段 |
| `last_reviewed_at` | 元数据行 `审查 2026-12-15` | **移除** | 属内部审查/维护元数据；D-19 明确“Draft / In Review 等内部审查信息、内部维护元数据”不公开。Phase B 曾把它当作“公开维护元数据”，本轮按验收结论纠正 |
| `depth_level` | 文章徽章 `深度 ···` | **移除（抑制）** | 检索 D-13、D-14、D-17、D-19 与 Registry 数据模型说明，均无批准其公开的表述；仅存在“独立管理”的数据模型规则，不构成公开授权 |
| `maturity` | 文章徽章 `成熟度 ···` | **移除（抑制）** | 同上：属技术成熟度评估字段，无公开授权 |
| `content_status` | 徽章 `badge-status` | **保留** | D-14 要求公开界面必须区分“已发布 / 内容尚未发布”，发布状态本身是公开约定的一部分；本轮仅显示终态 `Published`，不含 `review_status` |
| `display_code` | 徽章 | **保留** | D-13（Module）、D-19（Module + Topic）明确列为公开分类元数据 |
| `content_version` | 徽章 `内容版本 1.0.0` | **保留** | 属已发布内容的版本标识，D-14 的“其他已批准的已发布内容元数据”范畴；不涉及编辑过程信息 |
| `canonical_id`、`name_en` | 元数据行 | **保留** | Canonical ID 为公开身份标识；英文名在 D-13 / D-19 中明确为公开分类元数据 |

结果：徽章固定为「发布状态 · Display Code · 内容版本」三项；元数据行固定为「Canonical ID · 英文名」两项，不再拼接审查日期。

**未改动的内容**：十篇文档 Frontmatter 的 `content_status: Published`、`review_status: Reviewed`、`last_reviewed_at: 2026-12-15`、`content_version: 1.0.0` 全部原样保留（内部记录不变，只是不再公开渲染）；Registry 全部 YAML、六份 Schema、`config/`、V1–V6 校验器均未修改；D-13 / D-14 / D-17 / D-19 文本未改动；搜索索引进出规则与已发布内容范围未改动。

---

## C. 修改文件清单

| 文件 | 变更 |
|---|---|
| `build/scripts/assemble.py` | `render_article()` 移除 `priority` / `depth_level` / `maturity` 徽章循环与 `last_reviewed_at` 元数据拼接；新增注释说明允许清单口径 |
| `build/tests/test_publication.py` | 新增 `test_article_metadata_exposes_no_editorial_or_review_fields`：锁定徽章与元数据行不得出现 `优先级`/`深度`/`成熟度`/`审查`/发布日期/`reviewer`，并锁定元数据行恰为「Canonical ID · 英文名」两段 |
| `reports/step-3.5.5-phase-b-remediation.md` | 本报告（仓库副本） |
| `CHANGELOG.md` | 新增本整改条目与三模式产物哈希 |
| `README.md` | 状态行补充“公开元数据已按允许清单收敛” |
| `build/README.md` | 补充文章公开元数据清单说明 |

文档库同步（不在 Git 内）：`05-验证记录/Step-3.5.5-Phase-B-Governance-Remediation.md`（与本报告逐字一致）、`01-决策记录/项目决策记录.md` §12.6 整改记录、`README.md` 导航与进度。

---

## D. 测试与校验

| 项 | 结果 |
|---|---|
| 全量 pytest | **177 passed**（14.65 s；Phase B 为 176，本轮 +1 新回归用例，无删除、无放宽） |
| `validate.py --mode development` | V1–V5 ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1；V6 ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 2；**PASSED** |
| `validate.py --mode validation` | 同上；**PASSED** |
| `validate.py --mode production` | V1–V5 ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 2；V6 ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 2；**PASSED** |

构建（`--build-date 2026-12-15T13:59:00Z`，真实执行时间）：

| 模式 | 字节 | SHA-256 |
|---|---|---|
| production | 349 251 | `16fe1849db487999bab69684a304d57be2888811d328a6ac95348a74b8953c78` |
| validation | 349 251 | `fd5e2c5069466c4d61fc9818b168a180c4363467ae1f731ffe9eb2996453bfa0` |
| development | 349 370 | `96de99325ae1c44948d0210ee33c41c4d76643f287f3f2c16db1d06ef1cf4d0c` |

`dist/AI-Engineering-Knowledge-Atlas.html.sha256` 与 `dist/manifest.json`（`artifact.sha256`、`build_id: production-0.1.0-20261215T135900Z`）与上表一致。产物从 350 183 B 降到 349 251 B（−932 B），差值来自被移除的 10 组徽章文本与 10 处审查日期。

整改前产物已按仓库惯例归档：`dist/evidence/phase-b/pre-remediation/AI-Engineering-Knowledge-Atlas.production.pre-remediation.html`（350 183 B，`c22f906d…1db2`）与 `manifest.pre-remediation.json`。

---

## E. 浏览器核验（真实 Chrome，`file://` 离线打开）

| 检查 | 观察结果 |
|---|---|
| 文章与状态 | 10 个 `<article>`，`data-content-status` 唯一值 `Published` |
| 徽章文本（全 10 篇） | 全部为「Published \| Display Code \| 内容版本 1.0.0」，无 `优先级` / `深度` / `成熟度` |
| 元数据行（全 10 篇） | 全部为「KA-N-XXXXXX · 英文名」，无 `审查`、无 `2026-12-15` |
| 禁用串全文档扫描 | `review_status`、`reviewer`、`last_reviewed_at`、`Pending Review`、`Not Reviewed` 均为 0 次 |
| 搜索（已发布） | “终止条件” → 2 条（127 / 026），均带锚点链接 |
| 搜索（未发布） | “提示工程” → `01.1.02` 显示“内容尚未发布”，**无链接**；另一条为 127 正文命中 |
| Topic 导航 | `#KA-N-000127` 点击后 `top = 0`；`#KA-N-000129` `top = 45`（粘性头部偏移），均可见 |
| 未发布隔离 | `.nav-missing` 111 个 |
| 交叉引用 | `[data-node-ref]` 34 处、8 个不同目标，0 缺失 |
| 体量 | 26 表、35 代码块 |
| 外部依赖 | 文档内 `http(s)://` 0 处 |
| 控制台 | 0 条消息 |
| 网络 | 仅 1 条文档请求（`file://` 200） |

限制：仅 Chrome / Windows / 桌面视口；搜索输入有约 90 ms 防抖，程序化读取需等待。

---

## F. Git 与最终状态

| # | 提交 | 内容 |
|---|---|---|
| 1 | `d4c21e1` | `fix(render): limit public article metadata to approved fields`（2 files，+31 −7） |
| 2 | `22e40ad` | `docs: record the phase B public metadata remediation`（5 files，+159 −2：报告、报告副本、CHANGELOG、README、build/README） |
| 3 | 回填提交 | `docs: record the remediation commit chain`：把第 1、2 行写入本报告及仓库副本；该提交即为 HEAD，哈希用 `git log -1` 核验 |

父提交起点：`e1165c2`（Phase B 报告回填后 HEAD）。未使用 amend / rebase / squash / force-push，历史线性。

最终工作树：**clean**（`git status --short` 为空）。

---

## G. 未被改动与仍然成立的边界

- 十篇文档仍为 `content_status: Published`、`review_status: Reviewed`、`content_version: 1.0.0`；`last_reviewed_at` 保留在 Frontmatter，只是不再公开渲染。
- 其余 111 个 Module 仍未发布、仍无可导航正文。
- D-13 / D-14 / D-17 / D-19 文本未改；D-19 的 Topic 分类元数据公开范围未变（标题、英文名、Display Code、Aliases 仍公开）。
- 搜索索引构成未变：taxonomy 118（Track 7 + Module 111）+ content 10 = 128。
- 未创建 Release Record、未生成加密包、未改 D-16、未改 Atlas 版本 0.1.0。
- 未进入 Step 3.5.6；Step 3.5.5 整体仍未声明 Accepted。

## H. 停止

本报告提交后停止，等待用户与 ChatGPT 的最终验收。
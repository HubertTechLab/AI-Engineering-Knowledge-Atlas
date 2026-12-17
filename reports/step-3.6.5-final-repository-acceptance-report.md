# Step 3.6.5 — Final Repository Acceptance Report

> **Superseded / Historical Status:** 本报告是历史审计记录，保留当时的事实、判断与验证结果；其中关于 License 未决、仓库维持 Private、公开范围或 Public 就绪度的阶段性结论，已被 Step 3.6.6 的 Split Licensing 正式决策与 Step 3.6.7 的 Public Repository Finalization 取代，不代表当前项目状态。当前授权与公开边界以 `LICENSE`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` 与 `docs/license-decision.md` 为准；本报告仅按最小方式脱敏个人路径与身份信息。

- **日期：** 2026-12-17
- **仓库：** `ai-engineering-knowledge-atlas`（本地仓库根，文档内不记录本机绝对路径）
- **验收基线：** `main` 分支，HEAD `92d95abe5151868a0ab79c09b876d6c7bf3230f8`（Step 3.6.4 最终报告提交）；共 115 个提交、434 个受跟踪文件。
- **本步变更范围：** 仅新增 `reports/step-3.6.5-*.md`（5 份报告），并更新 `README.md` 状态标题/报告指针与 `docs/license-decision.md` 一处交叉引用；不修改任何已发布正文、Registry 数据、Taxonomy、Canonical ID、Display Code、构建代码、测试或 Standalone HTML。
- **环境：** Windows 11，PowerShell 7.6.4，Python 3.13.16（项目 `.venv`），依赖按 `requirements.txt` 精确锁定。

## 1. 验收结论

**本地仓库验收通过（ACCEPTED）：可作为 Private GitHub 仓库直接创建并推送，无需再进入开发阶段。** 全量测试、三模式 V1–V6、Standalone HTML SHA-256、clean clone 固定日期重建、离线功能、Git 完整性与当前/历史仓库卫生均已在本步重新实测通过。

唯一需人工完成的事项是：在 GitHub 创建仓库（建议 **Private**）、添加远程并手动执行 `reports/step-3.6.5-github-push-commands.md` 中的推送命令。License 仍为未决状态，未创建 `LICENSE`，未创建 Release Record 或 Git Tag。

## 2. 仓库状态验收

| 检查项 | 实测结果 | 状态 |
|---|---|---|
| 实际仓库根 | 含 `README.md`、`config/`、`registry/`、`tracks/`、`topics/`、`dist/` 等完整结构 | ✅ |
| 当前分支 / HEAD | `main` / `92d95abe5151868a0ab79c09b876d6c7bf3230f8` | ✅ |
| 提交总数 | 115（验收基线）；本步新增 2 个 `docs:` 提交（文档指针更新 + 5 份报告），最终 117 | ✅ |
| 工作树 | `git status --porcelain=v1` 为空；验收时无未跟踪文件 | ✅ |
| 远程 | `git remote -v` 为空（无意外或残留远程） | ✅ |
| 标签 / Stash / 其他分支 | 无 Tag、无 Stash、唯一分支 `main`、唯一引用 `refs/heads/main` | ✅ |
| Git 完整性 | `git fsck --full --strict` 无错误输出 | ✅ |
| 受跟踪文件 | 434（基线）；本步新增 5 份报告后 439；权威源、Registry、治理、报告、文档与 HTML 均已跟踪 | ✅ |
| 忽略项抽查 | `.venv/`、`.pytest_cache/`、`dist/_archive/`、`dist/_repro/`、`dist/dev/`、`dist/validation/`、`dist/evidence/`、`dist/reports/`、`dist/step-3.6.3-production/`、`dist/candidate-v0.1.0-20261216/`、`dist/v0.1.0-20261216/`、旧 preview ZIP 均处于忽略状态、未入库 | ✅ |
| CI 工作流 | `.github/workflows/ci.yml` 已跟踪：Python 3.11/3.12/3.13 矩阵，含卫生检查、三模式校验、pytest、固定日期构建复现与自包含检查 | ✅ |
| License | 无 `LICENSE` / `LICENSE.md`；README 与 `docs/license-decision.md` 明确声明未授权并建议 Private | ✅ |
| 发布边界 | 无 Release Record、无 Git Tag、无加密打包、未推送 | ✅ |

## 3. Atlas 源状态复核

| 项目 | 实测值 |
|---|---|
| Knowledge Nodes | 129：Domain 1、Track 7、Module 118、Topic 3 |
| 内容文档 | 121（118 Module + 3 Topic）；`content_status` 全部 `Published`；`review_status` 全部 `Reviewed`；`content_version` 全部 `1.0.0` |
| Track README | 7 份（导航状态已在 Step 3.6.4 与 Registry 对齐） |
| Resources / Resource Links / Relationships | 69 / 424 / 26（Schema 与外键校验通过） |
| `dist/manifest.json` 内容计数 | `published_documents: 121`、`published_modules: 118`、`published_topics: 3`、`unpublished_modules: 0` |
| Manifest 校验摘要 | `source_v1_v5: passed`、`artifact_v6: passed`；`search_entries: 128` |

完整 Atlas 集成审计（跨域引用、正文链接、Display Code、搜索覆盖、无孤儿内容等）见 `reports/step-3.6.4-atlas-wide-integration-audit.md`；本步复核 Registry/文档计数与状态一致，未发现回归或新缺陷。

## 4. 全量测试与 V1–V6 验证

### 4.1 全量 pytest

```powershell
.\.venv\Scripts\python.exe -m pytest build/tests -q
```

- 本地仓库：**`343 passed, 3 skipped in 58.44s`**
- clean clone：**`343 passed, 3 skipped in 50.76s`**
- 3 个跳过为既有设计（依赖“存在未发布内容”条件的测试在当前 121/121 全 `Published` 下按设计跳过），无失败。

### 4.2 V1–V6 三模式校验

```powershell
.\.venv\Scripts\python.exe build\scripts\validate.py --mode development
.\.venv\Scripts\python.exe build\scripts\validate.py --mode validation
.\.venv\Scripts\python.exe build\scripts\validate.py --mode production
```

本地与 clean clone 结果一致：

| 模式 | 结果 |
|---|---|
| development | `Summary: ERROR: 0, CRITICAL: 0, WARNING: 0, INFO: 1` / `Result: PASSED` |
| validation | 同上 `PASSED` |
| production | 同上 `PASSED` |

INFO 1 条为 `V5-content: module documents present: 118/118 (all modules covered)`；无 ERROR/CRITICAL/WARNING，校验强度未削弱。

## 5. Standalone HTML 验收

| 检查项 | 实测结果 | 状态 |
|---|---|---|
| 受控路径 | `dist/AI-Engineering-Knowledge-Atlas.html`、`dist/AI-Engineering-Knowledge-Atlas.html.sha256`、`dist/manifest.json`、`dist/.gitkeep`（`dist/` 受跟踪仅此 4 个） | ✅ |
| 文件大小 | 2,884,339 bytes | ✅ |
| SHA-256 | `1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8` | ✅ |
| `.sha256` 一致性 | 文件首字段与实际哈希一致 | ✅ |
| `manifest.json` 一致性 | `artifact.sha256` 与 `artifact.bytes` 同上；`encoding: utf-8`；`standalone: true`；内嵌 `css`/`javascript`/`search-index` | ✅ |
| 换行属性 | `.gitattributes` 对 HTML 设置 `-text -diff`；文件 CRLF 计数 0；clone 后字节与哈希不变 | ✅ |
| 文章与发布状态 | 121 个 `<article>`，全部 `data-content-status="Published"` | ✅ |
| 搜索索引 | 内嵌 `#atlas-search-index` 共 128 条：Track 7、Module 118、Topic 3；唯一 ID 128 | ✅ |
| 内部链接 | 剔除脚本/样式后 4,157 个 `href="#..."`、157 个唯一锚点、缺失目标 0 | ✅ |
| 外部依赖 | `http://`/`https://` 出现 0 次；外部 `script[src]` 0、`link` 0、远程 `url()` 0、`img` 远程 0、`iframe` 0；2 个内联脚本 | ✅ |
| `@import` 检查 | 仅出现在说明注释“No @import, no web fonts.”中，无实际 `@import` 规则 | ✅ |
| 浏览器功能（Playwright Chromium，经本地 127.0.0.1 静态服务器加载） | 标题正确；121 篇文章；121 个导航链接；`.nav-missing` 0；4,157 个内部链接缺失 0；外部资源 0；搜索“强化学习”返回“找到 19 个结果，显示前 12 个”，首条含“大模型强化学习 · 02.1.08”，链接 `#KA-N-000066` | ✅ |
| 网络请求 | 除浏览器自动请求的 `favicon.ico`（HTML 未引用，404，非产物缺陷）外无任何资源请求 | ✅ |
| 说明 | Playwright MCP 禁止直接 `file:` 协议，因此本步通过本地静态 HTTP 服务加载同一文件验证交互；HTML 零外部引用、单文件自包含，且与 Step 3.6.4 已完成 `file://` 浏览器实测的产物字节完全一致（同一 SHA-256） | ✅ |

## 6. 固定日期复现与 Clean Clone 构建

### 6.1 复现参数

- 模式：`production`
- 固定构建时间：`--build-date 2026-12-17T00:00:00Z`
- 期望产物哈希：`1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`

### 6.2 Clean clone 结果

| 步骤 | 结果 |
|---|---|
| `git clone --no-local <repo> <temp>` | 成功；clone HEAD `92d95abe5151868a0ab79c09b876d6c7bf3230f8`；`git status` 干净 |
| clone 内 canonical HTML 哈希 | `1506e197...bbde8`，与源仓库一致（`.gitattributes -text` 保护生效） |
| clone 内 pytest / 三模式校验 / 卫生 | `343 passed, 3 skipped in 50.76s`；三模式 `PASSED`；`Repository hygiene: PASS` |
| 复用已有依赖的 clone 固定日期构建 | `Result: PASSED`；Source V1–V5 `0/0/0/1`；Artifact V6 `0/0/0/1`；重建 SHA-256 = canonical（match=True） |
| **全新虚拟环境** clone（`python -m venv .venv` + `pip install -r requirements.txt`） | Python 3.13.16；5 个锁定依赖安装成功（`deps ok`）；三模式校验 `PASSED`；卫生 `PASS`；固定日期构建 SHA-256 = canonical（match=True） |
| 构建后 clone 工作树 | `git status --porcelain` 为空（输出到临时目录/忽略目录） |
| provenance 说明 | clone 重建产物的 `manifest.json` 记录构建时 HEAD `92d95ab...`（构建时点 provenance）；受跟踪 canonical `dist/manifest.json` 记录正式构建提交 `c7c93e1...`。HTML 字节与 SHA-256 完全一致，差异仅在 manifest 的 provenance 字段，属预期行为 ✅ |

结论：**干净克隆无需网络外部资源、无需仓库外文件，即可安装锁定依赖、通过全部校验与测试，并字节级复现受控 HTML。**

## 7. 仓库卫生与历史 Git 卫生

| 检查项 | 结果 |
|---|---|
| 当前树卫生（`build/scripts/check_repo_hygiene.py`） | `Repository hygiene: PASS`；考虑 434 → 439 文件（含本步报告后），扫描文本文件，跳过规范 HTML（独立哈希校验）与少量二进制；凭证形态 0、个人绝对路径 0；`dist/` 仅 4 个白名单文件；canonical HTML 哈希与 manifest 一致 |
| 受跟踪大文件 | 仅 canonical HTML（2.88 MB，显式豁免并哈希校验）；其余跟踪文件均 ≤ 1.5 MB；唯一二进制证据 `reports/browser-evidence/edge.png` |
| 历史凭证扫描 | 全历史 0 命中 |
| 历史本机路径 | 11 条新增行 / 7 个引入提交；110/115 个提交快照含该路径；已于 `d53a043` 从当前树移除 |
| 历史重写 | **未执行**（破坏 110 个提交哈希并令 17 个文件中的提交哈希引用与 manifest provenance 失效；且无凭证泄露、推荐 Private 托管）。详细证据与 Public 替代方案见 `reports/step-3.6.5-historical-git-hygiene-report.md` |
| 重写前后 HEAD | 不适用；验收基线 HEAD 保持 `92d95abe5151868a0ab79c09b876d6c7bf3230f8`；本步仅追加两个 `docs:` 提交（最终 HEAD 以 `git log -1` 为准） |

## 8. 交付物清单

| # | 交付物 | 路径 |
|---|---|---|
| 1 | 历史 Git 卫生报告 | `reports/step-3.6.5-historical-git-hygiene-report.md` |
| 2 | License 与可见性决策简报 | `reports/step-3.6.5-license-and-visibility-decision-brief.md` |
| 3 | GitHub 推送检查清单 | `reports/step-3.6.5-github-push-checklist.md` |
| 4 | 精确推送命令（PowerShell / Bash） | `reports/step-3.6.5-github-push-commands.md` |
| 5 | 最终仓库验收报告（本文件） | `reports/step-3.6.5-final-repository-acceptance-report.md` |

配套文档指针：`README.md` 已更新为 Step 3.6.5 完成状态并指向 `reports/step-3.6.5-*.md`；`docs/license-decision.md` 已补充指向本步决策简报的交叉引用。

## 9. 保留约束核对

- 未修改 Taxonomy Baseline、Canonical ID、Display Code。
- 未改写任何已发布内容（121/121 仍 `Published`，`content_version` 均为 `1.0.0`）。
- 未修改已批准的生命周期 / 质量门槛，未削弱 V1–V6。
- 未创建 Release Record 或 Git Release Tag，未启用加密，未向 GitHub 推送，未删除 Standalone HTML。
- 未新增 License；未引入新依赖（`requirements.txt` 保持 5 个锁定依赖）。
- Git 历史未重写；原 Step 3.6.3 Production 证据目录 `dist/step-3.6.3-production/` 与 `dist/_archive/` 原样保留在本地（忽略，未删除）。

## 10. 遗留事项（非阻塞，移交用户）

1. **人工决策：** License 选择与仓库公开范围（建议先 Private）；详见许可证与可见性简报。
2. **手动推送：** 在 GitHub 创建空仓库 → 添加 `origin` → `git push -u origin main`（命令见 `reports/step-3.6.5-github-push-commands.md`）；本任务未创建远程、未推送。
3. **首次远端 CI：** 推送后确认 GitHub Actions Python 3.11 / 3.12 / 3.13 矩阵通过（本地已验证 3.13.16，3.11/3.12 为声明支持范围）。
4. **若未来改为 Public：** 先完成许可与再分发权限确认，并按历史卫生报告处理旧本机路径（推荐单提交干净导出），再评估治理/审查记录公开范围。

## 11. 最终状态

- Published Modules **118/118**；Published Topics **3/3**；内容文档 **121/121**；Draft **0**；Missing **0**。
- Canonical Standalone HTML SHA-256 **`1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`**。
- 本地验收：**PASS**；Git 工作树在提交后保持 **clean**；可执行 Private GitHub 推送。
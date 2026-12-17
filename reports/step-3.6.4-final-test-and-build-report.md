# Step 3.6.4 — Final Test and Build Report

> **Superseded / Historical Status:** 本报告是历史审计记录，保留当时的事实、判断与验证结果；其中关于 License 未决、仓库维持 Private、公开范围或 Public 就绪度的阶段性结论，已被 Step 3.6.6 的 Split Licensing 正式决策与 Step 3.6.7 的 Public Repository Finalization 取代，不代表当前项目状态。当前授权与公开边界以 `LICENSE`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` 与 `docs/license-decision.md` 为准；本报告仅按最小方式脱敏个人路径与身份信息。

- **日期：** 2026-12-17
- **验证对象：** 本地仓库最终状态（初始 HEAD `63a83a1`；工程/文档/CI 提交 `d53a043`、`67726a2`、`2b92e60`、`c9af403`；本报告所在提交仅新增 `reports/step-3.6.4-*.md`，不改变源数据、构建代码或 HTML）。
- **环境：** Windows，PowerShell 7.6.4，Python 3.13.16（`.venv`），依赖按 `requirements.txt` 精确锁定。

## 1. 结果总览

| 验证项 | 结果 |
|---|---|
| 全量 pytest | **PASS** — 343 passed, 3 skipped（本地 56.33s；clean clone 50.60s） |
| V1–V6 validate — development | **PASSED** — ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| V1–V6 validate — validation | **PASSED** — ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| V1–V6 validate — production | **PASSED** — ERROR 0 / CRITICAL 0 / WARNING 0 / INFO 1 |
| 固定日期可复现（本地工作区重建） | **PASS** — 重建 SHA-256 `1506e197...bbde8` = canonical |
| Clean clone 构建与验证 | **PASS** — clone HEAD `c9af403`；三模式校验通过；pytest 343 passed / 3 skipped；卫生 PASS；重建 SHA-256 完全一致 |
| 仓库卫生检查 | **PASS** — 跟踪文件扫描 0 凭证形态、0 个人绝对路径；`dist/` 仅白名单 4 文件 |
| Standalone HTML 离线浏览器实测 | **PASS** — 仅文档自身 1 个网络请求；搜索、导航、内部链接全部可用；无应用脚本错误 |
| 静态 HTML 审计 | **PASS** — 121 articles 全部 Published；128 搜索条目；4,157 锚点 0 缺失；0 外部 script/link |
| Git 工作树 | **CLEAN**（最终提交后 `git status --short` 为空） |

说明：3 个跳过来自依赖“当前仓库存在 Draft/未发布内容”条件的既有测试；当前 121/121 全部 `Published`，这些测试按设计跳过，不是失败或削弱校验。INFO 1 条为 V5 覆盖度提示 `module documents present: 118/118 (all modules covered)`，三类模式一致，无 ERROR/CRITICAL/WARNING。

## 2. 全量 pytest

命令（仓库根目录）：

```powershell
.\.venv\Scripts\python.exe -m pytest build/tests -q
```

结果：

```text
343 passed, 3 skipped in 56.33s
```

新增 `build/tests/test_repository_finalization.py` 的 11 个测试全部通过，覆盖 canonical HTML 哈希/结构、`.gitignore` 白名单行为、`.gitattributes` 保护、跟踪范围、必需文档与链接、CI 门槛、未创建 LICENSE 与卫生脚本。

## 3. 三模式 V1–V6 校验

```powershell
.\.venv\Scripts\python.exe build\scripts\validate.py --mode development
.\.venv\Scripts\python.exe build\scripts\validate.py --mode validation
.\.venv\Scripts\python.exe build\scripts\validate.py --mode production
```

三种模式输出一致：

```text
INFO     V5-content: module documents present: 118/118 (all modules covered)
Summary: ERROR: 0, CRITICAL: 0, WARNING: 0, INFO: 1
Result: PASSED
```

校验覆盖：Markdown/Frontmatter 契约、Registry 与 Resource/Resource Link 外键、内部 Canonical ID 引用、内容生命周期状态、Production 发布边界与标题碰撞 D-29/D-30 生命周期感知规则；V6 由构建时对生成 HTML 独立执行。

## 4. 构建与固定日期复现

### 4.1 本地重建

```powershell
.\.venv\Scripts\python.exe build\scripts\build.py --mode production `
  --build-date 2026-12-17T00:00:00Z `
  --out dist/_repro/step-3.6.4/AI-Engineering-Knowledge-Atlas.html
```

输出摘要：

```text
sha256:   1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8
coverage: 7 tracks, 118/118 modules with content, 128 search entries
Source V1-V5: ERROR 0, CRITICAL 0, WARNING 0, INFO 1
Artifact V6: ERROR 0, CRITICAL 0, WARNING 0, INFO 1
Result: PASSED
```

重建产物 SHA-256 与 `dist/AI-Engineering-Knowledge-Atlas.html` / `.sha256` / `manifest.json` 一致。

### 4.2 Clean clone 构建测试

步骤：克隆本地仓库到临时目录（HEAD `c9af403`）→ 创建新 `.venv` → `pip install -r requirements.txt`（成功）→ 运行卫生、三模式校验、固定日期构建、pytest。

结果：

| 步骤 | 结果 |
|---|---|
| 克隆后 `git ls-files dist` | `.gitkeep`、`AI-Engineering-Knowledge-Atlas.html`、`AI-Engineering-Knowledge-Atlas.html.sha256`、`manifest.json` |
| `check_repo_hygiene.py` | PASS（429 files considered / 425 scanned；canonical hash `1506e197...bbde8`，2,884,339 bytes） |
| validate × 3 模式 | 均为 `PASSED`，`0/0/0/1` |
| 固定日期 production build | `PASSED`；重建哈希 `1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8` |
| 与 canonical `.sha256` 比较 | **一致（match=True）** |
| pytest | `343 passed, 3 skipped in 50.60s` |
| `git status --short` | 空（重建输出位于忽略目录） |

clean clone 无需网络访问外部资源、无需仓库外文件即可完成校验、测试与字节级复现。

## 5. Standalone HTML 离线功能与链接验证

### 5.1 浏览器实测（Playwright MCP，本地静态服务加载单文件）

| 检查 | 实测结果 |
|---|---|
| 页面标题 | `AI 工程知识地图（AI Engineering Knowledge Atlas）` |
| 文章数量 / 发布状态 | 121 / 121 篇 `Published` |
| 搜索索引条目 | 128 |
| 搜索交互 | 输入“强化学习” → 状态“找到 19 个结果，显示前 12 个”；首条结果含“大模型强化学习 Module · 02.1.08”，链接 `#KA-N-000066`；点击后 hash 更新且目标存在 |
| 目录导航 | 121 个导航链接；`.nav-missing` 0；缺失目标 0 |
| 正文节点交叉引用 | 784 个 `.node-ref` 链接，缺失目标 0；点击 `#KA-N-000010` 后目标存在 |
| 全部内部链接 | 4,157 个 `a[href^="#"]`，缺失目标 0 |
| 外部资源引用 | `script[src]` / `link[href]` 数量 0 |
| 网络请求 | 仅 `GET AI-Engineering-Knowledge-Atlas.html => 200` 1 个请求（无 CDN、字体、脚本或 API 请求） |
| Console | 无应用脚本错误；仅本地测试服务器对浏览器自动请求 `favicon.ico` 返回 404（HTML 未引用 favicon，非产物缺陷） |

### 5.2 静态审计

- 121 个 `<article>` 全部 `data-content-status="Published"`。
- 搜索条目：content 121（Module 118 + Topic 3）、taxonomy 7（Track 7）；唯一 ID 128；Display Code/标题与 Registry 0 处不一致。
- 4,157 个 `href="#..."`、157 个唯一锚点、缺失 0；外部 script/link 0；CSS 远程 `url()` 0；`<!DOCTYPE html>`、`lang="zh-CN"`、搜索输入框存在。
- Manifest：`published_documents 121`、`published_modules 118`、`published_topics 3`、`unpublished_modules 0`、`search_entries 128`、`source_v1_v5 passed`、`artifact_v6 passed`。

## 6. 仓库卫生与工作树

- `python build/scripts/check_repo_hygiene.py`：`Repository hygiene: PASS`；当前跟踪文件凭证形态 0、个人绝对路径 0；`dist/` 仅 4 个白名单文件；canonical HTML 哈希与 manifest 一致。
- `git status --short`（最终报告提交后）：为空；`.venv/`、`__pycache__/`、`.pytest_cache/`、`dist/_repro/`、`dist/_archive/`、`dist/step-3.6.3-production/` 等均被忽略。
- 文本文件统一 UTF-8 + LF；规范 HTML 为 `-text` 保护，checkout 前后字节与哈希不变（clean clone 已验证）。
- 无未提交改动、无新 Release Record、无 Git Tag、无 GitHub 推送。

## 7. 未验证项与限制

- GitHub Actions 首次远端运行只能在推送后由 GitHub 实际执行；本地已执行与 CI 等价的门槛步骤（卫生、三模式校验、pytest、固定日期构建比较、自包含检查），Python 3.11/3.12 的远端矩阵运行尚未发生（本地验证环境为 3.13.16）。
- 公开仓库历史提交仍含旧本机路径文本（未重写历史）；不影响当前树卫生，但 Public 前建议按 GitHub 就绪评估处理。
- 除 3 个依赖未发布内容状态的测试跳过的既有设计外，无已知失败或阻塞项。

## 8. 最终状态

- Published Modules: **118/118**；Draft Modules: **0**；Missing Modules: **0**；Published Topics: **3/3**；发布内容文档: **121**。
- 全部质量门槛与 Step 3.6.3 已发布正文保持不变；V1–V6 三模式通过；全量 pytest 通过；clean clone 可通过固定日期重建出同一 HTML；Git 工作树干净。
- 待人工决策的唯一非阻塞事项：License 与 GitHub 公开范围（建议在决策前保持 Private）。
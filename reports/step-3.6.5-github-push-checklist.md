# Step 3.6.5 — Final GitHub Push Checklist

> **Superseded / Historical Status:** 本报告是历史审计记录，保留当时的事实、判断与验证结果；其中关于 License 未决、仓库维持 Private、公开范围或 Public 就绪度的阶段性结论，已被 Step 3.6.6 的 Split Licensing 正式决策与 Step 3.6.7 的 Public Repository Finalization 取代，不代表当前项目状态。当前授权与公开边界以 `LICENSE`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` 与 `docs/license-decision.md` 为准；本报告仅按最小方式脱敏个人路径与身份信息。

- **日期：** 2026-12-17
- **用途：** 用户手动创建 GitHub 仓库并首次推送前的逐项核对清单。本任务**未创建远程、未推送**。
- **配套命令：** `reports/step-3.6.5-github-push-commands.md`（可直接复制的 PowerShell / Bash 命令）。

## 0. 推送前置决策（人工）

- [ ] **选择仓库可见性：推荐 Private。** License 尚未决定，仓库无 `LICENSE`；在许可与公开范围决策完成前不应设为 Public（见 `reports/step-3.6.5-license-and-visibility-decision-brief.md`）。
- [ ] 若坚持 Public：先完成 License 决策与内容再分发权限核实，并按 `reports/step-3.6.5-historical-git-hygiene-report.md` 第 5 节处理历史旧本机路径（推荐方案 A：单提交干净导出），再推送。
- [ ] 确认不创建 Release Record 或 Git Release Tag；不启用加密打包。
- [ ] 确认 GitHub 账户已登录，且具备在目标 owner 下创建仓库的权限。

## 1. 本地仓库状态验收（已由本步实测通过）

| 检查项 | 验收值 | 状态 |
|---|---|---|
| 仓库根目录 | 含 `README.md`、`config/`、`registry/`、`tracks/`、`topics/`、`dist/` 等 | ✅ |
| 当前分支 / HEAD | `main` / `92d95abe5151868a0ab79c09b876d6c7bf3230f8`（验收基线；本清单所在提交会新增若干报告文件，最终 HEAD 以 `git log -1` 为准） | ✅ |
| 提交总数 | 115（验收基线） | ✅ |
| 工作树 | `git status --porcelain=v1` 为空（clean） | ✅ |
| 未跟踪文件 | 无（`git status` 无 `??` 项；临时/缓存/历史构建均被 `.gitignore` 忽略） | ✅ |
| 远程 | 无（`git remote -v` 为空） | ✅ |
| 标签 / Stash | 无（`git tag`、`git stash list` 为空） | ✅ |
| 引用完整性 | `git fsck --full --strict` 无错误；唯一引用 `refs/heads/main` | ✅ |
| 受跟踪文件总数 | 434（验收基线；本步新增 5 份报告后为 439） | ✅ |
| 权威源跟踪 | `tracks/` 7 个 README + 118 篇 Module；`topics/` 3 篇；`registry/` 7 个 YAML；`governance/` 8 个文件；`schemas/` 8 个；`build/` 36 个；`config/` 3 个 | ✅ |
| 文档跟踪 | `README.md` + `docs/` 8 份 + `build/README.md` | ✅ |
| 报告跟踪 | `reports/` 全部阶段报告与审查记录（含 `step-3.6.4-*` 与 `step-3.6.5-*`） | ✅ |
| Standalone HTML 跟踪 | `dist/AI-Engineering-Knowledge-Atlas.html`、`.sha256`、`manifest.json`、`.gitkeep`（`dist/` 仅此 4 个受跟踪文件） | ✅ |
| `.gitignore` 白名单 | `.venv/`、缓存、`dist/` 下 dev/validation/历史 step/repro/ZIP/`_archive` 等均忽略 | ✅ |
| `.gitattributes` | 规范 HTML 标记 `-text -diff`，`reports/browser-evidence/**` 二进制，全局 `eol=lf` | ✅ |
| CI 配置 | `.github/workflows/ci.yml` 存在（Python 3.11/3.12/3.13 矩阵） | ✅ |
| 测试 | `pytest`：343 passed, 3 skipped（本地与 clean clone） | ✅ |
| V1–V6 | development / validation / production 三模式均为 `0 ERROR / 0 CRITICAL / 0 WARNING / 1 INFO`，`PASSED` | ✅ |
| HTML 哈希 | SHA-256 `1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`，2,884,339 bytes；`.sha256` 与 `manifest.json` 一致 | ✅ |
| 固定日期复现 | clean clone 以 `--build-date 2026-12-17T00:00:00Z` 重建，SHA-256 与 canonical 完全一致 | ✅ |
| 当前树卫生 | `check_repo_hygiene.py`：PASS；凭证 0、个人绝对路径 0、`dist/` 白名单通过 | ✅ |
| 历史卫生 | 凭证 0；旧本机路径 11 行 / 7 个提交（已记录，未重写；Private 推送不受公开影响） | ✅（Private 路径） |
| License | 未创建 `LICENSE`（符合未决状态）；README / docs 已声明 | ✅ |

## 2. 在 GitHub 创建空仓库

1. 登录 GitHub，进入 **New repository**。
2. **Repository name：** `ai-engineering-knowledge-atlas`（可自定，后续命令同步替换）。
3. **Description（可选）：** 例如 `AI Engineering Knowledge Atlas — Markdown/YAML source and standalone offline HTML reader`。
4. **Visibility：** 选择 **Private**（推荐；除非已完成 License/公开范围/历史路径决策才选 Public）。
5. **不要勾选** “Add a README file”、“Add .gitignore”、“Choose a license”——保持远端为空仓库，避免首次推送产生无关提交或冲突。
6. 点击 **Create repository**。

也可使用 GitHub CLI（可选）：`gh repo create <GITHUB_USER>/ai-engineering-knowledge-atlas --private --description "AI Engineering Knowledge Atlas"`（不添加 `--add-readme` 等参数）。

## 3. 推送前本地复核

在仓库根目录执行（完整命令见 `reports/step-3.6.5-github-push-commands.md`）：

- [ ] `git status --short` → 空。
- [ ] `git rev-parse --abbrev-ref HEAD` → `main`。
- [ ] `git remote -v` → 空（尚无远程）。
- [ ] `python build/scripts/check_repo_hygiene.py` → `Repository hygiene: PASS`。
- [ ] 需要时重跑：`pytest build/tests -q`、`validate.py` 三模式。
- [ ] 核对 `dist/AI-Engineering-Knowledge-Atlas.html` 的 SHA-256 与 `.sha256` 一致（`1506e197...bbde8`）。
- [ ] 确认 `.venv/`、`.pytest_cache/`、`dist/` 临时目录未被加入暂存区。

## 4. 添加远程并推送

- [ ] 添加 `origin`（HTTPS 或 SSH，二选一）：
  - HTTPS：`git remote add origin https://github.com/<GITHUB_USER>/ai-engineering-knowledge-atlas.git`
  - SSH：`git remote add origin git@github.com:<GITHUB_USER>/ai-engineering-knowledge-atlas.git`
- [ ] `git remote -v` 确认地址正确。
- [ ] `git push -u origin main`。
- [ ] 若 GitHub 要求认证：HTTPS 使用 Personal Access Token / Git Credential Manager；SSH 使用已登记的公钥。不要把 token 写入仓库文件或远程 URL 持久化到 `git config`。

## 5. 推送后验证

- [ ] `git ls-remote --heads origin` 显示 `refs/heads/main` 与本地 `git rev-parse HEAD` 一致。
- [ ] `git branch -vv` 显示 `main` 已跟踪 `origin/main` 且同步。
- [ ] GitHub 仓库页面确认：
  - [ ] 可见性与预期一致（Private）。
  - [ ] `README.md` 正常渲染，含当前状态与 `docs/` 链接。
  - [ ] `dist/AI-Engineering-Knowledge-Atlas.html`（2,884,339 bytes）及 `.sha256`、`manifest.json` 存在。
  - [ ] `tracks/` 下 7 个 Track 目录、118 篇 `modules/*.md` 存在。
  - [ ] `topics/` 下 3 篇 Topic Markdown 存在。
  - [ ] `registry/` 7 个 YAML、`governance/` 8 个文件、`schemas/`、`build/`、`docs/`、`reports/step-3.6.4-*` 与 `reports/step-3.6.5-*` 存在。
  - [ ] `.github/workflows/ci.yml` 被识别，Actions 出现 CI 运行。
- [ ] 克隆验证（推荐在仓库外临时目录执行，命令见配套文档）：
  - [ ] `git clone --depth 1 <remote-url> <verify-dir>` 成功。
  - [ ] `dist/` 下 4 个文件存在，HTML 的 SHA-256 与 `.sha256` 一致。
  - [ ] `tracks/*/modules/*.md` = 118，`topics/*/*.md` = 3，`registry/` = 7。
  - [ ] `python build/scripts/check_repo_hygiene.py` → PASS。
- [ ] GitHub Actions：等待首次 CI 完成并确认三版本矩阵（Python 3.11 / 3.12 / 3.13）均通过；若失败，查看日志并仅修复环境/CI 问题，不修改已发布正文、Taxonomy 或降低校验强度。
- [ ] 确认未意外创建 Tag 或 Release；未推送其他分支或历史改写版本。

## 6. 推送后边界与回退提示

- 若误设为 Public：立即在 GitHub **Settings → Danger Zone → Change visibility** 改回 Private，或删除远程仓库；本地仓库与历史不受影响。
- Public 仓库若要回退历史暴露，仅靠改回 Private 不能撤回已被克隆/抓取的内容；因此务必在创建时确认可见性。
- 本任务禁止项均已遵守：未创建远程、未 push、未创建 Release Record / Git Tag、未加密、未新增 License、未修改已发布内容 / Taxonomy / Canonical ID / Display Code / V1–V6。
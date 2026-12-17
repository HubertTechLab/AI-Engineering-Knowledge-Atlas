# Step 3.6.5 — Historical Git Hygiene Report

> **Superseded / Historical Status:** 本报告是历史审计记录，保留当时的事实、判断与验证结果；其中关于 License 未决、仓库维持 Private、公开范围或 Public 就绪度的阶段性结论，已被 Step 3.6.6 的 Split Licensing 正式决策与 Step 3.6.7 的 Public Repository Finalization 取代，不代表当前项目状态。当前授权与公开边界以 `LICENSE`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` 与 `docs/license-decision.md` 为准；本报告仅按最小方式脱敏个人路径与身份信息。

- **日期：** 2026-12-17
- **仓库基线：** `main` 分支，HEAD `92d95abe5151868a0ab79c09b876d6c7bf3230f8`（Step 3.6.4 最终报告提交）；共 115 个提交，434 个受跟踪文件；无远程、无 Tag、无 Stash；工作树干净。
- **检查方式：** 直接对 Git 对象与全历史 diff 重新扫描（不沿用 Step 3.6.4 结论）：`git log -p --all` 逐条新增行扫描；对全部 115 个提交快照执行 `git grep`；使用 `build/scripts/check_repo_hygiene.py` 的全部凭证与路径规则；`git fsck --full --strict`。

## 1. 结论摘要

| 检查项 | 结果 |
|---|---|
| 历史中的凭证/密钥形态（GitHub token、API key、AWS access key、私钥块、字面量 secret 赋值） | **0 命中**（全历史） |
| 历史中的本机绝对路径 | **11 条新增行**，分布在 **7 个引入提交**（7 个报告文件）；涉及 110/115 个提交快照 |
| 个人信息内容 | 仅本地目录命名（脱敏后记为 `<local-workspace>` 结构）与一处 Windows 账户文件夹名（`<redacted>`）；**无真实姓名、邮箱之外的账号、密钥或第三方个人数据** |
| 提交作者元数据 | 115 个提交均为同一作者身份（标准 Git 作者名与邮箱，推送后 GitHub 会正常展示） |
| 是否执行历史重写 | **否**（理由见第 4 节；备用方案见第 5 节） |
| 重写前后 HEAD | 未重写：重写前 HEAD = 重写后 HEAD = `92d95abe5151868a0ab79c09b876d6c7bf3230f8` |
| 当前树卫生 | `Repository hygiene: PASS`（凭证 0、个人绝对路径 0） |
| 仓库完整性 | `git fsck --full --strict` 无输出；唯一引用 `refs/heads/main`；无 Tag、无远程、无 Stash |

## 2. 受影响提交与精确内容

各行的仓库路径前缀均为本机归档目录结构（脱敏后记为 `<local-workspace>`）；为避免在当前树中再次引入本机路径，本报告不逐字复刻本机绝对路径。

| # | 引入提交 | 日期 | 文件 | 行数 | 内容性质 |
|---|---|---|---|---|---|
| 1 | `770b32b9c03d57ff701c9dba31fd10ecad2a3c71` | 2026-12-15 | `reports/step-3.5.4-build-pipeline.md` | 2 | ①“仓库：”行写明本机仓库绝对路径；②`file:///` 本地打开示例含盘符与本地归档目录前缀 |
| 2 | `fd200b4601cddc4b235740516d7b8c2e3089e261` | 2026-12-15 | `reports/step-3.5.4-finalization.md` | 1 | “仓库：”行写明本机仓库绝对路径 |
| 3 | `8ab4fda89727012aac97562e1f231950459c0fb4` | 2026-12-15 | `reports/step-3.5.5-phase-a.md` | 1 | “仓库：”行写明本机仓库绝对路径 |
| 4 | `5e522fcd474a317dc580431620ed4a37f82a2a40` | 2026-12-15 | `reports/step-3.5.5-phase-a-review-and-remediation.md` | 1 | “仓库：”行写明本机仓库绝对路径 |
| 5 | `1ef95e56a5b69b9f4353b4d581e0107980a8c4e7` | 2026-12-17 | `reports/step-3.6.2-final-content-completion-report.md` | 1 | `Repository:` 行写明本机仓库绝对路径（正斜杠写法） |
| 6 | `fd84f314e31bbdb8a63f90bf45de1b58647a6212` | 2026-12-16 | `reports/step-3.5.7-p7b-clean-candidate-build-archive-backup.md` | 2 | ①仓库外备份目录的本机绝对路径；②恢复验证临时目录路径，包含 Windows 账户文件夹名与 `AppData/Local/Temp` |
| 7 | `63a83a172aadd006f693420c85f89c384c463519` | 2026-12-17 | `reports/step-3.6.3-final-handoff-report.md`（1 行）、`reports/step-3.6.3-production-build.json`（2 行） | 3 | `Repository:` 行与构建 JSON 中 `artifact` / `manifest` 的本机绝对路径（JSON 转义写法） |

计数口径说明：Step 3.6.4 报告给出的粗略计数为“15 行”，本步逐行复核为 **11 条新增行**（7 个引入提交），另有 `d53a04371b05e405108519ccc5cffa4af45f63c4` 中对应的 10 条删除行（Step 3.6.4 脱敏提交）。实质受影响范围一致：7 个报告文件中的旧本机路径文本。上游扫描曾把 `file://` 说明文字误计为盘符路径，本报告已剔除该误报。

### 2.1 逐项定性

- **本地目录/归档命名：** 暴露维护者本机的项目归档目录结构（脱敏后记为 `<local-workspace>`），属于个人目录路径；不含用户名、公司名或敏感项目名。
- **Windows 账户文件夹名：** 仅第 6 项临时目录路径包含账户文件夹名，可用于猜测维护者本机 Windows 用户名；不含密码、令牌或机器服务信息。
- **凭证与密钥：** 对全历史新增/删除行应用 GitHub token、`sk-` API key、AWS access key、私钥块、`password`/`secret`/`token` 字面量赋值规则，**全部 0 命中**；仓库内无 `.env`、`.pem`、`.key` 文件。
- **第三方个人信息：** 未发现。

## 3. 影响范围

- 首个受影响提交 `770b32b` 是仓库第 6 个提交（按时间正序）；其后 110/115 个提交的快照均包含至少一处旧本机路径，直到 `d53a043` 才从当前树移除。
- 当前工作树（HEAD `92d95ab`）已无任何本机绝对路径；`check_repo_hygiene.py` 结果 `PASS`（434 个跟踪文件，430 个扫描，4 个跳过；凭证 0、个人路径 0）。

## 4. 为什么本步不重写历史

按任务要求评估了“历史保留式重写”（`git filter-repo` 当前环境未安装，仅有内置 `git filter-branch`）。综合证据后判断：**重写的破坏面显著大于历史中残留路径的敏感度，属于不成比例的变更**，因此不执行重写。

1. **敏感度低：** 仅目录命名与一个账户文件夹名，无凭证、无密钥、无第三方个人信息。
2. **改写会改变 110/115 个提交的哈希：** 首个受影响提交位于第 6 个提交，重写将使后续所有提交（含正式构建 provenance 提交 `c7c93e12a738aeaaa1888bb5325f241414a09564`）哈希全部失效。
3. **仓库内存在大量对旧提交哈希的审计引用：** 17 个受跟踪文件引用了 40 位提交哈希，包括 `dist/manifest.json`（`provenance.git_commit = c7c93e1...`）、`docs/html-artifact-policy.md`、`releases/index.json`、两个历史 candidate 的 `build-record.json` / `manifest.json`、`CHANGELOG.md` 以及 8 份阶段报告（含 Step 3.5.5 至 Step 3.6.4 的审计与交接记录）。重写后这些引用将全部无法解析；若同时改写这些记录与 manifest，相当于篡改审计证据与受控产物的 provenance，代价更高。
4. **尚未推送：** 仓库没有远程，历史仅存在于本地；按 License 与可见性决策简报，建议先以 **Private** 仓库托管，历史不会公开暴露。
5. **备份与可恢复性要求：** 任务要求若重写必须记录前后 HEAD 并保留可恢复备份；不重写则 `92d95ab...` 保持不变，无需备份改写。

## 5. 若未来选择 Public：清晰替代方案

在任何 Public 推送之前，必须先完成两件事：① License 与内容再分发权限决策（见 `reports/step-3.6.5-license-and-visibility-decision-brief.md`）；② 处理本报告第 2 节的历史路径。可选路径：

### 方案 A（推荐）：单提交干净导出，原仓库保留为本地历史归档

不修改当前仓库历史；把当前干净树导出为独立目录中的“初始提交”再推送到 Public 仓库。

```powershell
# 在仓库根目录执行；<export-dir> 为仓库外的临时/独立目录（例如 $env:TEMP 下的新目录）
git clone --no-local . <export-dir>
Set-Location <export-dir>
git checkout --orphan public-main
git add -A
git commit -m "chore: initial public import of AI Engineering Knowledge Atlas"
git remote add public https://github.com/<GITHUB_USER>/ai-engineering-knowledge-atlas.git
git push public public-main:main
```

- 优点：Public 仓库仅含当前干净树的一个提交，不含历史路径；当前本地仓库完整保留 115 个提交、审查轨迹与哈希引用。
- 注意：`dist/manifest.json` 的 provenance 仍记录原正式构建提交 `c7c93e1...`（该提交保留在本地归档仓库中）；导出仓库的 `git log` 中不会出现该哈希，需在仓库说明或交接记录中注明“Canonical HTML 的 provenance 指向完整历史归档仓库中的正式构建提交”。公共仓库若被重建构建，新 manifest 会记录公共仓库自己的 HEAD，HTML 字节 SHA-256 不变。

### 方案 B（不推荐）：经审批的历史重写

1. 先做完整镜像备份：`git clone --mirror . <backup-dir>`，记录备份 HEAD 与 `git rev-parse HEAD`（`92d95ab...`）。
2. 安装 `git filter-repo`（`pip install git-filter-repo`）并执行路径替换规则，或使用 `git filter-branch`。
3. 重写后需同步更新 17 个文件中的旧提交哈希引用与 `dist/manifest.json` provenance（或接受审计链断链并在报告中声明）。
4. 重写会改变所有后续提交哈希；验证 `git fsck`、分支/引用后，记录前后 HEAD，最后以新历史推送。

### 当前推荐

**保持当前历史不变，先以 Private 仓库推送。** 若未来改为 Public，优先采用方案 A。

## 6. 本次复核命令与可复现证据

```powershell
git rev-parse --show-toplevel
git rev-parse HEAD
git rev-list --count HEAD
git log --format="%H|%ad|%s" --date=short --all
git log -p --all        # 对新增行应用 hygiene 规则与路径模式
git grep -l -F "<local-workspace>" <commit>   # 对全部提交快照复核（占位符）
git fsck --full --strict
git show-ref
git remote -v
git status --porcelain=v1
.\.venv\Scripts\python.exe build\scripts\check_repo_hygiene.py
```

- 结果：`fsck` 无错误；唯一引用 `92d95abe5151868a0ab79c09b876d6c7bf3230f8 refs/heads/main`；工作树为空；卫生检查 `PASS`。
- 本报告新增后仍通过同一卫生检查（报告文本不含本机盘符绝对路径）。
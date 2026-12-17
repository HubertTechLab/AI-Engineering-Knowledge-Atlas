# Step 3.6.5 — Exact GitHub Push Commands

> **Superseded / Historical Status:** 本报告是历史审计记录，保留当时的事实、判断与验证结果；其中关于 License 未决、仓库维持 Private、公开范围或 Public 就绪度的阶段性结论，已被 Step 3.6.6 的 Split Licensing 正式决策与 Step 3.6.7 的 Public Repository Finalization 取代，不代表当前项目状态。当前授权与公开边界以 `LICENSE`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` 与 `docs/license-decision.md` 为准；本报告仅按最小方式脱敏个人路径与身份信息。

- **日期：** 2026-12-17
- **说明：** 以下命令由用户手动执行；本任务**未创建远程、未执行 push**。请将 `<GITHUB_USER>` 替换为你的 GitHub 用户名，`<REPO_ROOT>` 替换为本仓库根目录，`<VERIFY_DIR>` 替换为仓库外的临时验证目录。建议先选择 **Private**（原因见 `reports/step-3.6.5-license-and-visibility-decision-brief.md`）。

## 1. 创建 GitHub 仓库

**方式 A — GitHub 网页（推荐）：**

1. 打开 `https://github.com/new`。
2. Repository name 填 `ai-engineering-knowledge-atlas`。
3. Visibility 选择 **Private**（仅当已完成许可与公开范围决策、并处理完历史路径后才选 Public）。
4. 不勾选 Add a README / .gitignore / license，保持空仓库。
5. 点击 **Create repository**。

**方式 B — GitHub CLI（可选）：**

```powershell
gh auth status
gh repo create <GITHUB_USER>/ai-engineering-knowledge-atlas --private --description "AI Engineering Knowledge Atlas"
```

## 2. 推送前预检（PowerShell，Windows）

```powershell
# 进入仓库根目录
Set-Location '<REPO_ROOT>'

# 分支、提交、工作树、远程预检
git rev-parse --abbrev-ref HEAD          # 期望: main
git log -1 --oneline                     # 期望: 含 step 3.6.5 final acceptance 提交
git status --short                       # 期望: 无输出
git remote -v                            # 期望: 无输出
git fsck --full --strict                 # 期望: 无错误输出

# 卫生与 HTML 哈希预检（使用项目虚拟环境）
.\.venv\Scripts\python.exe build\scripts\check_repo_hygiene.py
$actual   = (Get-FileHash dist\AI-Engineering-Knowledge-Atlas.html -Algorithm SHA256).Hash.ToLower()
$expected = (Get-Content dist\AI-Engineering-Knowledge-Atlas.html.sha256).Split(' ')[0]
"actual=$actual"; "expected=$expected"; "match=$($actual -eq $expected)"
```

期望输出摘录：`Repository hygiene: PASS`；`match=True`；`actual=1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`。

## 3. 添加远程并推送（PowerShell，Windows）

```powershell
# 仍在仓库根目录
# 二选一：HTTPS 或 SSH
git remote add origin https://github.com/<GITHUB_USER>/ai-engineering-knowledge-atlas.git
# git remote add origin git@github.com:<GITHUB_USER>/ai-engineering-knowledge-atlas.git

git remote -v                            # 确认 origin 地址
git push -u origin main
```

说明：HTTPS 推送时按提示通过 Git Credential Manager 或 Personal Access Token 认证；不要把 token 写入远程 URL 或仓库文件。

## 4. 推送后验证远程引用与内容（PowerShell，Windows）

```powershell
# 确认本地与远程引用一致
git ls-remote --heads origin             # 期望: refs/heads/main 与本地 HEAD 相同
git rev-parse HEAD
git branch -vv                           # 期望: main 跟踪 origin/main，领先/落后为 0

# 在仓库外临时目录做干净克隆验证
$verify = '<VERIFY_DIR>'
if (Test-Path $verify) { Remove-Item -Recurse -Force $verify }
git clone --depth 1 https://github.com/<GITHUB_USER>/ai-engineering-knowledge-atlas.git $verify
Set-Location $verify

git rev-parse HEAD
git status --short                       # 期望: 无输出

# 受跟踪内容清单核对
git ls-files dist                        # 期望 4 行: .gitkeep, HTML, .sha256, manifest.json
(git ls-files 'tracks/*/modules/*.md').Count   # 期望: 118
(git ls-files 'tracks/*/README.md').Count      # 期望: 7
(git ls-files 'topics/*/*.md').Count           # 期望: 3
(git ls-files 'registry/*').Count              # 期望: 7
(git ls-files 'governance/*').Count            # 期望: 8
(git ls-files 'docs/*').Count                  # 期望: 8
(git ls-files 'reports/step-3.6.5-*').Count    # 期望: 5
(git ls-files | Measure-Object).Count          # 期望: 439

# Standalone HTML 哈希核对
$actual   = (Get-FileHash dist\AI-Engineering-Knowledge-Atlas.html -Algorithm SHA256).Hash.ToLower()
$expected = (Get-Content dist\AI-Engineering-Knowledge-Atlas.html.sha256).Split(' ')[0]
"actual=$actual"; "match=$($actual -eq $expected)"

# 仓库卫生核对（可使用系统 Python 或新建 venv，依赖仅卫生脚本所需标准库）
python build\scripts\check_repo_hygiene.py
```

## 5. 推送后验证（Bash，Linux / macOS / WSL / Git Bash）

```bash
cd <REPO_ROOT>

git rev-parse --abbrev-ref HEAD          # 期望: main
git status --short                       # 期望: 空

git remote add origin https://github.com/<GITHUB_USER>/ai-engineering-knowledge-atlas.git
# 或: git remote add origin git@github.com:<GITHUB_USER>/ai-engineering-knowledge-atlas.git

git push -u origin main
git ls-remote --heads origin
git branch -vv
```

干净克隆验证：

```bash
VERIFY_DIR=<VERIFY_DIR>
rm -rf "$VERIFY_DIR"
git clone --depth 1 https://github.com/<GITHUB_USER>/ai-engineering-knowledge-atlas.git "$VERIFY_DIR"
cd "$VERIFY_DIR"

git rev-parse HEAD
git status --short

git ls-files dist
git ls-files 'tracks/*/modules/*.md' | wc -l   # 期望: 118
git ls-files 'topics/*/*.md' | wc -l           # 期望: 3
git ls-files 'registry/*' | wc -l              # 期望: 7
git ls-files 'governance/*' | wc -l            # 期望: 8
git ls-files 'docs/*' | wc -l                  # 期望: 8
git ls-files 'reports/step-3.6.5-*' | wc -l    # 期望: 5
git ls-files | wc -l                           # 期望: 439

(cd dist && sha256sum -c AI-Engineering-Knowledge-Atlas.html.sha256)
# 期望: AI-Engineering-Knowledge-Atlas.html: OK

# 可选：完整复现验证（需要 Python 3.11+）
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python build/scripts/check_repo_hygiene.py
python build/scripts/build.py --mode production --build-date 2026-12-17T00:00:00Z \
  --out dist/_verify/AI-Engineering-Knowledge-Atlas.html
sha256sum dist/_verify/AI-Engineering-Knowledge-Atlas.html
# 期望与 1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8 一致
```

## 6. 验证 GitHub Actions 首次运行

```powershell
# 若已安装 GitHub CLI
gh run list --limit 5
gh run watch
```

或在 GitHub 仓库页面 **Actions** 标签查看 `CI` 工作流：应运行 Python 3.11 / 3.12 / 3.13 三个矩阵任务，步骤包含卫生检查、三模式校验、全量 pytest、固定日期重建与 canonical 哈希比较、自包含检查。

## 7. 常用故障处理

| 现象 | 处理 |
|---|---|
| `remote origin already exists` | `git remote set-url origin <正确地址>`，或 `git remote remove origin` 后重新添加 |
| `rejected ... fetch first` | 说明远端非空（创建仓库时误勾选了 README 等）；确认远端无需要保留的内容后，按团队流程处理，不要盲目强推 |
| 认证失败（HTTPS） | 使用 Git Credential Manager 登录，或使用带 `repo` 权限的 Personal Access Token；不要把 token 写入文件或 URL |
| 认证失败（SSH） | `ssh -T git@github.com` 检查公钥是否已添加到 GitHub 账户 |
| CI 中 3.11 / 3.12 失败 | 查看 Actions 日志；本地仅在 Python 3.13.16 验证，若依赖或语法不兼容 3.11/3.12，仅修复兼容性问题，不改变内容、Taxonomy 或校验强度 |
| 误设为 Public | 立即在 GitHub Settings → Danger Zone 改回 Private 或删除该远程仓库；若已公开抓取则无法撤回，需按决策简报评估 |

## 8. 约束提醒

- 不创建 Release Record 或 Git Release Tag。
- 不改写已推送历史（若未来需要 Public 干净历史，按 `reports/step-3.6.5-historical-git-hygiene-report.md` 第 5 节的独立导出方案执行，而不是对已推送分支强推）。
- 未创建任何远程、未执行任何 push；以上命令全部留给用户手动执行。
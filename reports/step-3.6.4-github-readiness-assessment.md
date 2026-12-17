# Step 3.6.4 — GitHub Readiness Assessment

> **Superseded / Historical Status:** 本报告是历史审计记录，保留当时的事实、判断与验证结果；其中关于 License 未决、仓库维持 Private、公开范围或 Public 就绪度的阶段性结论，已被 Step 3.6.6 的 Split Licensing 正式决策与 Step 3.6.7 的 Public Repository Finalization 取代，不代表当前项目状态。当前授权与公开边界以 `LICENSE`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` 与 `docs/license-decision.md` 为准；本报告仅按最小方式脱敏个人路径与身份信息。

- **日期：** 2026-12-17
- **结论：** 本地仓库已达到“可安全准备 GitHub 托管”的工程状态（文档、`.gitignore`、CI、卫生检查、可复现构建、测试全部就绪），**但正式对外（Public）发布尚未就绪**，原因仅是 License 与公开范围尚未由项目权利人决策。在决策前建议保持 GitHub 仓库为 **Private**，或继续仅本地保存。本评估不对 License 作法律判断。

## 1. 就绪度总览

| 领域 | 状态 | 证据 / 说明 |
|---|---|---|
| `.gitignore` 与仓库结构 | 就绪 | `dist/` 白名单仅放行规范 HTML、`.sha256`、`manifest.json` 与 `.gitkeep`；`.venv/`、缓存、临时/历史构建、ZIP 忽略 |
| README 与仓库文档 | 就绪 | 根 `README.md` + `docs/` 8 份文档 + `build/README.md` 更新；中文为主，覆盖安装、构建、验证、架构、目录、Taxonomy/ID、生命周期/审查、HTML 政策、维护贡献、License |
| GitHub Actions CI | 就绪（待首次远端运行验证） | `.github/workflows/ci.yml`：Python 3.11/3.12/3.13 矩阵，三模式校验、全量 pytest、卫生检查、固定日期 HTML 复现与自包含检查 | 
| 分支与提交约定 | 就绪 | 文档化于 `docs/maintenance-and-contribution.md`：`main`、短生命周期分支、Conventional Commits、状态转换分开提交 |
| 敏感信息扫描（当前树） | 通过 | `check_repo_hygiene.py` 扫描当前跟踪文件：凭证形态 0 命中；个人绝对路径 0 命中；无 `.env`、私钥或密钥文件 |
| 本地绝对路径扫描（当前树） | 通过 | 历史报告中本机路径已脱敏为本机无关占位符或仓内相对路径；当前跟踪文件扫描 0 命中 |
| Git 历史卫生 | 需决策（非阻塞） | 未重写历史；`git log -p --all` 扫描显示旧提交中仍含 15 行 Windows 本机绝对路径，**未发现**凭证形态命中 |
| License 决策 | **未决（人工）** | 无 `LICENSE` 文件；`docs/license-decision.md` 与 `README.md` 明确声明未授权，不臆造许可证 |
| 公开范围决策 | **未决（人工）** | Public 会暴露全部 Markdown/YAML 正文、Registry、治理记录、逐篇审查分数与历史报告，不仅是 HTML |
| 发布流程 | 受控但未执行 | 未创建 Release Record / Git Tag，未生成加密包；Atlas 版本 `0.1.0 (preview)` |
| 远程推送 | 未执行（按任务禁止） | 本地 `main`，无远程配置；推送需维护者手动执行 |

## 2. 敏感信息与本地路径扫描结果

以当前 HEAD（报告提交之前为 `c9af403`，加上本批 reports 后同样应通过）运行 `python build/scripts/check_repo_hygiene.py`：

- 结果 `PASS`；考虑 429 个跟踪文件（clean clone），425 个文本扫描、4 个跳过（规范 HTML 独立哈希校验、二进制证据图片等）。
- 扫描规则：Windows 盘符绝对路径、POSIX 用户目录路径、GitHub token 形态、API key 形态、AWS access key ID、私钥块、字面量 secret 赋值。
- 当前跟踪文件命中：**0**（个人路径 0、凭证 0）。
- 受跟踪大文件：仅规范 HTML（2.88 MB）在大小检查中显式豁免并按 SHA-256 校验；其余跟踪文件均 ≤ 1.5 MB。唯一二进制证据为 `reports/browser-evidence/edge.png`（Step 3.6.3 既有证据）。
- 历史提交：`git log -p --all` 全历史扫描仅命中旧 `windows-absolute-path` 15 行，无凭证类规则命中。因历史改写具有破坏性且不在本次授权范围，未重写历史。

## 3. License 决策（人工待决）

当前状态：**未决定**。未添加任何 `LICENSE`，也未在 README 中声称任何授权。

建议：

1. 在 License 决策完成前，将 GitHub 仓库设为 **Private**。
2. 由项目权利人明确：代码与内容的许可是否一致、是否允许商业使用/再分发/衍生作品、第三方引用内容的归属边界、审查/治理记录是否公开。
3. 决策后按 `docs/license-decision.md` 第 4 节添加 `LICENSE`/`NOTICE` 并更新 `README.md` 与文档。

## 4. 推送前建议处理的事项

### 4.1 需要人工决策（唯一实质待决项）

- **License 与公开范围：** 选择 Private 先推送，或确定 License 及公开内容范围后再考虑 Public。

### 4.2 推送时建议执行（无需改代码）

1. 在 GitHub 创建空仓库（建议 Private），添加 `origin` 远程后由维护者手动推送 `main`；本任务未配置远程、未推送。
2. 首次推送后确认 GitHub Actions 实际运行通过（本地无法替代首次远端运行；矩阵中 3.13 已在本地与 clean clone 验证，3.11/3.12 为声明支持范围）。
3. 如未来决定 Public：二选一处理历史中的 15 行旧本机路径：
   - 推荐：将当前干净状态导出为一个新的单提交仓库再推送（保留本仓库为本地历史归档）；
   - 或执行经过审批的历史重写（会改变所有提交哈希，需协调）。
4. 仅在明确发布决策后才创建 Release Record / Git Tag；当前任务明确禁止创建。

### 4.3 分支与提交约定摘要

- 默认分支 `main`；建议开启分支保护（要求 CI 通过、禁止强推/直接推送）与 PR 评审（由维护者决定）。
- 提交前缀：`docs:`、`fix:`、`test:`、`ci:`、`chore:`、`content(KA-N-XXXXXX):`、`governance:`。
- 内容生命周期转换分开提交（`Accepted` 中间态保留在历史）。
- 不提交 `.venv/`、缓存、临时构建、个人绝对路径、凭证、未批准 License。

## 5. 公开仓库暴露面提醒

如将仓库设为 Public，以下内容都会公开，而不只是 HTML：

- 121 篇 Markdown 正文与 Frontmatter（含 111 篇的审查日期 2026-12-17、10 篇 2026-12-15，以及 `review_status`、`content_version` 等）；
- `registry/` 全部节点定义、Scope、别名、关系、69 条资源与 424 条 Resource Link；
- `governance/` 全部规则与 D-13 至 D-30 决策记录；
- `reports/` 的逐篇审查记录（111 份）、19 份批次报告、阶段审计/构建报告与历史构建 JSON；
- 构建代码、测试、模板、CI 配置、受控 HTML 三件套。

这些内容已清除凭证形态与个人绝对路径，但“是否适合公开”是治理与商业决策，不能由自动扫描替代。

## 6. 结论

- Private 托管：**可推送**（本地工程条件全部满足；仅需维护者手动添加远程并推送）。
- Public 托管：**暂不建议**，待 License 与公开范围决策完成，并按 4.2 处理历史路径后再执行。
- 无需再经历大型开发阶段即可推送；后续仅剩人工决策与常规远端首次运行确认。
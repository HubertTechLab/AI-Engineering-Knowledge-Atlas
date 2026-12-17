# Repository Change Verification Protocol

**仓库变更验证协议**

**状态：** 生效（2026-12-17 由项目权利人批准引入）
**适用范围：** 本仓库的一切修改，无论是维护者本人、贡献者还是 AI Agent 实施
**配套文件：** `reports/verification/verification-ledger.yaml`（验证台账）、`reports/verification/change-records/`（工作包变更记录）、`build/scripts/check_verification_ledger.py`（台账结构校验）

## 1. 为什么需要这套协议

本仓库已经不是一次性的知识文件夹，而是包含 Markdown / YAML 内容、Registry、Python 构建系统、校验器、测试、CI、Standalone HTML、Git 历史与授权体系的完整工程。每次修改后只凭执行者口头声称"改好了"不可接受；但也不必每改一个文件就把全量测试、全部内容和历史审计重跑一遍。

本协议的核心原则：

> **每次修改都做与影响范围相匹配的验证；每个工作包结束时做完整回归；准备 Push 或正式交付前再做全量状态核验。**

任何执行者（包括 AI Agent）在修改本仓库之前必须先阅读本协议，修改后按本协议执行验证并更新台账。仓库根目录的 `AGENTS.md` 是 Agent 的入口说明。

## 2. 三种验证级别

### L1 — Change Verification（每次修改必做）

适用于单次文件修改、Bug 修复、文档更新、配置调整之后。

- `git status` 与 `git diff --stat`：变更只涉及预期文件；
- 没有意外删除、覆盖或未跟踪文件，没有覆盖他人未提交的工作；
- 修改内容符合当前治理决策（见 `docs/maintenance-and-contribution.md` 第 1 节）；
- 与变更直接相关的专项测试通过（按第 4 节触发矩阵）；
- `git diff --check` 无空白错误；
- `python build/scripts/check_repo_hygiene.py --include-untracked` 通过；
- 工作树状态与提交边界合理。

### L2 — Integration Verification（每个工作包结束时必做）

适用于一个完整功能、修复批次、文档治理工作包完成之后，以及任何 Git 提交之前。

- 全量 `pytest`；
- `validate.py` development / validation / production 三模式；
- 仓库卫生与隐私扫描（当前工作树，含未跟踪文件）；
- 关联文档与交叉引用（由 `test_repository_finalization.py` 覆盖）；
- 固定日期 Production 构建及 HTML SHA-256 与规范产物比对；
- 授权清单一致性（`CODE-LICENSE-MAP.md`，由 `test_repository_finalization.py` 覆盖）；
- 验证台账结构有效（`check_verification_ledger.py`）；
- Git 工作树与提交记录复核。

### L3 — Release / Public Readiness Verification（公开前必做）

适用于 Public Push、重大版本交付、正式归档之前。L3 必须在 L2 全部为 `Valid` 的基础上执行。

- 从干净 Clone 独立安装并构建（见 `docs/setup-and-build.md`）；
- 完整 CI 通过（`.github/workflows/ci.yml`）；
- 全量内容与 Registry 一致性；
- License 与第三方材料边界（`LICENSE`、`CODE-LICENSE-MAP.md`、`THIRD-PARTY-NOTICES.md`）；
- 当前文件**及完整 Git 历史**的隐私扫描（历史改写后必须扫描全部提交对象，不能只扫工作树）；
- Public Export 的独立性（无私有历史、无个人身份信息）；
- Standalone HTML 离线运行、搜索、导航与内部链接；
- 正式 Release 时执行 `build/scripts/release_gate.py`（D-21）；
- 所有未解决问题与风险已披露。

## 3. 每次修改的标准流程

1. **记录修改前基线**：记录 HEAD、分支、工作树状态（clean / dirty 及脏文件数）、与本次相关的既有验证状态。先确认没有覆盖他人未提交的工作。
2. **执行修改**：按任务实施，不擅自扩大修改范围；不触碰治理边界。
3. **Diff Review**：检查新增、修改、删除的文件；确认没有意外修改已发布内容、Taxonomy、Schema、配置或治理决策。
4. **影响分析**：按第 4 节触发矩阵确定需要执行的检查，以及是否触发更大范围的验证。
5. **执行 L1 验证**。
6. **工作包完成时执行 L2 验证**。
7. **Git 提交**：只有 L2 通过后才提交；一个逻辑完整的修改对应一个或一组原子提交，遵守 `docs/maintenance-and-contribution.md` 第 3 节的提交约定。
8. **提交后复核**：检查提交内容、HEAD、工作树是否 clean，确认没有遗漏文件或额外变更。
9. **更新验证台账与变更记录**：记录本次变更、验证结果、构建哈希、未解决问题，以及哪些旧验证仍然有效、哪些已失效。

## 4. 变更触发矩阵

不同文件发生变化时触发的检查不同。不能所有修改都用同一套测试，也不能用同一套"通过"来概括。

| 修改类型 | L1 必须触发 | 是否触发 L2 | 是否触发 L3 |
|---|---|---|---|
| Markdown 知识内容（`tracks/`、`topics/`） | 内容结构、Frontmatter、引用校验（`validate.py --mode validation`）、`test_content*.py`、`test_references.py` | 是（全量 pytest、三模式、固定日期构建） | 否 |
| YAML Registry / Taxonomy（`registry/`） | Schema、ID、关系、外键（`validate.py` 三模式）、`test_registry.py` | 是 | 否 |
| Schema（`schemas/`） | `validate.py` 三模式、`test_registry.py` | 是 | 否 |
| Validator（`build/validators/`） | 专项测试、全量 pytest、`validate.py` 三模式 | 是 | 否 |
| Build Pipeline / HTML 模板 / CSS / JS（`build/scripts/`、`build/templates/`、`build/assets/`） | 全量 pytest、三模式、固定日期重建 HTML 并比对哈希 | 是 | 是（离线运行验证） |
| CI / 依赖（`.github/workflows/`、`requirements.txt`） | 环境安装、全量测试、CI 配置检查（`test_ci_workflow_present_and_covers_gates`） | 是 | 是（完整 CI） |
| README / docs / reports | 链接与路径、授权口径、隐私扫描 | 是 | 否 |
| LICENSE / 授权文件（`LICENSE`、`LICENSES/`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md`） | 文件范围、代码授权清单、第三方边界、`test_license_files_and_exact_code_scope` | 是 | 是 |
| `.gitignore` / `.gitattributes` | Git 跟踪文件检查（`check_repo_hygiene.py`）、干净 Clone、构建复现 | 是 | 是 |
| Git 历史 / 提交身份 | 完整历史扫描、提交身份扫描、Public Export 检查 | 是 | 是 |
| 治理文件（`governance/`） | 关联文档交叉引用、隐私扫描 | 是 | 视影响范围 |
| 验证台账 / 变更记录（`reports/verification/`） | `check_verification_ledger.py`、隐私扫描 | 否（仅台账格式变化时） | 否 |

判定示例：

- 修改一篇普通 Markdown 文档，不需要重新做浏览器验证。
- 修改 V6 校验器，即使只改几行，也必须跑全量 pytest 和三模式验证。
- 修改 HTML 模板，必须重新构建 HTML 并核对哈希变化，再按 `docs/html-artifact-policy.md` 更新规范产物。
- 修改 `.gitignore`，必须检查原本应跟踪的 HTML、Manifest、License 等是否被意外忽略。
- 修改 Git 历史，必须重新检查所有提交对象，不能只扫描当前工作树。
- 无法明确判断影响范围时，保守地按更高一级别执行验证。

## 5. 验证结果的失效机制

验证结果只对**记录时的 Git 状态**有效。执行者必须在 `reports/verification/verification-ledger.yaml` 中维护验证台账，记录每项验证针对哪个基线（Commit 与工作树状态）、使用什么命令、得到什么结果。

### 5.1 状态定义

| 状态 | 含义 |
|---|---|
| `Valid` | 针对记录的基线验证通过，且该基线仍是当前状态 |
| `Failed` | 验证失败，必须修复或记录为已知问题 |
| `Stale` | 曾经通过，但后续变更使其需要重跑 |
| `Not Run` | 尚未执行 |
| `Blocked` | 存在外部依赖或等待处理（例如等待维护者决策、等待远端 CI） |

### 5.2 失效规则

1. **基线变更即失效**：只要 Git HEAD 改变，旧 Commit 的结果就不能被称为当前 HEAD 的验证结果。基线与当前 HEAD 不一致的条目必须标记为 `Stale`，直到重新执行并记录新基线。
2. **按影响范围失效**：在 HEAD 不变的情况下（例如工作树中继续修改），受变更影响的验证项目标记为 `Stale`；明确不受影响的验证项目可继续为 `Valid`，但必须保留其原验证时间与基线。
3. **保守原则**：无法明确判断影响范围时，将相关验证全部标记为 `Stale`。
4. **脏工作树**：在 dirty 工作树上完成的验证，其基线必须记录为 `worktree: dirty`；提交后 HEAD 改变，这些结果按规则 1 失效，必须重新执行 L2 后才能声称该提交已验证。
5. **禁止推断通过**：不得以"之前通过了，所以现在应该也没问题"为由省略验证；不得以局部测试通过声称全量通过。

### 5.3 台账条目字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | 检查项唯一标识，与第 6 节标准检查项一致 |
| `level` | 是 | `L1` / `L2` / `L3` |
| `title` | 是 | 检查项名称 |
| `command` | 是 | 实际执行的命令（仓库相对路径） |
| `scope` | 是 | 会令该项失效的路径 glob 列表；`["**"]` 表示任何变更都令其失效 |
| `baseline` | 是 | 引用 `baselines` 中的基线标识 |
| `status` | 是 | 第 5.1 节五种状态之一 |
| `result` | `Valid` / `Failed` 时必填 | 结果摘要（如通过数、ERROR/WARNING 计数、SHA-256） |
| `verified_at` | `Valid` / `Failed` 时必填 | 执行时间（ISO 8601，带时区） |
| `report` | 否 | 对应报告或变更记录的仓库相对路径 |

## 6. 标准检查项

台账使用以下固定检查项标识，执行者不得自造同义标识：

| `id` | 级别 | 内容 | 命令 | 失效范围（`scope`） |
|---|---|---|---|---|
| `diff-review` | L1 | 变更只涉及预期文件，无意外删除/覆盖/未跟踪文件 | `git status --short`、`git diff --stat`、`git diff --check` | `["**"]` |
| `hygiene` | L1 / L2 | 仓库卫生、隐私与凭证扫描、受控 HTML 跟踪策略 | `python build/scripts/check_repo_hygiene.py --include-untracked` | `["**"]` |
| `ledger` | L1 / L2 | 验证台账结构与状态有效性 | `python build/scripts/check_verification_ledger.py` | `["reports/verification/**", "governance/repository-change-verification-protocol.md"]` |
| `validate-development` | L2 | V1–V5 校验，development 模式 | `python build/scripts/validate.py --mode development` | `["**"]` |
| `validate-validation` | L2 | V1–V5 校验，validation 模式 | `python build/scripts/validate.py --mode validation` | `["**"]` |
| `validate-production` | L2 | V1–V5 校验，production 模式 | `python build/scripts/validate.py --mode production` | `["**"]` |
| `pytest` | L2 | 全量测试（含授权清单、文档链接、CI 配置守卫） | `python -m pytest build/tests -q` | `["**"]` |
| `build-reproducibility` | L2 | 固定日期 Production 构建与规范 HTML 哈希一致 | `python build/scripts/build.py --mode production --build-date 2026-12-17T00:00:00Z --out dist/repro/AI-Engineering-Knowledge-Atlas.html`，再比对 `dist/AI-Engineering-Knowledge-Atlas.html.sha256` | `["**"]` |
| `docs-links` | L2 | 文档链接、路径与交叉引用有效 | 由 `test_repository_finalization.py` 覆盖 | `["**/*.md"]` |
| `license-scope` | L2 | `CODE-LICENSE-MAP.md` 精确清单与实际文件一致 | 由 `test_license_files_and_exact_code_scope` 覆盖 | `["CODE-LICENSE-MAP.md", "build/**", ".github/workflows/**"]` |
| `clean-clone-build` | L3 | 干净 Clone 独立安装与构建 | 见 `docs/setup-and-build.md` | `["requirements.txt", "build/**", ".github/workflows/**"]` |
| `ci` | L3 | 远端完整 CI 通过 | `.github/workflows/ci.yml` | `["**"]` |
| `history-privacy` | L3 | 完整 Git 历史与提交身份的隐私扫描 | `git log -p` 审计 + 隐私规则扫描全部提交对象 | `["**"]`，Git 历史改写后必做 |
| `license-boundary` | L3 | License 与第三方材料边界、Public Export 独立性 | 人工核验 `LICENSE`、`CODE-LICENSE-MAP.md`、`THIRD-PARTY-NOTICES.md` | `["LICENSE", "LICENSES/**", "CODE-LICENSE-MAP.md", "CONTENT-RIGHTS.md", "THIRD-PARTY-NOTICES.md"]` |
| `standalone-offline` | L3 | Standalone HTML 离线运行、搜索、导航与内部链接 | 浏览器验证，记录到 `reports/browser-verification.json` | `["build/**", "dist/**"]` |
| `release-gate` | L3 | 正式发布资格门槛（D-21） | `python build/scripts/release_gate.py --version <version>` | 仅正式 Release 时执行 |

说明：

- 三模式校验、全量 pytest 与固定日期构建的失效范围均为 `["**"]`：本仓库的校验器会跨文件检查引用、Registry 与内容的关系，任何文件变化都可能影响结果，不做局部推断。
- L3 检查项只在进行公开或发布准备时执行；日常维护中保持 `Not Run` 即可，不需要为每次修改补做 L3。

## 7. 变更记录

每个完整工作包（而不是每次文件修改）在 `reports/verification/change-records/` 保存一份简短记录，命名格式 `YYYY-MM-DD-<slug>.md`，内容包括：

1. 工作包目标与变更范围（涉及的文件或 Canonical ID）；
2. 修改前基线（HEAD、工作树状态）；
3. 执行的验证级别与结果（引用台账条目）；
4. 构建哈希（如有重建）；
5. 未解决问题与风险；
6. 哪些旧验证仍然有效、哪些已标记为 `Stale`。

不要求为每次修改生成冗长审计报告；详细的阶段审计仍按既有 `reports/step-*` 惯例撰写。

## 8. 与现有机制的关系

- 本协议**不替代** V1–V6 校验、`quality-gate.md`、`release-policy.md` 与 `release_gate.py`，而是规定何时、以何种范围运行它们，以及如何记录结果的有效性。
- 本协议接入现有 Python 校验（`check_verification_ledger.py`）与 GitHub Actions CI，不另建构建系统。
- `docs/maintenance-and-contribution.md` 第 5 节的提交前验证清单是本协议 L2 的简表；两者冲突时以本协议为准并修订该清单。
- 本协议本身属于治理文件；修改本协议需要同时更新 `docs/maintenance-and-contribution.md`、`CONTRIBUTING.md`、`.github/PULL_REQUEST_TEMPLATE.md` 与 `AGENTS.md` 中的引用，并记录变更记录。

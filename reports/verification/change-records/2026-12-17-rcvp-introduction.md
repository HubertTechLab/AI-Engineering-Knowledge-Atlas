# Change Record — 引入 Repository Change Verification Protocol

- **日期：** 2026-12-17
- **工作包：** 正式引入仓库变更验证协议，并使后续所有修改（含 AI Agent）遵循之
- **台账基线：** `baseline-2026-12-17-a`（见 [verification-ledger.yaml](../verification-ledger.yaml)）

## 1. 目标与变更范围

把 "每次修改做与影响范围匹配的验证、每个工作包做完整回归、公开前做全量核验" 固化为仓库治理机制，接入现有 Python 校验与 CI，不另建构建系统。

新增文件（4 个路径）：

| 路径 | 作用 |
|---|---|
| `governance/repository-change-verification-protocol.md` | 协议核心：L1 / L2 / L3 三级验证、标准流程、变更触发矩阵、验证结果失效规则、标准检查项 |
| `reports/verification/verification-ledger.yaml` | 验证台账：基线、命令、结果与状态（Valid / Failed / Stale / Not Run / Blocked） |
| `reports/verification/change-records/README.md` 与本记录 | 工作包变更记录的格式与索引 |
| `build/scripts/check_verification_ledger.py` | 台账结构校验（标准检查项、枚举、基线引用、`--require-current-head` 失效检测） |

修改文件（12 个）：

| 文件 | 变更 |
|---|---|
| `AGENTS.md`（新增） | AI Agent 入口：修改前读协议、记录基线；修改后执行 L1 / L2、更新台账；硬性规则 |
| `.github/workflows/ci.yml` | 新增 "Verification ledger structure" 步骤 |
| `.github/PULL_REQUEST_TEMPLATE.md` | 验证章节引用协议，增加验证级别、台账与变更记录检查项 |
| `build/tests/test_repository_finalization.py` | CI 配置守卫增加台账检查；新增协议文档引用测试、台账校验器单元测试、台账通过测试；授权清单 34 → 35 |
| `CODE-LICENSE-MAP.md` | 登记 `build/scripts/check_verification_ledger.py`（34 → 35 个工程文件） |
| `README.md` | 目录说明、验证命令、CI 说明、协议与 AGENTS.md 入口、授权数量 35 |
| `CONTRIBUTING.md` | 本地验证要求引用协议与 AGENTS.md |
| `CHANGELOG.md` | Unreleased 下新增条目 |
| `build/README.md` | 脚本树与运行命令 |
| `docs/maintenance-and-contribution.md` | 治理边界新增协议；第 5 节验证清单改为协议 L2 简表；维护节奏与失败处理 |
| `docs/repository-guide.md` | 目录职责、构建布局、跟踪策略与修改入口 |
| `docs/architecture-overview.md` | 治理边界与相关文档 |
| `docs/license-decision.md` | 工程文件数量 35、登记历史 |

未修改：`tracks/`、`topics/`、`registry/`、`schemas/`、`config/`、`templates/`、`dist/` 与任何治理决策记录。

## 2. 修改前基线

- 分支 `main`，HEAD `a81ab3fcc1df5f21c2c672ed2b09b8e423bd05aa`。
- 工作树 **dirty**：另一项系统修复正在进行，`build/`（render.py、atlas.css、atlas.js、content_validator.py、artifact_validator.py、两个测试）与 `tracks/` 下约 97 个文件有未提交修改。本工作包开始前已确认不会触碰这些文件，也没有覆盖、回退或提交它们。
- 修改前 HEAD 为干净状态时的既有事实：规范 HTML 可由 HEAD 复现（见第 3 节）。

## 3. 执行的验证与结果

级别：**L1 + L2**（本工作包为治理 / 文档 / 工程脚本变更，不涉及公开发布，L3 未执行）。

| 台账条目 | 结果 | 说明 |
|---|---|---|
| `diff-review` | Valid | 变更限于上表所列文件；无删除；`git diff --check` 通过 |
| `hygiene` | Valid | `check_repo_hygiene.py --include-untracked` PASS，含 4 个新路径 |
| `ledger` | Valid | `check_verification_ledger.py` PASS |
| `validate-development` | Valid | 0 ERROR / 0 CRITICAL / 0 WARNING |
| `validate-validation` | Valid | 同上 |
| `validate-production` | Valid | 同上 |
| `pytest` | **Failed** | 1 failed, 358 passed, 3 skipped |
| `build-reproducibility` | **Failed** | 脏工作树重建哈希与规范不一致 |
| `docs-links` | Valid | `test_repository_finalization.py` 16 passed |
| `license-scope` | Valid | 35 个路径全部存在、无重复 |

两项 Failed 的归因：

- **`pytest`**：失败项为 `test_content.py::test_markdown_table_check_rejects_single_row_without_delimiter`，异常出在 `build/validators/content_validator.py`（`IndexError`）。该文件属于进行中的系统修复，本工作包未修改；本工作包新增的测试全部通过。
- **`build-reproducibility`**：脏工作树重建得到 `865c2647…`，与规范 `1506e197…` 不一致；用 `git archive` 导出干净 HEAD 后以相同固定日期重建，得到 `1506e197…`，与规范完全一致。差异来自进行中修复对渲染器、静态资源与正文的未提交修改；本工作包不改变 HTML 输出。

## 4. 构建哈希

- 规范产物：`dist/AI-Engineering-Knowledge-Atlas.html`，2,884,339 bytes，SHA-256 `1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`，与 HEAD 一致；本工作包未重建或替换规范产物。
- 进行中修复提交时，须按 `docs/html-artifact-policy.md` 重建并更新 `.sha256` 与 `manifest.json`。

## 5. 未解决问题与风险

1. 上述两项 Failed 属于进行中的系统修复，需由该修复工作包解决后再执行 L2；在此之前不得提交声称"全量通过"。
2. 本工作包的验证在脏工作树上完成。提交后 HEAD 改变，按协议第 5.2 节，`baseline-2026-12-17-a` 上的全部条目应标记为 `Stale` 并重新执行 L2。
3. `check_verification_ledger.py` 已登记为 Apache-2.0（与其他构建脚本一致）。若维护者不希望该脚本适用 Apache-2.0，可从 `CODE-LICENSE-MAP.md` 移除该行并把测试期望改回 34，不影响协议本身。
4. 尚未为该协议分配独立 Decision Record 编号；协议文件以 "项目权利人批准，2026-12-17" 标注状态。如需纳入 D-31，请维护者确认。

## 6. 对旧验证的影响

- 本工作包引入协议前，仓库没有验证台账，因此没有需要标记为 `Stale` 的旧条目；台账以本基线建立。
- 进行中修复完成后，其工作包应在本台账新增基线（干净的 HEAD），并将 `baseline-2026-12-17-a` 上的条目全部标记为 `Stale`。

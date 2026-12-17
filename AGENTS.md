# AGENTS.md — AI Agent 与自动化执行者入口

本文件面向在本仓库中执行修改的 AI Agent、脚本与自动化工具。人类贡献者请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [docs/maintenance-and-contribution.md](docs/maintenance-and-contribution.md)。

## 开始任何修改之前

1. 阅读 [governance/repository-change-verification-protocol.md](governance/repository-change-verification-protocol.md)（Repository Change Verification Protocol）。它是本仓库的强制变更验证协议。
2. 记录修改前基线：`git rev-parse HEAD`、当前分支、`git status --short`（clean / dirty 及脏文件数）。工作树中已有他人未提交的修改时，不得覆盖、回退或提交这些修改。
3. 阅读 [docs/maintenance-and-contribution.md](docs/maintenance-and-contribution.md) 第 1 节的治理边界，确认任务不触碰 Taxonomy Baseline、Canonical ID、已发布正文、V1–V6 规则或 D-13 至 D-30 决策。

## 修改之后

1. 按协议第 4 节触发矩阵确定检查范围，执行 **L1**：`git status --short`、`git diff --stat`、`git diff --check`、相关专项测试、`python build/scripts/check_repo_hygiene.py --include-untracked`。
2. 工作包结束时执行 **L2**：`validate.py` 三模式、全量 `pytest`、固定日期 Production 构建哈希比对（见协议第 6 节）。
3. 只有 L2 全部通过后才能提交；提交遵守 [docs/maintenance-and-contribution.md](docs/maintenance-and-contribution.md) 第 3 节的约定。
4. 更新 [reports/verification/verification-ledger.yaml](reports/verification/verification-ledger.yaml) 与 [reports/verification/change-records/](reports/verification/change-records/)，然后运行 `python build/scripts/check_verification_ledger.py`。

## 硬性规则

- **不得声称未执行的验证。** 报告中只写实际运行的命令与实际结果；无法执行时写明原因并标记 `Blocked` 或 `Not Run`。
- **不得把旧 Commit 的结果当作当前 HEAD 的结果。** HEAD 改变后，相关台账条目标记为 `Stale`，直到重新执行。
- **不得通过删除测试、跳过测试、降低断言或放宽 V1–V6 规则来获得通过。**
- **不得自动创建 Remote、推送、创建 Release Record 或 Git Tag**，除非维护者已明确授权。
- **不得提交**个人邮箱、本机绝对路径、账户名、凭证或 `.venv/`、缓存与临时构建产物。
- 新增工程文件默认不适用 Apache-2.0；需要时由维护者在 `CODE-LICENSE-MAP.md` 中显式登记。
- 遇到需要治理决策的问题（Taxonomy、Canonical ID、质量门槛、许可边界、新的标题碰撞例外）时停止修改并记录 Handoff，不要自行决定。

# Contributing to AI Engineering Knowledge Atlas

感谢你愿意改进 AI Engineering Knowledge Atlas。请先阅读本指南与 [docs/maintenance-and-contribution.md](docs/maintenance-and-contribution.md)，再提交 Issue 或 Pull Request。

## 1. 可以贡献什么

- **内容问题：** 事实错误、失效链接、过时信息、表述不清、引用缺失或需要补充证据的 Module / Topic。
- **工程改进：** 构建脚本、校验器、测试、渲染模板、静态前端资产、仓库卫生检查与 CI。
- **文档改进：** README、docs、贡献流程、第三方边界说明与仓库结构说明。
- **第三方权利问题：** 如你认为仓库中某项材料侵犯了你的权利或归属有误，请通过 [SECURITY.md](SECURITY.md) 所述的私下渠道联系维护者，不要在公开 Issue 中粘贴大段受版权保护内容。

## 2. 授权边界（提交前必读）

本仓库采用 Split Licensing，详见 [LICENSE](LICENSE)、[CODE-LICENSE-MAP.md](CODE-LICENSE-MAP.md) 与 [CONTENT-RIGHTS.md](CONTENT-RIGHTS.md)：

- **工程代码：** 仅 `CODE-LICENSE-MAP.md` 精确列出的文件适用 Apache License 2.0。
- **知识内容与其他项目资料：** 默认 All Rights Reserved；向这些文件提交贡献不代表其被重新授权为 Apache-2.0。
- **第三方材料：** 保持原始权利与许可。提交第三方文本、代码、图片、图表或数据前，必须确认你有权提交并注明来源、作者与许可；不得把第三方材料描述为项目原创。
- **不要提交：** 个人邮箱、本机绝对路径、账户名、API Key、Token、密码、私钥、Cookie、私人日志或未经批准的本地配置。

## 3. 提交 Issue

- 使用 `.github/ISSUE_TEMPLATE/` 中的模板：
  - **Bug Report：** 构建、校验、测试、CI 或文档工具问题；
  - **Content Issue：** 知识内容事实、引用、链接、归属或授权问题。
- 提供可复现步骤、受影响文件路径或 Canonical ID、实际结果与期望结果。
- 安全漏洞请勿公开提交 Issue，按 [SECURITY.md](SECURITY.md) 私下报告。

## 4. 提交 Pull Request

1. 从 `main` 创建短生命周期分支，例如 `fix/...`、`docs/...`、`content/KA-N-XXXXXX-...`。
2. 保持改动聚焦：不要把内容修订、治理变更与无关重构混在一个 PR 中。
3. 不修改已批准的 Taxonomy Baseline、Canonical ID、Display Code、生命周期状态机、质量门槛或 D-13 至 D-30 决策语义；治理变更需先有明确决策记录。
4. 不修改已发布正文，除非 Issue 已确认具体事实错误、失效引用、集成缺陷或权利风险；修改时保留证据并按 [docs/content-lifecycle-and-review.md](docs/content-lifecycle-and-review.md) 更新 Frontmatter。
5. 如变更影响 Standalone HTML 输出，使用固定日期重建并更新 `dist/` 规范产物三件套与哈希；不得手工编辑 HTML。
6. 填写 `.github/PULL_REQUEST_TEMPLATE.md` 的授权、第三方材料、隐私与验证检查项。

## 5. 本地验证要求

本仓库的所有修改遵循 [Repository Change Verification Protocol](governance/repository-change-verification-protocol.md)：每次修改执行 L1（变更范围复核、相关专项测试、卫生检查）；每个工作包结束执行 L2（下列全部命令）；公开或正式交付前执行 L3。AI Agent 请先阅读 [AGENTS.md](AGENTS.md)。

```powershell
python build/scripts/validate.py --mode development
python build/scripts/validate.py --mode validation
python build/scripts/validate.py --mode production
python -m pytest build/tests -q
python build/scripts/check_repo_hygiene.py --include-untracked
python build/scripts/check_verification_ledger.py
```

- 所有测试必须通过；不得通过删除测试、跳过测试、降低断言或放宽 V1–V6 规则来获得通过。
- 构建相关改动需验证固定日期 Production HTML 可复现，且 SHA-256 与 `.sha256` / `manifest.json` 一致。
- 涉及第三方资源、依赖或引用时，同步更新 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。
- Pull Request 中只填写实际执行的验证；工作包级别的验证结果记录到 `reports/verification/verification-ledger.yaml`，并在 `reports/verification/change-records/` 留一份简短记录。

## 6. 提交信息

使用清晰的 Conventional Commits 前缀，例如 `fix:`、`test:`、`ci:`、`docs:`、`content(KA-N-XXXXXX):`、`governance:`、`chore:`。说明变更原因、影响范围与验证结果。

## 7. 行为规范

参与本项目即表示你同意遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
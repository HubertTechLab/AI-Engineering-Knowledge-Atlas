# Pull Request

## 变更说明

- 变更类型：`fix` / `test` / `ci` / `docs` / `content` / `governance` / `chore`
- 受影响文件或 Canonical ID：
- 变更原因与范围：
- 关联 Issue：

## 授权与第三方材料检查

- [ ] 我理解本仓库采用 Split Licensing：只有 `CODE-LICENSE-MAP.md` 精确列出的文件适用 Apache-2.0，其余项目资料默认 All Rights Reserved。
- [ ] 我没有在未登记的情况下把新文件描述为 Apache-2.0；如需将新工程文件纳入 Apache-2.0，已在 `CODE-LICENSE-MAP.md` 中添加精确路径。
- [ ] 我未把知识内容、Registry、报告或文档误纳入 Apache-2.0 范围。
- [ ] 如包含第三方材料或新依赖，我已确认有权提交、注明来源与许可，并更新 `THIRD-PARTY-NOTICES.md`。

## 隐私与仓库卫生检查

- [ ] 变更中不含个人邮箱、本机绝对路径、账户名、API Key、Token、密码、私钥、Cookie 或私人环境信息。
- [ ] 我没有通过删除测试、跳过测试、降低断言或放宽 V1–V6 规则来获得通过。
- [ ] 我没有修改已批准的 Taxonomy Baseline、Canonical ID、Display Code、生命周期状态机、质量门槛或 D-13 至 D-30 决策语义（治理变更除外，并附决策编号）。

## 验证

本 PR 遵循 [Repository Change Verification Protocol](governance/repository-change-verification-protocol.md)。只填写实际执行的验证；未执行的项请说明原因。

- [ ] 验证级别：L1（单次修改）/ L2（工作包完成）/ L3（公开或发布前）
- [ ] `python build/scripts/validate.py --mode development`
- [ ] `python build/scripts/validate.py --mode validation`
- [ ] `python build/scripts/validate.py --mode production`
- [ ] `python -m pytest build/tests -q`
- [ ] `python build/scripts/check_repo_hygiene.py --include-untracked`
- [ ] `python build/scripts/check_verification_ledger.py`
- [ ] 如影响 HTML 输出：固定日期 Production 构建哈希与 `.sha256` / `manifest.json` 一致
- [ ] 已更新 `reports/verification/verification-ledger.yaml`（基线 Commit、命令、结果；受影响的旧条目已标记 `Stale`），并在 `reports/verification/change-records/` 留有记录
- [ ] 已填写实际验证结果或无法执行的原因：

## 发布边界

- [ ] 本 PR 不自动创建 Remote、推送、Release Record、Git Tag 或启用加密，除非维护者已明确授权。
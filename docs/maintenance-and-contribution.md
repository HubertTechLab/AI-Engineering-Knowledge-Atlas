# 维护与贡献指南

本文面向未来维护者与贡献者，说明治理边界、授权规则、常见改动的操作流程、分支与提交约定、CI 与评审要求，以及发现问题时的处理方式。

## 1. 不可违反的治理边界

以下内容只能在明确的治理决策与相应记录下变更，普通维护或内容修订不得触碰：

- **Taxonomy Baseline：** 1 Domain / 7 Track / 118 Module / 3 Topic（129 节点，121 篇已发布内容文档）。
- **Canonical ID 与 Display Code：** 不重命名、不重排、不重用已分配 ID；节点名前缀 `KA-N-` 与资源/关联/关系前缀各自独立。
- **已发布正文：** 不因风格偏好改写；只修复有证据支持的事实错误、失效引用或集成缺陷。
- **生命周期与质量门槛：** `Draft → In Review → Accepted → Published` 状态机与六维 100 分门槛不降低；`Accepted` 中间态必须保留在 Git 历史。
- **V1–V6 校验：** 不删除、不弱化规则；不通过改测试期望来掩盖失败。
- **D-13 / D-14 / D-17 / D-19、D-20 至 D-30：** 包括生产可见性、搜索分层、Registry 版本语义与标题碰撞 allowlist；新例外不自动批准。
- **发布与分发：** 不自动创建 Remote、不自动推送、不创建 Release Record 或 Git Tag，也不启用加密打包；这些操作须由维护者明确执行。
- **License：** 采用 Step 3.6.6 批准的 Split Licensing；Apache-2.0 仅适用于 `CODE-LICENSE-MAP.md` 精确列出的工程文件，其余项目资料默认 All Rights Reserved。详见 [license-decision.md](license-decision.md)。
- **变更验证协议：** 所有修改遵循 [Repository Change Verification Protocol](../governance/repository-change-verification-protocol.md)：L1 / L2 / L3 的验证范围、触发矩阵与验证结果失效规则不得降低；不得把旧 Commit 的验证结果当作当前 HEAD 的结果，不得声称未执行的验证。

## 2. 新文件的默认授权规则

1. **默认 All Rights Reserved：** 新增知识内容、Registry 数据、文档、报告、模板、配置、数据契约与脚本默认不适用 Apache-2.0。
2. **Apache-2.0 需显式登记：** 只有项目自有的工程实现文件才可申请纳入 Apache-2.0；必须通过专门变更在 `CODE-LICENSE-MAP.md` 中添加精确仓库相对路径，不接受目录名或通配符授权。
3. **内容不得纳入代码清单：** `tracks/`、`topics/`、`registry/`、`governance/`、`reports/`、`docs/`、`dist/`、`templates/`、`schemas/`、`config/`、`releases/`、`resources/`、`indexes/` 等目录中的文件不得加入 `CODE-LICENSE-MAP.md`。
4. **第三方材料单独标注：** 引入第三方代码、图片、图表、长段落或依赖时，先确认许可与归属，并更新 `THIRD-PARTY-NOTICES.md`；不得把第三方材料描述为项目原创或纳入项目 Apache-2.0 清单。

## 3. 分支与提交约定

- 默认分支：`main`；源开发仓库与 Public 导出仓库可能分别由维护者管理，推送前确认目标仓库与 Remote。
- 工作建议在短生命周期分支上完成，例如 `docs/...`、`fix/...`、`content/KA-N-XXXXXX-...`、`ci/...`，合并回 `main` 前确保 CI 与本地全量验证通过。
- 提交信息使用 Conventional Commits 风格（英文或中英混合均可，保持清晰）：
  - `docs: ...` 文档与仓库说明
  - `fix: ...` 具体集成/代码/数据缺陷修复
  - `test: ...` 测试补充或修正
  - `ci: ...` 工作流与自动化
  - `chore: ...` 维护性任务
  - `content(KA-N-XXXXXX): ...` 单篇内容修订
  - `governance: ...` 治理记录变更（必须同时给出决策编号与理由）
- 状态转换必须拆分提交：例如 `Accepted` 一次提交、`Published` 一次提交，便于审计与必要时回退。
- 一个提交只做一类事；不要把文档、构建代码、内容修订、治理变更揉在一起。
- 不提交 `.venv/`、缓存、临时构建、个人绝对路径、个人邮箱、账户名、凭证或无关二进制。

## 4. 常见维护流程

### 4.1 修订一篇已发布内容

1. 在 Issue 或本地记录问题：现象、证据、影响范围与建议修改；
2. 阅读 `governance/content-lifecycle.md`、`governance/quality-gate.md`、`governance/evidence-and-resources.md`；
3. 只修改 `tracks/.../modules/KA-N-XXXXXX.md`（或对应 Topic 文件）的正文与必要 Frontmatter（`updated_at`、`last_reviewed_at`、按语义化版本递增 `content_version`）；
4. 如涉及新证据，先在 `registry/resources.yaml` 与 `registry/resource_links.yaml` 按现有 ID 规则新增记录，避免重复；
5. 运行三模式 `validate.py` 与 `pytest`；
6. 用固定日期重建 Production HTML 到临时路径并验证，再按 [html-artifact-policy.md](html-artifact-policy.md) 更新 `dist/` 规范产物；
7. 将内容修订与规范 HTML 更新放在同一逻辑变更中提交（或先提交内容、同一变更集再提交产物，保持可审计）。

### 4.2 新增资源或修正引用

1. 在 `registry/resources.yaml` 检索是否已存在；当前最大资源 ID 为 `KA-R-000069`；
2. 新记录必须包含真实来源、可核验 URL/标识、证据等级与必要限定，不得编造；
3. 在 `registry/resource_links.yaml` 建立关联；当前最大关联 ID 为 `KA-RL-000424`，`(resource_id, node_id, link_type)` 不得重复；
4. 如 Registry 数据版本语义要求（D-28），同步评估 `config/atlas.yaml` 的 `registry_version` 与 `governance/registry-version-semantics.md`；
5. 运行校验与测试；必要时重建 HTML。

### 4.3 修改构建脚本、模板或校验器

1. 先阅读 `build/README.md` 与对应模块代码；
2. 保持 V1–V6 既有规则语义，不通过放宽 allowlist、跳过检查或静默过滤来让测试变绿；
3. 为行为变化补充或更新 `build/tests/` 中的回归测试；
4. Markdown 表格必须保留 GFM 表头分隔行；渲染器与校验器必须同时覆盖 V5 源校验、V6 产物校验与回归测试，不得只修 HTML 或仅删除报错；
5. 验证三模式构建与固定日期可复现性，涉及渲染、导航或表格时用真实浏览器抽检不同文章的 TOC 跳转与表格显示；
6. 如输出发生变化，按政策更新规范 HTML 三件套并记录新哈希；
7. 如新增工程文件并希望其适用 Apache-2.0，按第 2 节显式登记到 `CODE-LICENSE-MAP.md`。

### 4.4 更新文档

- 修改 `README.md` 或 `docs/` 时保持中文为主、英文术语保留；
- 文档中的路径、命令、数量（节点数、文档数、资源数、哈希）必须与仓库实际状态一致；
- 不写本机绝对路径、个人邮箱、账户名或个人环境信息；
- 新增/移动文档时更新 `README.md` 的文档索引与相关交叉链接，并确保授权口径与 `LICENSE` 一致。

## 5. 验证清单（提交前）

本清单是 [Repository Change Verification Protocol](../governance/repository-change-verification-protocol.md) 中 **L2（Integration Verification）** 的简表。每次单文件修改至少执行协议的 L1；公开或正式交付前执行 L3。验证结果必须记录到 `reports/verification/verification-ledger.yaml`，并标明验证所针对的 Commit 与工作树状态。

- [ ] `python build/scripts/validate.py --mode development`：无 ERROR / CRITICAL / WARNING
- [ ] `python build/scripts/validate.py --mode validation`：无 ERROR / CRITICAL / WARNING
- [ ] `python build/scripts/validate.py --mode production`：无 ERROR / CRITICAL / WARNING
- [ ] `python -m pytest build/tests -q`：全部通过（允许按当前内容状态设计的 skip）
- [ ] `python build/scripts/check_repo_hygiene.py --include-untracked`：通过
- [ ] `python build/scripts/check_verification_ledger.py`：通过
- [ ] 如输出受影响：固定日期重建 Production HTML，哈希与规范 `.sha256` 一致，并验证离线、搜索、导航、内部链接；涉及 TOC 或表格修复时验证 `id` 全局唯一、TOC 目标属于本文、表格为 `<table>` 且无原始竖线文本
- [ ] `git status` 仅包含预期文件；无个人绝对路径、邮箱、账户名、凭证、缓存或临时产物
- [ ] 提交拆分合理，提交信息清晰；涉及第三方材料时已更新 `THIRD-PARTY-NOTICES.md`
- [ ] 验证台账已更新：本次验证的基线、命令与结果已记录；受后续变更影响的条目已标记为 `Stale`

CI（`.github/workflows/ci.yml`）会在 push 与 pull request 上自动执行依赖安装、卫生检查、验证台账结构检查、三模式校验、pytest 与固定日期构建复现检查。

## 6. 问题发现与升级

- **普通编辑问题**（措辞、格式、非实质引用补充、文档笔误）：直接修复并走正常提交流程，不需要额外审批。
- **验证失败或无法执行：** L1 / L2 检查失败时不得提交；修复后重新执行受影响的检查。某项检查因外部条件无法执行时，在台账中如实标记为 `Blocked` 或 `Not Run` 并写明原因，不得以旧结果或推断替代。
- **需要治理/人工决策的情形：** 发现权威来源冲突且无法用证据消解、未解决 Critical 事实问题、许可与版权疑问、需要新增或变更 Taxonomy / Canonical ID、需要新的 D-29 / D-30 例外、三轮整改仍不能通过、或变更会违反已批准治理决策时，停止相关改动并记录 Handoff：
  - 受影响 Node ID；
  - 相关原文段落与证据；
  - 已核查来源与仍存在的冲突；
  - 为什么不能安全地自主解决；
  - 可选方案与建议；
  - 其他不受影响的内容是否可以继续。
- **安全与敏感信息：** 怀疑仓库中含凭证、令牌、私钥、个人邮箱、本机路径或账户名时，不要在提交信息或 Issue 中复述敏感值；移除后旋转凭证（如适用），运行 `check_repo_hygiene.py` 验证，并记录处理经过。安全问题按 [SECURITY.md](../SECURITY.md) 私下报告。
- **贡献流程与行为规范：** 参见 [CONTRIBUTING.md](../CONTRIBUTING.md) 与 [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md)。

## 7. 维护节奏建议

- 每次内容或构建代码变更后运行全量验证；
- 每个工作包结束时更新 `reports/verification/verification-ledger.yaml` 并在 `reports/verification/change-records/` 留一份简短记录；HEAD 改变后把基线过期的条目标记为 `Stale`；
- 定期（如每季度或上游技术明显变化时）检查已发布内容的事实时效、外部资源可达性与证据等级，必要时将文档转为 `Needs Review` 并走复审流程；
- 每次更新规范 HTML 后记录新哈希与对应提交，保持 `manifest.json` 的 provenance 可追溯；
- Public 发布前检查 `THIRD-PARTY-NOTICES.md` 的未决事项，并确保仓库不存在个人身份信息、本机路径或凭证。
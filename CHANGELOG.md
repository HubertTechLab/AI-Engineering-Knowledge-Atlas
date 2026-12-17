# Changelog

本文件记录仓库级变更与发布记录。单个 Module 的内容修订由 Git 与各文档 Frontmatter 的 `content_version` 管理，不在此逐条重复。

## [Unreleased]

### Step 3.6.11 — ASCII-Art Flowcharts to Mermaid（2026-12-17）
- 将已发布内容中 22 篇文档的 23 个纯文本/制表符字符画流程图（4 个 `text` 围栏示意图及同类文本图示）转换为 23 个语义等价的 `mermaid` `flowchart` 块；其中 `KA-N-000076` 的一个字符画块拆为 2 幅 Mermaid（Grid 层次与内存层次），其访存对比文本块改为 GFM 表格。技术结论、指标与引用未变更。
- 上述 22 篇内容 `content_version` 由 `1.0.0` 升至 `1.0.1`，`updated_at` 更新为 `2026-12-17` 并追加修订摘要；当前内容版本分布为 `1.0.0` 18 篇、`1.0.1` 103 篇。
- 新增回归测试：禁止已发布内容残留任何非 Mermaid 字符画/制表符流程图代码块；同步更新全量 Mermaid 围栏数量（41）、规范结构统计（41 figures / 319 tables / 121 `<pre>`）、哈希与版本分布断言。
- 重建受控 Production HTML：3,127,846 bytes，SHA-256 `b9d62c0664992b65823c527e936f8e021ea56c9f45356c9ba0f8beaab9630334`；41 幅 Mermaid 图均为内联 SVG（原始 Mermaid 代码块 0），真实 Chromium `file://` 核验通过，几何与标签溢出检查通过。
- 同步更新 `README.md`、`docs/content-lifecycle-and-review.md`、`docs/architecture-overview.md`、`docs/html-artifact-policy.md`、`build/README.md`、`reports/browser-verification.json`、本轮报告、验证台账与变更记录，并同步 Public Export。

### Step 3.6.10 — Standalone HTML Mermaid Rendering Fix（2026-12-17）
- 修复 Standalone HTML 中 Mermaid 流程图显示为 `flowchart ...` 原始代码块的问题：新增 `build/scripts/mermaid.py`，构建期将 `mermaid` 围栏解析并渲染为确定性内联 SVG（无脚本、无 CDN、无第三方运行时），支持 `flowchart` / `graph` 的 `LR` / `TD` / `TB`、六类节点形状、`-->` / `-.->` / `==>` 边与 `|label|`；回边与跨层长边绕行节点，宽图可横向滚动并提示。
- V5 新增 Mermaid 语法子集校验，超纲语法阻断构建；V6 新增未渲染 Mermaid 代码块与缺少 SVG 的图检测；Markdown 源 `mermaid` 围栏保持原样，GitHub 仍可直接原生渲染。
- 重建受控 Production HTML：3,070,733 bytes，SHA-256 `7575bbd2ec46742b1e4790c49980ed45e6789de3fb319af4df1fd92e0026805a`；18 幅 Mermaid 图全部为内联 SVG（原始 Mermaid 代码块 0），真实 Chromium `file://` 验证无外部请求、控制台 0 消息。
- 同步更新 `README.md`、`docs/html-artifact-policy.md`、`docs/architecture-overview.md`、`docs/repository-guide.md`、`docs/license-decision.md`、`build/README.md`、`CODE-LICENSE-MAP.md`（35 → 36 个工程文件）、`reports/browser-verification.json`、验证台账与变更记录，并同步 Public Export。

### Step 3.6.9 — Public Repository Readiness Audit & Export Sync（2026-12-17）
- 完成 Public Repository 就绪核验：源码/内容/Registry/Schema/构建与测试/CI/Split Licensing/社区治理文档/受控 HTML 与浏览器证据齐全；`CODE-LICENSE-MAP.md` 35 个工程文件与 LICENSE 官方文本哈希校验通过。
- 核验 Public Export 单根提交、无父历史、通用提交身份、无 Remote/Tag/Stash、`git fsck` 通过、完整历史对象扫描无隐私/凭证命中（仅通用占位邮箱）；clean clone 独立安装后三模式校验、全量 pytest 与固定日期构建哈希全部通过。
- 将 Source 最新修复、RCVP 文档/台账与 Step 3.6.8/3.6.9 报告同步到 `ai-engineering-knowledge-atlas-public`，保持 `dist/manifest.json` 公开导出 provenance 约定 `null / null`；未修改只追加的 `releases/` 历史归档，未添加 Remote 或执行 Push。
- 详细结论与已知边界见 `reports/step-3.6.9-public-repository-readiness-and-sync-report.md`。

### Step 3.6.8 — Standalone HTML Navigation & Table Rendering Fix（2026-12-17）
- 修复 Standalone HTML 章节锚点重复导致任意子章节 TOC 跳转到首篇 `00.01 数学与统计` 的问题：章节锚点改为文档全局唯一的 `sec-<Canonical ID>-<n>`，保留 `sec-` 前缀并同步侧栏高亮映射。
- 修复 Markdown 表格渲染：渲染器为 GFM 表格增加 `table_open` / `table_close` 规则并包裹 `.table-wrap`，新增横向滚动、单元格换行与斑马纹样式；81 篇 Module 共 162 处缺失表头分隔行的 4×3 表格已修正，`content_version` 升至 `1.0.1` 并追加修订摘要；6 个 Track README 与内容版本分布同步更新；`reports/step-3.6.2-production-log.md` 与 `reports/step-3.6.5-final-repository-acceptance-report.md` 的历史表格格式同步修复。
- V5 `content_validator.py` 新增 Markdown 表格结构校验（缺失表头分隔行、分隔行列数不一致、数据行列数不一致，支持 GFM 转义竖线并忽略围栏代码块）；V6 `artifact_validator.py` 新增 `id` 全局唯一检测、逐文章 TOC 目标归属检查与未渲染表格纯文本段落检测；新增相应单元测试与回归测试。
- 重建受控 Production HTML：3,025,073 bytes，SHA-256 `865c2647d8db7a8fe9624fa94e0a3d3b36de865e4a18c015e69d720ef4e0467a`；真实浏览器已验证多篇文章 TOC 跳转、侧栏高亮、表格结构与无原始竖线段落。
- 同步更新 README、架构、内容生命周期、Taxonomy、维护、HTML 政策、Build README、浏览器验证记录与验证台账；新增 Step 3.6.8 报告。

### Repository Change Verification Protocol（2026-12-17）
- 引入 `governance/repository-change-verification-protocol.md`：定义 L1（每次修改）/ L2（每个工作包）/ L3（公开前）三级验证、按修改类型的触发矩阵、验证结果失效规则与标准检查项。
- 新增 `reports/verification/verification-ledger.yaml`（验证台账）与 `reports/verification/change-records/`（工作包变更记录）；新增仓库根目录 `AGENTS.md` 作为 AI Agent 入口。
- 新增 `build/scripts/check_verification_ledger.py` 校验台账结构，接入 CI（`.github/workflows/ci.yml`）与提交前验证清单；该脚本作为项目自有工程实现登记到 `CODE-LICENSE-MAP.md`（34 → 35 个文件）。
- 同步更新 README、CONTRIBUTING、PR 模板、`docs/maintenance-and-contribution.md`、`docs/repository-guide.md`、`docs/architecture-overview.md`、`docs/license-decision.md` 与 `build/README.md` 中的引用与数量。

### Step 3.6.7 — Public Repository Finalization & Privacy Clearance
- 修复过期的 License 守卫测试为有效的授权文件结构与精确文件范围检查；补充公共仓库文档、README License 链接与隐私扫描规则回归测试。
- 扩展 `build/scripts/check_repo_hygiene.py` 隐私规则，覆盖 Windows 盘符绝对路径（正/反斜杠）、Windows 与 POSIX 用户目录路径、个人邮箱、带凭证或私网地址的 Git Remote 与常见凭证形态，并输出按规则分类的命中统计。
- 统一 README、`docs/license-decision.md`、`docs/maintenance-and-contribution.md`、`docs/architecture-overview.md`、`docs/repository-guide.md`、`docs/html-artifact-policy.md` 与 `THIRD-PARTY-NOTICES.md` 的授权口径为 Step 3.6.6 批准的 Split Licensing。
- 清理当前树中残留的本机路径与本地归档目录名；为历史报告添加 `Superseded / Historical Status` 标注，保留历史事实并明确旧 License/Private 结论已被取代。
- 新增 `CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`、`.github/ISSUE_TEMPLATE/`（Bug Report、Content Issue）与 `.github/PULL_REQUEST_TEMPLATE.md`。
- 在独立目录生成单提交、无私人历史与个人身份的 Public Export；未创建 Remote、未推送、未创建 Release 或 Git Tag；完整保留原始本地仓库历史。该阶段未单独生成报告文件，收尾变更记录见对应 Git 提交。

### Step 3.6.6 — Public Licensing Implementation
- 经项目权利人批准，落地 Split Licensing：`LICENSE`、`LICENSES/Apache-2.0.txt`、`CODE-LICENSE-MAP.md`（精确 34 个工程文件）、`CONTENT-RIGHTS.md` 与 `THIRD-PARTY-NOTICES.md`。
- 版权声明主体为 `AI Engineering Knowledge Atlas`；工程代码适用 Apache License 2.0，知识内容、Registry、治理记录、报告、文档、模板等默认 All Rights Reserved，第三方材料遵循原始许可。
- 该决策取代 Step 3.6.5 及更早历史报告中的 License 未决与维持 Private 建议；历史报告保留原始事实并加注取代说明。

### Step 3.6.3 — Full Content Review, Acceptance & Publication
- Batch 19（Published）：KA-N-000123, KA-N-000124, KA-N-000125, KA-N-000126 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 19（Accepted）：KA-N-000123, KA-N-000124, KA-N-000125, KA-N-000126 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 18（Published）：KA-N-000116, KA-N-000118, KA-N-000119, KA-N-000120, KA-N-000121, KA-N-000122 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 18（Accepted）：KA-N-000116, KA-N-000118, KA-N-000119, KA-N-000120, KA-N-000121, KA-N-000122 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 17（Published）：KA-N-000110, KA-N-000111, KA-N-000112, KA-N-000113, KA-N-000114, KA-N-000115 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 17（Accepted）：KA-N-000110, KA-N-000111, KA-N-000112, KA-N-000113, KA-N-000114, KA-N-000115 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 16（Published）：KA-N-000104, KA-N-000105, KA-N-000106, KA-N-000107, KA-N-000108, KA-N-000109 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 16（Accepted）：KA-N-000104, KA-N-000105, KA-N-000106, KA-N-000107, KA-N-000108, KA-N-000109 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 15（Published）：KA-N-000097, KA-N-000098, KA-N-000099, KA-N-000100, KA-N-000101, KA-N-000102 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 15（Accepted）：KA-N-000097, KA-N-000098, KA-N-000099, KA-N-000100, KA-N-000101, KA-N-000102 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 14（Published）：KA-N-000017, KA-N-000019, KA-N-000021, KA-N-000094, KA-N-000095, KA-N-000096 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 14（Accepted）：KA-N-000017, KA-N-000019, KA-N-000021, KA-N-000094, KA-N-000095, KA-N-000096 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 13（Published）：KA-N-000085, KA-N-000090, KA-N-000091, KA-N-000092, KA-N-000093, KA-N-000014 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 13（Accepted）：KA-N-000085, KA-N-000090, KA-N-000091, KA-N-000092, KA-N-000093, KA-N-000014 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 12（Published）：KA-N-000080, KA-N-000083, KA-N-000084, KA-N-000077, KA-N-000078, KA-N-000081 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 12（Accepted）：KA-N-000080, KA-N-000083, KA-N-000084, KA-N-000077, KA-N-000078, KA-N-000081 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 11（Published）：KA-N-000057, KA-N-000058, KA-N-000053, KA-N-000054, KA-N-000055, KA-N-000056 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 11（Accepted）：KA-N-000057, KA-N-000058, KA-N-000053, KA-N-000054, KA-N-000055, KA-N-000056 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 10（Published）：KA-N-000049, KA-N-000051, KA-N-000046, KA-N-000047, KA-N-000048, KA-N-000052 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 10（Accepted）：KA-N-000049, KA-N-000051, KA-N-000046, KA-N-000047, KA-N-000048, KA-N-000052 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 09（Published）：KA-N-000060, KA-N-000059, KA-N-000070, KA-N-000071, KA-N-000073, KA-N-000074 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 09（Accepted）：KA-N-000060, KA-N-000059, KA-N-000070, KA-N-000071, KA-N-000073, KA-N-000074 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 08（Published）：KA-N-000065, KA-N-000067, KA-N-000068, KA-N-000069, KA-N-000072, KA-N-000063 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 08（Accepted）：KA-N-000065, KA-N-000067, KA-N-000068, KA-N-000069, KA-N-000072, KA-N-000063 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 07（Published）：KA-N-000035, KA-N-000036, KA-N-000041, KA-N-000042, KA-N-000061, KA-N-000062 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 07（Accepted）：KA-N-000035, KA-N-000036, KA-N-000041, KA-N-000042, KA-N-000061, KA-N-000062 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 06（Published）：KA-N-000079, KA-N-000082, KA-N-000087, KA-N-000088, KA-N-000089 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 06（Accepted）：KA-N-000079, KA-N-000082, KA-N-000087, KA-N-000088, KA-N-000089 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 05（Published）：KA-N-000016, KA-N-000018, KA-N-000020, KA-N-000022, KA-N-000023, KA-N-000075 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 05（Accepted）：KA-N-000016, KA-N-000018, KA-N-000020, KA-N-000022, KA-N-000023, KA-N-000075 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 04（Published）：KA-N-000009, KA-N-000010, KA-N-000011, KA-N-000012, KA-N-000013, KA-N-000015 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 04（Accepted）：KA-N-000009, KA-N-000010, KA-N-000011, KA-N-000012, KA-N-000013, KA-N-000015 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 03（Published）：KA-N-000038, KA-N-000032, KA-N-000033, KA-N-000029, KA-N-000040, KA-N-000034 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 03（Accepted）：KA-N-000038, KA-N-000032, KA-N-000033, KA-N-000029, KA-N-000040, KA-N-000034 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 02（Published）：KA-N-000043, KA-N-000045, KA-N-000025, KA-N-000037, KA-N-000039, KA-N-000028 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 02（Accepted）：KA-N-000043, KA-N-000045, KA-N-000025, KA-N-000037, KA-N-000039, KA-N-000028 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
- Batch 01（Published）：KA-N-000024, KA-N-000027, KA-N-000031, KA-N-000044, KA-N-000064, KA-N-000086 由 `Accepted` 转为 `Published`（内容版本 1.0.0）；Backlog 与发布日志同步，未修改既有已发布 Pilot 正文、Taxonomy 或 Canonical ID。
- Batch 01（Accepted）：KA-N-000024, KA-N-000027, KA-N-000031, KA-N-000044, KA-N-000064, KA-N-000086 完成独立初审、整改与第二次复审，达到质量门槛并转换为 `Accepted`（内容版本 0.2.0，AI 辅助复审，无人类审查人身份）；审查记录见 `reports/step-3.6.3-review/`。
### Step 3.6.2 Final Completion — All Missing Module Drafts Produced

- Batch 11–19 完成剩余 51 篇 Missing Module Draft，最终 Published 7 / Draft 111 / Missing 0；Resources 69、Resource Links 424、Registry Version 1.19.0。
- D-30 已完成登记、17 条精确 Allowlist 记录、V6 回归测试与三模式验证；Batch 11 按序恢复且未跳过 KA-N-000009。
- 全量测试 223 passed / 2 skipped（仅跳过已不存在的 taxonomy-only Missing 场景），独立 Production/Development 构建通过 V6；未修改 Published 正文、Taxonomy、Canonical ID 或发布状态，未创建 Release/Tag。
- 汇总见 `reports/step-3.6.2-final-content-completion-report.md`。

### Step 3.6.2 Batch 19 — Content Production

- 新增 3 篇 Draft Module 正文：KA-N-000124, KA-N-000125, KA-N-000126；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 9 条。
- Backlog 状态更新：Published 7 / Draft 111 / Missing 0；报告见 `reports/step-3.6.2-batch-19-selection-and-production.md` 与 `reports/step-3.6.2-batch-19-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 18 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000118, KA-N-000119, KA-N-000120, KA-N-000121, KA-N-000122, KA-N-000123；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 17 条。
- Backlog 状态更新：Published 7 / Draft 108 / Missing 3；报告见 `reports/step-3.6.2-batch-18-selection-and-production.md` 与 `reports/step-3.6.2-batch-18-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 17 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000111, KA-N-000112, KA-N-000113, KA-N-000114, KA-N-000115, KA-N-000116；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 18 条。
- Backlog 状态更新：Published 7 / Draft 102 / Missing 9；报告见 `reports/step-3.6.2-batch-17-selection-and-production.md` 与 `reports/step-3.6.2-batch-17-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 16 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000105, KA-N-000106, KA-N-000107, KA-N-000108, KA-N-000109, KA-N-000110；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 18 条。
- Backlog 状态更新：Published 7 / Draft 96 / Missing 15；报告见 `reports/step-3.6.2-batch-16-selection-and-production.md` 与 `reports/step-3.6.2-batch-16-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 15 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000098, KA-N-000099, KA-N-000100, KA-N-000101, KA-N-000102, KA-N-000104；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 18 条。
- Backlog 状态更新：Published 7 / Draft 90 / Missing 21；报告见 `reports/step-3.6.2-batch-15-selection-and-production.md` 与 `reports/step-3.6.2-batch-15-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 14 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000022, KA-N-000023, KA-N-000094, KA-N-000095, KA-N-000096, KA-N-000097；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 18 条。
- Backlog 状态更新：Published 7 / Draft 84 / Missing 27；报告见 `reports/step-3.6.2-batch-14-selection-and-production.md` 与 `reports/step-3.6.2-batch-14-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 13 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000016, KA-N-000017, KA-N-000018, KA-N-000019, KA-N-000020, KA-N-000021；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 18 条。
- Backlog 状态更新：Published 7 / Draft 78 / Missing 33；报告见 `reports/step-3.6.2-batch-13-selection-and-production.md` 与 `reports/step-3.6.2-batch-13-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 12 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000010, KA-N-000011, KA-N-000012, KA-N-000013, KA-N-000014, KA-N-000015；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 16 条。
- Backlog 状态更新：Published 7 / Draft 72 / Missing 39；报告见 `reports/step-3.6.2-batch-12-selection-and-production.md` 与 `reports/step-3.6.2-batch-12-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 11 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000089, KA-N-000090, KA-N-000091, KA-N-000092, KA-N-000093, KA-N-000009；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 18 条。
- Backlog 状态更新：Published 7 / Draft 66 / Missing 45；报告见 `reports/step-3.6.2-batch-11-selection-and-production.md` 与 `reports/step-3.6.2-batch-11-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Governance Decision D-30 — Batch 11 Title Collision Approval

- 正式登记 D-30：批准 Batch 11 Handoff 中 17 条精确标题碰撞映射为 D-29 Allowlist 例外（`KA-TC-000004`–`KA-TC-000020`，decision_reference `D-30`），保留实际出现位置证据、理由与批准引用；既有 D-29 三条记录继续有效。
- schema 与语义校验允许 D-29/D-30；V6 仍仅在明确许可的 Published 文档中对精确标题豁免，未放宽未许可/未登记/真实内容泄漏检测。
- 新增 D-30 全量映射回归测试；标记 Batch 11 Handoff 已解决并恢复 Batch 11（Backlog 61–66，不跳过 KA-N-000009）。实施报告见 `reports/step-3.6.2-d-30-title-collision-implementation.md`。
- 未修改既有 Published 正文、Taxonomy、Canonical ID 或发布状态；未创建 Release Record / Tag。

### Step 3.6.2 Batch 11 生产前 Governance Handoff

- 扫描剩余 51 个 Missing Module，发现 17 个规范标题与既有 Published 正文发生精确术语碰撞；按 D-29 禁止自动批准新碰撞的规则提交人工决策，不修改 Published 正文或 Allowlist 未批准条目。报告见 `reports/step-3.6.2-batch-11-title-collision-handoff.md`。

### Step 3.6.2 Batch 10 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000078, KA-N-000081, KA-N-000082, KA-N-000085, KA-N-000087, KA-N-000088；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 18 条。
- Backlog 状态更新：Published 7 / Draft 60 / Missing 51；报告见 `reports/step-3.6.2-batch-10-selection-and-production.md` 与 `reports/step-3.6.2-batch-10-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 9 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000075, KA-N-000079, KA-N-000080, KA-N-000083, KA-N-000084, KA-N-000077；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 18 条。
- Backlog 状态更新：Published 7 / Draft 54 / Missing 57；报告见 `reports/step-3.6.2-batch-9-selection-and-production.md` 与 `reports/step-3.6.2-batch-9-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Governance Decision D-29 — Title Collision Allowlist

- 正式登记 D-29：为未发布规范标题与既有 Published 正文的精确术语碰撞建立受治理 Allowlist。
- 新增 `registry/title_collision_allowlist.yaml`、`schemas/title_collision.schema.json` 与 `build/validators/collision_validator.py`；V6 仅在明确许可的 Published 文档中豁免已批准、精确匹配的标题碰撞。
- 新增 10 个专项回归测试；全量 pytest 223 passed；development / validation / production 三模式 V1–V6 校验与构建 PASSED。
- 标记 Batch 9 生产阻断记录为已解决；报告见 `reports/step-3.6.2-d-29-title-collision-implementation.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Canonical ID 或发布状态；未创建 Release Record / Tag。

### Registry Version 1.8.0 — Step 3.6.2 Batch 8

- 新增 6 篇 Module Draft：KA-N-000053–000058。
- 新增 22 条 Resource Links（KA-RL-000217–KA-RL-000238），Registry Version 1.7.0 → 1.8.0。

### Step 3.6.2 Batch 8 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000057, KA-N-000058, KA-N-000053, KA-N-000054, KA-N-000055, KA-N-000056；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 22 条。
- Backlog 状态更新：Published 7 / Draft 48 / Missing 63；报告见 `reports/step-3.6.2-batch-8-selection-and-production.md` 与 `reports/step-3.6.2-batch-8-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Registry Version 1.7.0 — Step 3.6.2 Batch 7

- 新增 6 篇 Module Draft：KA-N-000046–000049、000051、000052。
- 新增 16 条 Resource Links（KA-RL-000201–KA-RL-000216），Registry Version 1.6.0 → 1.7.0。

### Step 3.6.2 Batch 7 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000049, KA-N-000051, KA-N-000046, KA-N-000047, KA-N-000048, KA-N-000052；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 16 条。
- Backlog 状态更新：Published 7 / Draft 42 / Missing 69；报告见 `reports/step-3.6.2-batch-7-selection-and-production.md` 与 `reports/step-3.6.2-batch-7-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Registry Version 1.6.0 — Step 3.6.2 Batch 6

- 新增 6 篇 Module Draft：KA-N-000059、060、070、071、073、074。
- 新增 21 条 Resource Links（KA-RL-000180–KA-RL-000200），复用既有 Resources；Registry Version 1.5.0 → 1.6.0。

### Step 3.6.2 Batch 6 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000060, KA-N-000059, KA-N-000070, KA-N-000071, KA-N-000073, KA-N-000074；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 21 条。
- Backlog 状态更新：Published 7 / Draft 36 / Missing 75；报告见 `reports/step-3.6.2-batch-6-selection-and-production.md` 与 `reports/step-3.6.2-batch-6-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Registry Version 1.5.0 — Step 3.6.2 Batch 5

- 新增 6 篇 Module Draft：KA-N-000063、065、067、068、069、072（均保持 Draft / Not Reviewed / 0.1.0）。
- 新增 22 条 Resource Links（KA-RL-000158–KA-RL-000179），复用既有 Resources；Registry Version 1.4.0 → 1.5.0。

### Step 3.6.2 Batch 5 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000065, KA-N-000067, KA-N-000068, KA-N-000069, KA-N-000072, KA-N-000063；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 22 条。
- Backlog 状态更新：Published 7 / Draft 30 / Missing 81；报告见 `reports/step-3.6.2-batch-5-selection-and-production.md` 与 `reports/step-3.6.2-batch-5-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Registry Version 1.3.0 → 1.4.0 — Batch 4 Resource Links

- Batch 4 新增 23 条 Resource Links，按 D-28.2 将 `registry_version` 升至 `1.4.0`；未改 Schema、Taxonomy 或 Atlas Version。

### Step 3.6.2 Batch 4 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000035, KA-N-000036, KA-N-000041, KA-N-000042, KA-N-000061, KA-N-000062；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 复用既有 Resources；新增 Resource Links 23 条。
- Backlog 状态更新：Published 7 / Draft 24 / Missing 87；报告见 `reports/step-3.6.2-batch-4-selection-and-production.md` 与 `reports/step-3.6.2-batch-4-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Registry Version 1.2.0 → 1.3.0 — Batch 2–3 累积资源变更

- 按 D-28.2 将 Step 3.6.2 Batch 2–3 新增的 22 条 Resources 与 66 条 Resource Links 纳入 Registry 数据集版本治理，`registry_version` 升至 `1.3.0`；同步更新 `config/atlas.yaml` 与 `governance/registry-version-semantics.md`。未修改 Schema、Taxonomy 或 Atlas Version。

### Step 3.6.2 Batch 3 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000038, KA-N-000032, KA-N-000033, KA-N-000029, KA-N-000040, KA-N-000034；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 新增 Resources 8 条（KA-R-000062–KA-R-000069）；新增 Resource Links 26 条。
- Backlog 状态更新：Published 7 / Draft 18 / Missing 93；报告见 `reports/step-3.6.2-batch-3-selection-and-production.md` 与 `reports/step-3.6.2-batch-3-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 Batch 2 — Content Production

- 新增 6 篇 Draft Module 正文：KA-N-000043, KA-N-000045, KA-N-000025, KA-N-000037, KA-N-000039, KA-N-000028；六维度 AI 独立复审均达到门槛，保持 `Draft / Not Reviewed / 0.1.0`。
- 新增 Resources 14 条（KA-R-000048–KA-R-000061）；新增 Resource Links 40 条。
- Backlog 状态更新：Published 7 / Draft 12 / Missing 99；报告见 `reports/step-3.6.2-batch-2-selection-and-production.md` 与 `reports/step-3.6.2-batch-2-quality-assessment.md`。
- 未修改既有 Published 正文、Taxonomy Baseline、Schema 或 Atlas 版本；未创建 Release Record / Tag。


### Step 3.6.2 — Registry Version 累积变更治理（D-28.2）

- **`config/atlas.yaml`**：`versions.registry_version` `1.1.0` → **`1.2.0`**（MINOR，向后兼容）。依据 D-28.2：Step 3.6.1 新增 32 条 Resources（`KA-R-000016`–`KA-R-000047`）与 46 条 Resource Links（`KA-RL-000023`–`KA-RL-000068`）属于 Registry 数据集变更；Step 3.6.1 结束时版本号未同步，本批生产前补齐。
- **`governance/registry-version-semantics.md`**：同步当前值、升版记录与后续批次规则。
- **保持不变**：Atlas Version `0.1.0`、Taxonomy Version `1.1`、Registry Schema Version `1.0`、Node Record Version `1.0.0`、Schema 文件、十篇 Published 正文；未创建正式 Release、Tag 或对外产物。

### Step 3.5.7 — P7-B Clean Candidate Build, Archive & Backup（D-28 后）

在 D-28 获批并完成 P7-A 后，执行 P7-B 干净候选构建、append-only 归档、未加密 ZIP 打包、仓库外独立备份与恢复验证、Release Gate。**仍为 preview / candidate，未创建正式 Release Tag、Release Record，未对外投递，未升级 Atlas 版本。**

治理同步（P7-B-A）：

- **`governance/release-policy.md`**：Registry Version 定义对齐 D-28.2 宽口径（Nodes / Relationships / Resources / Resource Links / Taxonomy Events；纯格式调整不触发；与 Registry Schema Version 独立）；删除加密 ZIP / 7z 的旧现行表述，明确默认未加密 ZIP（D-23）、加密推迟（D-16 / D-24）；补齐 D-21 / D-22 / D-25 口径。
- **文档库决策记录**（仓库外）：同步 D-28 四项决策及实施记录。
- **`releases/_template/start-here.txt`**：浏览器支持改为显式占位符（已验证 / 未实测分别填写），不再默认声称 Firefox、Safari 可用。
- **`README.md`**：更新当前阶段、版本映射与已完成/未完成清单，移除“加密推迟至 Step 3.5.6”“Phase B 待验收”等陈旧表述。

干净候选构建（P7-B-B）：

- 构建起点 `0f43f0d926da215b7a032ecb6ef8e32599b9367c`（工作树干净）；`--build-date 2026-12-16T07:10:00Z`。
- Atlas Version `0.1.0`（preview）/ Registry Version `1.1.0`（D-28）/ Taxonomy Version `1.1` / Registry Schema `1.0` / Node Record `1.0.0`；其余版本不变。
- Production HTML：349 251 B / SHA-256 `160d7b04d4a9bef3580c5ef2221491b5fecfcce428a1fa3a0a16521ba121b33c`；Manifest v2 校验通过（`provenance.git_commit=0f43f0d…`，`git_dirty=false`）。
- 三模式 V1–V6 全部 PASSED；`pytest` 194 passed；Chrome 158 与 Edge 158 针对新产物重新核验并提交证据（`3d787c5`），Firefox / Safari 仍 `not_evaluated`。

候选归档与打包（P7-B-C / P7-B-D）：

- 新增 append-only 条目 **`releases/v0.1.0-20261216/`**（`status: candidate`，`origin: built`），含 HTML、manifest、release-notes、开始使用.txt、build-record.json、SHA256SUMS.txt；`releases/index.json` 追加该条目。旧条目 `releases/v0.1.0-20261215/` 未修改。
- 未加密 ZIP：`dist/v0.1.0-20261216/AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip`，108 958 B / SHA-256 `4077e165d30c311bf68a31658d6b0833879033d59203184a84469aadb10686f4` + `.sha256` sidecar；旧 ZIP 未覆盖。
- 仓库外独立备份目录（仓库之外，由 `backup` 命令生成并逐条校验）刷新为 2 个条目（index sha256 `501ffbb9…3a59`）；从备份恢复到独立临时目录，6 个文件逐字节哈希与仓库归档一致。
- Release Gate（`v0.1.0-20261216`）：**PASS WITH LIMITATIONS**（9 PASS / 1 WARN / 0 FAIL）；WARN 为 Firefox / Safari 未实测，已在 release-notes.md 明确披露。

### Step 3.5.7 — Registry Version Upgrade（D-28）

执行已批准的 D-28：`registry_version` `1.0.0` → **`1.1.0`**（MINOR，向后兼容）。这是 D-17 已 Accepted 的 Registry Version 1.0 → 1.1 的执行落实与文档纠偏，**不是**新增 Taxonomy 变更，也不由 `taxonomy_version` 推导。

- **`config/atlas.yaml`**：`versions.registry_version` 更新为 `"1.1.0"`，并更新对应注释。
- **升版依据**：初始冻结（`cae9a19`，126 节点）后 Registry 数据集发生纯增量扩展——新增 3 个 Topic 节点（`KA-N-000127`–`KA-N-000129`）、17 条 Relationships、8 条 Resources、14 条 Resource Links、3 条 Taxonomy Events（`KA-EVT-000001`–`KA-EVT-000003`）；既有记录逐字段未变。D-17 已 Accepted 并记录 Registry Version 1.0 → 1.1，仓库配置当时漏改，本次补齐。
- **`governance/registry-version-semantics.md`**：更新字段映射与状态；落实 D-28.2 宽口径（Registry 数据集范围 = Nodes + Relationships + Resources + Resource Links + Taxonomy Events；纯格式/注释/排版调整不触发升版；与 Registry Schema Version 独立管理）；更正两处历史表述——`taxonomy_version: 1.1` 从初始提交起即为 1.1、本次 Topic 扩展未改该值；初始冻结以来增量为 3/17/8/14/3。
- **保持不变**：Atlas Version `0.1.0`、Taxonomy Version `1.1`、Roadmap Version `1.1`、Node Specification Version `1.1`、Registry Schema Version `1.0`、Node Record Version `1.0.0`；十篇已发布正文、Taxonomy Baseline、Registry 数据与六份 Registry Schema 均未改。
- **Deferred to P7-B**：未创建新归档条目、未修改 `releases/index.json`、未覆盖既有归档、未重新打包 ZIP、未创建 Git Tag 或 Release Record。既有归档 `releases/v0.1.0-20261215/` 的 manifest 仍如实保留 `registry_version: 1.0.0`。

### Step 3.5.6 — Production Readiness Implementation（D-20～D-27）

按用户批准的 D-20～D-27 交付发布治理基础设施。**未发布、未打 Tag、未加密、未改 Atlas 版本（0.1.0）、未改十篇正文。**

治理与版本语义（P0，D-20）：

- 新增 `governance/registry-version-semantics.md`：10 行版本字段映射表，明确 `registry_version`（Registry 数据集，1.0.0）、`taxonomy_version`（分类体系，1.1）、Node Record `version`（单条记录，1.0.0）、`registry_schema_version`（1.0）互不推导。核实结论：此前“Registry 1.1”属口径错误，不存在数据冲突。
- `config/atlas.yaml`：为每个版本标识加语义注释，新增 `release.release_type: "preview"`。**未修改任何版本值**；`registry_version` 是否升 `1.1.0`（R-1）列为待批准项。

Manifest v2（P2，D-22）：

- `release.py`：`MANIFEST_VERSION=2.0`；版本标识分字段；删除含糊的 `release.schema_version`；新增 `content`（发布文档数 10 / Module 7 / Topic 3 / 未发布 111 / `content_version` 分布）与 `provenance`（`git_commit`、`git_dirty`）。
- 新增 `schemas/manifest.schema.json`（2020-12，`additionalProperties: false`），`release.validate_manifest()` 在写盘前校验。
- `build.py`：新增 `resolve_taxonomy_version()`、`published_content_stats()`（按 Frontmatter `content_status` 统计，与构建模式无关）。

发布归档（P1，D-25）：

- 新增 `build/scripts/release_archive.py`：`create` / `verify` / `backup` / `restore`，拒绝覆盖已有条目，`index.json` 只追加，`status` 为 `candidate|released|superseded|withdrawn`，`origin` 区分 `built` 与 `reconstructed`。
- `releases/v0.1.0-20261215/`：首个候选条目（`status=candidate`，identity 明示“Phase B pilot build，非已发布 Release”），含 HTML、manifest、release-notes、开始使用.txt、build-record.json、SHA256SUMS.txt。
- `releases/README.md`、`releases/index.json`、`releases/_template/`；独立备份至仓库外 `releases-backup/` 并完成一次恢复验证；干净检出下 `verify` 通过（见 `.gitattributes` 说明）。

打包与门槛（P4/P3，D-23/D-21）：

- 新增 `build/scripts/package.py`：未加密 ZIP（DEFLATE 9），5 个文件，拒绝覆盖、拒绝 manifest 哈希漂移，打包后回读校验；输出 sidecar `.sha256`。
- 新增 `build/scripts/release_gate.py`：10 项发布门槛（三模式 V1–V6、全量测试且禁止未解释 skip/xfail、确定性重建、Manifest 一致性、内容披露、归档校验、版本语义、用户文档、浏览器证据、分发包），输出 `PASS/WARN/FAIL` 与 JSON 报告。

回滚与热修（P6，D-27）：

- `releases/RELEASE-PROCESS.md`：Release 状态流转、撤回 / superseded、PATCH 与 Hotfix、事实性内容修正、未发布内容泄露处置、历史产物保留与根因追踪；禁止静默替换同版本产物。

浏览器核验（P5）：

- Chrome 158 实测：导航、搜索、Topic 锚点、控制台 0 消息、离线 `file://` 均通过；Edge 158 无头渲染核验通过；Firefox / Safari 标记 `not_evaluated`（环境不具备，不推断为兼容）。证据 `reports/browser-verification.json`、`reports/browser-evidence/edge.png`。

构建与仓库：

- `.gitattributes`：新增 `releases/** -text -diff`、`reports/browser-evidence/** binary`，保证归档在 checkout 后仍逐字节可校验（否则干净克隆里 `SHA256SUMS.txt` 会失效）。
- 测试：177 → 194 个用例全部通过。新增 `test_release_governance.py`（8）、`test_release_archive.py`（9）。
- Production 产物保持 349 251 B / `16fe1849…3c78`（确定性重建复核一致）；分发包 `AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip` 108 337 B / `681b5176…5302`。

### Step 3.5.5 — End-to-End Pilot Validation（Phase A）

新增七篇 Pilot 内容与首批 Topic 节点，并细化搜索索引字段契约。

内容：

- 七个 Pilot Module 重写/新建，统一 `In Review`（未发布）：01.1.03 Agent 架构、01.1.07 RAG 与知识系统、01.2.08 视觉语言模型、02.1.08 大模型强化学习、02.2.02 GPU 编程、03.1.10 视觉-语言-动作模型、03.2.03 工业计算机视觉。每篇含表格、fenced 代码块、公式块、交叉引用与学习路径。
- 三个 Topic 节点与文档：`KA-N-000127` Agent 循环与终止条件、`KA-N-000128` 文档切分与索引策略、`KA-N-000129` CUDA 执行模型与内存层次。

Registry：

- `registry/nodes.yaml`：126 → 129 个节点（新增 3 个 Topic，Display Code 为父 Module 的扩展码）。
- `registry/resources.yaml`：7 → 13 条（CLIP、DeepSeekMath/GRPO、RT-2、OpenVLA、MVTec AD、ReAct）。`published_at` 未确证者保持 `null`，不编造日期。
- `registry/relationships.yaml`：9 → 26 条；`registry/resource_links.yaml`：8 → 20 条。
- `registry/taxonomy_events.yaml`：`KA-EVT-000001`–`000003`（`Created`）。
- `config/build.yaml`：`expected_counts` 增加 `Topic: 3`；`pilot.module_documents` 扩为 7 个；节点总数基线扩展需用户批准（报告中标注回退路径）。

构建：

- `assemble.py`：`SearchEntry` 明确双层语义，新增 `summary` 字段；Track 的分类定义进入 `summary`、`text` 保持为空；Module/Topic 未发布时 `summary` 与 `text` 均为空；导航新增 Topic 子列表；搜索索引新增 Topic 条目。
- `artifact_validator.py`：`ENTRY_KEYS` 增加 `summary`；新增三条层规则（taxonomy 层不得带正文、content 层不得带分类摘要、Track 摘要必须非空）。
- `atlas.js`：搜索打分与摘要同时读取 `text` 与 `summary`。
- `atlas.css`：新增 `.nav-topics` 样式。

测试：31 → 131 个用例全部通过。新增 `test_pilot_pipeline.py`（24 个），`test_content.py`、`test_registry.py`、`test_build_pipeline.py` 随内容与节点基线同步更新。

产物（固定 `--build-date 2026-12-15T00:00:00Z`，128 条搜索条目）：

| 模式 | 正文 | SHA-256 |
|---|---|---|
| development | 7/118 Module + 3 Topic | `0a296d03f142192503f5d3fd187ae9548c559176fa382592cef1a93beebf9fa9` |
| validation | 0/118 | `de63271bf0f2e359396b9f94b2227206a057db30f9a2b41ed91d86cd2d1a113d` |
| production | 0/118 | `d1ef3a89dc967a4daf6d98cb30da54a2f3910b0418b1e0ed1debf6d16ae59119` |

### Step 3.5.5 Phase A — Review & Remediation

对十个 Pilot 文档（7 Module + 3 Topic）做独立复审并定向整改；未变更任何生命周期状态。

治理：

- D-17 已批准：基线为 1 Domain / 7 Track / 118 Module / 3 Topic = 129 Knowledge Node；`KA-N-000127`–`000129` 永久占用。
- 文档库 `Canonical-ID-Registry-V1.0.md` 新增 §9「Registry V1.1 基线扩展」，登记三个 Topic 与事件，§1–§8 保持原样（不改写历史）。
- D-16 保持推迟：`build/config/production.yaml` 仍为 `encrypted_archive: false` / `encrypted_archive_status: "deferred"`，未引入任何加密实现。

内容（均为定向修改，版本升 PATCH）：

- `KA-N-000026` 0.2.0 → 0.2.1：修正循环骨架中“重复失败动作”分支；资源性质与关系表述修正。
- `KA-N-000030` 0.2.0 → 0.2.1：移除“收益最高”等无来源最高级表述，RRF 与位置效应补限定。
- `KA-N-000050` 0.1.0 → 0.1.1：修正 §4.1 标题与表格行数不符；训练阶段由“不可调换”改为“开源两阶段配方的典型展开”并补 LLaVA / BLIP-2 依据；token 估算改为可复核换算。
- `KA-N-000066` 0.2.0 → 0.2.1：修正训练骨架（`logp_old` 未定义、方差判定顺序、优势广播），补 DPO 与在线 RL 的分工。
- `KA-N-000076` 0.1.0 → 0.1.1：延迟表标注量级估计并把 Topic KA-N-000129 指定为维护主版本；分块 GEMM 补 blockDim 与越界前提。
- `KA-N-000103` 0.1.0 → 0.1.1：修正动作缓冲逻辑（每步重规划 + 无界增长）；流匹配步数与“数据多样性”结论降级为经验判断。
- `KA-N-000117` 0.1.0 → 0.1.1：新增 §4.1 成像前提与精度换算；`hash(image)` 改为 SHA-256 内容摘要。
- `KA-N-000127` 0.1.0 → 0.1.1：删除“绝大多数事故”类断言；骨架补决策侧 token 计入。
- `KA-N-000128` 0.1.0 → 0.1.1：块长口径与父模块统一；修正重叠按字符切片、跨章节重叠、未预留预算与空输入误删。
- `KA-N-000129` 0.1.0 → 0.1.1：补齐 C 片段变量声明与硬件上限查询；补 L1 与共享内存共享物理存储的说明。

Registry：

- `registry/resources.yaml`：13 → 15 条（LLaVA 2304.08485、BLIP-2 2301.12597，`published_at` 已按 arXiv v1 提交日核验）。
- `registry/resource_links.yaml`：20 → 22 条（新增两条指向 `KA-N-000050`）。
- `registry/taxonomy.yaml`：描述同步为 118 Module 基线 + 3 Topic = 129 节点。

测试：131 → 158 个用例全部通过。新增 27 个内容契约用例（Topic frontmatter、修订摘要与版本一致、正文关系让位于注册表、每个 Pilot Module 至少一条 E1 来源）。

审计澄清（R-01 / R-02 / R-03）：158 → 159 个用例。新增 1 个统计回归用例 `test_search_index_composition_is_one_entry_per_node`，固定搜索索引“一节点一条目”的构成（总数 128 = 7 Track + 118 Module + 3 Topic；development 层分布 taxonomy 118 + content 10；validation / production 全部为 taxonomy 且可导航者仅 Track）。生产代码、V1–V6 校验器、Schema 与内容均未改动；报告修订 F.4 索引口径、A.4 版本区分与 H 提交链。

验收澄清（R-04 / R-05，纯文档）：

- R-04：核对 D-13 / D-14 / D-17 原文，确认 Production 展示 3 个 Active Topic 的标题与 Display Code **不属于** D-13 明文范围（D-13 只到 “eligible Active Module”），标记为待确认补充决策 `R-04-P1`，不改变任何构建行为，也不把该可见性表述为已获授权。
- R-05：A.4.1 标题由“四个版本维度”改为“规范版本、注册表版本与数据版本字段的区分”，按规范层 / 注册表层 / 数据字段与文件层三层整理 7 项版本标识；未改变任何版本号或版本管理规则。

Phase A 最终验收与 Phase B 授权（文档基线同步，未执行发布）：

- **Step 3.5.5 Phase A：Accepted。** R-01 至 R-05 澄清完成；十篇内容的 PASS 仍为复审建议，不等于自动改变生命周期。
- **D-19 Production Taxonomy Visibility Extension：Accepted。** R-04-P1 采用 B，Production 公开 Active Module 与 Active Topic 的分类元数据；未发布正文、Summary、Definition 与内部审查信息继续隔离。现有构建行为已符合该决策。
- **Phase B：Authorized / Not Yet Executed。** 用户明确批准 026、030、050、066、076、103、117、127、128、129 十篇进入 `In Review → Accepted → Published` 流程；实际状态转换、Production 构建与发布验证尚未执行。Step 3.5.5 整体尚未 Accepted，Step 3.5.6 未启动。

### Step 3.5.5 Phase B — Publication & Production Pilot（已执行，待独立验收）

十篇获授权文档完成 `In Review → Accepted → Published`，Production 首次包含已发布正文。

内容生命周期（2026-12-15 执行，未倒填日期）：

- 十篇文档：`KA-N-000026`、`030`、`050`、`066`、`076`、`103`、`117`、`127`、`128`、`129`。
- 两次转换分别提交：`content: accept the ten phase B pilot documents` → `content: publish the ten phase B pilot documents`，Git 历史可核验中间状态。
- 最终 Frontmatter：`content_status: Published`、`review_status: Reviewed`、`last_reviewed_at: 2026-12-15`、`updated_at: 2026-12-15`，`content_version` 由 0.x 升为 **1.0.0**（首次发布）。
- 每篇在维护说明中新增 `修订摘要（1.0.0）`，注明正文未修改、审查依据为 Phase A 模型独立复审（分数 80–86），非人类同行评审；未创建 reviewer 身份，`authors` 仍为空数组。
- 未新增 Frontmatter 字段（现有契约已能表达 Accepted / Published 元数据），未新建 Taxonomy Event、未改任何 Canonical ID / Display Code / 父子关系 / 129 节点基线 / Registry 记录。

构建与验证：

- 三模式 V1–V6：development / validation / production 全部 `ERROR 0 / CRITICAL 0 / WARNING 0`，`PASSED`。
- pytest：159 → **176** 个用例通过，新增 `build/tests/test_publication.py`（17 个发布回归），其余测试从 Phase A 冻结基线更新为发布基线（未削弱任何校验规则）。
- 浏览器（真实 Chrome，`file://`）：10 篇文章、26 张表、35 个代码块、3 条 Topic 导航均为锚点、34 处交叉引用全部有目标、控制台 0 消息、网络仅 1 条 `file://` 文档请求、无 `http(s)://` 外链资源。

产物（`--build-date 2026-12-15T13:37:00Z`，128 条搜索条目）：

| 模式 | 正文 | 字节 | SHA-256 |
|---|---|---:|---|
| development | 7/118 Module + 3 Topic | 350 302 | `f5838e4383d154a6a5dc06c3c888d83018af7cfd4ee693e8656b3cdfe82a7aef` |
| validation | 7/118 Module + 3 Topic | 350 183 | `5d1347c0b62735364f5308d94fddfc761af1234dcd2a78b29635bd2722389bab` |
| production | 7/118 Module + 3 Topic | 350 183 | `c22f906d6480a59410f7dfd0be245a487aaae84c2022fd1925bf0c54af3c1db2` |

未变更：Atlas Version 仍为 0.1.0（本次是 Production Pilot 构建，不是正式 Atlas Release）；Registry / Roadmap / Schema / Node Specification 版本不变；D-16 加密包仍推迟；Step 3.5.6 未启动。

### Step 3.5.5 Phase B — Final Governance Remediation（已执行，待最终验收）

独立验收指出 Production 文章徽章同时暴露 `priority` 与审查日期。本轮把公开元数据改为**允许清单**口径：只渲染被决策明确批准为公开的字段，其余默认不显示；Frontmatter 与 Registry 值保持不变。

- 移除：`priority`（建设优先级，属内部建设字段）、`last_reviewed_at`（元数据行的“审查 2026-12-15”）、`depth_level`（深度）、`maturity`（成熟度）——后两者检索 D-13 / D-14 / D-17 / D-19 均无公开授权，按验收要求抑制。
- 保留：`content_status`（D-14 要求公开界面区分“已发布 / 内容尚未发布”）、`display_code`（D-13 / D-19 公开分类元数据）、`content_version`（已发布内容版本）、`canonical_id`、`name_en`。
- 徽章固定为「发布状态 · Display Code · 内容版本」，元数据行固定为「Canonical ID · 英文名」。
- 未改：十篇 Frontmatter 的任何生命周期字段、Registry、Schema、`config/`、V1–V6 校验器、D-13 / D-14 / D-17 / D-19 文本、搜索索引可见性规则、已发布内容范围。
- 测试：176 → **177** 个用例通过。新增 `test_article_metadata_exposes_no_editorial_or_review_fields`，锁定徽章与元数据行不得出现 `优先级` / `深度` / `成熟度` / `审查` / 发布日期 / `reviewer`，并锁定元数据行恰为两段。

产物（`--build-date 2026-12-15T13:59:00Z`，128 条搜索条目）：

| 模式 | 正文 | 字节 | SHA-256 |
|---|---|---:|---|
| development | 7/118 Module + 3 Topic | 349 370 | `96de99325ae1c44948d0210ee33c41c4d76643f287f3f2c16db1d06ef1cf4d0c` |
| validation | 7/118 Module + 3 Topic | 349 251 | `fd5e2c5069466c4d61fc9818b168a180c4363467ae1f731ffe9eb2996453bfa0` |
| production | 7/118 Module + 3 Topic | 349 251 | `16fe1849db487999bab69684a304d57be2888811d328a6ac95348a74b8953c78` |

整改前 Production 产物（350 183 B，`c22f906d…1db2`）按仓库惯例归档于 `dist/evidence/phase-b/pre-remediation/`。报告：`reports/step-3.5.5-phase-b-remediation.md`。

### Step 3.5.6 — Production Readiness Review（评估已提交，待批准）

只做评估与提案，未实施任何发布架构、未加密、未创建 Release、未改任何版本号与内容。

- 结论：**Conditional Go（Pilot Preview 10 篇）/ No-Go（Atlas 1.0 完整版）/ No-Go（加密付费包，本期）**。
- 就绪矩阵 9 项：内容（Not Ready 完整版 / Conditionally Ready 预览版）、分类与元数据（Ready）、构建可靠性（Ready）、产物完整性（Conditionally Ready）、分发兼容性（Conditionally Ready）、加密（Not Ready）、离线可用（Ready）、文档（Conditionally Ready）、维护与更新（Not Ready）。
- 实质发现：Registry 版本无单一数字（`nodes.yaml` 1.0.0 / `taxonomy.yaml` 1.1）；Manifest 缺 node specification、registry 版本与内容汇总；无 release 归档机制（Phase A 原件丢失的根因）；仅 Chrome 实测。
- 建议决策 D-20 至 D-27（发布版本体系、发布门槛、Manifest v2 与 Release Notes、默认打包未加密 ZIP、D-16 加密选项、永久归档、用户文档、回滚流程），**全部待用户批准**。
- 实测：产物 349 251 B、128 搜索条目、零外链；ZIP（Deflate）压缩后 105 840 B；同 `--build-date` 复现同哈希。
- 报告：`reports/step-3.5.6-production-readiness-review.md`。

产物（固定 `--build-date 2026-12-15T00:00:00Z`，两次构建哈希一致）：

| 模式 | 正文 | 大小 | SHA-256 |
|---|---|---:|---|
| development | 7/118 Module + 3 Topic | 347 238 B | `ecda6434639559f8908133e468b218dfc0b06fae602812b11988ea271608c767` |
| validation | 0/118 | 81 979 B | `de63271bf0f2e359396b9f94b2227206a057db30f9a2b41ed91d86cd2d1a113d` |
| production | 0/118 | 81 979 B | `d1ef3a89dc967a4daf6d98cb30da54a2f3910b0418b1e0ed1debf6d16ae59119` |

### Step 3.5.4 — Finalization & Governance Alignment

决策落地 D-13 至 D-16。

变更：

- 搜索索引改为两层结构：`layer: taxonomy | content`、`content_state: published | unpublished | not_applicable`、`navigable` 布尔、`code`、`aliases`（D-14）。
- 生产搜索覆盖全部 118 个 Active Module 的公开分类元数据（名称、英文名、别名、Display Code），未发布者 `text` 为空、不可点击、前端标注"内容尚未发布"（D-14）。
- 导航与搜索只纳入 `Active` 节点（D-13，`ELIGIBLE_STATUSES`）。
- V6 新增层规则校验：未发布条目不得带正文或锚点、已发布条目必须可导航、不得暴露编辑元数据（D-14）。
- `build/config/production.yaml`：`encrypted_archive: false`、`encrypted_archive_status: "deferred"`，并注明 D-16（推迟至 Step 3.5.6）。
- 前端：搜索命中 Display Code 与别名；未发布结果渲染为不可点击卡片 + 徽标；新增对应样式。

测试：新增 15 个用例（分类层搜索、别名索引、Draft 正文排除、编辑元数据排除、D-15 三种情形、V6 层规则负向用例、D-16 配置断言），全量 83 个通过。

产物（固定 `--build-date 2026-12-15T00:00:00Z`）：

| 模式 | 搜索条目 | SHA-256 |
|---|---|---|
| development | 125 | `538bba6a50ebc1ede4712e1a9dc6836803006e1b844bafffe2ea906fcd49be3b` |
| validation | 125 | `307eb0299eae81249f5abfb016e30cd1a3cf54b15f79c06288c87c9b45cc6a82` |
| production | 125 | `1f714f4cdfdd37af2cd59e6664c538460aab9000f16a92f212e8a829d9b31877` |

### Step 3.5.4 — Build Pipeline MVP

新增：

- `build/scripts/render.py`：Markdown → HTML；Canonical ID 仅在节点进入本次构建时链接化，否则保留为带 `data-missing-node` 的可见文本；章节锚点 `sec-1..n`。
- `build/scripts/assemble.py`：两遍内容选择（排除项从不进入渲染器）、Track/Module 导航、目录、搜索索引、单页 HTML 组装。
- `build/scripts/release.py`：Build Manifest、SHA-256、sidecar 校验和。
- `build/scripts/build.py`：构建 CLI，串联源校验 → 渲染 → 组装 → 产物校验 → 清单。
- `build/validators/artifact_validator.py`：V6 产物校验十项（单产物、内嵌资源、外部依赖、搜索索引、锚点、交叉引用、草稿泄漏、构建标记、编码结构、Manifest 一致性）。
- `build/templates/index.html.j2`、`build/assets/css/atlas.css`、`build/assets/js/atlas.js`：单页阅读器（离线、无 CDN）。
- `build/tests/test_build_pipeline.py`：37 个用例，覆盖渲染、导航、搜索索引、引用解析、组装、外部依赖检测、Draft 排除、V6 负向用例、可复现构建。
- `reports/step-3.5.4-build-pipeline.md`：本阶段实施与验证报告。

变更：

- `requirements.txt`：锁定 `markdown-it-py==3.0.0`、`Jinja2==3.1.4`。
- `config/atlas.yaml`：新增 `atlas.description`，用于产物页头与 Manifest。
- `build/scripts/build.py`：`BuildResult` 增加 `expectation` 字段，供测试复用 V6 预期。

产物（`dist/` 不入版本控制）：

- development：`dist/dev/AI-Engineering-Knowledge-Atlas.dev.html`（3/118 篇正文，10 条搜索条目）。
- validation：`dist/validation/AI-Engineering-Knowledge-Atlas.validation.html`（0/118）。
- production：`dist/AI-Engineering-Knowledge-Atlas.html`（0/118）。
- 三者均附 `manifest.json` 与 `.sha256`，V6 全部 `PASSED`。

说明：

- 加密 ZIP / 7z 打包未实现，密码分发策略未决策。

### Step 3.5.3 — Repository Initialization

新增：

- 仓库目录骨架；7 个 Track 目录与导航 README。
- `registry/nodes.yaml`：1 Domain、7 Tracks、118 Modules，共 126 个节点，Canonical ID 与 Registry V1.0 完全一致。
- `registry/resources.yaml`：7 条资源记录（论文、官方文档、课程）。
- `registry/relationships.yaml`：9 条节点间语义关系。
- `registry/resource_links.yaml`：8 条资源关联。
- `registry/taxonomy.yaml`：1 条分类体系元数据（版本 1.1，Active）。
- `registry/taxonomy_events.yaml`：空表，等待冻结后第一次结构变更。
- `schemas/`：node、resource、relationship、resource_link、taxonomy、taxonomy_event 六份 JSON Schema（Draft 2020-12）。
- `build/validators/`：文件、Schema、身份与分类、引用、内容五个校验器。
- `build/scripts/validate.py`：校验 CLI，支持 validation / development / production 三种模式。
- `build/tests/`：pytest 测试。
- `governance/`：生命周期、质量门槛、证据与资源、审查、发布五份规则。
- `templates/`：Module、Topic、Resource、Relationship 模板。
- 3 个 Module 初稿：`KA-N-000026`、`KA-N-000030`、`KA-N-000066`。

说明：

- 分类体系元数据只保留在 `registry/taxonomy.yaml`，未创建 `config/taxonomy.yaml`，以避免重复权威来源。
- 未创建 `LICENSE`，许可方式尚未决策。

### 初始冻结（设计阶段，已完成）

- Taxonomy 冻结：7 Tracks / 118 Modules；Canonical ID Registry V1.0 分配 `KA-N-000001`–`KA-N-000126`。
- Node Specification V1.1 Finalized；Registry Schema & Data Model V1.0 Accepted。
- Architecture Specification V1.0 Accepted；Step 3.4 关闭。
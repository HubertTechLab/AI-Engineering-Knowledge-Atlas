# Step 3.6.5 — License and Visibility Decision Brief

> **Superseded / Historical Status:** 本报告是历史审计记录，保留当时的事实、判断与验证结果；其中关于 License 未决、仓库维持 Private、公开范围或 Public 就绪度的阶段性结论，已被 Step 3.6.6 的 Split Licensing 正式决策与 Step 3.6.7 的 Public Repository Finalization 取代，不代表当前项目状态。当前授权与公开边界以 `LICENSE`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` 与 `docs/license-decision.md` 为准；本报告仅按最小方式脱敏个人路径与身份信息。

- **日期：** 2026-12-17
- **性质：** 工程决策支持简报，不构成法律意见；不新增、不推定任何 License。
- **相关文件：** `docs/license-decision.md`、`reports/step-3.6.4-github-readiness-assessment.md`、`README.md`「License 与公开状态」。
- **结论先行：** 当前 License 仍未决定且仓库无 `LICENSE` 文件。**建议先以 Private GitHub 仓库托管并保持 `main` 分支推送；在许可、内容再分发边界与历史路径处理完成前，不建议设为 Public。**

## 1. 当前状态复核

| 项目 | 现状 |
|---|---|
| 根目录 `LICENSE` / `LICENSE.md` | 均不存在（`git ls-files` 无许可文件） |
| README / docs 声明 | 明确写明“尚未选择或授予任何开源许可证”，建议 Private，详见 `docs/license-decision.md` |
| 发布状态 | Atlas Version `0.1.0`（`preview`）；无 Release Record、无 Git Tag；`Published` 仅表示通过质量门槛并可进入 Production HTML |
| 仓库卫生 | 当前跟踪树无凭证、无个人绝对路径；历史提交仍含 11 行旧本机路径（见 `reports/step-3.6.5-historical-git-hygiene-report.md`） |
| 远程状态 | 无远程、未推送；本地 `main` 115 个提交，工作树干净 |

## 2. 权益与内容盘点

### 2.1 项目自有内容（需权利人确认归属）

- **知识内容：** `tracks/*/modules/*.md`（118 篇）、`topics/*/*.md`（3 篇）正文与 Frontmatter（含审查日期、状态、版本）；`docs/` 仓库文档；`config/terminology.yaml` 等配置。
- **结构化数据：** `registry/` 全部 YAML（129 个节点、69 条资源、424 条 Resource Link、26 条关系、分类与事件、标题碰撞例外）。
- **治理与审计记录：** `governance/` 规则与 D-13 至 D-30 决策；`reports/` 全量审查、批次、审计、构建验证与交接报告（含逐篇审查分数与 111 份个人审查记录）；`releases/` 历史 candidate 归档。
- **软件与构建资产：** `build/` 脚本、校验器、模板、静态资源、测试；`schemas/`；`templates/`；`.github/workflows/ci.yml`；`requirements.txt`。
- **阅读产物：** `dist/AI-Engineering-Knowledge-Atlas.html`（2,884,339 bytes，SHA-256 `1506e197...bbde8`）、`.sha256`、`manifest.json`。

### 2.2 第三方内容与来源归属

- `registry/resources.yaml` 的 69 条资源以**元数据引用**方式登记（标题、URL、类型、年份、证据等级等），指向公开论文（arXiv、会议/期刊页面）、官方文档、教程与课程等；正文中的引用通过 Resource ID 与 Resource Link 溯源。
- 仓库内**未打包或复制整篇第三方论文、书籍章节或文档正文**；未 vendoring 第三方代码；Python 依赖（PyYAML、jsonschema、pytest、markdown-it-py、Jinja2）仅通过 `requirements.txt` 声明版本并由使用者从 PyPI 安装，各自遵循其上游许可证（需在公开分发前复核依赖许可证清单与 NOTICE 需求）。
- **重要边界：** 原始论文/文档“可公开获取”不等于“允许再分发”；正文中的综述、转述、公式重述与少量引文的再分发边界需由权利人/合规确认，尤其是未来若以 CC BY 等开放许可公开知识内容时。
- 构建产物 HTML 内嵌了全部 121 篇正文文本，其再分发条件**继承**对应内容的权利状态，不因“HTML 可离线阅读”而独立获得开放许可。

### 2.3 软件许可与知识内容许可的区分

| 资产类别 | 示例路径 | 许可性质 | 说明 |
|---|---|---|---|
| 软件 / 构建代码 | `build/**/*.py`、`build/tests/`、模板、`schemas/`、CI 配置 | 代码许可证（如 MIT / Apache-2.0 / BSD，由权利人选择） | 决定他人可否复用、修改、分发构建工具与模板 |
| 知识内容 | `tracks/`、`topics/`、`registry/`、`docs/`、`reports/`、`governance/` | 内容许可证（如 CC BY / CC BY-SA / CC BY-NC / 自定义/保留所有权利） | 决定他人可否转载、改编、商用知识正文与治理记录 |
| 生成阅读产物 | `dist/AI-Engineering-Knowledge-Atlas.html` | 随内容许可（如采用分离模式则单独声明） | 内嵌正文，通常与内容许可一致或更严格 |
| 第三方引用 | `registry/resources.yaml` 元数据 + 正文引用 | 归属各自权利人 | 不因收录而改变第三方权利；仅元数据引用 |

- 在未声明许可时，代码与内容均默认保留所有权利（All rights reserved）；GitHub 公共仓库的托管条款仅授予平台内查看与 fork 等有限权限，不等于开源授权。
- 若采用双许可，必须在仓库根目录分别说明适用范围（例如 `LICENSE` 覆盖代码，`LICENSE-CONTENT` 或 `NOTICE` 覆盖内容），并在 README 更新。

## 3. 三种可见性与许可方案对比

| 维度 | A. Private GitHub（无开源 License，推荐当前采用） | B. Public GitHub + 明确选定 License 并核实再分发权限 | C. Public 源码仓库 + 内容单独受控分发 |
|---|---|---|---|
| 是否需要 `LICENSE` | 不需要（可保留 All rights reserved 声明） | **必须**明确选定代码与内容许可并添加文件 | 需要明确公开部分的代码许可；内容可保留所有权利或另设受控条款 |
| 公开暴露面 | 仅维护者与被邀请协作者 | 全部 Markdown/YAML 正文、Registry、治理记录、审查分数、报告、构建代码、历史提交 | 代码/模板/构建/CI 公开；121 篇正文、Registry、HTML、审查/治理记录留在私有仓库或受控渠道 |
| 法律/合规前置条件 | 无强制前置；仅需确认 GitHub 账户与托管合规 | 权利人完成许可选择；核实第三方引用与依赖再分发权限；处理历史路径；决定治理/审查记录是否公开 | 明确拆分边界（哪些目录公开）；对公开骨架与私有内容分别声明权利；确认构建不含未授权内容 |
| 技术实现 | 直接推送 `main`（见推送命令文档） | 同左；先按历史卫生报告方案 A/B 处理旧路径；添加 LICENSE/NOTICE 并更新 README | 需拆分仓库或使用子模块/私有内容仓库 + 公开工具仓库；CI 仅对公开工具运行；HTML 通过 Release/站点等渠道单独分发 |
| 主要风险 | 协作与公开阅读受限；未来公开仍需补许可 | 许可选择不当会错误授予权利；公开治理/审查记录可能超出预期；历史路径公开 | 拆分维护成本高；构建可复现性在公开仓库需提供样本/占位内容；易误推私有内容 |
| 适用场景 | 当前阶段（许可未定、仅本地/小范围维护） | 权利人已决定开放内容并接受完整暴露面 | 希望开源构建工具/规范但控制知识内容商业化或分发 |

## 4. 推荐与决策路径

1. **立即路径（推荐）：方案 A — Private 仓库。**
   - 创建 GitHub Private 空仓库，推送本地 `main`（**不**创建 Release/Tag，**不**添加未经批准的 License）。
   - Private 仓库仅对 owner 与授权 collaborator 可见；历史中的旧本机目录命名与账户文件夹名不会公开。
   - 首次推送后确认 GitHub Actions 通过（Python 3.11 / 3.12 / 3.13 矩阵的首次远端运行）。
2. **若未来要转为 Public：先满足以下前置条件，再选择方案 B 或 C。**
   - 权利人选定代码许可与内容许可（可分别不同）；添加 `LICENSE` / `NOTICE` / 内容许可说明并更新 README。
   - 复核第三方引用、摘要/转述与依赖许可证，确认允许再分发。
   - 按 `reports/step-3.6.5-historical-git-hygiene-report.md` 第 5 节处理历史旧路径（推荐单提交干净导出方案 A）。
   - 评估 `reports/` 与 `governance/` 中逐篇审查分数、内部阶段记录是否适合公开。
3. **若只希望公开阅读产物（HTML）而保留源码私有：** 采用方案 C 的轻量变体——保持当前仓库私有，单独通过受控渠道分发 `dist/AI-Engineering-Knowledge-Atlas.html`（并附版权与使用条款），而不是把整个源码仓库设为 Public。

## 5. 明确不做的事

- 不自动添加 MIT / Apache-2.0 / CC BY 等任何许可证文件。
- 不将“内容 Published”解释为对外再分发授权。
- 不在历史路径与许可未决策前执行 Public 推送。
- 不创建 Release Record 或 Git Release Tag。
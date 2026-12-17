# Step 3.5.3 — Repository Initialization 报告

> **Superseded / Historical Status:** 本报告是历史审计记录，保留当时的事实、判断与验证结果；其中关于 License 未决、仓库维持 Private、公开范围或 Public 就绪度的阶段性结论，已被 Step 3.6.6 的 Split Licensing 正式决策与 Step 3.6.7 的 Public Repository Finalization 取代，不代表当前项目状态。当前授权与公开边界以 `LICENSE`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` 与 `docs/license-decision.md` 为准；本报告仅按最小方式脱敏个人路径与身份信息。

**日期：** 2026-12-15
**阶段：** Step 3.5.3
**状态：** 实施完成，等待验收后再进入 Step 3.5.4
**提交：** `cae9a19`（初始版本）、`946c11b`（换行规范）

## 1. 本阶段目标与实际结果

| 目标 | 结果 | 证据 |
|---|---|---|
| Repository 目录结构 | 完成 | 7 个 Track 目录、`registry/`、`schemas/`、`build/`、`governance/`、`templates/`、`indexes/`、`resources/`、`dist/` |
| 集中 YAML Registry | 完成 | 六类 Registry 全部建立，节点 126 条 |
| JSON Schema（全部对象类型） | 完成 | 六份 Schema，Draft 2020-12 |
| 代表性样本记录 | 完成 | 7 条资源、9 条关系、8 条资源关联、3 篇 Module 初稿 |
| README 与实施文档 | 完成 | `README.md`、`build/README.md`、`governance/` 五份规则 |
| 初始校验脚本 | 完成 | V1–V5 校验器 + `validate.py` CLI + 31 个 pytest 用例 |

未做（有意留到后续阶段）：Python 构建、Markdown 渲染、单文件 HTML、产物校验、Release Manifest、其余 115 个 Module 正文。

## 2. 数据落地情况

| 对象 | 数量 | 说明 |
|---|---:|---|
| Knowledge Node | 126 | 1 Domain + 7 Tracks + 118 Modules，`KA-N-000001`–`KA-N-000126` |
| Knowledge Resource | 7 | 4 篇论文、2 份官方文档、1 门课程；证据等级 E1/E2，质量等级含 1 个 `null` |
| Relationship | 9 | Depends-On 4、Related-To 4、Applied-In 1 |
| Resource Link | 8 | Covers 6、Explains 1、Covers(Introductory) 1；`relevance` 均为 0–1 数值 |
| Taxonomy Metadata | 1 | 版本 1.1，状态 Active |
| Taxonomy Event | 0 | 初始冻结记录在 Registry V1.0 与 CHANGELOG，事件从冻结后第一次结构变更开始 |

节点映射与文档库 `Canonical-ID-Registry-V1.0.md` 逐条比对：**126 个 ID 的唯一性、Display Code、英文名称、父级关系全部一致，差异 0 条。**

## 3. 执行的验证

### 校验 CLI

```powershell
.\.venv\Scripts\python.exe build\scripts\validate.py --mode validation
```

结果：`ERROR: 0, CRITICAL: 0, WARNING: 0, INFO: 1`，退出码 0。

`--mode production` 结果：`ERROR: 0, CRITICAL: 0, WARNING: 0, INFO: 5`，退出码 0。INFO 包含「3/118 模块有正文」「115 个模块暂无文档，将不进入发布」「3 篇初稿因状态被排除」。该结果同时说明生产构建的状态过滤逻辑成立。

### 单元测试

```powershell
.\.venv\Scripts\python.exe -m pytest build/tests -q
```

结果：**31 passed**。覆盖内容：

- 基线数量（1/7/118）、ID 连续、父级类型、根节点无父级、派生归属。
- 126 个节点逐个通过 JSON Schema 校验。
- 引用完整性：无悬空端点、无重复关系、无重复资源关联。
- 负面用例：重复 ID、未知父级、自引用父级、悬空资源、重复关系、正文中的未知节点、文档放错 Track、内容未审查却标记 Published、已审查但缺少审查日期。
- CLI：默认模式、生产模式、JSON 报告、缺失 Registry 时失败。

负面用例是本阶段的关键证据：校验器确实会报错，而不是只在干净数据上恒过。

## 4. 与已接受架构的对应关系

| 已接受决策 | 落地方式 |
|---|---|
| `parent_id` 为层级唯一权威 | `nodes.yaml` 无 `domain_id` / `track_id` 字段，V3 由父链派生 |
| 父子 / 节点关系 / 资源关联分离 | 分别由 `parent_id`、`relationships.yaml`、`resource_links.yaml` 承担；V4 校验 `Covers` 仅作 Link 类型 |
| 内容元数据在 Frontmatter | Node Registry 不含内容状态；V5 只读 Markdown Frontmatter |
| JSON Schema Draft 2020-12 | 六份 Schema，`jsonschema` 以 Draft 2020-12 校验并在加载时 `check_schema` |
| Resource 生命周期 Active/Archived/Superseded | Schema 枚举限定，未出现 Deprecated |
| Coverage Full/Partial/Introductory | Schema 枚举限定，样本中三种取值均已使用 |
| 重复即 Error | V2/V3/V4 均实现，且有负面用例 |
| ISO 8601 + UTC `Z` | 所有时间戳 `...T00:00:00Z`；日期字段 `YYYY-MM-DD` |

## 5. 实施中的判断与偏离说明

1. **未创建 `config/taxonomy.yaml`。** 架构目录骨架同时列出了 `config/taxonomy.yaml` 与 `registry/taxonomy.yaml`，会产生同一事实的两个来源。本阶段只保留 `registry/taxonomy.yaml`，并在 `README.md` 中说明。数据含义未变。
2. **`track_directories` 写入 `config/build.yaml`。** Track 物理目录按 Canonical ID 映射，避免程序内硬编码目录名，也避免改名即改代码。
3. **数量基线作为 Critical 校验。** 1/7/118 是已接受基线，程序化守护，避免后续静默增减。
4. **未创建 `LICENSE`。** 许可方式未决策，不臆造许可证。
5. **未创建 `build.py`/`render.py`/`assemble.py`/`release.py` 空文件。** 这些属于 3.5.4，先写实现在提交，避免仓库出现不可运行的占位程序。计划写在 `build/README.md`。
6. **新增 `.gitattributes`（`eol=lf`）。** 落实 `atlas.yaml` 中 `newline: lf` 约定，消除 Windows 下的 CRLF 噪音。

## 6. 遗留问题与风险

| 项目 | 状态 | 处理建议 |
|---|---|---|
| 115 个 Module 无正文 | 预期内 | 3.5.5 之后分批推进，不批量生成 |
| 3 篇初稿未审查 | 预期内 | 状态为 Draft / In Review，生产构建自动排除 |
| 内容正确性未验证 | 校验器不判断技术内容 | 依靠质量门槛与人工审查，不把「校验通过」当验收 |
| 外部链接未自动检查 | 配置关闭 | 需要时开启独立任务，避免离线构建依赖网络 |
| `taxonomy_events` 为空 | 已说明 | 首次结构变更时写入 `KA-EVT-000001` |
| `LICENSE` 缺失 | 未决策 | 分发前必须确定许可 |
| 仓库嵌套在父仓库内 | 独立 Git 仓库位于本地工作目录 | 父仓库会把该目录视为未跟踪目录；如需纳入，建议使用 submodule 而不是直接添加文件 |

## 7. 下一阶段（Step 3.5.4）建议切入顺序

1. `render.py`：Markdown → HTML，锁定 `markdown-it-py` 版本并写入 `requirements.txt`。
2. `build.py`：按 profile 过滤状态、组装导航、生成搜索索引。
3. `assemble.py`：内嵌 CSS/JS/索引，产出单文件 HTML。
4. `artifact_validator.py`：V6 校验（无外部依赖、无草稿泄漏、索引与实际内容一致）。
5. 真实离线打开测试：导航、搜索、Canonical ID 跳转、资源入口。
6. `release.py`：Manifest、SHA-256、加密压缩包。

验收标准不变：`Registry → Schema Validation → Python Build → Standalone HTML` 在少量真实样本上端到端跑通，并完成浏览器离线验证。
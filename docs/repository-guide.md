# 仓库目录指南

本文件回答三个问题：仓库里每个目录负责什么、什么数据是权威源、不同类型的修改应当落在哪里。

## 1. 顶层目录

| 路径 | 职责 | 是否权威源 |
|---|---|---|
| `config/` | Atlas 元数据、全局构建路径与校验边界、统一术语 | 版本标识与构建边界权威 |
| `registry/` | 六类核心 Registry 与标题碰撞 allowlist | 是（身份、资源、关系、关联、分类的权威） |
| `schemas/` | Registry / Manifest / Taxonomy Event 等 JSON Schema | 是（数据契约） |
| `tracks/` | 7 个 Track 的导航 README 与 `modules/` 下的 Module 正文 | README 为派生导航；正文为内容权威 |
| `topics/` | Topic 正文，按父 Module Canonical ID 分目录 | 是（Topic 内容） |
| `resources/` | 内部资源文件说明与未来内部附件目录 | 外部资源元数据不在此处 |
| `indexes/` | 横向索引与技术演进索引的设计说明 | 否（当前未生成独立索引产物） |
| `governance/` | 生命周期、质量门槛、证据、审查、发布规则、变更验证协议与决策记录（D-13 至 D-30 等） | 是（治理规则） |
| `templates/` | Module / Topic / Resource / Relationship 文档模板 | 模板 |
| `build/` | 校验器、构建 CLI、渲染与组装脚本、静态资源、测试 | 工具代码 |
| `docs/` | 面向维护者与贡献者的说明文档 | 维护文档 |
| `reports/` | 阶段审查、审计、构建验证与交接报告；`reports/verification/` 为验证台账与工作包变更记录 | 历史审计记录（不作为运行时输入）；台账是验证结果有效性的记录 |
| `AGENTS.md` | AI Agent 与自动化执行者的入口说明，指向变更验证协议与治理边界 | 入口说明（规则以 `governance/` 为准） |
| `releases/` | D-25 只追加发布归档与历史 candidate | 发布证据（不修改既有条目） |
| `dist/` | 构建输出目录；仅规范 Production HTML、其 SHA-256 与 manifest 入库 | 生成产物 |
| `.github/` | GitHub Actions CI 工作流 | CI 配置 |

## 2. 权威来源对照

| 需要修改的事实 | 修改位置 | 不要修改的位置 |
|---|---|---|
| 节点名称、英文名、别名、定义、范围、关键词、`parent_id`、状态 | `registry/nodes.yaml`（结构变更还需 Taxonomy Event） | Track README、生成的 HTML |
| Display Code | `registry/nodes.yaml` | 仅改导航或 HTML |
| Taxonomy 版本与描述 | `registry/taxonomy.yaml` | `config/atlas.yaml` 不重复存 taxonomy_version |
| 新增/调整节点结构 | `registry/taxonomy_events.yaml` + 治理决策 | 直接改派生导航 |
| 资源标题、URL、作者、证据等级 | `registry/resources.yaml` | 正文中的硬编码链接副本 |
| 资源与节点关联 | `registry/resource_links.yaml` | 仅在正文写资源名称而不建 Link |
| 节点间语义关系 | `registry/relationships.yaml` | 把关系写进 `parent_id` |
| 单篇内容正文、状态、版本、审查日期 | 对应 `tracks/.../modules/KA-N-*.md` 或 `topics/.../KA-N-*.md` 的 Frontmatter | `dist/` 下的 HTML |
| 项目版本标识与发布类型 | `config/atlas.yaml` | 各文档正文 |
| 标题碰撞例外 | `registry/title_collision_allowlist.yaml` + 新治理决策 | 自动放宽 V6 |

## 3. 内容文件布局

```text
tracks/
  00-cross-domain-foundations/
    README.md                       # Track 导航（派生视图，需与 Registry 一致）
    modules/
      KA-N-000009.md
      ...
  01-1-ai-applications-agent-systems/
    ...
topics/
  KA-N-000026/
    KA-N-000127.md                  # Topic 挂在父 Module 下
  KA-N-000030/
    KA-N-000128.md
  KA-N-000076/
    KA-N-000129.md
```

- Module 与 Topic 文件名必须等于 Canonical ID，Frontmatter 的 `canonical_id` 必须与文件名一致。
- Track 目录与 Canonical ID 的映射在 `config/build.yaml` 的 `track_directories` 中显式声明；重命名目录不改变节点身份，但必须同步配置。
- Track README 是导航视图，不是 Taxonomy 权威；修改模块状态或名称后应同步检查 Track README 的 Display Code、名称与正文状态列。

## 4. 构建与测试布局

```text
build/
  config/
    development.yaml                # development 模式内容范围
    production.yaml                 # production / validation 共用内容范围
  validators/
    common.py
    file_validator.py               # V1
    schema_validator.py             # V2
    taxonomy_validator.py           # V3
    reference_validator.py          # V4
    content_validator.py            # V5
    collision_validator.py          # 生命周期感知标题碰撞检查
    artifact_validator.py           # V6
  scripts/
    validate.py                     # V1–V6 源校验 CLI
    build.py                        # 构建编排 CLI
    render.py                       # Markdown 渲染
    mermaid.py                      # 构建期 Mermaid 流程图解析与内联 SVG 渲染
    assemble.py                     # 选择、导航、搜索索引、组装
    release.py                      # Manifest v2、provenance、SHA-256
    release_archive.py              # 只追加发布归档（D-25）
    package.py                      # 未加密 ZIP（D-23）
    release_gate.py                 # 发布资格门槛（D-21）
    check_repo_hygiene.py           # 仓库卫生与受控 HTML 检查
    check_verification_ledger.py    # 验证台账结构检查（变更验证协议）
  templates/index.html.j2           # 单页阅读器模板
  assets/css/atlas.css
  assets/js/atlas.js
  tests/                            # pytest 回归测试
```

## 5. 输出与忽略策略

| 路径 | 是否 tracked | 说明 |
|---|---|---|
| `LICENSE`、`LICENSES/Apache-2.0.txt`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` | 是 | Split Licensing 授权文件；仓库根目录 `LICENSE` 与精确文件清单共同控制授权范围 |
| `CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`、`.github/ISSUE_TEMPLATE/`、`.github/PULL_REQUEST_TEMPLATE.md` | 是 | 公共仓库贡献、行为规范、安全报告与 Issue / PR 模板 |
| `dist/AI-Engineering-Knowledge-Atlas.html` | 是 | 当前维护的 Production 阅读产物 |
| `dist/AI-Engineering-Knowledge-Atlas.html.sha256` | 是 | 受控 HTML 的校验文件 |
| `dist/manifest.json` | 是 | 与受控 HTML 同次构建生成的 Manifest v2 |
| `dist/.gitkeep` | 是 | 保持空 `dist/` 目录占位（首次构建前） |
| `dist/dev/`、`dist/validation/`、`dist/step-*` 等其他内容 | 否 | 开发/验证/历史/临时构建，被 `.gitignore` 排除 |
| `.venv/`、`__pycache__/`、`.pytest_cache/` | 否 | 本地环境与缓存 |
| `reports/` | 是 | 历史报告随仓库保存；不得写入个人绝对路径或凭证 |
| `reports/verification/verification-ledger.yaml`、`reports/verification/change-records/` | 是 | 验证台账与工作包变更记录；每个工作包结束时更新，HEAD 改变后将过期条目标记为 `Stale` |
| `AGENTS.md` | 是 | AI Agent 入口说明；修改治理规则时同步更新其中引用 |
| `releases/` | 是 | 只追加发布归档，不得修改既有条目 |

受控 HTML 的保留与重建流程见 [html-artifact-policy.md](html-artifact-policy.md)。

## 6. 常见修改入口

- **修正一篇内容：** 修改对应 Markdown 正文与 Frontmatter；若资源关联变化，先更新 `registry/resource_links.yaml`；重新运行校验、测试与 Production 构建。
- **补充资源：** 先查 `registry/resources.yaml` 避免重复，再按现有最大 ID 递增分配（当前最后一条为 `KA-R-000069`，下一可用 `KA-R-000070`）；Resource Link 同理（当前最后一条 `KA-RL-000424`）。新增记录后按 D-28 评估 `registry_version` 是否升版。
- **补充语义关系：** 仅在 `registry/relationships.yaml` 增加，检查端点、方向、重复与正文引用是否一致。
- **改进构建或校验：** 修改 `build/validators/` 或 `build/scripts/`，同时补充/更新 `build/tests/`；不得削弱既有 V1–V6 规则。
- **更新文档：** 修改 `README.md` 或 `docs/`；确保中文为主、英文术语保留、链接有效。
- **任何修改：** 按 `governance/repository-change-verification-protocol.md` 的触发矩阵确定检查范围，执行对应级别的验证并更新 `reports/verification/verification-ledger.yaml`。
- **发布归档：** 仅在明确授权后按 `releases/README.md` 与 `governance/release-policy.md` 执行；不得将普通内容发布等同于正式 Release。

## 7. 仓库卫生约定

- 所有文本文件使用 UTF-8 与 LF 换行（`.gitattributes` 已配置），发布归档目录不做换行转换。
- 不在 tracked 文件中记录个人绝对路径（如用户目录或本机项目路径）、个人邮箱、账户名、带凭证或私网地址的 Git Remote、访问令牌、私钥或 `.env` 内容。
- 不提交 `.venv/`、`__pycache__/`、测试缓存、临时构建目录、压缩包或浏览器截图缓存。
- `build/scripts/check_repo_hygiene.py` 提供自动检查（含 Windows / POSIX 用户路径、个人邮箱、凭证与私网 Remote、常见密钥形态），支持 `--include-untracked`；CI 会运行该脚本。
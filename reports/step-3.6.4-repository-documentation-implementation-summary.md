# Step 3.6.4 — Repository Documentation and Implementation Summary

> **Superseded / Historical Status:** 本报告是历史审计记录，保留当时的事实、判断与验证结果；其中关于 License 未决、仓库维持 Private、公开范围或 Public 就绪度的阶段性结论，已被 Step 3.6.6 的 Split Licensing 正式决策与 Step 3.6.7 的 Public Repository Finalization 取代，不代表当前项目状态。当前授权与公开边界以 `LICENSE`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md`、`THIRD-PARTY-NOTICES.md` 与 `docs/license-decision.md` 为准；本报告仅按最小方式脱敏个人路径与身份信息。

- **日期：** 2026-12-17
- **范围：** 按 Step 3.6.4 要求补齐仓库文档、落实 Standalone HTML 仓库政策、建立可复现构建与 GitHub 就绪基础，不重复内容审查、不改写已发布正文与 Taxonomy。
- **提交范围：** `d53a043`、`67726a2`、`2b92e60`、`c9af403`（本报告提交紧随其后）。

## 1. 文档产物

| 文件 | 状态 | 主要内容 |
|---|---|---|
| `README.md` | 重写 | 项目定位、当前 121/121 状态（129 节点 / 1.19.0 / 69 资源 / 424 Links / 26 关系）、快速开始命令、Standalone HTML 政策入口、9 份 docs 导航、仓库结构、权威来源约定、验证与 CI、贡献原则、License 未决说明 |
| `docs/architecture-overview.md` | 新增 | 设计原则、数据层、129 节点层级、构建管线、三模式内容范围与输出、V1–V6 校验分层、Standalone 阅读器结构、治理边界 |
| `docs/repository-guide.md` | 新增 | 顶层目录职责、权威来源对照表（改什么去哪里）、Track/Module/Topic 文件布局、构建/测试布局、`dist/` 跟踪与忽略策略、常见修改入口、仓库卫生约定 |
| `docs/taxonomy-and-canonical-id.md` | 新增 | 节点基线与 7 Track/3 Topic 明细、Canonical ID 规则、Display Code、父子导航、三类关系区分、资源与证据字段、D-13/14/19 可见性、D-29/D-30 标题碰撞、修改约束清单 |
| `docs/content-lifecycle-and-review.md` | 新增 | 内容状态表、生命周期转换、六维 100 分门槛与最低单维要求、独立 AI 辅助审查与最多三轮整改循环、证据/资源规则、审查记录位置、已发布内容维护 |
| `docs/setup-and-build.md` | 新增 | Python 3.11+ 环境、虚拟环境与 `requirements.txt` 安装、三模式 validate、pytest、development/production 构建、固定日期复现、离线浏览器验证步骤、卫生检查、clean clone 步骤、常见问题 |
| `docs/html-artifact-policy.md` | 新增 | 权威源与派生产物角色、`.gitignore` 白名单、`.gitattributes` 字节保护、当前受控 HTML 基线（大小/哈希/manifest）、从旧 canonical 迁移的备份与验证顺序、重建与替换步骤、何时必须重建、校验回归、明确不做的事项 |
| `docs/maintenance-and-contribution.md` | 新增 | 治理边界（不可违反清单）、分支与 Conventional Commits 约定、四类常见维护流程（内容修订、资源/引用、构建/校验、文档）、提交前验证清单、问题升级/Handoff、维护节奏 |
| `docs/license-decision.md` | 新增 | License 尚未决定、不臆造许可证的原因、Public 仓库暴露全部 Markdown/YAML/治理与审查记录的风险、Private 建议、决策后动作、与发布政策的关系 |
| `build/README.md` | 更新 | 标题更新为 Step 3.6.4；目录补充 `check_repo_hygiene.py`；测试数量不再写死旧值；HTML 大小与 121 篇基线更新；示例日期与命令同步；增加受控 HTML 政策指引 |
| `indexes/04-cross-domain-knowledge-index/README.md` | 更新 | 如实说明当前没有独立生成的跨领域索引产物 |
| `governance/registry-version-semantics.md` | 更新 | 顶部当前值更新为 1.19.0 / 121 篇，保留历史章节 |

文档以中文为主，保留标准英文技术术语（Canonical ID、Display Code、Standalone HTML、V1–V6、Manifest、CI 等）。

## 2. 仓库政策实现

### 2.1 `.gitignore` 白名单

```gitignore
dist/*
!dist/.gitkeep
!dist/AI-Engineering-Knowledge-Atlas.html
!dist/AI-Engineering-Knowledge-Atlas.html.sha256
!dist/manifest.json
```

- 仅规范 Production HTML 三件套入库；dev/validation/固定日期复现/历史 `step-*`/证据/报告/ZIP/cache 继续忽略。
- 工作树中的 `dist/step-3.6.3-production/` 原始证据目录未被删除或覆盖。

### 2.2 `.gitattributes` 字节保护

新增：

```gitattributes
dist/AI-Engineering-Knowledge-Atlas.html -text -diff
dist/AI-Engineering-Knowledge-Atlas.html.sha256 text eol=lf
dist/manifest.json text eol=lf
```

防止跨平台 checkout 改写 HTML 换行导致哈希失效；`sha256` 文件已规范为 LF 后提交。

### 2.3 规范 HTML 迁移

1. 校验 `dist/step-3.6.3-production/` HTML 哈希 = `1506e197...bbde8` 且与 manifest 一致；
2. 将旧的 2026-12-16 pilot 规模 canonical（349,251 bytes，哈希 `160d7b04...b33c`）三件套备份至被忽略的 `dist/_archive/pre-3.6.4-canonical/`；
3. 二进制复制 Step 3.6.3 的 HTML、`.sha256`、`manifest.json` 到 `dist/` 规范路径；
4. 复核新 canonical 大小 2,884,339 bytes 与 SHA-256 一致后纳入 Git。

### 2.4 自动化与回归

| 文件 | 作用 |
|---|---|
| `build/scripts/check_repo_hygiene.py` | 仅用标准库：扫描 Git 跟踪（或 `--include-untracked` 的未忽略文件）中的 Windows 盘符绝对路径、POSIX 用户目录路径、常见凭证形态（GitHub token / API key / AWS key / 私钥块 / 字面量密码赋值）、超过 1.5 MB 的非豁免文件；检查 `dist/` 仅跟踪白名单、三件套存在、SHA-256 与 manifest 一致且 manifest 覆盖 121/128/0；`--json` 可输出机器可读报告 |
| `build/tests/test_repository_finalization.py` | 11 个回归测试：规范 HTML 存在与哈希、结构（121 articles / search index / 无远程资源 / manifest 字段）、`.gitignore` 白名单与 `git check-ignore` 行为、`.gitattributes` 保护、`git ls-files dist` 白名单、必需文档存在且非空、文档相对链接可解析、CI 工作流覆盖门槛、未创建 LICENSE、卫生脚本通过 |
| `.github/workflows/ci.yml` | `push`/`pull_request`/`workflow_dispatch`；Python 3.11/3.12/3.13 矩阵；安装锁定依赖；运行卫生检查、三模式 validate、全量 pytest、固定日期 Production 构建、与规范 `.sha256`/manifest 比较、自包含静态检查；`contents: read` 最小权限与 concurrency 取消旧运行 |

### 2.5 其他最小修复

- `build/validators/content_validator.py`：仅在 `covered < total_modules` 时追加 “(remaining modules intentionally deferred)”；118/118 时输出 “(all modules covered)”。未改动任何校验规则或失败等级。
- 历史报告中本机绝对路径脱敏（7 个文件），未修改任何历史结论或数据；详见 `reports/step-3.6.4-atlas-wide-integration-audit.md` 第 8 节。

## 3. 依赖与可复现环境结论

- `requirements.txt` 维持精确锁定：PyYAML 6.0.2、jsonschema 4.23.0、pytest 8.3.4、markdown-it-py 3.0.0、Jinja2 3.1.4；**未引入任何新依赖**（卫生脚本只用 Python 标准库）。
- Python 版本要求保持 3.11+；本地验证环境 3.13.16，CI 覆盖 3.11/3.12/3.13。
- CLI 可用：`validate.py --mode development|validation|production`、`build.py --mode ... --build-date ... --out ...`、`pytest`、`check_repo_hygiene.py`。
- 固定日期 `--build-date 2026-12-17T00:00:00Z` 在本地与 clean clone 均重建出与 canonical 字节一致的 HTML（同一 SHA-256）。
- 环境假设：构建与校验完全离线；不访问外部 URL、CDN、字体或仓库外文档；`--build-date` 未提供时依次使用 `SOURCE_DATE_EPOCH` 与当前 UTC 时间。

## 4. 明确未做的事项

- 未修改 Taxonomy Baseline、Canonical ID、Display Code、已发布正文、生命周期/质量门槛、V1–V6 规则或 D-13 至 D-30 语义。
- 未创建 License 文件或 Release Record / Git Tag。
- 未启用加密，未创建新 ZIP，未推送 GitHub。
- 未重复 Step 3.6.3 的逐篇内容审查；未改动 `reports/step-3.6.3-review/` 的 111 份个体记录、19 份批次记录及发布报告。
- 未重写 Git 历史；若未来公开仓库，历史提交中仍可能保留旧路径文本（见 GitHub 就绪评估）。
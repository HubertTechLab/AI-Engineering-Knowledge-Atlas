# Step 3.6.4 — HTML Artifact Retention and Rebuild Policy Report

- **日期：** 2026-12-17
- **政策文件：** `docs/html-artifact-policy.md`（本报告记录实施与验证结果）
- **结论：** Step 3.6.3 Production HTML 已作为受控一等阅读产物纳入仓库跟踪；Markdown/YAML 仍是唯一权威源；`.gitignore` 仅白名单放行规范 HTML 三件套；clean clone 可按固定日期独立重建出字节一致的 HTML；原始 Step 3.6.3 证据目录未被删除或覆盖。

## 1. 政策要点

| 项目 | 决策 |
|---|---|
| 权威源 | `registry/`、`tracks/`、`topics/`、`config/`、`build/`（模板/资产）；HTML 永远由源生成，不手工编辑 |
| 受控阅读产物 | `dist/AI-Engineering-Knowledge-Atlas.html` |
| 同次生成校验文件 | `dist/AI-Engineering-Knowledge-Atlas.html.sha256`、`dist/manifest.json` |
| 跟踪范围 | `.gitignore` 使用 `dist/*` 默认忽略，显式放行 `.gitkeep`、HTML、`.sha256`、`manifest.json` |
| 字节保护 | `.gitattributes`：HTML 为 `-text -diff`；`.sha256` 与 `manifest.json` 为 `text eol=lf` |
| 不入库内容 | dev/validation 输出、`dist/_repro`、`dist/step-*` 历史构建、`dist/evidence`、`dist/reports`、`dist/_archive` 备份、旧 ZIP、缓存、`.venv` |
| 更新顺序 | 先在独立临时路径构建并验证 → 复核哈希/离线功能 → 再以字节复制替换 `dist/` 规范产物 |
| 不删除 | `dist/step-3.6.3-production/` 原证据保留在本地；受控 HTML 不删除 |

## 2. 迁移实施记录

迁移采用“先验证、先备份、后替换”：

1. **验证源产物：** `dist/step-3.6.3-production/AI-Engineering-Knowledge-Atlas.html`
   - 大小：2,884,339 bytes
   - SHA-256：`1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`
   - 与同目录 `manifest.json` 的 `artifact.sha256`（及 `.sha256` 文件）一致；manifest `artifact.bytes` = 2,884,339；`git_dirty: false`；`provenance.git_commit` = `c7c93e12a738aeaaa1888bb5325f241414a09564`。
2. **备份旧 canonical：** `dist/` 根目录原有 2026-12-16 pilot 规模产物：
   - 大小：349,251 bytes；SHA-256：`160d7b04d4a9bef3580c5ef2221491b5fecfcce428a1fa3a0a16521ba121b33c`；
   - 旧 HTML、`.sha256`、`manifest.json` 已复制备份到被忽略的 `dist/_archive/pre-3.6.4-canonical/`。
3. **替换并复核：** 以字节级复制将 Step 3.6.3 三件套放入 `dist/` 规范路径；复核 HTML 哈希仍为 `1506e197...bbde8`、大小 2,884,339 bytes，与 `.sha256` 与 `manifest.json` 一致；`manifest.json` 规范为 LF。
4. **纳入跟踪：** 在 `chore(repo): track canonical standalone HTML reading artifact`（`2b92e60`）中提交；clean clone 的 `git ls-files dist` 恰为 `.gitkeep`、HTML、`.sha256`、`manifest.json` 四个文件。

`dist/step-3.6.3-production/` 仍完整存在于本地，未修改、未删除。

## 3. 当前受控产物内容

| 指标 | 值 |
|---|---|
| 文章 `<article>` | 121，全部 `data-content-status="Published"`（118 Module + 3 Topic） |
| 搜索索引条目 | 128（content 121 + taxonomy 7；Module 118 + Topic 3 + Track 7） |
| 内部锚点 | 4,157 个 `href="#..."`，157 个唯一锚点，缺失目标 0 |
| 外部资源 | 外部 script/link 0；CSS 远程 `url()` 0；仅文档自身 1 个网络请求（浏览器实测） |
| 文档属性 | `<!DOCTYPE html>`、`lang="zh-CN"`、charset、搜索输入框存在 |
| Manifest | `manifest_version 2.0`；`mode production`；`build_id production-0.1.0-20261217T000000Z`；`published_documents 121`；`unpublished_modules 0`；`source_v1_v5 passed`；`artifact_v6 passed` |
| 构建工具版本 | Python 3.13.16、PyYAML 6.0.2、jsonschema 4.23.0、markdown-it-py 3.0.0、Jinja2 3.1.4 |

注：`manifest.json` 的 provenance 指向生成该 HTML 的 Step 3.6.3 提交 `c7c93e1`，不是当前 HEAD；这属于正常构建溯源，不应手动改写。后续若内容或模板变更，需按政策重建并生成新的 manifest 与哈希。

## 4. 重建与复现验证

### 4.1 本地重建（最终工作区）

```powershell
python build/scripts/build.py --mode production `
  --build-date 2026-12-17T00:00:00Z `
  --out dist/_repro/step-3.6.4/AI-Engineering-Knowledge-Atlas.html
```

- Build `PASSED`；`coverage: 7 tracks, 118/118 modules with content, 128 search entries`；Source V1–V5 `0 ERROR / 0 CRITICAL / 0 WARNING / 1 INFO`；Artifact V6 `0 ERROR / 0 CRITICAL / 0 WARNING / 1 INFO`。
- 重建 HTML SHA-256：`1506e1976764c74c3064f01b7b95fb8a00f1fab3c7f67322ac0fdbac839bbde8`，与 canonical 一致。

### 4.2 Clean clone 重建

在临时 clean clone（HEAD `c9af403`）安装 `requirements.txt` 后，以同一命令输出到 `dist/_clean-repro/AI-Engineering-Knowledge-Atlas.html`：

- canonical SHA-256：`1506e197...bbde8`；rebuilt SHA-256：`1506e197...bbde8`；`match=True`。
- 该 clone 的 `git status --short` 为空（构建目录被忽略），说明 clean clone 可自行复现而不污染工作树。

### 4.3 CI 复现

`.github/workflows/ci.yml` 在 Python 3.11/3.12/3.13 上运行校验与测试，并在 3.13 上以 `--build-date 2026-12-17T00:00:00Z` 重建 HTML，自动比较规范 `.sha256`、重建文件与 manifest 的 `artifact.sha256`，同时检查 121 个 `<article>`、搜索索引与无远程 script/link。

## 5. 保留与卫生自动化

- `build/scripts/check_repo_hygiene.py` 校验：canonical 三件套存在且被跟踪、`dist/` 无白名单外跟踪文件、HTML 哈希与 `.sha256` 及 manifest 一致、manifest 覆盖数 121/128/0/`production`/`artifact_v6 passed`。
- `build/tests/test_repository_finalization.py` 锁定：HTML 存在与预期哈希、结构、`.gitignore` 白名单与 `git check-ignore` 行为、`.gitattributes` 保护、`git ls-files dist` 白名单、CI 包含固定日期比较。
- 当前 `dist/` 被忽略的本地目录包括 `_archive`、`_repro`、`candidate-v0.1.0-20261216`、`dev`、`evidence`、`reports`、`step-3.6.3-production`、`validation`、`v0.1.0-20261216` 与旧 ZIP，均不会被误提交。

## 6. 何时重建

任何影响输出的变更（`tracks/`、`topics/`、`registry/`、`config/`、`build/templates/`、`build/assets/`、内容状态）后必须按政策重建并替换规范三件套。仅修改 `README.md`、`docs/`、`reports/`、测试或 CI 且不影响构建输出时，无需重建；但需运行卫生检查确认 canonical HTML 未被意外改动。

## 7. 边界声明

- 内部 `Published` 与 HTML 入库不等于正式 Release 或对外分发授权；未创建 Release Record / Git Tag，未加密，未推送 GitHub。
- 未删除现有 Standalone HTML；原 Step 3.6.3 证据目录与旧 canonical 备份均保留在本地被忽略目录中。
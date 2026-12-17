# Standalone HTML 阅读产物保留与重建政策

本政策解决一个具体问题：Step 3.6.3 生成的 Production HTML 位于被 Git 忽略的 `dist/` 下，如果不显式管理，clean clone 与未来的 GitHub 仓库会静默缺失这份阅读产物。政策目标是在保持 Markdown/YAML 为唯一权威源的同时，把 Standalone HTML 作为受维护的一等交付物纳入版本控制，并确保它可被独立复现。

## 1. 权威源与派生产物

| 角色 | 路径 | 是否权威 | 说明 |
|---|---|---|---|
| 权威源 | `registry/` + `tracks/` + `topics/` + `config/` | 是 | 所有内容、身份、关系、状态只在这里修改 |
| 规范阅读产物 | `dist/AI-Engineering-Knowledge-Atlas.html` | 否（派生但受控） | 单文件、离线可用的 Production HTML；只由构建生成，不手工编辑 |
| 校验文件 | `dist/AI-Engineering-Knowledge-Atlas.html.sha256` | 否（与产物同次生成） | 记录 HTML 的 SHA-256，供完整性与复现检查 |
| 构建清单 | `dist/manifest.json` | 否（与产物同次生成） | Manifest v2：版本、内容覆盖、provenance、构建工具、校验结果与产物哈希 |
| 历史/临时构建 | `dist/dev/`、`dist/validation/`、`dist/step-*/`、`dist/_repro/`、`dist/evidence/`、`dist/reports/` 等 | 否 | 保留在本地供审计，被 `.gitignore` 忽略，不入库 |
| 旧的 pilot 规模产物与 ZIP | `dist/AI-Engineering-Knowledge-Atlas-v0.1.0-preview.zip` 等 | 否 | 已被当前 121 篇内容的 HTML 取代，不入库；本地归档不作为交付物 |

**原则：** 任何内容或配置变更先改源 → 校验 → 用固定日期构建到临时路径 → 与现有规范 HTML 比较并完成离线验证 → 再将验证过的三件套复制到 `dist/` 规范路径并提交。禁止直接编辑 HTML，禁止用未经验证的构建覆盖规范产物。

## 2. `.gitignore` 白名单

`.gitignore` 对 `dist/` 采用“默认忽略、显式放行”：

```gitignore
dist/*
!dist/.gitkeep
!dist/AI-Engineering-Knowledge-Atlas.html
!dist/AI-Engineering-Knowledge-Atlas.html.sha256
!dist/manifest.json
```

这样：

- 只有规范 Production HTML、其 SHA-256 与 `manifest.json` 会被跟踪；
- development / validation 产物、固定日期复现目录、历史 `step-*` 构建、证据/报告目录、ZIP、临时文件均不会入库；
- `.gitattributes` 将规范 HTML 标记为 `-text`（禁止换行转换与 diff 文本化），防止跨平台 checkout 改变字节与哈希；`manifest.json` 与 `.sha256` 保持 LF。

## 3. 当前受控产物基线

当前入库的规范产物来自 Step 3.6.11 字符画流程图转 Mermaid 的 Production 构建（固定构建日期 `2026-12-17T00:00:00Z`，来源提交与干净状态见 `dist/manifest.json` 的 `provenance`：`git_dirty: false`）：

| 项目 | 值 |
|---|---|
| 文件 | `dist/AI-Engineering-Knowledge-Atlas.html` |
| 大小 | 3,127,846 bytes |
| SHA-256 | `b9d62c0664992b65823c527e936f8e021ea56c9f45356c9ba0f8beaab9630334` |
| Manifest | `manifest_version 2.0`；`mode production`；`build_id production-0.1.0-20261217T000000Z`；`published_documents 121`（118 Module + 3 Topic）；`unpublished_modules 0`；`search_entries 128`；`source_v1_v5 passed`；`artifact_v6 passed`；`content_versions` 为 `1.0.0: 18`、`1.0.1: 103` |
| 内容 | 121 个 `<article>` 全部 `data-content-status="Published"`；7 Track + 118 Module + 3 Topic 搜索条目；41 幅 Mermaid 静态内联 SVG（含 23 个由字符画转换的流程图），原始 Mermaid 代码块 0 |

原始构建证据仍保留在本地 `dist/step-3.6.3-production/`（被忽略），副本与哈希记录见 `reports/step-3.6.3-production-build.json` 及 `reports/step-3.6.3-final-handoff-report.md`。

### 3.1 从旧 canonical 迁移时的处理

迁移前 `dist/` 根目录存在 2026-12-16 的 pilot 规模旧产物（349,251 bytes，SHA-256 `160d7b04d4a9bef3580c5ef2221491b5fecfcce428a1fa3a0a16521ba121b33c`，仅覆盖早期样本）。处理顺序：

1. 记录旧产物哈希；
2. 将旧 `AI-Engineering-Knowledge-Atlas.html`、`.sha256`、`manifest.json` 移到被忽略的 `dist/_archive/pre-3.6.4-canonical/` 作为备份（不删除历史证据）；
3. 先校验 `dist/step-3.6.3-production/` 中 HTML 的 SHA-256 与 manifest 一致；
4. 使用字节级复制（`Copy-Item` / 二进制复制，不做换行转换）将 Step 3.6.3 的 HTML、`.sha256`、`manifest.json` 放入 `dist/` 规范路径；
5. 复核复制后的哈希与 manifest 中 `artifact.sha256` 一致，再纳入 Git 跟踪。

`dist/step-3.6.3-production/` 目录保持原样，不被删除或覆盖。

## 4. 重建步骤

在任意 clean clone 中：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build\scripts\validate.py --mode production
.\.venv\Scripts\python.exe build\scripts\build.py --mode production `
    --build-date 2026-12-17T00:00:00Z `
    --out dist\_verify\AI-Engineering-Knowledge-Atlas.html
Get-FileHash dist\_verify\AI-Engineering-Knowledge-Atlas.html -Algorithm SHA256
```

若源数据、配置与固定日期均未变，生成 HTML 的 SHA-256 应与 `dist/AI-Engineering-Knowledge-Atlas.html.sha256` 一致。确认后：

```powershell
Copy-Item dist\_verify\AI-Engineering-Knowledge-Atlas.html dist\AI-Engineering-Knowledge-Atlas.html
Copy-Item dist\_verify\AI-Engineering-Knowledge-Atlas.html.sha256 dist\AI-Engineering-Knowledge-Atlas.html.sha256
Copy-Item dist\_verify\manifest.json dist\manifest.json
```

`manifest.json` 中的 `provenance.git_commit` 反映构建时的 HEAD，重建后随仓库当前提交变化；只要生成 HTML 的哈希一致，即说明内容与模板可复现。不要手动修改 `manifest.json` 或 `.sha256` 来“匹配”。

## 5. 何时必须重建并更新规范 HTML

- 任何 `tracks/`、`topics/`、`registry/`、`config/`、`build/templates/` 或 `build/assets/` 的变更会影响输出时；
- 内容状态变化（例如某篇从 `Accepted` 变为 `Published`）；
- 修复模板、CSS、JS、搜索索引或内部链接缺陷后；
- 发布政策要求新的构建日期或元数据时。

只改文档（`README.md`、`docs/`、`reports/`）或仅改测试/CI 且不影响构建输出时，不需要重建 HTML；但仍需运行卫生检查与 `check_repo_hygiene.py` 确认受控 HTML 未被意外改动。

## 6. 校验与防止回归

- **V6 构建时校验：** 单文件自包含、搜索索引结构、内部锚点与全局 `id` 唯一性、逐文章 TOC 目标归属、无未渲染 Markdown 表格段落、无未渲染 Mermaid 代码块（且每幅 Mermaid 图含渲染 SVG）、非发布内容泄漏、Manifest 与 SHA-256。
- **仓库卫生脚本：** `build/scripts/check_repo_hygiene.py` 检查受控 HTML 存在、其 SHA-256 与 `.sha256` 文件及 `manifest.json` 一致、`dist/` 下没有除白名单外的文件被 Git 跟踪。
- **测试：** `build/tests/test_repository_finalization.py` 验证受控 HTML 存在与哈希一致、`.gitignore` 白名单、CI 工作流与文档链接等；`build/tests/test_content.py` 验证已发布正文不存在残留字符画/制表符流程图代码块。
- **Clean clone：** 按 [setup-and-build.md](setup-and-build.md) 第 7 节执行，确认无需网络或仓库外文件即可复现同一 HTML。

## 7. 明确不做的内容

- 不把 HTML 作为权威源，不手工改 HTML，不从 HTML 反推 Markdown；
- 不提交 dev/validation 输出、旧 ZIP、压缩包密码、临时构建目录或缓存；
- 不删除 `dist/step-3.6.3-production/` 原始证据；
- 不在本阶段创建正式 Release Record、Git Tag、加密归档或推送 GitHub；
- 不把受控 HTML 的入库等同于对外发布；仓库公开可见性与分发仍由发布政策控制，HTML 中项目原创内容按 [license-decision.md](license-decision.md) 适用 All Rights Reserved，可识别的工程代码仅在对应源文件列入 `CODE-LICENSE-MAP.md` 时适用 Apache-2.0，第三方材料遵循原始许可。
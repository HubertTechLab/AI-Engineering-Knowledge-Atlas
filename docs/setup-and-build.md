# 本地环境、构建与验证

本文说明如何从 clean clone 安装依赖、校验源数据、运行测试并生成 Standalone HTML。所有步骤只需要 Python 与仓库内文件，不依赖外部服务或仓库外文档。

## 1. 环境要求

- **Python：** 3.11 或更高版本；当前验证环境为 Python 3.13.16，CI 覆盖 3.11 / 3.12 / 3.13。
- **操作系统：** Windows、Linux、macOS 均可运行核心构建与校验；CI 在 `ubuntu-latest` 上运行。
- **编码与换行：** 源文件为 UTF-8、LF；PowerShell 中建议设置 `$env:PYTHONIOENCODING='utf-8'`。
- **无需网络：** 安装依赖后，校验、测试与构建均在本地完成；不请求外部 URL、CDN 或字体。
- **固定日期：** 可复现构建通过 `--build-date 2026-12-17T00:00:00Z`（或支持 `SOURCE_DATE_EPOCH`）固定构建时间。

## 2. 创建虚拟环境与安装依赖

Windows PowerShell：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Linux / macOS：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

`requirements.txt` 精确锁定直接依赖：

| 依赖 | 版本 | 用途 |
|---|---|---|
| PyYAML | 6.0.2 | 读取 Registry 与 Frontmatter YAML |
| jsonschema | 4.23.0 | V2 / Manifest 的 JSON Schema 校验 |
| pytest | 8.3.4 | 测试运行 |
| markdown-it-py | 3.0.0 | Markdown 渲染 |
| Jinja2 | 3.1.4 | 单页 HTML 模板组装 |

未引入其它运行时依赖。安装后可用 `pip freeze` 查看间接依赖；构建脚本使用 Python 标准库与上述包。

## 3. 校验源数据（V1–V6）

`validate.py` 运行 V1–V6 源校验与发布边界检查，支持三种模式：

```powershell
.\.venv\Scripts\python.exe build\scripts\validate.py --mode development
.\.venv\Scripts\python.exe build\scripts\validate.py --mode validation
.\.venv\Scripts\python.exe build\scripts\validate.py --mode production
```

- 退出码 `0` 表示无 ERROR / CRITICAL；`1` 表示校验失败；`2` 表示加载器异常。
- 可加 `--quiet` 只输出摘要，或 `--json <path>` 写出机器可读报告。
- `--repo <path>` 可指定其它仓库副本（clean clone 测试中使用）。
- `development` 展示本地预览范围；`validation` 与 `production` 使用相同的内容范围与发布边界。
- 当前基线预期摘要：`ERROR: 0, CRITICAL: 0, WARNING: 0, INFO: 1`。

## 4. 运行测试

```powershell
.\.venv\Scripts\python.exe -m pytest build/tests -q
```

测试覆盖：

- V1–V6 校验器的正反用例与边界条件；
- Registry / 数据契约与资源外键；
- 内容生命周期与发布状态一致性；
- 发布构建（development / validation / production）的边界与产物校验；
- 生命周期感知的标题碰撞 allowlist（D-29 / D-30）；
- 固定日期可复现性与 Manifest / SHA-256；
- 仓库文档、受控 HTML 与卫生规则回归。

在无 Draft 的全发布状态下，少数依赖“存在 Draft”条件的测试会按设计跳过；这是测试动态适配当前状态的预期结果，不是失败。

## 5. 生成 Standalone HTML

### 5.1 临时/预览构建

```powershell
# development（仅本地预览，不可分发）
.\.venv\Scripts\python.exe build\scripts\build.py --mode development `
    --build-date 2026-12-17T00:00:00Z `
    --out dist\dev\AI-Engineering-Knowledge-Atlas.dev.html

# production（受控阅读产物；先输出到临时路径验证）
.\.venv\Scripts\python.exe build\scripts\build.py --mode production `
    --build-date 2026-12-17T00:00:00Z `
    --out dist\step-3.6.4-rebuild\AI-Engineering-Knowledge-Atlas.html
```

也可以不传 `--out`，使用默认路径：development 为 `dist/dev/AI-Engineering-Knowledge-Atlas.dev.html`，validation 为 `dist/validation/AI-Engineering-Knowledge-Atlas.validation.html`，production 为 `dist/AI-Engineering-Knowledge-Atlas.html`。

每次成功构建会在输出 HTML 同目录生成：

- `AI-Engineering-Knowledge-Atlas.html`（或 `--out` 指定的文件名）
- `manifest.json`（Manifest v2，包含版本、内容覆盖、provenance、校验结果与产物 SHA-256）
- `<html 文件名>.sha256`（SHA-256 校验文件）

### 5.2 固定日期可复现

```powershell
# 同一固定日期连续构建到两个独立目录，比较哈希
.\.venv\Scripts\python.exe build\scripts\build.py --mode production `
    --build-date 2026-12-17T00:00:00Z --out dist\_repro\a\AI-Engineering-Knowledge-Atlas.html
.\.venv\Scripts\python.exe build\scripts\build.py --mode production `
    --build-date 2026-12-17T00:00:00Z --out dist\_repro\b\AI-Engineering-Knowledge-Atlas.html
Get-FileHash dist\_repro\a\AI-Engineering-Knowledge-Atlas.html,dist\_repro\b\AI-Engineering-Knowledge-Atlas.html
```

两次 SHA-256 必须一致。若不传 `--build-date`，构建时间取 `SOURCE_DATE_EPOCH`（若设置）或当前 UTC 时间，因此不使用固定时间时产物不可作字节级比较。

### 5.3 离线验证

生成后在浏览器中直接打开 HTML（`file://` 即可）：

1. 断网或飞行模式下打开页面；
2. 确认样式与脚本正常（无 CDN / 字体 / 外部请求）；
3. 在搜索框检索模块标题或正文关键词，确认结果可点击跳转；
4. 点击 Track / Module / Topic 导航与正文中的 Canonical ID 交叉引用，确认锚点存在；
5. 查看浏览器开发者工具 Console 与 Network，确认无错误消息、仅文档自身请求；
6. 核对页面中的文章数与搜索条目数：当前为 121 篇正文、128 条搜索条目（7 Track + 118 Module + 3 Topic）。

静态检查可由 V6 与 `reports/step-3.6.4-final-test-build-report.md` 中的检查脚本结果佐证；浏览器实测记录保存在 `reports/step-3.6.4-final-test-build-report.md`。

## 6. 仓库卫生检查

```powershell
.\.venv\Scripts\python.exe build\scripts\check_repo_hygiene.py
```

检查当前 Git 跟踪的文本文件是否包含个人绝对路径或常见凭证模式、受控 Production HTML 及其 SHA-256 是否一致、`dist/` 是否只跟踪允许的规范产物等。CI 在测试与构建前运行此检查。

## 7. Clean Clone 验证步骤

```bash
git clone <repository-url> atlas-clean
cd atlas-clean
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build/scripts/validate.py --mode development
.venv/bin/python build/scripts/validate.py --mode validation
.venv/bin/python build/scripts/validate.py --mode production
.venv/bin/python -m pytest build/tests -q
.venv/bin/python build/scripts/build.py --mode production \
  --build-date 2026-12-17T00:00:00Z \
  --out dist/_clean-repro/AI-Engineering-Knowledge-Atlas.html
```

将生成的 HTML 与仓库内 `dist/AI-Engineering-Knowledge-Atlas.html` 的 SHA-256 对比，应完全一致；受控 HTML 与其 `.sha256` 文件一致。

## 8. 常见问题

- **`UnicodeEncodeError` 或中文乱码：** 在 PowerShell 设置 `$env:PYTHONIOENCODING='utf-8'`，并使用 `-Encoding utf8` 查看文件。
- **构建报 ERROR：** 查看 `validate.py` 输出定位具体层（V1–V6）；不要用跳过校验的方式绕过。
- **固定日期哈希不一致：** 确认两次都传入完全相同的 `--build-date`，且没有未提交的内容/配置变更。
- **`dist/` 出现额外文件：** 检查是否误将临时构建产物 `git add -f`；只有受控 HTML、其 `.sha256` 与 `manifest.json` 应被跟踪。
- **clean clone 中找不到受控 HTML：** 先确认分支包含该文件（`git ls-files dist`）；若缺失，按 [html-artifact-policy.md](html-artifact-policy.md) 重新构建、验证后补交。
# Step 3.5.6 — Production Readiness Review

**Status:** Assessment Submitted — Awaiting Approval（未实施任何发布架构）
**Date:** 2026-12-15
**Baseline:** Step 3.5.5 Accepted（Phase B + Final Governance Remediation）
**Current Atlas Version:** 0.1.0（未改）
**Current Production Artifact:** 349 251 B / `16fe1849db487999bab69684a304d57be2888811d328a6ac95348a74b8953c78`

> 本报告只做评估与提案。未生成 Release Record、未生成加密包、未改任何版本号、未改 D-13 / D-14 / D-17 / D-19、未改十篇正文、未改 Taxonomy Baseline、未实施任何难以回退的变更。
> 证据标注：**［实测］**＝本轮在仓库/产物上直接测得；**［来源］**＝官方或可核实文档；**［建议］**＝本报告推荐；**［假设］**＝未经核实的推断，需用户确认。

---

## 0. 结论摘要

**总体结论：Conditional Go —— 仅限“Pilot Preview（10 篇预览版）”范围；对“完整 Atlas 1.0 正式发布”为 No-Go。**

三条决定性事实：

1. 内容覆盖仅 **10 / 121** 个可发布单元（7/118 Module + 3 Topic，约 8.3%），其余 111 个 Module 只有分类元数据。以“完整知识地图”名义发布会在用户预期上失配，这不是打包问题能弥补的。
2. 分发与保护链路尚不存在：无打包规范、无归档机制、无加密实现（D-16 仍 deferred）、无面向终端用户的使用说明。Phase A 的 Production 产物被覆盖事故已经证明“无归档＝无发布证据”。
3. 技术底子本身是达标的：单文件 349 KB、零外部依赖、构建确定可复现（本轮重跑同 `--build-date` 得到完全相同 SHA-256）、三模式 V1–V6 全绿、177 项测试通过。

因此建议路径是：**先按“预览版”发布（带明确覆盖声明），同时落地 D-20～D-27 的发布治理与归档机制；等内容覆盖率与加密决策明确后再谈 Atlas 1.0。**

---

## 1. Production Readiness Assessment（生产就绪评估）

### 1.1 交付链路现状

| 环节 | 现状 | 判定 |
|---|---|---|
| Source | 129 节点 Registry + 10 篇 Markdown；V1–V5 校验 | 可用 |
| Validation | development / validation / production 三模式，V1–V6 `ERROR 0 / CRITICAL 0 / WARNING 0` | 可用 |
| Production Build | `build.py --mode production` 单文件 Standalone HTML | 可用 |
| Artifact Verification | V6 + `manifest.json` + `.sha256` sidecar | 可用 |
| Packaging | **无**：没有 ZIP/7z 打包规范、命名规则或校验附件清单 | 缺口 |
| Protection | **无**：D-16 deferred，`encrypted_archive: false` | 缺口 |
| Distribution | **无**：没有渠道规范、投递清单、用户下载说明 | 缺口 |
| User Access | 单文件可离线打开（Chrome 实测）；无使用说明 | 部分 |
| Maintenance | 无 release 目录、无 tag、无回滚/勘误流程 | 缺口 |

### 1.2 产物实测数据 ［实测］

| 指标 | 值 |
|---|---|
| 字节数 | 349 251 B（UTF-8） |
| 字符数 | 232 814 |
| `<style>` 块 | 1 块，9 967 字符 |
| `<script>` 块 | 2 块，合计 84 117 字符（含内嵌搜索索引） |
| 搜索条目 | 128（taxonomy 118 + content 10） |
| 内部锚点链接 | 311 |
| 文章 / 未发布节点 | 10 篇 / 111 个 `.nav-missing` |
| 表格 / 代码块 | 26 / 35 |
| 外部引用 | `http(s)://` 0 处；`url(` 0 处（无 @font-face、无背景图外链） |
| ES 模块 / 网络 API | `type="module"` 0；`fetch(` 0；`XMLHttpRequest` 0；`?.` 与 `??` 0；箭头函数 0 |
| 文档头 | `<!DOCTYPE html>`、`lang="zh-CN"`、`charset="utf-8"`、viewport meta |
| 字体 | 系统字体栈：`-apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", "PingFang SC", "Hiragino Sans GB", "Source Han Sans SC", "Noto Sans CJK SC"` + 等宽栈 |
| 响应式 / 打印 | `@media (max-width: 1080px)`、`@media print` 存在 |

**可复现性复核**［实测］：以 `--build-date 2026-12-15T13:59:00Z` 重新构建到临时路径，得到 **同一 SHA-256** `16fe1849…3c78` 与同一字节数。构建是确定性的，可作为发布证据链的基础。

### 1.3 本轮发现的实质问题

| # | 问题 | 影响 | 类型 |
|---|---|---|---|
| P1 | **Registry 版本无单一数字**：`registry/nodes.yaml` 为 `version: 1.0.0`，`registry/taxonomy.yaml` 为 `taxonomy_version: 1.1`，`config/atlas.yaml` 为 `registry_version: "1.0.0"`；此前报告口径写作“Registry 1.1” | 发布时无法声明唯一的 Registry Version，Release Manifest 会自相矛盾 | 治理缺口 |
| P2 | **Manifest 缺发布所需字段**：`release` 只有 `atlas_version / roadmap_version / schema_version / mode / build_date / build_id`，缺 `node_specification_version`、`registry_version`、内容汇总（已发布文档数与 `content_version` 集合） | Release Manifest 要求无法由现有产物满足 | 契约缺口 |
| P3 | **无 Release 归档与保留机制**：`dist/` 被 gitignore，仅靠人工复制到 `dist/evidence/`；Phase A 的 Production 原件即因此永久丢失（现有为确定性重建件） | 发布证据不可长期追溯；误覆盖不可恢复 | 流程缺口 |
| P4 | **无终端用户文档**：现有 README 与 `build/README.md` 面向开发者 | 终端用户遇阻无处可查 | 体验缺口 |
| P5 | **浏览器实测仅 Chrome / Windows**；Safari、Firefox、Edge、移动端未测 | 兼容性只能声明“已验证一种环境” | 验证缺口 |
| P6 | **无 tag、无 release 分支、无 rollback 记录**（仓库 27 次提交、0 个 tag）［实测］ | 无法从 Git 定位“发布点” | 治理缺口 |
| P7 | **无加密能力**（D-16 deferred，未实现任何密码学） | 高价值内容无法受控分发 | 已决策延期 |

---

## 2. Release Governance Proposal（发布治理提案）

> 以下全部为**提案**，未改任何现有版本号。

### 2.1 版本体系与层级关系

建议明确三层、七个标识，禁止互相推导（延续 Phase A R-02 的三层口径）：

| 层 | 标识 | 谁决定 | 现状 |
|---|---|---|---|
| 规范层 | Node Specification Version | 用户批准 | V1.1 Finalized |
| 规范层 | Registry Schema & Data Model Version | 用户批准 | V1.0 Accepted |
| 规范层 | Content Template Version | 用户批准 | 1.0 |
| 注册表层 | Registry Version（**建议新增单一数字**） | 发布时固定 | 冲突：1.0.0 / taxonomy 1.1 |
| 数据层 | Roadmap Version | 结构变更时升 | 1.1 |
| 数据层 | 节点 `version`（记录级） | 记录变更时升 | 1.0.0 |
| 数据层 | `content_version`（文档级，0.x.y 历史 / 1.0.0 首发） | 内容修订 | 十篇 1.0.0 |
| 发布层 | **Atlas Version**（对外唯一版本号） | 发布决策 | 0.1.0 |

**Atlas Version 提案**：采用 `MAJOR.MINOR.PATCH`，语义为“用户可感知的知识地图版本”，与内容数量解耦：
- `1.0.0`：首次对外正式发布，且发布门槛（见 D-21）全部 Ready。
- `0.x`：预览/试点，允许内容覆盖不完整，但必须在标题与 Release Notes 中写明覆盖范围。
- PATCH：勘误、链接修复、错别字；MINOR：新增已发布模块或 Taxonomy 扩展；MAJOR：结构或阅读契约不兼容变更。

**关系规则（建议）**：Atlas Version 是唯一对外版本号；其余六项只出现在 Manifest 与技术文档中。任何一项变更不自动升 Atlas Version，反之亦然。

### 2.2 发布资格与验收条件（Release Eligibility Gate）

建议 8 条硬门槛，全部满足才可创建 Release：

1. 三模式 V1–V6 全 `ERROR 0 / CRITICAL 0 / WARNING 0`。
2. 全量 pytest 通过，且无 `skip`/`xfail` 掩盖发布相关行为。
3. Production 构建可确定性复现（同 `--build-date` 同哈希）。
4. `manifest.json` 与 `.sha256` 与产物逐字节一致。
5. 浏览器最小核验集合通过（见 2.6）。
6. 内容覆盖率与状态在 Release Notes 中如实披露，无夸大。
7. 产物与证据已归档到只读 release 目录并登记哈希。
8. 无未决的治理冲突（如 P1 的 Registry 版本歧义）。

### 2.3 Release Notes 结构（建议模板）

```
# AI 工程知识地图 vX.Y.Z
发布日期 / 版本类型（Preview | Stable | Hotfix）
覆盖范围：已发布 N/118 Module、M/3 Topic；未发布部分明确说明
本次新增 / 修订：模块清单 + content_version 变化
结构变更：Taxonomy 变化（无 / 具体）
兼容性：可打开环境（已验证 / 未验证）
校验：文件名、字节数、SHA-256
已知限制：如加密未提供、覆盖率、浏览器范围
升级建议：是否需删除旧版本文件
```

### 2.4 Release Manifest 要求（建议 v2）

在现有 `manifest_version: "1.0"` 基础上追加（不破坏现有消费方）：

| 字段 | 说明 |
|---|---|
| `release.atlas_version` / `release.release_type` | 已有 / 新增（preview / stable / hotfix） |
| `release.node_specification_version` | 新增（P2） |
| `release.registry_version` | 新增（P2，需先解决 P1） |
| `release.registry_schema_version` | 新增（现只有 `schema_version`，语义含糊） |
| `content.published_documents` | 新增：数量 + `content_version` 集合 |
| `content.unpublished_modules` | 新增：数量（当前 111） |
| `artifact.*` | 保留 |
| `provenance.git_commit` | 新增：构建所用提交哈希（发布可追溯） |

### 2.5 发布历史与回滚策略（建议）

- 每次发布固定三件事：Git tag（`vX.Y.Z`）、`releases/vX.Y.Z/` 归档目录、Release Notes 文件。
- **不删除、不覆盖**旧发布目录；回滚 = 把旧目录重新投递，而不是重构建。
- 回滚触发条件：产物无法打开、哈希不匹配、严重事实错误、泄露未发布内容。
- 回滚证据：在 Release Notes 追加“Superseded by vX.Y.Z+1”并在 CHANGELOG 记录原因。

### 2.6 浏览器最小核验集合（建议）

必需：Chrome（桌面）、Edge（桌面）、Safari（macOS）、Firefox（桌面）。
可选：iOS Safari、Android Chrome。
每项至少核验：打开、目录跳转、搜索、一条 Topic 锚点、控制台无报错。
现状：仅 Chrome/Windows 已实测 → 其余为 **Not Yet Evaluated**。

### 2.7 内容勘误与紧急发布

- 错别字/链接失效：不改 `content_version` 语义，走 PATCH（如 1.0.1），Atlas PATCH。
- 事实性错误：改正文 + `content_version` MINOR，需重新走独立复审。
- 泄露未发布内容或隐私：立即撤下产物（撤回投递 + 标记 Superseded），24 小时内出 Hotfix，且必须附根因说明；不静默替换文件。
- 任何 Hotfix 都要保留被替换产物的哈希记录，不得覆盖归档。

---

## 3. Distribution Packaging Comparison（分发打包比较）

### 3.1 ZIP vs 7z（未加密场景）

| 维度 | ZIP | 7z |
|---|---|---|
| 系统原生支持 | Windows 资源管理器、macOS 归档实用工具均可直接解压（未加密 ZIP） | Windows 需 7-Zip/WinRAR 等；macOS 新版归档实用工具可解 7z，但覆盖面不如 ZIP 稳［来源：macOS 归档工具对加密 7z 明确不支持 AES］ |
| 压缩率 | Deflate，实测 **105 840 B**（349 251 B → 30.3%）［实测］ | LZMA2 通常更小，本机未安装 7-Zip，**未实测**［假设］ |
| 中文文件名 | 需 UTF-8 标志；现代工具默认正确，旧解压器可能乱码 | Unicode 文件名原生支持 |
| 单文件 | 只需装 1 个 HTML，压缩率不是关键 | 同 |
| 用户门槛 | 最低（双击即可） | 需先装第三方工具 |

**推荐（默认）：未加密 ZIP + 独立 `.sha256` 文件。** 理由：产物只有 349 KB，压缩率差异对分发毫无意义，而“用户双击就能解开”是分发链路上唯一真正重要的属性；7z 的优势（更高压缩率、文件名加密）在没有加密需求时不成立。若未来启用加密，则 7z 成为必需（见 §4）。

### 3.2 建议目录与命名

```
AI-Engineering-Knowledge-Atlas-v1.0.0-preview.zip
├── AI-Engineering-Knowledge-Atlas-v1.0.0.html       ← 唯一必需文件
├── SHA256SUMS.txt                                   ← 归档与 HTML 双哈希
├── manifest.json                                    ← 构建清单（可选，便于审计）
└── 开始使用.txt                                     ← 3 步上手 + 故障排查（UTF-8，CRLF 兼容记事本）
```

命名规则：`<产品名>-v<AtlasVersion>[-<release_type>]`，全 ASCII、无空格、无中文，避免跨平台与网盘改名问题；版本号必须出现在文件名里，用户不打开文件也能确认版本。

### 3.3 完整性与校验附件 ［建议］

- `SHA256SUMS.txt` 采用标准格式：`<hash>  <filename>`，可直接喂给 `sha256sum -c`。
- 投递文案里同时给出哈希前 12 位与完整值，便于人工比对。
- 归档本身也要有哈希（ZIP 的哈希与 HTML 的哈希都记录），避免“解压后才发现内容被换”。

### 3.4 跨平台兼容性

| 平台 | 未加密 ZIP | 加密 ZIP(AES) | 加密 7z |
|---|---|---|---|
| Windows 10/11 资源管理器 | 可 | **不可**（仅支持 ZipCrypto；AES 报“不支持加密存档/0x80004005”）［来源：Microsoft Q&A；winhelponline］ | 不可（需第三方） |
| macOS 归档实用工具 | 可 | **不可**（AES 需 Keka/The Unarchiver）［来源：Keka 开发者说明；macOS 归档工具不支持 AES］ | 新版可解压未加密 7z，加密不支持 |
| 7-Zip / WinRAR / Keka | 可 | 可（第三方） | 可 |

结论：**只要加密，就必然要求用户装第三方解压工具**；这是 D-16 的真实成本，必须在决策里明确，不能包装成“零门槛”。

### 3.5 体积与知识星球约束 ［来源：doc.zsxq.com］

- 单条主题：最多 9 个文件，**每个文件 ≤ 50 MB**；支持 `rar / zip / 7z`；一个星球每天最多 50 个文件。
- 本产物 349 KB（ZIP 后 106 KB），距限制两个数量级 → **不构成约束**。
- 长文章（网页端）支持 100 000 字符但不支持附件，文件需走主题附件或网盘链接。

---

## 4. D-16 Encryption Options and Recommendation（加密与访问保护）

> 明确边界：**加密不是 DRM**。它只保护“静止在压缩包里的字节”；用户解密后即可自由复制。任何“防止二次传播”的承诺都是虚假承诺。

### 4.1 方案对比

| 方案 | 强度 | 跨平台可用性 | 文件名保护 | 风险 |
|---|---|---|---|---|
| 7z + AES-256（`-mhe=on`） | 强（AES-256，密钥派生基于 SHA-256、多轮迭代）［来源：7-Zip 官方 7z 格式说明］ | 需 7-Zip/WinRAR/Keka/WinZip；**Windows 资源管理器与 macOS 归档工具均打不开** | 可（`-mhe=on` 加密头与文件名） | 用户装不上工具＝拿不到内容 |
| ZIP + AES-256（WinZip AE-x） | 强 | Windows 资源管理器不支持；macOS 不支持；7-Zip/WinZip 支持［来源：7-Zip 文档“AES-256 仅 7-Zip、WinZip 及部分工具支持”；Microsoft Q&A］ | **不可**（ZIP 规范不加密中央目录，文件名必暴露） | 文件名泄露 + 兼容性双输 |
| ZIP + ZipCrypto | 弱（已知明文攻击可破） | 全平台原生 | 不可 | 给人“已加密”的错觉 |
| 不加密 | 无 | 全平台 | — | 付费内容可被随手转发 |

### 4.2 三个层次的保护（必须分开表述）

1. **归档内静止加密**：7z AES-256 达到；能防“网盘链接被爬”“附件被转发后随手打开”。
2. **防止随意再分发**：任何本地加密都**做不到**，只能靠渠道水印、法律约束与社群规范。
3. **解密后防复制**：**做不到**（无 DRM、无在线鉴权、无设备绑定）。若要接近此目标，只能改为在线服务（与“离线单文件”定位冲突）。
4. **真正的 DRM / 访问控制**：本方案**不具备**，也不建议声称具备。

### 4.3 密码策略与运维（若批准启用）

- 长度 ≥ 16 位、含大小写/数字/符号；每期一密，禁止复用历史密码。
- 分发：站内私信/社群公告 + 付费成员可见，**不写进文件名、不写进投递文案同一屏**。
- 轮换：每期发布换密；泄露即换密并重发新包（旧包标记 Superseded，不追回）。
- 恢复：**无找回机制**。丢失密码只能重新获取；必须在“开始使用.txt”里写明这一点，并提供联系渠道。
- 支持成本：预计询问集中在“打不开/密码错”，需在文案中前置第三方工具下载指引。

### 4.4 推荐

**推荐方案 B：本期不加密分发，D-16 继续推迟；但保留“如需加密则唯一选项为 7z + AES-256 + `-mhe=on`”的技术结论。**

理由：
1. 当前是**预览版**，内容价值尚不足以支撑加密带来的支持成本与用户流失。
2. 加密的可用性代价是硬的：Windows/macOS 原生都不支持 AES，必须要求用户装工具，与“目标用户不需要任何环境”的定位直接冲突。
3. 若未来需要“只给付费成员”的弱保护，7z+AES 是唯一不牺牲文件名隐私的选项，届时按 D-24 的开关设计实施（构建侧只增加打包步骤，不动 HTML）。

---

## 5. Artifact Integrity and Archival Proposal（产物完整性与归档）

### 5.1 现有机制评估

| 机制 | 状态 | 评价 |
|---|---|---|
| SHA-256 sidecar | 有 | 正确、可独立校验 |
| `manifest.json` | 有 | 结构清晰但字段不足（P2） |
| build_id / build_date | 有（`production-0.1.0-20261215T135900Z`） | 语义清晰，可用于定位构建 |
| 可复现构建 | 有（本轮实测同哈希） | 是“重建可信”的前提 |
| 产物归档 | **弱**：`dist/` 被忽略，人工复制到 `dist/evidence/` | Phase A 事故根因 |
| 旧版本保留 | 无规范 | 无法回滚 |
| 误覆盖恢复 | 只能靠 Git 重建 | 重建件不等于原件 |

### 5.2 Phase A 覆盖事故复盘

事实：Phase B 调试构建直接写到 `dist/AI-Engineering-Knowledge-Atlas.html`，覆盖了 Phase A 的 Production 原件；后以 `git worktree` 检出 `5e522fc` 重建，得到与记录一致的哈希（`d1ef3a89…11919`），但只能标为 `reconstructed`。

教训（三条，均可制度化）：
1. **构建输出与证据目录分离**：证据目录只允许写入一次（append-only），构建永远写 `dist/`（可丢弃）。
2. **发布前先归档，再构建下一个**：归档动作前置到 CI 步骤，而不是靠人记得。
3. **重建不等于原件**：任何重建件必须在文件名与清单中标注 `reconstructed`，不得冒充原始发布产物。

### 5.3 永久归档机制提案（D-25 的具体形态）

```
releases/
  v0.1.0-20261215/                      ← 只读，append-only
    AI-Engineering-Knowledge-Atlas.html
    manifest.json
    SHA256SUMS.txt
    release-notes.md
    build-record.json                   ← build-date、git commit、工具版本、验证结论
  index.json                            ← 全部版本的哈希索引（追加式）
```

规则：
- `releases/` **纳入 Git**（产物 349 KB，可接受；或纳入 Git LFS，需另决）。纳入 Git 后“覆盖即产生 diff”，事故不可能静默发生。
- 目录只增不改；任何更正新建版本目录。
- `index.json` 记录：版本、日期、字节数、SHA-256、Git commit、release_type、状态（active / superseded / withdrawn）。
- 恢复路径：`git checkout vX.Y.Z -- releases/...` 即可取回原件。

---

## 6. End-user Distribution and Usage Flow（终端用户分发与使用流程）

### 6.1 目标用户约束

不需要 Python、Git、开发环境、本地服务器、联网即可使用。当前产物满足这一点［实测：单文件、零外链、Chrome `file://` 打开正常］。

### 6.2 建议流程

1. **获取**：社群/网盘下载 `AI-Engineering-Knowledge-Atlas-vX.Y.Z-preview.zip`。
2. **解压**：Windows 右键“全部解压缩” / macOS 双击。
3. **校验（可选但建议）**：`SHA256SUMS.txt` + `sha256sum -c`（Linux/macOS）或 PowerShell `Get-FileHash -Algorithm SHA256`［来源：Microsoft Learn］。
4. **打开**：双击 HTML，用 Chrome / Edge / Safari / Firefox 打开；无需联网。
5. **使用**：左侧导航按 Track → Module → Topic；顶部搜索支持中文与别名；未发布节点显示“内容尚未发布”。
6. **更新**：删除旧文件、下载新版本；不要在同一目录混放多版本（避免双击到旧版）。
7. **故障排查**：打不开 → 换浏览器 / 确认文件未被杀软截断 / 核对哈希；搜索无结果 → 确认关键词属于已发布内容范围。

### 6.3 需要在“开始使用.txt”里写清的三件事

- 这一版**只包含 10 篇内容**（7 Module + 3 Topic），其余 111 个 Module 仅显示标题，属正常现象。
- 文件是**单文件离线**的，不需要安装任何东西；但必须用现代浏览器打开。
- 若收到的是加密包，必须安装 7-Zip / Keka 才能解压，且**密码无法找回**。

---

## 7. Readiness Matrix

| # | 维度 | 结论 | 依据 / 缺口 |
|---|---|---|---|
| 1 | 内容就绪 | **Not Ready（完整版）/ Conditionally Ready（预览版）** | 10/121 单元有正文（8.3%）；111 个 Module 无正文 |
| 2 | 分类与元数据完整性 | **Ready** | 129 节点、V1–V6 全绿、搜索 128 条一节点一条目、R-01 统计回归锁定 |
| 3 | 构建可靠性 | **Ready** | 三模式可构建；同 `--build-date` 复现同哈希［实测］；177 测试 |
| 4 | 产物完整性 | **Conditionally Ready** | 哈希/清单齐备且一致；但缺 `node_specification_version`、`registry_version`、内容汇总（P1/P2）；无归档机制（P3） |
| 5 | 分发兼容性 | **Conditionally Ready** | 未加密 ZIP 跨平台可用（实测压缩 106 KB）；打包规范尚未建立；7z 路径未实测 |
| 6 | 加密与访问保护 | **Not Ready** | D-16 未决、未实现；AES 在 Windows/macOS 原生不可用；无密码分发/轮换流程 |
| 7 | 离线可用性 | **Ready** | 单文件、零外链、零网络 API；Chrome `file://` 实测 0 控制台消息、1 条文档请求 |
| 8 | 文档 | **Conditionally Ready** | 开发/构建文档完备；缺终端用户说明与发布说明模板 |
| 9 | 维护与更新 | **Not Ready** | 无 tag、无 release 目录、无回滚/勘误流程（P6） |

**综合：Conditional Go（Preview）/ No-Go（Atlas 1.0）**

Conditional Go 的生效条件（全部满足才可投递）：
1. 采纳 D-21 发布门槛并逐条留证；
2. 落地 D-25 归档机制（含把本轮 `16fe1849…3c78` 作为首个归档条目）；
3. 产出 `开始使用.txt` 与 Release Notes（含覆盖范围声明）；
4. 解决 P1 的 Registry 版本歧义（或明确发布时不引用 Registry Version）；
5. 增加 Safari / Firefox / Edge 核验（至少一次）。

---

## 8. Proposed Decisions Register（建议决策清单）

> 全部为**建议**，等待用户逐项批准。未批准的项不得实施。

### D-20 发布版本体系与版本关系

| 项 | 内容 |
|---|---|
| 问题 | Atlas Version 与其余六项版本标识关系不清；Registry 版本无单一数字（P1） |
| 选项 | A 保持 0.1.0 不变，暂不定义发布语义；B 定义 SemVer 语义 + Atlas 为唯一对外版本，下次发布置 `1.0.0` 或 `0.2.0-preview`；C 每项独立发版 |
| 优劣 | A 无成本但无法发布；B 语义清晰、可审计；C 组合爆炸 |
| 推荐 | **B**，并且**先解决 P1**：把 Registry 版本收敛为单一 `registry_version`（建议 1.1，因 taxonomy 已到 1.1），节点记录级 `version` 继续独立 |
| 可逆性 | 高（仅文档与 Manifest 字段，无代码分支） |
| 影响 | `config/atlas.yaml`、`manifest.json` 生成逻辑、Release Notes 模板 |

### D-21 发布资格门槛（Release Eligibility Gate）

| 项 | 内容 |
|---|---|
| 问题 | 目前“能构建”就等于“可发布”，没有硬门槛 |
| 选项 | A 无门槛；B 8 条硬门槛 + 逐条留证；C 仅技术门槛（V1–V6 + 测试） |
| 优劣 | A 风险最高；B 可审计但需一点流程成本；C 快但漏掉内容披露与归档 |
| 推荐 | **B**（清单见 §2.2） |
| 可逆性 | 高 |
| 影响 | 新增 `releases/` 检查脚本与报告模板；不改现有校验语义 |

### D-22 Release Manifest v2 与 Release Notes 结构

| 项 | 内容 |
|---|---|
| 问题 | Manifest 缺 4 类字段，Release Notes 无模板（P2） |
| 选项 | A 保持 v1；B 追加字段并升 `manifest_version: "2.0"`；C 另建 `release.json` |
| 优劣 | A 无法满足审计；B 兼容现有消费方（只增字段）；C 双份事实易漂移 |
| 推荐 | **B**（字段见 §2.4；Release Notes 模板见 §2.3） |
| 可逆性 | 中（Manifest 是对外契约，需版本号保护） |
| 影响 | `build.py` 装配段、`artifact_validator` 的 manifest 断言、测试基线 |

### D-23 默认分发打包方案

| 项 | 内容 |
|---|---|
| 问题 | 无打包规范：格式、命名、目录、校验附件均未定 |
| 选项 | A 只发裸 HTML；B 未加密 ZIP + `SHA256SUMS.txt` + `开始使用.txt`；C 未加密 7z |
| 优劣 | A 最简但用户易漏哈希、易混版本；B 双击可用、校验齐备；C 需第三方工具，收益仅体积 |
| 推荐 | **B**（§3.2 目录结构） |
| 可逆性 | 高（打包是构建后步骤，不改产物） |
| 影响 | 新增打包脚本 + 一次手工验证；不影响 HTML 字节 |

### D-24 D-16 加密方案与是否启用

| 项 | 内容 |
|---|---|
| 问题 | 付费内容是否加密分发；若不加密如何声明边界 |
| 选项 | A 继续推迟（本期不加密）；B 7z + AES-256 + `-mhe=on`，密码按期刊发；C ZIP + AES；D ZIP + ZipCrypto |
| 优劣 | A 支持成本为零但可被转发；B 强度够、文件名也保护，但要求用户装 7-Zip/Keka；C 文件名必泄露且兼容性差；D 假安全 |
| 推荐 | **A（本期）**；技术结论锁定 **B** 为唯一可接受的加密形态，留作下一期决策。若启用 B，必须同时提供“未加密的免费预览版”作为兜底 |
| 可逆性 | 加密一旦发布不可撤回（旧包已流出）；需按“只增不减”的版本策略处理 |
| 影响 | 若选 B：新增打包加密步骤、密码分发流程、用户支持话术、`开始使用.txt` 重写 |

### D-25 产物永久归档与保留策略

| 项 | 内容 |
|---|---|
| 问题 | 无归档，Phase A 原件已永久丢失（P3） |
| 选项 | A 维持人工 `dist/evidence/`；B `releases/vX.Y.Z/` 纳入 Git + `index.json` 哈希索引；C 仅外部网盘归档 |
| 优劣 | A 已证明失败；B 覆盖即暴露、可 `git checkout` 恢复、体积可接受（349 KB/版）；C 依赖第三方、易失联 |
| 推荐 | **B**，并把 `16fe1849…3c78` 作为首个归档条目；Phase A 的重建件保留 `reconstructed` 标注 |
| 可逆性 | 高（只增目录） |
| 影响 | 目录结构、`.gitignore`（`dist/` 仍忽略，`releases/` 入库）、发布脚本 |

### D-26 终端用户文档与支持流程

| 项 | 内容 |
|---|---|
| 问题 | 无用户文档，遇阻无出口（P4） |
| 选项 | A 不提供；B `开始使用.txt`（3 步 + 排查）+ Release Notes + 固定反馈渠道；C 完整用户手册站 |
| 优劣 | A 支持成本转嫁给自己；B 成本低、覆盖 90% 问题；C 过重且与单文件定位冲突 |
| 推荐 | **B** |
| 可逆性 | 高 |
| 影响 | 新增 1–2 个文本文件；每次发布更新版本号段落 |

### D-27 回滚、勘误与紧急发布流程

| 项 | 内容 |
|---|---|
| 问题 | 无成文流程，事故只能临时处置（P6） |
| 选项 | A 沿用临时处置；B 成文流程：tag + Superseded 标记 + Hotfix 版本 + 根因说明 + 不覆盖归档；C 允许静默替换同版本产物 |
| 优劣 | A 不可审计；B 可追溯、与 D-25 天然配合；C 破坏“哈希即事实”的前提 |
| 推荐 | **B**（流程见 §2.5 / §2.7）；**明确禁止 C** |
| 可逆性 | 高 |
| 影响 | 治理文档 + Release Notes 模板字段 |

---

## 9. Implementation Plan（批准后的实施顺序）

| 阶段 | 内容 | 依赖 | 可逆性 |
|---|---|---|---|
| P0 | 解决 P1 Registry 版本歧义（D-20） | 用户批准 | 高 |
| P1 | Manifest v2 + Release Notes 模板（D-22） | D-20 | 中 |
| P2 | `releases/` 归档机制 + `index.json`，归档 `16fe1849…3c78`（D-25） | 无 | 高 |
| P3 | 发布门槛检查清单与留证（D-21） | P1、P2 | 高 |
| P4 | 打包脚本：未加密 ZIP + `SHA256SUMS.txt` + `开始使用.txt`（D-23、D-26） | P2 | 高 |
| P5 | 跨浏览器核验（Safari / Firefox / Edge） | P4 | 高 |
| P6 | 视决策启用加密打包（D-24 选 B 时） | P4 + 密码流程 | 低（不可撤回） |
| P7 | 回滚/勘误流程成文（D-27） | 无 | 高 |

建议顺序：**P0 → P2 → P1 → P4 → P3 → P5 → P7 →（可选）P6**。其中 P2 最紧，因为它直接消除“证据丢失”这一类不可逆风险。

---

## 10. Go / Conditional Go / No-Go

| 发布形态 | 判定 | 理由 |
|---|---|---|
| **Pilot Preview（10 篇 + 明确覆盖声明）** | **Conditional Go** | 技术链路达标；条件为 D-21 门槛留证、D-25 归档、用户文档、跨浏览器核验 |
| **Atlas 1.0 完整版** | **No-Go** | 内容覆盖 8.3%；无归档/回滚/加密；发布治理未落地 |
| 加密付费包 | **No-Go（本期）** | D-16 未决；AES 在 Windows/macOS 原生不可用；无密码分发与找回流程 |

---

## 11. 事实来源与假设分界

| 结论 | 类型 | 来源 |
|---|---|---|
| 7z 支持 AES-256，密钥派生基于 SHA-256、多轮迭代 | ［来源］ | 7-Zip 官方 7z 格式说明 |
| 7z 可加密头与文件名（`-mhe=on`）；ZIP 规范不能加密中央目录 | ［来源］ | 7-Zip 文档 / 7-Zip 用户问答 |
| ZIP AES-256 仅部分工具支持；需要兼容性时应用 ZipCrypto | ［来源］ | 7-Zip 官方文档（Encryption 一节） |
| Windows 资源管理器不支持 AES ZIP，仅支持 ZipCrypto | ［来源］ | Microsoft Q&A；winhelponline（0x80004005） |
| macOS 归档实用工具不支持 AES 加密（含加密 7z） | ［来源］ | Keka 开发者说明；macOS 归档工具说明 |
| `Get-FileHash` 默认 SHA-256 | ［来源］ | Microsoft Learn |
| 本地 `file://` 页面为不透明源，`fetch`/`XHR`/`@font-face` 受限 | ［来源］ | MDN（CORS request not HTTP） |
| 知识星球：单主题 9 个文件、每个 ≤ 50 MB、支持 rar/zip/7z、每日 50 文件 | ［来源］ | 知识星球官方帮助文档 doc.zsxq.com |
| 产物 349 251 B、128 搜索条目、零外链、复现同哈希 | ［实测］ | 本轮仓库与产物检查 |
| ZIP（Deflate）压缩后 105 840 B | ［实测］ | 本轮 PowerShell `Compress-Archive` |
| 7z 未安装 → 7z 体积未实测 | ［假设］ | 未验证，仅按 LZMA2 通常更小推断 |
| Safari / Firefox / Edge 表现 | ［假设］ | 未测；代码未使用模块/可选链，但未验证渲染细节 |
| 移动端（iOS/Android）可用性 | ［假设］ | 未测；有 viewport 与断点，不代表体验合格 |

---

## 12. 停止声明

本报告提交后停止。**未实施任何发布架构、未加密、未创建正式 Release、未声明 Production Ready、未改任何版本号与十篇正文、未生成 Release Record。**

等待用户对 D-20 至 D-27 的逐项批准后，再按 §9 顺序实施。
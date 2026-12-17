# License 决策说明

## 1. 当前状态（Step 3.6.6 已批准）

项目已采用并实施 **Split Licensing**（分离授权），不再处于待决策状态：

- **工程代码：** `CODE-LICENSE-MAP.md` 精确列出的 36 个文件采用 **Apache License, Version 2.0**，官方完整文本位于 `LICENSES/Apache-2.0.txt`。
- **知识内容与其他项目资料：** 118 篇 Module、3 篇 Topic、Taxonomy、Registry、Relationships、资源编排、Governance、Decision Records、Review Records、Reports、Docs、Templates 等采用 **All Rights Reserved**。
- **Standalone HTML：** 复合产物，项目原创内容适用 All Rights Reserved；可识别的工程代码仅在对应源文件列入 `CODE-LICENSE-MAP.md` 时适用 Apache-2.0；第三方材料遵循原始许可。
- **第三方材料：** 始终归其原权利人所有，适用其原始许可与使用条款，不因本仓库的 Split Licensing 而改变。

版权声明主体：`AI Engineering Knowledge Atlas`。

标准声明：`Copyright (c) 2026 AI Engineering Knowledge Atlas. All rights reserved.`

## 2. 授权边界

| 资产 | 授权 | 权威文件 |
|---|---|---|
| `build/scripts/*.py`（11）、`build/validators/*.py`（8）、`build/tests/*.py`（13）、`build/assets/css/atlas.css`、`build/assets/js/atlas.js`、`build/templates/index.html.j2`、`.github/workflows/ci.yml` | Apache License 2.0 | `LICENSE`、`LICENSES/Apache-2.0.txt`、`CODE-LICENSE-MAP.md` |
| 知识内容、Taxonomy、Registry、Relationships、Resource Registry 与 Resource Links | All Rights Reserved | `LICENSE`、`CONTENT-RIGHTS.md` |
| Governance、Decision Records、Review Records、Reports、Docs、Templates、Releases、配置与数据契约 | All Rights Reserved | `LICENSE`、`CONTENT-RIGHTS.md` |
| Standalone HTML 与历史 candidate HTML | 项目原创内容 All Rights Reserved；工程代码按源文件清单；第三方按原始许可 | `LICENSE`、`CONTENT-RIGHTS.md`、`CODE-LICENSE-MAP.md` |
| 第三方论文、文档、标准、网页、图片、依赖与 GitHub Actions | 原始权利人及其原始许可 | `THIRD-PARTY-NOTICES.md` |

Apache-2.0 **不适用于整个仓库**；不得将本仓库整体标注或再分发为 Apache-2.0 项目。

## 3. 授权范围为何按文件清单控制

1. **代码可以复用，但边界必须可审计：** 构建脚本、校验器、测试、渲染模板、静态前端资产与 CI 工作流采用 Apache-2.0，便于复用和协作；精确文件清单避免目录级或默认授权把知识内容误纳入开放范围。
2. **知识内容保留所有权利：** 项目知识正文、分类与 Registry 是长期整理的核心资产，包含大量综述、转述、结构化编排与审查记录，不开放自动再分发或商业使用。
3. **第三方权利不因项目许可而改变：** 外部论文、官方文档、标准与依赖仅以引用、元数据或独立安装方式使用；项目不对其主张版权，也不宣称已取得额外授权。
4. **避免隐式授权：** 未列入 `CODE-LICENSE-MAP.md` 的任何文件（包括未来新增文件）默认不属于 Apache-2.0，均适用 All Rights Reserved 或原始第三方许可。

## 4. 执行规则

- `CODE-LICENSE-MAP.md` 是 Apache-2.0 的唯一适用范围；只接受精确的仓库相对路径，不接受目录、通配符或“所有 `build/` 文件”式授权。
- 新工程文件如需要 Apache-2.0，必须通过专门变更显式登记到 `CODE-LICENSE-MAP.md`；未登记前默认 All Rights Reserved。
- 新知识内容、Registry 数据、治理记录、报告、文档、模板与 HTML 不得加入 Apache-2.0 文件清单。
- 第三方材料、依赖或引用不得被描述为项目自有内容，也不得被纳入 Apache-2.0 授权范围。
- 内容状态 `Published` 仅表示通过项目质量门槛并可进入 Production HTML，不等同于向公众授予再分发许可。
- `LICENSE`、`CONTENT-RIGHTS.md`、`CODE-LICENSE-MAP.md`、`THIRD-PARTY-NOTICES.md` 共同构成完整授权口径；如有表述差异，以 `CODE-LICENSE-MAP.md` 的精确文件清单和官方 `LICENSES/Apache-2.0.txt` 文本为准。

## 5. 历史沿革

- **Step 3.6.6：** 经项目权利人批准，正式采用并落地 Split Licensing，创建 `LICENSE`、`LICENSES/Apache-2.0.txt`、`CODE-LICENSE-MAP.md`、`CONTENT-RIGHTS.md` 与 `THIRD-PARTY-NOTICES.md`。
- **Step 3.6.7：** 统一 README、维护文档与当前有效说明的授权口径，修复过期的 License 守卫测试，并完成 Public Repository Finalization 与隐私清理。
- **2026-12-17：** 引入 Repository Change Verification Protocol 时新增 `build/scripts/check_verification_ledger.py`，作为项目自有工程实现显式登记到 `CODE-LICENSE-MAP.md`（34 → 35 个文件）；协议、台账与变更记录本身保持 All Rights Reserved。
- **2026-12-17：** 新增构建期 Mermaid 流程图渲染器 `build/scripts/mermaid.py`，作为项目自有工程实现显式登记到 `CODE-LICENSE-MAP.md`（35 → 36 个文件）；Mermaid 第三方包未被 vendor 或内嵌，Standalone HTML 使用项目自有 Python 生成的静态 SVG。
- **历史报告：** Step 3.6.5 及更早报告中关于授权状态与仓库可见性的阶段性结论属于当时审计事实，不能作为当前授权依据；相关报告已添加 `Superseded / Historical Status` 说明，明确其已被 Step 3.6.6 的正式决策取代。历史事实保持原样，不改写为新结论。

## 6. 与发布政策的关系

- `governance/release-policy.md` 与 D-21 / D-25 约束正式 Release 流程；当前仍不创建正式 Release Record 或 Git Tag。
- Public 仓库可见性不等于向公众授予 Apache-2.0 或内容再分发许可；公开后的使用仍受 `LICENSE`、`CONTENT-RIGHTS.md`、`CODE-LICENSE-MAP.md` 与 `THIRD-PARTY-NOTICES.md` 约束。
- 如需超出上述范围的转载、商业使用、翻译、改编或再分发许可，请通过仓库托管平台上项目 owner 的联系渠道联系权利持有人；未获书面许可前不视为授权。
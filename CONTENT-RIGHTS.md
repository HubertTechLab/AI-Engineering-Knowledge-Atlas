# Content Rights

**权利主体（版权声明主体）：** AI Engineering Knowledge Atlas

`Copyright (c) 2026 AI Engineering Knowledge Atlas. All rights reserved.`

本文件说明 AI Engineering Knowledge Atlas 项目中**知识内容及其他项目资料**的权利状态。工程代码的授权范围单独由 `LICENSES/Apache-2.0.txt` 与 `CODE-LICENSE-MAP.md` 界定，不适用于本文件所述内容。

## 1. 权利声明：All Rights Reserved

除 `CODE-LICENSE-MAP.md` 明确列出的工程代码外，本项目由项目原创或由项目实际拥有、控制的权利所覆盖的知识内容与项目资料，均采用 **All Rights Reserved（保留所有权利）**，即：在适用法律允许的范围内，以及项目实际拥有或有权控制的权利范围内，保留依法可保留的全部权利。

该范围包括但不限于：

- 118 篇 Module 正文及其 YAML Frontmatter（含状态、版本、审查日期与审查记录字段）；
- 3 篇 Topic 正文；
- Taxonomy、Taxonomy Events 与 Classification Baseline；
- Knowledge Registry（节点、层级、别名与 Scope 等数据）；
- Knowledge Relationships 与 Registry 中的语义关系记录；
- Resource Registry 与 Resource Links（项目自行整理的资源元数据、摘要、分类、证据等级与关联记录）；
- Governance 文件、Decision Records（如 D-13 至 D-30 等）、质量门槛、审查与发布政策；
- Review Records、逐篇与分批审查报告、审计报告、构建验证报告与阶段交接报告；
- 项目架构、设计规范、模板、索引说明、仓库文档（`docs/`、`README.md`、`CHANGELOG.md` 等）及其他项目资料；
- Standalone HTML 中由项目原创的知识内容、分类数据、资源信息与资料；
- `registry/`、`schemas/`、`config/`、`templates/`、`reports/`、`releases/` 中未列入 Apache-2.0 清单的项目材料。

## 2. 使用限制

未经权利持有人（AI Engineering Knowledge Atlas）事先书面许可，不得：

- 将项目原创内容整体或实质性部分复制、转载、镜像、重新包装、再分发或商业再分发；
- 对项目原创内容进行改编、翻译、汇编、二次出版，或以其他方式制作衍生作品并对外提供；
- 将项目原创内容用于商业使用、付费产品或商业再分发；
- 移除、遮蔽或篡改版权声明、来源标注与指向本授权说明的链接。

本仓库**不授予**任何默认的商业使用、内容再分发、改编或二次出版许可。内容状态 `Published` 仅表示该内容通过项目内部质量门槛并可进入 Production HTML 阅读产物，**不构成**向公众授予任何再分发或商业使用许可。

对项目实际拥有或控制的权利，项目保留依法可保留的全部权利。本文件不放弃、不限制依法不得放弃或限制的权利。

## 3. 不受版权保护的内容与权利边界

- 版权不保护抽象的思想、事实、方法、概念、通用技术原理、算法思想、数学公式本身或公有领域材料。上述内容是否受版权保护、以及受何种权利保护，应依适用法律判断。
- 本项目不对思想、事实、方法、概念或通用技术原理主张版权垄断或排他权；本声明仅针对项目原创的具体表达（如文字组织、撰述、图表、数据编排、结构化记录等）主张权利，行使权利时亦不得将版权扩张至上述不受保护的对象。
- 对项目引用的第三方论文、官方文档、标准、教材、网页及其他外部资料，项目仅主张自身原创的综述、转述、结构化描述与编排；原始第三方资料的版权归其原权利持有人所有，详见 `THIRD-PARTY-NOTICES.md`。

## 4. AI 辅助生成内容

项目内容在编写、整理、润色与审查过程中可能使用 AI 辅助工具。本权利声明仅覆盖 AI Engineering Knowledge Atlas 实际拥有、有权控制或有权主张的部分，不保证所有经 AI 辅助生成或处理的内容均具有排他性版权保护，也不对依法不能获得版权保护的部分主张排他权利。凡涉及第三方来源的表达，仍适用其原始权利与许可，详见 `THIRD-PARTY-NOTICES.md`。

## 5. Standalone HTML 的混合授权边界

`dist/AI-Engineering-Knowledge-Atlas.html`（以及 `releases/` 中历史 candidate 归档的 HTML）是由工程代码、知识内容、分类与资源数据以及前端实现共同构建的**复合产物**，其授权边界如下：

- HTML 中的**项目原创知识内容与资料**仍适用 **All Rights Reserved**，不因 HTML 内嵌了工程代码而获得开放授权；
- HTML 中**可识别的项目工程代码**（如内联样式与脚本中对应源文件的部分），仅在其对应源文件确实属于 `CODE-LICENSE-MAP.md` 明确列出的授权范围时，适用 Apache-2.0；
- HTML 中的**第三方材料**（如有）仍遵循其原始许可与权利归属；
- **不得将整个 Standalone HTML 简单标注为 Apache-2.0**，也不得将其整体视为 Apache-2.0 作品；
- 分发、镜像或再发布该 HTML 或其内容，须遵守本文件与 `LICENSE` 的全部限制。

本文件不修改 HTML 文件本身，也不改变 `docs/html-artifact-policy.md` 所规定的仓库保留与重建政策。

## 6. 与工程代码授权的关系

- `CODE-LICENSE-MAP.md` 中的明确文件清单是 Apache-2.0 的唯一适用边界；未被明确列入该清单的项目文件（包括知识正文、Registry、Taxonomy、Governance、Reports、Templates、HTML 知识内容、数据与配置等）默认适用本文件的 All Rights Reserved 声明，不得推定适用 Apache-2.0。
- 第三方材料不属于项目自行授予的任何许可范围，详见 `THIRD-PARTY-NOTICES.md`。

## 7. 获取额外许可

如需转载、引用、合作、商业使用或其他超出本声明范围的授权，请通过仓库托管平台上该项目 owner 的联系渠道，或权利持有人指定的其他官方渠道联系 **AI Engineering Knowledge Atlas**。在权利持有人以书面形式明确授予许可之前，不视为已获得任何额外许可。
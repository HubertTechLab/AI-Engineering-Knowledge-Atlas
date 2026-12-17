# Security Policy

## 支持的版本

AI Engineering Knowledge Atlas 当前仅维护 `main` 分支及规范 Production HTML。历史报告、旧 candidate 归档与已冻结的发布记录仅作为审计资料保存，不保证接收安全更新。

## 报告安全问题

请**不要**在公开 Issue、Discussion 或 Pull Request 中披露漏洞利用细节、凭证、Token、私钥或个人信息。

推荐通过仓库托管平台提供的私密报告渠道联系维护者：

- GitHub 仓库页面中的 **Security** 标签页 → **Report a vulnerability**（GitHub Security Advisories）；
- 如果托管平台暂未启用私密漏洞报告，请通过项目 owner 在托管平台上的联系渠道先请求建立私密沟通渠道，再发送细节。

本仓库不虚构或公开个人邮箱、电话号码或其他私人联系方式；请使用托管平台上由项目 owner 维护的官方联系渠道。

报告时请尽量提供：

- 受影响的文件路径、脚本或页面区域；
- 问题类型与影响范围（例如构建脚本任意代码执行、依赖注入、HTML 注入、凭证泄露路径）；
- 最小复现步骤或验证思路；
- 是否已在本地验证，以及你建议的修复方向。

## 范围

适用于本仓库维护的工程代码与自动化配置，包括：

- `build/scripts/`、`build/validators/`、`build/tests/`；
- `build/templates/`、`build/assets/`；
- `.github/workflows/ci.yml`；
- `dist/` 中由项目构建的 Standalone HTML；
- 仓库卫生检查与隐私扫描规则。

以下内容通常不属于安全漏洞，但仍可通过 Content Issue 反馈：

- 知识正文中的事实错误、过时信息或失效外部链接；
- HTML 阅读体验、排版或无障碍改进建议；
- 第三方资源许可或归属疑问（如涉及权利问题，请私下联系以免公开扩散受保护内容）。

## 处理原则

维护者会评估报告的严重性、影响范围与可复现性，并在私密渠道中与报告者协调修复与披露时间。在修复完成前，请避免公开细节。若发现真实凭证或密钥，请立即停止扩散并建议相关权利人轮换凭证。
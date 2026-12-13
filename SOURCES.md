# 参考来源与适用范围

本仓库由 Dmt3tian 以个人身份整理编写。以下资料用于校核思路与提供进一步阅读入口；没有将其整份手册或 skill 源文件打包进本仓库。项目不隶属于这些组织，也没有获得它们的背书。

链接核实日期：2026-12-13。外部内容可能变化，具体要求应查阅目标项目当前版本。

| 来源 | 本仓库参考的方向 | 使用边界 |
| --- | --- | --- |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | 规格、计划、任务与实现之间的一致性 | 不依赖其命令或生成器，不要求安装 |
| [obra / Superpowers](https://github.com/obra/superpowers) | 需求澄清、行为测试、系统化调试与交付前验证 | 没有复制其 skill 文本；按本项目规模选择流程 |
| [Google Engineering Practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html) | 设计、行为、复杂度、测试和可维护性的审查维度 | 不将个人风格建议当作通用硬门禁 |
| [Microsoft REST API Guidelines](https://github.com/microsoft/api-guidelines) | 接口契约、兼容、分页、错误和重试 | Azure 与 Graph 专用要求需按目标系统选择 |
| [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | 可验证的应用安全要求 | 仅参考适用维度，不声称完整审计或认证 |
| [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) | 可靠性目标、可操作告警、发布与恢复 | 仅在长期服务与发布运维范围内使用 |
| [Agent Skills Specification](https://agentskills.io/specification) | SKILL.md 包结构与元信息 | 运行时发现机制由宿主决定 |

使用参考不会自动授予外部操作权限，也不代表目标软件符合完整标准。项目应通过自己的验收与检查取得证据。

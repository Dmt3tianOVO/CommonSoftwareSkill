# CommonSoftwareSkill

**Dmt3tian 个人维护的软件工程规范 skill。** 面向 AI 辅助开发，把需求、设计、实现、验证与交付串起来，让每个重要结论都有可查看的依据。

作者 / Maintainer：[Dmt3tian](https://github.com/Dmt3tianOVO) · License：[MIT](LICENSE)

## 能做什么

提供一个主 skill：**common-software-engineering**，按改动影响选择流程：

| 改动 | 执行方式 |
| --- | --- |
| 文案、文档和局部低风险修改 | 直接修改并做相关检查 |
| 新功能与跨模块行为变化 | 验收条件、最小方案、任务与行为验证 |
| 权限、数据、公开契约与线上关键变更 | 加上适用的兼容性、安全、故障与恢复要求 |

内容包含需求规划、架构与 API、质量与安全、发布运维四份按需读取的指南，五份可复制模板和一个完整的订单导出说明示例。它支持现有工程规范，不预设技术栈、微服务或覆盖率数字。

## 安装

### 在 Codex 中安装

可直接把下面这句话发送给支持 GitHub 安装的 skill-installer：

> 请从 https://github.com/Dmt3tianOVO/CommonSoftwareSkill 安装 skills/common-software-engineering 目录中的 skill。

也可以克隆仓库后手动复制。以下命令适用于首次安装；如果目标已存在，先比较后更新，不覆盖已有自定义内容。

PowerShell：

~~~powershell
git clone https://github.com/Dmt3tianOVO/CommonSoftwareSkill.git
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
Copy-Item -Recurse ./CommonSoftwareSkill/skills/common-software-engineering "$HOME/.agents/skills/common-software-engineering"
~~~

macOS / Linux：

~~~bash
git clone https://github.com/Dmt3tianOVO/CommonSoftwareSkill.git
mkdir -p ~/.agents/skills
cp -R ./CommonSoftwareSkill/skills/common-software-engineering ~/.agents/skills/
~~~

若宿主使用不同的技能发现目录，复制完整文件夹到宿主指定位置，然后按其要求刷新技能或新开会话。技能包无需安装 Python 依赖；Python 只用于本仓库维护检查。

### 在其他代理中使用

包采用 SKILL.md 与 YAML frontmatter 结构。将完整文件夹放到目标代理支持的 skills 目录，具体发现路径以该代理文档为准；Codex 的 agents/openai.yaml 是可选界面信息，不要求其他代理识别。

## 使用示例

~~~text
使用 $common-software-engineering，在现有项目里增加订单 CSV 导出。
仅财务角色可用，只导出当前租户，最多 10000 行，中文 Excel 可读。
按仓库约定实现并验证，提交 PR，本次不上线。
~~~

~~~text
使用 $common-software-engineering，检查这次改动的需求覆盖、权限边界、测试证据与发布缺口。
给出具体问题和依据，不修改范围外代码。
~~~

入口：[SKILL.md](skills/common-software-engineering/SKILL.md)。
查看 [模板索引](skills/common-software-engineering/assets/templates/index.md) 和 [已填写示例](skills/common-software-engineering/references/examples/order-export.md)。模板仅在需要时复制；带尖括号的内容需用真实项目信息填写。

## 验证与维护

在仓库根目录使用 Python 3.10 或以上版本：

~~~bash
python -m unittest discover -s tests -v
python scripts/validate.py
~~~

这两条命令不依赖第三方包，检查技能元信息、界面配置、包内文件链接、Markdown 代码围栏与部分不应提交的本地文件。它们不访问外网、不执行文档中的代码，也不验证业务应用、安全合规、发布准备或代理实际遵循程度。

GitHub Actions 执行相同检查。[场景评估](docs/validation.md) 单独记录行为验证的方法和局限。新增规则前先提供真实失效案例或明确工程需求，避免把一次经验扩展成所有项目都必须遵守的流程。

## 来源与许可

这是个人整理和编写的工程实践工具，不代表参考项目的官方立场，也不构成任何组织认证。参考来源及各自范围见 [SOURCES.md](SOURCES.md)。MIT 许可适用于本仓库内容，外部链接内容遵循其各自许可。

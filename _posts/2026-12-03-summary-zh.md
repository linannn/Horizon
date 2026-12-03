---
layout: default
title: "Horizon 每日速递：2026-12-03"
description: "AI 精选的技术与研究日报"
date: 2026-12-03
lang: zh
locale: zh-CN
---

> 从 68 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [Codex rust-v0.173.0 强化 MCP 与工具钩子控制](#item-tech-news-1) ⭐️ 7.0/10
2. [Claude Code v2.1.335 更新 MCP 与云端会话](#item-tech-news-2) ⭐️ 7.0/10
3. [Ramp 分享 AI 编码代理与代码审查实践](#item-tech-news-3) ⭐️ 7.0/10
4. [BAIR 发布 FrontierCS 2：48 项论文任务评测智能体](#item-tech-news-4) ⭐️ 7.0/10
5. [Ai2 发布 MolmoWeb 2 多规模开源网页智能体](#item-tech-news-5) ⭐️ 7.0/10
6. [Mistral Cloud 上线 GLM-5.4：支持 1M token 与图像输入](#item-tech-news-6) ⭐️ 7.0/10
7. [GameMaker 采用 Godot 的 AI 贡献规则](#item-tech-news-7) ⭐️ 6.0/10
8. [Claude Code 技能预加载 PR diff](#item-tech-news-8) ⭐️ 6.0/10
9. [云服务商发布首个万亿参数开源模型](#item-tech-news-9) ⭐️ 5.0/10
10. [GitHub 谈 AI 代码安全分析](#item-tech-news-10) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Codex rust-v0.173.0 强化 MCP 与工具钩子控制](https://github.com/openai/codex/releases/tag/rust-v0.173.0) ⭐️ 7.0/10

**级别**: 核心必看

OpenAI 已发布 Codex rust-v0.173.0，默认共享 MCP 连接，并兼容要求首个请求为 \`initialize\` 的旧版本地 MCP 服务器。受支持的同步命令与 MCP 工具钩子现在可设置 \`onFailure = &quot;block&quot;\`，当 \`PreToolUse\` 检查失败时将阻止工具执行；管理员则可在托管的 \`requirements.toml\` 或本地 MDM 策略中设置 \`features.daemon\_updates = false\`，禁止计划及手动 daemon 更新。该版本还加入配置服务器的 OAuth 端点自动发现、状态栏对齐以及 Mermaid 和 LaTeX 终端渲染改进，并修复侧栏预览、图片路径粘贴和 WebSocket 错误反馈等问题。

github · github-actions\[bot\] · 12月2日 02:16

**「工作流控制机制」** MCP 连接复用决定多个工具能否共用同一 MCP 服务器会话，工具钩子则能在命令或 MCP 调用执行前实施检查。此次更新调整了这两个控制层，并继续兼容以 \`initialize\` 作为首个请求的旧版本地 MCP 服务器。

**「升级后的可用能力」** 升级到 rust-v0.173.0 后，工作流开发者可以利用默认 MCP 连接共享，并为同步命令及 MCP 工具钩子启用失败阻断，从而在 \`PreToolUse\` 检查未通过时停止调用；企业管理员还可用明确的策略配置关闭 daemon 更新。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/openai/codex/releases/tag/rust-v0.173.0">openai/codex released rust-v0.173.0</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#MCP`, `#Codex`, `#developer tooling`

---

<a id="item-tech-news-2"></a>
### [Claude Code v2.1.335 更新 MCP 与云端会话](https://github.com/anthropics/claude-code/releases/tag/v2.1.335) ⭐️ 7.0/10

**级别**: 核心必看

Claude Code v2.1.335 已发布，为付费计划用户新增 \`claude mcp add --web\`，可从终端将远程 MCP 服务器添加为 claude.ai connector。本次更新还让云会话加载仓库 \`.claude/skills\` 中的插件和 mods，并加入 \`/claude-api harness-audit\`，用于查找面向旧模型编写的 agent harness 代码，包括循环上限、子代理、上下文管理、注入提醒和 session-start 代码，并提出 diff 修复建议。命令体验方面，\`/model\`、\`/effort\`、\`/mcp\`、\`/advisor\`、\`/tui\` 和 \`/color\` 的参数支持 Tab 补全；在 \`/plugin\` 和 \`/config\` 菜单中，直接按 Enter 会执行已输入内容，只有用方向键选定某一行才运行该行。在全屏、非 VS Code、位于 Git 仓库且窗口宽度至少为 110 列的终端中，用户可点击回复或工具行中的文件路径，在聊天旁查看指定行；组织用户也可通过 \`/login\` 在 SSH 或无显示器的 Linux 环境中使用身份提供商完成 gateway 登录。

github · claude-code-publisher\[bot\] · 12月3日 00:17

**「相关机制与限制」** 这些入口面向 Claude Code 已有的 MCP 配置、插件与 mod hook、云会话和组织 gateway 工作流；\`--web\` 新增的是将远程 MCP 服务器注册为 claude.ai connector 的路径，而不是首次加入通用 MCP 支持。云会话加载仓库级 \`.claude/skills\` 后，mod 可以在 \`session.start\` hook 中调用 \`on\(\)\`，包括根据 fetch 或 MCP 调用结果注册 hook，但以 \`../\` 越出插件文件夹的路径调用会失败，并可能阻断 shell 命令。

**「开发者与管理员的实际影响」** 付费计划开发者现在可以直接从终端建立 claude.ai 的远程 MCP 连接，并可把 \`harness-audit\` 生成的 diff 作为升级旧模型适配代码的起点；组织管理员则可通过 \`claude plugin list --json\` 中的 \`requiredByOrganization\` 字段识别组织要求的插件。兼容性方面，云会话的 hook 作者需要将依赖保留在插件目录内；Windows Pro 和 Max 用户若将托管设置 \`disableWindowsBashCommandSplit\` 设为 \`true\`，工具收到的 Bash 命令会保持为一个参数，但过长的匹配命令可能失败。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.335">anthropics/claude-code released v2.1.335</a></li>

</ul>
</details>

**标签**: `#Claude Code`, `#MCP`, `#coding agents`, `#developer workflows`

---

<a id="item-tech-news-3"></a>
### [Ramp 分享 AI 编码代理与代码审查实践](https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai) ⭐️ 7.0/10

**级别**: 核心必看

《Pragmatic Engineer》的一篇实践深潜介绍了 Ramp 的 CTO 与应用 AI 负责人如何构建自有编码代理、自动化代码审查，并将内部 AI 工具转化为产品。文章聚焦这些工程工作流与产品化实践，但现有内容未披露具体实现、版本、采用规模或量化效果，因此无法据此判断其可复用程度和实际成效。

rss · The Pragmatic Engineer · 12月2日 16:56

**「既有的 AI 实践基础」** Ramp 并非从零开始采用生成式 AI；公司称，自创立以来已构建面向客户的 AI 工具，累计为客户节省逾 4 亿美元。此前《Pragmatic Engineer》对 Ramp AI 转型的报道还指出，Ramp 起初没有设立集中的 AI 团队，也没有强制工程师使用 AI 工具，因此此次对内部工程工具及其产品化的讨论，延续的是其从实际工作流中逐步沉淀 AI 能力的路径。

**「Inspect 开放早期访问」** Ramp 已将内部编码代理 Inspect 以早期访问形式开放：2026 年 10 月 27 日，团队可从 Slack、GitHub、Linear 或网页提交任务，由代理使用团队自身的开发环境生成经过视觉验证且已完成审查的 pull request。接入团队在采用前应核查远程沙箱的数据访问边界、上下文配置以及后端和前端验证覆盖；目前公开状态仍是 early access，而非普遍可用。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://newsletter.pragmaticengineer.com/p/how-ramp-builds-with-ai">How Ramp builds with AI</a></li>
<li><a href="https://ramp.com/blog/how-ramp-builds-customer-first-ai">How Ramp builds customer-first AI</a></li>
<li><a href="https://newsletter.pragmaticengineer.com/p/inside-ramps-ai-transformation">Inside Ramp &#x27;s AI Transformation</a></li>
<li><a href="https://newsletter.pragmaticengineer.com/p/why-ramp-built-inspect">Why Ramp built its own in-house coding agent, Inspect</a></li>
<li><a href="https://ramp.com/blog/introducing-inspect">Inspect by Ramp: The Collaborative Coding Agent</a></li>
<li><a href="https://builders.ramp.com/post/why-we-built-our-background-agent">Why We Built Our Own Background Agent — Ramp Builders Blog</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#automated code review`, `#AI engineering workflows`, `#developer tools`

---

<a id="item-tech-news-4"></a>
### [BAIR 发布 FrontierCS 2：48 项论文任务评测智能体](http://bair.berkeley.edu/blog//2026/12/02/fcs2/) ⭐️ 7.0/10

**级别**: 核心必看

BAIR 团队发布 FrontierCS 2，面向前沿编码智能体的端到端软件工程能力。该基准基于 48 篇已发表论文的代码仓库，移除核心贡献，并要求受测智能体在每项任务的五小时内补写缺失部分，同时全面超越作者原代码。所给材料未提供任务拆分、评分方法或模型实测结果，因此此次发布代表评测基准推出，而非已有智能体通过该基准。

rss · AI 热榜 · 12月2日 09:00

**「背景」** 理解“超越作者代码”的关键在于，原作者实现是同一论文仓库中的直接比较对象，评测因此关注智能体能否恢复被移除的研究贡献，而不只是生成相似代码。要将这类任务汇总成可比较的结果，还需明确通过标准、部分得分和失败判定，但这些规则未见于所给材料。

**「影响」** 研究团队和编码智能体开发者可利用这 48 项、五小时限时任务测试端到端研发能力。采用该基准前应核对完整任务集与评分规则；在这些细节和实测成绩尚未由所给材料说明的情况下，不宜据此给出模型排名或生产可靠性结论。

<details><summary>来源依据</summary>
<ul>
<li><a href="http://bair.berkeley.edu/blog//2026/12/02/fcs2/">BAIR 发布 FrontierCS 2 基准：智能体在 48 项任务中须超越论文作者代码</a></li>

</ul>
</details>

**标签**: `#coding agents`, `#AI benchmarks`, `#software engineering research`, `#FrontierCS 2`

---

<a id="item-tech-news-5"></a>
### [Ai2 发布 MolmoWeb 2 多规模开源网页智能体](https://allenai.org/blog/molmoweb2) ⭐️ 7.0/10

**级别**: 核心必看

Ai2 发布 MolmoWeb 2 视觉网页智能体系列，开放从 4B 到 27B 的三种模型规模，并同时提供模型权重、训练数据、训练代码和数据生成管线。发布方称该系列使用强化学习提升智能体的长程浏览能力。现有来源未提供基准评测、长程任务成绩、硬件需求或具体限制，因此无法据此判断三种规模的实际效果与适用边界。

rss · AI 热榜 · 12月2日 08:00

**「从首代 MolmoWeb 到 MolmoWeb 2」** 在 MolmoWeb 2 之前，Ai2 已推出首代 MolmoWeb；2026 年 3 月 25 日的报道将其描述为一款可本地运行的 8B 开源视觉网页智能体，其他报道确认它属于 Molmo 2 模型家族。MolmoWeb 2 延续这一技术路线，但将模型扩展至 4B 至 27B 的三种规模，并公开用于强化学习的训练数据、代码及数据生成管线。

**「开发者获得可训练的网页智能体资源」** 开发者可以利用公开权重、训练数据和代码构建或继续训练视觉网页智能体，并从 4B 至 27B 的三种规模中选择；不过在确定部署方案前，仍需补充评测结果、硬件门槛和已知限制，不能仅凭发布方对长程浏览能力的表述作出判断。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://allenai.org/blog/molmoweb2">Ai2 发布 MolmoWeb 2 开源视觉网页智能体系列，用 RL 提升长程浏览能力</a></li>
<li><a href="https://juejin.cn/post/7621066680340398123">Ai 2 推出 MolmoWeb ...</a></li>
<li><a href="https://www.msn.com/zh-cn/%E6%8A%80%E6%9C%AF/%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD/allen-ai%E5%8F%91%E5%B8%83%E5%BC%80%E6%BA%90%E7%BD%91%E7%BB%9C%E6%99%BA%E8%83%BD%E4%BD%93molmoweb/ar-AA1ZXH2X">Allen AI 发 布 开 源 网 络 智 能 体 MolmoWeb</a></li>

</ul>
</details>

**标签**: `#web-agents`, `#open-source-models`, `#reinforcement-learning`, `#multimodal-agents`

---

<a id="item-tech-news-6"></a>
### [Mistral Cloud 上线 GLM-5.4：支持 1M token 与图像输入](https://mistral.ai/news/glm-5-4/) ⭐️ 7.0/10

**级别**: 核心必看

Mistral Cloud 已在 GLM-5.4 发布当天（day zero）上线 Z.ai 的旗舰编码与智能体模型 GLM-5.4，扩展了 Mistral Cloud 可用的模型选择。公告称该模型支持 1M token 上下文和图像输入，并基于 Z.ai 的 Loop Transformer 架构，具有 750B 激活参数；但公告尚未提供定价、API 细节、基准测试或集成指南。

rss · AI 热榜 · 12月2日 05:19

**「与 GLM-5 基座的关系」** 公告称，GLM-5.4 复用 GLM-5 基座的 28 层，通过两次迭代加深推理而不再增加参数，因此这次更新被描述为基于既有 GLM-5 架构的模型演进，而非另列一套基础架构。

**「对开发者的直接影响」** 编码和智能体开发者现在可以把 GLM-5.4 作为 Mistral Cloud 的 day-zero 模型选项，评估其 1M token 上下文与图像输入是否适合现有工作流；实际接入前仍需确认公告未说明的 API 兼容性、价格和集成步骤。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://mistral.ai/news/glm-5-4/">GLM-5.4 零时差上线 Mistral Cloud，支持 1M token 上下文与图像输入</a></li>

</ul>
</details>

**标签**: `#GLM-5.4`, `#AI coding agents`, `#Mistral Cloud`, `#1M-token context`, `#multimodal models`

---

### 更多动态

<a id="item-tech-news-7"></a>
#### [GameMaker 采用 Godot 的 AI 贡献规则](https://gamemaker.io/en/blog/gamemaker-ai-contributions) ⭐️ 6.0/10

GameMaker 已将 AI 贡献政策与 Godot 的规则对齐，面向使用 AI 或编码代理提交 PR 的开发者明确可接受与不可接受的工作方式。一名社区评论者转述，Godot 的条款是“不得使用 AI 生成实质性代码片段”，并设有约 15 行限制。此次变化属于贡献治理调整，并非 GameMaker 发布新的 AI 工具或编码代理功能；现有材料未包含原文条款，例外、披露要求和执行细节仍无法确认。

hackernews · ivorius · 12月2日 14:48 · [社区讨论](https://news.ycombinator.com/item?id=50729675)

<a id="item-tech-news-8"></a>
#### [Claude Code 技能预加载 PR diff](https://x.com/adocomplete/status/2128161673454489903) ⭐️ 6.0/10

Anthropic 开发者关系人员 Ado 在 Advent of Claude 2026 第二天演示了一项 Claude Code 技能技巧：在 SKILL.md 中写入动态 shell 命令 \!\`gh pr diff\`，技能加载时就会先获取真实的 PR diff，再由 Claude 读取。该做法面向让编码代理预先掌握拉取请求变更的工作流，可省去随后请求“让我看看 diff”所需的一轮交互等待。来源将其作为技巧介绍，未说明这是新版本中的正式发布功能，也未交代具体适用环境或限制。

rss · AI 热榜 · 12月2日 16:17

<a id="item-tech-news-9"></a>
#### [云服务商发布首个万亿参数开源模型](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247958000&amp;idx=1&amp;sn=6e4f5c669ad8fafcecec7d918e6ae9d5) ⭐️ 5.0/10

一家头部云计算服务商发布其首个开源大模型，面向关注私有化部署的开发者与企业用户。据源文声称，该模型规模达万亿参数，推理吞吐量可达 2,200 Token/s；但材料未提供模型名称、权重获取方式、许可证、上下文长度、评测结果或硬件要求，因此相关数字尚不足以形成可直接复现的性能判断。

rss · 量子位 · 12月2日 02:45

<a id="item-tech-news-10"></a>
#### [GitHub 谈 AI 代码安全分析](https://blog.github.com/security/application-security/how-do-you-build-securely-when-ai-is-writing-more-of-the-code/) ⭐️ 4.0/10

GitHub 发布文章，说明其在更多代码由 AI 编写的背景下，如何将静态安全分析与 AI 驱动的安全分析结合到开发者的工作流程中。GitHub 强调，这套方式仍需开发者判断安全风险；但现有摘要未提供具体产品、版本、检测规则、性能数据或部署条件，因此无法确认其实际能力或效果。

rss · GitHub AI &amp; ML · 12月2日 18:30
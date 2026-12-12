---
layout: default
title: "Horizon 每日速递：2026-12-12"
description: "AI 精选的技术与研究日报"
date: 2026-12-12
lang: zh
locale: zh-CN
---

> 从 69 条内容中筛选出 13 条重要资讯。

---

**科技新闻**
1. [OpenCode Rust 终端客户端预览版 6 发布](#item-tech-news-1) ⭐️ 7.0/10
2. [Pydantic AI v2.81.0 增强沙箱、会话检索与权限控制](#item-tech-news-2) ⭐️ 7.0/10
3. [扩展进化策略：无需反向传播的 LLM 微调](#item-tech-news-3) ⭐️ 7.0/10
4. [GPT-6.3 Astra 发布：用量增至 3 倍，API 提速 25%](#item-tech-news-4) ⭐️ 7.0/10
5. [orjson 曝出未修复的严重漏洞](#item-tech-news-5) ⭐️ 7.0/10
6. [Claude Code 启用内置 computer-use MCP](#item-tech-news-6) ⭐️ 7.0/10
7. [商汤开源 SenseNova-Realita 流式音视频模型](#item-tech-news-7) ⭐️ 7.0/10
8. [Radius 为 Pi 编码代理生态推出模型 token 服务](#item-tech-news-8) ⭐️ 6.0/10
9. [Anthropic 演示 Claude 后台电脑操作](#item-tech-news-9) ⭐️ 6.0/10
10. [Thinking Machines Lab 开源 Inkling 2 Mini Base](#item-tech-news-10) ⭐️ 6.0/10
11. [Kimi Work 接入 30+ 办公插件，支持跨软件任务协助与技能录制](#item-tech-news-11) ⭐️ 6.0/10
12. [OpenFace：面向开发者的开放模型永久归档提案](#item-tech-news-12) ⭐️ 4.0/10
13. [Crush v1.0.0 终端 AI 编程代理发布](#item-tech-news-13) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenCode Rust 终端客户端预览版 6 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.6) ⭐️ 7.0/10

**级别**: 核心必看

OpenCode 发布由 Rust 编写的终端客户端 opencode-native 0.1.0-preview.6；它与 opencode TUI 使用同一服务器，安装包内置 opencode 2.5.1。新版将子代理、Shell、脚本和终端整合为四标签浮动弹窗，改进嵌套会话面包屑、任意深度子代理的权限请求上提、实时筛选及双击 Ctrl+D 停止子会话，并修复滚动空白和突发 token 投递时 tok/s 飙升等问题。发布说明称目前仅在 Linux x64 上实际运行验证，macOS、Windows 和 Linux arm64 构建尚未试用，且不提供 Alpine 等 musl Linux 版本。

github · github-actions\[bot\] · 12月11日 19:49

**「客户端与服务器架构」** OpenCode 原有终端界面是 \`opencode\` TUI，而 \`opencode-native\` 是新增的 Rust 终端客户端，并非另一套独立代理后端。发布说明将本次版本与 \`0.1.0-preview.5\` 对比，并明确两者都捆绑 \`opencode 2.5.1\`；该客户端继续与 TUI 共用会话、设置和后台服务器。

**「升级与兼容注意事项」** 已有 preview.5 的用户可运行 opencode-native update 原地升级，但应先将独立安装的 opencode 更新至 v2.5.1 或更高版本，并关闭此前打开的窗口；opencode-native 客户端及其所需服务器必须保留在同一目录。若现有 opencode 版本较旧，客户端会使用自己的服务器版本重启后台服务；会话仍可继续，但模型可能重复已完成的步骤，导致命令执行两次。从 preview.1 至 preview.4 升级的用户首次需手动解压 preview.6，以获得内置更新器。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.6">anomalyco/opencode released cli-rs-v0.1.0-preview.6</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#OpenCode`, `#developer tools`, `#Rust`, `#subagent orchestration`

---

<a id="item-tech-news-2"></a>
### [Pydantic AI v2.81.0 增强沙箱、会话检索与权限控制](https://github.com/pydantic/pydantic-ai/releases/tag/v2.81.0) ⭐️ 7.0/10

**级别**: 核心必看

Pydantic AI v2.81.0 已发布，面向使用 Pax 和 agent harness 的开发者，新增 BedrockAgentCoreSandbox，可将 Coder、Shell、FileSystem 及其他 harness 能力放入 Amazon Bedrock AgentCore Code Interpreter 会话运行。会话检索方面，ConversationSearch 现在可使用 SearchableHistorySource 搜索自身索引，并新增基于 SQLite FTS5 的 SqliteIndexedHistorySource。权限与运行控制方面，workspace.untrusted\_paths 可让受信 Pax 目录中的 vendored code 和 git submodule 不获授权，harness 的 protected\_paths 会在代理改动 Pax 自身设置且超出 /permissions full 时先行询问；Pax stock agent 还可通过 ReportToolErrors 向模型报告工具异常，并公开完整 idle check，供监督器安全重启会话。所提供的发布说明在末尾被截断，因此无法据此确认该版本的完整改动范围。

github · dsfaccini · 12月11日 18:51

**「Pydantic AI v2 的架构背景」** Pydantic AI v2 于 2026 年 6 月发布，官方将其描述为以 capabilities、精简核心和 Harness 扩展代理能力的一代；Pydantic AI v1 则在此前一年的 9 月发布。官方还称，自 v1 发布以来已推出 100 多个版本且未破坏代码兼容性，因此 v2.81.0 是既有 v2 代理框架上的增量更新，而不是一次 v1→v2 的代际迁移。

**「升级影响」** 升级团队应检查 Pax 脚本和运维入口：\`clai\` 已被弃用，Pax 的 \`/sandbox\` 已更名为 \`/workspace\`，Web 端的 \`/workspace DIR\` 已改为 \`/cd DIR\`；需要云端隔离执行或持久化会话检索时，则可分别采用 BedrockAgentCoreSandbox 和基于 FTS5 的 SqliteIndexedHistorySource。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/pydantic/pydantic-ai/releases/tag/v2.81.0">pydantic/pydantic-ai released v2.81.0</a></li>
<li><a href="https://pydantic.dev/articles/pydantic-ai-v2">Pydantic AI v2: capabilities, a leaner core, and the Harness</a></li>

</ul>
</details>

**标签**: `#pydantic-ai`, `#coding-agents`, `#agent-sandboxing`, `#tool-error-handling`, `#conversation-search`

---

<a id="item-tech-news-3"></a>
### [扩展进化策略：无需反向传播的 LLM 微调](https://arxiv.org/abs/2509.24372) ⭐️ 7.0/10

**级别**: 核心必看

2025 年 9 月提交的 arXiv 论文 2509.24372 提出将进化策略扩展到 LLM 微调，作为无需反向传播的强化学习替代方案，并配套开源了 es-at-scale 实现。该方法通过并行采样和评估参数扰动来寻找改进方向，但现有材料不足以核验论文摘要中的定量结论。论文也未报告训练硬件、显存、互联需求或最少并行扰动数，因此目前应视为可复现的研究方案，而非已经证实的成本优势。

hackernews · mrkn1 · 12月11日 17:12 · [社区讨论](https://news.ycombinator.com/item?id=50855968)

**「研究背景」** 进化策略（ES）不依赖反向传播，而是评估随机参数扰动下的任务奖励，并可并行运行候选解，因此不同于通过梯度更新模型权重的强化学习训练路线；它过去曾在数百万参数模型上取得与强化学习相当的表现，但长期被认为难以扩展到现代 LLM 规模。该研究将 ES 推进到十亿参数级预训练 LLM 的全参数微调，并与 PPO、GRPO 等强化学习方法比较，由此把核心问题转向 ES 是否能在保留黑盒优化特点的同时扩展到 LLM 后训练。

**「对实践者的影响」** 对于选择 LLM 微调或智能体强化学习技术栈的团队，es-at-scale 提供了一条可测试的无反向传播路径；但在获得硬件与资源基准数据前，不宜据此假定其收敛更快或显存占用更低，而应实际测量计算量、并行规模和通信开销。

**「社区争论」** 评论者认为进化策略更适合已接近目标解的微调而非预训练，并推测它可能减少显存及非局部通信需求，但这些判断尚未得到硬件数据支持。一名评论者指出 ES 计算量较大却能并行执行，而其采用的 RL 可能需要更多轮次才能收敛；另有观点认为它与依靠采样构造梯度的智能体 RL 较为契合。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://arxiv.org/abs/2509.24372">Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning</a></li>
<li><a href="https://arxiv.org/pdf/2509.24372">Evolution Strategies at Scale : LLM Fine - Tuning Beyond ...</a></li>
<li><a href="https://github.com/VsonicV/es-at-scale">GitHub - VsonicV / es - at - scale : This repo contains the source code for...</a></li>

</ul>
</details>

**标签**: `#evolution-strategies`, `#llm-fine-tuning`, `#reinforcement-learning`, `#open-source`, `#ai-research`

---

<a id="item-tech-news-4"></a>
### [GPT-6.3 Astra 发布：用量增至 3 倍，API 提速 25%](https://simonwillison.net/2026/Dec/11/gpt-63-astra/) ⭐️ 7.0/10

**级别**: 核心必看

OpenAI 发布 GPT-6.3 Astra，并已推送至 ChatGPT、Codex 和 API；模型提供 105 万 Token 上下文，价格不变，ChatGPT Plus、Pro、Business 用户在同档位的可用量较 GPT-6.2 Astra 增至 3 倍，API 标准与快速模式的服务速度提高 25%。OpenAI 自报其在衡量 CLI 任务完成能力的 Terminal-Bench 4.1 上高于 Gemini 4 Neon 和 Claude Fable 5.2，每任务成本为 Fable 的十分之一。不过，文中引用的 Artificial Analysis 结果称 Fable 5.2 Max 仍领先 Astra Max 1 分；按其统计，Fable 每任务多用约 23 万个输出 Token，而 GPT-6.3 Astra 相比 GPT-6.2 Astra 的 2 分提升只增加约 4000 个输出 Token。Codex 和 API 还新增持久模式，可设置截止时间或让模型持续工作至任务完成，无需使用 /goal。

rss · Simon Willison · 12月11日 22:30

**「产品演进背景」** GPT-6 Astra 于 2026 年 9 月 4 日面向公众发布，GPT-6.2 Astra 与 GPT-6.2 Sol 则在 11 月 18 日推出；其中 Astra 分支主要面向代码、文档、演示文稿、表格和科学研究等要求较高的专业工作。GPT-6.3 Astra 是这一既有专业模型分支的后续版本，OpenAI 将其定位为处理“最困难工作”的新旗舰模型，因此此次相对于 6.2 的用量、速度和成本变化属于同系列升级，而非 GPT-6 系列首次发布。

**「实际影响」** 对 ChatGPT Plus、Pro、Business 用户，同档用量升至 GPT-6.2 Astra 的 3 倍，可直接扩大模型调用规模；API 用户则获得标准与快速模式各 25% 的速度提升。采用 Codex 或 API 持久模式前，团队应使用自身工作负载测试成本和成功率，因为 Terminal-Bench 4.1 的优势来自 OpenAI 自报，社区还提醒最长 24 小时的持续运行成本高且不一定更好。

**「社区反馈」** tedsanders 称早期用户认可 6.3 Astra 在写作清晰度、音视频处理、意图理解和“懒惰”方面的改进，但提醒持久模式费用高且并非总有益；glub 则批评缺少可读的推理轨迹或摘要，认为这会妨碍诊断和引导。senko 的单 HTML 小游戏测试中各家最新模型均已饱和，因此该测试能展示年度进步，却不能单独证明 Astra 领先。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://simonwillison.net/2026/Dec/11/gpt-63-astra/">GPT-6.3 Astra</a></li>
<li><a href="https://en.wikipedia.org/wiki/GPT_6_Astra">GPT 6 Astra</a></li>
<li><a href="https://openai.com/index/introducing-gpt-6-3-astra/">Introducing GPT ‑ 6 . 3 Astra | OpenAI</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#model releases`, `#Terminal-Bench`, `#AI model costs`

---

<a id="item-tech-news-5"></a>
### [orjson 曝出未修复的严重漏洞](https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/) ⭐️ 7.0/10

**级别**: 核心必看

\[Trail of Bits 报告\]\(...\)称...

rss · Simon Willison · 12月11日 08:30

**「漏洞涉及的两条处理路径」** 此次问题横跨 JSON 的序列化和解析两条路径：序列化不可信数据可导致任意代码执行，解析不可信 JSON 则可能造成 JSON 缓存投毒或改变应用读取的内容。Trail of Bits 与 OpenAI 团队独立发现了相关漏洞，并在各自的测试中演示了代码执行。

**「下游应用需排查依赖」** 影响不只出现在直接调用 orjson 的代码中：vLLM、AutoGPT、Streamlit 和 DSPy 等项目会把它带入依赖链，因此仅检查直接导入可能漏掉暴露面。对任何经由 orjson 处理不可信 JSON 的应用，团队应立即审计完整依赖清单，并将其视为代码执行和 JSON 缓存投毒风险；在上游补丁可用前，应移除该库或迁移到 Trail of Bits 提供的 meteorjson，并验证替换后的解析、序列化行为和接口兼容性。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/">Unpatched critical vulnerabilities in orjson</a></li>
<li><a href="https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/">Unpatched critical vulnerabilities in orjson - The Trail of Bits Blog</a></li>
<li><a href="https://gridthegrey.com/posts/unpatched-orjson-flaws-threaten-vllm-autogpt-supply-chain/">Unpatched orjson Flaws Threaten vLLM, AutoGPT Supply Chain</a></li>

</ul>
</details>

**标签**: `#orjson`, `#Python security`, `#supply-chain security`, `#AI coding agents`, `#vLLM`

---

<a id="item-tech-news-6"></a>
### [Claude Code 启用内置 computer-use MCP](https://x.com/adocomplete/status/2131464040316805185) ⭐️ 7.0/10

**级别**: 核心必看

据 Ado Kukic 介绍，Claude Code 内置了一个默认关闭的 computer-use MCP 服务器，面向需要代理操作桌面界面的用户。用户可在 Claude Code 中运行 /mcp 启用 computer-use，并授予辅助功能与屏幕录制权限。原帖说明其调用顺序为 computer-use MCP 服务器优先，其次是 Bash、Chrome，最后才进行直接的屏幕操作；这一顺序属于发帖者给出的操作说明，原帖未附验证数据或实现细节。

rss · AI 热榜 · 12月11日 19:00

**「MCP 的作用」** Claude Code 官方文档将 MCP（Model Context Protocol）定义为一种用于 AI 工具集成的开源标准，Claude Code 可通过 MCP 服务器访问内置工具集之外的外部工具和数据源，例如控制网络浏览器、查询数据库或搜索问题跟踪器。computer-use MCP 服务器就是这种扩展机制的一个具体实例。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://x.com/adocomplete/status/2131464040316805185">Anthropic 员工讲解 Claude Code 内置 computer-use MCP 服务器的开启与调用顺序</a></li>
<li><a href="https://code.claude.com/docs/zh-CN/mcp-quickstart">连接到 MCP 服务器 - Claude Code Docs</a></li>
<li><a href="https://code.claude.com/docs/zh-CN/mcp">通过 MCP 将 Claude Code 连接到工具</a></li>

</ul>
</details>

**标签**: `#Claude Code`, `#MCP`, `#computer use`, `#coding agents`, `#AI workflows`

---

<a id="item-tech-news-7"></a>
### [商汤开源 SenseNova-Realita 流式音视频模型](https://x.com/SenseTime_AI/status/2131413943986065633) ⭐️ 7.0/10

**级别**: 核心必看

商汤宣布开源流式音视频模型 SenseNova-Realita，可在视频生成过程中通过文本提示进行导演式干预，约每 0.7 秒改变角色的动作、姿态或表情。官方称模型单次初始化后可连续生成 24 小时以上，且测试期间未出现画面漂移；基于 LightX2V，在 8×RTX 5090 上实现 768p、25.34 fps，在 4×RTX 5090 上实现 544p、27.77 fps。当前公开信息仅为简短官方社媒摘要，尚未提供代码仓库地址、许可证、模型架构细节或独立验证，实际可用性及部署条件仍待确认。

rss · AI 热榜 · 12月11日 15:40

**「实时交互数字人的输入模式」** 理解这次发布的背景，关键在于 SenseNova-Realita 面向的是实时交互数字人，而不只是离线生成一段音视频。官方产品页显示，在给定一张参考图像后，模型支持文生音视频、音频驱动视频，以及由文本指定台词、参考音频控制音色的生成模式；商汤同期还发布了面向企业的实时视频交互 API。

**「托管运行与 GPU 选型」** SenseNova-Realita V1.0 已出现在 Hugging Face，开发者可使用该平台的托管算力运行模型，因此现在能以较低基础设施投入开展试用。硬件规划仍需按分辨率匹配卡数：商汤给出的 4×RTX 5090 配置为 544p、27.77 fps，8×RTX 5090 配置为 768p、25.34 fps；以 768p 为目标的团队不应把 4 卡结果当作同档替代，上述帧率也仍是厂商测试值而非独立复现。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://x.com/SenseTime_AI/status/2131413943986065633">商汤开源流式音视频模型 SenseNova-Realita</a></li>
<li><a href="https://www.sensenova.cn/realita">SenseNova-Realita</a></li>
<li><a href="https://www.sensetime.com/cn/news/sensenova-realita-open-source-api-20261211-1238">SenseNova Realita 开源发布：边生成边换动作，单次生成可达24小时，...</a></li>
<li><a href="https://huggingface.co/sensenova/SenseNova-Realita-V1.0">sensenova/ SenseNova - Realita -V1.0 · Hugging Face</a></li>

</ul>
</details>

**标签**: `#流式音视频生成`, `#开源模型`, `#实时文本控制`, `#GPU部署`

---

### 更多动态

<a id="item-tech-news-8"></a>
#### [Radius 为 Pi 编码代理生态推出模型 token 服务](https://earendil.com/posts/radius/) ⭐️ 6.0/10

Radius 已上线面向 Pi 编码代理生态的模型 token 购买服务，主要服务于在 Pi 上构建代理的开发者，以及原本就在支付 API 价格的用户。帖子介绍 token 可按模型标价或低于标价提供，销售收益可持续支持 Pi 的开源工具，并与 Pi harness 集成；这些价格与资金安排属于项目方陈述，现有材料未列出完整模型、API 兼容性或实际费率。

hackernews · soheilpro · 12月11日 14:57 · [社区讨论](https://news.ycombinator.com/item?id=50853931)

<a id="item-tech-news-9"></a>
#### [Anthropic 演示 Claude 后台电脑操作](https://x.com/adocomplete/status/2131479138028392622) ⭐️ 6.0/10

Anthropic 的 Ado Kukic 在“Advent of Claude 2026”第 11 天演示了 Background computer use：在 macOS 15 及以上版本中，Claude 可在后台窗口操作桌面应用，同时不干扰前台的指针和键盘。演示设定还要求 Claude 在接触每个新应用前征得用户同意。当前材料仅为演示，未说明支持范围、接入方式、API 支持或具体工作流，因此不能视为该能力已经普遍发布。

rss · AI 热榜 · 12月11日 20:00

<a id="item-tech-news-10"></a>
#### [Thinking Machines Lab 开源 Inkling 2 Mini Base](https://thinkingmachines.ai/news/inkling-2-mini-base/) ⭐️ 6.0/10

Thinking Machines Lab 发布了 Inkling 2 Mini Base，这是 Inkling 2 Mini 在后训练之前的基础检查点。其预训练权重以 Apache 2.0 许可证在 Hugging Face 开放，开发者也可在 Tinker 上进行采样或 LoRA 微调。公告未披露模型规模、上下文长度、评测结果以及硬件和成本信息，因此目前无法据此判断其能力或实际使用门槛。

rss · AI 热榜 · 12月11日 07:00

<a id="item-tech-news-11"></a>
#### [Kimi Work 接入 30+ 办公插件，支持跨软件任务协助与技能录制](https://mp.weixin.qq.com/s/pgfP5gkIJ6WELo2gz0QeDQ) ⭐️ 6.0/10

月之暗面宣布 Kimi Work 接入 30+ 款办公插件，覆盖飞书、钉钉、企业微信、腾讯会议、WPS 云文档、百度网盘、Notion、邮箱等。用户完成授权后，Kimi Work 可跨这些软件协助完成查项目进展、梳理客户邮件、准备会前材料等任务。公告标题同时提到上线的技能录制功能，但原文所给内容未展开其具体形态、触发方式或适用场景。

rss · AI 热榜 · 12月11日 05:00

<a id="item-tech-news-12"></a>
#### [OpenFace：面向开发者的开放模型永久归档提案](https://openface.co/) ⭐️ 4.0/10

OpenFace 公布了一项面向开发者的永久归档提案，目标是保存和发现开放 AI 模型。现有材料没有给出首批收录清单，也未说明模型格式、许可证、来源追踪、哈希校验、搜索筛选或实际上线状态，因此尚不能判断该仓库目前提供多大范围的可用能力。项目提出将模型归档作为独立服务，但其技术实现和实际开发者价值仍未得到材料支持。

hackernews · RachelF · 12月11日 08:57 · [社区讨论](https://news.ycombinator.com/item?id=50850418)

<a id="item-tech-news-13"></a>
#### [Crush v1.0.0 终端 AI 编程代理发布](https://github.com/charmbracelet/crush/releases/tag/v1.0.0) ⭐️ 4.0/10

CharmBracelet 发布了 Crush v1.0.0，这是其开源终端 AI 编程代理的主版本，面向希望在命令行工作流中使用 AI 编程代理的开发者。当前提供的来源仅包含该版本发布页与项目仓库链接，没有列出变更日志、新功能、模型或提供商要求、平台兼容性、升级限制或性能数据，因此无法据此判断此次主版本更新具体改善了什么，也无法验证相对于 Claude Code、OpenCode 等工具的实际差异。

hackernews · andreynering · 12月11日 18:05 · [社区讨论](https://news.ycombinator.com/item?id=50856699)
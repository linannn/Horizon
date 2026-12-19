---
layout: default
title: "Horizon 每日速递：2026-12-19"
description: "AI 精选的技术与研究日报"
date: 2026-12-19
lang: zh
locale: zh-CN
---

> 从 77 条内容中筛选出 13 条重要资讯。

---

**科技新闻**
1. [Mastra Core 1.91.0 更新桌面自动化与令牌恢复](#item-tech-news-1) ⭐️ 8.0/10
2. [Anthropic Rattle 解析器的三个缺陷](#item-tech-news-2) ⭐️ 7.0/10
3. [chonk.cpp v1.1 优化 RTX 3090 上的 95B 推理](#item-tech-news-3) ⭐️ 7.0/10
4. [GPT‑Live‑1.2 加入全双工视频](#item-tech-news-4) ⭐️ 7.0/10
5. [Anthropic 发布 Rattle 精化验证研究语言](#item-tech-news-5) ⭐️ 7.0/10
6. [Meta 发布 Muse Glimmer 1.5 30B 多模态模型](#item-tech-news-6) ⭐️ 7.0/10
7. [Hermes Mobile 发布，移动订阅溢价约 50%](#item-tech-news-7) ⭐️ 6.0/10
8. [Claude Code 本地规划与云端执行工作流](#item-tech-news-8) ⭐️ 6.0/10
9. [OpenAI 测量 Codex 研究决策中的人类监督](#item-tech-news-9) ⭐️ 6.0/10
10. [TinkerBench 用 20 项任务评测 Agent 微调能力](#item-tech-news-10) ⭐️ 6.0/10
11. [Databricks 开源 Unity Ontology 上下文层](#item-tech-news-11) ⭐️ 4.0/10
12. [Meta 开放 Muse Realtime Voice 语音模型](#item-tech-news-12) ⭐️ 4.0/10
13. [Arena 限时开放 GPT-6.3 Astra \(Medium\) 的 Direct Mode 测试](#item-tech-news-13) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Mastra Core 1.91.0 更新桌面自动化与令牌恢复](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.91.0) ⭐️ 8.0/10

**级别**: 核心必看

Mastra 已发布 \`@mastra/core@1.91.0\`，为代理开发者加入基于无障碍树的 Linux 桌面控制、知识导入回读和多副本绑定令牌恢复。\`SandboxComputer\` 新增可选 \`accessibility\` 部件，可读取桌面控件树并按 \`ref\` 执行操作；实验性 PlatformSandbox 桌面模板（\`Template\(\).desktop\(\)\` 与 \`computer: true\`）还提供截图、输入控制和 noVNC 查看链接。知识导入器可通过 \`ctx.items.lookup\(sourceIds\)\` 和 \`ctx.knowledge\` 读取绑定目标下的条目元数据、页面及活动并识别人工编辑，相关存储改动涵盖 \`@mastra/pg\` 和 \`@mastra/libsql\`；可信 broker 则可调用 \`vault.recoverBindingToken\(\)\` 复用当前会话令牌而不续期或轮换。Valkey Streams 现可配置删除 \`workflows\`、\`workflows-finish\` 的已确认事件，Redis Streams 取消订阅也不再等待阻塞式 \`XREADGROUP\`；同版还修复持久代理首条消息、事件式工作流结果和模型推理追踪字段等问题，并移除 \`@mastra/playground-ui\` 的 \`appearance\` 属性及相关组件，属于破坏性变更。

github · PaulieScanlon · 12月18日 11:00

**「背景」** 这些能力分别建立在 workspace sandbox 的 computer、宿主持有的知识读取 hooks，以及 vault 中带租约的绑定会话之上。此前桌面操作主要依赖像素，知识导入器缺少写入后的只读回查，多副本 broker 续期共享令牌时还可能使彼此的令牌失效。此次发布是在这些既有机制上增加可选接口，并修复事件流与运行结果的一致性问题。

**「升级影响」** 升级 \`@mastra/playground-ui\` 的代码需移除对 \`appearance\`、\`ActivityAppearanceProvider\`、\`ActivityAppearance\`、\`AgentChatFeatures.activityAppearance\` 和 \`ActivitySpacer\` 的引用，因为内联外观现已成为唯一呈现方式。知识回读是可选能力：宿主未实现 \`readItems\` 和 \`readKnowledge\` 时，相关成员保持 \`undefined\`，升级前写入的条目也要到下一次 \`upsert\` 后才建立正文基线。\`vault.recoverBindingToken\(\)\` 面向共享存储的可信多副本 broker；租约过期时它返回 \`null\`，调用方应再执行 \`renew\(\)\`，而绑定被撤销或会话完整性校验失败时会抛出错误。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.91.0">mastra-ai/mastra released @mastra/core@1.91.0</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#Mastra`, `#desktop automation`, `#accessibility API`, `#agent infrastructure`

---

<a id="item-tech-news-2"></a>
### [Anthropic Rattle 解析器的三个缺陷](https://modulovalue.com/blog/bugs-in-a-verified-parser/) ⭐️ 7.0/10

**级别**: 核心必看

这篇技术审计披露了 Anthropic Rattle 解析器的三个缺陷，重点检验形式化验证结论能够覆盖到哪里。分析指出，Rattle 的表面语言尚无已定义语义，解析器等可信前端环节的错误不能仅靠其他组件的验证结果排除。对依赖 Rattle 的开发者而言，这意味着“已形式验证”不等于整个解析与执行链路都正确；现有材料未说明三个缺陷各自的触发条件、修复状态或受影响版本。

hackernews · modulovalue · 12月18日 23:17 · [社区讨论](https://news.ycombinator.com/item?id=50958822)

**「验证结论的适用前提」** Rattle 是 Anthropic 以研究预览形式推出的 Rust 风格语言，其解析器的契约与证明使用 AnTT 编写。理解“已验证”的前提是：证明复盖解析器实现是否符合既定规格，而规格本身是否符合语言设计者的预期仍需另行判断；这正是此次三项语法问题暴露出的边界。

**「解析器仍需独立验证」** 采用 Rattle 的开发者不能把形式验证证书当作解析器无误的保证，应将这三个缺陷纳入回归测试，并另行检查输入语义是否符预期。由于材料未提供修复版本或规避方案，目前无法假定升级即可消除相关风险。

**「规格正确性不等于意图正确」** 评论者 olaird25 认为，软件形式化验证的规格可能包含数千行定义、众多边界情况和部分主观选择，因此规格本身也可能出错；tgma 则指出，如果规格与实现一样由模型生成，再让二者相互验证，更接近冗余校验而非对真实意图的形式化证明。pastel8739 引述 Rattle README 称，该项目已明确承认表面语言尚无定义语义，并将前端编译环节视为可信部分，另设已知前端缺陷说明。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://modulovalue.com/blog/bugs-in-a-verified-parser/">Three bugs in Anthropic&#x27;s verified Rattle parser</a></li>
<li><a href="https://www.archyde.com/anthropic-releases-formally-verified-rattle-parser-with-three-specification-bugs/">Anthropic Releases Formally Verified Rattle Parser ... - Archyde</a></li>

</ul>
</details>

**标签**: `#anthropic-rattle`, `#formal-verification`, `#parser-correctness`, `#ai-coding-tools`

---

<a id="item-tech-news-3"></a>
### [chonk.cpp v1.1 优化 RTX 3090 上的 95B 推理](https://github.com/V3sr/chonk.cpp) ⭐️ 7.0/10

**级别**: 核心必看

chonk.cpp 作者推送了 v1.1，针对在单张 RTX 3090 上运行 95B 的 Mistral 5 Nano：在 32K、Q8\_0、MTP-2 配置下，prefill 从 412.51 提升至 1,625.37 tok/s，decode 从 67.63 提升至 79.33 tok/s。项目标题另报 107.9 tok/s，但未提供足以核对该数值的完整配置。作者的基准提示由重复段落和记录编号变化的 Python 函数组成，因此这些速度只代表该工作负载。

hackernews · V3sr · 12月18日 19:57 · [社区讨论](https://news.ycombinator.com/item?id=50956530)

**「让 95B MoE 模型适配单张显卡」** Mistral 5 Nano 的 95B 参数采用 MoE 架构；chonk.cpp 修改 llama.cpp，加入 CUDA 热专家缓存、异步 PCIe 预取和 MTP-2 回滚，使 44.6 GiB 专家权重留在系统内存并流式送入 GPU。标题中的 107.9 tok/s 具体是单张 24GB RTX 3090 上，处理 4,096-token 提示后生成 128 tokens 的中位 decode 速度；同一设置的提示读取速度为 576 tok/s，不能视为任意上下文或工作负载下的固定速度。

**「实际影响」** 这为配备 24GB 显存的开发者提供了在单张 RTX 3090 上运行 95B Mistral 5 Nano 的可复现实验方案；实际采用时应固定 chonk.cpp 版本、量化方式和上下文长度，并用真实提示复测，而不能把标题中的 107.9 tok/s 当作保证值。

**「社区反馈」** matsz 报告在 4090 上达到 70 tok/s，latentsea 报告在单张 R9700 上达到约 60 tok/s decode 和约 3.2k tok/s prefill，但这些均为社区自报，且未确认与作者的 32K、Q8\_0、MTP-2 配置一致。xrd 认为其速度高于自己在 24GB 显存中运行 Qwen3.8 和 Inkling-2-Mini（Q4）的体验，但质疑真实编码体验；brunoocto 则担心两张 16GB RTX 5060 Ti 加 64GB DDR5 仍不足以承载标称 95B 的模型。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/V3sr/chonk.cpp">Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B)</a></li>
<li><a href="https://news.hamidun.com/en/news/19841/mistral-5-nano-at-95b-runs-on-a-single-rtx-3090-at-107-9-tok">Mistral 5 Nano at 95B Runs on a Single RTX 3090 at 107.9 ...</a></li>

</ul>
</details>

**标签**: `#open-source inference`, `#local LLM deployment`, `#quantization`, `#RTX 3090`, `#Mistral 5 Nano`

---

<a id="item-tech-news-4"></a>
### [GPT‑Live‑1.2 加入全双工视频](https://openai.com/index/introducing-gpt-live-1-2/) ⭐️ 7.0/10

**级别**: 核心必看

OpenAI 发布 GPT‑Live‑1.2，称该语音模型原生支持“全双工视频”，可在持续观看视频流的同时听和说，并成为 Plus、Pro、Business 与 Enterprise 用户的 ChatGPT 默认语音模型。按现有材料，“全双工”描述的是视频输入与实时语音交互并行，并不等同于已明确支持双向视频输出；具体接口和编码兼容性仍需以官方接入文档为准。

hackernews · AI 热榜 · 12月18日 16:04 · [社区讨论](https://news.ycombinator.com/item?id=50953208)

**「从全双工语音到实时视觉」** GPT‑Live‑1 建立了可同时收听和说话的全双工音频架构。GPT‑Live‑1.2 在这一交互基础上加入实时视频能力，使代理能够在同一次会话中听、说并看。

**「MCP 代理可直接接入视频流」** 对构建 MCP 代理的开发者，一名社区用户称其自建 PS5 MCP 已能把完整的 H.264 游戏视频流直接接入 GPT‑Live‑1.2，区别于此前提取屏幕录制帧并结合快速规则模型、再按需调用 LLM 的处理方式。接入方应先验证目标接口是否接受所用视频编码，并确认并行能力是否仅覆盖视频输入与语音输出，而非生成或回传视频。

**「“全双工”含义与体验存在分歧」** 评论者对“全双工视频”的理解出现分歧：lacoolj 认为该说法并未包含同时发送和接收视频，lookeey 原本则理解为系统会生成真人形象的视频输出。mpeg 报告 H.264 游戏流已能在其 PS5 MCP 中使用，而 Lucasoato 认为 OpenAI 较新的实时语音模型对话自然度较早期版本有所下降；这两项均属个人实践体验，不能替代正式质量评测。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-live-1-2/">GPT‑Live‑1.2 with full-duplex video</a></li>

</ul>
</details>

**标签**: `#GPT Live 1.2`, `#full-duplex video`, `#MCP agents`, `#multimodal AI`

---

<a id="item-tech-news-5"></a>
### [Anthropic 发布 Rattle 精化验证研究语言](https://github.com/anthropics/rattle) ⭐️ 7.0/10

**级别**: 核心必看

Anthropic 已将 Rattle 开源，这是一款以精化验证为核心的研究语言及编译器，并以“早期研究制品”而非成熟产品发布，供开发者审查、试用和反馈。其公开内容围绕精化定理及验证适用条件展开；现有材料未提供版本号、稳定性承诺或独立验证结果，因此不能据此判断其已具备生产可用性。

hackernews · guybedo · 12月18日 16:15 · [社区讨论](https://news.ycombinator.com/item?id=50953345)

**「精化验证与代理编程」** 精化验证要求开发者用规格和定理明确说明程序应当满足的性质，再检查实现与这些性质之间的逻辑关系；依赖类型则让类型本身能够承载这类证明义务。Rattle 的官方仓库将其描述为一种 Rust 风格、依赖类型语言，并把项目目标设为验证通用程序直至目标处理器上可执行文件的字节；Hacker News 的相关讨论则将其动机概括为：AI 代理接到非正式指令时会自行补全缺口，而形式化语言可让“正确”变得可精确表述。上述内容说明了 Rattle 试图解决的问题及其设计目标，并不代表其端到端验证能力已获独立验证。

**「适用性仍需审查」** 对希望研究或试验精化验证的开发者，Rattle 提供了可检查、可试用的语言与编译器实现；不过，在评估其能否用于实际程序前，仍需核对精化定理的假设和支持边界，不能将“开源研究语言”的定位等同于成熟验证工具的替代方案。

**「文档与可理解性引发质疑」** Rattle 的创建者在 Hacker News 说明，此次公开是为了分享语言思路、回答问题并征集反馈。John Bender 称，README 在引导读者评估精化定理时，没有清楚说明公平性假设属于强公平还是弱公平，而是罗列零散的“不支持”案例，导致验证方法的适用性难以判断；另一位评论者则提出，AI 时代的新语言还需要把“人类可理解性”单独作为一项设计支柱，以降低采用阻力。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/anthropics/rattle">Anthropic&#x27;s Rattle Language</a></li>
<li><a href="https://news.ycombinator.com/item?id=50953345">Anthropic &#x27;s Rattle Language | Hacker News</a></li>

</ul>
</details>

**标签**: `#ai-coding`, `#programming-languages`, `#formal-verification`, `#developer-tools`, `#anthropic`

---

<a id="item-tech-news-6"></a>
### [Meta 发布 Muse Glimmer 1.5 30B 多模态模型](https://research.meta.ai/blog/muse-glimmer-1-5) ⭐️ 7.0/10

**级别**: 核心必看

Meta 已发布 30B 参数的稠密多模态模型 Muse Glimmer 1.5，并以 Apache 2.0 开放权重。Meta 称该模型可在单张消费级 GPU 上运行，面向 Agentic 和编码任务，并达到此前需要数千亿参数模型才有的水平；这些性能结论来自官方，摘要未提供独立测量。发布信息也未披露具体 GPU 型号、最低显存、量化方式、推理框架要求或基准测试方法。

rss · AI 热榜 · 12月18日 07:00

**「从 Muse Spark 到本地 Agent 模型」** Muse Glimmer 延续了 Meta 将 30B 模型用于设备端 Agent 的技术路线；官方文档称该模型由 Muse Spark 蒸馏而来，可通过开放权重读取文本和图像。Meta Research 于 2026 年 10 月 19 日发布的较早版本 Muse Glimmer 30B 已采用 Apache 2.0 许可，而 1.5 延续本地部署定位，官方称其为该系列“最强本地开放模型”，支持受支持的 GPU 和兼容的 Mac。

**「本地部署仍需核对硬件要求」** 对开发者而言，30B 稠密多模态模型的开放权重和单张消费级 GPU 运行方式，为本地编码与 Agent 应用提供了新的模型选项。实际选型前仍需确认所需显存、GPU 型号、精度或量化方案以及推理框架兼容性，现有信息不足以量化其部署成本或实际性能收益。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://research.meta.ai/blog/muse-glimmer-1-5">Meta 发布 30B 开源多模态模型 Muse Glimmer 1.5，单张消费级 GPU 可本地运行</a></li>
<li><a href="https://dev.meta.ai/docs/muse-glimmer">Muse Glimmer - Meta Model API</a></li>
<li><a href="https://dev.meta.ai/models/muse-glimmer">Muse Glimmer 1.5 | Meta</a></li>
<li><a href="https://ai.meta.com/research/publications/muse-glimmer-30b-an-on-device-agentic-model/">Muse Glimmer 30B: An On-Device Agentic Model | Research - AI ...</a></li>

</ul>
</details>

**标签**: `#开源AI模型`, `#多模态模型`, `#AI编码与Agent`, `#本地推理`, `#消费级GPU`

---

### 更多动态

<a id="item-tech-news-7"></a>
#### [Hermes Mobile 发布，移动订阅溢价约 50%](https://the-decoder.com/nous-research-launches-hermes-mobile-for-iphone-and-android-but-app-store-subscribers-pay-about-50-percent-more/) ⭐️ 6.0/10

Nous Research 已为开源 Hermes 智能体发布官方移动应用，支持 iPhone、iPad 和 Android。应用提供例程（routines）、语音对话以及多个智能体参与的群聊。报道同时指出，App Store 订阅费用约比网页订阅高 50%，这一加价幅度高于苹果通常的佣金水平。

rss · The Decoder · 12月18日 10:03

<a id="item-tech-news-8"></a>
#### [Claude Code 本地规划与云端执行工作流](https://x.com/adocomplete/status/2134000754390171915) ⭐️ 6.0/10

一名 Anthropic 员工分享了一套 Claude Code 混合式工作流：在本地规划并提交、推送计划，通过 \`--cloud\` 交给云端执行，再用 \`claude --teleport\` 将云端会话拉回本地手动收尾。该员工称，云端会话可以拉回本地，但正在运行的本地会话不能推送到云端；此工作流适用于 Pro、Max、Ultra、Team 和 Enterprise 席位。内容属于个人实践分享，并非 Claude Code 官方功能发布或完整技术文档。

rss · AI 热榜 · 12月18日 19:00

<a id="item-tech-news-9"></a>
#### [OpenAI 测量 Codex 研究决策中的人类监督](https://openai.com/index/human-oversight-of-ai-research) ⭐️ 6.0/10

OpenAI 发布内部调查报告，评估研究者对其 AI 智能体研究决策的监督与理解程度。研究分析了 4 月 1 日至 11 月 30 日的 150,000 个内部上下文窗口：Codex 作出的研究设计决策数量增长 16 倍，同期流量增长 8 倍，20% 的研究对话至少包含一个由智能体驱动的设计决策。现有摘要未披露监督成效、研究方法或可直接采用的工程做法，因此这些数据不能视为对人类监督质量或成效的独立验证。

rss · AI 热榜 · 12月18日 11:30

<a id="item-tech-news-10"></a>
#### [TinkerBench 用 20 项任务评测 Agent 微调能力](https://thinkingmachines.ai/news/tinkerbench/) ⭐️ 6.0/10

Thinking Machines Lab 与 Proximal 发布 TinkerBench，这是一套包含 20 个任务的基准，用于衡量 AI Agent 在 Tinker 平台上端到端微调模型的能力。评测重点是 Agent 的工具选择与工作流执行，而不只是最终模型回答；所给材料尚未列出任务构成、评分指标、基线结果或复现细节，因此目前不能据此确认 Agent 的能力排名。

rss · AI 热榜 · 12月18日 07:00

<a id="item-tech-news-11"></a>
#### [Databricks 开源 Unity Ontology 上下文层](https://latent.space/p/databricks-unity-ontology/) ⭐️ 4.0/10

Databricks 已开源 Unity Ontology，将其作为 Genie 企业智能体的上下文层向外部开发者开放。现有材料未提供具体实现、许可证、集成方式、能力边界或版本变更信息，因此暂时无法确认第三方兼容性及生产环境可用性。

rss · Latent Space · 12月18日 17:59

<a id="item-tech-news-12"></a>
#### [Meta 开放 Muse Realtime Voice 语音模型](https://the-decoder.com/metas-new-voice-model-keeps-talking-while-a-text-model-does-the-heavy-lifting/) ⭐️ 4.0/10

Meta 表示，开发人员现在可以使用 Muse Realtime Voice，这是其 AI 智能体 Muse 语音功能背后的语音模型。文章称，该模型可持续发声，同时由文本模型承担主要处理工作；但现有摘录未说明 API、集成方式、功能边界、定价或部署条件。

rss · The Decoder · 12月18日 11:05

<a id="item-tech-news-13"></a>
#### [Arena 限时开放 GPT-6.3 Astra \(Medium\) 的 Direct Mode 测试](https://x.com/arena/status/2134006040937337336) ⭐️ 4.0/10

Arena 宣布，用户现可在 Direct Mode 中限时测试 OpenAI 的 GPT-6.3 Astra \(Medium\)，测试窗口至 12 月 21 日上午 10 点（PT）。测试结束后，该模型仍将继续在 Battle 和 Agent Mode 中提供。公告未给出该模型的基准成绩、能力细节、定价或接入方式。

rss · AI 热榜 · 12月18日 19:21
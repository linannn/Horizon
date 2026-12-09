---
layout: default
title: "Horizon 每日速递：2026-12-09"
description: "AI 精选的技术与研究日报"
date: 2026-12-09
lang: zh
locale: zh-CN
---

> 从 97 条内容中筛选出 12 条重要资讯。

---

**科技新闻**
1. [Anthropic 发布 harness-audit 与 prompt-audit](#item-tech-news-1) ⭐️ 8.0/10
2. [OpenCode v2.4.6 增强多模态附件处理](#item-tech-news-2) ⭐️ 7.0/10
3. [OpenCode Rust CLI preview.3 优化大型会话内存](#item-tech-news-3) ⭐️ 7.0/10
4. [克努特谈 Claude 与编程方法论的未来](#item-tech-news-4) ⭐️ 7.0/10
5. [本地 LLM 编程：4 位量化模型的实用边界](#item-tech-news-5) ⭐️ 7.0/10
6. [Copilot Fusion 自动路由编码代理，成本据称降至三分之一](#item-tech-news-6) ⭐️ 7.0/10
7. [Earshot：将 4 位量化语音转文字模型带入浏览器](#item-tech-news-7) ⭐️ 7.0/10
8. [OpenRouter：Claude Skills 按需加载节省 91%–94% 输入 token](#item-tech-news-8) ⭐️ 7.0/10
9. [MiniMax Code 开源，官方称 Token 降低 57.1%](#item-tech-news-9) ⭐️ 7.0/10
10. [Apify CEO 探讨代理式商务的 API 预算](#item-tech-news-10) ⭐️ 6.0/10
11. [Anthropic 建议先验证简单代码再开发 AI 智能体](#item-tech-news-11) ⭐️ 6.0/10
12. [Claude Artifact 外部应用连接与权限控制](#item-tech-news-12) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Anthropic 发布 harness-audit 与 prompt-audit](https://claude.dev/blog/unhobbling-agent-harnesses/) ⭐️ 8.0/10

**级别**: 核心必看

Anthropic 在 Claude.dev 开发者博客中归纳了拖累 Claude agent harness 的反模式，包括验证仪式、冗余评审、推理脚手架、固定流程、狭窄工具、强制子智能体分工和过小 token 预算，并发布 harness-audit 与 prompt-audit 两个命令，分别用于检查 harness 与 prompt 设计。Anthropic 的 support-desk 基准显示，逐次工具调用评审会使单票成本上升约 89%，强制委派专家会使单票成本上升约 55%。这些增幅数据来自 Anthropic 自身公布的基准，并非独立测量结果。

rss · AI 热榜 · 12月8日 12:00

**「早期脚手架由兜底变负担」** 这里的 agent harness 指包裹模型的那层脚手架——系统提示、工具描述、固定流程与强制委派规则；Anthropic 说明这类结构原本是为能力较弱、需要额外约束的模型而设计的，随着 Claude 能力提升，它们反而成为成本与延迟的来源（tool-2-1）。本次发布的 harness-audit 与 prompt-audit 是放在 claude-api skill 中的两个命令，面向基于 Claude Platform 构建的自定义 harness，用于检查当前工作目录下的 prompts、工具描述与 skills（tool-1-3、tool-2-1）。另需注意，文中 support-desk 基准里的反模式是 Anthropic 自己植入的，据第三方摘要转述，Anthropic 将该基准定位为示例性说明而非自然场景下的实测结果（tool-2-2）。

**「为代理工作流提供可执行检查入口」** harness-audit 与 prompt-audit 为构建 Claude 编码代理的团队提供了分别检查代理编排和提示设计的具体入口。团队可优先审查会触发逐次工具调用评审、强制委派专家或设置过小 token 预算的配置，并在自身任务上复测成本，因为现有增幅数据仅来自 Anthropic 的 support-desk 基准。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://claude.dev/blog/unhobbling-agent-harnesses/">Anthropic 解析 Claude agent harness 反模式并发布 harness-audit 与 prompt-audit 审计命令</a></li>
<li><a href="https://daily.dev/posts/unhobbling-agent-harnesses-qsj5tcqa7">Unhobbling agent harnesses - daily.dev</a></li>

</ul>
</details>

**标签**: `#AI 编码代理`, `#Agent harness`, `#提示词工程`, `#开发者工具`

---

<a id="item-tech-news-2"></a>
### [OpenCode v2.4.6 增强多模态附件处理](https://github.com/anomalyco/opencode/releases/tag/v2.4.6) ⭐️ 7.0/10

**级别**: 核心必看

OpenCode v2.4.6 已发布，为使用该开源编码代理的开发者加入 Gemini 原生 API（\`generate-content\`、\`interactions\`）上的音视频读取、自动媒体恢复和 Desktop 附件提及。\`read\` 工具现可内联读取 15 种受支持的音视频格式，滚动媒体预算从 60 MiB/4 个片段降至 30 MiB/2 个片段，并按文件大小估算压缩开销；提供商因附件过多或请求体过大拒绝时，系统会先裁剪较旧的内联媒体，再回退到压缩。受密码保护的 PDF 会在发送前被拦截，Desktop 端则支持粘贴图片生成 \`@filename\` 标签、输入 \`@\` 查看带缩略图的附件列表以及 \`Alt+Click\` 插入提及。企业管理员还可将 \`experimental.server.pair\` 设为 \`deny\`，以禁用配对链接、配对会话、非回环请求和远程隧道启动而不影响本地访问；同一版本还移除了实验性的 \`model\_speeds\`、\`/speed\`、\`/fast\` 命令和速度选择器。

github · github-actions\[bot\] · 12月8日 06:21

**「功能边界」** 音视频读取并非面向所有提供商开放：这一版本只在 Gemini 原生路由上启用，并依赖对应的媒体限制与压缩估算。Desktop 的 \`@filename\` 是组合编辑器中的附件引用标记，而 \`experimental.server.pair\` 是管理员控制服务器配对与远程入口的托管策略项。

**「对用户与管理员的影响」** Gemini 原生路由用户可在 \`read\` 中直接处理 15 种音视频格式，自动裁剪与压缩回退也能降低会话因媒体数量或请求负载超限而中断的风险。Desktop 用户可以更准确地引用当前附件，企业管理员则能在保留本地访问的同时封堵远程入口；依赖实验性 \`model\_speeds\`、\`/speed\` 或 \`/fast\` 的流程需要调整，因为这些接口已在本版移除。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/anomalyco/opencode/releases/tag/v2.4.6">anomalyco/opencode released v2.4.6</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#open-source tools`, `#multimodal workflows`, `#developer productivity`

---

<a id="item-tech-news-3"></a>
### [OpenCode Rust CLI preview.3 优化大型会话内存](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.3) ⭐️ 7.0/10

**级别**: 核心必看

OpenCode 发布 opencode-native 0.1.0-preview.3，这是面向终端用户的 Rust 客户端；发布包同时包含 opencode 2.4.6 服务端，并可与现有 OpenCode 共享会话、设置和后台服务器。相较 preview.2，新版为活动会话加入有界历史窗口和后台转录逐出机制；发布说明称，在 25k 条消息的会话中按 Home 可于毫秒级跳到开头，重型多标签负载的闲置内存低于 100 MB。它还通过关闭动画时避免后台流式输出重绘、使用哈希缓存和延迟加载图像预览来减少 CPU 与内存占用，但仍属预览版本，仅在 Linux x64 上实际测试，macOS、Windows 和 Linux arm64 构建尚未试用。

github · github-actions\[bot\] · 12月8日 20:11

**「预览版的性能演进」** 上一版 0.1.0-preview.2 已通过仅挂载长列表视口附近的行、在 UI 线程外按显示尺寸解码图片与缩略图，以及释放关闭对话框、失败终端和闲置音效等资源，奠定这轮性能优化的基础。preview.3 延续同一方向，将改进范围从基础资源管理进一步延伸至长时间会话、后台标签和子代理转录的驻留管理。

**「升级与兼容性要求」** 现有 OpenCode 用户应先升级到 v2.4.6 或更高版本并关闭此前打开的 OpenCode 窗口；若仍运行旧版，新旧客户端会分别以各自版本重启后台服务器，工作会话虽然可以继续，但模型可能重复上一步并导致命令执行两次。opencode-native 与其内置的 opencode 2.4.6 必须保留在同一目录；Alpine 及其他 musl Linux 系统目前没有可用构建，而且 opencode-native 不会自行更新。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.3">anomalyco/opencode released cli-rs-v0.1.0-preview.3</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#OpenCode`, `#Rust CLI`, `#developer tooling`, `#preview release`

---

<a id="item-tech-news-4"></a>
### [克努特谈 Claude 与编程方法论的未来](https://www.lesswrong.com/posts/g4fRpj6S9joAhSkWk/donald-knuth-near-the-end) ⭐️ 7.0/10

**级别**: 核心必看

LessWrong 发布了一篇围绕唐纳德·克努特讲座“Claude and The Art of Computer Programming”的分析，讨论 Claude 将如何影响编程实践及软件工程方法论的未来。这是一篇专家观点解读，而非 Claude 新版本发布、功能上线或经独立测量的性能突破；现有材料也未给出讲座逐字稿、具体模型版本或对比数据，因此不能将其中的判断视为已验证的技术结论。

hackernews · encyclopedism · 12月8日 14:48 · [社区讨论](https://news.ycombinator.com/item?id=50809071)

**「讲座的历史脉络」** 这场讲座是唐纳德·克努特在 12 月 3 日发表的年度圣诞讲座，主题为大语言模型与《计算机程序设计艺术》的编程方法。克努特的讨论并非从 Claude 起步，而是追溯到 2022 年致斯蒂芬·沃尔弗拉姆的一封信，其中涉及一段由 GPT 生成的 MMIX 程序。

**「对 AI 编程决策的实际影响」** 对正在评估 AI 辅助编码的开发者与团队，这篇解读可用于讨论 Claude 对编程实践和方法论的影响，但不能据此决定选型、升级 Claude 或迁移现有代码，因为现有材料没有具体模型版本、基准测试、生产结果或兼容性说明。实际做法是将其作为方法论评审材料，并可结合 Stanford 免费公开的 Computer Musings 讲座录像核对原始论述，而不要把它视为 Claude 已获验证的工程能力提升。

**「评论区对 AI 编程的分歧」** 有评论者借“Claude Monet”作比喻，将克努特及其经典编程著作比作观察超现实主义等新艺术流派的老大师，承认新方法可能与传统实践不同但仍有价值。另一名评论者则提出更具警示性的设想：在人类编程接近尾声的情况下，AI 能力如何既能帮助解决大部分问题，又不至于削弱人类在解决问题中的主体性。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://www.lesswrong.com/posts/g4fRpj6S9joAhSkWk/donald-knuth-near-the-end">On Donald Knuth’s lecture “Claude and The Art of Computer Programming”</a></li>
<li><a href="https://blog.adafruit.com/2026/12/08/on-donald-knuths-lecture-claude-and-the-art-of-computer-programming/">On Donald Knuth’s lecture “Claude and The Art of Computer ...</a></li>
<li><a href="https://www-cs-faculty.stanford.edu/~knuth/musings.html">Don Knuth: Computer Musings</a></li>

</ul>
</details>

**标签**: `#AI coding`, `#Claude`, `#Donald Knuth`, `#software engineering`, `#programming methodology`

---

<a id="item-tech-news-5"></a>
### [本地 LLM 编程：4 位量化模型的实用边界](https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/) ⭐️ 7.0/10

**级别**: 核心必看

这组讨论的核心判断是，4 位量化的 35B/27B 级本地模型已能在消费级乃至约十年历史的硬件上承担实际代码生成，包括小众语言，并通过让更多上下文驻留显存来支持较长会话。该判断主要来自个人实践，而非正式基准或厂商发布数据；讨论同时强调，本地模型相对前沿 API 的实际收益取决于量化质量、人工审查和纠错负担。

hackernews · mpweiher · 12月8日 11:43 · [社区讨论](https://news.ycombinator.com/item?id=50806994)

**「本地编码工作流的技术构成」** 原报道把本地模型与前沿 API 的取舍放在 Qwen4 发布和跑分的背景下讨论。理解这一比较的技术前提是：本地编码工作流不只需要模型文件，还需要 Ollama、LM Studio 或 llama.cpp 等推理运行时、与 GPU 显存容量匹配的模型，以及通过本地 API 接入模型的编辑器或代理。

**「选型时需计入人工返工成本」** 开发者可尝试在旧硬件上使用 4 位 35B/27B 模型构建本地编码流程，但应将生成后所需的人工纠正和审查时间计入总成本，因为错误修正及漏审风险可能抵消本地运行或 API token 费用的优势。

**「评论者对经济性与可靠性存在分歧」** JamesLeonis 称 Qwen3.X 的 35B 和 27B 4 位量化版本是在十年旧硬件上生成小众语言代码的临界点，并认为较小的活跃 token 数有助于在显存中容纳更多上下文；jascha\_eng 则认为本地模型仍明显不及前沿模型，雇主愿意每月多花几百美元买回开发者的时间更划算。另一位评论者追问模型会在实施前主动提问还是直接实现后要求人工纠正，担心后者既耗时又容易遗漏问题。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/">Local LLM development is here?</a></li>
<li><a href="https://www.bodegaone.ai/blog/how-to-run-a-local-llm-for-coding">How to Run a Local LLM for Coding (2026 Guide) | Bodega One</a></li>

</ul>
</details>

**标签**: `#local LLMs`, `#AI coding`, `#model quantization`, `#developer workflows`

---

<a id="item-tech-news-6"></a>
### [Copilot Fusion 自动路由编码代理，成本据称降至三分之一](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) ⭐️ 7.0/10

**级别**: 核心必看

面向 GitHub Copilot 用户，Copilot Fusion 会在编码代理或模型之间自动选择执行路径，以减少人工配置并控制使用成本。GitHub 的博客文章称，该方案可把相关成本降至原来的三分之一，但现有材料未说明参与路由的具体代理或模型、适用套餐、成本统计口径及测试条件，因此这一数字属于厂商主张，而非独立测量结果。

hackernews · gmays · 12月8日 17:50 · [社区讨论](https://news.ycombinator.com/item?id=50811663)

**「运行时模型路由与编排」** GitHub 将 Copilot Fusion 定义为运行时的模型路由器与编排器，而非单一模型：它会为任务选择模型和执行模式，再统一返回结果。开发者需要更新 Copilot 客户端，在模型选择器中启用 Fusion 并选择推理强度；GitHub 表示该功能覆盖所有 Copilot 套餐，另提供面向高难度任务的 Fusion Max。

**「团队迁移需验证成本与质量」** 已在 Copilot 中手动切换代理或模型的团队，可以把逐次选择交给 Fusion，从而减少配置工作；若 GitHub 所述成本条件适用于自身负载，相关支出也可能下降。实际迁移前，团队应核对路由规则、适用套餐和计费口径，并用代表性编码任务验证完成率，避免直接把“三分之一”当作预算承诺。

**「用户评价存在明显分歧」** bmk44 称，公司领导要求团队不要过度关注令牌用量，改用 Fusion“设置后不管”，这让他不再反复调整模型；他提到自己曾为一项任务花费 5 美元，而使用更便宜的模型本应只需 0.75 美元。netcraft 则认为，编码任务的复杂度难以预先判断，中途切换模型还会破坏缓存；ZeroCool2u 转述朋友的反馈称其模型选择不透明、不一致且错误更多，anttiharju 也称 Fusion 相较“GPT 6 Astra”未能把任务执行到底，这些都是个人经验而非受控评测。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/">Copilot Fusion</a></li>
<li><a href="https://docs.github.com/en/copilot/concepts/models/copilot-fusion">About GitHub Copilot Fusion - GitHub Docs</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#GitHub Copilot`, `#model routing`, `#developer cost optimization`, `#agent orchestration`

---

<a id="item-tech-news-7"></a>
### [Earshot：将 4 位量化语音转文字模型带入浏览器](https://simonwillison.net/2026/Dec/8/earshot/) ⭐️ 7.0/10

**级别**: 核心必看

Robert Wittams 借助 Opus 5.5 将 Cohere Transcribe 2 Nano 移植为 ONNX 并量化为 4 位，使模型体积从 933 MB 降至约 290 MB。其 Earshot Hugging Face Space 演示可在浏览器中加载该模型，Simon Willison 报告称，它已在自己的 iPhone Mobile Safari 中成功运行实时语音转文字。来源展示了可用的端侧浏览器部署路径，但未提供准确率、延迟或设备资源占用等测量数据。

rss · Simon Willison · 12月8日 22:38

**「浏览器部署的模型体积约束」** 此前 Simon Willison 已在本机实现 Cohere Transcribe 2 Nano 的实时转写，但 933 MB 的模型对浏览器 WebAssembly 来说过于庞大。Earshot 的背景是把同一模型转换为浏览器可执行的 ONNX 版本并采用 4 位量化，以同时解决运行时兼容与模型下载体积这两个部署前提。

**「浏览器端语音转写的落地条件」** 对需要在浏览器内实现语音转写的开发者，Earshot 提供了一条可复用的设备端路径：按 GitHub 仓库使用 Cohere Transcribe 2 Nano 的 ONNX/WebGPU 版本，可实现实时转写、词级时间戳和说话人标签，并让模型推理留在用户设备。落地时仍需把约 290 MB 的模型下载和 WebGPU 兼容性纳入评估；本文给出的实测仅确认演示在 Simon Willison 的一台 iPhone Mobile Safari 上成功运行，不能据此保证其他浏览器或设备同样兼容。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://simonwillison.net/2026/Dec/8/earshot/">Earshot: speech to text that stays on your device</a></li>
<li><a href="https://github.com/rjwittams/earshot/tree/main">GitHub - rjwittams/earshot: Speech to text that stays on your ...</a></li>

</ul>
</details>

**标签**: `#on-device AI`, `#speech-to-text`, `#ONNX`, `#model quantization`, `#browser deployment`

---

<a id="item-tech-news-8"></a>
### [OpenRouter：Claude Skills 按需加载节省 91%–94% 输入 token](https://openrouter.ai/blog/insights/what-are-claude-skills/) ⭐️ 7.0/10

**级别**: 核心必看

OpenRouter 报告称，在使用 20 个技能库、覆盖 Claude Sonnet 5.5、GPT-6 Luna 和 DeepSeek V4.1 Flash 的 180 次运行中，Claude Skills 按需加载相较于把全部技能放入 system prompt，减少了 91%–94% 的输入 token。该指标仅针对输入 token 用量，并非总 token、输出 token 或成本；现有摘要未披露完整测试方法、实现细节及按模型拆分的数据，因此这一比例应视为 OpenRouter 公布的测试结果。

rss · AI 热榜 · 12月9日 00:00

**「Claude Skills 的加载机制」** Claude Skills 是面向特定任务的可复用指令包，用来补充 AI 代理执行相应工作流所需的说明。将技能全部预置在 system prompt 中，其内容会占用每次调用的输入上下文；按需加载则只在任务触发时引入相关技能，因此本次测试比较的是“全量预注入”与“按需装载”两种方式带来的上下文开销差异。

**「可落地的 SDK 实现」** OpenRouter Agent SDK 用户可参考官方 Skills Loader 示例，将领域技能封装为自管理工具，在需要时通过 \`nextTurnParams\` 注入对应上下文，而不必把全部技能预先常驻 system prompt。该示例提供的是可复用的实现路径；实际节省仍取决于技能触发准确性和具体工作负载，不能把测试中的输入 token 降幅直接外推为总成本下降。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://openrouter.ai/blog/insights/what-are-claude-skills/">OpenRouter 实测 Claude Skills：按需加载如何在三个阶段节省 token</a></li>
<li><a href="https://github.com/ComposioHQ/awesome-claude-skills">GitHub - ComposioHQ/awesome- claude - skills : A curated list of...</a></li>
<li><a href="https://openrouter.ai/docs/agent-sdk/call-model/examples/skills-loader">Skills Loader Example - OpenRouter SDK</a></li>

</ul>
</details>

**标签**: `#claude-skills`, `#coding-agents`, `#token-optimization`, `#openrouter`

---

<a id="item-tech-news-9"></a>
### [MiniMax Code 开源，官方称 Token 降低 57.1%](https://mp.weixin.qq.com/s/0L9RHlKzCfA6CMpDa7LLLw) ⭐️ 7.0/10

**级别**: 核心必看

MiniMax 发布并开源了面向软件工程代理场景的 MiniMax Code，官方称其能够降低开发任务中的 Token 消耗和使用成本。盲测覆盖软件工程、终端、浏览器与桌面操作、深度检索等 230 个综合任务，并比较了 8 款主流 Harness；MiniMax Code 得分 57.59%，与最高分 Claude Code 的 58.18% 统计无显著差异，单任务 Token 减少 57.1%，加权成本降低 55.1%。这些数据均为厂商自报，现有摘要未提供仓库地址、完整测试方法或独立验证。

rss · AI 热榜 · 12月8日 23:30

**「如何理解基准差异」** “统计无显著差异”并不表示 MiniMax Code 与 Claude Code 的得分完全相同，而是此次盲测未发现 57.59% 与 58.18% 之间的显著差异。由于摘录没有披露显著性检验方法、重复次数及任务构成细节，Token 和成本降幅不能直接外推到其他代码库、模型定价或实际开发流程。

**「开发者选型影响」** AI 编程代理用户现在多了一个官方开源且主打 Token 与成本效率的候选方案；在依据该结果选型前，开发者仍应使用自身代码库和典型工作负载复测，并核实开源仓库、工具调用兼容性及实际计费差异。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://mp.weixin.qq.com/s/0L9RHlKzCfA6CMpDa7LLLw">MiniMax 发布 MiniMax Code：同等质量下 Token 消耗降低 57.1% 并开源</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#MiniMax Code`, `#open-source developer tools`, `#token efficiency`, `#software engineering`

---

### 更多动态

<a id="item-tech-news-10"></a>
#### [Apify CEO 探讨代理式商务的 API 预算](https://latent.space/p/apify/) ⭐️ 6.0/10

Latent Space 对话 Apify CEO Jan Čurn，探讨代理式商务中由代理购买 API 调用的场景，以及如何为按结果计费的工具设定合理支出上限。讨论以“Luma 活动列表”为例：代理寻找按结果数量收费的抓取器后，关键问题是为这次调用提供多少预算。现有材料呈现的是对预算与支付控制的概念性讨论，没有给出具体协议、限额算法或已上线功能。

rss · Latent Space · 12月8日 16:00

<a id="item-tech-news-11"></a>
#### [Anthropic 建议先验证简单代码再开发 AI 智能体](https://the-decoder.com/anthropic-tells-companies-to-check-whether-simple-code-will-do-before-building-an-ai-agent/) ⭐️ 6.0/10

Anthropic 发布了一份基于客户实践的 AI 智能体生产化指南，建议企业工程团队在投入智能体开发前，先检查简单代码能否完成任务。Anthropic 称，智能体原型通常几天即可完成，但真正耗时的部分是系统访问、安全审查和审批；指南提出五阶段流程，不过现有材料未列出各阶段的具体内容。

rss · The Decoder · 12月8日 13:11

<a id="item-tech-news-12"></a>
#### [Claude Artifact 外部应用连接与权限控制](https://x.com/adocomplete/status/2130461710423392506) ⭐️ 6.0/10

Anthropic 开发者关系员工 Ado 通过简短演示展示 Claude artifact 如何连接外部应用：首次使用连接时，Claude 会列出拟调用的应用和具体工具并请求批准。演示还表明，用户可以单独禁用某项工具，例如将 Asana 看板限制为只读而不能修改，并可使用自定义 connector。该来源未提供具体版本、配置步骤或系统性验证，因此展示的是权限控制工作流，而非完整实现说明。

rss · AI 热榜 · 12月9日 00:37
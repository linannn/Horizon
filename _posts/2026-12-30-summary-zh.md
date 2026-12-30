---
layout: default
title: "Horizon 每日速递：2026-12-30"
description: "AI 精选的技术与研究日报"
date: 2026-12-30
lang: zh
locale: zh-CN
---

{% raw %}
> 从 45 条内容中筛选出 11 条重要资讯。

---

**科技新闻**
1. [OpenCode v2.7.0 统一 Code Mode 与后台任务](#item-tech-news-1) ⭐️ 7.0/10
2. [从零构建小型语言模型：对话训练与 Botchen](#item-tech-news-2) ⭐️ 7.0/10
3. [Sand.ai 开源 MAGI-2 权重与推理代码](#item-tech-news-3) ⭐️ 7.0/10
4. [Codex Cloud 新增 iPhone 与 iPad 应用浏览器预览](#item-tech-news-4) ⭐️ 7.0/10
5. [aeo-prompt-research 开源多形态 GEO 工具](#item-tech-news-5) ⭐️ 7.0/10
6. [Deepgram 开源语音代理基准聚焦 1.5 秒首答延迟](#item-tech-news-6) ⭐️ 6.0/10
7. [微软测试：SMAT 动态代理提高通过率并降本](#item-tech-news-7) ⭐️ 6.0/10
8. [LangGraph checkpoint-postgres 3.3.1 支持清理 DeltaChannel 线程](#item-tech-news-8) ⭐️ 5.0/10
9. [Marlin-4B：2.6 GB、115 tok/s 的本地模型基准结果](#item-tech-news-9) ⭐️ 5.0/10
10. [Codex 主导、Agent 互审的 AI 编程流程](#item-tech-news-10) ⭐️ 5.0/10
11. [Claude 被封后的 AI 编程工具替代](#item-tech-news-11) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenCode v2.7.0 统一 Code Mode 与后台任务](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) ⭐️ 7.0/10

**级别**: 核心必看

OpenCode v2.7.0 将网页抓取和 OpenCode API 调用统一到 Code Mode：脚本可通过 \`fetch\(&quot;opencode:///api/...&quot;\)\` 调用列入允许列表的 API，并由新的 \`opencode\_api\` 权限控制；网页抓取则由 \`fetch\(\)\` 取代独立的 \`webfetch\` 工具，继续受 \`webfetch\` 权限约束。内置 \`explore\` 默认允许 \`execute\`，子代理会先等待后台工作再汇报，\`persistent: true\` 可让长驻 shell 进程继续运行，压缩检查点也会保留子代理和活动任务。桌面端还调整了 Markdown 表格布局，并更新了 CLI 输出、请求头和 Git 项目 ID 等细节。

github · github-actions\[bot\] · 12月29日 08:51

**「此前的访问机制」** 此前，OpenCode 的网页抓取由独立 \`webfetch\` 工具处理，OpenCode API 调用则使用 \`shell\` 规则，相关功能还可由 \`experimental\` 开关控制。v2.7.0 的升级说明明确删除了 \`webfetch\` 工具，并将 \`opencode\_api\`、\`subagent\_join\`、\`compaction\_jobs\` 等开关固化为始终启用。

**「升级兼容与权限调整」** 升级者需要检查自定义代理和权限配置：内置 \`plan\` 默认拒绝 \`opencode\_api\`，要让代理调用 \`opencode://\` 请求，应显式添加相应规则；自定义代理若拒绝 \`execute\`，也必须允许它才能直接抓取 URL。配置中遗留的 \`experimental.&lt;flag&gt;\` 条目会被忽略，设为 \`false\` 不再能关闭对应功能；自定义 provider 或 model 的 \`headers\` 则会覆盖默认的 \`auth\` 和 \`content-type\` 请求头。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/anomalyco/opencode/releases/tag/v2.7.0">anomalyco/opencode released v2.7.0</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#OpenCode`, `#Code Mode`, `#agent orchestration`, `#open-source`

---

<a id="item-tech-news-2"></a>
### [从零构建小型语言模型：对话训练与 Botchen](https://media.ccc.de/v/40c3-3594-small-quirky-needy-building-language-models-from-scratch) ⭐️ 7.0/10

**级别**: 核心必看

一段 40C3 视频演讲展示了从零构建小型语言模型的实验流程：Aurelie Herbelot 团队使用 Flask 应用，以对话交互训练一个 1000 万参数的模型，并随后借助该模型或此前工具，用 30 万词文本训练名为 Botchen 的角色聊天机器人。Botchen 被设定为关注小型动物和环保，演示同时考察小型模型没有学到的语言现象。现有材料未给出训练时长、硬件门槛或基准评测，因此它呈现的是一套实验方法，而不是已量化的产品性能提升。

hackernews · freelaptops · 12月29日 16:30 · [社区讨论](https://news.ycombinator.com/item?id=51106023)

**「实验背景」** 这项工作把训练模型和塑造角色拆成两个相连但不同的层次：先通过对话提供训练样本，再利用集中的目标文本塑造聊天机器人的性格与兴趣。1000 万参数表示模型规模，30 万词表示角色训练语料规模；这些数字说明了实验边界，却不能替代对训练配方和评测方法的说明。

**「复现影响」** 准备复现该流程的开发者需要另行核实显存、训练时长和依赖版本；来源没有披露这些信息，因此不能仅凭 10M 参数这一标称规模判断实验能否在 8GB 显存设备上运行。

**「社区讨论」** 有评论者认为，幻灯片列出的否定、量化、可能性世界、情态、溯因推理和个人语体（idiolects）等“遗漏”本应得到更深入的说明，并追问它们是否被明确定义、由什么机制导致。另有评论以 OpenAI 或 Anthropic 授权及“危险”为由质疑项目，但没有给出授权条款或技术依据，因此这只是评论者的担忧，而非已证实的问题。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://media.ccc.de/v/40c3-3594-small-quirky-needy-building-language-models-from-scratch">Small, quirky, needy: building language models from scratch [video]</a></li>

</ul>
</details>

**标签**: `#small language models`, `#from-scratch training`, `#conversational training`, `#AI engineering`, `#40C3`

---

<a id="item-tech-news-3"></a>
### [Sand.ai 开源 MAGI-2 权重与推理代码](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0) ⭐️ 7.0/10

**级别**: 核心必看

Sand.ai 已开放 MAGI-2 的基础模型权重与推理代码，开发者可获取这些资源并进行部署适配和二次开发。报道援引项目方称，开源首日已有多个主流开源社区和十余家产业合作伙伴提供适配支持，覆盖底层芯片、算力基础设施、推理框架及上层视频创作应用；部分适配已经完成，其余仍在推进。所给内容未提供独立基准结果、许可证和具体使用说明，因此尚不足以判断 MAGI-2 相对其他视频模型的突破程度或实际落地成本。

rss · 量子位 · 12月29日 04:31

**「从模型发布转向开源」** MAGI-2 此前于 2026 年 11 月 25 日由 Sand.ai 正式发布，公布的核心能力包括全模态参考、原生音画同步生成和精准多镜头调度。此次并非模型再次发布，而是把已经推出的模型及其推理实现开放给社区；变化点从产品发布转向代码与权重可用。

**「适配与显存仍是采用门槛」** 接入前，开发者需要核对推理框架和目标芯片的适配状态，因为报道明确表示仍有部分适配工作尚未完成。按 Sand.ai 的参考配置，生成 540P、25 FPS 的有声视频使用“8 张配备约 288GB 显存的 GPU”，单卡推理峰值显存占用为 210GB；这意味着开放权重并不等于可在普通单卡工作站上直接运行，硬件规划是当前采用时的一项关键约束。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0">视频模型新源神来了！Sand.ai开源MAGI-2，放出全套代码权重</a></li>

</ul>
</details>

**标签**: `#视频生成`, `#开源模型`, `#代码与权重`, `#Sand.ai`, `#MAGI-2`

---

<a id="item-tech-news-4"></a>
### [Codex Cloud 新增 iPhone 与 iPad 应用浏览器预览](https://the-decoder.com/openais-codex-cloud-brings-live-previews-of-iphone-and-ipad-apps-to-your-browser/) ⭐️ 7.0/10

**级别**: 核心必看

The Decoder 报道称，OpenAI 的 Codex Cloud 已支持在浏览器中交互式预览 iPhone 和 iPad 应用，ChatGPT Plus、Pro 和 Business 用户可在桌面端及 iPhone 上使用，开发和测试预览不再要求本地配置 Xcode。该功能目前不提供 Android 或 Apple Watch 应用预览。即使使用云端预览，最终将应用安装到设备仍需要一台 Mac 和 Xcode。

rss · The Decoder · 12月29日 09:35

**「功能边界」** 此次更新增加的是浏览器中的应用预览与交互测试环节，而不是能够取代全部本地工具的完整 iOS 开发环境。预览无需本地 Xcode 配置，但安装环节仍依赖 Apple 的开发工具。

**「对开发者的影响」** iOS 开发者可将日常交互检查转移到 Codex Cloud，从而减少预览阶段配置本地 Xcode 的工作；但需要安装应用的团队仍应准备 Mac 和 Xcode，也不能依赖该功能测试 Android 或 Apple Watch 项目。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://the-decoder.com/openais-codex-cloud-brings-live-previews-of-iphone-and-ipad-apps-to-your-browser/">OpenAI&#x27;s Codex Cloud brings live previews of iPhone and iPad apps to your browser</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#Codex Cloud`, `#iOS development`, `#Browser-based previews`

---

<a id="item-tech-news-5"></a>
### [aeo-prompt-research 开源多形态 GEO 工具](https://www.v2ex.com/t/1268477#reply7) ⭐️ 7.0/10

**级别**: 核心必看

作者 bysocket 已在 GitHub 开源 aeo-prompt-research，面向 Codex 的 GEO（生成式引擎优化）研究工作流，并同时提供 Skill、MCP 和 CLI 形态。帖子介绍称，该工具会从 URL 提取核心关键词，采集 Google、Ahrefs 等数据源以及 OpenAI、Claude、Gemini 的联网搜索词（Fan-out Queries），随后进行去重、Topic 聚类和 Search Intent 分类。在线版与开源版共用一套 Core；开源版默认接入 Sandbase，需自行配置 API Key。项目采用 MIT 许可，但帖子没有提供效果验证。

rss · V2EX OpenAI · 12月29日 06:13

**「背景」** 作者此前从事代码开发和 SEO 建站，这次把研究对象从用户在 Google 搜什么，扩展到用户如何向 AI 提问，以及 AI 收到问题后又搜什么。观察这条问题与检索链路，是 GEO 相较于传统关键词研究的核心背景。

**「影响与采用」** Codex 用户可按帖子给出的 \`npx skills add https://github.com/JeffLi1993/aeo-prompt-research --skill prompt-research\` 命令安装 Skill，再以 \`prompt research 下 xxx.com\` 启动分析；报告可交给能够读取项目代码和知识库的 Agent，用于检查待优化页面、补充 FAQ，以及规划外链和 PR。采用者需要自行配置 API Key。外部搜索结果还显示，面向 Codex CLI 等助手的 recomby-geo，以及主打无需付费 API 的 aeo-prompt-research-free，提供了相近能力；这些替代项目并不构成对当前工具数据覆盖或报告质量的验证，选型时仍需单独核验。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://www.v2ex.com/t/1268477#reply7">开源：给 Codex 写了个 GEO Skill，研究一下用户怎么问 AI，AI 又怎么搜</a></li>
<li><a href="https://skillsllm.com/skill/recomby-geo">recomby- geo - AI Agents on GitHub | SkillsLLM</a></li>
<li><a href="https://github.com/viryazheng/recomby-geo">GitHub - ViryaZheng/recomby- geo : GEO 领域 AI ...</a></li>
<li><a href="https://github.com/dbfl0/ae1">GitHub - dbfl0/ae1: AE · GitHub</a></li>
<li><a href="https://clawhub.ai/psyduckler/aeo-prompt-research-free">AEO Prompt Research (Free) — ClawHub</a></li>

</ul>
</details>

**标签**: `#Codex`, `#MCP`, `#Generative Engine Optimization`, `#AI search`, `#open-source developer tools`

---

### 更多动态

<a id="item-tech-news-6"></a>
#### [Deepgram 开源语音代理基准聚焦 1.5 秒首答延迟](https://latent.space/p/dailygram/) ⭐️ 6.0/10

Kwindla Hultman Kramer 发布了一个围绕 AI Engineer World’s Fair concierge 构建的开源语音代理基准，目标是在第 95 百分位将首个回答 token 的等待时间控制在 1.5 秒内。据其在访谈中的说法，一些最准确的模型未达到这一延迟目标，而且首个文本 token 出现后，调用者仍须等待首个可听单词。相关演示还覆盖用户中途打断、环境噪声和“转写正确但用户是否真正听清”等场景；不过当前文章主要是播客导览，并未提供各模型的完整成绩单。

rss · Latent Space · 12月29日 21:57

<a id="item-tech-news-7"></a>
#### [微软测试：SMAT 动态代理提高通过率并降本](https://the-decoder.com/ai-coding-agents-work-better-and-cheaper-when-you-fire-their-boss-microsoft-tests-suggest/) ⭐️ 6.0/10

微软研究人员测试了名为 SMAT 的动态多代理编排：代理在发现能力缺口时可自行招募队友，而不是采用固定团队配置。在使用 GPT-6.2 Sol 的测试中，SMAT 团队平均通过 73% 的测试，固定团队为 64%，同时成本低逾 40%。这是研究报告中的实验结果；现有摘录没有交代任务集、代理规模、重复实验或统计显著性，也未证明结果能推广到其他模型或工作流。

rss · The Decoder · 12月29日 10:16

<a id="item-tech-news-8"></a>
#### [LangGraph checkpoint-postgres 3.3.1 支持清理 DeltaChannel 线程](https://github.com/langchain-ai/langgraph/releases/tag/checkpointpostgres%3D%3D3.3.1) ⭐️ 5.0/10

LangGraph 的 PostgreSQL 检查点组件 checkpoint-postgres 发布 3.3.1，新增对使用 DeltaChannel 的线程执行清理的能力，面向在 PostgreSQL 中持久化这类 LangGraph 状态的用户。除该功能外，版本维护包括将 httpx2 从 2.3.0 升至 2.12.0，以及将 langsmith 升至 0.16.12 以从锁文件中移除 orjson。官方发布说明未给出清理接口、迁移步骤或兼容性条件，因此目前只能确认功能已进入该版本，不能据此判断旧有调用是否需要改写。

github · github-actions\[bot\] · 12月29日 05:17

<a id="item-tech-news-9"></a>
#### [Marlin-4B：2.6 GB、115 tok/s 的本地模型基准结果](https://github.com/simeronAI/marlin) ⭐️ 5.0/10

Marlin-4B 现以 2.6 GB 的 Q4\_K\_M 量化版本进入 llama.cpp 本地推理，面向希望在个人设备上快速运行小模型的开发者；项目方宣称可达 115 tok/s，并称其整体表现超过 Mistral 24B 和 Gemma 12B。现有材料支持的是项目方基准主张，而非对“击败更大模型”的独立、普遍验证；其编码表现还落后于所给表格中的更新 Gemma 变体。现阶段它更适合快速问答和窄任务，而没有证据表明可直接作为 coding-agent 或通用开发者工具的后端。

hackernews · CostasSarantino · 12月29日 15:45 · [社区讨论](https://news.ycombinator.com/item?id=51105330)

<a id="item-tech-news-10"></a>
#### [Codex 主导、Agent 互审的 AI 编程流程](https://www.v2ex.com/t/1268502#reply17) ⭐️ 5.0/10

一名开发者在 V2EX 分享了以 Codex 为主、Claude Code 为辅的 AI 编程流程：用 ChatGPT 讨论需求并写 PRD、生成 UI 图片，编码交给 Codex（Claude Code 辅助），再让未负责实现的另一个 agent 做 code review；多 agent 管理工具则从 Orca 换成 T3 Code，后来又换成 Agents Anywhere。该作者称自己如今很少手写代码，大部分时间用于思考任务、描述需求和验收结果，但测试仍只是自己“点点点”。这属于个人工作流经验，文章没有提供具体配置、提示词、测试方案或可比较的效果数据。

rss · V2EX OpenAI · 12月29日 07:03

<a id="item-tech-news-11"></a>
#### [Claude 被封后的 AI 编程工具替代](https://www.v2ex.com/t/1268590#reply9) ⭐️ 4.0/10

在项目推进关键期被封 Claude 后，作者试用 ChatGPT、MiniMax 和 Antigravity 等替代工具，最终把稳定性和工作流连续性置于模型强弱之前。按作者的个人体验，Astra 6.3 可能运行一两天却无法产出可用结果，MiniMax 虽慢但稳定且令人满意；Antigravity 被他视为无法稳定使用 Claude 时的更优方案，200 美元套餐的额度据其判断高于 GPT，并附带少量可用于审核的 Claude 额度。Google 的 Neon 偶尔会犯小迷糊，但作者认为它能很快纠正；因此他准备保留 MiniMax 订阅，并表示短期内不再折腾 Claude 订阅、已经适应封禁后的工作方式。上述模型比较是个人轶事，来源没有提供受控测试或独立验证；作者关于服务方监控行为的说法也未被材料验证。

rss · V2EX Claude · 12月29日 12:41
{% endraw %}

---
layout: default
title: "Horizon 每日速递：2026-12-02"
description: "AI 精选的技术与研究日报"
date: 2026-12-02
lang: zh
locale: zh-CN
---

> 从 74 条内容中筛选出 12 条重要资讯。

---

**科技新闻**
1. [GitHub Copilot CLI v1.0.119-0 更新会话恢复与权限控制](#item-tech-news-1) ⭐️ 7.0/10
2. [Claude 5 分钟缓存与 GPT 30 分钟缓存的成本差异](#item-tech-news-2) ⭐️ 7.0/10
3. [Gemini 4 Hydrogen 面向 Antigravity 付费用户推出](#item-tech-news-3) ⭐️ 7.0/10
4. [DeepSeek 开源升腾生产级推理代码 DeepInfer](#item-tech-news-4) ⭐️ 7.0/10
5. [Claude Code v2.1.334 更新模型选择与代码审查](#item-tech-news-5) ⭐️ 6.0/10
6. [英伟达公布 Nemotron 4 多模态开放模型计划](#item-tech-news-6) ⭐️ 6.0/10
7. [Claude Code 用自然语言编排子智能体工作流](#item-tech-news-7) ⭐️ 6.0/10
8. [Mistral 发布开放多模态嵌入模型 Clipstral](#item-tech-news-8) ⭐️ 5.0/10
9. [OpenRouter 文本模型 token 定价与降本设置](#item-tech-news-9) ⭐️ 5.0/10
10. [Cursor 更名为 Grok Build](#item-tech-news-10) ⭐️ 4.0/10
11. [Kent Beck：AI 编程工具会消耗开发选项](#item-tech-news-11) ⭐️ 4.0/10
12. [百度开源 0.5B 视觉模型，主打图像重绘与拆分编辑](#item-tech-news-12) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [GitHub Copilot CLI v1.0.119-0 更新会话恢复与权限控制](https://github.com/github/copilot-cli/releases/tag/v1.0.119-0) ⭐️ 7.0/10

**级别**: 核心必看

GitHub 已发布 Copilot CLI v1.0.119-0，为支持 Program Resume Protocol（OSC 7577）的终端加入本地已保存会话的自动恢复，并在恢复时同步会话模式、所选自定义代理及在首条消息前设置的 \`/every\` 和 \`/after\` 计划。辅助权限（Assisted Permissions）现在可对仅包含 Copilot 文件工具在当前会话中所做改动的合格本地 Git 提交跳过确认，但匹配企业显式 \`permissions.ask\` 规则的操作仍须人工批准。此次版本还修复了 ACP 模式状态上报、Copilot Fusion 方案上下文保留、磁盘写满后恢复会话出现重复消息、非 UTF-8 文件编辑破坏未改字符，以及 \`/move\` 在符号链接或工作树内 Git 目录等场景下可能删除仓库或未跟踪文件的问题。

github · copilot-cli-release-app\[bot\] · 12月1日 21:31

**「会话恢复与权限边界」** 本次会话恢复功能建立在终端支持 Program Resume Protocol（OSC 7577）的前提上；不支持该协议的终端无法使用这一自动恢复路径。Assisted Permissions 仍受企业策略约束：即使本地提交仅包含 Copilot 在当前会话中的改动，只要命中显式的 \`permissions.ask\` 规则，就仍须人工批准。

**「降低工作树迁移的数据损坏风险」** 对将 \`.git\` 放在工作树内或通过符号链接访问 Git 目录的开发者，v1.0.119-0 的 \`/move\` 修复可避免删除仓库和未跟踪文件，并保留进行中的合并、cherry-pick、revert 与 squash merge，降低迁移工作树时丢失代码或中断 Git 操作的风险。采用这些布局的团队应升级至该版本，并在迁移后核对未跟踪文件及 Git 操作状态。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/github/copilot-cli/releases/tag/v1.0.119-0">github/copilot-cli released v1.0.119-0</a></li>

</ul>
</details>

**标签**: `#GitHub Copilot CLI`, `#coding agents`, `#session persistence`, `#ACP`, `#developer workflow`

---

<a id="item-tech-news-2"></a>
### [Claude 5 分钟缓存与 GPT 30 分钟缓存的成本差异](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) ⭐️ 7.0/10

**级别**: 核心必看

Requesty 的文章比较了 Claude API 的 5 分钟提示缓存与 GPT 的 30 分钟缓存，聚焦编译、测试或思考造成的暂停如何影响缓存命中和费用。文章同时区分了 API 与订阅版 Claude Code 的缓存策略，并介绍一种保活方法：约每 4.5 分钟重发最后一个请求并设置 max\_tokens=0，以复用缓存前缀且不生成输出，同时重置缓存计时器。作者的回放称，受会话深度限制的保活请求使 Claude 编码账单净降低约 8% 至 9%。

hackernews · danvdb · 12月1日 16:27 · [社区讨论](https://news.ycombinator.com/item?id=50717029)

**「提示缓存与暂停成本」** 提示缓存利用请求中可复用的输入前缀：编码代理继续会话时，系统提示、代码上下文和历史消息会形成大量重复内容，而缓存保留窗口决定这些内容能在多久后继续复用。缓存失效后，同一前缀需要重新处理，因此暂停超过窗口会增加输入成本；Requesty 对 Claude 5 分钟与 GPT 30 分钟缓存的比较属于编码会话回放中的计费分析，并非模型整体效率的通用基准。

**「API 用户需要权衡保活与缓存失效」** 按 API 费率计费的编码用户需要比较保活请求的成本与等待后缓存未命中带来的额外费用；8% 至 9% 的净节省来自文章中的回放，不能直接外推到所有会话。Claude Code 订阅用户则应确认主会话和子代理的缓存时长，并可按需要在设置文件中选择 5 分钟或 1 小时。

**「订阅缓存比 API 窗口更长的讨论」** 一名评论者质疑 Anthropic API 的 5 分钟缓存窗口，认为编译和测试等操作经常超过该时长，并推测其订阅方案支持 1 小时缓存可能意味着更长保留在经济上更划算；这是个人推断，并非已证实的供应商成本结论。另一名评论者强调 Claude Code 订阅版主会话默认使用 1 小时缓存、子代理默认使用 5 分钟，并询问是否有插件可以自动重置保活计时。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://www.requesty.ai/blog/claude-5-minute-prompt-cache">Claude 5-minute prompt cache vs GPT 30-minute cache: the cost of pauses</a></li>

</ul>
</details>

**标签**: `#prompt-caching`, `#AI-coding-agents`, `#cost-optimization`, `#Claude-Code`, `#LLM-APIs`

---

<a id="item-tech-news-3"></a>
### [Gemini 4 Hydrogen 面向 Antigravity 付费用户推出](https://x.com/antigravity/status/2127893300874977416) ⭐️ 7.0/10

**级别**: 核心必看

Google Antigravity 推出 Gemini 4 Hydrogen，供 Pro、Ultra 和企业等付费用户用于日常编码及智能体工作流。官方称，该模型在 Artificial Analysis Intelligence Index 中得分 51，最高设置为 54，超过 Argon 的 50；Terminal-Bench 4.1 得分 57%，是 3.8 Flash 的 18.2% 的三倍以上。官方还演示了使用 Hydrogen 维护代码库的流程，但这些能力数据均来自发布方声明。

rss · AI 热榜 · 12月1日 22:31

**「此前的消费者端部署」** 在此次登陆 Antigravity 前，Gemini 4 Hydrogen 已于 2026 年 11 月 12 日进入 Gemini 消费者应用并替代 Flash，同时接入 Google Search。扩展到 Antigravity 后，Google 将其定位为编码与智能体模型，官方列出的具体任务包括升级依赖、重构共享工具和生成无障碍图片替代文本。

**「付费团队获得新的编码智能体选项」** Antigravity 的 Pro、Ultra 和企业付费用户可以使用 Hydrogen 处理编码与智能体任务，代码库维护是官方展示的具体场景。团队在将其用于关键流程前，仍应在自身代码库和任务集上验证，因为现有材料没有说明兼容性、延迟或基准测试的复现条件。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://x.com/antigravity/status/2127893300874977416">Gemini 4 Hydrogen 登陆 Google Antigravity，面向付费用户开放</a></li>
<li><a href="https://breach-signal.com/artificial-intelligence/google-gemini-4-hydrogen-launch/">Google Gemini 4 Hydrogen replaces Flash in consumer app</a></li>
<li><a href="https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/">Gemini 4 Hydrogen and Orchestrator | Google Antigravity Blog</a></li>

</ul>
</details>

**标签**: `#AI coding tools`, `#coding agents`, `#Gemini 4 Hydrogen`, `#Google Antigravity`, `#model benchmarks`

---

<a id="item-tech-news-4"></a>
### [DeepSeek 开源升腾生产级推理代码 DeepInfer](https://mp.weixin.qq.com/s/8Y1J1SYx3F6qTCtIlD3pWg) ⭐️ 7.0/10

**级别**: 核心必看

DeepSeek 宣布开源面向华为升腾平台的生产级模型推理代码 DeepInfer，覆盖核心算子、通信与内存管理，以及推理流程和任务调度，面向在升腾上部署模型的开发与运维团队。DeepSeek 称，该实现已承接 DeepSeek V4.1 Flash 的大规模用户流量；但公告未提供具体仓库地址、许可证、软硬件兼容范围或性能基准，因此“生产级”目前属于发布方陈述，尚未得到独立验证。

rss · AI 热榜 · 12月1日 12:22

**「从开放模型到开放推理栈」** DeepSeek 官网显示，其开放模型阵容包括 DeepSeek-V4、DeepSeek-R1 和 DeepSeek-Coder，官方 API 平台提供 V4 系列接口。理解 DeepInfer 需要区分模型层与部署层：前者提供模型能力或远程调用接口，后者负责让模型在特定加速器上高效执行，处理算子、通信、内存和任务调度；此次开放的是面向升腾平台的推理工程实现。

**「实际影响」** 升腾部署团队现在可以复用和审查 DeepInfer 的算子、通信、内存及调度实现，而不必完全自行搭建生产推理栈。由于材料没有列明支持的升腾型号、软件版本、依赖项和量化性能，采用前仍需核对部署环境并进行针对性压测。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://mp.weixin.qq.com/s/8Y1J1SYx3F6qTCtIlD3pWg">DeepSeek 开源 DeepInfer 在华为升腾上的生产级推理代码</a></li>
<li><a href="https://www.deepseek.com/">DeepSeek | Into the Unknown</a></li>
<li><a href="https://www.deepseek.com/en/platform/">DeepSeek | API Platform</a></li>

</ul>
</details>

**标签**: `#DeepSeek`, `#open-source`, `#inference-optimization`, `#Huawei Ascend`, `#AI-infrastructure`

---

### 更多动态

<a id="item-tech-news-5"></a>
#### [Claude Code v2.1.334 更新模型选择与代码审查](https://github.com/anthropics/claude-code/releases/tag/v2.1.334) ⭐️ 6.0/10

Claude Code v2.1.334 已发布：模型超过 25 个时，/model 会提供可按名称和模型 ID 搜索的选择器，/config 新增可调整 /autocompact 窗口大小的配置项，/code-review 也开始支持层级化 REVIEW.md，包括变更所在目录上级的 REVIEW.md。该版本为自托管部署新增编排器健康与指标地址参数 --health-host 127.0.0.1，并提供 claude gateway --config &lt;file&gt; --check config 配置检查命令；新增的缓存写入和长提示定价字段继续兼容旧字段名。修复内容涵盖无法关闭思考模式的模型、工作树与插件恢复、Code Mode 卡顿及子代理停滞等问题，其中自托管调用现在默认在 60 秒后结束。

github · claude-code-publisher\[bot\] · 12月1日 22:12

<a id="item-tech-news-6"></a>
#### [英伟达公布 Nemotron 4 多模态开放模型计划](https://the-decoder.com/nvidia-teams-up-with-ai-labs-and-cybersecurity-firms-to-build-its-next-generation-of-open-ai-models/) ⭐️ 6.0/10

英伟达在 GTC 上宣布 Nemotron 4 系列多模态开放 AI 模型，主要面向需要长时间运行的代码代理和知识代理；首个变体 Nemotron 4 Super 计划于 2027 年初推出，目前尚不可用。英伟达声称，该系列在上下文窗口扩大时仍能保持速度，吞吐量最高可提高五倍，但报道未提供基准测试方法或可复现数据。现有信息也未说明 API 与集成方式、定价、许可证确认及具体发布范围，这些能力和条件仍待正式发布时确认。

rss · The Decoder · 12月1日 17:08

<a id="item-tech-news-7"></a>
#### [Claude Code 用自然语言编排子智能体工作流](https://x.com/adocomplete/status/2127799202994405826) ⭐️ 6.0/10

Anthropic 开发者关系员工 Ado Kukic 在“Advent of Claude 2026”首日演示了 Claude Code 的动态工作流：用户说出“use a workflow”后，Claude Code 会生成脚本，编排一组子智能体执行任务。循环与结果处理被封装在脚本中，主上下文只接收最终答案，从而形成可复用的多智能体工作流。该帖仅包含简短演示，未说明配置步骤、权限要求、适用范围或是否已普遍可用，因此目前更适合作为功能行为展示，而非已确认的正式发布。

rss · AI 热榜 · 12月1日 16:17

<a id="item-tech-news-8"></a>
#### [Mistral 发布开放多模态嵌入模型 Clipstral](https://the-decoder.com/mistral-releases-its-first-open-multimodal-embedding-model-and-it-rivals-systems-six-times-its-size/) ⭐️ 5.0/10

法国 AI 公司 Mistral 发布了 Mistral Multimodal Embed（内部名为 Clipstral），这是其首个开放多模态嵌入模型，可将图像、视频和文本映射到同一向量空间，为跨模态搜索、检索和 RAG 工作流提供统一表示。报道声称其性能可匹敌规模约为自身六倍的系统，但所给材料未提供模型大小、许可证、部署方式、基准结果或集成说明，因此无法核验这一比较，也无法确认具体采用条件。

rss · The Decoder · 12月1日 21:12

<a id="item-tech-news-9"></a>
#### [OpenRouter 文本模型 token 定价与降本设置](https://openrouter.ai/blog/insights/how-much-does-an-ai-token-cost/) ⭐️ 5.0/10

OpenRouter 测算了其目录中 354 个付费文本模型的 token 价格：截至 2026 年 11 月 16 日，中位价格为每百万输入 token 0.41 美元、输出 1.93 美元；按真实流量加权后，这两项价格分别为 0.09 美元和 0.50 美元。OpenRouter 称，缓存与推理配置可降低 72% 的成本，但现有摘要未说明该降幅对应的模型、配置组合及计算方法，因此不能视为所有模型均可实现的通用降幅。

rss · AI 热榜 · 12月2日 00:00

<a id="item-tech-news-10"></a>
#### [Cursor 更名为 Grok Build](https://simonwillison.net/2026/Dec/1/josh-dunsterville/) ⭐️ 4.0/10

AI 编程工具 Cursor 已更名为 Grok Build，影响对象是现有 Cursor 用户。Simon Willison 转述 Josh Dunsterville 的调侃称，新名称不要与“此前的 Grok Build”混淆，后者现在称为 Grok Build terminal。该材料未提供功能、定价、兼容性或迁移说明，因此无法确认此次更名是否伴随实际产品变化。

rss · Simon Willison · 12月1日 16:10

<a id="item-tech-news-11"></a>
#### [Kent Beck：AI 编程工具会消耗开发选项](https://www.infoq.com/news/2026/12/qcon-sf-kent-beck-features/?utm_campaign=infoq_content&amp;utm_source=infoq&amp;utm_medium=feed&amp;utm_term=AI+Coding-news) ⭐️ 4.0/10

Kent Beck 在 QCon San Francisco 2026 提出，面向使用 AI 编程工具的开发者，应区分“功能”与“未来”：这类工具消耗后续开发选项的速度快于以往方法。他建议在功能交付与重构之间交替推进，并要求工具保留人的挣扎、心流和归属感；这是一套开发原则，而非已经验证的工具能力或实施方案。报道还强调，他提供的是练习而不是具体解决方案。

rss · InfoQ AI Coding · 12月1日 13:20

<a id="item-tech-news-12"></a>
#### [百度开源 0.5B 视觉模型，主打图像重绘与拆分编辑](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247957804&amp;idx=1&amp;sn=6e6e6fddb0a9665ff9b3a53401f4d9ff) ⭐️ 4.0/10

百度开源了一款参数规模为 0.5B 的视觉模型，主打重绘梗图、论文和 CAD 工程图，并支持将图像拆分后编辑。文章宣称其能力达到“GPT-6.2 级”，但未说明模型架构、基准测试、权重或代码地址、许可证、集成方式及具体限制，因此“全能”和“GPT-6.2 级”目前均缺乏可核验依据。

rss · 量子位 · 12月1日 08:59
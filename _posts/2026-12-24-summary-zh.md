---
layout: default
title: "Horizon 每日速递：2026-12-24"
description: "AI 精选的技术与研究日报"
date: 2026-12-24
lang: zh
locale: zh-CN
---

{% raw %}
> 从 64 条内容中筛选出 18 条重要资讯。

---

**科技新闻**
1. [Codex rust-v0.180.0 新增推理控制、MCP 进度与会话恢复](#item-tech-news-1) ⭐️ 8.0/10
2. [Datasette Edit：在浏览器内创建、修改与清理 SQLite 数据库](#item-tech-news-2) ⭐️ 7.0/10
3. [Cloudflare 用 TEPD 拆分多模态推理链路](#item-tech-news-3) ⭐️ 7.0/10
4. [Boxbox 让编码代理在任务中改写自身运行框架](#item-tech-news-4) ⭐️ 7.0/10
5. [Claude Code Projects 支持跨项目互发消息](#item-tech-news-5) ⭐️ 7.0/10
6. [智谱开放 GLM-5.4 权重并支持四种推理框架](#item-tech-news-6) ⭐️ 7.0/10
7. [Pydantic AI 发布智能体模型注册表](#item-tech-news-7) ⭐️ 7.0/10
8. [自然写开源：中文去 AI 味的命令行、MCP 与 Claude Code Skill](#item-tech-news-8) ⭐️ 7.0/10
9. [OpenCode 发布 Rust 原生终端客户端 preview.9](#item-tech-news-9) ⭐️ 6.0/10
10. [Inferrax：23 GiB 运行 95B MoE 方案](#item-tech-news-10) ⭐️ 6.0/10
11. [Claude Code 被称已生成 Anthropic 近乎全部合并代码](#item-tech-news-11) ⭐️ 6.0/10
12. [Google Creative Lab 开源 GemJam 八项音乐智能体技能](#item-tech-news-12) ⭐️ 6.0/10
13. [Muse-Glimmer 1.5 新增 16GB 级 GGUF 量化版](#item-tech-news-13) ⭐️ 6.0/10
14. [用户报告：开启 Daybreak 权限后，模型仍拒答 CTF 逆向任务](#item-tech-news-14) ⭐️ 5.0/10
15. [Moonshot 发布 Kimi K3.2 Flash 模型与 API 快速上手文档](#item-tech-news-15) ⭐️ 4.0/10
16. [OpenAI 持久模式、Skydive 与 Dots](#item-tech-news-16) ⭐️ 4.0/10
17. [micro1 逾 1 亿美元收购 OpenHands](#item-tech-news-17) ⭐️ 4.0/10
18. [《The Pragmatic Engineer》2026 回顾：Clawd 更名 OpenClaw](#item-tech-news-18) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Codex rust-v0.180.0 新增推理控制、MCP 进度与会话恢复](https://github.com/openai/codex/releases/tag/rust-v0.180.0) ⭐️ 8.0/10

**级别**: 核心必看

OpenAI 发布 Codex rust-v0.180.0，为 \`codex exec\` 和 \`codex review\` 增加 \`--effort\`，本地运行还支持 \`--verbosity\` 与 \`--reasoning-summary\`，并可在 \`codex exec\` 中设置服务层级、审批审查器、Web 搜索和记忆读取。符合条件的 \`workspace-write\` 会话现默认采用自动审批审查，但仍遵从显式审查器选择和托管策略；Codex 也可将返回任务的 MCP 工具调用跟踪至完成，并在 TUI 与 \`codex exec\` 中显示实时进度。用户可按名称或 ID 恢复线程、在轮次运行期间开启新会话或打开设置，并从 split view 任一侧聊天打开文件；本版还修复了 \`/export\` 漏掉部分历史消息、云端线程重连重发已确认消息、上下文溢出，以及 Linux sandbox 对符号链接和 bind mount 的权限问题。

github · github-actions\[bot\] · 12月23日 01:47

**「迭代背景」** rust-v0.180.0 是 Codex Rust 发行线相对 rust-v0.179.0 的下一次增量更新，官方变更记录以这两个标签的差异为完整范围。改动横跨本地执行命令 \`codex exec\`、审查命令 \`codex review\`、TUI 和 app-server 客户端；官方还补充了 app-server 客户端接收 MCP 长任务进度更新的说明。

**「使用影响」** CLI 自动化用户现在可在 \`codex exec\` 中显式选择推理强度、输出详细度、服务层级及搜索和记忆策略，而使用 \`workspace-write\` 的团队可转向自动审批审查；不过显式审查器选择与托管策略仍会约束该默认行为。MCP 集成方需要按新增文档验证长任务进度更新，并回归测试云端线程断线重连，确认已确认消息不会被重发且中断输入仍保留供审阅。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/openai/codex/releases/tag/rust-v0.180.0">openai/codex released rust-v0.180.0</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#OpenAI Codex`, `#MCP`, `#CLI workflows`, `#developer tooling`

---

<a id="item-tech-news-2"></a>
### [Datasette Edit：在浏览器内创建、修改与清理 SQLite 数据库](https://simonwillison.net/2026/Dec/23/datasette-edit/) ⭐️ 7.0/10

**级别**: 核心必看

Simon Willison 在 Datasette Advent 第 23 天介绍了 Datasette Edit（edit.datasette.io），这是一个用于创建、修改和清理 SQLite 数据库文件的新形态 Datasette。它由 Datasette Lite 演进而来，保留基于 WebAssembly 与 Pyodide 在浏览器中运行 Datasette 的方式，但目标转向由完全在浏览器内执行的编辑工具支持私密的本地文件操作。AI 驱动的探索与清理功能是可选的：启用后由 Datasette Agent 后端执行，并使用用户自己已有的 OpenRouter 账户。发布同时提供了一个演示视频（datasette.io/videos/day-23-datasette-edit），但公告本身较为简短，未列出具体编辑功能清单或版本号。

rss · Simon Willison · 12月23日 23:55

**「背景」** 此前的 Datasette Lite 把 Datasette 通过 WebAssembly 和 Pyodide 完全放在浏览器里运行，属于纯本地查看数据库的形态；Datasette Edit 在这一基础上把重点从“浏览”转向“编辑”，并明确以支持私密的文件操作为设计目标。AI 能力的接入方式也随之不同：模型调用经由 Datasette Agent 后端进行，并绑定到用户自己的 OpenRouter 账户，而不是平台方集中托管的服务。

**「影响」** 对需要处理敏感或私有数据的用户，创建、修改和清理 SQLite 文件的操作全部在浏览器内完成，数据库文件不必上传到服务器。启用可选的 AI 探索与清理时，相关模型调用走的是用户自己的 OpenRouter 账户，因此相应的调用量与费用也落在该账户上；开发者则可基于这一浏览器内的 SQLite 编辑环境搭建本地化的数据清理流程。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://simonwillison.net/2026/Dec/23/datasette-edit/">Datasette Edit (Datasette Advent Day 23)</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#Datasette`, `#SQLite`, `#WebAssembly`, `#AI-assisted data cleaning`

---

<a id="item-tech-news-3"></a>
### [Cloudflare 用 TEPD 拆分多模态推理链路](https://blog.cloudflare.com/tepd-disaggregation/) ⭐️ 7.0/10

**级别**: 核心必看

Cloudflare 将 Workers AI 的 prefill-decode 分离架构扩展为 TEPD（tokenize-encode-prefill-decode），把基于 CPU 的分词和 GPU 视觉编码从 prefill 中拆出并独立扩缩容。团队已在 DeepSeek-V4.1-Flash-1214 部署中实现该架构，并报告生产环境的 p95 首 token 延迟（TTFT）降低 51.9%，每秒处理的 prompt token 增加 24.2%；其分词服务完全运行于 CPU，整个生产部署由 4 个单 GPU 编码器副本支撑。Cloudflare 计划将 TEPD 应用于服务中的所有模型，但现有量化结果仅来自上述 DeepSeek 部署，不能据此推断其他模型也会获得相同收益。

rss · Cloudflare AI · 12月23日 20:11

**「背景」** Cloudflare 此前的 PD 分离方案只将计算密集型 prefill 与内存密集型 decode 分开扩缩容，而完整的多模态请求在此之前仍需依次完成 CPU 分词、图片预处理和 GPU 视觉编码。TEPD 将这些前置阶段也拆分；由于图片元数据和图片 embedding 缓存原先仅限单个 pod，KV cache 却通过 Mooncake 在 prefill pod 间共享，新架构可让缓存命中请求避免重复图片处理。

**「影响」** 对 Workers AI 的运维方而言，TEPD 允许分词、视觉编码、prefill 和 decode 分别按流量扩容，减少 CPU 分词排队导致 GPU 等待的情况，并将视觉编码器的内存占用从 prefill pod 中分离。架构还支持无需 session affinity 提示的 KV-cache 感知路由，并可跳过缓存请求的重复图片预处理与编码；评估其他模型时仍应采用各自上线后的实测结果，而不是直接套用 DeepSeek 部署的指标。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://blog.cloudflare.com/tepd-disaggregation/">Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation</a></li>

</ul>
</details>

**标签**: `#inference-serving`, `#model-serving-architecture`, `#open-weight-models`, `#disaggregated-inference`, `#time-to-first-token`

---

<a id="item-tech-news-4"></a>
### [Boxbox 让编码代理在任务中改写自身运行框架](https://the-decoder.com/coding-agents-can-pause-their-own-work-to-rewrite-the-software-that-runs-them/) ⭐️ 7.0/10

**级别**: 核心必看

微软研究团队提出的 Boxbox 允许编码代理在任务执行中暂停工作，修改承载其运行的执行框架（harness）。The Decoder 报道称，在真实软件项目测试中，它生成的代码比多数替代方案更快、成本更低；但该系统仍缺少投入生产所需的保障措施。现有报道没有给出这些成本与速度结论的具体数值，也未说明 Boxbox 是否已作为正式产品发布。

rss · The Decoder · 12月23日 15:06

**「工作原理」** 这里的运行框架（harness）是负责调度编码代理及其工具、执行流程的软件层；Boxbox 改写的正是这层框架。资料描述的流程是，当代理请求修订时，执行内核会暂停当前任务并启动一次代理审查会话，让代理在长任务期间修订其可执行框架。

**「工程影响」** 一项评测记录显示，在运行预算的第二阶段（第 2 至第 4 小时），Boxbox 的加速倍率从 1.530 倍升至 1.702 倍，而对照系统 Frozen 从 1.410 倍升至 1.442 倍并趋于平台期；这为运行中由代理触发框架修订的效果提供了研究证据，但不是生产环境验证。资料明确将 Boxbox 定位为研究原型，而非已经可投产的自修改代理框架；固定计划的审查还可能打断代码变更的提出、实现和评估，因此工程团队不宜直接部署，应重点验证审查触发与变更评估机制。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://the-decoder.com/coding-agents-can-pause-their-own-work-to-rewrite-the-software-that-runs-them/">Coding agents can pause their own work to rewrite the software that runs them</a></li>
<li><a href="https://letsdatascience.com/news/boxbox-lets-coding-agents-rewrite-their-own-harness-mid-task-fdd048d5">BoxBox lets coding agents rewrite their own harness mid-task</a></li>
<li>BoxBox lets coding agents rewrite their own harness mid-task | LDS</li>
<li>BOXBOX: agents pit-stop mid-run to rewrite… · AGI Hunt</li>
<li>BoxBox: Recursive Harness Self-Improvement for Long-Running Performance Optimization</li>
<li>BOXBOX: Recursive Harness Self-Improvement for Long-Running Performance Optimization</li>

</ul>
</details>

**标签**: `#coding-agents`, `#self-modifying-agents`, `#agent-harness`, `#microsoft-research`, `#ai-coding-tools`

---

<a id="item-tech-news-5"></a>
### [Claude Code Projects 支持跨项目互发消息](https://aihot.news/items/t3bd6x87vubkrwolclmuaofcn) ⭐️ 7.0/10

**级别**: 核心必看

Claude Code 的 Projects 现已支持项目之间互发消息：每个项目保留自己的上下文，用户在发起项目中直接向 Claude 提出需求，Claude 会向目标项目发消息并把答案带回原聊天。该能力面向 Pro、Max 和 Ultra 用户开放；现有公告没有披露通信协议、速率或失败处理等实现与限制。

rss · AI 热榜 · 12月23日 20:01

**「功能背景」** Claude Code 的 Projects 将相关工作组织为共享代码仓库、说明和内存的并行云会话，同时让每个项目保有独立上下文。Anthropic 官方变更日志将跨项目互发消息标为 beta；用户可在 Project settings &gt; General 关闭“让此项目与其他项目互发消息”，关闭后项目的 Always allow 选择也会被清除。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://aihot.news/items/t3bd6x87vubkrwolclmuaofcn">Claude Code Projects 支持项目间互相发消息</a></li>
<li><a href="https://code.claude.com/docs/en/claude-projects">Let Claude coordinate ongoing work with Projects</a></li>
<li><a href="https://code.claude.com/docs/zh-CN/claude-projects">让 Claude 通过 Projects 协调持续进行的工作 - Claude Code Docs</a></li>
<li><a href="https://claude.com/changelog/projects-can-message-each-other">Projects can now message each other | Claude by Anthropic</a></li>

</ul>
</details>

**标签**: `#Claude Code`, `#coding agents`, `#multi-agent messaging`, `#project context`, `#developer workflow`

---

<a id="item-tech-news-6"></a>
### [智谱开放 GLM-5.4 权重并支持四种推理框架](https://aihot.news/items/hxbj8e55vff0f2q7icfaqk9yr) ⭐️ 7.0/10

**级别**: 核心必看

智谱现已通过 Hugging Face 开放 GLM-5.4 模型权重，面向希望自行托管模型的开发者。公告称这是智谱首个采用 Loop Transformer 架构的旗舰模型，并明确支持 SGLang、vLLM、TokenSpeed 和 Transformers 部署。现有内容未披露许可证、硬件需求、基准结果或具体限制，因此“开放权重”不能进一步等同于完整的开源授权范围。

rss · AI 热榜 · 12月23日 15:49

**「从模型上线到权重开放」** Loop Transformer 的关键机制是让一组共享权重的层循环执行，在参数量不变的情况下增加有效计算深度，智谱官方文档将其描述为 GLM-5.4 的核心架构。2026 年 11 月 23 日的报道显示，模型当时已经上线、权重仍计划后续开放，而本次变化是权重现已开放并明确支持四种推理框架。

**「对自托管团队的影响」** 采用 SGLang、vLLM、TokenSpeed 或 Transformers 的团队现在可以把 GLM-5.4 作为现有推理栈中的自托管候选；实际接入前仍需核对许可证、硬件需求和模型限制，因为公告未提供这些信息。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://aihot.news/items/hxbj8e55vff0f2q7icfaqk9yr">智谱 GLM-5.4 开源发布，首个基于 Loop Transformer 架构的旗舰模型</a></li>
<li><a href="https://docs.bigmodel.cn/cn/guide/models/glm-5.4">GLM-5.4 - 智谱AI开放文档</a></li>
<li><a href="https://www.cls.cn/detail/2542894">实测智谱GLM-5.4：以Loop Transformer实现泛Coding，代码可驱动3D、视...</a></li>
<li><a href="https://cloud.tencent.com/developer/article/2792106">智谱发布 GLM-5.4：国产首款 Loop Transformer 旗舰，750B 参数实现 3...</a></li>

</ul>
</details>

**标签**: `#开放权重模型`, `#Loop Transformer`, `#模型部署`, `#推理框架`

---

<a id="item-tech-news-7"></a>
### [Pydantic AI 发布智能体模型注册表](https://pydantic.dev/articles/how-to-choose-an-llm-for-ai-agents) ⭐️ 7.0/10

**级别**: 核心必看

Pydantic AI 发布模型注册表，收录 264 个模型，并提供价格、供应商和示例代码，帮助开发者为智能体选择底层大语言模型。其中 57 个模型完成了六项 Agent 基准；这些得分由 Pydantic AI 自行运行获得，应视为项目方的自测结果。

rss · AI 热榜 · 12月23日 09:00

**「智能体模型的选型维度」** 智能体选型需要把成本、提供方和任务表现等信息结合起来考虑，而不只是比较模型名称。注册表将价格、供应商、示例代码与具体模型的 Agent 基准结果关联到同一条目，便于开发者进一步评估集成方式与适用性。

**「对模型选型的影响」** 开发者可以查阅 264 个模型的价格和供应商信息，并参考示例代码；对其中 57 个已测模型，还可查看六项 Agent 基准的自测得分。由于基准尚未覆盖全部模型，未列出得分不能被解读为表现较差或未通过测试。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://pydantic.dev/articles/how-to-choose-an-llm-for-ai-agents">Pydantic AI 如何为智能体选择合适的大语言模型</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#LLM selection`, `#Pydantic AI`, `#agent benchmarks`, `#developer tooling`

---

<a id="item-tech-news-8"></a>
### [自然写开源：中文去 AI 味的命令行、MCP 与 Claude Code Skill](https://www.v2ex.com/t/1267027#reply0) ⭐️ 7.0/10

**级别**: 核心必看

作者 cwh8596673 开源了「自然写」（ziranxie），一个专门改写中文稿子、去除 AI 腔的工具，提供网页版（zrx.plannote.cn，注册送 3000 字）、命令行（npx ziranxie 文章.md -o auto）、MCP（可接入 Claude Desktop、Cursor、Codex）以及 Claude Code 插件（/plugin install qu-ai-wei --marketplace Cunwo/ziranxie，Skill 与 MCP 一并安装）四种入口。改写由作者自训练的模型按段执行，每段完成后校验数字、金额、单位不变且长度差异不过大，未通过的段落直接保留原文，例如不会把「2.3 亿」改成「两亿多」。客户端以 MIT 协议开源、零依赖，代码位于 github.com/Cunwo/ziranxie；仓库内另附一份不需 Key 即可使用的去 AI 味 Skill，本质是一份中文 AI 腔常见写法清单（套话开头、排比三连、空泛拔高、万能结尾，分小说、公众号、论文三类）。作者提到用朱雀检测基本都显示「100% 人工」，但帖子未给出对照样本、样本量或评测数据。

rss · V2EX AIGC · 12月23日 08:49

**「背景」** 去除 AI 腔的主要风险是改写过程中顺带改动事实与数值，因此该工具把「按段改写 + 关键数值校验 + 校验不过就保留原文」设为默认策略，而不是追求整篇统一润色。仓库中的 Skill 走的是另一条路径：它是一份清单式提示词，交给用户本地已有的 AI 逐句改写，因此不配置 Key 也能运行。而 MCP 与 Claude Code 插件市场是把这套能力嵌入编辑器与编码代理的现成通道，这构成了作者同时提供命令行、MCP、Skill 三种分发方式的理由。

**「影响」** 对需要交付中文稿件的编辑与开发者，这套工具把改写风险显式化：数字、金额、单位被列为不可变项，长度差异受限制，校验不通过即回退原文，使批量去除套话而不牺牲事实成为可行做法。MCP 与 Claude Code 插件让用户可在 Claude Desktop、Cursor、Codex 或 Claude Code 内直接触达同一能力，命令行则可用于本地 Markdown 文件处理。使用时需注意限制：开源范围仅限 MIT 协议、零依赖的客户端，自训练改写模型未公开，网页版注册仅赠送 3000 字，且帖子没有提供改写前后对照或评测数据，「朱雀 100% 人工」只是作者单方说法，不足以据此判断实际效果。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://www.v2ex.com/t/1267027#reply0">做了个中文去 AI 味的工具，命令行 / MCP / Skill 都开源了</a></li>

</ul>
</details>

**标签**: `#AI写作工具`, `#MCP`, `#Claude Code`, `#开源CLI`, `#中文内容处理`

---

### 更多动态

<a id="item-tech-news-9"></a>
#### [OpenCode 发布 Rust 原生终端客户端 preview.9](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.9) ⭐️ 6.0/10

Anomaly 发布 \`cli-rs-v0.1.0-preview.9\`，面向 OpenCode 终端用户：新增以 Rust 编写的 \`opencode-native\` 客户端，其界面和工作方式类似 \`opencode\` TUI，并复用下载包内附带的服务器。此版本提供共 8 个平台目标，新增 Linux musl 的 x86\_64、aarch64 静态构建及经签名的 Windows ARM64 构建，并内置 \`opencode\` 2.6.7。新功能包括通过服务器的 \`session\_asset\` 索引懒加载媒体库、缓存脚本插件读取快照、新增 \`/restart\` 命令和支持 \`NODE\_EXTRA\_CA\_CERTS\`，同时修复 Mini、ACP、Windows 文件重命名与路径处理等问题。它仍是预览版：开发方曾在 Linux x64 上实际运行客户端，并在 CI 中对 Linux 和 Windows 运行完整测试套件；macOS、Windows 及 Linux ARM64/musl 构建虽已在 CI 中完成构建和签名或验证，但尚未逐一进行交互测试。

github · github-actions\[bot\] · 12月23日 17:54

<a id="item-tech-news-10"></a>
#### [Inferrax：23 GiB 运行 95B MoE 方案](https://github.com/erfanzar/inferrex) ⭐️ 6.0/10

开源项目 Inferrax 面向 Apple Silicon，公开了以 Rust 和 Metal 4.1 实现的实验性 LLM 推理与服务引擎；项目主张让 95B 级 MoE 模型以约 23 GiB 内存驻留。其 \`serve\` 示例把 Qwen4-35B-A3B、MXFP4 量化与 DFlash2 草稿模型组合成 speculative decoding 路径，以减少主模型逐 token 解码开销。不过，23 GiB 内存占用、275 tok/s 吞吐及与贪心解码一致的输出目前都是项目方主张；早期用户还报告了格式指引不清和明显更低的实际吞吐，因此它尚不能被当作已独立验证的 MLX 替代品。

hackernews · erfanzar · 12月23日 13:43 · [社区讨论](https://news.ycombinator.com/item?id=51022963)

<a id="item-tech-news-11"></a>
#### [Claude Code 被称已生成 Anthropic 近乎全部合并代码](https://simonwillison.net/2026/Dec/23/boris-cherny/) ⭐️ 6.0/10

Claude Code 团队负责人 Boris Cherny 称，Claude 在 Anthropic 合并代码中的占比，已从 2025 年 2 月 Claude Code 发布时的低个位数百分比升至十五个月后的 80% 以上，如今达到“近乎 100%”；他还表示自己已超过一年没有手写代码。他称 Claude Code 团队已经放弃长期路线图，转而持续优化迭代流程，并据此决定下一步开发内容。这些数字来自负责人的内部自述，原文未说明统计口径，也未提供独立验证。

rss · Simon Willison · 12月23日 10:29

<a id="item-tech-news-12"></a>
#### [Google Creative Lab 开源 GemJam 八项音乐智能体技能](https://the-decoder.com/google-creative-lab-open-sources-eight-skills-that-teach-ai-agents-music-theory-and-browser-audio/) ⭐️ 6.0/10

Google Creative Lab 在 GitHub 发布开源包 GemJam，面向开发者提供八项可混搭的 AI 智能体音乐技能。功能包括音乐理论、记谱、MIDI 控制和浏览器音频，可用于构建数字音乐教师或交互式爵士三重奏等应用；项目明确不是 Google 官方产品。

rss · The Decoder · 12月23日 15:45

<a id="item-tech-news-13"></a>
#### [Muse-Glimmer 1.5 新增 16GB 级 GGUF 量化版](https://www.v2ex.com/t/1266930#reply12) ⭐️ 6.0/10

ISTA-DASLab 提供了 Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF，社区报告称其文件大小低于 16GB，可装入配备 16GB 显存的 NVIDIA P100。报告还称，该配置可支持 1M 上下文，此时解码速度降至个位数 tok/s；将上下文降至 262k 时，解码速度可维持在 10 tok/s。帖子声称其能力强于“qwen3.8 flash next”，但未提供基准方法，因此该比较及上述吞吐数据均不能视为已经独立复现的结论。

rss · V2EX LocalLLM · 12月23日 05:32

<a id="item-tech-news-14"></a>
#### [用户报告：开启 Daybreak 权限后，模型仍拒答 CTF 逆向任务](https://news.ycombinator.com/item?id=51027707) ⭐️ 5.0/10

Hacker News 用户 stackghost 发布实测报告称，即便持有据称可削弱安全限制的 Daybreak Blue 访问权限，Daybreak 6.1-Sol 在 rootkit.zone 的圣诞主题迷你 CTF 中仍拒绝破解第 2 题的 XOR「加密」，并在对第 3 题的 Go 二进制做静态分析时因发现 sbox、rkeys 等符号而主动停止，声称无法协助绕过密码学保护。面对追问，该模型自述：仅凭 sbox 与 rkeys 这两个符号名，它没有确认取得 flag 是否真的需要密码分析。全部证据来自单个用户的一次操作记录，没有官方确认、对照实验或基准数据；帖中「Anthropic 的劣化具有传染性」这一结论属于作者本人的判断。

hackernews · stackghost · 12月23日 19:26

<a id="item-tech-news-15"></a>
#### [Moonshot 发布 Kimi K3.2 Flash 模型与 API 快速上手文档](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) ⭐️ 4.0/10

Moonshot 推出面向开发者的新模型 Kimi K3.2 Flash,并在 Kimi API 平台提供了快速上手文档\(该条目发布于 2026 年 12 月 23 日\)。发布公告中提到浏览器操作\(browser use\)能力,同时也列出了以“Scope overreach”\(范围过度\)概括的局限,包括“过度探索”\(over-exploring\)的行为。截至该条目,模型的参数规模、架构细节\(MoE 与否、激活参数量\)、定价与基准成绩在所给材料中均未披露,社区中也有人直接就此提问。

hackernews · ma2kx · 12月23日 06:27 · [社区讨论](https://news.ycombinator.com/item?id=51019176)

<a id="item-tech-news-16"></a>
#### [OpenAI 持久模式、Skydive 与 Dots](https://latent.space/p/openai-agentic-modes/) ⭐️ 4.0/10

据 Latent Space 采访 OpenAI 开发者体验与社区负责人 Vaibhav “VB” Srivastav，GPT‑6.3 Astra 新增的持久模式（persistent mode）已在 Codex 中推出，并可通过 Responses API 使用；开发者可启动单个任务，让它独立工作数小时、有时超过一天，同时判断任务进展。Srivastav 将其解释为把整个任务放进一个“单一、巨大的回合”，用于替代会在回合之间丢失上下文的 goal mode；他称适用场景包括代码迁移、代码库升级和安全审计，并用从 OpenAI 开发者文档删除 20,000–30,000 行代码说明效果。同一采访还称，刚推出的 Skydive 是语音优化的 Computer Use 产品，速度为原版的 10 倍，也接受文本输入；它基于 2026 年 10 月发布的 GPT‑6.1 Terra，向 ChatGPT 桌面版 Mac 和 Windows 的部分付费方案提供，英国和欧洲的可用性较受限。OpenAI 的个人代理 dots 在报道中被描述为已“全球铺开”，但现有摘录没有给出其具体功能或可评估的实现细节。

rss · Latent Space · 12月23日 15:00

<a id="item-tech-news-17"></a>
#### [micro1 逾 1 亿美元收购 OpenHands](https://latent.space/p/ainews-openhands-micro1/) ⭐️ 4.0/10

micro1 CEO Ali Ansari 宣布以超过 1 亿美元收购开源编码代理 OpenHands，金额包括员工留任方案；OpenHands 当时拥有 28 名员工，包括创始人。swyx 的粗略估算称，这相当于每名工程师约 400 万美元、每个 GitHub star 超过 1,000 美元。micro1 表示，它此前已是 OpenHands 的最大客户之一，并使用真实代理运行记录为 AI 实验室构建训练环境和评测。

rss · Latent Space · 12月23日 07:44

<a id="item-tech-news-18"></a>
#### [《The Pragmatic Engineer》2026 回顾：Clawd 更名 OpenClaw](https://newsletter.pragmaticengineer.com/p/the-pragmatic-engineer-in-2026) ⭐️ 4.0/10

《The Pragmatic Engineer》的 2026 年终回顾把能够连接外部服务的个人 AI 代理列为年度主线：Peter Steinberger 展示的“Clawd”接入了 WhatsApp、电子邮件和电脑，作者称几名此前未用过 AI 的朋友在几天内用满了价值 $200 的 Max 订阅。Clawd 随后引发“Claw-mania”，项目改名为 OpenClaw，Steinberger 加入 OpenAI；作者据此认为，代理能力的提升已经开始改变工程实践。这个开篇案例只是采用度轶事，没有提供代理实现、基准测试、已知限制或可复用的工程方法。

rss · The Pragmatic Engineer · 12月23日 13:02
{% endraw %}

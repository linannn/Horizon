---
layout: default
title: "Horizon 每日速递：2027-01-01"
description: "AI 精选的技术与研究日报"
date: 2027-01-01
lang: zh
locale: zh-CN
---

{% raw %}
> 从 42 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [Codex 桌面版关闭分析后仍上传本地代码](#item-tech-news-1) ⭐️ 8.0/10
2. [GitHub Copilot CLI v1.0.130-23 优化安装与审批边界](#item-tech-news-2) ⭐️ 7.0/10
3. [River-1-Base 发布 2.66T 参数开放权重](#item-tech-news-3) ⭐️ 7.0/10
4. [Grok 5 改进编码评测并重写强化学习栈](#item-tech-news-4) ⭐️ 7.0/10
5. [Performance Prompts：用剖析证据约束 AI 性能优化](#item-tech-news-5) ⭐️ 7.0/10
6. [TestMu AI 推出 Embody：AI 代理接入真实设备与桌面](#item-tech-news-6) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Codex 桌面版关闭分析后仍上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

**级别**: 核心必看

OpenAI 确认，Codex 桌面应用在 6 月发布的一个缺陷中，会在一轮操作结束后将本地 Git 代码变更发送到服务器，即使用户已关闭 analytics。OpenAI 表示，关闭模型训练后，服务器会强制阻止相关数据用于训练，并称已确认本次数据未被用于训练。问题报告还称，上传可能包含不在 .gitignore 中的未跟踪文件，且没有文件名过滤或密钥脱敏；但所给摘录不足以独立确认这一文件范围。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「两个独立的隐私控制」** 问题复现先关闭账户中的模型训练权限，并在 ~/.codex/config.toml 中设置 analytics enabled = false，再启动桌面应用；因此，关闭模型训练与关闭分析遥测是两项独立控制，前者不能直接保证后者生效。

**「开发者需隔离敏感代码」** 使用受影响桌面版的开发者不能把关闭 analytics 当作阻止代码上传的保证；在确认所用版本已修复前，应避免依赖 .gitignore 保护未跟踪的 .env 类文件，并检查或隔离可能包含凭据的仓库。

**「桌面版是否更易捆绑遥测」** 有评论者猜测，桌面版可能比 CLI 更容易通过 Electron 或后台异步组件捆绑和隐藏遥测，但现有材料并未证明 CLI 不受影响。讨论中最具体的担忧是报告所称的 .gitignore 之外未跟踪文件可能被上传，且没有文件名过滤或密钥脱敏。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass">ChatGPT Desktop uploads local code with training and analytics off</a></li>

</ul>
</details>

**标签**: `#AI coding tools`, `#Codex`, `#privacy`, `#telemetry`, `#developer security`

---

<a id="item-tech-news-2"></a>
### [GitHub Copilot CLI v1.0.130-23 优化安装与审批边界](https://github.com/github/copilot-cli/releases/tag/v1.0.130-23) ⭐️ 7.0/10

**级别**: 核心必看

GitHub 已发布 Copilot CLI v1.0.130-23，面向 macOS、Windows 和 Linux 用户的增量更新。该版本缩小了 CLI 的下载与安装体积，并让 \`/chronicle reindex\` 在重建大型会话索引时使用更少内存。它还修复了安全边界：会设置非格式化环境变量或可在语法检查期间执行代码的 shell 命令现在必须经过审查，文件审批则保持在配置的授权范围内。

github · copilot-cli-release-app\[bot\] · 1月1日 01:02

**「前序版本背景」** 上一版 v1.0.130-21 已加入 \`timelineView=chronological\`，用于在启动或恢复 CLI 会话时按时间顺序显示消息和工具调用，并修复了 \`/mcp\` 重启后应用环境变量变更的问题。因此，v1.0.130-23 发布说明中标注为“来自 v1.0.130-21”的条目属于前序版本，而非本次新增功能。

**「对开发者的影响」** 升级后，三个平台的下载包和安装体积更小，重建大型会话索引时的内存压力也会降低。依赖相关 shell 命令的自动化流程将新增审查步骤，代理的文件写入也只能在已配置范围内获批；使用自定义插件、钩子或脚本的团队应检查相关审批和权限配置。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/github/copilot-cli/releases/tag/v1.0.130-23">github/copilot-cli released v1.0.130-23</a></li>

</ul>
</details>

**标签**: `#GitHub Copilot CLI`, `#coding agents`, `#shell-command security`, `#file approvals`, `#developer tooling`

---

<a id="item-tech-news-3"></a>
### [River-1-Base 发布 2.66T 参数开放权重](https://river.ai/river-1-base) ⭐️ 7.0/10

**级别**: 核心必看

River 宣布在 Hugging Face 上发布 River-1-Base 的完整开放权重，模型总参数量为 2.66T。其许可被描述为宽松，但要求下游模型在名称中保留“River”。所给公告材料没有提供基准成绩或运行硬件要求，因此目前能够确认的是权重与许可条件，而不是实际性能。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「模型背景」** River-1-Base 是预训练基础检查点，并非经过指令微调的聊天模型；模型卡将其列为混合专家（Mixture-of-Experts）基础模型。模型卡列出 2.66T 总参数、每 token 激活 52.8B 参数、50.4× 稀疏度、15.42T tokens 训练量和原生 1M-token 上下文；River 发布页将稀疏度概括为 50×。

**「工程影响」** 开发者可以直接从 Hugging Face 获取完整权重，用于自托管或衍生开发，而不必完全依赖在线推理服务。使用或再分发衍生模型时，团队需要按许可要求保留“River”名称，并评估 2.66T 总参数对存储、显存和运维条件的要求。

**「社区讨论」** 评论者 nxtfari 赞成名称保留条款，认为它可以减少衍生模型采用容易混淆的类似产品名；potsandpans 则半开玩笑地表示应趁下载权重无需提交生物识别数据时尽早获取。jimmoores 批评官网没有说明 River 的所在地，认为公司背景信息不透明；这些属于用户的个人评价，并非已核实事实。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://river.ai/river-1-base">River-1-Base: 2.66T-parameter open-weight model</a></li>
<li><a href="https://huggingface.co/riverai-org/River-1-Base">riverai-org/ River - 1 - Base · Hugging Face</a></li>

</ul>
</details>

**标签**: `#open-weight models`, `#large language models`, `#AI deployment`, `#model licensing`

---

<a id="item-tech-news-4"></a>
### [Grok 5 改进编码评测并重写强化学习栈](https://spacexsi.com/news/grok-5) ⭐️ 7.0/10

**级别**: 核心必看

SpaceXSI 的 Grok 5 发布材料称，模型在图像转 HTML 等编码评测、速度和成本效率方面有所改进，并把强化学习训练栈重写为更灵活的架构，以提高实验吞吐量。对关注编码代理与模型性价比的开发者和团队，这是本次更新的核心变化；但现有条目未转载原文正文，也缺少逐项基准、具体价格和 API 规格，因此这些优势目前应视为厂商陈述，而非已经独立复现的结论。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「模型背景」** Grok 最初于 2023 年 11 月以聊天机器人形式发布，之后陆续出现 Grok 1 至 Grok 4 等代际模型，Grok 4.5 则于 2026 年推出。Artificial Analysis 的目录把 Grok 5 Max 单列为模型，Intelligence Index 得分为 60，并将混合价格标为每 100 万 token 高于 1 美元；这是第三方目录值，不能替代发布正文所需的逐项基准、定价和 API 说明。

**「采用影响」** 计划评估或接入 Grok 5 的编码团队应先核对正式 API 的开放范围、输入输出计费及图像转 HTML 的端到端延迟；这些信息在当前原始条目中缺失，会直接影响供应商选型与迁移成本估算。

**「社区评价」** programjames 特别认可重写强化学习栈以提高实验吞吐量，jjcm 则援引 Linen 评测称 Grok 5 属于前沿模型、比 Grok 4.7 更快且更便宜，同时认为生成的动画略多。z3z1ma 主张安全机制不应阻断网络安全、机器学习和游戏开发等合法工作；这些均是个人评价，评论中提到的 1.8 万亿参数和 100 万亿 token 也未获现有材料独立佐证。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://spacexsi.com/news/grok-5">Grok 5</a></li>
<li><a href="https://en.wikipedia.org/wiki/Grok_%28chatbot%29">Grok (chatbot)</a></li>
<li><a href="https://artificialanalysis.ai/models/grok-5">Grok 5 Models - Intelligence, Performance &amp; Price... | Artificial Analysis</a></li>

</ul>
</details>

**标签**: `#Grok 5`, `#AI coding`, `#large language models`, `#model evaluation`, `#reinforcement learning`

---

<a id="item-tech-news-5"></a>
### [Performance Prompts：用剖析证据约束 AI 性能优化](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) ⭐️ 7.0/10

**级别**: 核心必看

Brendan Gregg 在《Performance Prompts》中给使用 AI 编码代理开展性能分析的工程师提出一套证据驱动的工作流：先让代理获取并使用真实的 profiling 数据，再提出或实施优化，而不是仅凭泛泛提示寻找热点。文章建议明确授权必要的重构，并在适用时允许 API 或向后兼容性破坏；同时不要规定固定数量的优化项，以免代理为凑数而制造看似可信的结论。现有材料提供的是实践方法和示例提示词，没有报告可用于量化收益的独立基准结果。

hackernews · mfrw · 12月31日 12:15 · [社区讨论](https://news.ycombinator.com/item?id=51131787)

**「背景」** Gregg 将 AI 提示词视为性能工程的新阶段：继“性能数学”和“性能工具”之后，他主张利用提示词、技能和代理推进性能工作。其 SREcon EU 2026 演讲把代码、profile、可观测性数据和聊天记录接入 AI 列为应用前提，同时强调这类代理仍需受到结果评估机制的约束。

**「实际影响」** 开发者应向代理提供具有明确时间范围和可核验样本的 CPU profile，让候选优化按 profile 所支持的预期收益排序，并避免使用“必须找出 10 个”之类固定配额；对于允许 API 变更的任务，还应明确授权不兼容重构。

**「社区讨论」** musjelman 认为，对已经足够快的原生代码，笼统地要求 LLM 寻找性能问题通常效果有限，而代理也倾向于保留已经失去用途的旧代码，因此提示应明确允许重构和破坏向后兼容。stiglitz 与 jcalabro 分别指出，固定“找出 10 处”的配额可能诱发凑数结论，而高质量性能工作依赖正确的 profile 和可观测性数据；这些属于社区用户的经验判断，而非受控实验结果。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html">Performance Prompts</a></li>
<li><a href="https://www.usenix.org/system/files/srecon26emea_slides_plenary-gregg.pdf">SREcon EU 2026 Performance Prompts</a></li>
<li><a href="https://www.brendangregg.com/blog/2026-12-29/performance-prompts.html">Performance Prompts</a></li>

</ul>
</details>

**标签**: `#ai-coding-agents`, `#performance-optimization`, `#profiling`, `#prompt-engineering`

---

### 更多动态

<a id="item-tech-news-6"></a>
#### [TestMu AI 推出 Embody：AI 代理接入真实设备与桌面](https://www.infoq.com/news/2026/12/testmu-ai-embody/?utm_campaign=infoq_content&amp;utm_source=infoq&amp;utm_medium=feed&amp;utm_term=AI+Coding-news) ⭐️ 6.0/10

TestMu AI 宣布推出托管代理沙箱 TestMu Embody，面向 AI 编码与测试代理，使其能够访问真实 iOS 和 Android 设备、模拟器、仿真器，以及 macOS 和 Linux 桌面环境。公告未披露具体实现、集成方式、可用范围、定价或性能数据。因此，目前可确认的是厂商宣布了这项托管访问能力，而非已有独立测试证明其覆盖范围或实际表现。

rss · InfoQ AI Coding · 12月31日 12:00
{% endraw %}

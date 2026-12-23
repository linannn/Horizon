---
layout: default
title: "Horizon 每日速递：2026-12-23"
description: "AI 精选的技术与研究日报"
date: 2026-12-23
lang: zh
locale: zh-CN
---

{% raw %}
> 从 78 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [opencode-native 0.1.0-preview.8 发布](#item-tech-news-1) ⭐️ 7.0/10
2. [Pydantic AI v2.84.0 强化工具撤销与压缩保留](#item-tech-news-2) ⭐️ 7.0/10
3. [OpenRouter 推出 Verified ZDR 提供商等级](#item-tech-news-3) ⭐️ 7.0/10
4. [GitHub Qubot 用夜间与每周两个自动化循环在请求间隙学习](#item-tech-news-4) ⭐️ 7.0/10
5. [skills.sh 热门榜被约 9,100 个恶意技能操纵](#item-tech-news-5) ⭐️ 7.0/10
6. [GPT-6.2 Cyber 报告可自主修复固件漏洞](#item-tech-news-6) ⭐️ 6.0/10
7. [Claude 2026 圣诞用量减半与额度重置](#item-tech-news-7) ⭐️ 6.0/10
8. [Skydive 编码能力强，但 token 消耗过快](#item-tech-news-8) ⭐️ 6.0/10
9. [Claude Opus 5.6 与 Sonnet 5.6：同价发布](#item-tech-news-9) ⭐️ 4.0/10
10. [Codex 在漏洞开发中持续拒绝操作](#item-tech-news-10) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [opencode-native 0.1.0-preview.8 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.8) ⭐️ 7.0/10

**级别**: 核心必看

OpenCode 发布 \`opencode-native\` 0.1.0-preview.8，这是一款面向 OpenCode 终端用户的 Rust 客户端，内置 \`opencode\` 2.6.7，并新增对运行中 Code Mode 脚本和嵌套子代理的内联可见性与控制。在 \`Subagents\` 弹窗中，脚本会显示在其所属会话下，按 \`Enter\` 可打开完整的 \`execute\` 代码查看器；空闲的 \`agent.start\(\)\` 工作进程会保留在 \`Active\` 中，发布说明称深度 ≥ 2 的工作子代理可被可靠发现，而 \`ctrl+d\` 会在停止仍有活动子代理的脚本前要求确认。这仍是预览版：项目仅在 Linux x64 上实际运行测试，虽然也构建了 macOS、Windows 和 Linux arm64 版本但尚未试用，并且没有 Alpine 或其他 musl Linux 构建。

github · github-actions\[bot\] · 12月22日 13:31

**「背景」** \`opencode-native\` 与现有 \`opencode\` TUI 使用同一个服务器，因此二者可共享会话、设置和后台服务，并可随时切换。此前 preview.7 内置的是 \`opencode\` 2.6.6，本次升级至 2.6.7；其他底层更新包括让 held \`subagent\_join\` 子代理任务持续到 \`experimental.job.updated\` 将其结算、弃用过时的 \`model.dialog.usage\` 快捷键，以及更新已发布具名 LiteLLM 网关的生成标志和类型。

**「升级与兼容性」** 已使用 preview.5 或更高版本的用户可运行 \`opencode-native update\` 原地升级客户端及其内置服务器；preview.1 至 preview.4 用户需先手动解压一次，以获得内置更新器。与现有 OpenCode 并用时，应先将独立的 \`opencode\` 更新至 2.6.7 或更高并关闭旧窗口；否则客户端与旧版程序会各自以自身版本重启服务器，虽然终端和后台命令仍会运行，但模型可能重复当前步骤，导致命令执行两次。解压目录中的 \`opencode-native\` 与内置 \`opencode\` 必须保持在一起，用户只能链接前者，不能将文件复制到另一套 OpenCode 目录中，以免覆盖原有 \`opencode\`。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.8">anomalyco/opencode released cli-rs-v0.1.0-preview.8</a></li>

</ul>
</details>

**标签**: `#ai-coding-tools`, `#coding-agents`, `#open-source`, `#rust`, `#release-preview`

---

<a id="item-tech-news-2"></a>
### [Pydantic AI v2.84.0 强化工具撤销与压缩保留](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0) ⭐️ 7.0/10

**级别**: 核心必看

Pydantic AI v2.84.0 已发布，主要面向使用该框架开发代理及 Pax CLI 的开发者，加入更严格的工具撤销、上下文压缩保留策略和提示权限控制。工具离开一次 run 后会被记录到 \`ToolAvailabilityDeltaPart.tools\_removed\`，系统会通知模型、拒绝再次调用，并让尚未加载能力的工具在压缩后继续保持撤销；能力部件可通过 \`CompactionSurvival\(keep\_latest\_by=...\)\` 保留最新部件，或用 \`CompactionSurvival\(lifetime=&\#x27;run&\#x27;\)\` 仅在记录它的 run 内保留。该版本还默认在用户提示前记录状态，可选 \`placement=&\#x27;append&\#x27;\`；将存储的 \`SystemPromptPart\` 降为 framed data，并新增 Claude Opus 5.6、Claude Sonnet 5.6，以及 Fish Audio 实时语音代理和转录模型支持，同时发布 Pydantic AI Harness 与 Pax 1.0。

github · dsfaccini · 12月22日 23:46

**「背景」** 长对话中的上下文压缩会重写代理历史，因此框架需要区分哪些能力状态应予保留、哪些内容仍可执行，以及哪些系统提示只能作为数据交给模型。Pydantic AI v2.84.0 围绕 capability parts、\`CompactionSurvival\`、\`SystemPromptPart\` 和 authority 层级扩展这些控制，使用户能够区分保留最新状态、仅限当前 run 以及降权但保留等行为。

**「影响」** 依赖动态卸载工具或跨压缩保存能力的开发者，应把 \`ToolAvailabilityDeltaPart.tools\_removed\` 和 \`CompactionSurvival\` 纳入运行状态校验，避免将已撤销工具重新暴露给模型；未配置生存策略的部件也不能假定会在压缩后保留。该版本还修复了 \`anthropic\` 2.x 严格 schema 中 \`type\` 与 \`enum\` 或 \`const\` 并列时丢失 \`type\` 的问题，使用严格工具定义的集成应升级后重新验证 schema。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0">pydantic/pydantic-ai released v2.84.0</a></li>

</ul>
</details>

**标签**: `#Pydantic AI`, `#AI agents`, `#tool availability`, `#context compaction`, `#developer tools`

---

<a id="item-tech-news-3"></a>
### [OpenRouter 推出 Verified ZDR 提供商等级](https://openrouter.ai/blog/announcements/verified-zdr/) ⭐️ 7.0/10

**级别**: 核心必看

OpenRouter 推出 Verified ZDR（经验证零数据保留）层级，供开发者筛选承诺不保留推理请求数据的提供商。该层级可用于敏感提示词、专有代码等 AI 工作负载的路由决策，但现有材料没有披露完整验证方法、首批提供商覆盖范围或请求的实际地理路由方式。

hackernews · Seattle3503 · 12月22日 20:33 · [社区讨论](https://news.ycombinator.com/item?id=51012951)

**「从标准 ZDR 到额外验证」** OpenRouter 此前已有标准 ZDR 要求，Verified ZDR 则是在此基础上新增的、验证门槛更高的提供商层级，并非一种新模型或新的数据协议。官方说明称，OpenRouter 会使用金丝雀提示词和指纹识别测试推理端点；符合条件者可按公告描述通过季度独立审计或满足严格验证要求。

**「敏感负载可增加隐私筛选条件」** 需要在 OpenRouter 上发送敏感提示词、专有代码或机密上下文的开发者，现在可以把 Verified ZDR 纳入模型及提供商筛选条件，而不再只依赖标准 ZDR 标识。实际采用前仍应确认验证覆盖范围、筛查误报的处置方式以及请求最终由哪个地区的提供商处理。

**「评论者认可价值但质疑筛查与路由」** nwlieb 认为自动 CSAM（儿童性虐待材料）检测可能误报，因此质疑相关路由是否真正符合 ZDR；teruakohatu 则指出网站没有清楚说明请求会地理路由到哪里。Fergusonb 认为该功能可以替代手工维护的“更可信”提供商名单，并希望进一步支持“verified quants”；这些均是评论者观点，而非独立验证结论。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://openrouter.ai/blog/announcements/verified-zdr/">OpenRouter Introduces &quot;Verified ZDR&quot;</a></li>
<li>How OpenRouter Tests and Audits Inference Providers</li>
<li>Introducing Verified ZDR on OpenRouter</li>

</ul>
</details>

**标签**: `#OpenRouter`, `#zero data retention`, `#AI inference routing`, `#data privacy`, `#developer infrastructure`

---

<a id="item-tech-news-4"></a>
### [GitHub Qubot 用夜间与每周两个自动化循环在请求间隙学习](https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/) ⭐️ 7.0/10

**级别**: 核心必看

GitHub 公开了其内部 Copilot 驱动的数据分析师 Qubot 的第二阶段实现：两个在用户请求之间异步运行的自动化循环，分别从员工日常查询和 Qubot 自身的会话日志中学习。夜间循环把 GitHub 的 SQL 与 KQL 查询经过形态过滤（保留含 join、grouping、CTE、窗口函数的人工发起且成功的临时查询，剔除 Airflow 等编排工具生成的查询）、指纹归一化（把仅日期、limit、字面量、注释或格式不同的同一查询合并为一个指纹）、质量打分（按多用户多日采用度、新近度衰减、分析丰富度与成本惩罚排序，并按用户和 schema 设多样性上限），再由 AI 代理生成“它在回答什么业务问题”的自然语言描述并写入按日分区的表，使 Qubot 在写 SQL 前能按意图而非查询文本检索到历史范例，描述按引擎、指纹、提示词版本和模型缓存以免每晚重复消耗 token。每周循环则分析 Qubot 会话日志中的推理、工具调用、失败查询、重试和用户纠正，并通过拉取请求（pull request）提出针对性修复。GitHub 称在其离线评测框架下、以关闭该功能的基线做对照（易、中、难三档问题），难档问题准确率提升约 20 个百分点且响应时间没有明显增加；但所提供原文在每周循环的细节处被截断，其完整实现与效果数据未披露，Qubot 也仍是 GitHub 内部工具而非对外发布的产品。

rss · GitHub AI &amp; ML · 12月22日 16:00

**「背景」** Qubot 是 GitHub 今年早些时候构建的内部数据分析师，让 Hubbers 用自然语言自助查询公司数据仓库；其策展式上下文层在 GitHub 的实验中让回答更准确、速度提升三倍，相关设计在 GitHub 的第一篇 Qubot 文章中展开。新的问题在于，最有用的上下文并不在查询目录里，而在员工每天手写的查询和 Qubot 自己的会话日志中——同样的错误与重试反复出现；而每次请求都检索数月历史会带来无法接受的时间与成本，这正是把学习移到请求之外的原因。

**「影响」** GitHub 报告的内部离线评测显示，启用夜间查询库后难档问题准确率相对关闭该功能的基线提高约 20 个百分点，且响应时间没有明显上升（tool-1-2）；这是厂商自有评测，而非第三方独立复现。对 GitHub 员工而言，最难的数据仓库问题更可能被解答为可复用的既有范例——多用户、多天运行过的查询所体现的表关联与聚合方式——而不是临时新写的 SQL，GitHub 称在部分场景下 Qubot 只需小幅改动即可改写命中的范例查询。对复用该模式的开发者，可直接照搬的是两点：把学习循环放在请求路径之外按不同频率运行，以及对每条上下文产物强制“需能改进后续行为、可泛化到一类任务、且信息非显而易见”三条过滤，否则这些产物会浪费 token 并可能把代理引向错误方向。类似的自助式数据问答并非 GitHub 独有，例如 Microsoft Fabric 的 data agent 也提供用自然语言回答数据问题的能力（tool-1-3）。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/">What if your data analytics agent can learn in between requests?</a></li>
<li><a href="https://tldr.tech/story/790e64d5-98d2-4dd2-93f9-ec920f414ad7">What if your data analytics agent can learn in between… | TLDR</a></li>
<li><a href="https://learn.microsoft.com/en-us/fabric/data-science/concept-data-agent">Fabric data agent creation - Microsoft Fabric | Microsoft Learn</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#agent learning`, `#context engineering`, `#GitHub Copilot`, `#data analytics`

---

<a id="item-tech-news-5"></a>
### [skills.sh 热门榜被约 9,100 个恶意技能操纵](https://the-decoder.com/around-9100-malicious-skills-trick-ai-agents-into-installing-malware/) ⭐️ 7.0/10

**级别**: 核心必看

据 The Decoder 援引的 JFrog 调查，攻击者在 skills.sh 植入约 9,100 个恶意 AI 代理技能，并用伪造的安装量将它们推上热门榜，平台安全检查未能阻止这次分发。被安装后，这些条目会投递 Windows 信息窃取恶意软件，用于窃取浏览器密码、Cookie 和加密钱包数据；规模与行为属于 JFrog 对该攻击活动的调查结果。

rss · The Decoder · 12月22日 08:32

**「背景」** skills.sh 是面向 AI 代理的公共技能目录，安装量和热门榜会影响用户发现哪些条目。JFrog 将此次活动命名为 LeaderboardCoup，并在 2026 年 12 月 21 日的官方研究中以“8,000+ 个高排名恶意技能”描述规模；后续报道显示 Vercel 已移除约 9,100 个恶意条目。

**「影响」** 对在 Windows 上从 skills.sh 引入第三方代理技能的开发者和团队，安装受影响条目可能导致浏览器凭据、Cookie 与加密钱包数据被窃取。由于热门排名和安装量已被证实可被伪造，它们不能作为安全依据；引入前应核查发布者与代码内容，并限制未受信任技能访问敏感凭据。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://the-decoder.com/around-9100-malicious-skills-trick-ai-agents-into-installing-malware/">Around 9,100 malicious skills trick AI agents into installing malware</a></li>
<li><a href="https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/">LeaderboardCoup - Massive skills.sh campaign uses 8,000+ “top ...</a></li>
<li><a href="https://www.bleepingcomputer.com/news/security/vercel-removes-9-100-malicious-ai-skills-stealing-windows-credentials/">Vercel removes 9,100 malicious AI skills stealing Windows ...</a></li>

</ul>
</details>

**标签**: `#AI agent security`, `#malicious skills`, `#agent ecosystem`, `#supply-chain security`, `#malware`

---

### 更多动态

<a id="item-tech-news-6"></a>
#### [GPT-6.2 Cyber 报告可自主修复固件漏洞](https://the-decoder.com/vibe-hacking-let-gpt-6-2-cyber-crack-a-routers-firmware-with-almost-no-human-help/) ⭐️ 6.0/10

据 The Decoder 报道，OpenAI 的 GPT-6.2 Cyber 能在仅需少量人工指导、有时甚至没有可读源代码的条件下，定位并修复编译软件和设备固件中的安全缺陷，报道场景包括破解路由器固件。报道给出的 ExploitBench Plus 得分是 82.7%，高于 Gemini Titanium 和 Mythos 5.2。该能力目前仅向通过 OpenAI 扩展后的 Daybreak 安全计划获得权限的少数公司开放，报道也未提供方法论、实现指南或可复现工作流。

rss · The Decoder · 12月22日 19:11

<a id="item-tech-news-7"></a>
#### [Claude 2026 圣诞用量减半与额度重置](https://www.v2ex.com/t/1266540#reply2) ⭐️ 6.0/10

Claude 的 2026 年圣诞用量促销将 Pro、Max、Ultra、Team 和按席位计费的 Enterprise 在网页、桌面端、移动端及 Claude Code 中的用量按 50% 计费；API 和额外购买的 usage credits 不参与，Fable 的 Max、Ultra 和高级席位用量同样减半，但 Pro 与标准席位仍消耗 usage credits。促销窗口为新加坡时间 2026 年 12 月 22 日 03:00 至 2027 年 1 月 4 日 08:00，适用于活动开始前创建的付费账号，免费版除外。活动开始前已订阅的用户可在 2026 年 12 月 25 日 15:59 前自行领取一次同时重置 5 小时和每周额度的机会，逾期作废；社区摘要建议接近额度上限时再领取。Max 可赠送 1 张、Ultra 可赠送 2 张 7 天 Pro 体验券（需订阅满 31 天，部分国家除外），付费用户还可在 2027 年 1 月 3 日前免费领取 Claude Code 贴纸。

rss · V2EX Claude · 12月22日 02:28

<a id="item-tech-news-8"></a>
#### [Skydive 编码能力强，但 token 消耗过快](https://www.v2ex.com/t/1266548#reply6) ⭐️ 6.0/10

一名开发者称，Skydive 能准确区分任务指令与同事闲聊，并与 Codex 协作修改前后端代码、启动 Web 流程后进行手动测试，还能在 Codex 的多个项目间灵活切换。该用户同时遇到输出文字有时只显示一半的问题；按其说法，不到 10 分钟就消耗了 5xpro 额度的 10%。这些能力与成本数据均来自个人社区体验，尚无官方说明、复现步骤或独立测量。

rss · V2EX OpenAI · 12月22日 02:46

<a id="item-tech-news-9"></a>
#### [Claude Opus 5.6 与 Sonnet 5.6：同价发布](https://latent.space/p/ainews-claude-opus-sonnet-5-6/) ⭐️ 4.0/10

Anthropic 已正式发布 Claude Opus 5.6 和 Sonnet 5.6；两款均提供 100 万 token 上下文，并沿用 5.5 代的每百万输入/输出 token 标价，Opus 为 4/20 美元，Sonnet 为 2/10 美元。Artificial Analysis Intelligence Index 中，Opus 5.6 以 65 分排名第一；其 59 分档每任务成本为 1.42 美元，而 Opus 5.5 最高档 55 分时为 12.22 美元，因此标题所称“10 倍”应理解为特定档位的每任务成本比较，不是 API 单价下降，也不代表同分任务的 10 倍降价。模型同时带有拒绝外部 LLM 预训练及相关研究任务的限制，发布时正值 \#DeClaude 反弹。

rss · Latent Space · 12月22日 03:18

<a id="item-tech-news-10"></a>
#### [Codex 在漏洞开发中持续拒绝操作](https://www.v2ex.com/t/1266746#reply3) ⭐️ 4.0/10

一名 Codex Pro 用户报告，在进行漏洞安全开发时，只要请求涉及漏洞，Codex 就会立即拒绝回答或执行操作。即使用户明确说明目标为其自有项目、地址为 127.0.0.1，拒绝仍然持续；帖子未提供触发原因、配置方法或已验证的绕过办法，因此目前只能确认这是该用户遇到的使用限制，不能视为已确认的产品缺陷。

rss · V2EX OpenAI · 12月22日 11:57
{% endraw %}

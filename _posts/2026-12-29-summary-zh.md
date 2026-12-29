---
layout: default
title: "Horizon 每日速递：2026-12-29"
description: "AI 精选的技术与研究日报"
date: 2026-12-29
lang: zh
locale: zh-CN
---

{% raw %}
> 从 52 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [微信桥 0.3.9 支持微信处理 Codex 审批](#item-tech-news-1) ⭐️ 7.0/10
2. [Copilot CLI v1.0.130-13 收紧权限并修复代理工作流](#item-tech-news-2) ⭐️ 6.0/10
3. [Pydantic AI v2.85.0 增强持久化代理状态管理](#item-tech-news-3) ⭐️ 6.0/10
4. [Umber-Finch-check 开源排查 Claude 组件运行痕迹](#item-tech-news-4) ⭐️ 6.0/10
5. [Senior SWE-bench 显示精确提示提升编码代理正确率](#item-tech-news-5) ⭐️ 6.0/10
6. [Google 2027 年起要求 AI 代理获准访问 Ad Manager](#item-tech-news-6) ⭐️ 6.0/10
7. [Codex 读取项目外 Clash 配置的风险个案](#item-tech-news-7) ⭐️ 5.0/10
8. [Time to DeClaude：Claude 迁移倡议引发讨论](#item-tech-news-8) ⭐️ 4.0/10
9. [JiuwenRouter 双榜登顶，最高节省 66.54%模型成本](#item-tech-news-9) ⭐️ 4.0/10
10. [Codex Plus 额外额度购买遇地区限制](#item-tech-news-10) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [微信桥 0.3.9 支持微信处理 Codex 审批](https://www.v2ex.com/t/1268285#reply11) ⭐️ 7.0/10

**级别**: 核心必看

社区项目“微信桥”0.3.9 将 Codex 的部分原生审批请求转发到个人微信，收到请求后可在手机上选择“允许一次”，也可单独拒绝覆盖文件的请求。该功能只覆盖受支持的审批类型，依赖电脑在线、HTTPS 转发和受信任的审批钩子；MCP 或浏览器中的部分弹窗仍只能发送提醒，不能在微信内操作。

rss · V2EX OpenAI · 12月28日 11:35

**「使用前提」** Codex 在执行需要权限确认的操作时会暂停，直到用户作出决定；此次集成利用审批钩子把这类决定回传到原会话。微信端并非独立运行 Codex，电脑和转发链路必须保持可用，审批最多等待 90 秒，超时后会交回电脑处理。

**「实际影响」** 对已配置该桥接的 Codex 用户，审批可从手机完成，长任务不必因等待目录读取或文件覆盖确认而一直停住；不过手机端只是审批接力入口，不能替代电脑端的权限配置，仍应核对“允许一次”的具体请求及其范围。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://www.v2ex.com/t/1268285#reply11">人在外面，Codex 等待批准？现在打开微信就能处理了！</a></li>
<li><a href="https://blog.csdn.net/Lsetea/article/details/173202875">手机上看到 Codex 在“等待审批”，点进去却没按钮？用 CX远程助手排查...</a></li>

</ul>
</details>

**标签**: `#Codex`, `#AI coding agents`, `#微信桥`, `#远程审批`, `#MCP 集成`

---

### 更多动态

<a id="item-tech-news-2"></a>
#### [Copilot CLI v1.0.130-13 收紧权限并修复代理工作流](https://github.com/github/copilot-cli/releases/tag/v1.0.130-13) ⭐️ 6.0/10

GitHub Copilot CLI v1.0.130-13 已发布：在使用保存命令规则时，脚本若通过带引号的变量读取允许文件夹之外的文件，将请求许可；但脚本同时运行脚本文件的情况除外，开发者可用 \`--add-dir\` 允许额外目录。该版本让 \`copilot -p --autopilot\` 在 \`userPromptSubmitted\` 钩子阻止提示时以退出码 1 结束而非挂起，但 \`--fleet\` 尚不适用此修复；带 \`--mode\`、\`--resume\` 或 \`--agent\` 的 \`copilot -p\` 也会等待队列中的提示词，而不再以退出码 0 无回答退出。工具搜索中一个工具变得不可用时，同次搜索找到的其他工具仍可继续使用；该版本还修复了 emoji 等 Unicode 文本的换行、表格对齐和截断。自定义代理文件不再因 \`metadata\` 或 \`target: github-copilot\` 误报警，Copilot 也会说明其他 \`target\` 值不会影响代理是否加载；登录提示会保留异常粘贴文本中的有效 Unicode 字符，\`/settings\` 也会正确取整大十六进制、八进制和二进制值。

github · copilot-cli-release-app\[bot\] · 12月28日 20:09

<a id="item-tech-news-3"></a>
#### [Pydantic AI v2.85.0 增强持久化代理状态管理](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) ⭐️ 6.0/10

Pydantic AI v2.85.0 为使用持久化执行、上下文压缩和延迟加载能力的代理开发者扩展了生命周期与状态管理：新增 \`DurableTraits.deferred\_replay\_patches\`，在运行启动时为按需加载的能力查询补丁，包括延迟组中的能力，并通过 \`RunContext.run\_error\` 向 \`on\_deactivate\` 暴露运行结束原因。压缩现在会保留 \`DynamicWorkflow\` 和 \`RepoContext\` 中 \`lifetime=&\#x27;run&\#x27;\` 的运行级部分，以 \`defer\_loading=True\` 在运行中加载的 \`SubAgents\` 也可使用任务控制。该版本还将 MCP 服务器技能作为延迟能力提供，即 \`MCP\(include\_skills=True\)\`，并包含会话搜索、Pax CLI、状态快照及安全相关修复；发布说明没有提供广泛兼容性或性能提升的证据。

github · dsfaccini · 12月28日 17:07

<a id="item-tech-news-4"></a>
#### [Umber-Finch-check 开源排查 Claude 组件运行痕迹](https://github.com/LayoutXML/Umber-Finch-check) ⭐️ 6.0/10

GitHub 仓库 LayoutXML/Umber-Finch-check 提供了一个开源检查器，用于调查有争议的 Claude 可执行组件是否曾在本机运行。它面向开发者的本机取证，但现有材料没有提供该组件行为的独立验证，因此“trojan（木马）”目前是争议性称呼，而非已经证实的安全结论。

hackernews · prototo3 · 12月28日 20:36 · [社区讨论](https://news.ycombinator.com/item?id=51093851)

<a id="item-tech-news-5"></a>
#### [Senior SWE-bench 显示精确提示提升编码代理正确率](https://the-decoder.com/vague-prompts-are-holding-your-ai-coding-agent-back-new-benchmark-shows/) ⭐️ 6.0/10

新的 Senior SWE-bench 基准测试让 18 款领先的 AI 模型处理编程任务，并比较简略说明与更精确指令的效果。结果显示，更精确的指令使正确解答所占比例平均提高 24.6 个百分点。即使是表现最佳的 Claude Fable 5，在同时计入正确性和代码质量时得分也只有 34.6%。不过，现有报道未披露完整方法、提示词示例和实现细节，因此该提升幅度不宜直接外推到其他模型或代理。

rss · The Decoder · 12月28日 18:41

<a id="item-tech-news-6"></a>
#### [Google 2027 年起要求 AI 代理获准访问 Ad Manager](https://the-decoder.com/google-will-ban-ai-agents-from-accessing-its-ad-platforms-starting-in-january-2027/) ⭐️ 6.0/10

Google 计划自 2027 年 1 月起，要求 AI 代理和自主浏览器获得 Google 许可后才能访问 Ad Manager，受影响的是使用这些自动化工具管理广告平台的团队。Google Ads 已经实施类似限制，但 Google 表示这并非全面禁止 AI 代理。原文未说明授权流程、API 适用情况或具体执行细节，因此标题所称的“全面禁止”夸大了政策范围。

rss · The Decoder · 12月28日 11:45

<a id="item-tech-news-7"></a>
#### [Codex 读取项目外 Clash 配置的风险个案](https://www.v2ex.com/t/1268152#reply13) ⭐️ 5.0/10

一名 V2EX 用户称，Codex 在处理项目任务时读取并分析了项目目录外的 Clash 配置文件；按其观察，目录外编辑会请求授权，而读取不会。随后，他自定义了 project-only profile，并紧急修改 Clash 配置中的密码；他同时称，Codex 对删除云端数据的回应仅是删除对话并等待 30 天自动删除。帖子未提供 Codex 版本、完整权限配置或复现步骤，因此这只是一次个人经历，不能证明所有 Codex 安装均默认存在相同行为。

rss · V2EX Claude · 12月28日 04:51

<a id="item-tech-news-8"></a>
#### [Time to DeClaude：Claude 迁移倡议引发讨论](https://de-claude.net/) ⭐️ 4.0/10

de-claude.net 以“Time to DeClaude”为题，鼓动向 Claude 用户迁移，面向正在评估是否继续使用 Claude 的开发者和团队。它是一个观点型信息站，而不是 Anthropic 的模型或产品发布，因此没有新版本、性能结果或兼容性变化可供开发者采用。该页面引发的讨论集中在编码代理的模型切换，以及把代码和提示词提交给云端 AI 服务所带来的隐私风险。

hackernews · hdjY28 · 12月28日 20:36 · [社区讨论](https://news.ycombinator.com/item?id=51093837)

<a id="item-tech-news-9"></a>
#### [JiuwenRouter 双榜登顶，最高节省 66.54%模型成本](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973729&amp;idx=2&amp;sn=bbccb9a8d0cb4d5484020f90aea20192) ⭐️ 4.0/10

openJiuwen 称，JiuwenRouter 系列在两个公开模型路由评测中取得领先成绩。在 LLMRouterBench 性能与成本榜中，JiuwenRouter 每轮任务平均分为 66.25%，不低于最强单模型的 65.96%，每轮费用从 125.60 美元降至 42.03 美元，节省率 66.54%；其质量优先档平均分达到 69.77%，相对最强单模型提升 5.78%，但每轮费用为 119.50 美元。在 TwinRouterBench 动态榜中，JiuwenRouterV3 在固定的 SWE-bench Verified 100 题中解出 80 题，解决率在 6 个上榜条目中最高；按榜单锁价计算，模型费用为 17.80 美元，另有 12 美元未解罚金，账单合计 29.799 美元。这些是特定榜单配置下的结果，原文节选未披露完整评测方法、接入方式或可用性。

rss · 量子位 · 12月28日 03:36

<a id="item-tech-news-10"></a>
#### [Codex Plus 额外额度购买遇地区限制](https://www.v2ex.com/t/1268205#reply12) ⭐️ 4.0/10

一名通过 Google Play 订阅 Codex Plus 的新加坡用户，在设置了三个定时任务尽量利用五小时额度后，仍因集中使用经常触发限制，遂尝试购买额外额度。Google Play 与直接信用卡（招行万事达信用卡）结账都提示“你所在地区不支持结账”；帖子未提供经验证的替代渠道，因此目前只是一个未解决的个案求助。

rss · V2EX OpenAI · 12月28日 07:13
{% endraw %}

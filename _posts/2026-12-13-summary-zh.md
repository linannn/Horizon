---
layout: default
title: "Horizon 每日速递：2026-12-13"
description: "AI 精选的技术与研究日报"
date: 2026-12-13
lang: zh
locale: zh-CN
---

> 从 37 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [GPT-6.3 Astra 发布：24 小时持久推理与原生音视频](#item-tech-news-1) ⭐️ 7.0/10
2. [OpenHands v1.54.0 扩展 ACP、GitLab 与对话预算](#item-tech-news-2) ⭐️ 6.0/10
3. [Claude Code 新增 Learn by Doing 输出风格](#item-tech-news-3) ⭐️ 6.0/10
4. [GPT-6.3 Astra Max 排名第二，任务额度增至 2,650](#item-tech-news-4) ⭐️ 5.0/10
5. [GPT-6.3 Astra 持久模式的自评修正提示语](#item-tech-news-5) ⭐️ 5.0/10
6. [GitHub Copilot 决策模型开放公开预览](#item-tech-news-6) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [GPT-6.3 Astra 发布：24 小时持久推理与原生音视频](https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07/) ⭐️ 7.0/10

**级别**: 核心必看

OpenAI 已发布面向编码、专业工作和设计任务的 GPT-6.3 Astra，向 Plus、Pro、Business、Enterprise、Edu 用户及 API 开放。官方称其单任务成本显著低于前代，API 定价与 GPT-6.2 持平、速度提升约 25%，并新增最长 24 小时的 Codex Persistent Mode 以及原生音频和视频理解能力。报道所引第三方评测称该模型在多项基准上接近或领先同期前沿模型，成本效率、3D 渲染和设计任务获得较多正面反馈，但来源未提供完整基准数据、评测方法及具体 API 价格，因而无法据此判断是否属于突破性提升。

rss · AI 热榜 · 12月12日 04:30

**「持久模式如何工作」** 持久模式是一种面向多步骤代理任务的长时间运行机制：Codex 可保留任务状态，在“Resting”状态暂停且不消耗 token，之后继续自主完善结果，而无需用户反复发送提示。该机制主要面向应用迁移、3D 场景构建等需要连续执行和迭代的工作。

**「实际影响」** 需要运行长时间迁移或 3D 生成任务的开发者和设计人员可以利用 Persistent Mode 减少重复提示，并让任务在暂停期间不消耗 token；相应代价是某些任务可能更早触及使用额度上限，使用前需要核对所在套餐的额度限制。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07/">OpenAI 发布 GPT-6.3 Astra：单任务成本大幅降低，新增 24 小时持久推理与原生音视频</a></li>

</ul>
</details>

**标签**: `#GPT-6.3 Astra`, `#AI 编码代理`, `#持久推理`, `#多模态模型`, `#API 成本优化`

---

### 更多动态

<a id="item-tech-news-2"></a>
#### [OpenHands v1.54.0 扩展 ACP、GitLab 与对话预算](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0) ⭐️ 6.0/10

OpenHands 于 2026 年 12 月 12 日发布 v1.54.0，面向使用该开源编码代理的用户扩展了模型与提供商接入：界面现在展示全部 SDK ACP 提供商，并采用通用模型发现机制。Git 面板中的合并请求、问题和链接以及聊天输入框的 Git 标签改为指向自托管 GitLab 主机，用户还可在新的 Conversation limits 页面设置默认对话预算；Canvas 会保留自定义 OpenAI 订阅模型 ID。此次发布还修复了 Projects 专用配置档出现在普通会话选择器中等问题，并包含多项界面修正和依赖维护更新。

github · openhands-release-bot\[bot\] · 12月12日 19:42

<a id="item-tech-news-3"></a>
#### [Claude Code 新增 Learn by Doing 输出风格](https://x.com/adocomplete/status/2131826423690109002) ⭐️ 6.0/10

Anthropic 开发者关系团队的 Ado Kukic 演示了 Claude Code 的 Learn by Doing 输出风格。在 v2.1.269 及以上版本中，用户可运行 \`/output-style learning\` 启用；Claude 会先提供包含 Context、Your Task 和 Guidance 的提示并暂停，等待用户完成编码并确认，随后先点评一条见解再继续工作。

rss · AI 热榜 · 12月12日 19:00

<a id="item-tech-news-4"></a>
#### [GPT-6.3 Astra Max 排名第二，任务额度增至 2,650](https://x.com/arena/status/2131883829619290542) ⭐️ 5.0/10

Arena 宣布，GPT-6.3 Astra（Max）在 Agent Arena Index 中升至第 2 名，而前代 6.2 为第 13 名，并称 OpenAI 因此成为仅次于 Anthropic 的第 2 家实验室。$200 订阅的可用任务量增至 2,650 个，面向需要在该档位内运行代理任务的用户。该消息仅是 Arena 的公告，未披露基准方法、版本变更或实际编码工作流表现，因此排名不等同于独立性能验证。

rss · AI 热榜 · 12月12日 22:48

<a id="item-tech-news-5"></a>
#### [GPT-6.3 Astra 持久模式的自评修正提示语](https://x.com/aiwarts/status/2131591452425912595) ⭐️ 5.0/10

卡尔的 AI 沃茨为 GPT-6.3 Astra Persistent Mode（持久模式）编写了一套提示语工作流，将执行中的自评与自我修正纳入代理任务，而非宣称产品新增了该能力。流程要求模型开工前复述理解并确认红线、及格线和止损线，随后逐项自检，未通过就修改至通过，最终按“成品、自检证据、待人工复核事项”三部分交付。来源未提供完整提示词、效果验证或适用边界，因此它目前更适合作为可复用模板，而非性能改进结论。

rss · AI 热榜 · 12月12日 03:26

<a id="item-tech-news-6"></a>
#### [GitHub Copilot 决策模型开放公开预览](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) ⭐️ 4.0/10

GitHub 宣布，开发者现可通过 GitHub Copilot SDK 及所有客户端，以编程方式使用决策模型，相关能力处于公开预览阶段。公告未提供 API 示例、实现指引、行为说明或限制条件。

rss · GitHub Changelog · 12月12日 20:14
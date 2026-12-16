---
layout: default
title: "Horizon 每日速递：2026-12-16"
description: "AI 精选的技术与研究日报"
date: 2026-12-16
lang: zh
locale: zh-CN
---

> 从 54 条内容中筛选出 9 条重要资讯。

---

**科技新闻**
1. [Codex rust-v0.178.0 加入持久代理与支出监控](#item-tech-news-1) ⭐️ 8.0/10
2. [Datasette Agent 接入 Fly Sprites 2.0 沙箱](#item-tech-news-2) ⭐️ 7.0/10
3. [OpenAI 发布 Skydive：实时操作 Mac，声称提速 17–26 倍](#item-tech-news-3) ⭐️ 7.0/10
4. [GitHub Copilot 云端会话支持计算机操作](#item-tech-news-4) ⭐️ 7.0/10
5. [OpenAI 公布动态怪机编程及 GPT‑6 Cyber 测试结果](#item-tech-news-5) ⭐️ 7.0/10
6. [Copilot Fusion 在 Terminal-Bench 4.1 的能耗对比](#item-tech-news-6) ⭐️ 6.0/10
7. [Harbor 的智能体评测工具演进](#item-tech-news-7) ⭐️ 4.0/10
8. [Exact：三个月开发的 AI 原生语言与框架](#item-tech-news-8) ⭐️ 4.0/10
9. [Google 展示 Gemini 4 科研代理案例](#item-tech-news-9) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Codex rust-v0.178.0 加入持久代理与支出监控](https://github.com/openai/codex/releases/tag/rust-v0.178.0) ⭐️ 8.0/10

**级别**: 核心必看

OpenAI 发布 Codex rust-v0.178.0：在未配置模型时，符合条件的个人和企业账户的新聊天默认使用 GPT-6.3 Astra，也可通过“Try in this thread”切换而不更改已保存的默认设置。受支持的聊天新增 \`/goal\` 与 \`/persistent\` 持久目标工作流，用户需先单独运行 \`/goal\` 再发送任务，并可按 Tab 在代理休眠时调整当前轮次；Windows 用户还可通过实验性的 \`/agents\` 打开 Cloud 聊天，并在聊天中键入 \`$\` 选择上传的技能、内置 ChatGPT 技能或插件技能。开发者可在本地聊天中通过 \`/statusline\` 免重启设置自定义 MCP 状态栏，也可在受支持的提供商和网关中用 \`/status\` 查看月支出，并在达到支出限额的 70% 和 85% 时收到警告。此外，\`codex exec --json\` 现在会报告此前缺失的工具调用、hook 提示和子代理活动，并添加标签以区分警告与错误。

github · github-actions\[bot\] · 12月15日 22:13

**「涉及的使用入口」** Codex 的交互式聊天与 \`codex exec\` 是面向不同使用方式的入口：前者用于本地或 Cloud 会话中的直接交互，后者输出 JSON 供脚本消费。此次版本同时调整了聊天工作流、状态显示，以及命令行的会话恢复、事件输出和 exec-server 并发，因此升级影响既可能来自界面，也可能来自自动化接口。

**「自动化兼容性」** 依赖 \`codex exec --json\` 的脚本应允许新增的工具调用、hook 提示和子代理活动事件，并依据标签区分警告与错误，否则升级后可能漏报代理活动或把警告误判为任务失败。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/openai/codex/releases/tag/rust-v0.178.0">openai/codex released rust-v0.178.0</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#OpenAI Codex`, `#MCP`, `#Developer tooling`, `#Release`

---

<a id="item-tech-news-2"></a>
### [Datasette Agent 接入 Fly Sprites 2.0 沙箱](https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/) ⭐️ 7.0/10

**级别**: 核心必看

2026 年 12 月 15 日，Fly.io 发布 Sprites 2.0，Simon Willison 同日推出 datasette-agent-sandbox-sprites 0.1a0，使 Datasette Agent 会话可在由 Fly Sprites 2.0 驱动的沙箱中执行代码。该插件是计划中的通用 datasette-agent-sandbox 抽象的首个后端，目标场景包括导入任意数据，以及运行无法仅用 SQL 表达的数据清理操作。当前材料主要是视频演示，未提供实现细节或性能数据，因此尚不能据此判断其生产环境表现。

rss · Simon Willison · 12月15日 23:54

**「技术背景」** Simon Willison 此前一直在寻找为 Datasette Agent 增加沙箱代码执行的方法，并曾在 2026 年 1 月介绍过 Fly 的 Sprites。此次发布将升级后的 Sprites 2.0 接入 Datasette Agent，并封装成插件后端，而通用的 datasette-agent-sandbox 抽象仍处于规划阶段。作者声明 Fly.io 过去曾赞助过他的工作，但本次视频未获补偿。

**「实际影响」** Datasette Agent 的代码处理能力由此不再局限于 SQL，可用于任意数据导入和代码型数据清理；不过当前提供的是 0.1a0 版本的第一个后端实现，并依赖 Fly.io 的 Sprites 2.0 服务，采用者仍需单独评估部署条件、隔离效果和性能。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/">Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)</a></li>

</ul>
</details>

**标签**: `#coding agents`, `#sandboxed code execution`, `#Datasette Agent`, `#Fly Sprites`, `#agent tooling`

---

<a id="item-tech-news-3"></a>
### [OpenAI 发布 Skydive：实时操作 Mac，声称提速 17–26 倍](https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/) ⭐️ 7.0/10

**级别**: 核心必看

OpenAI 于 2026 年 12 月 14 日发布 Skydive，定位为一种让 ChatGPT/Codex 与用户同时使用同一台 Mac 的实时电脑操作模式：用户说话或打字时，模型可实时操作 Mac。报道声称其响应速度较旧方案快 17–26 倍，但未说明基准方法、对照方案、测试任务或测量环境，因此该数字仍应视为厂商主张。现有材料也未交代可用套餐、macOS 兼容性、上线范围、实现机制及已知限制。

rss · AI 热榜 · 12月15日 07:03

**「从截图操作到实时共享桌面」** 理解 Skydive 的关键，是区分传统 Computer Use 的截图式屏幕感知与实时共享桌面机制：外部说明称，Skydive 从桌面的实时视频流获取视觉输入，而不是依赖离散截图，并让用户在说或打字的同时由模型操作同一台 Mac。OpenAI 官方产品页将 Skydive 标为 12 月 14 日发布的产品，因此其核心变化是电脑操作代理的感知与交互方式，而不只是给 ChatGPT/Codex 增加一个语音入口。

**「并行交互带来的工作流变化」** 对 ChatGPT/Codex 用户而言，这项能力若可用，可把与电脑操作代理的交互从等待代理完成后再输入，改为在同一台 Mac 上并行进行，从而缩短反馈等待。不过报道缺少开放范围和平台要求，团队在评估或迁移生产工作流前仍需核实套餐资格与 macOS 兼容性，也不宜直接以 17–26 倍提升估算效率。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/">OpenAI 发布 Skydive 实时语音电脑操作模式，响应比旧方案快 17-26 倍</a></li>
<li><a href="https://openai.com/">OpenAI | Research &amp; Deployment</a></li>
<li><a href="https://felloai.com/chatgpt-skydive/">ChatGPT Skydive: What It Is and How to Use It - felloai.com</a></li>
<li><a href="https://openagents.org/blog/posts/2026-12-15-openai-skydive-explained">OpenAI Skydive Explained: How AI Now Uses Your Computer 17x ...</a></li>

</ul>
</details>

**标签**: `#AI 编程代理`, `#Computer Use`, `#实时语音交互`, `#OpenAI Codex`, `#macOS`

---

<a id="item-tech-news-4"></a>
### [GitHub Copilot 云端会话支持计算机操作](https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/) ⭐️ 7.0/10

**级别**: 核心必看

GitHub 已为 GitHub Copilot 上线云端会话中的计算机操作能力。开发者现在可以让 Copilot 在云端运行、测试和调试应用，无需先在本机完成应用设置。

rss · GitHub Changelog · 12月15日 15:42

**「从代码建议到云端执行验证」** 理解这项更新，关键是区分“生成或修改代码”与“执行验证”：Copilot 的计算机操作能力使其在云端会话中实际运行、测试和调试应用，并依据执行结果继续处理任务，而不只是提供文本建议。该模式把应用运行环境放在云端，因此公告特别强调用户无需先在本机完成设置；更早版本的演进及套餐、地区和配额条件未在公告中说明。

**「减少本地环境准备工作」** 开发者可将运行、测试和调试交给 Copilot 的云端会话处理，从而减少本地环境搭建；公告未说明适用套餐、地区或配额限制，团队启用前需确认账户和组织是否提供该选项。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/">GitHub Copilot now supports computer use in cloud sessions</a></li>

</ul>
</details>

**标签**: `#GitHub Copilot`, `#coding agents`, `#computer use`, `#cloud development`, `#developer tools`

---

<a id="item-tech-news-5"></a>
### [OpenAI 公布动态怪机编程及 GPT‑6 Cyber 测试结果](https://openai.com/index/dynamic-weird-machine-programming) ⭐️ 7.0/10

**级别**: 核心必看

OpenAI 提出“动态怪机编程”：让漏洞利用智能体在执行期间读取目标的实时堆内存状态，并动态定制 payload 与利用路径。OpenAI 称，在 NGINX HTTP/2 漏洞的高负载测试中，硬编码利用脚本每次都停止，而使用 GPT‑6 Cyber 的智能体利用在同样条件下每次都实现代码执行，还能运行时判断目标是否支持 AVX‑512。该结果属于厂商陈述；来源未提供复现步骤、样本规模或实现细节，因此其独立可复现性和对其他漏洞及部署环境的可迁移性仍无法确认。

rss · AI 热榜 · 12月15日 18:00

**「从固定利用到运行时决策」** 硬编码漏洞利用依赖预先设定的偏移、payload 和触发路径，而动态怪机编程把目标运行时状态纳入利用决策。AVX‑512 检测示例表明，智能体可以先确认目标具备相应指令集支持，再选择后续利用动作。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://openai.com/index/dynamic-weird-machine-programming">OpenAI 提出动态怪机编程技术，GPT‑6 Cyber 在 NGINX 漏洞测试中每次都实现代码执行</a></li>

</ul>
</details>

**标签**: `#AI智能体`, `#漏洞利用自动化`, `#动态代码生成`, `#网络安全`

---

### 更多动态

<a id="item-tech-news-6"></a>
#### [Copilot Fusion 在 Terminal-Bench 4.1 的能耗对比](https://blog.github.com/ai-and-ml/github-copilot/how-github-copilot-fusion-can-save-energy-on-coding-agent-tasks/) ⭐️ 6.0/10

GitHub 与微软 AI for Good Lab 的一项分析称，在 Terminal-Bench 4.1 中，GitHub Copilot Fusion 每次尝试的估算能耗比该基准的第二名低 41%。这是特定基准上的估算结果；现有原文摘录未披露测量方法、运行配置或系统细节，因此不能据此认定该产品在所有编码代理任务中都能节省同等能耗。

rss · GitHub AI &amp; ML · 12月15日 16:00

<a id="item-tech-news-7"></a>
#### [Harbor 的智能体评测工具演进](https://latent.space/p/harbor/) ⭐️ 4.0/10

这篇 Latent.Space 访谈以 Manifest 的 Alex Shaw 为主线，讲述 Terminal-Bench 背后的团队如何构建 Harbor，并将其定位为 AI 智能体评测工具。现有节选仅明确提到，2 月举行的 Harbor 线下聚会“座无虚席”，但没有提供采用率、兼容的智能体或框架、评测任务格式、产品版本及与其他工具的对比。因此，“Harbor 成为标准”是标题和访谈叙事提出的定位，现有材料不足以将其视为经过独立数据验证的行业结论。

rss · Latent Space · 12月15日 21:51

<a id="item-tech-news-8"></a>
#### [Exact：三个月开发的 AI 原生语言与框架](https://newsletter.pragmaticengineer.com/p/exact-deepdive) ⭐️ 4.0/10

Pragmatic Engineer 报道称，Expo 创造者开发了名为 Exact 的 AI 原生语言及 React Native 框架，目标是解决 React Native 存在的问题。项目在三个月内几乎由一人完成，而文章称它去年还被视为近乎无法实现。所给内容未披露具体语言机制、框架能力、开发工作流、性能基准、限制或发布信息，因此目前只能确认其开发进度与目标，无法判断实际工程效果和采用价值。

rss · The Pragmatic Engineer · 12月15日 17:37

<a id="item-tech-news-9"></a>
#### [Google 展示 Gemini 4 科研代理案例](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-4-accelerating-science/) ⭐️ 4.0/10

Google DeepMind 介绍了科学家在 Antigravity 中使用 Gemini 4 开展科研的案例，覆盖量子计算、蛋白质设计和开源模拟，并将其定位为加速研究工作的代理式工具。现有材料仅概述这些应用方向，未提供可复用的工作流、模型配置、实验数据或定量结果。文章也未说明相关能力的开放范围、兼容性、发布状态及限制，因此目前展示的是厂商案例，而非经独立验证的性能结论。

rss · AI 热榜 · 12月15日 17:30
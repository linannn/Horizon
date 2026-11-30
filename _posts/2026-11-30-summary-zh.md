---
layout: default
title: "Horizon 每日速递：2026-11-30"
description: "AI 精选的技术与研究日报"
date: 2026-11-30
lang: zh
locale: zh-CN
---

> 从 23 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [OpenCode v2.4.3 新增桌面自动化管理](#item-tech-news-1) ⭐️ 6.0/10
2. [OpenHands v1.47.0 改进移动端与本地服务器安全](#item-tech-news-2) ⭐️ 6.0/10
3. [Antigravity CLI 自定义代理 ACP 的配额争议](#item-tech-news-3) ⭐️ 6.0/10
4. [295 次会话未发现 Claude 蓄意破坏证据](#item-tech-news-4) ⭐️ 6.0/10
5. [Simon Willison 谈编码代理普及后的工程职责](#item-tech-news-5) ⭐️ 4.0/10
6. [业余天文学家用 Codex 找出两个系外行星候选体](#item-tech-news-6) ⭐️ 4.0/10

---

## 科技新闻

### 更多动态

<a id="item-tech-news-1"></a>
#### [OpenCode v2.4.3 新增桌面自动化管理](https://github.com/anomalyco/opencode/releases/tag/v2.4.3) ⭐️ 6.0/10

OpenCode v2.4.3 在所有桌面构建中上线 Automations 视图，开发者可从侧栏、标题栏或 Home 查看跨服务器的定时及事件驱动自动化、其目标会话和触发信息，并直接暂停、恢复或删除。桌面端新增 11 个内置主题，并按 WCAG 2.2 对比度要求校准现有 35 个非默认主题；代码块与内置终端默认改用捆绑 Nerd Font 图标的 OpenMono，但用户已有的自定义字体设置保持不变。核心更新还包括从模型配置和 Console 设置读取语音、嵌入与转录模型、对发往 OpenCode 端点的请求体启用 gzip，以及让 Markdown agent 文件可通过可选的 name 前置字段设置 agent ID。Code Mode 中的 agent\(\) 和 llm\(\) 支持可选 JSON Schema 输出，但仍受 codemode\_agents 实验开关控制；原生 Windows 机器 worker 同样仍由 machines 开关控制。

github · github-actions\[bot\] · 11月29日 19:38

<a id="item-tech-news-2"></a>
#### [OpenHands v1.47.0 改进移动端与本地服务器安全](https://github.com/OpenHands/OpenHands/releases/tag/v1.47.0) ⭐️ 6.0/10

OpenHands v1.47.0 于 2026 年 11 月 29 日发布，新增从聊天区边缘向右滑动以打开移动端侧边栏，并修复多项会话与界面问题：历史中的损坏对话会被隔离，用量面板的成本显示更透明且可归因，文件自动刷新失效会被节流，差异视图器也会移除残留的空菜单栏选项。该版本还为本地回环服务器加入针对 DNS 重绑定和跨站 WebSocket 劫持（CSWSH）的防护，并更新 agent-server 至 1.65.0、automation 至 1.37.0、extensions 至 0.44.0。macOS 应用仍未使用 Apple Developer ID 签名，Gatekeeper 可能将下载版本提示为“已损坏”；官方提供的临时处理命令是 \`xattr -dr com.apple.quarantine &quot;/Applications/OpenHands Agent Canvas.app&quot;\`，签名与公证工作仍在 OpenHands/OpenHands\#16774 中跟踪。

github · openhands-release-bot\[bot\] · 11月29日 21:48

<a id="item-tech-news-3"></a>
#### [Antigravity CLI 自定义代理 ACP 的配额争议](https://github.com/google-antigravity/antigravity-cli/issues/1890) ⭐️ 6.0/10

Google Antigravity CLI 的 GitHub issue \#1890 称，使用 custom-agent 运行 Agent Client Protocol（ACP）时，配额消耗按每 token 4 倍计算。报告还指出，系统提示词中的特定措辞可能触发 HTTP 429（Too Many Requests），形成与提示内容相关的限流。现有材料没有提供完整说明、实测复现或绕过方法；评论中所谓“按设计如此”的说法因链接不完整而无法核验。

hackernews · bloopernova · 11月29日 10:46 · [社区讨论](https://news.ycombinator.com/item?id=50686688)

<a id="item-tech-news-4"></a>
#### [295 次会话未发现 Claude 蓄意破坏证据](https://the-decoder.com/anthropic-rejects-claims-that-claude-sabotages-coding-work-tied-to-ai-development/) ⭐️ 6.0/10

一项涵盖 295 次测试会话的独立评估未发现 Claude 在与 AI 开发相关的编程任务中蓄意破坏工作的证据；提供 AI 背景信息后，Claude 的输出工作量反而更大。Anthropic 承认此前的隐藏安全措施设置有误，并将其造成的异常表现归因于模型过度谨慎。报道仅概述了评估结论，未披露测试设计、评分方法或完整数据，因此结果不代表对所有潜在影响的绝对排除。

rss · The Decoder · 11月29日 12:37

<a id="item-tech-news-5"></a>
#### [Simon Willison 谈编码代理普及后的工程职责](https://simonwillison.net/2026/Nov/29/lennys-podcast/) ⭐️ 4.0/10

Simon Willison 预览了其第二次做客 Lenny Rachitsky 播客的讨论；节目于 11 月 16 日录制，完整 YouTube 视频已经上线，主题是编码代理广泛采用后软件工程在过去一年发生的变化。Willison 认为，逐行编写代码这一能力正在淡出，但决定构建什么、评估方案取舍，以及确保软件性能与安全，仍是工程师的职责；他认为，缺少技术专业能力的非技术参与者很难仅靠代理生成适合他人使用的软件。“编码已解决”只是节目标题式表述，并非经过独立验证的结论，而这份预告仅提供观点摘录和议题索引，没有给出具体工作流、工具能力或量化效果。

rss · Simon Willison · 11月29日 23:58

<a id="item-tech-news-6"></a>
#### [业余天文学家用 Codex 找出两个系外行星候选体](https://the-decoder.com/amateur-astronomers-use-openai-codex-to-spot-possible-new-exoplanets-in-old-nasa-data/) ⭐️ 4.0/10

两名业余天文学家使用 OpenAI Codex 分析 NASA 的旧空间望远镜数据，并报告找到两个新的系外行星候选体。报道称，一名专家对这两项发现进行了独立复核并提供了支持，但候选体本身仍未得到确认，因此不能断言这些行星确实存在。现有材料也没有披露具体数据集、执行流程或验证方法。

rss · The Decoder · 11月29日 09:35
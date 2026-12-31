---
layout: default
title: "Horizon 每日速递：2026-12-31"
description: "AI 精选的技术与研究日报"
date: 2026-12-31
lang: zh
locale: zh-CN
---

{% raw %}
> 从 51 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [OpenCode Rust 终端客户端 preview.11 发布](#item-tech-news-1) ⭐️ 6.0/10
2. [Anthropic 将 Claude Opus 5.6 企业 ZDR 默认留存改为 30 天](#item-tech-news-2) ⭐️ 6.0/10
3. [GitHub Copilot CLI v1.0.130-19 改进会话压缩与恢复](#item-tech-news-3) ⭐️ 5.0/10
4. [shrooms.md：改变 AI 代理行为的开源实验](#item-tech-news-4) ⭐️ 4.0/10
5. [GitHub 2026 年度热门博客：智能体、自动化与 Git](#item-tech-news-5) ⭐️ 4.0/10
6. [Astra 自动化开发反复卡在细粒度授权](#item-tech-news-6) ⭐️ 4.0/10
7. [Skydive 向 Plus 与标准 Team 开放每周一小时试用](#item-tech-news-7) ⭐️ 4.0/10

---

## 科技新闻

### 更多动态

<a id="item-tech-news-1"></a>
#### [OpenCode Rust 终端客户端 preview.11 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) ⭐️ 6.0/10

OpenCode 通过 \`cli-rs-v0.1.0-preview.11\` 标签发布了 \`opencode-native\` 0.1.0-preview.11：这套 Rust 原生终端客户端改进了登录与设备认证、提供商连接选择、SSH 或 headless 环境行为和 Claude Agent 配置检查，并更新了 TUI、侧线程、CLI、插件及 ACP/API 生成类型。客户端现在捆绑 \`opencode\` 2.7.0，而上一预览版捆绑的是 2.6.7。发布包覆盖 Linux glibc/musl 的 x64 与 ARM、macOS Intel/Apple silicon 以及 Windows x64/ARM；项目方称 Linux x64 已实际运行，Linux 和 Windows 全套测试已在 CI 通过，但 macOS、Windows 与 Linux arm64/musl 包尚未逐一完成交互测试，因此该版本仍是预览版。

github · github-actions\[bot\] · 12月30日 21:05

<a id="item-tech-news-2"></a>
#### [Anthropic 将 Claude Opus 5.6 企业 ZDR 默认留存改为 30 天](https://the-decoder.com/anthropic-limits-zero-data-retention-for-businesses-using-claude-opus-5-6/) ⭐️ 6.0/10

据 The Decoder 报道，Anthropic 现已让 Claude Opus 5.6 的提示词和响应默认保留 30 天；报道指出，即使企业已有 Zero Data Retention（ZDR）协议，这一规则仍会覆盖原先的不留存安排。Anthropic 称，保留这些数据是为了防范定向越狱、国家支持的间谍活动和数据勒索。

rss · The Decoder · 12月30日 11:21

<a id="item-tech-news-3"></a>
#### [GitHub Copilot CLI v1.0.130-19 改进会话压缩与恢复](https://github.com/github/copilot-cli/releases/tag/v1.0.130-19) ⭐️ 5.0/10

GitHub 于 2026 年 12 月 30 日发布 GitHub Copilot CLI v1.0.130-19；发布说明称，该版本提高了由不同模型总结工具调用密集对话时的压缩可靠性，并让 Copilot Fusion 在后续压缩中保留用户于当前回合发送的消息。它还修复了交互式 CLI 在大段粘贴后按 Enter 偶尔不提交，以及 shell 命令产生大量输出时令会话停滞的问题，并且不再在后台审查读取文件时弹出权限提示。恢复会话时，即使 sessionStart hook 返回新上下文，CLI 也会保持 prompt cache 以减少 credits 消耗；发送给带有自适应思考功能、但 CLI 尚不能识别的 Copilot 托管 Anthropic 模型前，CLI 会缩放过大图片，并让 Fusion Standard 使用路由模型的首选上下文窗口，而非沿用前一模型的窗口大小。

github · copilot-cli-release-app\[bot\] · 12月30日 22:57

<a id="item-tech-news-4"></a>
#### [shrooms.md：改变 AI 代理行为的开源实验](https://github.com/xraymemory/shrooms.md) ⭐️ 4.0/10

xraymemory 在 GitHub 上发布了 shrooms.md，一个以“给代理使用迷幻药”为比喻、用于改变 AI 代理行为的开源实验。围绕它的讨论提出了人格切换、模型路由和日记式持久记忆等用法，但现有材料没有提供安装步骤、具体实现、兼容的代理框架或模型版本，也没有基准测试。因此，它目前应被视为概念性实验，而不是已经验证的代理能力扩展。

hackernews · idempotent\_ · 12月30日 16:34 · [社区讨论](https://news.ycombinator.com/item?id=51120843)

<a id="item-tech-news-5"></a>
#### [GitHub 2026 年度热门博客：智能体、自动化与 Git](https://blog.github.com/ai-and-ml/generative-ai/coding-agents-automation-and-git-under-the-hood-top-blog-posts-of-2026/) ⭐️ 4.0/10

GitHub 发布 2026 年末技术文章盘点，面向正在把编码智能体接入应用或仓库，并处理并行开发与自动化问题的开发者和团队。盘点介绍了两条路径：GitHub Copilot SDK 用于让智能体规划任务、调用工具和编辑文件，GitHub Agentic Workflows 用于在 GitHub Actions 中运行编码智能体，处理问题分流、文档更新等重复性仓库任务。其他重点包括让编码智能体、CLI 和代码审查共享所学习内容的记忆系统，以及根据任务选择模型、工作流和推理强度的 Copilot Fusion。文章还收录 Git worktree、Git 2.54 的实验性提交重写与拆分功能、新 Git 存储架构，以及截至 9 月 30 日的 12 个月内 17.9 billion 次推送和 34.3 billion 次提交的 Octoverse 数据；不过原文只是既有文章的导航，并未宣布一项新的统一产品版本或独立性能评测。

rss · GitHub AI &amp; ML · 12月30日 16:00

<a id="item-tech-news-6"></a>
#### [Astra 自动化开发反复卡在细粒度授权](https://www.v2ex.com/t/1268893#reply5) ⭐️ 4.0/10

社区用户 zisen 报告，Astra 执行自动化开发任务时，即使测试机已授予全部管理员权限，代理仍会中途停下，要求对某项具体操作单独授权并等待人工点击继续。该体验表明，操作层面的细粒度审批可能没有被整机管理员权限覆盖；但帖子没有提供复现步骤、配置、Astra 版本、根因分析或经验证的解决方案，因此只能视为个案反馈。

rss · V2EX OpenAI · 12月30日 15:37

<a id="item-tech-news-7"></a>
#### [Skydive 向 Plus 与标准 Team 开放每周一小时试用](https://www.v2ex.com/t/1268818#reply0) ⭐️ 4.0/10

据该 V2EX 提示，更新到最新版客户端后，符合活动资格的 GPT Plus 和标准 Team 用户可试用 Skydive；发帖者称额度为每周一小时，且不占用套餐内的 token。帖子同时提醒这一限时福利仅剩几天，但未给出明确截止日期或具体启用步骤。

rss · V2EX OpenAI · 12月30日 08:30
{% endraw %}

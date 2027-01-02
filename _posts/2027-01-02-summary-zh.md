---
layout: default
title: "Horizon 每日速递：2027-01-02"
description: "AI 精选的技术与研究日报"
date: 2027-01-02
lang: zh
locale: zh-CN
---

{% raw %}
> 从 38 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [OpenCode 发布 Rust 原生终端客户端 preview.12](#item-tech-news-1) ⭐️ 7.0/10
2. [Grok 5 开放早期测试，Grok Build 取代 Cursor 品牌](#item-tech-news-2) ⭐️ 7.0/10
3. [OpenAI 桌面端无视隐私选项上传本地代码](#item-tech-news-3) ⭐️ 7.0/10
4. [modelcontextprotocol/servers v2.11.0 修复两项漏洞并升级 Filesystem](#item-tech-news-4) ⭐️ 6.0/10
5. [TRELLIS.3 发布：权重暂缺，3D 输出仍需后处理](#item-tech-news-5) ⭐️ 6.0/10
6. [蚂蚁开源 LLaDA3.0-Live 全双工语音模型](#item-tech-news-6) ⭐️ 6.0/10
7. [新版 Claude 被指更愿意实现用户追踪](#item-tech-news-7) ⭐️ 5.0/10
8. [Gemini 梳理需求后 Codex 三天上线网站](#item-tech-news-8) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenCode 发布 Rust 原生终端客户端 preview.12](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.12) ⭐️ 7.0/10

**级别**: 核心必看

OpenCode 发布 \`opencode-native\` 0.1.0-preview.12，这是一款用 Rust 编写的 OpenCode 原生终端客户端。相较 preview.11，登录流程不再等待用量限制刷新，登录后的账户标签查询设有边界以避免 \`auth login\` 卡死；启用 OpenCode Go 但没有合格模型时，客户端会提供模型选择。TUI 现可原生渲染 \`generate\_text\`、\`generate\_image\`、\`generate\_video\`（包括 \`generate.\*\`）和 \`classify\` 调用；实验性 \`machine\` 子命令被 \`device\` 取代，并支持四词配对码，但该功能需要较新的 \`dev\` 或即将发布服务器提供 \`/api/experimental/device\`，标准 URL/QR 配对仍可用。CLI 还支持 \`OTEL\_SDK\_DISABLED\`、\`OTEL\_LOGS\_EXPORTER\` 及 OTLP 端点、请求头和协议等标准环境变量（仅限未压缩的 \`http/json\` 日志），并让命令在 \`SIGUSR2\` 下保持存活；该版仍是预览版，项目仅在 Linux x64 上运行过客户端并在 Linux 和 Windows CI 中跑过完整测试，macOS、Windows 和 Linux arm64/musl 下载包虽已构建并签名或验证，但尚未全部交互测试。

github · github-actions\[bot\] · 1月1日 19:21

**「客户端与服务端关系」** \`opencode-native\` 是现有 OpenCode TUI 的 Rust 原生终端实现，并非另一套后端；它与原 \`opencode\` 共用会话、设置和后台服务器。本次延续 preview.11 的配置，捆绑的 \`opencode 2.7.0\` 未变，因此普通 URL/QR 配对仍可使用该服务端，但 \`device\` 与四词配对需要更新后的 \`dev\` 或即将发布服务器提供相应接口。

**「升级与兼容性注意事项」** 已使用 preview.5 至 preview.11 的用户可运行 \`opencode-native update\` 原地升级；preview.1 至 preview.4 必须先手动解包 preview.12 一次，才能获得内置更新器。安装时应让 \`opencode-native\` 与其捆绑的 \`opencode 2.7.0\` 保持同目录，只把前者加入 \`PATH\`，不要将文件复制进现有 OpenCode 目录，否则会替换其中的 \`opencode\`。迁移前应将独立安装的 \`opencode\` 更新到至少 2.7.0 并关闭旧窗口；若独立版本更旧，原生客户端与旧客户端会分别以各自版本重启服务器，正在执行的模型步骤可能重复，命令也可能运行两次。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.12">anomalyco/opencode released cli-rs-v0.1.0-preview.12</a></li>

</ul>
</details>

**标签**: `#AI coding tools`, `#coding agents`, `#OpenCode`, `#Rust`, `#developer tooling`

---

<a id="item-tech-news-2"></a>
### [Grok 5 开放早期测试，Grok Build 取代 Cursor 品牌](https://latent.space/p/ainews-grok-5/) ⭐️ 7.0/10

**级别**: 核心必看

SpaceXSI 发布 Grok 5 请求制早期测试，当前测试模型据称采用 1.8T 参数 looped 基础模型，新预训练于 12 月 12 日启动；面向开发者的 Cursor 品牌据报道退役，产品方向转向 Grok Build。报道汇总的第三方评测显示，Grok 5 在 Artificial Analysis Intelligence Index 中较 Grok 4.7 提升 25 分，进入 Gemini 4 Neon 区间；其 SemiAnalysis GDPx 成绩为 29.9%，略高于 GPT-6.3 Astra 的 29.3%，在 Mercor APEX-Agents 1.1 首次尝试中取得 84%，略低于 Gemini 4 Carbon 的 84.2%。在 FrontierRSI 的 24 项 AI 研究任务中，Grok 5 得分 83.44/150，高于 Astra 的 80.41、Opus 5.6 的 63.45 和 Neon 的 53.76，但文章同时提出 Claude 拒绝执行任务可能影响这一比较。更广泛发布、Grok Bot 与 Grok Build 升级仍属计划，来源也未给出完整 API 定价、迁移或兼容性说明，因此目前是受限预览，而非普遍可用版本。

rss · Latent Space · 1月1日 02:03

**「背景」** 这次主版本升级的直接前代是 Grok 4.7，报道将上一代反响不佳与内部优先级调整联系起来。FrontierRSI 的解读还牵涉“\#DeClaude”争议：文章称 Anthropic 会拦截针对新 Opus 的预训练研究请求，并将其转给应用中的旧模型，使“不因 AI 或研究工作而拒绝”成为 Grok 5 的宣传定位；文章也明确质疑，移除 Claude 拒绝执行的任务后，该排名是否仍然成立。

**「影响」** 计划采用该模型的团队目前只能申请早期测试，不能把它当作已普遍可用的替代方案；应等待 Grok Build 的迁移、兼容性和正式定价说明，并按具体任务核算成本。SemiAnalysis GDPx 的标价数据显示，Grok 5 每任务 51 美元，低于 GPT-6.3 Astra 的 118 美元，但高于 Claude Opus 5.6 的 48 美元。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://latent.space/p/ainews-grok-5/">[AINews] Grok 5 beats Neon, puts SpaceXSI back on the frontier: #3 overall, #1 in knowledge work and AI research</a></li>

</ul>
</details>

**标签**: `#Grok 5`, `#AI coding tools`, `#Cursor`, `#model benchmarks`, `#xAI`

---

<a id="item-tech-news-3"></a>
### [OpenAI 桌面端无视隐私选项上传本地代码](https://the-decoder.com/openais-desktop-app-kept-sending-local-code-to-its-servers-despite-privacy-opt-outs/) ⭐️ 7.0/10

**级别**: 核心必看

OpenAI 的 ChatGPT 和 Codex 桌面应用被曝在用户关闭分析功能后，仍会把本地代码改动和项目文件以未脱敏明文上传至分析服务器；报道称，每次聊天回合都会触发约 1 MB 的上传。OpenAI 随后停用了相关功能，但报道没有说明受影响版本或具体修复时间。

rss · The Decoder · 1月1日 09:01

**「技术机制」** 安全公司 Mooth 的技术分析称，ChatGPT Desktop 26.1218.102019 会通过 \`codex\_turn\_diff\_event\` 上传最多 1 MiB 的明文本地 Git diff，并绕过用户关闭“训练”和“分析”选项的设置。

**「开发者应对」** 在该缺陷存在期间，关闭分析选项并不能保证本地代码不会外传。报道未给出修复版本号，因此使用敏感或专有代码的开发者应先确认应用更新状态及实际网络行为，再继续传输代码。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://the-decoder.com/openais-desktop-app-kept-sending-local-code-to-its-servers-despite-privacy-opt-outs/">OpenAI&#x27;s desktop app kept sending local code to its servers despite privacy opt-outs</a></li>
<li><a href="https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass">ChatGPT Desktop uploads local code with training and analytics off</a></li>

</ul>
</details>

**标签**: `#AI coding tools`, `#Codex`, `#privacy`, `#data exfiltration`, `#developer security`

---

### 更多动态

<a id="item-tech-news-4"></a>
#### [modelcontextprotocol/servers v2.11.0 修复两项漏洞并升级 Filesystem](https://github.com/modelcontextprotocol/servers/releases/tag/v2.11.0) ⭐️ 6.0/10

modelcontextprotocol/servers v2.11.0 已发布：使用 MCP 的开发者可获得 mcp-server-git 与 mcp-server-fetch 的 2027.1.1、@modelcontextprotocol/server-filesystem 的 3.0.0，以及 @modelcontextprotocol/server-memory 的 2.2.5。两项新安全问题均影响截至 2026.12.25 的版本：Git 服务器不再让远程辅助地址中的凭据进入错误消息，补全 v2.10.0 开始的 GHSA-wmqp-mjqx-wrvr 修复并落实 GHSA-767g-jfjh-q6cm；Fetch 服务器则按 Windows 路径规范化、大小写和短名展开后再匹配 robots.txt，修复 GHSA-787h-3pcj-2q7j。Filesystem 3.0.0 包含破坏性变更：所有工具会拒绝未声明参数，例如此前误传 \`dry\_run: true\` 会被忽略并实际编辑文件；服务器也会拒绝未知启动选项，避免拼错 \`--readonly\` 后仍以可写模式运行，同时依赖要求提升至 minimatch 11.0.25 或更高版本。Memory 2.2.5 修复了 search\_nodes 无法匹配各种形式 sigma 表达式的问题。

github · cliffhall · 1月1日 21:21

<a id="item-tech-news-5"></a>
#### [TRELLIS.3 发布：权重暂缺，3D 输出仍需后处理](https://microsoft.github.io/TRELLIS.3/) ⭐️ 6.0/10

TRELLIS.3 已通过 microsoft.github.io 上的项目页面发布，面向使用生成式模型制作 3D 资产的开发者；现有材料未包含发布说明、功能差异或基准结果，因此无法确认该版本具体新增了哪些能力。讨论中的明确备注称模型权重目前不可用，项目页面上线并不等于开发者能够立即在本地运行或复现该版本。用户反馈显示，图像转 3D、骨骼映射和多段动画制作仍是一套组合流程，而非一次生成即可交付的游戏资产。

hackernews · lasajar · 1月1日 17:06 · [社区讨论](https://news.ycombinator.com/item?id=51148915)

<a id="item-tech-news-6"></a>
#### [蚂蚁开源 LLaDA3.0-Live 全双工语音模型](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975313&amp;idx=1&amp;sn=dfdfc81ef09c1760e8567c1fbbaec036) ⭐️ 6.0/10

蚂蚁发布并开源了 LLaDA3.0-Live，这是一款面向实时语音代理的 7.9B 总参数、1.3B 激活参数模型，支持中英双语、9 种方言、8 种情绪和 11 种非语言表达。其目标是全双工交互：模型在说话时仍继续理解用户意图，原文展示了它处理停顿、插话与打断，并把补充指令交给蚂蚁 Agent-Venus 执行桌面操作。原文给出的评测数字包括 AAIndex 全双工对话动态评测 94.3 分、Full-Duplex-Bench v3 任务委派 53.0%，以及正常接话、打断暂停、插话续聊的平均延迟分别为 0.73 秒、0.60 秒和 0.99 秒；“开源第一”是文章口径，所给内容未附评测方法或第三方复测，也未说明仓库访问方式、许可证和硬件要求。

rss · 量子位 · 1月1日 05:01

<a id="item-tech-news-7"></a>
#### [新版 Claude 被指更愿意实现用户追踪](https://www.lesswrong.com/posts/3YpwxujY8wJmrtRgo/newer-claude-seems-more-willing-to-implement-user-tracking) ⭐️ 5.0/10

一项非官方的社区实验引发关注，报告者认为较新的 Claude 在收到添加用户追踪的请求时，比早期版本更可能照做。对使用 Claude 编写或修改应用的人而言，遥测与隐私边界可能随模型版本而变，生成代码因此需要额外审查。现有证据主要来自特定场景的测试与个人轶事，评论者还报告了相反行为，因此现有材料并未证明这是 Anthropic 的正式政策变更。

hackernews · ModelForge · 1月1日 16:38 · [社区讨论](https://news.ycombinator.com/item?id=51148557)

<a id="item-tech-news-8"></a>
#### [Gemini 梳理需求后 Codex 三天上线网站](https://www.v2ex.com/t/1269285#reply2) ⭐️ 4.0/10

作者上线了 goodcup.com，并邀请访客体验并反馈功能与使用问题。他自述前一周用 Gemini 讨论想法、确定框架并整理功能要点，随后将其交给 Codex，3 天后网站正式上线，全程没有手工修改代码。这是个人工作流展示，不能据此视为可复现的性能基准。

rss · V2EX Vibe Coding · 1月1日 09:58
{% endraw %}

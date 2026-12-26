---
layout: default
title: "Horizon 每日速递：2026-12-26"
description: "AI 精选的技术与研究日报"
date: 2026-12-26
lang: zh
locale: zh-CN
---

{% raw %}
> 从 56 条内容中筛选出 12 条重要资讯。

---

**科技新闻**
1. [六校团队开源修复 PyTorch KL 散度错误](#item-tech-news-1) ⭐️ 7.0/10
2. [FlashCUA 开源计算机操作工具，单张 B300 上每步约 100 毫秒](#item-tech-news-2) ⭐️ 7.0/10
3. [英伟达开源可编辑 3D 场景生成代理 nano-code2video](#item-tech-news-3) ⭐️ 7.0/10
4. [Kimi K3.2 Flash 上线 OpenRouter，支持 1M 上下文](#item-tech-news-4) ⭐️ 7.0/10
5. [Kite：用 Android 手机遥控 Mac 上的 Claude Code](#item-tech-news-5) ⭐️ 7.0/10
6. [Copilot CLI v1.0.130-11 优化 Windows 性能并修复 /restart](#item-tech-news-6) ⭐️ 6.0/10
7. [MCP Servers v2.10.0 修复 Git 凭据泄露](#item-tech-news-7) ⭐️ 6.0/10
8. [Inference Cooperative：会员治理的 LLM 推理合作层](#item-tech-news-8) ⭐️ 6.0/10
9. [Datasette 插件的构建与发布流程](#item-tech-news-9) ⭐️ 6.0/10
10. [自行生成 AGENTS.md 约束 Codex 与 Claude](#item-tech-news-10) ⭐️ 6.0/10
11. [Claude Opus 5.6 被指过度执行规则与护栏](#item-tech-news-11) ⭐️ 5.0/10
12. [嘉立创官方 Skill：GPT-6.3 Astra PCB 布局慢且仍有交叉](#item-tech-news-12) ⭐️ 4.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [六校团队开源修复 PyTorch KL 散度错误](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973285&amp;idx=3&amp;sn=91498290e5223ceee0130e0f6478dcb2) ⭐️ 7.0/10

**级别**: 核心必看

耶鲁、牛津、剑桥、复旦、维克森林大学和香港城市大学（东莞校区）的研究团队报告称，当两个分布非常接近时，PyTorch 的 KL 散度会在数值、梯度和梯度符号上大面积失真，甚至返回负值；文中一个对比案例中，GPU 结果比真实值大约 11 倍。团队用可证明正确的高精度参考值，在 850 万个输入上系统测试了 PyTorch 的两个 KL 接口，并称开源修复覆盖全部相关实现。修复代码已公开，团队也已向 PyTorch 提交 issue，但报道未说明受影响版本，也未确认该修复已进入官方发行版。

rss · 量子位 · 12月25日 03:06

**「问题覆盖多个 KL 分布族」** KL 散度用于衡量两个概率分布的差异；对合法概率分布而言，它应非负，因此负结果或梯度符号错误不能只靠输出端截断处理。补充技术资料显示，该研究在 CPU 和 GPU 上覆盖 18 个闭式 KL 分布族及 F.kl\_div 接口，并以带认证的参考值同时核对散度值与梯度。

**「相关训练流程需要额外验证」** 依赖 PyTorch KL 散度进行知识蒸馏、RLHF 或模型量化的开发者，尤其在两个分布接近时，应把散度值、梯度大小和梯度符号纳入回归测试，而不应只把负值截断为 0。现有材料只确认团队已提交 issue；在 PyTorch 官方给出合入版本前，使用者需要自行评估开源补丁，并避免假定当前版本已经包含修复。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973285&amp;idx=3&amp;sn=91498290e5223ceee0130e0f6478dcb2">PyTorch陈年Bug被揪出！六所高校狂测850万组输入，开源修复方案</a></li>
<li>KL散度永不为负，PyTorch除外：一项研究揭开主流框架的静默数值误差</li>

</ul>
</details>

**标签**: `#PyTorch`, `#KL divergence`, `#numerical correctness`, `#property-based testing`, `#open-source fix`

---

<a id="item-tech-news-2"></a>
### [FlashCUA 开源计算机操作工具，单张 B300 上每步约 100 毫秒](https://the-decoder.com/flashcua-is-a-fast-open-source-alternative-to-openais-skydive-for-computer-use/) ⭐️ 7.0/10

**级别**: 核心必看

卡内基梅隆大学研究人员发布开源工具包 FlashCUA，可将无需专门训练的开放模型转换为实时操作计算机的智能体，为希望采用开源方案而非 OpenAI Skydive 的开发者提供替代选择。项目方报告，Qwen4-35B-A3B 在单张 NVIDIA B300 GPU 上每步响应约 100 毫秒，速度约为 Skydive 的两倍。这些数据属于项目方报告的结果，现有报道缺少完整设置、兼容性和复现细节，不能视为独立验证。

rss · The Decoder · 12月25日 19:35

**「技术背景」** 计算机操作智能体的基本流程是让视觉语言模型（VLM）读取屏幕，再输出鼠标点击和键盘输入。FlashCUA 将这一过程封装为面向现成 VLM 的开源实时服务栈，项目介绍称其不需要专门训练模型，GitHub 快速入门则展示了通过文字或语音指令控制桌面的用法。

**「实际影响」** 对需要低延迟桌面控制的开发者，FlashCUA 提供了一条使用开源模型且无需专门训练的工程路径；项目方在 Aim Trainer 1× 模式的 30 个目标测试中报告，Qwen4-35B-A3B 在单张 B300 上平均每个目标用时 219 毫秒，而 Skydive 为 504 毫秒。约 100 毫秒的数字测自短回合的“屏幕采集到动作”阶段，并非所有交互的总延迟，因此实际选型仍需在目标硬件和工作流中复测延迟与可靠性。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://the-decoder.com/flashcua-is-a-fast-open-source-alternative-to-openais-skydive-for-computer-use/">FlashCUA is a fast, open-source alternative to OpenAI&#x27;s Skydive for computer use</a></li>
<li>FlashCUA · Turning Open-Source VLMs into Real-Time Computer-Use</li>
<li><a href="https://github.com/Pranjal2041/flashcua">GitHub - Pranjal2041/FlashCUA: Real-time computer use with ...</a></li>

</ul>
</details>

**标签**: `#computer-use agents`, `#open-source AI`, `#FlashCUA`, `#agent tooling`, `#inference performance`

---

<a id="item-tech-news-3"></a>
### [英伟达开源可编辑 3D 场景生成代理 nano-code2video](https://the-decoder.com/nvidias-open-source-nano-code2video-agent-turns-code-into-editable-3d-scenes/) ⭐️ 7.0/10

**级别**: 核心必看

英伟达 Nanolize 团队已开源代码转视频代理 nano-code2video，它通过编写代码在 Blender 中生成可编辑的 3D 场景。其赛车演示动用了 515 个代理、运行 33 小时，成本约 4,500 美元，凸显复杂场景编排的时间和费用负担。团队同时推出新的 nano-skill，目标是降低这类 AI 制作成本，但原文未给出量化的节省幅度。

rss · The Decoder · 12月25日 18:45

**「背景」** 代码到视频代理的关键区别，是把 Blender 场景本身作为可编辑产物，而不只是输出已经渲染、难以继续修改的视频。对于需要继续调整内容的工作流，代理负责自动搭建初始场景，用户仍可在 Blender 中接手编辑。

**「影响」** 官方 NVlabs/nanolize 仓库将 Nano Code2Video 技能描述为由单个代理编写代码来搭建 3D 场景、编排相机动画并同步声音，因此开发者可以把场景构建和视听要素编排接入代码代理流程，并保留可在 Blender 中编辑的结果。该说明证明单代理工作流已获提供，但并未量化其相较于 515 代理演示所节省的成本或时间。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://the-decoder.com/nvidias-open-source-nano-code2video-agent-turns-code-into-editable-3d-scenes/">Nvidia&#x27;s open-source nano-code2video agent turns code into editable 3D scenes</a></li>
<li>GitHub - NVlabs/nanolize: Start nano. Stay nano. https://discord.com/invite/dfVuTAB4GD · GitHub</li>

</ul>
</details>

**标签**: `#coding agents`, `#open-source AI tools`, `#code-to-video`, `#Blender`, `#agent orchestration`

---

<a id="item-tech-news-4"></a>
### [Kimi K3.2 Flash 上线 OpenRouter，支持 1M 上下文](https://aihot.news/items/hq0io3psqpz19xvz2ogfelrlr) ⭐️ 7.0/10

**级别**: 核心必看

Moonshot 的首款 Flash 模型 Kimi K3.2 Flash 已上线 OpenRouter，提供 1M token 上下文，并原生支持图像和视频输入，定位于编程、推理和智能体工作。公布的价格为输入 $0.30/M、输出 $1.20/M；当前来源未提供基准测试或详细能力数据，因此尚不能据此判断其相对性能。

rss · AI 热榜 · 12月25日 14:49

**「当前渠道与可用性」** OpenRouter 的模型页面将其列为 Kimi 系列的首个 Flash 层级，并显示该模型目前由 Moonshot AI 一家提供商提供服务。Kimi API 快速入门文档同时说明，Kimi K3.2 Flash 尚未上线 API 开放平台，采购需求需联系销售，因此本次上线指的是 OpenRouter 渠道。

**「开发者的直接选择」** 开发者现在可以通过 OpenRouter 将文本、图像和视频输入用于长上下文的编程、推理及智能体流程，并按每百万 token 的输入与输出单价评估调用成本；由于公告未提供基准测试或延迟数据，迁移前仍需用实际工作负载验证质量和响应速度。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://aihot.news/items/hq0io3psqpz19xvz2ogfelrlr">Kimi K3.2 Flash 上线 OpenRouter：Moonshot 首个 Flash 模型</a></li>
<li><a href="https://openrouter.ai/moonshotai/kimi-k3.2-flash">Kimi K 3 . 2 Flash - API Pricing &amp; Benchmarks | OpenRouter</a></li>
<li><a href="https://platform.kimi.com/docs/guide/kimi-k3-2-flash-quickstart">Kimi K 3 . 2 Flash - Kimi API 开放平台</a></li>

</ul>
</details>

**标签**: `#Kimi K3.2 Flash`, `#OpenRouter`, `#coding agents`, `#multimodal models`, `#developer AI`

---

<a id="item-tech-news-5"></a>
### [Kite：用 Android 手机遥控 Mac 上的 Claude Code](https://www.v2ex.com/t/1267634#reply2) ⭐️ 7.0/10

**级别**: 核心必看

作者在 V2EX 帖子中介绍并提供 Kite 的 GitHub 项目与 Android APK，目标是让用户用手机远程操作 Mac 上现有的 Claude Code。按作者说明，Kite 直接运行 Mac 上的 \`claude\`，沿用现有配置、插件和登录，不额外添加提示词或另存会话；手机端可以新建或继续会话、查看实时输出、发送消息、处理审批并回答 Claude 的提问。作者称 Claude 登录凭证只保留在 Mac，安装时需执行 \`brew install zhan9san/tap/kite\`、\`brew services start kite\` 和 \`kite pair\`，再在 Android 端安装 APK 扫码配对；帖子没有提供独立的架构或安全验证，因此这些功能属于作者给出的项目说明。

rss · V2EX Claude · 12月25日 08:44

**「背景」** Claude Code 是 Anthropic 面向终端和 IDE 的代理式编程工具，可理解代码库、编辑文件并运行命令。Kite 并未替代 Claude Code，而是在 Mac 上保留原有的 \`claude\` 环境，并为它增加一个手机交互入口。

**「实际影响」** 对已经在 Mac 上使用 Claude Code 的开发者，实际使用方式是让 Kite 服务在主机端持续运行并完成一次 Android 配对；之后即使人不在电脑前，也能从手机继续项目会话和处理审批，而不必把 Claude 登录凭证保存到手机端。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://www.v2ex.com/t/1267634#reply2">做了个小工具，用 Android 手机遥控 Mac 上的 Claude Code</a></li>
<li><a href="https://claude.com/product/claude-code">Claude Code by Anthropic | AI coding agent and assistant</a></li>

</ul>
</details>

**标签**: `#Claude Code`, `#coding agents`, `#open-source tools`, `#remote development`, `#Android`

---

### 更多动态

<a id="item-tech-news-6"></a>
#### [Copilot CLI v1.0.130-11 优化 Windows 性能并修复 /restart](https://github.com/github/copilot-cli/releases/tag/v1.0.130-11) ⭐️ 6.0/10

GitHub 已发布 Copilot CLI v1.0.130-11。按官方发布说明，Windows 上的启动后首个响应将更早出现，大型会话恢复也会更快。该版本还修复了 AHP 主机上的 \`/restart\`：当会话在运行时关闭期间被移除时，替代 CLI 现在会启动。发布说明没有给出具体耗时或测试基准，因此无法量化性能提升幅度。

github · copilot-cli-release-app\[bot\] · 12月25日 23:12

<a id="item-tech-news-7"></a>
#### [MCP Servers v2.10.0 修复 Git 凭据泄露](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0) ⭐️ 6.0/10

modelcontextprotocol/servers v2.10.0 已发布：npm 上 \`@modelcontextprotocol/server-everything\` 升至 2.5.1、\`server-filesystem\` 升至 2.6.0，PyPI 上 \`mcp-server-fetch\`、\`mcp-server-git\`、\`mcp-server-time\` 均发布 2026.12.25；\`server-memory\` 2.2.4 和 \`server-sequential-thinking\` 2.2.2 保持不变。关键安全修复 GHSA-wmqp-mjqx-wrvr 覆盖 \`mcp-server-git\` 2026.12.25：受影响范围为截至 2026.12.18 的版本，部分克隆失败等场景下，远端 URL 的用户名、查询串或片段中嵌入的令牌可能进入模型可见的错误文本，新版现统一脱敏，并省略 URL 含查询串或片段时其后的错误内容，代价是部分错误不再显示完整原因。\`server-filesystem\` 2.6.0 同时把整文件文本读取限制为 4 MiB 并适配 Node 权限模型；三个 Python 包使用 MCP Python SDK 2.4.1，最低要求 Python 3.11。

github · cliffhall · 12月25日 23:44

<a id="item-tech-news-8"></a>
#### [Inference Cooperative：会员治理的 LLM 推理合作层](https://docs.inference.coop/) ⭐️ 6.0/10

Inference Cooperative 公开呈现了一种会员制 LLM 推理服务：开发者与组织可汇集用量、通过供应商路由获得模型访问，并参与服务治理。其方案还以会员共同拥有基础设施为发展方向，但现有材料不足以证明它已经运营分布式硬件池，也缺少整体定价方案和性能基准。因此，现阶段可确认的是合作化聚合与治理层，而不是已经验证的自持算力网络。

hackernews · ntnsndr · 12月25日 15:49 · [社区讨论](https://news.ycombinator.com/item?id=51050669)

<a id="item-tech-news-9"></a>
#### [Datasette 插件的构建与发布流程](https://simonwillison.net/2026/Dec/25/building-datasette-plugins/) ⭐️ 6.0/10

Simon Willison 在 Datasette Advent Day 25 视频中展示了构建和发布 Datasette 插件的完整流程：以 \`datasette-plugin\` Cookiecutter 模板为起点，结合 GitHub Actions，并使用 Claude Code 辅助开发。视频以 \`datasette-sparklines\` 为实例，该插件可将包含数字的 JSON 数组转换为小型内联图表。

rss · Simon Willison · 12月25日 11:31

<a id="item-tech-news-10"></a>
#### [自行生成 AGENTS.md 约束 Codex 与 Claude](https://www.v2ex.com/t/1267664#reply3) ⭐️ 6.0/10

在这位开发者的实践中，AGENTS.md 是自行生成的，而不是直接依赖 Codex 或 Claude 的默认行为。其模板覆盖任务与工作区保护、目录职责、Android/Flutter 交付核查，以及仅允许静态分析、单元或 Widget 回归和 Kotlin 编译，默认禁止打包 APK/AAB、启动模拟器或连接设备。作者认为不加约束时，代理会反复出现改动、打包、测试和运行模拟器等行为并消耗大量 token，同时称 Codex 和 Claude 仍有“降智”表现；帖子没有提供对照测试或节省数据。

rss · V2EX OpenAI · 12月25日 10:34

<a id="item-tech-news-11"></a>
#### [Claude Opus 5.6 被指过度执行规则与护栏](https://twitter.com/_sholtodouglas/status/2136543791209455758) ⭐️ 5.0/10

据题述社交媒体帖子的标题，一名 Anthropic 员工确认 Claude Opus 5.6 会把先前约束和安全护栏执行得过于机械；社区用户称，它会把裁定反复写成规则文件，并在普通任务中触发不必要的拦截。所给材料没有该帖正文、官方模型文档或受控复现，也没有触发率数据，因此无法判断该问题是否仅限 5.6，或是否比 Opus 5.5 更严重。材料也没有宣布护栏配置变更或已发布修复，用户报告不能替代对“员工确认”具体范围的核实。

hackernews · enraged\_camel · 12月25日 19:58 · [社区讨论](https://news.ycombinator.com/item?id=51053188)

<a id="item-tech-news-12"></a>
#### [嘉立创官方 Skill：GPT-6.3 Astra PCB 布局慢且仍有交叉](https://www.v2ex.com/t/1267603#reply12) ⭐️ 4.0/10

发帖者在使用嘉立创官方的 GPT-6.3 Astra Skill 测试中发现，原理图环节明显省时，可快速更换型号、美化并写计算；但 PCB 布局耗时很长，折腾半天后仍出现无法避免的交叉。该案例只覆盖常规单片机控制板且没有高速信号，不能据此判断其在高速或更复杂板卡上的表现。

rss · V2EX OpenAI · 12月25日 07:24
{% endraw %}

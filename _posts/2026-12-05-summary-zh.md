---
layout: default
title: "Horizon 每日速递：2026-12-05"
description: "AI 精选的技术与研究日报"
date: 2026-12-05
lang: zh
locale: zh-CN
---

> 从 83 条内容中筛选出 9 条重要资讯。

---

**科技新闻**
1. [Codex CLI rust-v0.174.0 扩展云端任务与审查工作流](#item-tech-news-1) ⭐️ 7.0/10
2. [Claude Code v2.1.337 新增 Git 插件安装与后台技能](#item-tech-news-2) ⭐️ 7.0/10
3. [Weavon：内置 PDF 引擎的 Rust 版 Pandoc 兼容工具](#item-tech-news-3) ⭐️ 7.0/10
4. [Qwen4-35B-A3B 开放权重模型每任务成本报告为 0.55 美元](#item-tech-news-4) ⭐️ 7.0/10
5. [Claude Code BM25 搜索据称削减逾 85% MCP 工具定义开销](#item-tech-news-5) ⭐️ 7.0/10
6. [腾讯混元开放 Hy4 权重并开源 HyProver](#item-tech-news-6) ⭐️ 7.0/10
7. [Qwen4-35B-A3B 获 SGLang 本地运行支持](#item-tech-news-7) ⭐️ 7.0/10
8. [Unsloth 发布 Qwen4-35B-A3B 动态 GGUF 与 MLX 量化](#item-tech-news-8) ⭐️ 7.0/10
9. [Grok Bot 1.0 的知识库驱动入职实践](#item-tech-news-9) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Codex CLI rust-v0.174.0 扩展云端任务与审查工作流](https://github.com/openai/codex/releases/tag/rust-v0.174.0) ⭐️ 7.0/10

**级别**: 核心必看

OpenAI 发布 Codex CLI rust-v0.174.0，将 Cloud 会话纳入终端任务流程：用户可用 \`codex --cloud\` 新建云会话、用 \`codex resume --cloud\` 恢复会话，并通过 \`--env &lt;ENV\_ID&gt;\` 为新会话选择环境。新版本还把本地及已连接的 Cloud 任务汇总到 Agent Command Center，加入 \`/diff\` 并排审查、文件引用的完整行范围高亮、Markdown 图片预览，以及 Auto、Concise、Detailed、None 四档推理摘要选项。登录流程默认提供 Google Cloud Vertex AI 和自定义网关引导，\`/status\` 则新增分页报告，展示实时用量、速率限制及当前会话已确认的权限。

github · github-actions\[bot\] · 12月4日 02:05

**「使用条件」** Agent Command Center 的并排布局需要启用 \`features.tui\_workspace\`，并使用足够宽的终端。自定义网关必须兼容 HTTPS 且提供 \`/models\` 接口，才能自动填充模型选择器；OpenAI 模型在终端中的推理摘要默认值为 Auto，开发者可在新会话的 \`/config\` 中调整。

**「实际影响」** \`codex exec\` 现在会为新会话采用已配置的审批策略，并在恢复或分叉时继承保存的策略和审核人；如果请求需要交互式人工审批，它会警告并拒绝执行，因此自动化配置需与实际审批模式一致。安全更新还会在远程插件解压前验证签名归档的摘要和签名，并让 Linux 与 Windows 沙箱在符号链接或 junction 路径下继续执行文件限制。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/openai/codex/releases/tag/rust-v0.174.0">openai/codex released rust-v0.174.0</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#OpenAI Codex`, `#CLI workflows`, `#cloud agents`, `#developer tools`

---

<a id="item-tech-news-2"></a>
### [Claude Code v2.1.337 新增 Git 插件安装与后台技能](https://github.com/anthropics/claude-code/releases/tag/v2.1.337) ⭐️ 7.0/10

**级别**: 核心必看

Claude Code v2.1.337 已发布，终端用户现在可用 \`/plugin install &lt;git address&gt;\` 安装 Git 插件，地址支持 \`git@\`、\`https://\` 或 \`owner/repo\` 形式，安装后可立即使用。Claude Desktop、Cloud 和 Remote Control 会话新增“Run in background”以让运行中的技能转入后台，但第三方提供商除外；技能前置元数据中的 \`background: false\` 可保持其在当前对话中运行，MCP 钩子也会收到标识 Claude Desktop 内置服务器的 \`built\_in\` 字段。该版本还修复了多项代理工作流问题，包括压缩后丢失 Git 分支与状态、工作树会话和子代理误拒绝含路径或分支名的命令、会话派生后定时任务重复运行，以及 v2.1.333 引入的旧工具名或裸 \`\*\` 参数导致启动失败等回归，并加入终端 UI、插件标签和用量页改进。

github · claude-code-publisher\[bot\] · 12月4日 19:25

**「前置版本与兼容性背景」** 此次更新扩展的是既有的 \`/plugin\` 命令体系，而非首次引入插件支持；同一发布说明还列出了对 \`/plugin help\`、\`/plugin tag\` 和 \`/mcp\` 认证操作的修复。另一个直接前置版本是 v2.1.333，它在 \`--allowedTools\` 或 \`--tools\` 包含旧工具名或裸 \`\*\` 时会造成启动中止，并使部分退出时生成的 \`resume\` 命令被拒绝，v2.1.337 将这项回归列为修复。hook 侧则从获取 MCP 服务器详情扩展为可读取 \`built\_in\` 元数据，以区分 Claude Desktop 自带服务器与外部服务器；前者有些会运行命令或控制计算机。

**「插件分发与升级兼容影响」** Claude Code 团队现在可以通过 Git 仓库直接分发插件；成员使用 \`/plugin install\` 输入 \`git@\`、\`https://\` 或 \`owner/repo\` 地址后即可安装并使用，减少了手工分发步骤。需要技能留在当前对话中执行的发布者，应在其前置元数据中设置 \`background: false\`，因为后台运行功能不适用于第三方提供商。升级验收还应覆盖 \`--allowedTools\` 和 \`--tools\`：v2.1.333 中旧工具名或裸 \`\*\` 导致的启动失败，以及部分 \`resume\` 命令被拒绝的问题，在 v2.1.337 中得到修复。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.337">anthropics/claude-code released v2.1.337</a></li>
<li><a href="https://github.com/anthropics/claude-code/releases">Releases · anthropics / claude - code · GitHub</a></li>

</ul>
</details>

**标签**: `#claude-code`, `#coding-agents`, `#mcp`, `#plugins`, `#developer-tools`

---

<a id="item-tech-news-3"></a>
### [Weavon：内置 PDF 引擎的 Rust 版 Pandoc 兼容工具](https://github.com/weavon/weavon) ⭐️ 7.0/10

**级别**: 核心必看

作者 deyvium 发布 Weavon v0.2.0，这是一款用安全 Rust 编写、面向 Pandoc 3.13 兼容工作流的文档转换器；项目自报其 macOS ARM64 剥离二进制为 9.3 MB，除 libSystem 外无运行时依赖，并支持 Pandoc 3.13 的全部 52 种输入格式和 77 种输出格式。v0.2.0 还内嵌纯 Rust PDF 引擎，提供 Unicode 字体子集化、TeX 数学、SVG 渲染以及 PDF/A 和 PDF/UA 标签，因此无需安装 TeX Live 即可输出 PDF。工具同时加入无损 DOCX/PPTX 往返转换、沙箱化 WebAssembly 过滤器、内置 LSP 和 MCP 服务器、实时预览、面向 Office 和 PDF 文件的 Git diff 驱动，以及 Python 和 Node 绑定。兼容性与性能数字来自项目方自测：65,937 项 Pandoc 3.13 基线测试中有 65,891 个单元与基线一致，即 99.93%，其余 46 个为有意差异；在 Apple Silicon 上的 1 MB 基准中，其运行速度被报告为比 Pandoc 3.13 快 15.3 至 49.7 倍，峰值内存低 5.6 至 19.2 倍；用户还可先在浏览器 Playground 试用，或通过官网 install.sh 安装 CLI。

hackernews · deyvium · 12月4日 16:03 · [社区讨论](https://news.ycombinator.com/item?id=50762625)

**「兼容范围」** 这里的“drop-in Pandoc replacement”以 Pandoc 3.13 的输入输出格式，以及 Lua 5.4.8、LPeg、citeproc 和语法高亮行为作为兼容基线。Weavon 在这一转换模式之外另加内置 PDF 引擎，因此兼容文档转换和无需 TeX Live 的 PDF 输出是同一工具中的两层能力。

**「迁移影响」** 现有 Pandoc 用户可以用单个 CLI 或浏览器 Playground 验证转换流程，并利用内置 MCP 和 LSP 接入代理或编辑器；不过，46 项有意差异意味着迁移前仍应在目标格式、过滤器、citeproc 和 PDF 标签上做回归测试。

**「社区争论」** 部分评论者认可 Weavon 的速度与实用性，但质疑其移除 GPL 许可的做法，认为对 GPL 软件进行“clean-room”重写涉及软件许可证执行和自由软件伦理问题，也有人更愿意支持 Pandoc 原作者及 Haskell 生态。另有评论者把 Weavon 与 Typst 比较，询问它在速度和易用性方面是否更优；帖内未给出基于这一比较的回答。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://github.com/weavon/weavon">Show HN: Weavon, 99.93% Pandoc in 9.3 MB of Rust, 15-50x faster, PDF without TeX</a></li>

</ul>
</details>

**标签**: `#pandoc`, `#rust`, `#document-conversion`, `#mcp`, `#developer-tools`

---

<a id="item-tech-news-4"></a>
### [Qwen4-35B-A3B 开放权重模型每任务成本报告为 0.55 美元](https://the-decoder.com/alibabas-new-open-qwen-model-runs-tasks-for-0-55-roughly-6x-cheaper-than-its-predecessor/) ⭐️ 7.0/10

**级别**: 核心必看

阿里 Qwen 发布支持图像处理的开放权重模型 Qwen4-35B-A3B，该模型采用 Qwen4-Max 架构，总参数 35B、推理时激活 3B，并可通过 Ollama、vLLM 和 SGLang 在本地运行。按 Qwen 转发并引用的 Artificial Analysis 评测，它在 150B 参数以下模型中的智能指数得分为 25，高于 Inkling 2 Mini 的 20；评测报告的每任务成本为 0.55 美元，而对照模型 Qwen3.8-27B 为 3.53 美元，约为六分之一。模型提供 1M tokens 上下文窗口，API 输入和输出价格分别为每百万 tokens 0.06 和 0.36 美元，缓存命中价格为 0.003 美元；排名与成本比较采用评测方口径，来源未提供完整评测方法。

rss · The Decoder · 12月4日 10:17

**「背景」** Qwen4-35B-A3B 是 Qwen4 家族首个采用 MoE 架构的小尺寸开放权重模型；RSS 转述的规格显示，模型包含 3B 激活参数、20B n-gram embedding 和 2B MTP，总参数规模为 57B。该模型采用 Apache 2.0 协议，本次成本比较以 Qwen3.8-27B 为参照。

**「影响」** 对于需要图像处理和本地推理的开发者，开放权重以及 Ollama、vLLM、SGLang 的运行支持提供了明确的可选部署路径；按公布的 API 价格，标准输入为每百万 tokens 0.06 美元，输出为 0.36 美元，缓存命中输入为 0.003 美元。实际选型时仍需核对工作负载和硬件要求，因为来源没有给出本地部署的硬件门槛，且 0.55 美元每任务是评测方的比较数字，并不等同于所有场景的实测费用。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://the-decoder.com/alibabas-new-open-qwen-model-runs-tasks-for-0-55-roughly-6x-cheaper-than-its-predecessor/">Alibaba&#x27;s new open Qwen model runs tasks for $0.55, roughly 6x cheaper than its predecessor</a></li>

</ul>
</details>

**标签**: `#Qwen`, `#open-weight AI`, `#local inference`, `#model deployment`

---

<a id="item-tech-news-5"></a>
### [Claude Code BM25 搜索据称削减逾 85% MCP 工具定义开销](https://x.com/adocomplete/status/2128985231051120656) ⭐️ 7.0/10

**级别**: 核心必看

Ado Kukic 介绍了一项面向多服务器 MCP 用户的 Claude Code 上下文优化：在配置中加入 tool\_search\_tool\_bm25\_20251119 以进行自然语言查询，或使用其 regex 变体，并对低频工具设置 defer\_loading: true。其称这一组合可将 MCP 工具定义造成的上下文开销削减 85% 以上；但原文未披露测试环境、基线或测量方法，因此该比例属于作者报告值，而非独立验证结果。

rss · AI 热榜 · 12月4日 22:50

**「优化工具定义的加载方式」** 多个 MCP 服务器暴露的工具定义会占用 Claude Code 的上下文，工具数量增多时负担随之上升。BM25 搜索配置和 defer\_loading 分别从工具发现与延迟加载两个环节调整定义进入上下文的方式，而不是减少 MCP 服务器实际提供的工具数量。

**「多服务器用户可测试该方案」** 多服务器 MCP 用户可以尝试启用自然语言或 regex 的 BM25 工具搜索，并将近用工具标记为 defer\_loading: true，以减少预加载定义造成的上下文负担。由于来源没有提供测量方法或兼容信息，实际节省幅度及工具发现表现仍需在自身的 MCP 服务器组合中验证。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://x.com/adocomplete/status/2128985231051120656">Claude Code 用 tool_search_tool_bm25 将多 server MCP 定义开销削减 85% 以上</a></li>

</ul>
</details>

**标签**: `#Claude Code`, `#MCP`, `#BM25`, `#上下文管理`, `#工具搜索`

---

<a id="item-tech-news-6"></a>
### [腾讯混元开放 Hy4 权重并开源 HyProver](https://mp.weixin.qq.com/s/mq5YPTNp-1oMskL-aufG8A) ⭐️ 7.0/10

**级别**: 核心必看

腾讯混元开放了 Hy4 数学模型权重，面向数学推理研究者和开源 Agent 开发者同步开源多智能体定理证明系统 HyProver，并发布包含 140 道开放问题的 HYM140 评测集，公开其中 52 道解出题目的全部原始思维链轨迹。评测中，GPT-6.1 Sol 以 59.3% 的单次通过率和每题 1.55 美元成本领先；Hy4 的通过率为 26.4%，幻觉率为 9.5%。腾讯还称，Hy4 解决了 Hammer 于 1961 年提出的两点源定向 X 射线凸体确定问题等开放难题，但这一成果在所给材料中属于发布方陈述，未提供独立验证。

rss · AI 热榜 · 12月4日 03:37

**「开放数学证明评测的研究语境」** 开放数学问题评测不能只依靠固定答案判分，还需要检查模型给出的证明过程及其结论能否成立；HYM140 附带已解出题目的原始思维链轨迹，为复核证明过程提供了材料。多智能体定理证明的基本思路是由多个智能体协作完成证明任务；随着 Hy4 权重和 HyProver 系统开放，研究者可以在自己的环境中部署、修改并复现相关实验。

**「数学证明研究可复跑与核查」** 此次发布使研究团队能够结合 Hy4 权重、HyProver、HYM140 数据与公开轨迹，在自有环境中复跑并审查证明过程；腾讯的结果仓库包含 52 个 Hy4 解法、HyProver 额外 13 个解法及全部 416 次 Hy4 运行。采用这些成果的研究者应进行独立严格性核查，而不是仅依据汇总通过率接受其开放难题结论。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://mp.weixin.qq.com/s/mq5YPTNp-1oMskL-aufG8A">腾讯混元开放 Hy4 数学模型权重，发布 HYM140 开放问题评测并开源 HyProver</a></li>
<li><a href="https://github.com/Tencent-Hunyuan/Hyra-results/">GitHub - Tencent-Hunyuan/Hyra-results: Research artifacts ...</a></li>

</ul>
</details>

**标签**: `#multi-agent systems`, `#open-source AI`, `#mathematical reasoning`, `#AI benchmarks`, `#model weights`

---

<a id="item-tech-news-7"></a>
### [Qwen4-35B-A3B 获 SGLang 本地运行支持](https://x.com/Alibaba_Qwen/status/2128684188610261276) ⭐️ 7.0/10

**级别**: 核心必看

通义千问转发 SGLang 支持公告，确认 Qwen4-35B-A3B 可在 SGLang 中本地运行；该模型沿用 Qwen3.8-Flash-Next 的 QSA、HC 与 PLE 架构。公告列出的 cc=1 测试中，解码速度分别为 RTX 5090 的 512.1 tok/s、RTX PRO 6000 的 435.7 tok/s 和 DGX Spark 的 104.1 tok/s。通过 Paged Experts，模型还可运行于 16 GB NVIDIA GPU；公告称 16 GB Blackwell 配置达到 102 tok/s，并建议搭配 64 GB 主机内存。

rss · AI 热榜 · 12月4日 02:53

**「模型专用部署支持」** 这项本地运行支持建立在 SGLang 已为 Qwen4-35B-A3B 的混合 GDN + QSA MoE 架构提供 day-0 部署配方的基础上，官方文档覆盖 NVIDIA、AMD、PPU 和本地设备。该模型沿用 Qwen3.8-Flash-Next 的 QSA、HC 与 PLE 架构，因此本次公告针对的是这一特定模型架构的本地推理适配。

**「16 GB 显卡部署路径」** 对于显存受限的本地推理用户，Paged Experts 提供了使用 16 GB NVIDIA GPU 运行 Qwen4-35B-A3B 的路径；按公告建议，该配置应预留 64 GB 主机内存。上述速度是支持公告中的特定配置解码吞吐，实际选型时仍需结合自身硬件和工作负载测试。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://x.com/Alibaba_Qwen/status/2128684188610261276">Qwen4-35B-A3B 支持 SGLang 本地运行，RTX 5090 解码速度达 512.1 tok/s</a></li>
<li><a href="https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B">Qwen 4 - 35 B - A 3 B - SGLang Documentation</a></li>

</ul>
</details>

**标签**: `#Qwen4-35B-A3B`, `#SGLang`, `#local inference`, `#GPU serving`, `#model deployment`

---

<a id="item-tech-news-8"></a>
### [Unsloth 发布 Qwen4-35B-A3B 动态 GGUF 与 MLX 量化](https://x.com/UnslothAI/status/2128672937003917660) ⭐️ 7.0/10

**级别**: 核心必看

Unsloth 已为 Qwen4-35B-A3B 发布 Dynamic GGUF 量化并上传 MLX 量化版本，宣称模型可在约 18GB 内存环境中本地运行，并可通过 Unsloth Desktop 自动 offload。该模型是原生多模态 MoE，具有 35B 总参数、3B 激活参数和 1M token 原生上下文，并以 Apache 2.0 许可开源。提供的硬件需求档位从 UD-IQ1\_S 的 9.3GB 延伸至 UD-Q8\_K\_XL 的 38.8GB；图中还列出 DeepSWE v1.3 得分 61.8、Terminal Bench 4.1 得分 21.2，但来源未说明对比对象和完整测试方法。

rss · AI 热榜 · 12月4日 02:09

**「本地运行的前置条件」** 这类量化模型需要配合本地推理工具和匹配的硬件配置；Unsloth 文档说明其 Qwen4 版本可通过 llama.cpp 或 Unsloth Desktop 加载，Desktop 能自动载入参数并设置硬件选项，用户仍可手动调整。3-bit Dynamic GGUF 的 18GB RAM 运行档位还要求在 SSD 上提供约 20GB 的 engram 空间，因此“18GB 内存可运行”并不等于无需额外存储条件。

**「本地部署需按量化档位匹配硬件」** 拥有约 18GB 内存的本地 AI 用户现在可选择 Unsloth 的 Dynamic GGUF 部署 Qwen4-35B-A3B，Apple 平台用户也可使用 MLX 量化，并利用 Unsloth Desktop 的自动 offload。由于各量化版本需求从 9.3GB 到 38.8GB 不等，18GB 运行条件并非适用于所有档位，部署者仍需依据可用内存选择量化版本；编码能力则应结合上述厂商提供的基准数据自行验证。

<details><summary>来源依据</summary>
<ul>
<li><a href="https://x.com/UnslothAI/status/2128672937003917660">Unsloth 发布 Qwen4-35B-A3B 动态 GGUF 量化，18GB 内存即可本地运行</a></li>
<li><a href="https://unsloth.ai/docs/models/qwen4">Qwen 4 35 B - A 3 B : How to Run Locally | Unsloth Documentation</a></li>

</ul>
</details>

**标签**: `#Qwen4`, `#GGUF 量化`, `#本地模型部署`, `#MLX`, `#编码代理`

---

### 更多动态

<a id="item-tech-news-9"></a>
#### [Grok Bot 1.0 的知识库驱动入职实践](https://latent.space/p/deep_dive_on_grok_bot_1_0_lauren_tan_matt_palmer_spacexsi/) ⭐️ 6.0/10

这期《Deep Dive on Grok Bot 1.0》介绍了一种面向开发者入职的代理式工作流：Matt Palmer 加入 Cursor 后，将一个早期 Grok Bot 接入团队知识库，尝试在不通过 Slack 打扰新任经理 Lee Robinson 的情况下了解团队事务。核心思路是让机器人依据团队知识库回答入职问题，但现有内容在实施细节、限制和结果公布前即被截断，因此尚无法确认它能自动化哪些具体环节、是否公开可用，或是否产生可衡量的效率提升。

rss · Latent Space · 12月4日 04:16
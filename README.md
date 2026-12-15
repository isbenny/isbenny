[![Benny · Agents + 42.195 km · A runner and a robot on a pixel-art riverfront at sunset](https://raw.githubusercontent.com/isbenny/isbenny/main/benny-run.png)](https://isbenny.github.io/awesome-workbuddy/#gallery)

**你好，我是 Benny。** 我是 AI 应用开发者，也跑马拉松。我从工作和训练里的小麻烦开始做产品。让模型读懂需求，让代码算清结果，再用反例检查它在哪些地方会出错。

I build local-first AI tools for office work and running. I publish working demos, test cases, and the mistakes that changed my designs.

[**试做一组图文卡片**](https://isbenny.github.io/benny-skills/)　·　[**把笔记变成工作台**](https://isbenny.github.io/awesome-workbuddy/#notes)　·　[**看一次模型误判**](https://github.com/isbenny/awesome-workbuddy/blob/main/FIELD-TEST.md)　·　[学习日志](https://github.com/isbenny/agent-lab/blob/main/LEARNING.md)　·　[跑步小测](https://github.com/isbenny/paceproof#three-quick-cases)

## <img src="https://raw.githubusercontent.com/isbenny/isbenny/main/build.png" width="32" alt=""> 作品入口　/　Projects

### [PoC Studio](https://github.com/isbenny/ai-poc-studio) · WorkBuddy 与本地算力方案验证台

一条售后工单缺了序列号，AI 应该继续分派，还是退回补资料？我把这个问题做成了一次可操作的售前演练。换成自己的业务，安排专家、工具与人工复核，再用两笔账判断流程能省多少工时、服务器能替代多少推理费用。

[**自定义业务方案 →**](https://isbenny.github.io/ai-poc-studio/)　·　[试试剪辑与排期](https://isbenny.github.io/ai-poc-studio/?demo=diagnose)　·　[核对电商补货](https://isbenny.github.io/ai-poc-studio/?demo=shop)　·　[WorkBuddy 交付清单](https://github.com/isbenny/ai-poc-studio/blob/main/WORKBUDDY.md)

### [Benny Skills](https://github.com/isbenny/benny-skills) · 一稿多用

一篇经营复盘，做成图文卡片、公众号草稿和口播字幕。我给改写流程加了一步数字核对。把「补 45 件」写成「补 54 件」时，可以按行号回到原稿检查。

<a href="https://isbenny.github.io/benny-skills/"><img src="https://raw.githubusercontent.com/isbenny/benny-skills/main/examples/pixel.png" width="31%" alt="像素暮色"> <img src="https://raw.githubusercontent.com/isbenny/benny-skills/main/examples/ink.png" width="31%" alt="青墨山水"> <img src="https://raw.githubusercontent.com/isbenny/benny-skills/main/examples/sun.png" width="31%" alt="落日海报"></a>

[**浏览器试用 →**](https://isbenny.github.io/benny-skills/)　·　[4 个 Agent Skills](https://github.com/isbenny/benny-skills/tree/main/skills)　·　[复现测试](https://github.com/isbenny/benny-skills/blob/main/test.js)

### [Awesome WorkBuddy](https://github.com/isbenny/awesome-workbuddy) · 用一句话搭建工作台

**同一笔订单，为什么周报说要预警，大促复盘却说不用？** 支付 1,000 元，退款 100 元。两份资料分别把提醒线定在 8% 和 12%。在[资料转工作台](https://isbenny.github.io/awesome-workbuddy/#notes)载入三份示例，可以核对来源、试算差异，再决定用哪条规则。

[**试算补货缺口 →**](https://isbenny.github.io/awesome-workbuddy/cases/parts/)　·　[12 个交互案例](https://isbenny.github.io/awesome-workbuddy/cases/)　·　[AI 搭建师](https://isbenny.github.io/awesome-workbuddy/#builder)　·　[源码与测试](https://github.com/isbenny/awesome-workbuddy/blob/main/test.mjs)

| 项目 | 解决的问题 | 从这里开始 |
| --- | --- | --- |
| [DeskBits](https://github.com/isbenny/deskbits) | 在本机对比两版 Excel 报价，按 SKU 标出涨跌、重复项和原始行号。 | [报价样表](https://github.com/isbenny/deskbits#先看一个报价例子) |
| [RunWise AI Coach](https://github.com/isbenny/runwise-ai-coach) | 通过 MCP 读取获授权的 Garmin 和 COROS 数据。由 Python 计算，智能体解释调课依据。 | [计算规则](https://github.com/isbenny/runwise-ai-coach/blob/main/references/calculations.md) |
| [PaceProof](https://github.com/isbenny/paceproof) | 用 12 个合成案例测试 AI 教练，区分有依据、与证据矛盾和无法判断。 | [试答三题](https://github.com/isbenny/paceproof#three-quick-cases) |
| [知乐 Zhile](https://github.com/isbenny/zhile) | 基于 go-music-dl 改造 Android 和 Web 音乐体验，支持本地音乐与歌单。 | [上游与改动](https://github.com/isbenny/zhile/blob/main/NOTICE) |

## <img src="https://raw.githubusercontent.com/isbenny/isbenny/main/lab.png" width="32" alt=""> 最近在学　/　[Agent Lab](https://github.com/isbenny/agent-lab)

**2026.12.15 · 省了人工，就该买服务器吗？** 一条虚构工单暴露了模型对业务状态的误判。我把复核过程和两种回报算法整理成了[可复现的试点记录 →](https://github.com/isbenny/agent-lab/blob/main/06-pilot.md)

**2026.12.14 · 数字一样，内容就对了吗？** 两家店的销量对调，数字集合仍然相同。我在工具里保留了这个反例，明确哪些错误需要人工复核。[实验与复现 →](https://github.com/isbenny/agent-lab/blob/main/05-content-checks.md)

**2026.12.13 · 模型选对工具了吗？** 同一组 8 道库存题，本机 Qwen 批量选择命中 5 道，逐条输出结构化决定命中 7 道。一次错误让我回头检查搭建师，修掉了「看最近 7 天」可能把退款阈值从 8% 改成 7% 的问题。[逐题记录与复现代码 →](https://github.com/isbenny/agent-lab/blob/main/04-routing.md)

**2026.12.12 · 在浏览器和本机跑 Qwen。** 我让小模型搭一个带退款预警的电商工作台。它给了格式正确的配置，却选了项目管理模板。我把这个错误写进回归测试，让明确的业务指标优先决定模板。[复现过程与修复 →](https://github.com/isbenny/awesome-workbuddy/blob/main/FIELD-TEST.md)

| 实验 | 我想验证什么 |
| --- | --- |
| [01 · 工具调用](https://github.com/isbenny/agent-lab/blob/main/01-tool-calling.md) | 库存工具只允许查询，收到修改请求怎么办？ |
| [02 · MCP 通信](https://github.com/isbenny/agent-lab/blob/main/02-mcp.md) | 客户端发现了工具，为什么还拿不到数量？ |
| [03 · Agent 评测](https://github.com/isbenny/agent-lab/blob/main/03-evals.md) | 怎样让测试发现模型把「查不到」说成了「库存为零」？ |

## <img src="https://raw.githubusercontent.com/isbenny/isbenny/main/run.png" width="32" alt=""> 跑步与代码　/　Running

**10 公里跑了 50 分钟，后半程掉速了吗？** 同一个完赛时间，后半程可能更快、更慢，也可能和前半程一样。这是我写 [PaceProof](https://github.com/isbenny/paceproof) 的起点。如果你也在做运动数据分析，欢迎[出一道容易让 AI 答错的题](https://github.com/isbenny/paceproof/issues/new)。

<a id="agent-forks"></a>

<details>
<summary>二次开发选型 · Agent forks</summary>

以下是我用来学习和做实验的上游项目，保留原作者署名和许可。

[Qwen-Agent](https://github.com/isbenny/Qwen-Agent) · 中文工具调用　/　[nanobot](https://github.com/isbenny/nanobot) · 个人助手　/　[smolagents](https://github.com/isbenny/smolagents) · 评测实验

</details>

<details>
<summary>像素横幅是怎么画的？</summary>

我用 [Python 和 Pillow](https://github.com/isbenny/isbenny/blob/main/draw_profile.py) 逐格画出跑者和字母，背景和图标来自 [Awesome WorkBuddy 的像素画](https://github.com/isbenny/awesome-workbuddy/blob/52268d874f5c14e8bd2a23266629d9f022860ba7/artwork.py)。把两个仓库克隆到同一目录下，在 `isbenny` 里安装 Pillow，运行 `python draw_profile.py` 就能重新绘制横幅和三个图标。

</details>

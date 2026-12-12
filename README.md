[![Benny · Agents + 42.195 km · A runner and a robot on a pixel-art riverfront at sunset](https://raw.githubusercontent.com/isbenny/isbenny/main/benny-run.png)](https://isbenny.github.io/awesome-workbuddy/#gallery)

**你好，我是 Benny。** 我做 AI 应用，也跑马拉松。我关心的是怎样让工具在本机运行，也让用户能核对模型给出的答案。

I build local-first AI agents and tools for work and running. I like small experiments that make model errors easy to spot.

[**试玩工作台**](https://isbenny.github.io/awesome-workbuddy/#gallery)　·　[**看一次模型误判**](https://github.com/isbenny/awesome-workbuddy/blob/main/FIELD-TEST.md)　·　[学习日志](https://github.com/isbenny/agent-lab/blob/main/LEARNING.md)　·　[跑步小测](https://github.com/isbenny/paceproof#three-quick-cases)

## <img src="https://raw.githubusercontent.com/isbenny/isbenny/main/build.png" width="32" alt=""> 作品入口　/　Projects

### [Awesome WorkBuddy](https://github.com/isbenny/awesome-workbuddy) · 用一句话搭建工作台

仓库里有 85 件配件，目标是 123 件，为什么要补 **45 件**？因为多出的电源和散热器补不了硬盘的缺口。打开下面的案例，把硬盘数量从 12 改成 32，就能看到哪些提醒消失了。

[**试算补货缺口 →**](https://isbenny.github.io/awesome-workbuddy/cases/parts/)　·　[12 个交互案例](https://isbenny.github.io/awesome-workbuddy/cases/)　·　[AI 搭建师](https://isbenny.github.io/awesome-workbuddy/#builder)　·　[源码与测试](https://github.com/isbenny/awesome-workbuddy/blob/main/test.mjs)

| 项目 | 解决的问题 | 从这里开始 |
| --- | --- | --- |
| [DeskBits](https://github.com/isbenny/deskbits) | 在本机对比两版 Excel 报价，按 SKU 标出涨跌、重复项和原始行号。 | [报价样表](https://github.com/isbenny/deskbits#先看一个报价例子) |
| [RunWise AI Coach](https://github.com/isbenny/runwise-ai-coach) | 通过 MCP 读取获授权的 Garmin 和 COROS 数据。由 Python 计算，智能体解释调课依据。 | [计算规则](https://github.com/isbenny/runwise-ai-coach/blob/main/references/calculations.md) |
| [PaceProof](https://github.com/isbenny/paceproof) | 用 12 个合成案例测试 AI 教练，区分有依据、与证据矛盾和无法判断。 | [试答三题](https://github.com/isbenny/paceproof#three-quick-cases) |
| [知乐 Zhile](https://github.com/isbenny/zhile) | 基于 go-music-dl 改造 Android 和 Web 音乐体验，支持本地音乐与歌单。 | [上游与改动](https://github.com/isbenny/zhile/blob/main/NOTICE) |

## <img src="https://raw.githubusercontent.com/isbenny/isbenny/main/lab.png" width="32" alt=""> 最近在学　/　Agent Lab

**2026.12.12 · 在浏览器和本机跑 Qwen。** 我让小模型搭一个带退款预警的电商工作台。它给了格式正确的配置，却选了项目管理模板。我把这个错误写进回归测试，让明确的业务指标优先决定模板。[复现过程与修复 →](https://github.com/isbenny/awesome-workbuddy/blob/main/FIELD-TEST.md)

| 实验 | 我想验证什么 |
| --- | --- |
| [01 · 工具调用](https://github.com/isbenny/agent-lab/blob/main/01-tool-calling.md) | 库存工具只允许查询，收到修改请求怎么办？ |
| [02 · MCP 通信](https://github.com/isbenny/agent-lab/blob/main/02-mcp.md) | 客户端发现了工具，为什么还拿不到数量？ |
| [03 · Agent 评测](https://github.com/isbenny/agent-lab/blob/main/03-evals.md) | 怎样让测试发现模型把「查不到」说成了「库存为零」？ |

## <img src="https://raw.githubusercontent.com/isbenny/isbenny/main/run.png" width="32" alt=""> 跑步与代码　/　Running

**10 公里跑了 50 分钟，后半程掉速了吗？** 同一个完赛时间，后半程可能更快、更慢，也可能和前半程一样。这是我写 [PaceProof](https://github.com/isbenny/paceproof) 的起点。如果你也在做运动数据分析，欢迎[出一道容易让 AI 答错的题](https://github.com/isbenny/paceproof/issues/new)。

<details>
<summary>二次开发选型 · Agent forks</summary>

以下是我用来学习和做实验的上游项目，保留原作者署名和许可。

[Qwen-Agent](https://github.com/isbenny/Qwen-Agent) · 中文工具调用　/　[nanobot](https://github.com/isbenny/nanobot) · 个人助手　/　[smolagents](https://github.com/isbenny/smolagents) · 评测实验

</details>

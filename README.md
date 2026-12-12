![Benny · AI Engineer and Marathon Runner. A lime route climbs a blue wireframe ridge.](https://raw.githubusercontent.com/isbenny/isbenny/703cb0f25a5386f32d7e5b9fabd634bb9af0789e/track.svg)

**我做 AI 智能体和办公小工具，也跑马拉松。** 我喜欢从具体问题出发，比如如何找出两份报价里的差异，或者怎样判断 AI 教练有没有读懂一场跑步。

I build local-first tools for work and running. My current focus is how agents call tools and handle incomplete evidence.

[**WorkBuddy 资源库 ↗**](https://github.com/isbenny/awesome-workbuddy)　 · 　[办公工具](https://github.com/isbenny/deskbits)　 · 　[学习日志](https://github.com/isbenny/agent-lab/blob/main/LEARNING.md)　 · 　[在线答三题](https://github.com/isbenny/paceproof#three-quick-cases)　 · 　[Agent forks](#agent-forks)

## Learning now　/　最近在学

**2026.12.12**　[Agent Lab](https://github.com/isbenny/agent-lab)　·　从一个库存查询开始，弄清「没有库存」和「没有查到」的区别。

| 技术 | 这次在验证什么 | 学习记录 |
| --- | --- | --- |
| Agent 工具调用 | 只允许查库存，遇到修改请求怎么办？ | [01 · 请求与参数](https://github.com/isbenny/agent-lab/blob/main/01-tool-calling.md) |
| MCP | 能发现工具，为什么客户端拿不到数量？ | [02 · 本地进程联调](https://github.com/isbenny/agent-lab/blob/main/02-mcp.md) |
| Agent Evals | 怎样让测试发现「未知」被写成了 0？ | [03 · 反例与回归](https://github.com/isbenny/agent-lab/blob/main/03-evals.md) |

下一步准备用本地 Qwen 模型测试工具选择和追问。 [查看实验计划 →](https://github.com/isbenny/agent-lab/blob/main/LEARNING.md)

## Selected work　/　代表作

### [Awesome WorkBuddy](https://github.com/isbenny/awesome-workbuddy)　·　全场景实用资源库

按学习、生活、创作和工作场景查找资料。用离线工具算跑步配速、规划阅读进度、核对供应商报价，或把带有样例和验收条件的技能导入 WorkBuddy。

[在线搜索与试用](https://isbenny.github.io/awesome-workbuddy/)　/　[选择技能](https://isbenny.github.io/awesome-workbuddy/#import)　/　[任务卡](https://github.com/isbenny/awesome-workbuddy/blob/main/TASKS.md)　/　[分享你的工作台](https://github.com/isbenny/awesome-workbuddy/blob/main/CONTRIBUTING.md)

### [DeskBits](https://github.com/isbenny/deskbits)　·　办公对表工具

两版报价按 SKU 查涨跌，一批收货按 SN 查缺件和重复。报告保留原表行号，遇到同一商品有两种新价时，交给人复核。Excel 和 CSV 都在本机处理。

[样表与用法](https://github.com/isbenny/deskbits#先看一个报价例子)　/　[下一批工具](https://github.com/isbenny/deskbits/blob/main/ROADMAP.md)　/　[提一个办公难题](https://github.com/isbenny/deskbits/issues/new)

### [PaceProof](https://github.com/isbenny/paceproof)　·　AI 教练评测

10 公里跑了 50 分钟，后半程掉速了吗？PaceProof 用 12 个合成案例，检查模型能否分清「有依据」「有矛盾」「无法判断」。

[在线答三题](https://github.com/isbenny/paceproof#three-quick-cases)　/　[评分源码](https://github.com/isbenny/paceproof/blob/main/paceproof.py)　/　[Qwen-Agent 示例](https://github.com/isbenny/paceproof/blob/main/qwen_eval.py)

### [RunWise AI Coach](https://github.com/isbenny/runwise-ai-coach)　·　稳跑 AI 教练

通过 MCP 读取获授权的 Garmin 和 COROS 训练数据。Python 负责计算，智能体解释调课依据，跑者确认后再保存新版本。

[安装指南](https://github.com/isbenny/runwise-ai-coach/blob/main/references/workbuddy-desktop.md)　/　[计算规则](https://github.com/isbenny/runwise-ai-coach/blob/main/references/calculations.md)　/　[版本与回滚](https://github.com/isbenny/runwise-ai-coach/blob/main/references/persistence.md)

### [Zhile](https://github.com/isbenny/zhile)　·　知乐

基于 [go-music-dl](https://github.com/guohuiyuan/go-music-dl) 的 Android 与 Web 音乐工具。重新设计了从发现音乐到播放的路径，整合本地音乐和歌单，保留 AGPL-3.0 许可及上游署名。

[改动说明](https://github.com/isbenny/zhile/blob/main/NOTICE)　/　[构建过程](https://github.com/isbenny/zhile/blob/main/docs/BUILD.md)

## Agent forks

以下是我为二次开发选的开源项目。各 Fork 保留原作者署名和许可。

[**Qwen-Agent**](https://github.com/isbenny/Qwen-Agent) · 工具调用　 / 　[**nanobot**](https://github.com/isbenny/nanobot) · 个人助手　 / 　[**smolagents**](https://github.com/isbenny/smolagents) · 评测实验

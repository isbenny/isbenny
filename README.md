![Benny · AI Engineer and Marathon Runner. A lime route climbs a blue wireframe ridge.](https://raw.githubusercontent.com/isbenny/isbenny/703cb0f25a5386f32d7e5b9fabd634bb9af0789e/track.svg)

**我做 AI 智能体，也跑马拉松。** 我把跑步中遇到的问题做成工具，用真实的使用场景检验模型。

I build local-first agents for runners. RunWise turns watch data into training plans. PaceProof checks what an agent can actually infer from that data.

[**PaceProof ↗**](https://github.com/isbenny/paceproof)　 · 　[RunWise](https://github.com/isbenny/runwise-ai-coach)　 · 　[Zhile](https://github.com/isbenny/zhile)　 · 　[Agent forks](#agent-forks)

## Selected work　/　代表作

### [PaceProof](https://github.com/isbenny/paceproof)　·　AI 教练评测

**10 公里跑了 50 分钟，后半程掉速了吗？** 前后各跑 25 分钟，或者先跑 23 分钟再跑 27 分钟，总用时都一样。PaceProof 用 12 个合成案例，检查模型能否分清「有依据」「有矛盾」「无法判断」。

[在线答三题](https://github.com/isbenny/paceproof#three-quick-cases)　/　[30 秒试跑](https://github.com/isbenny/paceproof#try-it-in-30-seconds)　/　[评分源码](https://github.com/isbenny/paceproof/blob/main/paceproof.py)　/　[Qwen-Agent 示例](https://github.com/isbenny/paceproof/blob/main/qwen_eval.py)

### [RunWise AI Coach](https://github.com/isbenny/runwise-ai-coach)　·　稳跑 AI 教练

通过 MCP 读取获授权的 Garmin 和 COROS 训练数据。Python 负责计算，智能体解释调课依据，跑者确认后再保存新版本。

[安装指南](https://github.com/isbenny/runwise-ai-coach/blob/main/references/workbuddy-desktop.md)　/　[计算规则](https://github.com/isbenny/runwise-ai-coach/blob/main/references/calculations.md)　/　[版本与回滚](https://github.com/isbenny/runwise-ai-coach/blob/main/references/persistence.md)

### [Zhile](https://github.com/isbenny/zhile)　·　知乐

基于 [go-music-dl](https://github.com/guohuiyuan/go-music-dl) 的 Android 与 Web 音乐工具。我重新设计了从发现音乐到播放的路径，整合本地音乐和歌单，并保留 AGPL-3.0 许可及上游署名。

[改动说明](https://github.com/isbenny/zhile/blob/main/NOTICE)　/　[构建过程](https://github.com/isbenny/zhile/blob/main/docs/BUILD.md)

## Agent forks

以下是我为二次开发选的开源项目。各 Fork 保留原作者署名和许可。

[**Qwen-Agent**](https://github.com/isbenny/Qwen-Agent) · 工具调用　 / 　[**nanobot**](https://github.com/isbenny/nanobot) · 个人助手　 / 　[**smolagents**](https://github.com/isbenny/smolagents) · 评测实验

**遇到过 AI 教练看错数据吗？** 欢迎用虚构数字[给 PaceProof 出一道题](https://github.com/isbenny/paceproof/issues/new)。

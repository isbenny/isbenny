![Benny · Applied AI — AI engineer and marathon runner. A running track splits into two paths, execute and review.](./track.svg)

**我做本地优先的 AI 工具，也跑马拉松。** 跑完一次长距离，我最想知道的是，下一次训练该不该调整。这个问题让我开始做稳跑。

I build local-first agents and creative tools. As a marathon runner, I started RunWise with a question I ask after every long run. **What should change in my next workout, and why?**

## [RunWise AI Coach · 稳跑 AI 教练](https://github.com/isbenny/runwise-ai-coach)

A coaching skill for Garmin and COROS. The watch supplies the observations, Python handles the calculations, and the runner decides whether to accept a change.

**如果手表只返回总距离和用时，AI 能判断我后半程掉速了吗？**

不能。10 公里用时 50 分钟，均速是 5′00″/km。前后各跑 25 分钟，或者前半程 23 分钟、后半程 27 分钟，均速都一样。稳跑会保留可核实的均速，标明分段缺失。调整课表前，它会列出改动和依据，等跑者确认。

[安装指南 · Setup](https://github.com/isbenny/runwise-ai-coach/blob/main/references/workbuddy-desktop.md) · [计算规则 · Data contract](https://github.com/isbenny/runwise-ai-coach/blob/main/references/calculations.md) · [课表版本与回滚 · Plan history](https://github.com/isbenny/runwise-ai-coach/blob/main/references/persistence.md)

## [Zhile · 知乐](https://github.com/isbenny/zhile)

An Android and web music player adapted from [go-music-dl](https://github.com/guohuiyuan/go-music-dl) under AGPL-3.0.

我重新设计了从发现音乐到播放的路径，把本地音乐、歌单和在线播放放进同一套导航。可以从[修改说明](https://github.com/isbenny/zhile/blob/main/NOTICE)查看与上游的差异，也可以直接看[构建过程](https://github.com/isbenny/zhile/blob/main/docs/BUILD.md)。

## In the lab · 内部研发

- **Local agents** — 让智能体给出原文依据，把需要人工确认的操作停在执行前。
- **Creative tools** — 把脚本拆成镜头，逐个匹配素材，标出还需要补拍的画面。

欢迎在 [RunWise Issues](https://github.com/isbenny/runwise-ai-coach/issues) 分享一个你希望 AI 教练能回答的问题。Please use synthetic examples and keep GPS tracks and account details private.

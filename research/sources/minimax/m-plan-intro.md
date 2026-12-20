---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://platform.minimaxi.com/docs/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://platform.minimaxi.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# M Plan 概览

> 了解 M Plan 的档位、可用模型、用量与支持的产品。

[**M Plan**](https://www.minimax.cn/m-plan) 是专为个人打造的 AI 订阅，提供 MiniMax 最新旗舰模型 M4 及视频、图片与声音生成模型，让你在工作与爱好中都能得心应手。订阅分为 Go、Explore、Build 和 Scale 四个档位，可按使用强度选择。[立即订阅](https://www.minimax.cn/m-plan)

## 可用模型

| 模型 | Go | Explore | Build | Scale |
| :- | :- | :- | :- | :- |
| 语言模型 | M4 M3.1 Flash DeepSeek V4.1 Flash | M4 M3.1 Flash DeepSeek V4.1 Flash | M4 M3.1 Flash DeepSeek V4.1 Flash | M4 M3.1 Flash DeepSeek V4.1 Flash |
| 视频模型 | 不可用 | H3 | H3 | H3 |
| 图片模型 | H3 Image | H3 Image H3 Image Highspeed | H3 Image H3 Image Highspeed | H3 Image H3 Image Highspeed |
| 声音模型 | 可用 | 可用 | 可用 | 可用 |

Scale 所有模型仅受周额度限制，不受 5 小时额度限制。Go、Explore 和 Build 中，M4、DeepSeek V4.1 Flash、图片和视频模型仅消耗周额度；其他模型同时消耗 5 小时额度和周额度。

## 用量额度

各档位用量的实际消耗会因模型、上下文长度和任务复杂度而不同。你可以参考下表，按自己的实际使用习惯、任务场景来灵活选择档位。

| 档位 | 用量（相对 Go） | 使用参考 | 参照物（周限额） (以在 Agent 应用中用 M4 制作「鹈鹕蹬车 2D 或 3D 动画」为例，估算各档位周限额可完成的数量，实际数量因任务复杂度和使用方式而异。) |
| :- | :- | :- | :- |
| Go | - | 入门使用，完成简单调研、轻量写作或小范围的代码修改。 | ![鹈鹕蹬车](https://filecdn.minimax.chat/docs/m-plan/pelican/20261210-b/pelican-go-stroke-light.svg)约 8–25 |
| Explore | 3 倍 | 每天使用，日常辅助编程、写作与资料整理，处理多轮任务。 | ![鹈鹕蹬车](https://filecdn.minimax.chat/docs/m-plan/pelican/20261210-b/pelican-explore-stroke-light.svg)约 25–70 |
| Build | 12 倍 | 高频使用，处理长上下文、复杂的编程任务或大量多模态创作。 | ![鹈鹕蹬车](https://filecdn.minimax.chat/docs/m-plan/pelican/20261210-b/pelican-build-stroke-light.svg)约 100–300 |
| Scale | 33 倍 | 重度使用，推进大型项目开发、深入调研或密集的多模态创作。 | ![鹈鹕蹬车](https://filecdn.minimax.chat/docs/m-plan/pelican/20261210-b/pelican-scale-stroke-light.svg)约 260–800 |

## 支持的产品

订阅 M Plan 后，你可以通过以下两种方式使用：

> [card] [MiniMax Code · 官方推荐](https://platform.minimaxi.com/docs/m-plan/minimax-code.md)
>
> 从本地项目开发到日常工作，使用 MiniMax 官方 Agent 应用，登录即可享有 M Plan 会员权益，无需另行订阅或配置 API Key。

**其他 AI 工具：** 获取 M Plan 的 [API Key](https://platform.minimax.cn/console/plan)，将模型接入 Claude Code、Codex、Cursor、OpenCode 等其他你习惯用的 AI 工具。

> [card] [Claude Code](https://platform.minimaxi.com/docs/m-plan/claude-code.md)

> [card] [Codex](https://platform.minimaxi.com/docs/m-plan/codex.md)

> [card] [Cursor](https://platform.minimaxi.com/docs/m-plan/cursor.md)

> [card] [OpenCode](https://platform.minimaxi.com/docs/m-plan/opencode.md)

> [card] [Pi](https://platform.minimaxi.com/docs/m-plan/pi.md)

> [card] [Hermes Agent](https://platform.minimaxi.com/docs/m-plan/hermes-agent.md)

> [card] [OpenClaw](https://platform.minimaxi.com/docs/m-plan/openclaw.md)

> [card] [其他工具](https://platform.minimaxi.com/docs/m-plan/other-tools.md)

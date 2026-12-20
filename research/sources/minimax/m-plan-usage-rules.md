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

# 用量说明

> 了解额度何时刷新、如何查看用量，以及额度用尽后可以怎么做。

无论在 MiniMax Code 中使用，还是通过订阅 Key 在其他 AI 工具中使用，消耗的都是同一份 M Plan 额度。

## 额度刷新

额度按适用的时间窗口自动刷新，无需手动操作，也不必等到续费日。Scale 仅设周窗口；Go、Explore 和 Build 消耗的额度类型取决于使用的模型。

| | 5 小时窗口 | 周窗口 |
| :- | :- | :- |
| 适用档位 | Go、Explore、Build | 所有档位 |
| 适用模型 | M4、DeepSeek V4.1 Flash、图片、视频模型除外 | 所有模型 |
| 开始计时 | 第一次使用时 | 第一次使用时 |
| 持续时间 | 5 小时 | 7 天 |
| 结束后 | 额度恢复到所在档位的上限，下一次使用开启新窗口 | 同左 |

* Scale 所有模型仅消耗周额度。Go、Explore 和 Build 中，M4、DeepSeek V4.1 Flash、图片和视频模型仅消耗周额度；其他模型同时消耗 5 小时额度和周额度。
* 对于受两个窗口限制的模型，两个窗口独立刷新，5 小时窗口刷新不会恢复本周已用的额度。
* 窗口到期即刷新，不受期间使用情况影响。以适用的 5 小时窗口为例，10:00 开始计时，窗口将在 15:00 结束；即使额度在 12:00 就已用完，也会在 15:00 恢复。
* 未用完的额度不会累积到下一个窗口，也不会结转到下一个计费周期。

## 查看用量

查看用量记录，可以帮助你了解自己的使用习惯，判断当前档位是否合适。你可以通过以下三种方式查看 M Plan 用量：

* **控制台页面**：在 [用量明细](https://platform.minimax.cn/console/usage) 页面查看当前套餐的已用额度、窗口重置时间和用量分析。
* **MiniMax CLI**：使用 [MiniMax CLI](https://platform.minimaxi.com/docs/m-plan/minimax-cli.md) 时，运行 `mmx quota` 直接在命令行查看用量。
* **API 接口**：使用订阅 Key 查询当前窗口的额度使用百分比与重置时间，详见 [通过 API 查询](#api-query)。

### 通过 API 查询

```bash 请求示例 theme={null}
curl -H 'Authorization: Bearer <订阅 Key>' \
  'https://api.minimax.cn/backend/account/token_plan/remains_percent'
```

> [accordion] 响应示例
>
> ```json theme={null}
> {
>   "model_remains": [
>     {
>       "model_name": "general",
>       "current_interval_used_percent": "8%",
>       "current_interval_total_percent": "100%",
>       "current_interval_status": 1,
>       "end_time": 1796731215319,
>       "remains_time": 1553506,
>       "current_weekly_used_percent": "19%",
>       "current_weekly_total_percent": "100%",
>       "current_weekly_status": 1,
>       "weekly_end_time": 1797274352477,
>       "weekly_remains_time": 544690664
>     }
>   ],
>   "base_resp": {
>     "status_code": 0,
>     "status_msg": "success"
>   }
> }
> ```

> [accordion] 返回字段说明
>
> | 字段 | 说明 |
> | :- | :- |
> | `model_name` | 额度池名称，M Plan / Token Plan 均固定为 `general`（string） |
> | `current_interval_used_percent` | 5 小时窗口已用百分比，如 `"8%"`（string） |
> | `current_interval_total_percent` | 5 小时窗口总额度百分比，如 `"100%"`（string） |
> | `current_interval_status` | 5 小时窗口状态：`1` 正常、`2` 已用尽、`3` 无此限制（int） |
> | `end_time` | 5 小时窗口重置时间，Unix 毫秒时间戳（int64） |
> | `remains_time` | 距离 5 小时窗口重置的剩余毫秒数（int64） |
> | `current_weekly_used_percent` | 周窗口已用百分比，如 `"19%"`（string） |
> | `current_weekly_total_percent` | 周窗口总额度百分比，如 `"100%"`（string） |
> | `current_weekly_status` | 周窗口状态：`1` 正常、`2` 已用尽、`3` 无此限制（int） |
> | `weekly_end_time` | 周窗口重置时间，Unix 毫秒时间戳（int64） |
> | `weekly_remains_time` | 距离周窗口重置的剩余毫秒数（int64） |
> | `base_resp.status_code` | `0` 成功、`1016` API Key 无效、`1003` Key 无权限或 `GroupId` 不匹配（int） |

## 额度用尽后怎么办？

* **升级套餐**：如果额度经常不够用，可以升级到更高档位，详见 [升级与取消](https://platform.minimaxi.com/docs/m-plan/change-plan.md)。
* **等待额度刷新**：Go、Explore 和 Build 的 5 小时额度用尽后，M4、DeepSeek V4.1 Flash、图片和视频模型仍可使用剩余周额度；周额度用尽后，所有模型都需等待周额度刷新。Scale 仅受周额度限制。
* **使用已购积分包**：对于积分包支持的模型与能力，系统优先使用套餐内额度，超出部分再扣除可用的积分。
* **改用按量计费**：需要使用套餐覆盖范围之外的资源，或用于生产环境时，可使用普通按量计费 API Key，费用从开放平台账户余额中扣除。它与订阅 Key 相互独立，不能混用。

## 额度充足，为什么仍然限流？

额度限制与请求速率限制分别计算。即使还有套餐额度，短时间内发送过多请求，或遇到高峰时段的动态限流，也可能暂时无法调用。可以降低请求频率或并发数，稍后重试；这不代表套餐额度已经用尽。

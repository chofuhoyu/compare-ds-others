# 来源与快照

调研时点：**2026-12-21 01:50–02:20（Asia/Shanghai）**。价格与活动都以这个时点抓取的官方页面为准。

`research/sources/` 下的文件是页面正文的本地快照（Markdown、纯文本或 HTML），用于复核；官网会继续更新，发生冲突时以原始 URL 为准。社区文章只用于发现线索或交叉验证，不用于给价格下定论。

## 官方 API

| 资料 | 原始 URL | 本地快照 | 用到的内容 |
|---|---|---|---|
| DeepSeek《模型 & 价格》 | <https://api-docs.deepseek.com/zh-cn/quick_start/pricing> | [pricing.md](deepseek/pricing.md) | 现行 `deepseek-flash`（V4.1-Flash-1214）与 `deepseek-v4-pro`（V4-Pro-0813）的输入/缓存/输出、峰谷时段 |

## 火山引擎（字节）

| 资料 | 原始 URL | 本地快照 | 用到的内容 |
|---|---|---|---|
| 方舟 Agent Plan 个人版：套餐概览 | <https://docs.volcengine.com/docs/ark/agent-plan-personal-plan-overview?lang=zh> | [agent-plan-personal-plan-overview.md](volcengine/agent-plan-personal-plan-overview.md) | 四档价格和 AFP 月额度、5 小时/周额度、模型范围、使用限制 |
| Agent Plan：套餐内 AFP 抵扣规则 | <https://docs.volcengine.com/docs/ark/agent-plan-personal-afp-credits-billing-rules?lang=zh> | [agent-plan-personal-afp-credits-billing-rules.md](volcengine/agent-plan-personal-afp-credits-billing-rules.md) | AFP 公式、DeepSeek 输入/输出抵扣系数 |
| Agent/Coding Plan：模型抵扣系数限时折扣 | <https://docs.volcengine.com/docs/ark/agent-plan-personal-model-discount?lang=zh> | [agent-plan-personal-model-discount.md](volcengine/agent-plan-personal-model-discount.md) | 1214 当前 0.75、2027-01-31 后长期 1.25；V4 Pro 5.5 |
| Agent Plan：Small/Medium 首两月 2.5 折 | <https://docs.volcengine.com/docs/ark/agent-plan-personal-universal-promotion?lang=zh> | [agent-plan-personal-universal-promotion.md](volcengine/agent-plan-personal-universal-promotion.md) | Small ¥9.9、Medium ¥49.9 首两月，至 2027-03-31 |
| Agent Plan：连续包季/包年 | <https://docs.volcengine.com/docs/ark/agent-plan-personal-annual-quarterly?lang=zh> | [agent-plan-personal-annual-quarterly.md](volcengine/agent-plan-personal-annual-quarterly.md) | 连续包年 9.5 折、包季 9.7 折 |
| Coding Plan：套餐概览 | <https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview?lang=zh> | [coding-plan-personal-plan-overview.md](volcengine/coding-plan-personal-plan-overview.md) | Coding Plan 支持 DeepSeek、模型版本、使用限制、5 小时/周/月窗口 |
| Coding Plan：常见问题 | <https://docs.volcengine.com/docs/ark/coding-plan-personal-faq?lang=zh> | [coding-plan-personal-faq.md](volcengine/coding-plan-personal-faq.md) | Lite/Pro 按“预计请求次数”的参考额度（不是 token） |

## 阿里云百炼

| 资料 | 原始 URL | 本地快照 | 用到的内容 |
|---|---|---|---|
| Token Plan 个人版：订阅与权益 | <https://help.aliyun.com/zh/model-studio/token-plan-personal-overview> | [token-plan-personal-overview.md](alibaba/token-plan-personal-overview.md) | 四档定价/额度、新用户价、DeepSeek 模型与闲时 5 折、并发数 |
| Token Plan：用量与额度 | <https://help.aliyun.com/zh/model-studio/token-plan-usage-quota> | [token-plan-usage-quota.md](alibaba/token-plan-usage-quota.md) | Credits 计算示例、抵扣顺序、不会自动转按量 |
| Token Plan：常见问题 | <https://help.aliyun.com/zh/model-studio/token-plan-faq> | [token-plan-faq.md](alibaba/token-plan-faq.md) | 仅限交互式使用；个人版数据用于服务改进；不可退款等 |
| deepseek-v4.1-flash 价格 | <https://help.aliyun.com/zh/model-studio/deepseek-v4-1-flash> | [deepseek-v4-1-flash-model-price.md](alibaba/deepseek-v4-1-flash-model-price.md) | 华北2（北京）的闲时/忙时单价、缓存命中价 |
| deepseek-v4-pro（含 0813 快照）价格 | <https://help.aliyun.com/zh/model-studio/deepseek-v4-pro> | [deepseek-v4-pro-model-price.md](alibaba/deepseek-v4-pro-model-price.md) | V4-Pro-0813 的闲时/忙时价；其缓存命中价与官方不同（¥0.45 vs ¥0.15） |
| qwen3.6-plus 价格 | <https://help.aliyun.com/zh/model-studio/qwen3-6-plus> | [qwen3-6-plus-model-price.md](alibaba/qwen3-6-plus-model-price.md) | 用来核对官方 Credits 示例，反推约 1 Credit≈¥0.01 目录值 |

## 腾讯云

| 资料 | 原始 URL | 本地快照 | 用到的内容 |
|---|---|---|---|
| Token Plan 个人版：套餐概览 | <https://cloud.tencent.com/document/product/1823/130060> | [token-plan-personal-plan-overview.txt](tencent/token-plan-personal-plan-overview.txt) | Lite 39 / 780 积分、Standard 99 / 1980、Pro 299 / 5980、Max 599 / 11980；仅限 AI 工具 |
| Token Plan 个人版：积分用量抵扣规则 | <https://cloud.tencent.com/document/product/1823/133811> | [token-plan-personal-credit-rules.txt](tencent/token-plan-personal-credit-rules.txt) | 20 积分=¥1、DeepSeek 各模型积分价、峰谷时段 |
| Token Plan 个人版：限时优惠活动 | <https://cloud.tencent.com/document/product/1823/140042> | [token-plan-personal-limited-offers.txt](tencent/token-plan-personal-limited-offers.txt) | V4.1-Flash-1214 12/15–12/31 12:00 三折；V4-Pro 的折扣已过期 |

## 百度千帆

| 资料 | 原始 URL | 本地快照 | 用到的内容 |
|---|---|---|---|
| Token Plan 个人版 | <https://cloud.baidu.com/doc/qianfan/s/Dmrabu8b6> | [token-plan-personal.txt](baidu/token-plan-personal.txt) | 首购/续费价、积分档、模型范围、使用限制 |
| Token Plan 企业版 | <https://cloud.baidu.com/doc/qianfan/s/ymq8wwch2> | [token-plan-enterprise.html](baidu/token-plan-enterprise.html) | 企业版公开的“积分折算 Token 数”表；个人版只给了一个约数示例，因此本文标为估算 |

## 华为云

| 资料 | 原始 URL | 本地快照 | 用到的内容 |
|---|---|---|---|
| MaaS Token Plan 个人版套餐概览 | <https://support.huaweicloud.com/Token-plan-maas/tokenplan-maas-0001.html> | [token-plan-personal.txt](huawei/token-plan-personal.txt) | Lite ¥59/5,000万、Standard ¥149/1.3亿、Pro ¥399/3.8亿、Max ¥799/8.8亿；仅 1017；统一 token 计费 |
| MaaS Token Plan 计费 | <https://support.huaweicloud.com/price-maas/price-maas-0035.html> | [token-plan-billing.txt](huawei/token-plan-billing.txt) | 套餐计费项与 DeepSeek-V4.1-Flash-1017 的档位 |

## 另外查到的“更便宜”线索（仅作扩展，不进主排名）

| 资料 | 原始 URL | 备注 |
|---|---|---|
| OpenCode Go 官方文档 | <https://opencode.ai/docs/console/go/> | 本地快照：`opencode/go-docs.md`。$10/月 Go、$40/月 Go Plus；DeepSeek Flash 1214 的月额度以“美元用量”计，Go 档为 $100；V4 Pro 为 $15。 |
| OpenCode Go 模型元数据 API | <https://opencode.ai/inference/go/v1/models> | 本地快照：`opencode/go-models-2026-12-21.json`。`go.monthly_usage` 和 `cost.text`（2026-12-21 查询）给出上一条的当前数值；该计划并非“中国区 Token Plan”。 |
| MiniMax M Plan 概览 | <https://platform.minimax.cn/docs/m-plan/intro> | 本地快照：`minimax/m-plan-intro.md`。49/119/469/1299 元档；DeepSeek V4.1 Flash 只消耗周额度；官方没有公布其绝对 token 配额，无法做精确的元/M 对比。 |
| MiniMax M Plan 常见问题 / 用量规则 | <https://platform.minimax.cn/docs/m-plan/faq>、<https://platform.minimax.cn/docs/m-plan/usage-rules> | 本地快照：`minimax/m-plan-faq.md`、`minimax/m-plan-usage.md`。 |

## 不作为价格依据的第三方材料

- `wmpeng/codingplan` 社区汇总（<https://github.com/wmpeng/codingplan>，更新于 2026-12-20）：用于发现 MiniMax / OpenCode Go 等候选以及交叉核对，不把其“综合单价”当作报价。
- 火山引擎开发者社区文章、阿里云开发者社区文章：用于理解折扣窗口和 Credits 示例，最终数字回到官方帮助中心页面。

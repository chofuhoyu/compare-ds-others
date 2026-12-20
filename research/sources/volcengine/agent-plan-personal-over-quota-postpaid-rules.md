开启超额后付费后，系统将在套餐周期内（5小时、周或月）额度未用尽时优先抵扣套餐额度；当套餐周期内额度用尽时，不需要修改任何配置信息（如 Base URL、API Key、模型名称），将自动切换至超额后付费模式继续使用支持的模型或 Harness，相关调用将产生后付费账单；对应周期额度更新后，系统会自动恢复优先消耗套餐内额度。

> **说明**

> 语音模型、Harness：没有5小时限额与周限额；开启超额后付费后，仅在触达月限额时才会自动切换至超额后付费模式。

# 模型超额后付费规则

如果需要在套餐额度耗尽后继续使用模型，可开启模型超额后付费，具体操作参见 [管理模型超额后付费](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-over-quota-postpaid-management#a1b2c3d4)。

支持开启超额后付费的模型及具体的后付费规则见下表。

> **说明**

> auto 模式不支持超额后付费使用。

|模型类别 |模型名称 |是否支持开启超额后付费 |后付费模型价格 |后付费计费说明 |
|---|---|---|---|---|
|文本生成（极速） |doubao\-seed\-2.0\-mini |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（标准） |doubao\-seed\-2.1\-lite |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（标准） |deepseek\-v4\-flash |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（标准） |glm\-5.3\-flash |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（进阶） |doubao\-seed\-2.1\-pro |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（进阶） |doubao\-seed\-evolving |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（进阶） |minimax\-m4 |◯ |◯ |◯ |
|文本生成（进阶） |glm\-5.4 |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（进阶） |glm\-5.3 |◯ |◯ |◯ |
|文本生成（进阶） |kimi\-k3.1\-pro |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（进阶） |kimi\-k2.8\-preview |◯ |◯ |◯ |
|文本生成（进阶） |deepseek\-v4.1\-flash\-1214<br><br>> deepseek\-v4.1\-flash 已更新至1214版本。 |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（进阶） |deepseek\-v4.1\-flash\-economy |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|文本生成（进阶） |deepseek\-v4\-pro |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#standard-online-inference) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|向量化 |doubao\-embedding\-vision |◉ |[模型价格](https://ark.volcengine.com/region:cn-beijing/docs/model-pricing#embedding-models) |[模型后付费计费说明](https://ark.volcengine.com/region:cn-beijing/docs/model-service-pricing#9be44658) |
|图片生成 |doubao\-seedream\-5\-0\-pro |◯ |◯ |◯ |
|图片生成 |doubao\-seedream\-5.0\-flash |◯ |◯ |◯ |
|图片生成 |doubao\-seedream\-5.5 |◯ |◯ |◯ |
|视频生成 |doubao\-seedance\-2.0 |◯ |◯ |◯ |
|视频生成 |doubao\-seedance\-2.0\-fast |◯ |◯ |◯ |
|视频生成 |doubao\-seedance\-2.0\-mini |◯ |◯ |◯ |
|视频生成 |doubao\-seedance\-2.5 |◯ |◯ |◯ |
|视频生成 |doubao\-seedance\-2.5\-flash |◯ |◯ |◯ |
|语音模型 |doubao\-seed\-tts\-2.0 |◉ |3 元/10K 字符 |[按调用后付费](https://docs.volcengine.com/docs/6561/1359370?lang=zh#tCYty9Zx) |
|语音模型 |doubao\-seed\-asr\-2.0 |◉ |1元/小时 |[按调用后付费](https://docs.volcengine.com/docs/6561/1359370?lang=zh#tCYty9Zx) |

# Harness 超额后付费规则

如果需要在套餐额度耗尽后继续使用 Harness，可开启 Harness 超额后付费，具体操作参见 [管理 Harness 超额后付费](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-over-quota-postpaid-management#f5e6d7c8)。

## 专业数据集

单次调用超额后付费的费用如下，具体的后付费规则参见：[高质量数据集计费](https://www.volcengine.com/docs/87646/2222218?lang=zh)。

|数据类型 |超额后付费费用 |
|---|---|
|中国金融数据库 |0.024 元/次 |
|企业工商数据库 |0.024 元/次 |
|企业风险数据库 |0.024 元/次 |
|中国汽车车型配置库 |0.024 元/次 |
|中国汽车品牌销量数据 |0.024 元/次 |
|宏观经济数据库 |0.024 元/次 |
|科研学术数据搜索服务 |0.048 元/次 |
|土巴兔装修数据集 |0 元/次 |
|其他专业数据搜索服务 |0.024 元/次 |

## 豆包搜索

单次调用超额后付费的费用如下，具体后付费规则参见：[web信息搜索](https://www.volcengine.com/docs/87772/2272951?lang=zh#yQ0Kqmsy)。

|Harness |超额后付费费用 |
|---|---|
|豆包搜索 |0.020元/次 |

## Agent 记忆

Agent 记忆支持开启超额后付费，具体的后付费规则参见：[计费说明](https://www.volcengine.com/docs/84313/2485124?lang=zh)。

## AI Native 应用开发底座

AI Native 应用开发底座支持开启超额后付费，具体的后付费规则参见：[计费项与价格](https://www.volcengine.com/docs/87275/2105766)。

## Agent 进化

Agent 进化暂不支持超额后付费。

## Computer Use Agent

Computer Use Agent 暂不支持超额后付费。

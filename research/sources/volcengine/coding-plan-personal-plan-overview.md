方舟 Coding Plan 是为开发者量身定制的订阅服务，助力高效编码开发。

## 核心优势

* **支持主流模型**：不仅支持主流大语言模型，还支持 Embedding 向量化模型，涵盖 Doubao Seed Evolving、Doubao Seed 2.0 系列、GLM 系列、Kimi 系列、DeepSeek 系列、Doubao Embedding Vision 等模型。

* **兼容主流 AI 编程工具**：支持 Claude Code、OpenCode、OpenClaw、TraeCode、Cline、Cursor、Roo Code、Kilo Code 等主流编程工具，套餐额度共享，适配多种开发场景。

* **多种套餐适配不同场景**：提供 Lite 与 Pro 套餐，适应普通与高强度编程场景。

* **稳定平稳运行**：平台具有多租户隔离能力，调用高峰不会明显降速，TPM 满足正常开发需求。

**Card**

方舟 Coding 开发者交流群

飞书扫码进群，交流 AI Coding 实践与心得

![图片](https://asset.ark-doc-resources.cn/images/CodingPlan/20260706-141656.jpeg)

**Card**

方舟 Agent 开发者交流群

飞书扫码进群，交流 Agent 开发与应用(如 OpenClaw)

![图片](https://asset.ark-doc-resources.cn/images/agent-plan/img_v3_02175_9708a358-657b-4000-9ab9-86b1e45843ag.jpg)

## 快速开始

已了解方舟 Coding Plan 的用户，可以访问 [方舟 Coding Plan 活动](https://www.volcengine.com/activity/codingplan) 按需订阅套餐，参见 [快速开始](https://ark.volcengine.com/region:cn-beijing/docs/coding-plan-personal-get-started) 开启 AI 编程之旅。

## 套餐权益

### 支持模型

支持主流模型：不仅支持主流大语言模型，还支持 Embedding 向量化模型。不同区域可选择的模型请以控制台为准。

> **说明**

* > Coding Plan 针对指定模型提供限时优惠，当前进行中的活动覆盖 Auto 模式、glm\-5.4、deepseek\-v4.1\-flash、deepseek\-v4.1\-flash\-1214、deepseek\-v4.1\-flash\-economy、kimi\-k2.8\-preview、kimi\-k3.1\-pro。具体活动时间、活动状态与优惠规则请以 [Agent/Coding Plan 指定模型抵扣系数限时折扣活动](https://ark.volcengine.com/region:cn-beijing/docs/coding-plan-personal-model-discount) 为准。

* > 在控制台可以查看模型在编码工具中默认的 thinking 行为，真实使用时可由编码工具通过指定参数修改思考行为。

模型配置支持以下两种方式：

* 配置 Model Name，实时切换模型。

* 配置 `ark-code-latest`，在控制台切换模型。

|模型名称 |长度限制(token) |输入模态 |
|---|---|---|
|ark\-code\-latest<br><br>> 对应 Auto 模型 |以实际调用模型为准 |以实际调用模型为准 |
|doubao\-seed\-evolving |上下文窗口：1024K<br><br>最大输出：256K |文本、图片、视频 |
|doubao\-seed\-2.1\-pro |上下文窗口：1024K<br><br>最大输出：256K |文本、图片、视频 |
|doubao\-seed\-2.1\-lite |上下文窗口：1024K<br><br>最大输出：256K |文本、图片、视频、音频 |
|doubao\-seed\-2.0\-mini |上下文窗口：256K<br><br>最大输出：128K |文本、图片、视频、音频 |
|glm\-5.4 |上下文窗口：1024K<br><br>最大输出：128K |文本、图片、视频 |
|glm\-5.3\-flash |上下文窗口：1024K<br><br>最大输出：128K |文本、图片、视频 |
|glm\-5.3 |上下文窗口：1024K<br><br>最大输出：128K |文本 |
|deepseek\-v4.1\-flash\-1214<br><br>> deepseek\-v4.1\-flash 已更新至1214版本。 |上下文窗口：1024K<br><br>最大输出：384K |文本、图片、视频 |
|deepseek\-v4.1\-flash\-economy |上下文窗口：1024K<br><br>最大输出：384K |文本、图片、视频 |
|deepseek\-v4\-flash |上下文窗口：1024K<br><br>最大输出：384K |文本 |
|deepseek\-v4\-pro |上下文窗口：1024K<br><br>最大输出：384K |文本 |
|kimi\-k3.1\-pro |上下文窗口：1024K<br><br>最大输出：1024K |文本、图片、视频 |
|kimi\-k2.8\-preview |上下文窗口：1024K<br><br>最大输出：128k |文本、图片、视频 |
|doubao\-embedding\-vision |上下文窗口：128K |文本、图片、视频 |

### 用量预估说明

> **说明**

> 方舟已推出 Agent Plan 套餐，新增支持全模态模型及专属 Harness，采用精细化 AFP 抵扣规则，用量清晰可查。如需使用，请前往 [方舟 Agent Plan 活动](https://ai.volcengine.com/activity/agentplan?_vtm_=a441938.b656048.0_0.0_0.0.2709_7612576610202109478) 订阅套餐。

资源消耗因请求上下文长度和模型差异巨大，实际可用次数会因此有较大波动。

例如 OpenClaw、Claude Code 开启 Agent Team 模式资源消耗会显著增加，建议仅在复杂多任务开发场景下使用，避免额度快速消耗。

|套餐 |适用场景 |
|---|---|
|Lite 套餐 |中等强度的开发任务，适合大多数开发者。 |
|Pro 套餐 |复杂项目开发，适合高强度工作的开发者。 |

实际可用量会因项目复杂度、代码库规模、是否启用自动接受、是否开启 thinking 等因素而有所不同。套餐用量信息可在 [开通管理页面](https://ark.volcengine.com/region:cn-beijing/openManagement?LLM=%7B%7D&advancedActiveKey=subscribe) 查看。

### 有效期

套餐有效期以自然月为单位，自购买成功当日开始计算。1 个月套餐有效期示例：01.31日订购成功，02.28日 23:59 到期（非闰年）。

### 额度刷新规则

套餐额度在时间周期内耗尽后，需要等待下一个周期自动恢复额度，不会消耗其他资源包或账户余额。

* 每5小时限额：根据首次请求发生时间，以 5 小时为周期定时刷新限额。

* 周限额：每周一 00:00:00 重置周限额。

* 月限额：每订阅月第 1 日 00:00:00 重置月限额。

### 额度使用限制

* 同一订阅套餐可在所有支持的工具中使用，额度共享。

* 套餐额度仅在 AI 编程或 AI 智能体等工具中生效，不可用于 API 调用。在非本服务支持的工具或场景中使用方舟 Coding Plan 权益对应的 Base URL 和 API Key 有可能被识别为滥用/违规，会导致订阅停用或账号封禁。

## 接入 AI 工具

使用 Coding Plan 套餐时遇到报错，可查看对应的报错场景并定位问题，具体可参考[错误码](https://ark.volcengine.com/region:cn-beijing/docs/error-codes)。

**Claude Code**

AI 终端编程助手，自然语言编程

**TraeCode**

智能 IDE，构建新一代编程工作流

**Roo Code**

轻量级编程助手

**Codex CLI**

OpenAI 推出的命令行编程工具

**Pi**

开源终端编程 Agent

**OpenCode**

开源 AI 编程代理工具

**Cline**

VSCode 扩展，代码补全和调试

**Kilo Code**

轻量高性能编程工具

**WorkBuddy**

腾讯桌面 AI 智能体客户端

**ZCode**

智谱推出的 AI 编程助手

**OpenClaw**

开源、自托管个人 AI 助手

**Cursor**

AI 原生代码编辑器

**Hermes Agent**

开源自主 AI 智能体

**DeepSeek Harness**

一切皆插件的智能体框架

## 常见问题

[常见问题](https://ark.volcengine.com/region:cn-beijing/docs/coding-plan-personal-faq)

## 使用协议

[火山引擎数据授权使用协议](https://ark.volcengine.com/region:cn-beijing/docs/volcengine-data-authorization-agreement)

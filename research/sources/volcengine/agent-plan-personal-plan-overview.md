方舟 Agent Plan 是面向个人用户推出的订阅式大模型服务套餐包，新增支持全模态模型及专属 Harness，采用精细化积分计费模式，助力开启 Agent 场景的全新体验。

## 核心优势

* **全模态模型及 Harness 升级**：提供文本生成、图像生成、视频生成、向量化等能力模型，新增豆包搜索等专属 Harness。

* **量大管饱性价比高**：灵活提供 Small、Medium、Large、Max 四档套餐，兼顾大容量与高性价比，相较于后付费模式，享受更高折扣。

* **兼容主流编程与 Agent 工具**：多生态兼容，无缝接入 OpenClaw、Hermes Agent、Claude Code、OpenCode 等主流编程及 Agent 工具。

* **包月省心管理**：包月形式订阅，减少预算管理负担。

* **用量清晰可查**：采用 Agent 燃料值（Agent Fuel Point，后简称 AFP）作为统一用量单位，额度用量清晰可查。

**Card**

方舟 Coding 开发者交流群

飞书扫码进群，交流 AI Coding 实践与心得

![图片](https://asset.ark-doc-resources.cn/images/CodingPlan/20260706-141656.jpeg)

**Card**

方舟 Agent 开发者交流群

飞书扫码进群，交流 Agent 开发与应用(如 OpenClaw)

![图片](https://asset.ark-doc-resources.cn/images/agent-plan/img_v3_02175_9708a358-657b-4000-9ab9-86b1e45843ag.jpg)

## 快速开始

已购买套餐用户？参考[快速开始](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-get-started) 开启 AI 工具使用之旅。

## 套餐权益

> **说明**

> Small 、Medium 套餐仅供轻量化体验，不支持视频生成，建议选购 Large 和 Max 这两种支持视频生成套餐。

### 支持模型及 Harness

> **说明**

* > Agent Plan 针对指定模型提供限时优惠，当前进行中的活动覆盖 Auto 模式、minimax\-m4、glm\-5.4、deepseek\-v4.1\-flash、deepseek\-v4.1\-flash\-1214、deepseek\-v4.1\-flash\-economy、kimi\-k2.8\-preview、kimi\-k3.1\-pro。具体活动时间、活动状态与优惠规则请以 [Agent/Coding Plan 指定模型抵扣系数限时折扣活动](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-model-discount) 为准。

* > `minimax-m4`、`glm-5.4`、`glm-5.3`、`glm-5.3-flash`、`deepseek-v4.1-flash`、`deepseek-v4.1-flash-1214`、`deepseek-v4.1-flash-economy`、`deepseek-v4-flash`、`deepseek-v4-pro`、`kimi-k3.1-pro`、`kimi-k2.8-preview` 支持 1M 级上下文窗口用于包含大型代码库的长会话。在工具中开启 1M 级上下文的方案可参见 [Claude Code](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-claude-code#extended-context)、[OpenCode](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-opencode#method-2-manual)、[OpenClaw](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-openclaw#method-2-manual)。

不同套餐支持的模型及 Harness 不同，详细信息如下：

|分类 |领域 |模型名称 |长度限制(token) |输入模态 |Small |Medium |Large |Max |
|---|---|---|---|---|---|---|---|---|
|模型 |文本生成 |ark\-code\-latest<br><br>> 对应 Auto 模型 |以实际调用模型为准 |以实际调用模型为准 |◉ |◉ |◉ |◉ |
||文本生成（极速） |doubao\-seed\-2.0\-mini |上下文窗口：256K<br><br>最大输出：128K |文本<br><br>图片<br><br>视频<br><br>音频 |◉ |◉ |◉ |◉ |
||文本生成（标准） |doubao\-seed\-2.1\-lite |上下文窗口：1024K<br><br>最大输出：256K |文本<br><br>图片<br><br>视频<br><br>音频 |◉ |◉ |◉ |◉ |
||文本生成（标准） |deepseek\-v4\-flash |上下文窗口：1024K<br><br>最大输出：384K |文本 |◉ |◉ |◉ |◉ |
||文本生成（标准） |glm\-5.3\-flash |上下文窗口：1024K<br><br>最大输出：128K |文本<br><br>图片<br><br>视频 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |doubao\-seed\-2.1\-pro |上下文窗口：1024K<br><br>最大输出：256K |文本<br><br>图片<br><br>视频 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |doubao\-seed\-evolving |上下文窗口：1024K<br><br>最大输出：256K |文本<br><br>图片<br><br>视频 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |minimax\-m4 |上下文窗口：1049K<br><br>最大输出：256K |文本<br><br>图片 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |glm\-5.4 |上下文窗口：1024K<br><br>最大输出：128K |文本<br><br>图片<br><br>视频 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |glm\-5.3 |上下文窗口：1024K<br><br>最大输出：128K |文本 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |kimi\-k2.8\-preview |上下文窗口：1024K<br><br>最大输出：128k |文本<br><br>图片<br><br>视频 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |deepseek\-v4\-pro |上下文窗口：1024K<br><br>最大输出：384K |文本 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |kimi\-k3.1\-pro |上下文窗口：1024K<br><br>最大输出：1024K |文本<br><br>图片<br><br>视频 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |deepseek\-v4.1\-flash\-1214<br><br>> deepseek\-v4.1\-flash 已更新至1214版本。 |上下文窗口：1024K<br><br>最大输出：384K |文本<br><br>图片<br><br>视频 |◉ |◉ |◉ |◉ |
||文本生成（进阶） |deepseek\-v4.1\-flash\-economy |上下文窗口：1024K<br><br>最大输出：384K |文本<br><br>图片<br><br>视频 |◉ |◉ |◉ |◉ |
||向量化 |doubao\-embedding\-vision |上下文窗口：128K |文本<br><br>图片<br><br>视频 |◉ |◉ |◉ |◉ |
||图片生成 |doubao\-seedream\-5\-0\-pro |◯ |文本<br><br>图片 |◉ |◉ |◉ |◉ |
||图片生成 |doubao\-seedream\-5.0\-flash |◯ |文本<br><br>图片 |◉ |◉ |◉ |◉ |
||图片生成 |doubao\-seedream\-5.5 |◯ |文本<br><br>图片 |◉ |◉ |◉ |◉ |
||视频生成 |doubao\-seedance\-2.0 |◯ |文本<br><br>图片<br><br>视频 |◯ |◯ |◉ |◉ |
||视频生成 |doubao\-seedance\-2.0\-fast |◯ |文本<br><br>图片<br><br>视频 |◯ |◯ |◉ |◉ |
||视频生成 |doubao\-seedance\-2.0\-mini |◯ |文本<br><br>图片<br><br>视频 |◯ |◯ |◉ |◉ |
||视频生成 |doubao\-seedance\-2.5 |◯ |文本<br><br>图片<br><br>视频<br><br>音频 |◯ |◯ |◉ |◉ |
||视频生成 |doubao\-seedance\-2.5\-flash |◯ |文本<br><br>图片<br><br>视频<br><br>音频 |◯ |◯ |◉ |◉ |
||语音模型 |doubao\-seed\-tts\-2.0 |◯ |文本 |◉ |◉ |◉ |◉ |
||语音模型 |doubao\-seed\-asr\-2.0 |◯ |音频 |◉ |◉ |◉ |◉ |
|Harness |专业数据集 |◯ |◯ |◯ |◉ |◉ |◉ |◉ |
||豆包搜索 |◯ |◯ |◯ |◉ |◉ |◉ |◉ |
||Agent 记忆 |◯ |◯ |◯ |◉ |◉ |◉ |◉ |
||AI Native 应用开发底座 |◯ |◯ |◯ |◉ |◉ |◉ |◉ |
||Agent 进化 |◯ |◯ |◯ |◉ |◉ |◉ |◉ |
||Computer Use Agent |◯ |◯ |◯ |◯ |◉ |◉ |◉ |

### 用量说明

采用积分（AFP）抵扣模式，详细抵扣规则请参见 [套餐内 AFP 抵扣规则](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-afp-credits-billing-rules)。

> **说明**

* > 图片生成模型、视频生成模型、语音模型、Harness 没有5小时、周额度限制，仅受模型日额度、套餐月额度限制。

* > 日额度限制统一都是套餐月额度的一半。

|套餐 |Small |Medium |Large |Max |
|---|---|---|---|---|
|价格 |40 元/月 |200 元/月 |500 元/月 |1000 元/月 |
|月额度（AFP） |20,000 |100,000 |250,000 |500,000 |
|周额度（AFP） |7,000 |35,000 |87,500 |175,000 |
|5小时额度（AFP） |2,000 |10,000 |25,000 |50,000 |
|日额度（AFP）<br><br>> 仅部分模型、Harness 支持 |10,000 |50,000 |125,000 |250,000 |

您可以在 [Agent Plan 控制台](https://ark.volcengine.com/region:cn-beijing/openManagement?LLM=%7B%7D&advancedActiveKey=agentPlan) 查看模型调用明细、Harness用量明细信息。模型调用明细数据存在 0.5 \- 1天的延迟。超额后付费部分用量仅作预估，实际以账单为准。

### 有效期

套餐有效期以自然月为单位，自购买成功当日开始计算。1 个月套餐有效期示例：01.31日订购成功，02.28日 23:59 到期（非闰年）。

### 额度刷新规则

* **未开启超额后付费**：套餐额度在时间周期内耗尽后，需要等待下一个周期自动恢复额度，不会消耗其他资源包或账户余额。抵扣规则参见 [套餐内 AFP 抵扣规则](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-afp-credits-billing-rules)。

   * 5小时限额：根据首次请求发生时间，以 5 小时为周期定时刷新限额。

   * 周限额：每周一 00:00:00 重置周限额。

   * 日限额：每日 00:00:00 重置日限额（仅限视觉模型、语音模型、Harness）。

   * 月限额：每订阅月第 1 日 00:00:00 重置月限额。

* **开启超额后付费**：在套餐周期内额度未用尽时优先抵扣套餐额度；当套餐周期内额度用尽时，无需修改任何配置信息（如 Base URL、API Key、模型名称），系统将自动切换至超额后付费模式继续使用，并产生后付费账单。具体规则与操作参见 [超额后付费规则](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-over-quota-postpaid-rules) 和 [超额后付费管理](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-over-quota-postpaid-management)。

   > **说明**

   * > 文本生成模型、向量化模型：开启超额后付费后，当触达5小时限额、周限额或月限额时，将自动切换至超额后付费模式。套餐周期额度刷新后，会自动切换至套餐内抵扣。

   * > 语音模型、Harness：没有5小时限额与周限额；开启超额后付费后，仅在触达月限额时才会自动切换至超额后付费模式。

### TPM 限制

Agent Plan 套餐满足正常开发需求的 TPM，超高 TPM 建议使用后付费 API。推荐的使用项目数量如下：

* Small：建议同时进行单个项目的开发

* Medium：建议同时进行 1\-2 个项目的开发

* Large、Max：建议同时进行 2+ 个项目的开发

### 额度使用限制

* 同一订阅套餐可在所有支持的工具中使用，额度共享。

* 文本生成模型及向量化模型不可用于 API 调用，在非 AI 工具中使用 Agent Plan 权益对应的 Base URL 和 API Key 有可能被识别为滥用/违规，会导致订阅停用或账号封禁。

## 订阅规则

### 购买限制

单次下单套餐时长不能超过12个月，存量套餐时长 + 新购套餐时长不能超过24个月。

### 续费规则

* 自动续费：若您在下单时勾选自动续费，即连续包月，每次默认续费 1 个月，到期会自动扣除下一个月的套餐费用。

* 手动续费：若您在下单时没有勾选自动续费，可在 [开通管理](https://ark.volcengine.com/region:cn-beijing/openManagement?LLM=%7B%7D&advancedActiveKey=agentPlan) 进行续费操作。

### 升配规则

套餐有效期不变，补齐升配套餐的差价，即可升配，可在 [开通管理](https://ark.volcengine.com/region:cn-beijing/openManagement?LLM=%7B%7D&advancedActiveKey=agentPlan) 进行升配操作。**套餐仅支持升配，不支持降配**。

> **说明**

> 升配完成后，当月的 5 小时限额、周限额、月限额将按升配规则调整。当月套餐的已用额度不变，不会清零。

* **差价计算公式**

   `升配需补差价金额 = (升配套餐月价 - 原套餐月价) / 30 天 * 套餐剩余时长`

   > **说明**

   > 升配套餐月价以升配后套餐的应付金额为准，原套餐月价以升配前套餐的实付金额为准。

* **额度折算规则**

   * 月限额：`升配后当月可用额度 = 升配套餐月额度 * 当月剩余时长占比 + 原套餐月额度 * 当月已用时长占比`

   * 5小时限额与周限额：升配完成后，5小时限额、周限额均直接为升配套餐对应的限额。

### 退订规则

* 支持**非七天无理由退订**：会退订已购买的订单，退订说明及退款计算公式可详见 [非七天无理由退订说明](https://www.volcengine.com/docs/6269/81013?lang=zh#.5pSv5oyB6Z2e5LiD5aSp5peg55CG55Sx6YCA5qy-5Lqn5ZOB)。

* 支持**退订未生效续费订单**：退订通过点击续费购买且未生效的订单，不会退订当前生效中的订单。例如，首次购买的订单包含5个月时长，但不是续费订单，所以无法通过退订未生效续费订单的方式退订。

   **操作步骤**如下：

1. 进入火山引擎 [费用中心-退订管理](https://console.volcengine.com/finance/unsubscribe)。

2. 支持非七天无理由退订、退订未生效续费订单，具体如下：

   * **非七天无理由退订**：在**退订资源**页签，单击**非七天无理由退订**，在**产品**列过滤**火山方舟订阅套餐**，找到要退订的套餐，在操作列单击**退订**，根据界面提示完成套餐退订。

      ![图片](https://asset.ark-doc-resources.cn/images/CodingPlan/image-20260923-153708-728.png)

   * **退订未生效续费订单**：在**退订未生效续费周期**页签，找到商品名称为**火山方舟订阅套餐**的待生效的续费订单，在操作列单击**退订**，根据界面提示完成退订。

      ![图片](https://asset.ark-doc-resources.cn/images/CodingPlan/image-20260923-153450-972.png)

## 接入 AI 工具

使用 Agent Plan 套餐时遇到报错，可查看对应的报错场景并定位问题，具体可参考[错误码](https://ark.volcengine.com/region:cn-beijing/docs/error-codes)。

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

**OpenAI4S**

开源科学研究 Agent

## 常见问题

[常见问题](https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-faq)

## 使用协议

[火山引擎数据授权使用协议](https://ark.volcengine.com/region:cn-beijing/docs/volcengine-data-authorization-agreement)

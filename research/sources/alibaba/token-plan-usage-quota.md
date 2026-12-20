# 用量与额度

> Token Plan 的 Credits 计费规则、抵扣顺序、重置规则、额度用尽和用量异常排查。

<meta property="og:title" content="用量与额度" />

## 凭证与计费边界 <span id="tpuq-h-boundary" />

- **Token Plan 专属 API Key（`sk-sp-`）**：用于 Token Plan 套餐调用，抵扣套餐额度和用量包。

- **阿里云百炼通用 API Key（`sk-`）**：**仅用于抵扣个人版附赠的 Harness 权益额度**，**不能用于抵扣模型调用额度**。

- **免费额度、资源包、节省计划和账户余额**：属于阿里云百炼按量计费体系，**与 Token Plan 额度相互独立**。

## 抵扣顺序 <span id="tpuq-h-order" />

1. 优先抵扣当前订阅月的套餐额度；团队版为当前坐席的月度额度。
2. 套餐额度用尽后，个人版自动抵扣用量包额度；团队版从共享用量包抵扣，持有多个共享用量包时优先抵扣最近到期的包。
3. 可用额度用尽后，消耗 Credits 的调用会被阻断，不会自动转为按量计费。可等待下一个订阅月重置、升级套餐或坐席、购买用量包或共享用量包。

Harness 权益不参与上述抵扣顺序。详见[Harness 权益](/zh/model-studio/token-plan-harness-benefits)。

## 额度规则 <span id="tpuq-h-reset" />

### 重置与结转

- 额度按订阅月自动重置，每个订阅月开始时恢复为对应档位的满月额度。重置时间取决于订阅日期，不是每月 1 日。
- 订阅月内未用完的额度不结转至下一周期。

### 升级额度计算 <span id="tpuq-h-upgrade" />

升级套餐或坐席不重置当前订阅周期，已用 Credits 不清零。升级后当前订阅周期总额度按以下方式计算：

```plaintext
升级后当前订阅周期总额度 = 升级前实际有效额度 + 升级后当前周期新增额度

升级后当前周期新增额度 = 剩余秒数 ÷ 30 天总秒数 × (升级后月额度 − 升级前月额度)
（结果向上取整）

升级补差金额 = (新档位价格 − 旧档位价格) × 剩余秒数 ÷ 30 天总秒数
```

<Note>
  升级前实际有效额度指当前订阅周期已发放的总额度，不是剩余额度。
</Note>

#### 计算规则

- **剩余秒数**：从订单创建时间到当前订阅周期结束时间，不是支付时间。延迟支付不会减少发放的额度，但新额度在支付完成后才生效，支付越晚，高额度可用时间越短。
- **30 天折算**：30 天总秒数固定为 2,592,000 秒。31 天的订阅周期在刚开始时升级，折算比例可能超过 100%，新增额度和补差金额都略高于标准差额；28 天的订阅周期则略低。额度和收费始终按同一比例折算，不是误差，多出的额度不结转到下一订阅周期。
- **多次升级**：同一订阅周期内再次升级时，以上一次升级后的实际有效额度为基数，加上本次新增额度，逐次叠加。
- **包季或包年**：已过去的周期不补差；当前周期按剩余时间补差；未开始的未来周期按新档位满额发放。

<Note>
  实际补差金额以支付页面展示的价格明细为准。若订单使用了活动优惠，补差金额以当时实际成交的订单金额为基准折算。团队版按坐席升级，实际补差金额和可用额度以控制台展示为准。
</Note>

#### 示例：从 Lite 升级到 Essential

下面用一个例子说明每个数字的计算过程。账期为 11 月 11 日 00:00 至 12 月 11 日 00:00，当前套餐为 Lite（月额度 20,000 Credits），11 月 21 日 09:00 升级到 Essential（月额度 45,000 Credits）。

1. **剩余秒数**：从 11 月 21 日 09:00 到 12 月 11 日 00:00，共 19 天 15 小时。19 天 15 小时 = (19 × 24 + 15) × 3,600 = 1,695,600 秒。
2. **占 30 天的比例**：30 天 = 30 × 24 × 3,600 = 2,592,000 秒。1,695,600 ÷ 2,592,000 = 65.4167%，约 65.42%。
3. **额度差**：45,000 − 20,000 = 25,000 Credits。
4. **新增额度**：65.4167% × 25,000 ≈ 16,354.17 Credits，向上取整为 16,355 Credits。
5. **升级后当前订阅周期总额度**：20,000 + 16,355 = 36,355 Credits。
6. **已用百分比**：已用 4,200 Credits 时，升级前为 4,200 ÷ 20,000 = 21.0%；升级后为 4,200 ÷ 36,355 ≈ 11.55%，控制台显示为 11.6%。
7. **下一订阅周期**：按 Essential 标准月额度 45,000 Credits 发放，已用 Credits 从 0 重新统计。

升级后 Harness 权益的剩余额度计算详见[Harness 权益·升级后权益计算](/zh/model-studio/token-plan-harness-benefits#tphb-h-upgrade)。

### 续费与加购

- 续费仅延长订阅有效期，不增加当前订阅周期的额度。
- 加购坐席的费用和 Credits 按剩余时长折算，与现有订阅统一到期。

## 查看额度与用量 <span id="tpuq-h-view" />

个人版在[个人版用量详情](https://bailian.console.aliyun.com/cn-beijing/subscription/token-plan/personal/usage-detail)查看，团队管理员在[团队用量分析](https://bailian.console.aliyun.com/cn-beijing/subscription/uac-admin/organization/usage)按坐席查看。控制台展示以下信息：

- **总额度**：以 Credits 绝对值展示当前订阅周期的有效总额度。新购时按套餐或坐席在当期的发放额度展示；升级后为升级前实际有效额度加上按剩余时间折算的新增额度。升级后的总额度不是新档位的满额。
- **已用 Credits**：按实际消耗展示绝对值，同时展示已用百分比。已用百分比 = 已用 Credits ÷ 当前订阅周期总额度。
- **升级不清零**：已用 Credits 持续累计，不清零。升级后总额度增加，已用百分比会相应下降。

升级后百分比的变化见[升级额度计算](#tpuq-h-upgrade)中的示例。

团队版按坐席独立展示总额度和已用 Credits，不跨坐席合并。

## Credits 消耗规则 <span id="tpuq-h-example" />

Credits 是 Token Plan 的统一计量单位，不等于 Token。

个人版和团队版采用相同的 Credits 计费逻辑。不同模型的单价不同，单次请求的 Credits 由输入 Token、缓存 Token 和输出 Token 共同决定。以团队版 `qwen3.6-plus` 为例：

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "30%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>Token 类型</th>
      <th style={{ verticalAlign: "top" }}>数量</th>
      <th style={{ verticalAlign: "top" }}>消耗 Credits</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>输入 Token</td>
      <td style={{ verticalAlign: "top" }}>8,349</td>
      <td style={{ verticalAlign: "top" }}>1.67</td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>缓存 Token</td>
      <td style={{ verticalAlign: "top" }}>40,794</td>
      <td style={{ verticalAlign: "top" }}>0.82</td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>输出 Token</td>
      <td style={{ verticalAlign: "top" }}>573</td>
      <td style={{ verticalAlign: "top" }}>0.69</td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>合计</td>
      <td style={{ verticalAlign: "top" }}>—</td>
      <td style={{ verticalAlign: "top" }}>约 3.18 Credits</td>
    </tr>
  </tbody>
</table>

影响单次消耗的主要因素：

- 模型单价：高价模型在相同 Token 数下消耗更多 Credits。
- 上下文长度：历史消息越长，输入 Token 越多。
- 思考模式：开启思考会增加输出 Token。
- 工具调用：通过模型接口触发的内置工具、MCP 工具和子任务会增加模型调用次数，消耗 Credits；通过 `sk-` 直接调用的 Harness 权益工具不消耗 Credits。
- 缓存命中：缓存命中的 Token 单价通常低于正常输入 Token。

<Note>
  单次实际消耗以控制台**用量分析**为准；需要预估时，建议先用较短任务试跑，再查看用量分析中的消耗明细。
</Note>

## 降低 Credits 消耗 <span id="tpuq-h-save" />

Credits 消耗主要受上下文长度、模型单价、思考模式、工具调用和任务类型影响。

### 对话与上下文

- 压缩历史消息或新开对话，避免长上下文累积。
- 简单任务关闭思考模式，减少输出 Token。

### 模型与工具

- 非复杂任务改用轻量模型，例如用 `qwen3.8-flash` 替代 `qwen3.8-max`。
- 减少不必要的工具调用、MCP 调用和多 Agent 并行。
- 重复内容利用缓存，缓存命中的 Token 单价低于正常输入 Token。

### 视频等多模态 <span id="tpuq-h-multimodal" />

视频生成等多模态模型的单次消耗高于文本对话，且随时长、分辨率上升。异步任务在完成后统一结算，集中提交可能快速触顶；首次使用建议先用较短时长、较低分辨率试跑。

### 时段折扣

个人版和团队版对部分模型提供夜间折扣和空闲时段折扣：qwen3.8-max、qwen3.8-flash 的夜间折扣时段为每晚 22:00 - 次日 08:00；deepseek 模型的空闲时段折扣中，高峰时段为 UTC+8 周一至周五 9:00–12:00、14:00–18:00，其余时段为空闲时段，周末（含调休补班的周末）及中国法定节假日全天为空闲时段。具体模型、折扣和活动有效期见[个人版支持的模型](/zh/model-studio/token-plan-personal-overview#tppo-h-models)和[团队版支持的模型](/zh/model-studio/token-plan-team-overview#tpto-h-models)。

### 用量监控

查看总额度、已用 Credits 及百分比，见[查看额度与用量](#tpuq-h-view)。模型和成员消耗明细同样在个人版用量详情和团队用量分析中查看。

## 额度用尽与恢复 <span id="tpuq-h-exhausted" />

套餐额度和用量包（含团队版共享用量包）都用尽后，消耗 Credits 的模型调用会被阻断，不会自动按量计费。恢复方式：

- **等待重置**：下一个订阅月开始后，套餐额度自动恢复。
- **升级套餐或坐席**：按剩余时间折算新增额度，详见[升级额度计算](#tpuq-h-upgrade)。
- **购买用量包或共享用量包**：个人版用量包见[个人版·套餐档位与定价](/zh/model-studio/token-plan-personal-overview#tppo-h-pricing)，团队版共享用量包见[团队版·共享用量包](/zh/model-studio/token-plan-team-overview#tpt01-h-shared)。

## 用量异常排查 <span id="tpuq-h-troubleshooting" />

额度用尽、限流、并发限制和鉴权错误的区别，见[接入报错与限流](/zh/model-studio/token-plan-faq#tpt-h-scenarios)。

如果消耗比预期快，检查上下文长度、思考模式、模型单价、工具调用和异步任务结算，详见[一次调用消耗多少 Credits](#tpuq-h-example)和[如何降低 Credits 消耗](#tpuq-h-save)。

### 第三方工具统计不一致

第三方工具（如 Claude Code）显示的 Token 用量可能低于百炼控制台，常见原因：

- **统计口径不同**：第三方工具只显示模型输入输出 Token，控制台统计包含完整消耗项。
- **隐藏消耗**：系统提示词、工具定义（Schema）、项目约定、多轮对话历史、工具调用参数与返回结果、模型推理内容等都会计入 Credits，但不在工具中显示。
- **模型单价不同**：相同 Token 数下，高价模型的 Credits 消耗更高。

### 按量扣费

常见原因：

- **生效前调用**：开通 Token Plan 之前发生的调用属于独立计费，无法被套餐抵扣。
- **配置错误**：未使用 Token Plan 专属 API Key（`sk-sp-` 开头）和 Base URL，例如误用百炼通用地址 `dashscope.aliyuncs.com` 或 Coding Plan 的 Key。

已产生的按量费用无法通过 Credits 事后抵扣或退款。请立即检查 API Key 和 Base URL，确保后续调用正常抵扣。

### 用量为 0

- 尚未产生实际消耗。
- 使用了非 Token Plan 专属 API Key。

如果用量为 0 但仍有调用，检查是否在工具中误用了阿里云百炼通用 API Key 并产生按量计费。
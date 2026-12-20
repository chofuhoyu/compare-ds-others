# deepseek-v4.1-flash

> DeepSeek-V4.1-Flash 是 DeepSeek 全新架构系列中的轻量旗舰模型，以 552B 总参数 MoE 实现越级智能，在多项基准上超越包括 DeepSeek-V4-Pro 在内的主流旗舰模型。采用 Causal Encoder-Decoder 非对称架构，输入激活仅 8B、输出激活 16B，并具备原生多模态视觉理解能力。KV Cache 压缩至上一代 HBM 的 1/4、SSD 的 1/8，显著降低长上下文与 Agent 任务成本。支持 1M 上下文与 384K 最大输出，兼顾高吞吐、低延迟与极致性价比。

<meta property="og:title" content="deepseek-v4.1-flash" />

## 推理服务供应商

`deepseek-v4.1-flash`模型的推理服务供应商为阿里云百炼。

## 模型能力

<Tabs>
  <Tab title="华北2（北京）">
    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /></colgroup><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>仅隐式缓存</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="新加坡">
    部署范围：国际

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /></colgroup><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>仅隐式缓存</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="德国（法兰克福）">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /></colgroup><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>仅隐式缓存</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="美国（弗吉尼亚）">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /></colgroup><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>仅隐式缓存</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="日本（东京）">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /></colgroup><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>仅隐式缓存</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="中国香港">
    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /></colgroup><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>仅隐式缓存</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>
</Tabs>

## 图片输入 <span id="deepseek-image-input" />

`deepseek-v4.1-flash` 和 `deepseek-v4.1-flash-1017` 支持通过 OpenAI 兼容接口和 DashScope 原生接口传入图片。`detail` 支持 `auto`、`low`、`high` 和 `original`，其中 `original` 与 `high` 使用相同的图像处理策略，与 DeepSeek 官方兼容，迁移时无需修改该参数。省略 `detail` 或使用 `auto`、`low`、`high` 的既有行为保持不变。

参数位置和请求示例请参见[DeepSeek V4.1 图片处理精度](/zh/model-studio/vision#deepseek-image-detail)。

## 上下文限制

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>最大输入长度</p></td><td style={{ verticalAlign: "top" }}><p>1000000</p></td><td style={{ verticalAlign: "top" }}><p>最大输出长度</p></td><td style={{ verticalAlign: "top" }}><p>393216</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>上下文长度</p></td><td style={{ verticalAlign: "top" }}><p>1000000</p></td><td style={{ verticalAlign: "top" }}><p>最大输入长度（思考模式下）</p></td><td style={{ verticalAlign: "top" }}><p>1000000</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>最大输出长度（思考模式下）</p></td><td style={{ verticalAlign: "top" }}><p>393216</p></td><td style={{ verticalAlign: "top" }}><p>最大思维链长度</p></td><td style={{ verticalAlign: "top" }}><p>393216</p></td></tr></tbody></table>

## 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[百炼控制台](https://bailian.console.aliyun.com/cn-beijing/model/market)查看活动优惠。

忙时为 UTC+8 周一至周五 9:00–12:00、14:00–18:00，其余时段为闲时。周末（含调休补班的周末）及中国法定节假日全天为闲时。

<Tabs>
  <Tab title="华北2（北京）">
    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "33.33%" }} /><col style={{ width: "33.33%" }} /><col style={{ width: "33.34%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>1</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>2</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>4</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>8</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，闲时）</p></td><td style={{ verticalAlign: "top" }}><p>0.02</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，忙时）</p></td><td style={{ verticalAlign: "top" }}><p>0.04</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>
  </Tab>

  <Tab title="新加坡">
    部署范围：国际

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "33.33%" }} /><col style={{ width: "33.33%" }} /><col style={{ width: "33.34%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>1.094</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>2.188</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>4.375</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>8.75</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，闲时）</p></td><td style={{ verticalAlign: "top" }}><p>0.022</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，忙时）</p></td><td style={{ verticalAlign: "top" }}><p>0.044</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>
  </Tab>

  <Tab title="德国（法兰克福）">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "33.33%" }} /><col style={{ width: "33.33%" }} /><col style={{ width: "33.34%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>1</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>2</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>4</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>8</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，闲时）</p></td><td style={{ verticalAlign: "top" }}><p>0.02</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，忙时）</p></td><td style={{ verticalAlign: "top" }}><p>0.04</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>
  </Tab>

  <Tab title="美国（弗吉尼亚）">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "33.33%" }} /><col style={{ width: "33.33%" }} /><col style={{ width: "33.34%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>1</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>2</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>4</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>8</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，闲时）</p></td><td style={{ verticalAlign: "top" }}><p>0.02</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，忙时）</p></td><td style={{ verticalAlign: "top" }}><p>0.04</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>
  </Tab>

  <Tab title="日本（东京）">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "33.33%" }} /><col style={{ width: "33.33%" }} /><col style={{ width: "33.34%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>1</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>2</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>4</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>8</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，闲时）</p></td><td style={{ verticalAlign: "top" }}><p>0.02</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，忙时）</p></td><td style={{ verticalAlign: "top" }}><p>0.04</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>
  </Tab>

  <Tab title="中国香港">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "33.33%" }} /><col style={{ width: "33.33%" }} /><col style={{ width: "33.34%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>1</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>2</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>4</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>8</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，闲时）</p></td><td style={{ verticalAlign: "top" }}><p>0.02</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，忙时）</p></td><td style={{ verticalAlign: "top" }}><p>0.04</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>
  </Tab>
</Tabs>

## 限流

<Tabs>
  <Tab title="华北2（北京）">
    本地域采用动态限流机制，TPM 限流值按百炼平台月消费额度分档，RPM 限额较高、正常使用不会触发限流。各档位数值请参见[动态限流](/zh/model-studio/rate-limit)。
  </Tab>

  <Tab title="新加坡">
    部署范围：国际

    本地域采用动态限流机制，TPM 限流值按百炼平台月消费额度分档，RPM 限额较高、正常使用不会触发限流。各档位数值请参见[动态限流](/zh/model-studio/rate-limit)。
  </Tab>

  <Tab title="德国（法兰克福）">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "50.0%" }} /><col style={{ width: "50.0%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>15000</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>1,200,000</p></td></tr></tbody></table>
  </Tab>

  <Tab title="美国（弗吉尼亚）">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "50.0%" }} /><col style={{ width: "50.0%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>15000</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>1,200,000</p></td></tr></tbody></table>
  </Tab>

  <Tab title="日本（东京）">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "50.0%" }} /><col style={{ width: "50.0%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>15000</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>1,200,000</p></td></tr></tbody></table>
  </Tab>

  <Tab title="中国香港">
    部署范围：全球

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "50.0%" }} /><col style={{ width: "50.0%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>15000</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>1,200,000</p></td></tr></tbody></table>
  </Tab>
</Tabs>

## 快照版本 <span id="deepseek-snapshot-versions" />

不带日期后缀的 `deepseek-v4.1-flash` 当前对应的快照模型为 `deepseek-v4.1-flash-1017`，预计将于 2026 年 12 月 22 日切换为 `deepseek-v4.1-flash-1214`。

### `deepseek-v4.1-flash-1017` <span id="deepseek-v41-flash-1017" />

DeepSeek-V4.1-Flash-1017 是 V4.1-Flash 的最新迭代版本，通过基于自反馈的强化学习（RL）训练，在 Terminal-Bench 4.0、DeepSWE v1.1、ProgramBench 等多项基准上较上版显著提升，同时缩短任务运行时间与输出长度，在多个 Harness 下达到新的性能–费用帕累托最优。模型从零构建完整项目的能力进一步增强，可支持游戏开发、3D 建模等“许愿式”编程任务，延续上一版的 552B 总参数 MoE、原生多模态视觉理解、1M 上下文与 384K 最大输出。

#### 推理服务供应商

`deepseek-v4.1-flash-1017` 模型的推理服务供应商为阿里云百炼。

#### 模型能力

<Tabs>
  <Tab title="华北2（北京）">
    以下能力适用于华北2（北京）、新加坡、德国（法兰克福）、美国（弗吉尼亚）、日本（东京）和中国香港六个地域。

| 能力项              | 支持情况       |
| ---------------- | ---------- |
| 输入模态             | Text、Image |
| 输出模态             | Text       |
| 思考模式             | 支持         |
| Chat Completions | 支持         |
| Responses API    | 支持         |
| Anthropic API    | 支持         |
| Function Calling | 支持         |
| 结构化输出            | 支持         |
| 联网搜索             | 支持         |
| 前缀续写             | 不支持        |
| cache缓存          | 支持隐式缓存     |
| 批量推理             | 不支持        |

    - Responses API 支持 `web_search`、`web_extractor` 和 `code_interpreter` 工具。
    - Anthropic API 支持 `web_search` 和 `web_fetch` 工具。
    - OpenAI Chat Completions 的 `tool_choice` 支持 `auto`、`none`、`required` 和指定函数。
  </Tab>

  <Tab title="新加坡">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="中国香港">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="日本（东京）">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="德国（法兰克福）">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="美国（弗吉尼亚）">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>不支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>
</Tabs>

#### 上下文限制

以下长度的单位均为 tokens。

| 参数            | 值       |
| ------------- | ------- |
| 最大输入长度        | 1000000 |
| 最大输出长度        | 393216  |
| 上下文长度         | 1000000 |
| 最大输入长度（思考模式下） | 1000000 |
| 最大输出长度（思考模式下） | 393216  |
| 最大思维链长度       | 393216  |

#### 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[百炼控制台](https://bailian.console.aliyun.com/cn-beijing/model/market)查看活动优惠。

忙时为 UTC+8 周一至周五 9:00–12:00、14:00–18:00，其余时段为闲时。周末（含调休补班的周末）及中国法定节假日全天为闲时。

<Tabs>
  <Tab title="华北2（北京）">
| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>

  <Tab title="新加坡">
    部署范围：国际 / 全球

    **国际部署范围**

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1.094 | 每百万tokens |
| 输入（忙时）      | 2.188 | 每百万tokens |
| 输出（闲时）      | 4.375 | 每百万tokens |
| 输出（忙时）      | 8.75  | 每百万tokens |
| 输入（缓存命中，闲时） | 0.022 | 每百万tokens |
| 输入（缓存命中，忙时） | 0.044 | 每百万tokens |

    **全球部署范围**

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>

  <Tab title="德国（法兰克福）">
    部署范围：全球

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>

  <Tab title="美国（弗吉尼亚）">
    部署范围：全球

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>

  <Tab title="日本（东京）">
    部署范围：全球

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>

  <Tab title="中国香港">
    部署范围：全球

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>
</Tabs>

#### 限流

<Tabs>
  <Tab title="华北2（北京）">
    本地域采用动态限流机制，TPM 限流值按百炼平台月消费额度分档，RPM 限额较高、正常使用不会触发限流。各档位数值请参见[动态限流](/zh/model-studio/rate-limit)。
  </Tab>

  <Tab title="新加坡">
    部署范围：国际 / 全球

    **国际部署范围**

    本地域采用动态限流机制，TPM 限流值按百炼平台月消费额度分档，RPM 限额较高、正常使用不会触发限流。各档位数值请参见[动态限流](/zh/model-studio/rate-limit)。

    **全球部署范围**

    本地域采用动态限流机制，TPM 限流值按百炼平台月消费额度分档，RPM 限额较高、正常使用不会触发限流。各档位数值请参见[动态限流](/zh/model-studio/rate-limit)。
  </Tab>

  <Tab title="德国（法兰克福）">
    部署范围：全球

| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |
  </Tab>

  <Tab title="美国（弗吉尼亚）">
    部署范围：全球

| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |
  </Tab>

  <Tab title="日本（东京）">
    部署范围：全球

| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |
  </Tab>

  <Tab title="中国香港">
    部署范围：全球

| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |
  </Tab>
</Tabs>

#### 调用方式

调用快照版本时，将 `model` 参数设置为 `deepseek-v4.1-flash-1017`。支持以下三种调用方式：

- [Chat Completions](./deepseek-api)
- [Responses API](./qwen-api-via-openai-responses)
- [Anthropic API](./anthropic-api-messages)

### `deepseek-v4.1-flash-1214` <span id="deepseek-v41-flash-1214" />

DeepSeek-V4.1-Flash-1214 是 V4.1-Flash 系列的最新迭代版本，重点增强了智能体执行长程复杂任务的能力。相比上一版本，在总输出长度相近的情况下，通过并行工具调用显著减少等待时间，缩短端到端任务耗时。模型的自动电脑操作（Computer Use）能力进一步提升，借助智能体框架可自主完成多步电脑操作，同时增强了从零构建完整项目、3D 建模及视频动态场景重建等能力。支持原生多模态视觉理解、1M 上下文与 384K 最大输出。

#### 推理服务供应商

`deepseek-v4.1-flash-1214` 模型的推理服务供应商为阿里云百炼。

#### 模型能力

<Tabs>
  <Tab title="华北2（北京）">
    以下能力适用于华北2（北京）、新加坡、德国（法兰克福）、美国（弗吉尼亚）、日本（东京）和中国香港六个地域。

| 能力项              | 支持情况       |
| ---------------- | ---------- |
| 输入模态             | Text、Image |
| 输出模态             | Text       |
| 思考模式             | 支持         |
| Chat Completions | 支持         |
| Responses API    | 支持         |
| Anthropic API    | 支持         |
| Function Calling | 支持         |
| 结构化输出            | 支持         |
| 联网搜索             | 支持         |
| 前缀续写             | 支持         |
| cache缓存          | 支持隐式缓存     |
| 批量推理             | 不支持        |

    - Responses API 支持 `web_search`、`web_extractor` 和 `code_interpreter` 工具。
    - Anthropic API 支持 `web_search` 和 `web_fetch` 工具。
    - OpenAI Chat Completions 的 `tool_choice` 支持 `auto`、`none`、`required` 和指定函数。
  </Tab>

  <Tab title="新加坡">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="中国香港">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="日本（东京）">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="德国（法兰克福）">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>

  <Tab title="美国（弗吉尼亚）">
    <table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>Function Calling</p></td><td><p>支持</p></td><td><p>结构化输出</p></td><td><p>支持</p></td></tr><tr><td><p>联网搜索</p></td><td><p>支持</p></td><td><p>前缀续写</p></td><td><p>支持</p></td></tr><tr><td><p>cache缓存</p></td><td><p>支持</p></td><td><p>批量推理</p></td><td><p>不支持</p></td></tr></tbody></table>
  </Tab>
</Tabs>

#### 上下文限制

以下长度的单位均为 tokens。

| 参数            | 值       |
| ------------- | ------- |
| 最大输入长度        | 1000000 |
| 最大输出长度        | 393216  |
| 上下文长度         | 1000000 |
| 最大输入长度（思考模式下） | 1000000 |
| 最大输出长度（思考模式下） | 393216  |
| 最大思维链长度       | 393216  |

#### 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[百炼控制台](https://bailian.console.aliyun.com/cn-beijing/model/market)查看活动优惠。

忙时为 UTC+8 周一至周五 9:00–12:00、14:00–18:00，其余时段为闲时。周末（含调休补班的周末）及中国法定节假日全天为闲时。

<Tabs>
  <Tab title="华北2（北京）">
| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>

  <Tab title="新加坡">
    部署范围：国际

    **国际部署范围**

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1.094 | 每百万tokens |
| 输入（忙时）      | 2.188 | 每百万tokens |
| 输出（闲时）      | 4.375 | 每百万tokens |
| 输出（忙时）      | 8.75  | 每百万tokens |
| 输入（缓存命中，闲时） | 0.022 | 每百万tokens |
| 输入（缓存命中，忙时） | 0.044 | 每百万tokens |
  </Tab>

  <Tab title="德国（法兰克福）">
    部署范围：全球

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>

  <Tab title="美国（弗吉尼亚）">
    部署范围：全球

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>

  <Tab title="日本（东京）">
    部署范围：全球

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>

  <Tab title="中国香港">
    部署范围：全球

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |
  </Tab>
</Tabs>

#### 限流

<Tabs>
  <Tab title="华北2（北京）">
| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |
  </Tab>

  <Tab title="新加坡">
    部署范围：国际

    **国际部署范围**

    本地域采用动态限流机制，TPM 限流值按百炼平台月消费额度分档，RPM 限额较高、正常使用不会触发限流。各档位数值请参见[动态限流](/zh/model-studio/rate-limit)。
  </Tab>

  <Tab title="德国（法兰克福）">
    部署范围：全球

| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |
  </Tab>

  <Tab title="美国（弗吉尼亚）">
    部署范围：全球

| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |
  </Tab>

  <Tab title="日本（东京）">
    部署范围：全球

| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |
  </Tab>

  <Tab title="中国香港">
    部署范围：全球

| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |
  </Tab>
</Tabs>

#### 调用方式

调用快照版本时，将 `model` 参数设置为 `deepseek-v4.1-flash-1214`。支持以下三种调用方式：

- [Chat Completions](./deepseek-api)
- [Responses API](./qwen-api-via-openai-responses)
- [Anthropic API](./anthropic-api-messages)
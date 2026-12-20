#!/usr/bin/env python3
"""Generate the self-contained interactive comparison page."""

from __future__ import annotations

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import calc_model as cm  # noqa: E402


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "compare.html"


def rate_vector(provider: str, model: str, current: bool, peak: bool) -> list[float]:
    """Quota units per 1M total tokens for a pure category (input/cache/output)."""
    return [
        cm.units_per_million(provider, model, [1, 0, 0], peak_share=1.0 if peak else 0.0,
                             current=current),
        cm.units_per_million(provider, model, [0, 1, 0], peak_share=1.0 if peak else 0.0,
                             current=current),
        cm.units_per_million(provider, model, [0, 0, 1], peak_share=1.0 if peak else 0.0,
                             current=current),
    ]


providers = {}
for pid, info in cm.PROVIDERS.items():
    model_info = {}
    for model in ("flash", "pro"):
        if model not in info["version"]:
            continue
        model_info[model] = {
            "version": info["version"][model],
            "current": {
                "off": rate_vector(pid, model, True, False),
                "peak": rate_vector(pid, model, True, True),
            },
            "conservative": {
                "off": rate_vector(pid, model, False, False),
                "peak": rate_vector(pid, model, False, True),
            },
        }
    providers[pid] = {
        "name": info["name"],
        "confidence": info["confidence"],
        "models": model_info,
    }


tiers = []
for t in cm.TIERS:
    item = {
        "id": t["id"], "provider": t["provider"], "product": t["product"], "tier": t["tier"],
        "price": t["price"], "quota": t["quota"], "unit": t["unit"],
    }
    if "promo_price" in t:
        item.update({"promoPrice": t["promo_price"], "promoQuota": t.get("promo_quota", t["quota"]),
                     "promoNote": t.get("promo_note", "")})
    tiers.append(item)

data = {
    "asOf": cm.AS_OF,
    "models": {
        k: {
            "name": v["name"],
            "apiName": v["api_name"],
            "officialOff": list(v["official_off"]),
        }
        for k, v in cm.MODELS.items()
    },
    "providers": providers,
    "tiers": tiers,
    "peakShareUniformPct": round(cm.PEAK_SHARE_WEEK * 100, 2),
    "workloads": {k: list(v) for k, v in cm.WORKLOADS.items()},
    "providerOrder": ["ali", "volc", "tencent", "baidu", "huawei"],
}


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;"))


def baseline_table(model: str) -> str:
    """Static table: low tier, current activity, no new-user fee, fully used."""
    rows = cm.compute_rows(model, cm.WORKLOADS["agent80"])
    official = cm.official_cost(model, cm.WORKLOADS["agent80"])
    wanted = [("ali", "Lite"), ("volc", "Small"), ("tencent", "Lite"),
              ("baidu", "Lite"), ("huawei", "Lite")]
    out = []
    for pid, tname in wanted:
        hit = next((x for x in rows if x["provider"] == pid and x["tier"] == tname
                    and x["scenario"] == "current_no_new"), None)
        if not hit:
            continue
        marker = "*" if pid in ("ali", "baidu") else ""
        name = {"ali": "阿里百炼 Token Plan", "volc": "火山方舟 Agent Plan",
                "tencent": "腾讯云 Token Plan", "baidu": "百度千帆 Token Plan",
                "huawei": "华为云 MaaS Token Plan"}[pid] + marker
        out.append(
            "<tr><td>" + esc(name) + "</td><td>" + esc(tname) + "</td>"
            "<td class=num>¥" + f"{hit['price']:g}" + "</td>"
            "<td class=num>" + f"{hit['cost_per_m']:.3f}" + "</td>"
            "<td class=num>" + f"{hit['ratio_to_official_pct']:.1f}%" + "</td>"
            "<td class=num>" + f"{hit['breakeven_utilization_pct']:.1f}%" + "</td></tr>"
        )
    return (
        '<div class="table-wrap">'
        '<table class="small-table"><thead><tr>'
        '<th>提供方</th><th>入门档</th><th>月费</th>'
        '<th>用满 ¥/M</th><th>是官方成本</th><th>回本需用满</th>'
        '</tr></thead><tbody>' + "".join(out) + "</tbody></table>"
        '</div>'
    )


static_flash = baseline_table("flash")
static_pro = baseline_table("pro")


HTML = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DeepSeek 官方 API vs 第三方 Token Plan · 2026-12-21</title>
<style>
:root{
  --navy:#132d43; --navy2:#1c405b; --ink:#1e2a35; --muted:#5a6876;
  --bg:#f3f6f8; --card:#fff; --line:#d7e0e6; --teal:#0f6b68; --teal2:#0c8983;
  --amber:#b56b18; --green:#1b7145; --red:#a4382c; --soft-teal:#e8f4f2; --soft-amber:#fff4e5;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  line-height:1.65;font-size:15px;}
header{background:linear-gradient(120deg,#102b40 0%,#174255 60%,#0f5f5d 100%);color:white;padding:42px 0 34px}
.wrap{max-width:1260px;margin:0 auto;padding:0 26px}
.kicker{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#9bd5cf;margin-bottom:8px}
h1{font-size:clamp(28px,4vw,48px);line-height:1.18;margin:0 0 16px;letter-spacing:-.02em}
h1 span{color:#8dd3cb;font-weight:400}
.lede{max-width:760px;color:#d4e4ea;font-size:16px;margin:0 0 18px}
.toplinks a{color:#a9e0d8;text-decoration:none;border-bottom:1px dotted #7bc4bc;margin-right:18px;font-size:13px}
.toplinks a:hover{color:white}
main{padding:28px 0 60px}
section{margin-bottom:26px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 1px 2px rgba(15,35,50,.035)}
.notice{border-left:4px solid var(--amber);background:var(--soft-amber);border-radius:4px 8px 8px 4px;padding:14px 18px;color:#644616;font-size:14px}
.notice strong{color:#50340c}
.section-head{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:30px 0 12px}
.section-head h2{font-size:22px;margin:0}
.section-head .hint{color:var(--muted);font-size:13px}
h2{font-size:22px;margin:30px 0 12px}
h3{font-size:17px;margin:0 0 10px}
.controls{display:grid;grid-template-columns:repeat(4,minmax(150px,1fr));gap:14px 18px;padding:20px 22px}
.field{display:flex;flex-direction:column;gap:5px;min-width:0}
.field label{font-size:12px;color:var(--muted);font-weight:600}
.field input,.field select{width:100%;border:1px solid #bfcdd6;border-radius:6px;padding:8px 10px;font:inherit;font-size:14px;background:white;color:var(--ink)}
.field input:focus,.field select:focus{outline:2px solid #8ad1c9;outline-offset:1px;border-color:var(--teal)}
.field .sub{font-size:11px;color:#7e8b97;line-height:1.35}
.presets{display:flex;gap:8px;flex-wrap:wrap;grid-column:1/-1;align-items:center;padding-top:2px}
.presets span{font-size:12px;color:var(--muted);margin-right:4px}
button{font:inherit;border:1px solid #a9c4cb;background:#f8fcfc;border-radius:999px;padding:5px 12px;color:#184c54;cursor:pointer;font-size:12px}
button:hover{background:#e9f6f4;border-color:#65afa7}
button[aria-pressed=true]{background:var(--teal);color:white;border-color:var(--teal)}
.switch{display:flex;align-items:center;gap:7px;font-size:12px;color:var(--muted);padding-top:5px}
.switch input{width:auto}
.result-top{display:grid;grid-template-columns:1.35fr .9fr .9fr;gap:14px;margin-top:14px}
.stat{padding:18px 20px;border-radius:10px;background:white;border:1px solid var(--line)}
.stat .label{font-size:12px;color:var(--muted);margin-bottom:3px}
.stat .big{font-size:25px;font-weight:750;letter-spacing:-.02em;line-height:1.25}
.stat .sub{font-size:12px;color:var(--muted);margin-top:4px}
.stat.official{border-top:3px solid #6d8798}
.stat.best{border-top:3px solid var(--teal);background:linear-gradient(180deg,#f1fbf9,#fff)}
.stat.saving{border-top:3px solid var(--amber);background:linear-gradient(180deg,#fffaf2,#fff)}
.best-name{font-size:16px;font-weight:650;line-height:1.4}
.pill{display:inline-block;border-radius:999px;padding:1px 8px;font-size:11px;line-height:1.7;font-weight:650;white-space:nowrap}
.pill.est{background:var(--soft-amber);color:var(--amber)}
.pill.ok{background:#e6f5ec;color:var(--green)}
.pill.bad{background:#fbecea;color:var(--red)}
.pill.neutral{background:#edf2f5;color:#536574}
.table-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:white}
table{border-collapse:collapse;width:100%;min-width:920px}
th,td{padding:10px 12px;border-bottom:1px solid #e2e9ed;text-align:left;vertical-align:middle}
th{font-size:12px;color:#365467;background:#eef4f6;font-weight:700;white-space:nowrap}
tr:last-child td{border-bottom:none}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
td .small{font-size:11px;color:var(--muted)}
.usagebar{height:5px;border-radius:4px;background:#e5edf0;margin-top:4px;overflow:hidden}
.usagebar i{display:block;height:100%;background:var(--teal)}
.warnrow td{background:#fffaf2}
.money{font-weight:650;font-variant-numeric:tabular-nums}
.save{color:var(--green);font-weight:650}
.more{color:var(--red);font-weight:650}
.details-box{margin-top:12px}
details{border:1px solid var(--line);border-radius:9px;background:var(--card);padding:11px 15px}
summary{cursor:pointer;font-size:13px;color:#2e5366;font-weight:600}
details .inside{padding-top:10px}
.two-col{display:grid;grid-template-columns:1fr;gap:18px;align-items:start}
.method{padding:18px 22px;font-size:14px}
.method p{margin:0 0 9px}
.method code,.formula code{background:#eef4f6;border-radius:4px;padding:1px 5px;font-size:13px}
.formula{background:#f1f8f7;border-left:3px solid var(--teal);padding:10px 14px;margin:10px 0;border-radius:0 6px 6px 0}
.srcs li{margin:7px 0;font-size:13px;color:#405565}
.srcs a{color:var(--teal)}
.small-table{min-width:680px}
.foot{color:var(--muted);font-size:12px;padding:25px 0 0;border-top:1px solid #d1dce2}
.nowrap{white-space:nowrap}
@media(max-width:900px){
  .controls{grid-template-columns:repeat(2,minmax(0,1fr))}
  .result-top{grid-template-columns:1fr}
  .two-col{grid-template-columns:1fr}
}
@media(max-width:520px){
  .wrap{padding:0 16px}
  .controls{grid-template-columns:1fr}
  header{padding-top:28px}
}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="kicker">价格研究 · 调研截止 2026-12-21 01:50 UTC+8</div>
    <h1>DeepSeek 官方 API <span>vs</span> 第三方 Token Plan</h1>
    <p class="lede">同样一份编程 Agent 工作量，官方按 token 后付费，第三方卖的是“先付月费、额度过期作废”。先看“用满”的单价，再看“用不完”的回本线。所有数字都可按你的用量改。</p>
    <div class="toplinks">
      <a href="#calculator">交互计算器</a>
      <a href="#full-use">完全用满的对比</a>
      <a href="#rule">限制与陷阱</a>
      <a href="README.md">完整报告 / 来源</a>
      <a href="deepseek-vs-token-plans.xlsx">下载对比工作簿</a>
    </div>
  </div>
</header>
<main class="wrap">
  <div class="notice"><strong>先提醒：</strong>火山 Agent Plan、阿里百炼 Token Plan、腾讯 Token Plan 等，官方条款都写明<strong>只能在 AI 编程/智能体工具里交互使用，不能当通用 API</strong>。要做应用后端、自动化脚本或生产服务，请直接用 DeepSeek 官方 API。下面只是在“作为个人编程 Agent 订阅”的赛道上比价。</div>

  <div class="section-head" id="calculator">
    <h2>按你的月用量算一算</h2>
    <span class="hint">金额：人民币；“百万 token”指输入+缓存+输出的总和</span>
  </div>
  <div class="card">
    <div class="controls">
      <div class="field">
        <label for="model">DeepSeek 模型</label>
        <select id="model">
          <option value="flash">V4.1-Flash-1214（deepseek-flash）</option>
          <option value="pro">V4-Pro-0813（deepseek-v4-pro）</option>
        </select>
      </div>
      <div class="field">
        <label for="usage">每月总 token（百万）</label>
        <input id="usage" type="number" min="0.1" step="10" value="300" inputmode="decimal">
        <span class="sub">输入 + 缓存命中 + 输出；不是只算输出</span>
      </div>
      <div class="field">
        <label for="outPct">输出占全部 token（%）</label>
        <input id="outPct" type="number" min="0" max="100" step="1" value="4.7619" inputmode="decimal">
        <span class="sub">20:1 输入:输出 → 4.76%</span>
      </div>
      <div class="field">
        <label for="cachePct">输入中缓存命中（%）</label>
        <input id="cachePct" type="number" min="0" max="100" step="5" value="80" inputmode="decimal">
        <span class="sub">只影响输入中的“缓存命中 / 未命中”拆分</span>
      </div>
      <div class="field">
        <label for="peakPct">高峰时段占比（%）</label>
        <input id="peakPct" type="number" min="0" max="100" step="1" value="20.83" inputmode="decimal">
        <span class="sub">工作日 9–12、14–18；全周均摊为 20.83%</span>
      </div>
      <div class="field">
        <label for="scenario">计费口径</label>
        <select id="scenario">
          <option value="current">当前活动（模型折扣仍在）</option>
          <option value="conservative">限时优惠结束后（保守）</option>
        </select>
        <span class="sub">“保守”会去掉阿里闲时五折、火山 0.75、腾讯三折等</span>
      </div>
      <div class="field">
        <label for="newUser">新用户 / 首购价</label>
        <div class="switch"><input id="newUser" type="checkbox" checked><span>计入首月/首两月优惠</span></div>
        <span class="sub">仅在“当前活动”口径下有效；“保守”会忽略它</span>
      </div>
      <div class="field">
        <label>预设</label>
        <div class="presets">
          <span>一键填：</span>
          <button type="button" data-preset="agent" aria-pressed="true">Agent 编码</button>
          <button type="button" data-preset="balanced" aria-pressed="false">均衡对话</button>
          <button type="button" data-preset="input" aria-pressed="false">纯输入</button>
          <button type="button" data-preset="output" aria-pressed="false">纯输出</button>
        </div>
      </div>
    </div>
  </div>

  <div class="result-top" id="result-top" aria-live="polite">
    <div class="stat official">
      <div class="label">官方 API · 按这组用量和时段估算</div>
      <div class="big" id="official-big">—</div>
      <div class="sub" id="official-sub">—</div>
    </div>
    <div class="stat best">
      <div class="label">能覆盖本月用量的最便宜档</div>
      <div class="best-name" id="best-name">—</div>
      <div class="sub" id="best-sub">—</div>
    </div>
    <div class="stat saving">
      <div class="label">相对官方 API</div>
      <div class="big" id="save-big">—</div>
      <div class="sub" id="save-sub">—</div>
    </div>
  </div>

  <div class="section-head">
    <h2>能覆盖本月用量的方案</h2>
    <span class="hint">每个提供方只列“能覆盖用量、且月费最低”的一档；完整各档见下方或工作簿</span>
  </div>
  <div class="table-wrap">
    <table id="result-table">
      <thead><tr>
        <th>提供方 / 覆盖档位</th>
        <th class="num">月费</th>
        <th class="num">月额度用掉</th>
        <th class="num">有效成本<br>元/百万综合token</th>
        <th class="num">用满时单价</th>
        <th class="num">回本所需<br>月用量（百万）</th>
        <th>结论</th>
      </tr></thead>
      <tbody id="result-body"></tbody>
    </table>
  </div>
  <div class="details-box">
    <details>
      <summary>展开：每个提供方的全部档位（含额度不够的档）</summary>
      <div class="inside table-wrap">
        <table>
          <thead><tr><th>提供方</th><th>档位</th><th class="num">月费</th><th class="num">月额度</th>
          <th class="num">本用量需要额度</th><th class="num">用掉 %</th><th class="num">有效元/M</th>
          <th>是否覆盖</th></tr></thead>
          <tbody id="all-body"></tbody>
        </table>
      </div>
    </details>
  </div>

  <h2 id="full-use">先看“完全用满”时的基准单价</h2>
  <p class="hint" style="color:var(--muted);margin-top:-4px">统一基准负载：输入:输出=20:1、输入中 80% 缓存命中、全周均匀使用（20.83% 峰时）。标准月费、不含新用户首购价；这是用来横向比较的“尺子”，不是你的实际账单。</p>
  <div class="two-col">
    <div>
      <h3>V4.1-Flash-1214 · 官方 API 约 ¥0.4787/百万综合 token</h3>
      __STATIC_FLASH__
      <p class="small" style="color:var(--muted);font-size:12px">* 阿里为按官方示例反推；百度、华为的 DeepSeek 版本为 1017（非 1214）；百度为用企业版公开表估算。</p>
    </div>
    <div>
      <h3>V4-Pro-0813 · 官方 API 约 ¥1.9506/百万综合 token</h3>
      __STATIC_PRO__
      <p class="small" style="color:var(--muted);font-size:12px">华为 Token Plan 不支持 V4 Pro。腾讯 V4-Pro 的限时折扣已过期，按积分抵扣价等同于官方 API。</p>
    </div>
  </div>

  <div class="card method">
    <h2 id="rule" style="margin-top:0">怎么读“用不完”与回本线</h2>
    <p>令 <code>P</code>=月费、<code>Q</code>=月额度、<code>U</code>=你预计实际用掉的额度比例。你的实际单位成本 = <code>满额单位成本 ÷ U</code>。因此：</p>
    <div class="formula">
      套餐只在你 <strong>U &gt; P ÷ (该档满额可承载 token × 官方同负载单位成本)</strong> 时比官方 API 便宜。<br>
      这个临界值就是表中“回本需用满%”，也等于“套餐满额成本 ÷ 官方同负载成本”。
    </div>
    <p>例如，在默认 Agent 负载下：阿里 Lite 的回本线约 13.1%（新客 6.6%），火山 Small 31.3%（首两月 7.8%），腾讯 Lite 限时三折 30.0%，百度 Lite 约 54.8%。华为 Lite 在 80% 缓存场景要 246%，用满也不如官方。</p>
    <p><strong>超过额度不是自动按官方价：</strong>阿里/腾讯等会阻断当月调用（阿里可升级或买 100 元/2 万 Credits 的加油包；腾讯不结转）；火山可手动开启“超额后付费”。不要按“超了也按套餐单价”算。</p>
    <p><strong>额度不能结转：</strong>未用、过期即作废；多数不退款。若不是每个月都稳定用掉，按量官方 API 更稳。</p>
    <div class="formula">
      官方的时段平均：<code>闲时价 × (1 + 高峰占比)</code>（因为峰时价格恰为 2 倍）。<br>
      “百万综合 token” = 未命中缓存输入 + 缓存命中输入 + 输出；“输入:输出=20:1” 对应输出占 4.76%。
    </div>
  </div>

  <div class="card method" style="margin-top:18px">
    <h2 style="margin-top:0">哪一款最适合你？</h2>
    <ul>
      <li><strong>大规模、缓存重的编程 Agent，且愿意预付：</strong>先试阿里云百炼 Token Plan Lite（当前新客 ¥19.5/月、20,000 Credits）。静态计算里它最低；但 1 Credit 的换算来自官方示例反推，先别买大档，用一个月看用量明细。</li>
      <li><strong>想稳妥、计算透明、用火山：</strong>火山方舟 Agent Plan Small ¥40/月（首两月 ¥9.9），2 万 AFP；当前 1214 系数 0.75。缺点是 5h/周窗口和不能用于普通 API。输出占比特别高时火山按平价 token 计费可能反超阿里。</li>
      <li><strong>只是偶发、低频、自动化，或用完不退款不顺眼：</strong>直接用官方 API，按量付费。官方闲时 5 折 + 命中缓存 ¥0.02/百万；低频时比任何预付费都便宜。</li>
      <li><strong>腾讯云：</strong>只有 DeepSeek-V4.1-Flash-1214 到 12/31 12:00 的三折窗口值得；活动结束就等同于官方目录价，没有长期价差。V4-Pro 当前没有低于官方的普遍折扣。</li>
      <li><strong>其他：</strong>OpenCode Go（$10/月，国际、美元）在 Flash 的用满上限约为官方 1 折；MiniMax M Plan（¥49 起）也含 DeepSeek V4.1 Flash，但官方只给相对额度，绝对 token 数需要实测。见 README。</li>
    </ul>
  </div>

  <div class="card method">
    <h2 style="margin-top:0">主要来源（均已快照到 research/sources/）</h2>
    <ul class="srcs">
      <li><a href="https://api-docs.deepseek.com/zh-cn/quick_start/pricing">DeepSeek 官方《模型 & 价格》</a>；<a href="https://docs.volcengine.com/docs/ark/agent-plan-personal-plan-overview?lang=zh">火山方舟 Agent Plan 套餐概览</a>、<a href="https://docs.volcengine.com/docs/ark/agent-plan-personal-afp-credits-billing-rules?lang=zh">AFP 规则</a>、<a href="https://docs.volcengine.com/docs/ark/agent-plan-personal-model-discount?lang=zh">模型折扣</a></li>
      <li><a href="https://help.aliyun.com/zh/model-studio/token-plan-personal-overview">阿里百炼 Token Plan 个人版</a>、<a href="https://help.aliyun.com/zh/model-studio/token-plan-usage-quota">用量与额度</a>、<a href="https://help.aliyun.com/zh/model-studio/token-plan-faq">常见问题</a></li>
      <li><a href="https://cloud.tencent.com/document/product/1823/130060">腾讯云 Token Plan 套餐概览</a>、<a href="https://cloud.tencent.com/document/product/1823/133811">积分抵扣规则</a>、<a href="https://cloud.tencent.com/document/product/1823/140042">限时优惠</a></li>
      <li><a href="https://cloud.baidu.com/doc/qianfan/s/Dmrabu8b6">百度千帆 Token Plan 个人版</a>；<a href="https://support.huaweicloud.com/Token-plan-maas/tokenplan-maas-0001.html">华为云 MaaS Token Plan</a>；<a href="https://opencode.ai/docs/console/go/">OpenCode Go</a>；<a href="https://platform.minimax.cn/docs/m-plan/intro">MiniMax M Plan</a></li>
    </ul>
  </div>

  <p class="foot">这是独立的价格计算，不是购买建议。活动/模型可用性随时变化，以厂商控制台和原页面为准。快照时点：2026-12-21 01:50–02:20（Asia/Shanghai）。数据与完整说明见 README.md 和 deepseek-vs-token-plans.xlsx。</p>
</main>

<script>
const DATA = __DATA__;

const $ = (id) => document.getElementById(id);
const pct = (v) => v / 100;
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const num = (id) => {
  const n = Number($(id).value);
  return Number.isFinite(n) ? n : 0;
};
const fmtYen = new Intl.NumberFormat('zh-CN', {minimumFractionDigits: 2, maximumFractionDigits: 2});
const fmtNum = new Intl.NumberFormat('zh-CN', {maximumFractionDigits: 2});

function weights() {
  const out = clamp(num('outPct'), 0, 100) / 100;
  const input = 1 - out;
  const cache = clamp(num('cachePct'), 0, 100) / 100;
  return [input * (1 - cache), input * cache, out];
}
function dot(a, b) { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]; }
function officialPerM(model, w, peakShare) {
  const off = DATA.models[model].officialOff;
  const offCost = dot(off, w);
  return offCost * (1 + peakShare);
}
function unitsPerM(provider, model, w, peakShare, scenario) {
  const p = DATA.providers[provider].models[model];
  const r = p[scenario];
  return (1 - peakShare) * dot(r.off, w) + peakShare * dot(r.peak, w);
}
function badge(provider, model) {
  if (provider === 'ali') return '<span class="pill est" title="1 Credit 的汇率由官方 Qwen 示例反推，非官方固定汇率">估算口径</span>';
  if (provider === 'baidu') return '<span class="pill est" title="个人版未公开完整积分表，按企业版表估算">估算口径</span>';
  if (provider === 'volc' || provider === 'tencent' || provider === 'huawei') return '';
  return '';
}
function tierLabel(provider, t) {
  return `<strong>${escapeHtml(DATA.providers[provider].name)}</strong><div class="small">${escapeHtml(t.tier)} · ${escapeHtml(t.unit)}</div>`;
}
function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}
function round2(v) { return Math.round(v * 100) / 100; }

function compute() {
  const model = $('model').value;
  const usage = Math.max(0.1, num('usage'));
  const w = weights();
  const peak = pct(clamp(num('peakPct'), 0, 100));
  const scenario = $('scenario').value;
  const withNew = $('newUser').checked && scenario === 'current';
  const official = officialPerM(model, w, peak) * usage;

  const evaluated = [];
  for (const provider of DATA.providerOrder) {
    const p = DATA.providers[provider];
    if (!p.models[model]) continue;
    const ts = DATA.tiers.filter(t => t.provider === provider);
    const all = [];
    for (const t of ts) {
      const hasPromo = withNew && t.promoPrice !== undefined;
      const price = hasPromo ? t.promoPrice : t.price;
      const quota = hasPromo ? t.promoQuota : t.quota;
      const u = unitsPerM(provider, model, w, peak, scenario === 'current' ? 'current' : 'conservative');
      const need = u * usage;
      const usePct = quota > 0 ? need / quota : Infinity;
      all.push({provider, t, price, quota, need, usePct, unitCostFull: price / quota * u,
                perM: usage > 0 ? price / usage : Infinity,
                breakEvenTokens: price / (officialPerM(model, w, peak)),
                covered: usePct <= 1 + 1e-9, hasPromo});
    }
    all.sort((a,b) => a.price - b.price || a.usePct - b.usePct);
    const fit = all.find(x => x.covered);
    if (fit) evaluated.push(fit);
  }
  evaluated.sort((a,b) => a.price - b.price || a.usePct - b.usePct);
  const best = evaluated[0] || null;
  return {model, usage, w, peak, scenario, withNew, official, evaluated, best};
}

function render() {
  const r = compute();
  $('newUser').disabled = r.scenario !== 'current';
  const officialPerUnit = r.usage > 0 ? r.official / r.usage : NaN;
  $('official-big').textContent = r.usage > 0 ? '¥' + fmtNum.format(r.official) : '—';
  $('official-sub').textContent = r.usage > 0
    ? `${fmtNum.format(r.usage)}M 综合 token × ¥${officialPerUnit.toFixed(4)}/M · 高峰 ${fmtNum.format(r.peak*100)}%`
    : '请输入每月用量';
  if (r.best) {
    const b = r.best;
    $('best-name').innerHTML = `${escapeHtml(DATA.providers[b.provider].name)} · ${escapeHtml(b.t.tier)} ${badge(b.provider,r.model)}`;
    $('best-sub').innerHTML = `¥${fmtNum.format(b.price)} / 月，额度用掉 ${(b.usePct*100).toFixed(1)}%` +
      (b.hasPromo ? ` · <span class="pill ok">含首购价</span>` : '');
    if (r.official > 0) {
      const diff = r.official - b.price;
      $('save-big').textContent = (diff >= 0 ? '省 ¥' : '多花 ¥') + fmtNum.format(Math.abs(diff));
      $('save-big').style.color = diff >= 0 ? 'var(--green)' : 'var(--red)';
      $('save-sub').textContent = diff >= 0
        ? `为官方 API 的 ${(b.price/r.official*100).toFixed(1)}%`
        : `比官方 API 贵 ${(b.price/r.official*100).toFixed(1)}%`;
    } else {
      $('save-big').textContent = '—';
      $('save-sub').textContent = '';
    }
  } else {
    $('best-name').textContent = '没有能覆盖本用量的档位';
    $('best-sub').textContent = '所有提供方的最高档都装不下；需更大档或改用官方 API。';
    $('save-big').textContent = '—';
    $('save-sub').textContent = '';
  }

  const body = $('result-body');
  body.innerHTML = '';
  const allBody = $('all-body');
  allBody.innerHTML = '';

  // One official reference row, rendered as a row for easy comparison.
  const offRow = document.createElement('tr');
  offRow.innerHTML = `<td><strong>DeepSeek 官方 API</strong><div class="small">按量，不用预付/没有月额度</div></td>
    <td class="num money">≈ ¥${fmtNum.format(r.official)}</td><td class="num">—</td>
    <td class="num money">¥${officialPerUnit.toFixed(4)}</td><td class="num">—</td>
    <td class="num">—</td><td><span class="pill neutral">随时可用</span></td>`;
  body.appendChild(offRow);

  for (const b of r.evaluated) {
    const tr = document.createElement('tr');
    const saving = r.official - b.price;
    const conclusion = saving >= 0
      ? `<span class="save">省 ${(saving/r.official*100).toFixed(1)}%</span>`
      : `<span class="more">比官方贵 ${(b.price/r.official*100-100).toFixed(1)}%</span>`;
    const pct = Math.min(100, b.usePct*100);
    tr.innerHTML =
      `<td>${tierLabel(b.provider, b.t)} ${badge(b.provider, r.model)}${b.hasPromo ? ' <span class="pill ok">首购</span>' : ''}</td>
       <td class="num money">¥${fmtNum.format(b.price)}</td>
       <td class="num">${(b.usePct*100).toFixed(1)}%<div class="usagebar"><i style="width:${pct}%"></i></div></td>
       <td class="num money">¥${(b.price/r.usage).toFixed(4)}</td>
       <td class="num">¥${b.unitCostFull.toFixed(4)}</td>
       <td class="num">${fmtNum.format(b.breakEvenTokens)}</td>
       <td>${conclusion}</td>`;
    body.appendChild(tr);
  }

  for (const provider of DATA.providerOrder) {
    if (!DATA.providers[provider].models[r.model]) continue;
    const ts = DATA.tiers.filter(t => t.provider === provider);
    for (const t of ts) {
      const hasPromo = r.withNew && t.promoPrice !== undefined;
      const price = hasPromo ? t.promoPrice : t.price;
      const quota = hasPromo ? t.promoQuota : t.quota;
      const u = unitsPerM(provider, r.model, r.w, r.peak, r.scenario === 'current' ? 'current' : 'conservative');
      const need = u * r.usage;
      const use = need / quota;
      const tr = document.createElement('tr');
      tr.className = use > 1 ? 'warnrow' : '';
      tr.innerHTML = `<td>${escapeHtml(DATA.providers[provider].name)}</td><td>${escapeHtml(t.tier)}</td>
        <td class="num">¥${fmtNum.format(price)}</td><td class="num">${fmtNum.format(quota)} ${escapeHtml(t.unit)}</td>
        <td class="num">${fmtNum.format(need)}</td><td class="num">${(use*100).toFixed(1)}%</td>
        <td class="num">¥${(price/r.usage).toFixed(4)}</td>
        <td>${use <= 1 ? '<span class="pill ok">覆盖</span>' : '<span class="pill bad">额度不够</span>'}</td>`;
      allBody.appendChild(tr);
    }
  }

}

const presets = {
  agent: {outPct: 4.7619, cachePct: 80},
  balanced: {outPct: 20, cachePct: 0},
  input: {outPct: 0, cachePct: 0},
  output: {outPct: 100, cachePct: 0},
};
document.querySelectorAll('.presets button').forEach(btn => {
  btn.addEventListener('click', () => {
    const p = presets[btn.dataset.preset];
    $('outPct').value = p.outPct;
    $('cachePct').value = p.cachePct;
    document.querySelectorAll('.presets button').forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
    render();
  });
});
['model','usage','outPct','cachePct','peakPct','scenario','newUser'].forEach(id => {
  const handler = () => {
    document.querySelectorAll('.presets button').forEach(b => b.setAttribute('aria-pressed', 'false'));
    render();
  };
  $(id).addEventListener('input', handler);
  $(id).addEventListener('change', handler);
});
// unchecking new-user in conservative mode should be reversible without reloading
$('scenario').addEventListener('change', () => {
  if ($('scenario').value === 'conservative') $('newUser').checked = false;
  render();
});
render();
</script>
</body>
</html>
"""


html = (HTML.replace("__DATA__", json.dumps(data, ensure_ascii=False))
            .replace("__STATIC_FLASH__", static_flash)
            .replace("__STATIC_PRO__", static_pro))
OUT.write_text(html, encoding="utf-8")
print(OUT)

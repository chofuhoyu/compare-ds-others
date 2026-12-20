#!/usr/bin/env python3
"""Build the comparison workbook from calc_model.py."""

from pathlib import Path
import math
import sys

import xlsxwriter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import calc_model as cm  # noqa: E402


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "deepseek-vs-token-plans.xlsx"
W = cm.WORKLOADS["agent80"]

NAVY = "#17324D"
TEAL = "#0F6B68"
INK = "#1E293B"
MUTED = "#5B6775"
LIGHT = "#EEF4F6"
WARM = "#FFF5E8"
RED = "#B33A2B"
GREEN = "#176B3A"


def hdr(ws, row, headers, widths, fmt):
    for c, (h, width) in enumerate(zip(headers, widths)):
        ws.write(row, c, h, fmt)
        ws.set_column(c, c, width)
    ws.set_row(row, 34)


def title(ws, text, sub=None):
    ws.merge_range(0, 0, 0, 7, text, fmt_title)
    ws.set_row(0, 34)
    if sub:
        ws.merge_range(1, 0, 1, 7, sub, fmt_sub)
        ws.set_row(1, 26)


book = xlsxwriter.Workbook(OUT)
book.set_properties({
    "title": "DeepSeek 官方 API vs 第三方 Token Plan 对比（2026-12-21）",
    "subject": "DeepSeek API 与火山方舟、阿里百炼、腾讯云、百度千帆、华为云 Token Plan 的成本对比",
    "author": "DeepSeek Harness research",
    "comments": "数据截至 2026-12-21（Asia/Shanghai）。来源见“来源”工作表。",
})

fmt_title = book.add_format({"bold": True, "font_size": 20, "font_color": "white",
                             "bg_color": NAVY, "align": "left", "valign": "vcenter",
                             "font_name": "PingFang SC"})
fmt_sub = book.add_format({"font_size": 10, "font_color": MUTED, "text_wrap": True,
                           "valign": "vcenter", "font_name": "PingFang SC"})
fmt_section = book.add_format({"bold": True, "font_size": 14, "font_color": NAVY,
                                "bottom": 2, "bottom_color": TEAL, "font_name": "PingFang SC"})
fmt_small = book.add_format({"font_size": 9, "font_color": MUTED, "text_wrap": True,
                             "valign": "top", "font_name": "PingFang SC"})
fmt_body = book.add_format({"font_size": 10, "text_wrap": True, "valign": "top",
                            "font_name": "PingFang SC"})
fmt_bold = book.add_format({"font_size": 10, "bold": True, "valign": "top",
                            "text_wrap": True, "font_name": "PingFang SC"})
fmt_num = book.add_format({"font_size": 10, "num_format": "#,##0.0000",
                           "valign": "top", "font_name": "PingFang SC"})
fmt_price = book.add_format({"font_size": 10, "num_format": "¥#,##0.00",
                             "valign": "top", "font_name": "PingFang SC"})
fmt_yuan = book.add_format({"font_size": 10, "num_format": "¥#,##0.00",
                            "valign": "top", "font_name": "PingFang SC"})
fmt_int = book.add_format({"font_size": 10, "num_format": "#,##0",
                           "valign": "top", "font_name": "PingFang SC"})
fmt_pct = book.add_format({"font_size": 10, "num_format": "0.0%",
                           "valign": "top", "font_name": "PingFang SC"})
fmt_hdr = book.add_format({"bold": True, "font_size": 10, "font_color": "white",
                           "bg_color": TEAL, "text_wrap": True, "valign": "vcenter",
                           "align": "center", "border": 1, "border_color": "#B8CBD0",
                           "font_name": "PingFang SC"})
fmt_link = book.add_format({"font_size": 10, "font_color": "#0F6B68", "underline": 1,
                            "text_wrap": True, "valign": "top", "font_name": "PingFang SC"})
fmt_good = book.add_format({"font_size": 10, "bg_color": "#E8F5EC", "font_color": GREEN,
                            "text_wrap": True, "valign": "top", "font_name": "PingFang SC"})
fmt_warn = book.add_format({"font_size": 10, "bg_color": WARM, "text_wrap": True,
                            "valign": "top", "font_name": "PingFang SC"})
fmt_big = book.add_format({"font_size": 14, "bold": True, "font_color": NAVY,
                           "text_wrap": True, "valign": "top", "font_name": "PingFang SC"})
fmt_center = book.add_format({"font_size": 10, "align": "center", "text_wrap": True,
                              "valign": "top", "font_name": "PingFang SC"})


# ---------------------------------------------------------------------------
# 先看结论
# ---------------------------------------------------------------------------
ws = book.add_worksheet("先看结论")
ws.hide_gridlines(2)
ws.set_column(0, 0, 20)
ws.set_column(1, 1, 22)
ws.set_column(2, 2, 35)
ws.set_column(3, 3, 52)
ws.set_column(4, 4, 15)
ws.set_column(5, 7, 13)
title(ws, "DeepSeek 官方 API vs 第三方 Token Plan",
      "调研时点 2026-12-21 01:50（Asia/Shanghai）｜金额均为人民币｜完整数据和假设见后面各页")
ws.write(3, 0, "三句话结论", fmt_section)
lines = [
    ("1  如果额度用得完，且只在 AI 编程/智能体工具里交互式使用：第三方 Plan 通常比官方 API 便宜，且不只是省一点。",
     "基准：V4.1-Flash-1214，输入:输出=20:1、80% 输入命中缓存、按一周均匀用时 20.8% 落在高峰。官方 API 约 ¥0.479/百万综合 token；基准档里阿里百炼 Lite 约 ¥0.0628，火山方舟 Agent Plan Small 约 ¥0.1500，腾讯 Lite 限时三折约 ¥0.1436（12/31 12:00 后回到 ¥0.4787），百度 Lite（只到 1017）约 ¥0.2624，华为 Lite（只到 1017）约 ¥1.18。"),
    ("2  看“每百万综合 token”而不是看月费：同一份额度不同模型的抵扣系数差很多，不同输入/输出/缓存比例成本也差很多。",
     "火山方舟当前 V4.1-Flash-1214 系数 0.75（2027-01-31 后回到 1.25），V4-Pro 系数 5.5；阿里百炼 DeepSeek 当前闲时 Credits 五折；腾讯当前只对 1214 有三折。逐项计算在“用完对比”和可交互的 compare.html 里。"),
    ("3  “用不完”时别买：套餐预付费、额度按月清零。你是否划算，只取决于“预计用量是否超过回本线”。",
     "基准负载下，回本线（占满额可承载 token 的比例）：阿里 Lite 13.1%、火山 Small 31.3%、腾讯 Lite（限时三折）30.0%、百度 Lite 约 54.8%；华为 Lite 在 80% 缓存场景要到 246%，即用满也不如官方。首购优惠会把回本线再降一半左右。"),
]
r = 4
for headline, detail in lines:
    ws.merge_range(r, 0, r, 1, headline, fmt_bold)
    ws.merge_range(r, 2, r, 7, detail, fmt_body)
    ws.set_row(r, 60)
    r += 1

ws.write(9, 0, "怎么选（按 2026-12-21 的价格）", fmt_section)
choices = [
    ("综合价格最低（且能把额度用掉一半以上）", "阿里云百炼 Token Plan Lite",
     "按官方示例反推 1 Credit≈¥0.01 目录值；当前 DeepSeek 闲时再 5 折。Lite 39 元/2 万 Credits，新客限时 19.5 元。先用最低档在控制台核对 Credits 消耗，别直接买大档。"),
    ("想用火山引擎，又不想碰 Credits 的换算歧义", "火山方舟 Agent Plan Small",
     "公开 AFP 系数可直接算：1214 当前 0.75 AFP/万 token，V4-Pro 5.5 AFP/万 token；Small 40 元/2 万 AFP，首 2 个月 9.9 元。注意 5 小时/周额度。"),
    ("主要用 DeepSeek 官方 API 做程序、自动化、后端", "DeepSeek 官方 API",
     "第三方 Plan 都写明只限 AI 编程/智能体工具交互使用，禁止 API 自动化；只有官方按量 API 适合生产。官方还有 20:1 闲时半价 + 缓存低价。"),
    ("想试试更便宜的另类订阅", "OpenCode Go（$10/月）、MiniMax M Plan（¥49 起）",
     "OpenCode Go 用满 DeepSeek-Flash 额度时约等于官方 1 折，但美元、国际版、额度规则不同；MiniMax M Plan 官方只给相对额度，没有绝对 token 表。见 README“扩展候选”。"),
]
hdr(ws, 10, ["适用情形", "首选", "原因 / 注意", ""], [17, 22, 52, 10], fmt_hdr)
for i, (a, b, c) in enumerate(choices):
    ws.write(11 + i, 0, a, fmt_body)
    ws.write(11 + i, 1, b, fmt_bold)
    ws.merge_range(11 + i, 2, 11 + i, 7, c, fmt_body)
    ws.set_row(11 + i, 54)

ws.merge_range(16, 0, 16, 7,
               "必须知道的限制：这些订阅都写明仅限交互式 AI 编程/智能体工具，不能当通用 API、不能用于自动化脚本或后端；额度按月/周/5小时窗口失效，通常不退款；阿里个人版会拿输入输出做服务改进，对隐私敏感要读条款；同一模型版本也可能不同（百度/华为只有 1017）。",
               fmt_warn)
ws.set_row(16, 52)

ws.write(18, 0, "文件导航", fmt_section)
links = [
    ("官方API", "官方价格表、峰谷时段和缓存价"),
    ("套餐目录", "火山、阿里、腾讯、百度、华为的档位、活动、额度和限制"),
    ("用完对比", "各档“用满额度”后的有效元/百万 token、相对官方比例、回本所需额度使用率"),
    ("计算假设", "基准负载、公式、阿里 Credits 的反推示例"),
    ("来源", "官方链接与本地快照文件"),
    ("compare.html", "在浏览器打开后可改模型、用量、输入:输出、缓存、高峰占比并实时比较"),
]
for i, (name, text) in enumerate(links):
    ws.write(19 + i, 0, name, fmt_bold)
    ws.merge_range(19 + i, 1, 19 + i, 7, text, fmt_body)
ws.freeze_panes(2, 0)


# ---------------------------------------------------------------------------
# 官方 API
# ---------------------------------------------------------------------------
ws = book.add_worksheet("官方API")
ws.hide_gridlines(2)
title(ws, "DeepSeek 官方 API 现行价格（CNY / 百万 tokens）",
      "来源：https://api-docs.deepseek.com/zh-cn/quick_start/pricing ｜ 页面现行模型名为 deepseek-flash 与 deepseek-v4-pro")
headers = ["模型", "模型版本", "输入 · 缓存命中（闲时）", "输入 · 缓存命中（高峰）",
           "输入 · 未命中缓存（闲时）", "输入 · 未命中缓存（高峰）", "输出（闲时）", "输出（高峰）"]
widths = [18, 24, 18, 18, 18, 18, 13, 13]
hdr(ws, 3, headers, widths, fmt_hdr)
for rr, model in [(4, "flash"), (5, "pro")]:
    m = cm.MODELS[model]
    off = m["official_off"]
    vals = [m["api_name"], m["name"], off[1], off[1] * 2, off[0], off[0] * 2, off[2], off[2] * 2]
    for c, v in enumerate(vals):
        ws.write(rr, c, v, fmt_num if c >= 2 else fmt_body)
    ws.set_row(rr, 22)

notes = [
    "峰时：北京时间周一至周五（不含中国法定节假日）09:00–12:00、14:00–18:00。其余时间（含周末、法定节假日全天）为空闲时段，按半价。",
    "缓存命中输入使用自动上下文缓存，单价远低于未命中输入；DeepSeek-V4-Pro-0813 的官方缓存命中价是 ¥0.15/百万（高峰 ¥0.30），阿里同款托管模型的缓存价是 ¥0.45（闲时）。",
    "官方 API 无月费/无最低消费；1M 上下文，最大输出 384K；并发限制：deepseek-flash 2500、deepseek-v4-pro 500（页面所列）。",
    "统一基准负载下的平均成本（20:1 输入:输出、80% 缓存命中、全周均匀 -> 20.83% 峰时）：V4.1-Flash-1214 约 ¥0.4787/百万综合 token；V4-Pro-0813 约 ¥1.9506/百万综合 token。纯闲时分别 ¥0.3962、¥1.6143；纯峰时分别 ¥0.7924、¥3.2286。",
    "“百万综合 token”指未命中输入 + 缓存命中输入 + 输出的 token 总和；不是只计输入或只计输出。",
]
for i, n in enumerate(notes):
    ws.merge_range(8 + i, 0, 8 + i, 7, n, fmt_body)
    ws.set_row(8 + i, 28)

# A tiny sensitivity table: official per M by mix
ws.write(15, 0, "官方 API 的单位成本对 token 配比很敏感（下表均为同一份 1M 综合 token、均匀时段）", fmt_section)
hdr(ws, 16, ["负载", "fresh input 占比", "cache 占比", "output 占比", "V4.1-Flash-1214", "V4-Pro-0813", ""], [24, 15, 13, 13, 18, 16, 2], fmt_hdr)
for i, (name, w, _, _) in enumerate([]):
    pass
row = 17
for name in ("agent80", "balanced", "input", "output", "cache"):
    w = cm.WORKLOADS[name]
    ws.write(row, 0, name, fmt_body)
    for c, v in enumerate(w, 1):
        ws.write(row, c, v, fmt_pct)
    ws.write(row, 4, cm.official_cost("flash", w), fmt_num)
    ws.write(row, 5, cm.official_cost("pro", w), fmt_num)
    row += 1


# ---------------------------------------------------------------------------
# 套餐目录
# ---------------------------------------------------------------------------
ws = book.add_worksheet("套餐目录")
ws.hide_gridlines(2)
title(ws, "个人向 DeepSeek Token Plan / Agent Plan 套餐目录",
      "2026-12-21 抓取的公开价格；只列支持 DeepSeek 的国内云厂商个人档，另在 README 列出 OpenCode Go / MiniMax M Plan 线索")
headers = ["提供方", "产品", "档位", "标准月费(元)", "新客/活动价(元)", "活动条件", "月额度", "单位", "DeepSeek 版本", "核心限制 / 备注"]
widths = [13, 24, 11, 12, 12, 30, 14, 11, 26, 62]
hdr(ws, 3, headers, widths, fmt_hdr)
r = 4
short_limits = {
    "volc": "仅限 AI 编程/智能体工具交互使用；文本 5h/周/月三层限额；不开超额则停用；可开超额后付费。",
    "ali": "仅限 AI 工具；个人单人；并发 1–2/2–3/3–4/6–8 个 Agent；个人版输入输出用于服务改进；不退订。",
    "tencent": "仅限 AI 工具；禁止自动化/后端；仅限本人；不退款；20 积分=¥1。",
    "baidu": "仅限兼容 AI 编程/智能体工具交互使用；个人积分制每月额度有限；5h/周限制当前限时取消。",
    "huawei": "仅限 AI 工具；只支持 1017 和 GLM-5.3；统一 token，不区分输入输出缓存；每日限量；每月限购一次；不退款。",
}
provider_label = {"volc": "火山方舟", "ali": "阿里百炼", "tencent": "腾讯云",
                  "baidu": "百度千帆", "huawei": "华为云"}
for t in cm.TIERS:
    model_versions = cm.PROVIDERS[t["provider"]]["version"]
    versions = " / ".join(dict.fromkeys(model_versions.values()))
    promo = t.get("promo_price", "")
    pnote = t.get("promo_note", "")
    quota_text = t["quota"]
    unit = t["unit"]
    vals = [provider_label[t["provider"]],
            t["product"], t["tier"], t["price"], promo, pnote, quota_text, unit, versions, short_limits[t["provider"]]]
    for c, v in enumerate(vals):
        if c in (3, 4):
            f = fmt_price if v != "" else fmt_body
        elif c == 6:
            f = fmt_int
        else:
            f = fmt_body
        ws.write(r, c, v, f)
    ws.set_row(r, 36)
    r += 1
ws.autofilter(3, 0, r - 1, len(headers) - 1)
ws.freeze_panes(4, 0)
ws.merge_range(r + 1, 0, r + 1, 9,
               "注：表中“标准月费”是公开目录价；“新客/活动价”只适用于限定资格或时段。百度是积分制；华为是统一 token 制（单位为百万 token）。",
               fmt_small)


# ---------------------------------------------------------------------------
# 用完对比
# ---------------------------------------------------------------------------
ws = book.add_worksheet("用完对比")
ws.hide_gridlines(2)
title(ws, "假设额度全部用完：每百万综合 token 的有效成本",
      "基准：输入:输出=20:1、80% 输入缓存命中、一周均匀使用（20.83% 峰时）；公式与假设见“计算假设”")
headers = ["模型", "口径", "提供方", "档位", "实际 DeepSeek 版本", "月费(元)", "额度", "额度单位",
           "有效成本(元/百万综合token)", "官方同量成本(元/百万)", "是官方成本的%", "满额可承载(百万tokens)", "回本需用满%"]
widths = [16, 20, 25, 10, 22, 10, 10, 10, 20, 18, 14, 17, 13]
hdr(ws, 3, headers, widths, fmt_hdr)
scen_label = {"current_no_new": "当前活动（不含新客价）",
              "current_with_new": "当前首购/新客（含额度）",
              "conservative": "限时优惠结束后（保守）"}
rows = cm.compute_rows("flash", W) + cm.compute_rows("pro", W)
rows.sort(key=lambda x: (x["model"] != "flash", x["scenario"] != "current_no_new",
                         x["provider"], x["tier"]))
for i, x in enumerate(rows):
    vals = [("Flash 1214" if x["model"] == "flash" else "V4 Pro 0813"),
            scen_label[x["scenario"]], x["product"], x["tier"], x["version_seen"], x["price"], x["quota"],
            x["unit"], x["cost_per_m"], x["official_per_m"], x["ratio_to_official_pct"] / 100,
            x["capacity_m"], x["breakeven_utilization_pct"] / 100]
    rr = 4 + i
    for c, v in enumerate(vals):
        if c == 5:
            f = fmt_price
        elif c == 6:
            f = fmt_int
        elif c in (8, 9, 11):
            f = fmt_num
        elif c in (10, 12):
            f = fmt_pct
        else:
            f = fmt_body
        ws.write(rr, c, v, f)
    if x["ratio_to_official_pct"] < 100:
        ws.set_row(rr, 18)
    else:
        ws.set_row(rr, 18)
r = 4 + len(rows)
ws.autofilter(3, 0, r - 1, len(headers) - 1)
ws.freeze_panes(4, 0)
ws.merge_range(r + 1, 0, r + 1, 12,
               "★ 表格是“用满额度”的口径：第9列=月费÷满额可承载的总 token；第13列=月费÷（该档满额可承载 token × 官方同负载单价），也就是你至少要用掉当月额度的这个比例，方案才比官方 API 便宜。>100% 表示这个负载下用满也不如官方。阿里巴巴和百度的数值带估算，详见“计算假设”和 README。",
               fmt_small)
ws.set_row(r + 1, 32)


# ---------------------------------------------------------------------------
# 计算假设
# ---------------------------------------------------------------------------
ws = book.add_worksheet("计算假设")
ws.hide_gridlines(2)
title(ws, "计算方法与关键假设",
      "一张表能否下结论，先看它的分子分母。这里把每个近似都写出来。")
ws.write(3, 0, "1. 基准工作量与时段", fmt_section)
bench = [
    ("1M 综合 token 的组成", "未命中缓存输入 190,476；缓存命中输入 761,905；输出 47,619（=输入:输出 20:1，输入中 80% 命中缓存）"),
    ("峰时占比", "周一至周五 09–12、14–18：35 小时/168 小时 = 20.83%；其余 79.17% 按闲时。未考虑法定节假日减少峰时；改变峰时占比见 compare.html。"),
    ("官方平均成本", "闲时价 × (1 + 峰时占比)。因为官方三个价目在峰时都恰好翻倍。"),
    ("使用时段公式", "若每个 token 类型输入/输出/缓存分别有点价，先按上面的 token 组成求闲时 1M 成本，再乘 (1+峰时占比) 或按各产品自己的时段规则加权。"),
    ("“用完”的定义", "把当月 AFP / 积分 / Credits 全部消耗掉。不等于账面上的 token 数“看起来多”；它们到月末清零。"),
]
rr = 4
for a, b in bench:
    ws.write(rr, 0, a, fmt_bold)
    ws.merge_range(rr, 1, rr, 7, b, fmt_body)
    ws.set_row(rr, 28)
    rr += 1
ws.write(10, 0, "2. 回本线（“用不完”怎么算）", fmt_section)
formulas = [
    ("满额可承载 token", "Q ÷ 每 1M 综合 token 消耗的额度单位数。每档只有一个值，随 token 配比改变。"),
    ("有效单位成本", "月费 ÷ (实际使用比例 U × 满额可承载 token)。满额时 U=1，得到“用完对比”第9列。"),
    ("比官方便宜的条件", "U × 官方同负载（满额）成本 > 月费；等价于 U > 月费 ÷ 满额官方成本 = 表中“回本需用满%”。"),
    ("结论", "若预计只能用到 30%，就把“用完成本”除以 0.30；不要拿满额单价当预期单价。若低于回本线，按量官方 API 更便宜。"),
]
rr = 11
for a, b in formulas:
    ws.write(rr, 0, a, fmt_bold)
    ws.merge_range(rr, 1, rr, 7, b, fmt_body)
    ws.set_row(rr, 28)
    rr += 1

ws.write(17, 0, "3. 阿里百炼 1 Credit ≈ ¥0.01 的反推（重要假设）", fmt_section)
ws.merge_range(18, 0, 18, 7,
               "阿里官方只给了 Qwen3.6-Plus 的一个 Credits 示例，没有公开固定的 Credits→Token 汇率。把官方模型价代入该示例，可反推 1 Credit 对应约 ¥0.01 的目录金额。下面的算式可以手算复核。", fmt_body)
ws.set_row(18, 30)
hdr(ws, 19, ["Token 类型", "数量", "对应官方目录价(元/百万)", "折目录金额(元)", "官方示例 Credits", "按 ¥0.01/credit 算", "吻合?"], [16, 12, 20, 16, 16, 16, 10], fmt_hdr)
ex = [("输入", 8349, 2, 1.67, 1.67), ("缓存命中", 40794, 0.2, 0.82, 0.82), ("输出", 573, 12, 0.69, 0.69)]
for i, (name, qty, price, credits, calc) in enumerate(ex):
    vals = [name, qty, price, qty * price / 1e6, credits, qty * price / 1e6 / 0.01, "是"]
    for c, v in enumerate(vals):
        ws.write(20 + i, c, v, fmt_num if c in (1, 2, 3, 4, 5) else fmt_body)
ws.merge_range(23, 0, 23, 7,
               "用这套口径，Lite 39 元/20,000 Credits 相当于按目录价约 1.95 折买入；DeepSeek 当前空闲时段 Credits 再打 5 折。最终以百炼控制台“用量明细”为准；这也是 README 里唯一一项没有直接官方汇率表的换算。", fmt_warn)
ws.set_row(23, 30)

ws.write(25, 0, "4. 各家的换算规则", fmt_section)
rules = [
    ("火山方舟 Agent Plan", "AFP = (输入 token×输入系数 + 输出 token×输出系数)/10,000。1214 当前输入/输出系数均为 0.75（原 2.5，2027-01-31 23:59 后长期 1.25）；V4-Pro 5.5；缓存不另打折。五小时/周额: Small 2,000/7,000、Medium 10,000/35,000、Large 25,000/87,500、Max 50,000/175,000。"),
    ("阿里百炼 Token Plan", "Credits 依模型和 token 类型计；当前 DeepSeek 5 个模型（含 1214 和 4.1-flash、1017、flash-0731、pro-0813）在空闲时段 Credits 五折。V4-Pro-0813 的缓存命中单价是 ¥0.45（闲时）；与官方 API 的 ¥0.15 不同。"),
    ("腾讯云 Token Plan", "20 积分=¥1；所有档同一积分价。1214 在 12/15–12/31 12:00 三折（6/24/0.12 积分每百万 闲时；12/48/0.24 峰时），结束后恢复 20/80/0.4（闲时）即官方价；V4-Pro 的折扣已过期。"),
    ("百度千帆 Token Plan", "个人版给了一个“约”的示例，没有完整表。按“Token Plan 企业版”公开的每积分折 token 数估算：1017 输入 5,120 / 缓存 256,000 / 输出 1,280 per 积分；V4-Pro 输入 1,138 / 缓存 34,133 / 输出 379。若个人版系数不同，整行的绝对数要改，但“比官方便宜约一半”的方向不变。"),
    ("华为云 Token Plan", "统一 token，不区分输入/输出/缓存。只支持 DeepSeek-V4.1-Flash-1017 + GLM-5.3。Lite 59 元/5,000 万 token，Standard 149/1.3 亿，Pro 399/3.8 亿，Max 799/8.8 亿。"),
]
rr = 26
for a, b in rules:
    ws.write(rr, 0, a, fmt_bold)
    ws.merge_range(rr, 1, rr, 7, b, fmt_body)
    ws.set_row(rr, 64)
    rr += 1
ws.merge_range(rr + 1, 0, rr + 1, 7,
               "四舍五入：原始计算用未四舍五入值，表里只显示到 4 位小数；所以用它手算会有 ±0.0001 的差。所有“基准负载”的数字都可换一个配比重算，不代表任何实际用户的固定用量。", fmt_small)


# ---------------------------------------------------------------------------
# 来源
# ---------------------------------------------------------------------------
ws = book.add_worksheet("来源")
ws.hide_gridlines(2)
title(ws, "来源与本地快照",
      "全部价格优先采用官方帮助中心；访问时间 2026-12-21 01:50–02:20（Asia/Shanghai）。原页面可能继续变化，本地快照在 research/sources/。")
headers = ["资料", "原始 URL", "本地快照", "用途"]
widths = [36, 56, 50, 48]
hdr(ws, 3, headers, widths, fmt_hdr)
src = [
    ("DeepSeek《模型 & 价格》", "https://api-docs.deepseek.com/zh-cn/quick_start/pricing", "research/sources/deepseek/pricing.md", "官方 API 现行单价、峰谷与缓存价"),
    ("火山方舟 Agent Plan 套餐概览", "https://docs.volcengine.com/docs/ark/agent-plan-personal-plan-overview?lang=zh", "research/sources/volcengine/agent-plan-personal-plan-overview.md", "档位、AFP、5h/周额度、限制"),
    ("火山方舟 Agent Plan AFP 规则", "https://docs.volcengine.com/docs/ark/agent-plan-personal-afp-credits-billing-rules?lang=zh", "research/sources/volcengine/agent-plan-personal-afp-credits-billing-rules.md", "DeepSeek 系数 0.75/5.5"),
    ("火山方舟 Agent/Coding Plan 模型折扣", "https://docs.volcengine.com/docs/ark/agent-plan-personal-model-discount?lang=zh", "research/sources/volcengine/agent-plan-personal-model-discount.md", "1214 至 2027-01-31、长期系数 1.25"),
    ("火山方舟 Agent Plan 首两月 2.5 折", "https://docs.volcengine.com/docs/ark/agent-plan-personal-universal-promotion?lang=zh", "research/sources/volcengine/agent-plan-personal-universal-promotion.md", "Small 9.9、Medium 49.9"),
    ("火山方舟 Coding Plan 概览", "https://docs.volcengine.com/docs/ark/coding-plan-personal-plan-overview?lang=zh", "research/sources/volcengine/coding-plan-personal-plan-overview.md", "Coding Plan 按请求次数，不是 token 制"),
    ("阿里百炼 Token Plan 个人版", "https://help.aliyun.com/zh/model-studio/token-plan-personal-overview", "research/sources/alibaba/token-plan-personal-overview.md", "档位、新客价、DeepSeek 模型和 5 折"),
    ("阿里百炼 Token Plan 用量与额度", "https://help.aliyun.com/zh/model-studio/token-plan-usage-quota", "research/sources/alibaba/token-plan-usage-quota.md", "Credits 计费示例"),
    ("阿里百炼 Token Plan 常见问题", "https://help.aliyun.com/zh/model-studio/token-plan-faq", "research/sources/alibaba/token-plan-faq.md", "使用限制、数据培训、并发"),
    ("阿里百炼 deepseek-v4.1-flash 价格", "https://help.aliyun.com/zh/model-studio/deepseek-v4-1-flash", "research/sources/alibaba/deepseek-v4-1-flash-model-price.md", "华北2（北京）列价"),
    ("阿里百炼 deepseek-v4-pro（含 0813）价格", "https://help.aliyun.com/zh/model-studio/deepseek-v4-pro", "research/sources/alibaba/deepseek-v4-pro-model-price.md", "V4-Pro-0813 及缓存价 ¥0.45"),
    ("阿里百炼 qwen3.6-plus 价格", "https://help.aliyun.com/zh/model-studio/qwen3-6-plus", "research/sources/alibaba/qwen3-6-plus-model-price.md", "反推 1 Credit≈¥0.01"),
    ("腾讯云 Token Plan 个人版概览", "https://cloud.tencent.com/document/product/1823/130060", "research/sources/tencent/token-plan-personal-plan-overview.txt", "档位与积分额度、限制"),
    ("腾讯云 Token Plan 积分抵扣规则", "https://cloud.tencent.com/document/product/1823/133811", "research/sources/tencent/token-plan-personal-credit-rules.txt", "20积分=¥1、DeepSeek 积分价"),
    ("腾讯云 Token Plan 限时优惠", "https://cloud.tencent.com/document/product/1823/140042", "research/sources/tencent/token-plan-personal-limited-offers.txt", "1214 三折到 12/31 12:00"),
    ("百度千帆 Token Plan 个人版", "https://cloud.baidu.com/doc/qianfan/s/Dmrabu8b6", "research/sources/baidu/token-plan-personal.txt", "首购价、积分档、限制"),
    ("百度千帆 Token Plan 企业版", "https://cloud.baidu.com/doc/qianfan/s/ymq8wwch2", "research/sources/baidu/token-plan-enterprise.html", "积分折算 token 表（用于估算）"),
    ("华为云 MaaS Token Plan 个人版", "https://support.huaweicloud.com/Token-plan-maas/tokenplan-maas-0001.html", "research/sources/huawei/token-plan-personal.txt", "档位、价格、1017、统一 token"),
    ("OpenCode Go 文档", "https://opencode.ai/docs/console/go/", "research/sources/opencode/go-docs.md", "扩展候选，美元订阅"),
    ("OpenCode Go 模型元数据（2026-12-21）", "https://opencode.ai/inference/go/v1/models", "research/sources/opencode/go-models-2026-12-21.json", "月额度与单价"),
    ("MiniMax M Plan 概览", "https://platform.minimax.cn/docs/m-plan/intro", "research/sources/minimax/m-plan-intro.md", "扩展候选，DeepSeek V4.1 Flash"),
]
for i, (name, url, local, use) in enumerate(src):
    rr = 4 + i
    ws.write(rr, 0, name, fmt_body)
    ws.write_url(rr, 1, url, fmt_link, string=url)
    ws.write(rr, 2, local, fmt_body)
    ws.write(rr, 3, use, fmt_body)
    ws.set_row(rr, 30)
ws.autofilter(3, 0, 3 + len(src), 3)
ws.freeze_panes(4, 0)


book.close()
print(OUT)

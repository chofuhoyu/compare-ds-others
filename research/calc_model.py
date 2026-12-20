#!/usr/bin/env python3
"""Pricing model behind README.md, compare.html and the spreadsheet.

All prices are CNY per 1M tokens unless noted.  The baseline workload is an
illustrative coding-agent mix, not a claim about a typical user's usage.
"""

from __future__ import annotations

from copy import deepcopy


AS_OF = "2026-12-21"
PEAK_SHARE_WEEK = 35 / 168  # Mon-Fri 09-12 and 14-18, 35 hours in a 168-hour week

# fresh (cache-miss) input, cache-hit input, output
WORKLOADS = {
    "agent80": (20 / 21 * 0.20, 20 / 21 * 0.80, 1 / 21),
    "balanced": (0.80, 0.00, 0.20),
    "input": (1.00, 0.00, 0.00),
    "output": (0.00, 0.00, 1.00),
    "cache": (0.00, 1.00, 0.00),
}

MODELS = {
    "flash": {
        "name": "DeepSeek-V4.1-Flash-1214",
        "api_name": "deepseek-flash",
        # official off-peak prices, CNY / 1M tokens
        "official_off": (1.0, 0.02, 4.0),
        # Alibaba's own public list price; its cache-hit price is CNY 0.02 too
        "ali_off": (1.0, 0.02, 4.0),
    },
    "pro": {
        "name": "DeepSeek-V4-Pro-0813",
        "api_name": "deepseek-v4-pro",
        "official_off": (4.5, 0.15, 13.5),
        # Alibaba lists CNY 0.45/M cache-hit input for v4-pro-0813
        "ali_off": (4.5, 0.45, 13.5),
    },
}


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def official_cost(model: str, weights, peak_share=PEAK_SHARE_WEEK, peak=True):
    """CNY / 1M total tokens for the official DeepSeek API."""
    off = MODELS[model]["official_off"]
    off_cost = dot(off, weights)
    if not peak:
        return off_cost
    # Every official price doubles in the peak window.
    return off_cost * (1 + peak_share)


def official_offpeak_cost(model: str, weights):
    return official_cost(model, weights, peak=False)


def official_peak_cost(model: str, weights):
    return official_cost(model, weights, peak_share=1.0)


def units_per_million(provider: str, model: str, weights,
                      peak_share=PEAK_SHARE_WEEK, current=True):
    """Quota units consumed by 1M total tokens at the given mix.

    `current=False` drops limited-time model discounts and the Alibaba
    off-peak credit discount, which is the conservative long-run baseline.
    Plan fees are handled by the caller.
    """
    if provider == "volc":
        if model == "flash":
            coefficient = 0.75 if current else 1.25
        else:
            coefficient = 5.5
        # AFP = (input * coefficient + output * coefficient) / 10,000.
        # Both input columns use the same coefficient.
        return coefficient * 100

    if provider == "ali":
        off = MODELS[model]["ali_off"]
        if current:
            # 1 Credit ~= CNY 0.01 of list value from the worked example;
            # DeepSeek's current off-peak offer halves Credits consumed.
            c_off = tuple(x * 50 for x in off)
            c_peak = tuple(x * 200 for x in off)
        else:
            c_off = tuple(x * 100 for x in off)
            c_peak = tuple(x * 200 for x in off)
        return (1 - peak_share) * dot(c_off, weights) + peak_share * dot(c_peak, weights)

    if provider == "tencent":
        if model == "flash" and current:
            # DeepSeek-V4.1-Flash-1214 limited offer, 2026-12-15 to 12-31 12:00
            # Credits per 1M tokens, off-peak and peak.
            c_off = (6, 0.12, 24)
            c_peak = (12, 0.24, 48)
        else:
            off = MODELS[model]["official_off"]
            # Tencent: 20 Credits = CNY 1; list price = CNY price * 20 credits.
            c_off = tuple(x * 20 for x in off)
            c_peak = tuple(x * 40 for x in off)
        return (1 - peak_share) * dot(c_off, weights) + peak_share * dot(c_peak, weights)

    if provider == "baidu":
        # Baidu personal page does not publish a complete table. These rates
        # are from the current Baidu "Token Plan 企业版" table and match its
        # format; treat the individual plan numbers as an estimate.
        if model == "flash":  # DeepSeek-V4.1-Flash-1017 only
            rates = (5120, 256000, 1280)  # tokens represented by 1 point
        else:
            rates = (1138, 34133, 379)
        return sum(w * 1e6 / rate for w, rate in zip(weights, rates))

    if provider == "huawei":
        # Unified tokens: no input/output/cache distinction, flash-1017 only.
        return 1.0

    raise ValueError(provider)


# Plan tiers. promo_price is for the first purchase / first two months only;
# promo_quota includes a first-month bonus where one is published.
TIERS = [
    # Volcengine ModelArk Agent Plan
    dict(id="volc-small", provider="volc", product="火山方舟 Agent Plan", tier="Small",
         price=40, quota=20000, unit="AFP", promo_price=9.9, promo_quota=20000,
         promo_note="新购首两个月 2.5 折；每人限一次"),
    dict(id="volc-medium", provider="volc", product="火山方舟 Agent Plan", tier="Medium",
         price=200, quota=100000, unit="AFP", promo_price=49.9, promo_quota=100000,
         promo_note="新购首两个月 2.5 折；每人限一次"),
    dict(id="volc-large", provider="volc", product="火山方舟 Agent Plan", tier="Large",
         price=500, quota=250000, unit="AFP"),
    dict(id="volc-max", provider="volc", product="火山方舟 Agent Plan", tier="Max",
         price=1000, quota=500000, unit="AFP"),
    # Alibaba Cloud Bailian Token Plan personal edition
    dict(id="ali-lite", provider="ali", product="阿里云百炼 Token Plan", tier="Lite",
         price=39, quota=20000, unit="Credits", promo_price=19.5, promo_quota=20000,
         promo_note="新用户限时价，至 2027-01-01 00:00"),
    dict(id="ali-essential", provider="ali", product="阿里云百炼 Token Plan", tier="Essential",
         price=79, quota=45000, unit="Credits", promo_price=39.5, promo_quota=45000,
         promo_note="新用户限时价，至 2027-01-01 00:00"),
    dict(id="ali-standard", provider="ali", product="阿里云百炼 Token Plan", tier="Standard",
         price=139, quota=80000, unit="Credits"),
    dict(id="ali-pro", provider="ali", product="阿里云百炼 Token Plan", tier="Pro",
         price=312, quota=200000, unit="Credits"),
    # Tencent Cloud TokenHub general Token Plan
    dict(id="tc-lite", provider="tencent", product="腾讯云 Token Plan", tier="Lite",
         price=39, quota=780, unit="积分"),
    dict(id="tc-standard", provider="tencent", product="腾讯云 Token Plan", tier="Standard",
         price=99, quota=1980, unit="积分"),
    dict(id="tc-pro", provider="tencent", product="腾讯云 Token Plan", tier="Pro",
         price=299, quota=5980, unit="积分"),
    dict(id="tc-max", provider="tencent", product="腾讯云 Token Plan", tier="Max",
         price=599, quota=11980, unit="积分"),
    # Baidu Qianfan Token Plan (points system)
    dict(id="bd-mini", provider="baidu", product="百度千帆 Token Plan（估算）", tier="Mini",
         price=9.9, quota=1400, unit="积分", promo_price=4.9, promo_quota=1400,
         promo_note="首购 5 折，至 2026-12-21 23:59"),
    dict(id="bd-lite", provider="baidu", product="百度千帆 Token Plan（估算）", tier="Lite",
         price=39, quota=11500, unit="积分", promo_price=19.9, promo_quota=11500,
         promo_note="首购 5 折，至 2026-12-21 23:59"),
    dict(id="bd-standard", provider="baidu", product="百度千帆 Token Plan（估算）", tier="Standard",
         price=100, quota=22000, unit="积分", promo_price=49.9, promo_quota=23760,
         promo_note="首购 5 折 + 首月加赠 1,760，至 2026-12-21 23:59"),
    dict(id="bd-pro", provider="baidu", product="百度千帆 Token Plan（估算）", tier="Pro",
         price=200, quota=45000, unit="积分", promo_price=99.9, promo_quota=49500,
         promo_note="首购 5 折 + 首月加赠 4,500，至 2026-12-21 23:59"),
    dict(id="bd-max", provider="baidu", product="百度千帆 Token Plan（估算）", tier="Max",
         price=600, quota=165000, unit="积分", promo_price=299.9, promo_quota=184800,
         promo_note="首购 5 折 + 首月加赠 19,800，至 2026-12-21 23:59"),
    # Huawei Cloud MaaS Token Plan (uniform tokens, flash-1017 only)
    dict(id="hw-lite", provider="huawei", product="华为云 MaaS Token Plan", tier="Lite",
         price=59, quota=50, unit="M tokens"),
    dict(id="hw-standard", provider="huawei", product="华为云 MaaS Token Plan", tier="Standard",
         price=149, quota=130, unit="M tokens"),
    dict(id="hw-pro", provider="huawei", product="华为云 MaaS Token Plan", tier="Pro",
         price=399, quota=380, unit="M tokens"),
    dict(id="hw-max", provider="huawei", product="华为云 MaaS Token Plan", tier="Max",
         price=799, quota=880, unit="M tokens"),
]

PROVIDERS = {
    "volc": dict(name="火山方舟 Agent Plan", confidence="公开系数，可直接换算",
                 version={"flash": "V4.1-Flash-1214", "pro": "V4-Pro-0813"}),
    "ali": dict(name="阿里云百炼 Token Plan", confidence="按官方示例反推 1 Credit≈¥0.01 目录值",
                version={"flash": "V4.1-Flash-1214", "pro": "V4-Pro-0813"}),
    "tencent": dict(name="腾讯云 Token Plan", confidence="公开积分抵扣表",
                    version={"flash": "V4.1-Flash-1214", "pro": "V4-Pro-0813"}),
    "baidu": dict(name="百度千帆 Token Plan", confidence="个人版抵扣表未完整公布；采用企业版公开表估算",
                  version={"flash": "V4.1-Flash-1017", "pro": "V4-Pro-0813"}),
    "huawei": dict(name="华为云 MaaS Token Plan", confidence="公开统一 token 规则",
                   version={"flash": "V4.1-Flash-1017"}),
}


def compute_rows(model: str, weights, peak_share=PEAK_SHARE_WEEK):
    """Return every tier x pricing scenario for one model.

    scenario:
      current_no_new   base plan price, active model discount, new-user fee off
      current_with_new base fee replaced by first-purchase price/quota
      conservative     no limited-time model discount, no new-user fee
    """
    result = []
    for t in TIERS:
        if model == "pro" and t["provider"] == "huawei":
            continue
        versions = PROVIDERS[t["provider"]]["version"]
        version = versions.get(model, versions.get("flash", ""))
        for scenario in ("current_no_new", "current_with_new", "conservative"):
            current = scenario != "conservative"
            if scenario == "current_with_new" and "promo_price" not in t:
                continue
            price = t.get("promo_price", t["price"]) if scenario == "current_with_new" else t["price"]
            quota = t.get("promo_quota", t["quota"]) if scenario == "current_with_new" else t["quota"]
            if t["provider"] == "tencent" and scenario == "current_with_new":
                continue
            units = units_per_million(t["provider"], model, weights, peak_share, current=current)
            cost = price / quota * units
            cap = quota / units
            ref = official_cost(model, weights, peak_share)
            result.append({
                "model": model,
                "model_name": MODELS[model]["name"],
                "provider": t["provider"],
                "product": t["product"],
                "tier": t["tier"],
                "version_seen": version,
                "scenario": scenario,
                "price": price,
                "quota": quota,
                "unit": t["unit"],
                "units_per_m": units,
                "cost_per_m": cost,
                "official_per_m": ref,
                "ratio_to_official_pct": 100 * cost / ref,
                "capacity_m": cap,
                "breakeven_utilization_pct": 100 * price / (cap * ref),
                "confidence": PROVIDERS[t["provider"]]["confidence"],
            })
    return result


if __name__ == "__main__":
    w = WORKLOADS["agent80"]
    flash = compute_rows("flash", w)
    assert abs(official_cost("flash", w) - 0.4787301587) < 1e-9
    assert abs(official_cost("pro", w) - 1.9505952381) < 1e-9
    lite = next(r for r in flash if r["tier"] == "Lite" and r["provider"] == "ali"
                and r["scenario"] == "current_no_new")
    assert abs(lite["cost_per_m"] - 0.0627714286) < 1e-9
    volc_small = next(r for r in flash if r["tier"] == "Small" and r["provider"] == "volc"
                      and r["scenario"] == "current_no_new")
    assert abs(volc_small["cost_per_m"] - 0.15) < 1e-12
    print(f"AS_OF {AS_OF}: flash official {official_cost('flash', w):.4f} CNY/M, pro official {official_cost('pro', w):.4f} CNY/M")
    print("assertions passed")

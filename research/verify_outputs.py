#!/usr/bin/env python3
"""Small regression check for the generated comparison artifacts."""

from pathlib import Path
import sys

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "research"))
import calc_model as cm  # noqa: E402


def by(rows, provider, tier, scenario):
    return next(r for r in rows if r["provider"] == provider and r["tier"] == tier
                and r["scenario"] == scenario)


flash = cm.compute_rows("flash", cm.WORKLOADS["agent80"])
pro = cm.compute_rows("pro", cm.WORKLOADS["agent80"])

assert abs(cm.official_cost("flash", cm.WORKLOADS["agent80"]) - 0.4787301587) < 1e-9
assert abs(cm.official_cost("pro", cm.WORKLOADS["agent80"]) - 1.9505952381) < 1e-9
assert abs(by(flash, "ali", "Lite", "current_no_new")["cost_per_m"] - 0.0627714286) < 1e-9
assert abs(by(pro, "ali", "Lite", "current_no_new")["cost_per_m"] - 0.2919776786) < 1e-9
assert abs(by(flash, "volc", "Small", "current_no_new")["cost_per_m"] - 0.15) < 1e-12
assert abs(by(flash, "ali", "Essential", "current_with_new")["cost_per_m"] - 0.0282560847) < 1e-9
assert abs(by(flash, "ali", "Lite", "conservative")["cost_per_m"] - 0.0933523810) < 1e-9
assert abs(by(flash, "tencent", "Lite", "current_no_new")["cost_per_m"] - 0.1436190476) < 1e-9
assert abs(by(flash, "tencent", "Lite", "conservative")["cost_per_m"] - 0.4787301587) < 1e-9
assert by(flash, "huawei", "Lite", "current_no_new")["breakeven_utilization_pct"] > 100

wb = load_workbook(ROOT / "deepseek-vs-token-plans.xlsx", data_only=True)
assert wb.sheetnames == ["先看结论", "官方API", "套餐目录", "用完对比", "计算假设", "来源"]
assert wb["用完对比"].max_row >= 90
assert "0.0628" in wb["先看结论"]["C5"].value
assert "1.95" in wb["计算假设"]["A24"].value

html = (ROOT / "compare.html").read_text(encoding="utf-8")
assert "const DATA = " in html
assert "官方 API" in html and "回本线" in html
assert "official-big" in html and "result-body" in html
assert "__DATA__" not in html

readme = (ROOT / "README.md").read_text(encoding="utf-8")
assert "¥0.0628" in readme and "¥0.2920" in readme
assert "1.95 折" in readme and "5.1 折" not in readme

print("pricing assertions passed; workbook/html/readme checks passed")

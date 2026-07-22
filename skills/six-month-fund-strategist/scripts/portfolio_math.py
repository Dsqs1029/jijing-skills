#!/usr/bin/env python3
"""Calculate fund-portfolio weights, attribution, group exposure, and target gaps.

Input JSON schema:
{
  "total": 772.91,                  # optional; inferred from values if omitted
  "holdings": [
    {
      "name": "Example Fund",
      "value": 63.03,
      "daily_change": 6.53,         # optional
      "group": "offense",          # optional
      "target_pct": 7.0             # optional, percentage points
    }
  ]
}

Usage:
    python portfolio_math.py portfolio.json
    python portfolio_math.py portfolio.json --pretty
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any


def finite_number(value: Any, field: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field} must be a number")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{field} must be finite")
    return result


def analyze(payload: dict[str, Any]) -> dict[str, Any]:
    raw_holdings = payload.get("holdings")
    if not isinstance(raw_holdings, list) or not raw_holdings:
        raise ValueError("holdings must be a non-empty list")

    holdings: list[dict[str, Any]] = []
    for index, raw in enumerate(raw_holdings):
        if not isinstance(raw, dict):
            raise ValueError(f"holdings[{index}] must be an object")
        name = raw.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"holdings[{index}].name must be a non-empty string")
        value = finite_number(raw.get("value"), f"holdings[{index}].value")
        if value < 0:
            raise ValueError(f"holdings[{index}].value must be non-negative")
        item: dict[str, Any] = {"name": name.strip(), "value": value}
        if "daily_change" in raw:
            item["daily_change"] = finite_number(
                raw["daily_change"], f"holdings[{index}].daily_change"
            )
        if "target_pct" in raw:
            target_pct = finite_number(
                raw["target_pct"], f"holdings[{index}].target_pct"
            )
            if target_pct < 0:
                raise ValueError(f"holdings[{index}].target_pct must be non-negative")
            item["target_pct"] = target_pct
        group = raw.get("group", "unclassified")
        if not isinstance(group, str) or not group.strip():
            raise ValueError(f"holdings[{index}].group must be a non-empty string")
        item["group"] = group.strip()
        holdings.append(item)

    inferred_total = sum(item["value"] for item in holdings)
    total = finite_number(payload.get("total", inferred_total), "total")
    if total <= 0:
        raise ValueError("total must be positive")

    daily_total = sum(item.get("daily_change", 0.0) for item in holdings)
    groups: defaultdict[str, float] = defaultdict(float)
    output_holdings: list[dict[str, Any]] = []

    for item in holdings:
        weight_pct = item["value"] / total * 100.0
        groups[item["group"]] += item["value"]
        result = {
            "name": item["name"],
            "group": item["group"],
            "value": round(item["value"], 2),
            "weight_pct": round(weight_pct, 2),
        }
        if "daily_change" in item:
            contribution = (
                item["daily_change"] / daily_total * 100.0
                if daily_total != 0
                else None
            )
            result["daily_change"] = round(item["daily_change"], 2)
            result["daily_contribution_pct"] = (
                round(contribution, 2) if contribution is not None else None
            )
        if "target_pct" in item:
            target_value = total * item["target_pct"] / 100.0
            result["target_pct"] = round(item["target_pct"], 2)
            result["target_value"] = round(target_value, 2)
            result["trade_gap"] = round(target_value - item["value"], 2)
        output_holdings.append(result)

    group_output = [
        {
            "group": group,
            "value": round(value, 2),
            "weight_pct": round(value / total * 100.0, 2),
        }
        for group, value in sorted(groups.items())
    ]

    return {
        "reported_total": round(total, 2),
        "holdings_value_sum": round(inferred_total, 2),
        "unreconciled_difference": round(total - inferred_total, 2),
        "daily_change_sum": round(daily_total, 2),
        "holdings": output_holdings,
        "groups": group_output,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Path to portfolio JSON")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")
    args = parser.parse_args()

    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("top-level JSON value must be an object")
        result = analyze(payload)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    indent = 2 if args.pretty else None
    print(json.dumps(result, ensure_ascii=False, indent=indent, sort_keys=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

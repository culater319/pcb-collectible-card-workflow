#!/usr/bin/env python3
"""Estimate double-sided ENIG area and compare it with a budget.

Usage:
    python3 estimate_gold_area.py path/to/gold_area.json
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any


def positive(value: Any) -> float | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0:
        return float(value)
    return None


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 estimate_gold_area.py path/to/gold_area.json", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read JSON: {exc}", file=sys.stderr)
        return 1

    width = positive(data.get("board_width_mm"))
    height = positive(data.get("board_height_mm"))
    if not width or not height:
        print("FAIL: board_width_mm and board_height_mm must be positive", file=sys.stderr)
        return 1

    board_area = width * height
    gold_area = 0.0

    if "total_gold_area_mm2" in data:
        total = positive(data.get("total_gold_area_mm2"))
        if total is None:
            print("FAIL: total_gold_area_mm2 must be positive", file=sys.stderr)
            return 1
        gold_area += total
    else:
        for key in ("front_gold_area_mm2", "back_gold_area_mm2"):
            value = positive(data.get(key, 0))
            if value is None:
                print(f"FAIL: {key} must be a positive number when provided", file=sys.stderr)
                return 1
            gold_area += value or 0.0

    holes = data.get("holes", [])
    if not isinstance(holes, list):
        print("FAIL: holes must be a list", file=sys.stderr)
        return 1

    hole_area = 0.0
    for index, hole in enumerate(holes, start=1):
        if not isinstance(hole, dict):
            print(f"FAIL: holes[{index}] must be an object", file=sys.stderr)
            return 1
        drill = positive(hole.get("drill_diameter_mm"))
        pad = positive(hole.get("pad_diameter_mm"))
        sides = hole.get("sides", 2)
        if not drill or not pad or pad <= drill:
            print(f"FAIL: holes[{index}] needs pad diameter > drill diameter", file=sys.stderr)
            return 1
        if sides not in (1, 2):
            print(f"FAIL: holes[{index}].sides must be 1 or 2", file=sys.stderr)
            return 1
        annulus = math.pi * ((pad / 2) ** 2 - (drill / 2) ** 2)
        hole_area += annulus * sides

    total_area = gold_area + hole_area
    percent = total_area / board_area * 100
    budget = positive(data.get("budget_percent", 20)) or 20.0

    print(f"Board area: {board_area:.2f} mm2")
    print(f"Artwork gold area: {gold_area:.2f} mm2")
    print(f"Hole annular gold area: {hole_area:.2f} mm2")
    print(f"Total estimated gold area: {total_area:.2f} mm2")
    print(f"Gold ratio: {percent:.2f}% (budget {budget:.1f}%)")

    if percent > budget:
        print("WARN: estimated gold area exceeds the requested budget; verify factory rules.")
        return 1

    print("PASS: estimate is within the requested budget; factory CAM remains authoritative.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

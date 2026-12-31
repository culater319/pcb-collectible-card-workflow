#!/usr/bin/env python3
"""Validate a sanitized PCB collectible-card job manifest.

Usage:
    python3 validate_job.py path/to/job.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

VALID_ROUTES = {"color_silkscreen", "monochrome_standard", "mixed"}
VALID_SIDES = {"single", "double"}
VALID_FINISHES = {"ENIG", "HASL", "OSP", "ENIG+", "other"}


def is_positive_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0


def validate(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'")

    route = data.get("craft_route")
    if route not in VALID_ROUTES:
        errors.append(f"craft_route must be one of {sorted(VALID_ROUTES)}")

    board = data.get("board")
    if not isinstance(board, dict):
        errors.append("board object is required")
    else:
        for key in ("width_mm", "height_mm"):
            if not is_positive_number(board.get(key)):
                errors.append(f"board.{key} must be a positive number")
        if board.get("sides") not in VALID_SIDES:
            errors.append(f"board.sides must be one of {sorted(VALID_SIDES)}")

    process = data.get("process")
    if not isinstance(process, dict):
        errors.append("process object is required")
    else:
        if not str(process.get("mask_color", "")).strip():
            errors.append("process.mask_color is required")
        if process.get("surface_finish") not in VALID_FINISHES:
            errors.append(f"process.surface_finish must be one of {sorted(VALID_FINISHES)}")
        if not str(process.get("silkscreen_color", "")).strip():
            errors.append("process.silkscreen_color is required")
        budget = process.get("gold_budget_percent")
        if not is_positive_number(budget) or budget > 100:
            errors.append("process.gold_budget_percent must be between 0 and 100")

    artwork = data.get("artwork")
    if not isinstance(artwork, dict):
        errors.append("artwork object is required")
    else:
        for key in ("front_master", "back_master"):
            if not str(artwork.get(key, "")).strip():
                errors.append(f"artwork.{key} is required")
        if not isinstance(artwork.get("text_elements", []), list):
            errors.append("artwork.text_elements must be a list")

    hole = data.get("hole")
    if hole is not None:
        if not isinstance(hole, dict):
            errors.append("hole must be an object when enabled")
        elif hole.get("enabled"):
            for key in ("x_mm", "y_mm", "drill_mm", "pad_diameter_mm", "edge_distance_mm"):
                if not is_positive_number(hole.get(key)):
                    errors.append(f"hole.{key} must be a positive number")
            drill = hole.get("drill_mm")
            pad = hole.get("pad_diameter_mm")
            if is_positive_number(drill) and is_positive_number(pad) and pad <= drill:
                errors.append("hole.pad_diameter_mm must be greater than drill_mm")
            if hole.get("type") not in {"PTH", "NPTH"}:
                errors.append("hole.type must be PTH or NPTH")

    delivery = data.get("delivery")
    if delivery is not None and not isinstance(delivery, dict):
        errors.append("delivery must be an object")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 validate_job.py path/to/job.json", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read JSON: {exc}", file=sys.stderr)
        return 1

    if not isinstance(data, dict):
        print("FAIL: job JSON root must be an object", file=sys.stderr)
        return 1

    errors = validate(data)
    if errors:
        print("FAIL: job manifest validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("PASS: job manifest is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

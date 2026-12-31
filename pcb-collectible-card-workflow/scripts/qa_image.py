#!/usr/bin/env python3
"""Report image resolution and estimated DPI for a PCB card width.

Usage:
    python3 qa_image.py image.png --width-mm 80
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("image", type=Path)
    parser.add_argument("--width-mm", type=float, required=True)
    parser.add_argument("--min-dpi", type=float, default=300.0)
    args = parser.parse_args()

    if not args.image.is_file():
        print(f"FAIL: image not found: {args.image}", file=sys.stderr)
        return 1

    try:
        from PIL import Image
    except ImportError:
        print("FAIL: Pillow is required: python3 -m pip install pillow", file=sys.stderr)
        return 2

    with Image.open(args.image) as image:
        width_px, height_px = image.size
        dpi_x = width_px / (args.width_mm / 25.4)
        dpi_y = height_px / (args.width_mm * height_px / width_px / 25.4)
        file_size = args.image.stat().st_size

    print(f"File: {args.image.name}")
    print(f"Pixels: {width_px} x {height_px}")
    print(f"Estimated DPI at {args.width_mm:g} mm width: {dpi_x:.1f} x {dpi_y:.1f}")
    print(f"File size: {file_size / 1024:.1f} KiB")

    if dpi_x < args.min_dpi:
        print(f"WARN: below recommended {args.min_dpi:g} DPI; use a higher-resolution master.")
        return 1

    print("PASS: resolution meets the basic DPI threshold; inspect fine lines visually.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

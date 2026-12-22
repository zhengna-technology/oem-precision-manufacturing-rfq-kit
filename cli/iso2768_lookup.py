#!/usr/bin/env python3
"""Zero-dependency ISO 2768-1 and ISO 2768-2 general tolerance lookup CLI."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_tables() -> tuple[dict[str, Any], dict[str, Any]]:
    part1 = json.loads((DATA_DIR / "iso-2768-1-linear-tolerances.json").read_text(encoding="utf-8"))
    part2 = json.loads((DATA_DIR / "iso-2768-2-geometrical-tolerances.json").read_text(encoding="utf-8"))
    return part1, part2


def _lookup_band(bands: list[dict[str, Any]], nominal_mm: float, cls: str) -> float | None:
    for row in bands:
        if nominal_mm <= float(row["max_inclusive"]):
            val = row.get(cls)
            return None if val is None else float(val)
    last = bands[-1].get(cls)
    return None if last is None else float(last)


def lookup_iso2768(nominal_mm: float, linear_class: str = "m", geo_class: str = "K") -> dict[str, Any]:
    if nominal_mm < 0.5 or nominal_mm > 4000.0:
        raise ValueError("nominal_mm must be within 0.5 to 4000.0 mm per ISO 2768.")

    l_cls = linear_class.lower()
    g_cls = geo_class.upper()
    if l_cls not in {"f", "m", "c", "v"}:
        raise ValueError(f"Unsupported ISO 2768-1 linear class: {linear_class}")
    if g_cls not in {"H", "K", "L"}:
        raise ValueError(f"Unsupported ISO 2768-2 geometric class: {geo_class}")

    part1, part2 = load_tables()
    linear_tol = _lookup_band(part1["linear_dimensions"], nominal_mm, l_cls)
    chamfer_tol = _lookup_band(part1["external_radii_and_chamfer_heights"], nominal_mm, l_cls)
    flatness_tol = _lookup_band(part2["straightness_and_flatness"], nominal_mm, g_cls)
    perpendicularity_tol = _lookup_band(part2["perpendicularity"], nominal_mm, g_cls)
    symmetry_tol = _lookup_band(part2["symmetry"], nominal_mm, g_cls)
    runout_tol = float(part2["circular_runout"][g_cls])

    return {
        "callout": f"ISO 2768-{l_cls}{g_cls}",
        "nominal_mm": round(nominal_mm, 4),
        "linear_deviation_mm": linear_tol,
        "acceptable_range_mm": (
            [round(nominal_mm - linear_tol, 4), round(nominal_mm + linear_tol, 4)]
            if linear_tol is not None
            else None
        ),
        "external_radius_chamfer_mm": chamfer_tol,
        "straightness_flatness_mm": flatness_tol,
        "perpendicularity_mm": perpendicularity_tol,
        "symmetry_mm": symmetry_tol,
        "circular_runout_mm": runout_tol,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Look up ISO 2768-1 (f/m/c/v) and ISO 2768-2 (H/K/L) general tolerances."
    )
    parser.add_argument("--length", type=float, required=True, help="Nominal dimension in mm (0.5 - 4000)")
    parser.add_argument("--linear-class", default="m", choices=["f", "m", "c", "v"], help="ISO 2768-1 class")
    parser.add_argument("--geo-class", default="K", choices=["H", "K", "L", "h", "k", "l"], help="ISO 2768-2 class")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args()

    result = lookup_iso2768(args.length, args.linear_class, args.geo_class)
    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    lin = f"+/-{result['linear_deviation_mm']:.2f} mm" if result["linear_deviation_mm"] is not None else "Not defined"
    rng = (
        f"({result['acceptable_range_mm'][0]:.2f} - {result['acceptable_range_mm'][1]:.2f} mm)"
        if result["acceptable_range_mm"] is not None
        else ""
    )
    print(f"{result['callout']} @ {result['nominal_mm']} mm")
    print(f"  Linear tolerance          : {lin} {rng}".rstrip())
    print(f"  Broken edge / chamfer     : +/-{result['external_radius_chamfer_mm']:.2f} mm")
    print(f"  Straightness / flatness   : {result['straightness_flatness_mm']:.2f} mm")
    print(f"  Perpendicularity          : {result['perpendicularity_mm']:.2f} mm")
    print(f"  Symmetry                  : {result['symmetry_mm']:.2f} mm")
    print(f"  Circular runout           : {result['circular_runout_mm']:.2f} mm")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

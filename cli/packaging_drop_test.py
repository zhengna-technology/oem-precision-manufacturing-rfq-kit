#!/usr/bin/env python3
"""Zero-dependency ISTA 1A / ASTM D5276 export packaging drop-height & stacking compression estimator CLI."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "ista-1a-drop-test-heights.json"
GRAVITY_N_PER_KG = 9.80665


def load_schedule() -> dict[str, Any]:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def estimate_export_packaging_test(
    gross_weight_kg: float,
    stack_tiers: int = 5,
    environment_factor: float = 1.35,
) -> dict[str, Any]:
    if gross_weight_kg < 0.45 or gross_weight_kg > 68.04:
        raise ValueError("gross_weight_kg must be within [0.45, 68.04] kg (ISTA 1A scope).")
    if stack_tiers < 2 or stack_tiers > 12:
        raise ValueError("stack_tiers must be an integer between 2 and 12.")
    if not (1.0 <= environment_factor <= 2.5):
        raise ValueError("environment_factor must be between 1.0 and 2.5.")

    schedule = load_schedule()
    matched = None
    for b in schedule["brackets"]:
        if gross_weight_kg <= b["max_kg"]:
            matched = b
            break
    if matched is None:
        matched = schedule["brackets"][-1]

    tiers_above = stack_tiers - 1
    static_load_kg = tiers_above * gross_weight_kg * environment_factor
    static_load_n = static_load_kg * GRAVITY_N_PER_KG

    return {
        "standard": schedule["standard"],
        "gross_weight_kg": round(gross_weight_kg, 2),
        "weight_bracket_kg": f"{matched['min_kg']:.2f}-{matched['max_kg']:.2f} kg",
        "drop_height_cm": matched["drop_height_cm"],
        "drop_height_in": matched["drop_height_in"],
        "drop_count": 10,
        "stack_tiers": stack_tiers,
        "tiers_above_bottom": tiers_above,
        "environment_factor": environment_factor,
        "static_compression_load_kg": round(static_load_kg, 2),
        "static_compression_load_n": round(static_load_n, 1),
        "recommended_tagged_baseline_parts": 20,
        "ten_point_sequence": schedule["ten_point_sequence"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute ISTA 1A drop height & static stacking compression load.")
    parser.add_argument("--weight-kg", type=float, required=True, help="Packaged carton gross weight in kg (0.45-68.04)")
    parser.add_argument("--tiers", type=int, default=5, help="Total stacked carton tiers on pallet (default 5)")
    parser.add_argument("--env-factor", type=float, default=1.35, help="Humidity/transit safety factor (default 1.35)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    res = estimate_export_packaging_test(
        gross_weight_kg=args.weight_kg,
        stack_tiers=args.tiers,
        environment_factor=args.env_factor,
    )
    if args.json:
        print(json.dumps(res, indent=2))
        return 0

    print(f"Export Packaging Qualification Estimate ({res['standard']})")
    print(f"  Carton gross weight       : {res['gross_weight_kg']} kg ({res['weight_bracket_kg']})")
    print(f"  ISTA 1A drop height       : {res['drop_height_cm']} cm ({res['drop_height_in']} in) × 10 drops")
    print(f"  Static stacking load      : {res['static_compression_load_kg']} kg ({res['static_compression_load_n']} N)")
    print(f"  Stacking assumption       : {res['tiers_above_bottom']} cartons above × {res['environment_factor']}x factor")
    print(f"  Functional QA sample      : {res['recommended_tagged_baseline_parts']} tagged baseline parts pre/post")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

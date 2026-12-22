#!/usr/bin/env python3
"""Zero-dependency progressive die stamping press tonnage estimator CLI."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "stamping-alloy-shear-strength.json"
GRAVITY_KN_PER_METRIC_TON = 9.80665


def load_alloys() -> dict[str, dict[str, Any]]:
    raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return {item["code"]: item for item in raw["alloys"]}


def recommend_press_tier(recommended_tons: float) -> str:
    if recommended_tons <= 25:
        return "25T - 45T High-Speed Progressive Press"
    if recommended_tons <= 125:
        return "60T - 125T Precision Progressive Press"
    if recommended_tons <= 250:
        return "160T - 250T Medium-Heavy Stamping Press"
    if recommended_tons <= 400:
        return "315T - 400T Closed-Frame Double-Crank Press"
    if recommended_tons <= 630:
        return "500T - 630T Heavy Closed-Frame Double-Crank Press"
    return "Exceeds 630T single-press envelope (split stations or evaluate heavier transfer line)"


def estimate_stamping_tonnage(
    alloy_code: str,
    cut_perimeter_mm: float,
    thickness_mm: float,
    shear_factor: float = 1.0,
    stripping_pct: float = 0.12,
    safety_factor: float = 1.25,
) -> dict[str, Any]:
    if cut_perimeter_mm <= 0:
        raise ValueError("cut_perimeter_mm must be positive.")
    if thickness_mm <= 0 or thickness_mm > 12.0:
        raise ValueError("thickness_mm must be within (0, 12.0] mm.")
    if not (0.5 <= shear_factor <= 1.0):
        raise ValueError("shear_factor must be between 0.50 (stepped/angled shear) and 1.00 (flat punch).")
    if not (0.0 <= stripping_pct <= 0.35):
        raise ValueError("stripping_pct must be between 0.0 and 0.35.")
    if not (1.0 <= safety_factor <= 2.0):
        raise ValueError("safety_factor must be between 1.0 and 2.0.")

    alloys = load_alloys()
    key = alloy_code.upper()
    if key not in alloys:
        raise ValueError(f"Unsupported alloy code '{alloy_code}'. Valid codes: {', '.join(sorted(alloys))}")

    alloy = alloys[key]
    shear_mpa = float(alloy["shear_mpa_typical"])
    # Area (mm^2) * Stress (N/mm^2) = Force (N) -> / 1000 = kN
    cutting_kn = (cut_perimeter_mm * thickness_mm * shear_mpa * shear_factor) / 1000.0
    cutting_tons = cutting_kn / GRAVITY_KN_PER_METRIC_TON
    stripping_tons = cutting_tons * stripping_pct
    raw_total_tons = cutting_tons + stripping_tons
    recommended_tons = raw_total_tons * safety_factor

    return {
        "alloy_code": key,
        "alloy_name": alloy["name"],
        "shear_strength_mpa_nominal": shear_mpa,
        "cut_perimeter_mm": round(cut_perimeter_mm, 3),
        "thickness_mm": round(thickness_mm, 3),
        "shear_factor": shear_factor,
        "stripping_allowance_pct": round(stripping_pct * 100, 1),
        "safety_factor": safety_factor,
        "cutting_force_kn": round(cutting_kn, 2),
        "cutting_force_metric_tons": round(cutting_tons, 2),
        "stripping_force_metric_tons": round(stripping_tons, 2),
        "total_work_force_metric_tons": round(raw_total_tons, 2),
        "recommended_press_tonnage_metric_tons": round(recommended_tons, 1),
        "recommended_press_tier": recommend_press_tier(recommended_tons),
    }


def main() -> int:
    alloys = load_alloys()
    parser = argparse.ArgumentParser(description="Estimate progressive die stamping press tonnage (Metric Tons).")
    parser.add_argument("--alloy", required=True, choices=sorted(alloys), help="Alloy code")
    parser.add_argument("--perimeter", type=float, required=True, help="Total simultaneous cut perimeter in mm")
    parser.add_argument("--thickness", type=float, required=True, help="Sheet / strip thickness in mm")
    parser.add_argument("--shear-factor", type=float, default=1.0, help="1.0 flat punches, 0.70 stepped/angled shear")
    parser.add_argument("--stripping-pct", type=float, default=0.12, help="Stripping allowance fraction (default 0.12)")
    parser.add_argument("--safety-factor", type=float, default=1.25, help="Press headroom factor (default 1.25)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    res = estimate_stamping_tonnage(
        alloy_code=args.alloy,
        cut_perimeter_mm=args.perimeter,
        thickness_mm=args.thickness,
        shear_factor=args.shear_factor,
        stripping_pct=args.stripping_pct,
        safety_factor=args.safety_factor,
    )
    if args.json:
        print(json.dumps(res, indent=2))
        return 0

    print(f"Stamping Tonnage Estimate — {res['alloy_name']}")
    print(f"  Cut perimeter × thickness : {res['cut_perimeter_mm']} mm × {res['thickness_mm']} mm")
    print(f"  Nominal shear strength    : {res['shear_strength_mpa_nominal']} MPa")
    print(f"  Cutting force             : {res['cutting_force_kn']} kN ({res['cutting_force_metric_tons']} T)")
    print(f"  Stripping allowance       : {res['stripping_force_metric_tons']} T ({res['stripping_allowance_pct']}%)")
    print(f"  Recommended press (×{res['safety_factor']}) : {res['recommended_press_tonnage_metric_tons']} T")
    print(f"  Suggested press tier      : {res['recommended_press_tier']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

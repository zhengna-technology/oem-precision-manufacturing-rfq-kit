#!/usr/bin/env python3
"""Zero-dependency progressive die strip layout & material utilization calculator CLI."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "metal-densities-and-strip-allowances.json"


def load_materials() -> dict[str, dict[str, Any]]:
    raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return {item["code"]: item for item in raw["materials"]}


def estimate_strip_utilization(
    part_area_mm2: float,
    strip_width_mm: float,
    pitch_mm: float,
    thickness_mm: float,
    alloy_code: str = "CARBON_STEEL",
    parts_per_pitch: int = 1,
) -> dict[str, Any]:
    if part_area_mm2 <= 0 or strip_width_mm <= 0 or pitch_mm <= 0 or thickness_mm <= 0:
        raise ValueError("part_area_mm2, strip_width_mm, pitch_mm, and thickness_mm must be positive.")
    if parts_per_pitch < 1 or parts_per_pitch > 16:
        raise ValueError("parts_per_pitch must be between 1 and 16.")

    gross_area_per_part_mm2 = (strip_width_mm * pitch_mm) / parts_per_pitch
    if part_area_mm2 > gross_area_per_part_mm2:
        raise ValueError("part_area_mm2 cannot exceed gross strip area per part (strip_width * pitch / parts_per_pitch).")

    materials = load_materials()
    key = alloy_code.upper()
    if key not in materials:
        raise ValueError(f"Unsupported alloy code '{alloy_code}'. Valid codes: {', '.join(sorted(materials))}")

    mat = materials[key]
    density = float(mat["density_g_cm3"])

    utilization_pct = (part_area_mm2 / gross_area_per_part_mm2) * 100.0
    scrap_pct = 100.0 - utilization_pct

    # Volume (mm^3) * density (g/cm^3) / 1000 = grams per piece -> == kg per 1000 pieces!
    net_kg_per_1k = (part_area_mm2 * thickness_mm * density) / 1000.0
    gross_kg_per_1k = (gross_area_per_part_mm2 * thickness_mm * density) / 1000.0
    scrap_kg_per_1k = gross_kg_per_1k - net_kg_per_1k

    if utilization_pct < 45.0:
        dfm_note = "Low yield (<45%): evaluate angled nesting, 2-out mirrored LH/RH layout, or narrower slit coil."
    elif utilization_pct < 65.0:
        dfm_note = "Typical structural progressive yield (45%-65%): check grain direction vs. bend radius."
    else:
        dfm_note = "High material utilization (>=65%): verify minimum 1.2x-1.5x thickness carrier web stiffness."

    return {
        "material_code": key,
        "material_name": mat["name"],
        "density_g_cm3": density,
        "part_area_mm2": round(part_area_mm2, 2),
        "strip_width_mm": round(strip_width_mm, 2),
        "pitch_mm": round(pitch_mm, 2),
        "thickness_mm": round(thickness_mm, 3),
        "parts_per_pitch": parts_per_pitch,
        "gross_area_per_part_mm2": round(gross_area_per_part_mm2, 2),
        "material_utilization_pct": round(utilization_pct, 2),
        "skeleton_scrap_pct": round(scrap_pct, 2),
        "net_mass_kg_per_1000": round(net_kg_per_1k, 3),
        "gross_mass_kg_per_1000": round(gross_kg_per_1k, 3),
        "scrap_mass_kg_per_1000": round(scrap_kg_per_1k, 3),
        "dfm_guidance": dfm_note,
    }


def main() -> int:
    materials = load_materials()
    parser = argparse.ArgumentParser(description="Calculate progressive die strip layout material utilization and coil weight.")
    parser.add_argument("--part-area", type=float, required=True, help="Developed net flat blank area per part (mm^2)")
    parser.add_argument("--strip-width", type=float, required=True, help="Raw coil strip width (mm)")
    parser.add_argument("--pitch", type=float, required=True, help="Progression feed pitch per stroke (mm)")
    parser.add_argument("--thickness", type=float, required=True, help="Material thickness (mm)")
    parser.add_argument("--alloy", default="CARBON_STEEL", choices=sorted(materials), help="Material family code")
    parser.add_argument("--parts-per-pitch", type=int, default=1, help="Number of parts produced per progression pitch (1-out, 2-out, etc.)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    res = estimate_strip_utilization(
        part_area_mm2=args.part_area,
        strip_width_mm=args.strip_width,
        pitch_mm=args.pitch,
        thickness_mm=args.thickness,
        alloy_code=args.alloy,
        parts_per_pitch=args.parts_per_pitch,
    )
    if args.json:
        print(json.dumps(res, indent=2))
        return 0

    print(f"Strip Material Utilization — {res['material_name']}")
    print(f"  Strip width × pitch       : {res['strip_width_mm']} mm × {res['pitch_mm']} mm ({res['parts_per_pitch']}-out)")
    print(f"  Material utilization      : {res['material_utilization_pct']}% (Scrap: {res['skeleton_scrap_pct']}%)")
    print(f"  Gross coil / 1,000 pcs    : {res['gross_mass_kg_per_1000']} kg (Net: {res['net_mass_kg_per_1000']} kg | Scrap: {res['scrap_mass_kg_per_1000']} kg)")
    print(f"  DFM note                  : {res['dfm_guidance']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

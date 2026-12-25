# OEM Precision Manufacturing RFQ & Tolerance Toolkit

MIT-licensed reference datasets, zero-dependency Python CLI utilities, and engineering RFQ checklists for mechanical designers and B2B sourcing teams—covering **ISO 2768-1 / ISO 2768-2** general tolerances, **progressive die stamping press tonnage**, **strip layout material utilization**, **OEM CAD/2D drawing readiness**, and **custom spring operating-point RFQs**.

Maintained by **[Zhengna Technology](https://www.zenatc.com/)** (`Zhejiang Zhengna Technology Co., Ltd.`, est. 1990).

---

## Contents

### Reference Datasets (`data/`)
- `data/iso-2768-1-linear-tolerances.json` — Permissible deviations for untoleranced linear dimensions (`f`, `m`, `c`, `v`) and external radii / chamfer heights (`0.5–4000 mm`).
- `data/iso-2768-2-geometrical-tolerances.json` — Straightness/flatness, perpendicularity, symmetry, and circular runout limits (`H`, `K`, `L`).
- `data/stamping-alloy-shear-strength.json` — Nominal engineering handbook shear-strength ranges (`MPa`) and recommended die clearances for steel, stainless, aluminum, copper, brass, and spring steel.
- `data/metal-densities-and-strip-allowances.json` — Standard alloy densities (`g/cm³`) and progressive die carrier web margin guidelines.
- `data/ista-1a-drop-test-heights.json` — Public ISTA 1A / ASTM D5276 weight-indexed free-fall drop height brackets (`0.45–68.04 kg`) and 10-point corner-edge-face sequence.

### Python 3 CLI Utilities (`cli/`, standard library only)
- `cli/iso2768_lookup.py` — Look up ISO 2768-1 & ISO 2768-2 tolerances for any nominal dimension.
- `cli/stamping_tonnage.py` — Estimate cutting force (`kN` / metric tons), stripping allowance, and safety-factored press tonnage (`25T–630T`).
- `cli/strip_utilization.py` — Compute progressive die strip material utilization (`%`), skeleton scrap (`%`), and gross/net/scrap coil mass per `1,000` parts (`kg`).
- `cli/packaging_drop_test.py` — Compute ISTA 1A 10-point drop height (`cm`/`in`) and static ocean-freight stacking compression load (`kg`/`N`).

### Engineering Checklists (`checklists/`)
- `checklists/oem-rfq-drawing-checklist.md` — 12-point pre-quote CAD, GD&T, material, plating, and PPAP readiness checklist.
- `checklists/custom-spring-load-working-height-checklist.md` — 11-point spring RFQ checklist (`F1/L1`, `F2/L2`, `M1/A1`, preload, datums, and FAI aligned with `ISO 26909:2009` & `ISO 16249:2013`).

## Quick Start (Python 3.9+, Zero External Dependencies)

```bash
# 1. ISO 2768-mK / fH lookup
python cli/iso2768_lookup.py --length 25 --linear-class m --geo-class K
python cli/iso2768_lookup.py --length 85 --linear-class f --geo-class H --json

# 2. Progressive stamping press tonnage estimate (SUS304, 240 mm perimeter, 1.5 mm thick)
python cli/stamping_tonnage.py --alloy SUS304 --perimeter 240 --thickness 1.5

# 3. Strip layout material utilization & coil weight (C11000 copper, 2-out)
python cli/strip_utilization.py --part-area 1500 --strip-width 90 --pitch 50 --thickness 2.0 --alloy COPPER_C11000 --parts-per-pitch 2

# 4. ISTA 1A export packaging drop height & ocean stacking compression load (12 kg carton, 5-tier stack)
python cli/packaging_drop_test.py --weight-kg 12.0 --tiers 5 --env-factor 1.35
```

Run the complete unit test suite:

```bash
python -m unittest discover -s tests -v
```

## Interactive Browser Tools (No Install Required)

- [ISO 2768-mK / fH Tolerance Calculator](https://www.zenatc.com/tools/iso-2768-tolerance-calculator/)
- [Progressive Stamping Press Tonnage Calculator](https://www.zenatc.com/tools/stamping-tonnage-calculator/)
- [Strip Layout & Material Utilization Calculator](https://www.zenatc.com/tools/strip-material-utilization-calculator/)
- [Manufacturing Process Selector (CNC vs. Swiss vs. Stamping vs. Insert Molding)](https://www.zenatc.com/tools/manufacturing-process-selector/)
- [OEM RFQ Drawing & DFM Readiness Checklist](https://www.zenatc.com/tools/oem-rfq-drawing-checklist/)
- [ISTA 1A Export Packaging Drop-Test & Stacking Compression Calculator](https://www.zenatc.com/tools/export-packaging-drop-test-calculator/)
- [Custom Spring Load, Working Height and Rate RFQ Guide](https://www.zenatc.com/resources/custom-spring-load-working-height-rate-rfq-guide/)

## Maintainer Entity

- **Organization**: Zhejiang Zhengna Technology Co., Ltd. ([https://www.zenatc.com/](https://www.zenatc.com/))
- **Certifications**: TÜV Saarland IATF 16949:2016 (`DB01106`), ISO 9001:2015 (`38123Q00044R153`), ISO 14001:2015 (`114226E02756R010`), ISO 45001:2018 (`38124S0028R0M`), GB/T 24067 / ISO 14067 Product Carbon Footprint (`26111000008`)
- **Engineering RFQ Desk**: `sales@zenatc.com` ([Upload CAD / Request Quote](https://www.zenatc.com/rfq/))

## License

[MIT License](./LICENSE)

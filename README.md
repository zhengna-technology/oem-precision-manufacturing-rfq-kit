# OEM Precision Manufacturing RFQ & Tolerance Toolkit

MIT-licensed reference datasets, zero-dependency Python CLI, and engineering RFQ checklists for mechanical designers and B2B sourcing teams—covering **ISO 2768-1 / ISO 2768-2** general tolerances, **OEM CAD/2D drawing readiness**, and **custom spring operating-point RFQs**.

Maintained by **[Zhengna Technology](https://www.zenatc.com/)** (`Zhejiang Zhengna Technology Co., Ltd.`, est. 1990).

---

## Contents

- `data/iso-2768-1-linear-tolerances.json` — Standardized permissible deviations for untoleranced linear dimensions (`f`, `m`, `c`, `v`) and broken edges/external radii (`0.5–4000 mm`).
- `data/iso-2768-2-geometrical-tolerances.json` — Straightness/flatness, perpendicularity, symmetry, and circular runout limits (`H`, `K`, `L`).
- `cli/iso2768_lookup.py` — Zero-dependency Python 3 CLI and importable module for quick tolerance lookups.
- `checklists/oem-rfq-drawing-checklist.md` — 12-point pre-quote CAD, GD&T, material, plating, and PPAP readiness checklist.
- `checklists/custom-spring-load-working-height-checklist.md` — 11-point spring RFQ checklist (`F1/L1`, `F2/L2`, `M1/A1`, preload, datums, and FAI aligned with `ISO 26909:2009` & `ISO 16249:2013`).

## Quick Start (Python CLI)

Requires Python 3.9+ (standard library only, no external dependencies):

```bash
# Look up ISO 2768-mK for a 25 mm nominal dimension
python cli/iso2768_lookup.py --length 25 --linear-class m --geo-class K

# Look up ISO 2768-fH in JSON format for CAD/DFM automation scripts
python cli/iso2768_lookup.py --length 85 --linear-class f --geo-class H --json
```

Run the included unit test suite:

```bash
python -m unittest discover -s tests -v
```

## Interactive Web Utilities (No Install Required)

- [ISO 2768-mK / fH Tolerance Calculator](https://www.zenatc.com/tools/iso-2768-tolerance-calculator/)
- [OEM RFQ Drawing & DFM Readiness Checklist](https://www.zenatc.com/tools/oem-rfq-drawing-checklist/)
- [Manufacturing Process Selector (CNC vs. Swiss vs. Stamping vs. Insert Molding)](https://www.zenatc.com/tools/manufacturing-process-selector/)
- [Custom Spring Load, Working Height and Rate RFQ Guide](https://www.zenatc.com/resources/custom-spring-load-working-height-rate-rfq-guide/)

## Maintainer Entity

- **Organization**: Zhejiang Zhengna Technology Co., Ltd. ([https://www.zenatc.com/](https://www.zenatc.com/))
- **Certifications**: TÜV Saarland IATF 16949:2016 (`DB01106`), ISO 9001:2015 (`38123Q00044R153`), ISO 14001:2015 (`114226E02756R010`), ISO 45001:2018 (`38124S0028R0M`), GB/T 24067 / ISO 14067 Product Carbon Footprint (`26111000008`)
- **Engineering RFQ Desk**: `sales@zenatc.com` ([Upload CAD / Request Quote](https://www.zenatc.com/rfq/))

## License

[MIT License](./LICENSE)

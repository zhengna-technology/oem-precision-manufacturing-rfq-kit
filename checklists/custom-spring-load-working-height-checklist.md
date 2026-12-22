# Custom Spring Load, Working Height & Rate RFQ Checklist

A structured 11-point specification checklist for compression, extension, and torsion spring RFQs, aligned with `ISO 26909:2009` (Springs — Vocabulary) and `ISO 16249:2013` (Springs — Symbols).

Full engineering guide: [Custom Spring Load, Working Height and Rate RFQ Guide](https://www.zenatc.com/resources/custom-spring-load-working-height-rate-rfq-guide/)

## Spring Operating-Point Quick Matrix

| Spring Type | Controlled Operating Inputs | Ambiguities to Remove on Drawing |
| :--- | :--- | :--- |
| **Compression** | Force `F1` at height `L1` and `F2` at `L2`, free height datum, load direction | Whether height uses ground ends, bearing faces, or assembly retainers |
| **Extension** | Load at specified lengths, attachment geometry, initial-tension requirement | Whether length is measured over hooks, centre-to-centre, or between fixtures |
| **Torsion** | Moment `M1` at angle `A1` and `M2` at `A2`, leg orientation, winding direction | Which leg moves, viewing direction, and zero-angle reference datum |
| **Nonlinear / Complex** | Controlled force-deflection curve, range, conditioning, and sampling rule | Misapplying a single nominal rate across the full travel |

## 11-Point Custom Spring RFQ Checklist

1. **Assembly Function**: State what the spring does, mating interfaces, action direction, and failure consequence.
2. **Spring Type or Envelope**: Name the spring type if controlled, or provide packaging envelope and interface constraints if open to supplier proposal.
3. **Controlled Files**: Supply latest `2D` drawing + `3D` CAD revision and state which governs.
4. **Datums & Spring State**: Define free state, installed state, preloaded state, and whether presetting or thermal conditioning precedes measurement.
5. **Two Operating Points**: Provide at least one—preferably two—force-position (`F1/L1`, `F2/L2`) or moment-angle (`M1/A1`, `M2/A2`) operating points rather than an isolated spring rate.
6. **Preload & Travel Limits**: Separate installed preload from normal working travel and limiting assembly/overload position.
7. **Geometry & Interfaces**: Define wire/strip section, end/hook/leg form, orientation, and keep-out zones separately from reference dimensions.
8. **Material & Finish Authority**: Specify approved wire/strip alloy, heat treatment, surface finish, and environmental/corrosion constraints.
9. **Cycle & Relaxation Conditions**: Define static vs. cyclic duty, mean/alternating points, temperature, target cycles, and test acceptance owner.
10. **Measurement Fixture & Rules**: Agree on fixture geometry, alignment, approach direction, dwell/speed, tolerances, rounding, and sampling plan.
11. **Release Evidence & Quantities**: Separate prototype, first-article inspection (`FAI`), and lot-release evidence alongside EAU and delivery terms.

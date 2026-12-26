# Power transmission: gears, belts, chain, shafts, bearings (A11–A15)

## Choosing a reduction
- Total ratio from `sweep_ratio` (frc-engineering-calcs). Then split it into stages using
  available COTS gearbox or pulley options. Prefer COTS gearboxes and planetary stages when they
  fit. They are faster to build and easier to repair.
- Per stage, check the input torque against the vendor's rated torque or load for that gear,
  belt or chain (cite the vendor page). With a direct-drive or stalled mechanism, peak torque is
  stall torque × upstream ratio. Current limits reduce it, but don't rely on software alone to
  protect a weak stage.

## Belts vs. chain vs. gears

| | Belts (HTD/GT2-style) | Chain (#25/#35) | Gears |
|---|---|---|---|
| Strengths | Quiet, light, no lubrication, low backlash with good tension | Tolerant of center-distance error with a tensioner, high load for size | Compact, highest stiffness, exact ratio |
| Weaknesses | Need correct center distance or a tensioner; skip under shock if under-tensioned or too narrow | Stretch over time, needs tensioning; derails if misaligned | Need precise center distance and support; heavier |
| Watch for | Teeth in mesh (wrap angle) on the small pulley | Sprocket alignment, master-link retention | Center distance from the vendor's spec, both shafts supported |

Use the vendor's center-distance calculator or published formula for the exact belt or chain
length, and cite it. Build in adjustment (slotted mount or tensioner) unless the vendor's exact
center distance is held by machined parts.

## Shafts, bearings, couplings
- Hex shaft is standard for transmitting torque in FRC. Retain every shaft axially (shaft collars,
  snap rings, or tapped ends with a bolt and washer).
- Support loaded shafts with a bearing on each side of the load where possible. A cantilevered
  shaft needs a stiffness check (beam functions).
- Bearings belong in a bore or bearing block, never carried by a fastener.
- Watch shaft torsion and twist on long shafts driving two sides (elevators, intakes). Twist can
  rack the mechanism.

## Failure modes
Belt skip (tension, too few teeth in mesh, shock load), chain derail (alignment, tension),
set-screw loosening (use positive drive: hex, keys, splines), collar slip, gear tooth failure from
an undersized stage, bearing walk-out.

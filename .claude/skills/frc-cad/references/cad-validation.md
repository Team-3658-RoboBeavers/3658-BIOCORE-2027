# CAD capability validation log

| Date | Test | Result | Evidence |
|---|---|---|---|
| 2026-12-26 | Build a parametric 2×1 tube corner gusset (6061-T6, 1/8 in, 12 × 10-32 clearance holes on the 0.5 in grid) in a 3D Builds artifact | **PASS**: built with no errors or notes | Artifact "FRC 2x1 tube corner gusset (CAD workflow test)", private to the lead programmer's claude.ai account |
| 2026-12-26 | Mass properties | **PASS**: 87 g, 32,070 mm³ vs. a hand calculation of ~86.6 g (15.6 in² × 0.125 in × 2.70 g/cm³) | Kernel output |
| 2026-12-26 | STEP export | **PASS**: AP214 exact B-rep in mm. 18 cylindrical faces = 12 holes + 6 corner rounds | `--step` output |
| 2026-12-26 | STEP round trip (re-import the exported STEP) | **PASS**: identical bounds and volume (32,070 mm³) | Kernel output |
| 2026-12-26 | DXF / SVG export for a router part | **LIMITATION**: refused unless the part is `made by laser` | Kernel error message |
| — | STEP import into Onshape | NOT TESTED (no Onshape access set up) | — |
| — | Vendor STEP import (e.g. SDS MK5i) | NOT TESTED | — |
| — | Assemblies with joints and collision checks | NOT TESTED | — |
| — | STL/3MF export for the team's printers | NOT TESTED | — |

Add a row each time a CAD capability is used for the first time or a tool version changes.

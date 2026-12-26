# CAD capability validation log

| Date | Test | Result | Evidence |
|---|---|---|---|
| 2026-12-26 | Build a parametric 2×1 tube corner gusset (6061-T6, 1/8 in, 12 × 10-32 clearance holes on the 0.5 in grid) in a 3D Builds artifact | **PASS**: built with no errors or notes | Artifact "FRC 2x1 tube corner gusset (CAD workflow test)", private to the lead programmer's claude.ai account |
| 2026-12-26 | Mass properties | **PASS**: 87 g, 32,070 mm³ vs. a hand calculation of ~86.6 g (15.6 in² × 0.125 in × 2.70 g/cm³) | Kernel output |
| 2026-12-26 | STEP export | **PASS**: AP214 exact B-rep in mm. 18 cylindrical faces = 12 holes + 6 corner rounds | `--step` output |
| 2026-12-26 | STEP round trip (re-import the exported STEP) | **PASS**: identical bounds and volume (32,070 mm³) | Kernel output |
| 2026-12-26 | DXF / SVG export for a router part | **LIMITATION**: refused unless the part is `made by laser` | Kernel error message |
| — | STEP import into Onshape | NOT TESTED (no Onshape access set up) | — |
| — | Vendor STEP import (e.g. SDS MK5i, Kraken X60) | NOT TESTED (download needs approval) | — |
| 2026-12-26 | Assembly: gusset + two 2×1×1/16 in tube stubs, fixed joints | **PASS**: built, 3 bodies | Same artifact, version "Assembly test v1" |
| 2026-12-26 | Interference check: tube deliberately placed 0.1 in into the other | **PASS (detected)**: quick check 1.6 mm overlap; exact `no_collisions` FAILS as expected. Plate resting on tubes not flagged | Kernel output |
| 2026-12-26 | Interference check after fix (butt joint) | **PASS**: `no_collisions` passes; `clearance` = 0 mm | Kernel output |
| 2026-12-26 | Tube mass | **PASS**: 35,335 mm³ vs. hand 0.359 in² × 6 in = 35,334 mm³ | Kernel output |
| 2026-12-26 | Modify parts from the assembly (gusset leg 4 → 5 in, tubes longer) | **PASS**: gusset 40,263 mm³ vs. hand 19.656 in² × 0.125 in = 40,263 mm³; clash check still passes | Kernel output |
| 2026-12-26 | Assembly STEP export | **PASS**: AP214, top product + 3 instances (NEXT_ASSEMBLY_USAGE_OCCURRENCE), 3 solid B-reps, mm | `--step` output |
| 2026-12-26 | STL export (one part) | **PASS**: binary, 2,128 triangles, mesh volume 40,267 mm³ vs. exact 40,263 (0.01%) | `--stl` output |
| 2026-12-26 | Revisions | **PASS**: v1 (4 in legs) and v2 (5 in legs) saved as separate versions with change notes | Artifact version history |
| — | 3MF export | NOT TESTED (needs a `made by print` part) | — |

Add a row each time a CAD capability is used for the first time or a tool version changes.

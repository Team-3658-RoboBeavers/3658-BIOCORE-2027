---
name: frc-manufacturing
description: FRC robot manufacturing and fabrication for Team 3658 - design for manufacturability, matching parts to the team's actual shop tools, 3D printing (material choice, orientation, infill, Bambu and Creality slicers), CNC router, laser and waterjet plate work, manual machining (mill, lathe, drill press), tube and sheet metal, fasteners, rivets and joints, tolerances and fits for bearings and shafts, quality-control checks, and part tracking. Use when making, machining, printing, sourcing-versus-making, or checking robot parts.
---

# FRC manufacturing (Team 3658)

## Shop gate: check first
Read `docs/engineering/knowledge-base/team-profile.md` for shop tools, materials on hand and skill
levels. **The team has a CNC router, 3D printers (Bambu and Creality), a manual mill and lathe, and a drill
press and bandsaw. No laser is listed.** Machine models, router work area and which materials the
router can cut (aluminum or only plastics) aren't recorded. Ask before assuming those. With a
budget under $5k and fewer than 15 students, prefer COTS parts and simple router plates over
long machining jobs.

## Rules
1. **Buy before make** when a COTS part exists and fits budget and lead time (vendor shafts,
   spacers, gussets, hex bearings). Making parts costs build-season hours.
2. **Design to the process:** every part names its process, material, stock and the critical
   dimensions that need checking. See references/dfm.md.
3. **Rules of thumb are labeled as such.** Material properties and fastener strengths come
   from cited sources (frc-engineering-calcs references) or are marked TODO: VERIFY.
4. **Safety in the shop:** eye protection, trained operator, mentor sign-off for each machine,
   no loose clothing or hair near rotating tools. The team's own shop rules override this skill.
5. **Material and cost rules** (raw-material cost accounting, any limits on custom parts) come
   from the manual (rules gate in frc-game-strategy). Mark them "per manual, TBD" until then.

## Workflow for a part
1. Process selection (references/dfm.md table) given the team's tools.
2. Drawing or CAM-ready file from frc-cad: STEP for CAM, STL/3MF for printing, DXF only from
   laser-designated parts. Every critical dimension has a tolerance.
3. Make it: process reference file.
4. **QC** (references/qc.md): measure critical dimensions, check fit with the mating part, record
   in the part log.
5. Track it: part number, revision, process, who made it, QC result, spares count
   (frc-team-operations).

## References
| Topic | File |
|---|---|
| Process selection, DFM rules, tolerances and fits | references/dfm.md |
| 3D printing | references/3d-printing.md |
| Router, laser, waterjet, mill, lathe, drill press, tube work | references/machining.md |
| Fasteners, rivets, joints, thread-locking | references/fasteners-joints.md |
| Quality control and the part log | references/qc.md |

## Related
frc-cad (files) · frc-mechanism-design (what to make) · frc-engineering-calcs (strength) ·
frc-team-operations (BOM, buying, spares)

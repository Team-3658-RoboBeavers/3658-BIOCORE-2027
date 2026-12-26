# CAD-ready parameter tables, drawings, BOM structure

## Parameter table (always produce this)

| Param | Value | Unit | Driven by | Source / status | Range to allow |
|---|---|---|---|---|---|
| plate_t | 0.125 | in | stiffness calc (frc-engineering-calcs) | calc + stock on hand? | 0.090–0.250 |
| hole_d | 0.201 | in | 10-32 free-fit clearance (#7 drill) | standard drill chart. Verify against the team's chart | — |
| hole_pitch | 0.5 | in | tube and MK5i hole grid | TODO: VERIFY against the SDS MK5i drawing (S-006 was checked only for ratios, steer, wheel, weight) | — |

Every row has a source or is marked ASSUMED or rough. The table is the single source of truth.
The CAD model, drawings and code constants (where a dimension matters to software, such as a
wheel diameter or an arm length) all follow it.

## Modeling steps (when live CAD isn't available)
Write numbered steps in the target tool's terms (sketch plane, constraints, extrude, pattern),
referencing the params by name. Say which tool and which version the steps assume. Do not invent
menu names you are not sure of. Describe the geometry and constraints instead.

## Drawings (A37)
Done in the team's main CAD. A manufacturing drawing needs: material and thickness, all
dimensions needed to make the part from a datum, hole sizes and callouts (tap or clearance),
tolerances only where they matter (bearing bores, shaft fits), quantity, revision and date.

## BOM structure (A38)
`Part number | Name | Subsystem | Qty | Make/Buy | Material or vendor + SKU | Process | Unit cost | Source link | Status`
Buy items need the vendor's SKU and a link. Use the xlsx skill for the spreadsheet. Costs come
from the vendor page on a date, labeled as such.

Part numbers: `3658-27-<subsystem>-<nnn>` (proposal; team to confirm).

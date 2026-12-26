# CAD capability validation log

| Date | Test | Result | Evidence |
|---|---|---|---|
| 2026-12-26 | Build a parametric 2×1 tube corner gusset (6061-T6, 1/8 in, 12 × 10-32 clearance holes on the 0.5 in grid) in a 3D Builds artifact | **PASS**: built with no errors or notes | Artifact "FRC 2x1 tube corner gusset (CAD workflow test)", private to the lead programmer's claude.ai account |
| 2026-12-26 | Mass properties | **PASS**: 87 g, 32,070 mm³ vs. a hand calculation of ~86.6 g (15.6 in² × 0.125 in × 2.70 g/cm³) | Kernel output |
| 2026-12-26 | STEP export | **PASS**: AP214 exact B-rep in mm. 18 cylindrical faces = 12 holes + 6 corner rounds | `--step` output |
| 2026-12-26 | STEP round trip (re-import the exported STEP) | **PASS**: identical bounds and volume (32,070 mm³) | Kernel output |
| 2026-12-26 | DXF / SVG export for a router part | **LIMITATION**: refused unless the part is `made by laser` | Kernel error message |
| — | STEP import into Onshape | NOT TESTED (not yet attempted) | — |
| 2026-12-26 | Vendor STEP import: WCP-0940 Kraken X60 + Talon FX, official WCP STEP (wcproducts.info, 15.7 MB, AP214 from SolidWorks 2022, sha256 819d2d0c…) | **PASS with warnings**: imported as 6 bodies, looks correct, built in ~7 s. Kernel warned parts of the file weren't read cleanly (bad edges on some faces; small overlaps already in the vendor file) | Kernel output; artifact version "Vendor Kraken X60 import test" |
| 2026-12-26 | Measurements of the imported motor vs. WCP's spec page [S-002] | **PASS**: 11 holes on r = 25.40 mm (2 in bolt circle) every 30°; pilot boss r = 9.525 mm (3/4 in), 4.68 mm tall vs. 4.76 spec; body 74.6 mm long vs. 75 mm; 60.1 mm dia vs. 60 mm | `--faces` on the imported body |
| 2026-12-26 | Clearance between vendor motor and a made part | **PASS**: exact `clearance` = 13.27 mm; confirmed by ray probes (nearest point diagonal at the Talon FX end's taper: √(8.8² + 10²) = 13.3 mm). Lesson: a placement estimate from the outer diameter was wrong; always measure | `--check clearance`, `--probe` |
| — | Mass of imported vendor parts | Not given: STEP has no material. Use the vendor's published weight (X60 + Talon FX 1.2 lb [S-002]) or set a material | — |
| 2026-12-26 | Assembly: gusset + two 2×1×1/16 in tube stubs, fixed joints | **PASS**: built, 3 bodies | Same artifact, version "Assembly test v1" |
| 2026-12-26 | Interference check: tube deliberately placed 0.1 in into the other | **PASS (detected)**: quick check 1.6 mm overlap; exact `no_collisions` FAILS as expected. Plate resting on tubes not flagged | Kernel output |
| 2026-12-26 | Interference check after fix (butt joint) | **PASS**: `no_collisions` passes; `clearance` = 0 mm | Kernel output |
| 2026-12-26 | Tube mass | **PASS**: 35,335 mm³ vs. hand 0.359 in² × 6 in = 35,334 mm³ | Kernel output |
| 2026-12-26 | Modify parts from the assembly (gusset leg 4 → 5 in, tubes longer) | **PASS**: gusset 40,263 mm³ vs. hand 19.656 in² × 0.125 in = 40,263 mm³; clash check still passes | Kernel output |
| 2026-12-26 | Assembly STEP export | **PASS**: AP214, top product + 3 instances (NEXT_ASSEMBLY_USAGE_OCCURRENCE), 3 solid B-reps, mm | `--step` output |
| 2026-12-26 | STL export (one part) | **PASS**: binary, 2,128 triangles, mesh volume 40,267 mm³ vs. exact 40,263 (0.01%) | `--stl` output |
| 2026-12-26 | Revisions | **PASS**: v1 (4 in legs) and v2 (5 in legs) saved as separate versions with change notes | Artifact version history |
| — | 3MF export | NOT TESTED (needs a `made by print` part) | — |
| 2026-12-26 | Onshape client offline tests (URL parsing, documented signature string, nonce rules, no key leak, GET-only) | **PASS** 6/6 | `scripts/test_onshape_client.py` |
| 2026-12-26 | Onshape live read: `whoami` (request-signature auth) and `docs` (document list) with a read-only key from user env vars | **PASS**: signed GET accepted; 20 documents listed. Key never printed | `onshape_client.py whoami`, `docs` |
| — | Onshape live Part Studio mass vs. Onshape's Mass Properties tool | NOT TESTED (waiting for a scratch Part Studio link) | — |

Add a row each time a CAD capability is used for the first time or a tool version changes.

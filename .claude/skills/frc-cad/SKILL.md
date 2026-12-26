---
name: frc-cad
description: CAD for FRC Team 3658 robots - creating real editable 3D part and assembly models, CAD-ready parameter tables, STEP/STL/3MF exports, mass properties for the weight budget, clearance and interference checks, vendor CAD import, drawings and BOM structure, and workflows for Onshape, SolidWorks and Fusion. Use when someone asks to model, draw, CAD, export, or check the fit or weight of a robot part, or to turn a mechanism design into manufacturing files. Also for how much a part or assembly weighs in CAD, center of mass from CAD, and whether parts collide.
---

# FRC CAD

Turn mechanism designs into real CAD files the team can open, check and manufacture.

## Hard rule

**Never say a model, drawing or file exists unless there is a link or a file path to it.** If
only a specification was produced, call it a "CAD-ready specification", not a model.

## What is actually available (verified 2026-12-26; re-check if tools change)

| Path | Can do | Status |
|---|---|---|
| **3D Builds artifact** (claude-artifacts server, "3D Builds" type) | Text-based parametric CAD (Partdown): parts and assemblies, params, holes, fillets, joints. Mass and volume. Clearance and collision checks. Exports **STEP** (AP214, exact B-rep, with assembly structure), STL, 3MF. Imports STEP and STL | **Verified**: parts, assembly, parameter changes, clash detection (found a planted 1.6 mm overlap), mass vs. hand calcs, STEP (part and assembly) and STL export, revisions. Vendor STEP import tested (WCP Kraken X60: features matched WCP's spec, with read warnings). 3MF not yet tested. See references/cad-validation.md |
| 3D Builds: DXF and SVG | Exported only for parts marked `made by laser` (or cut operations listed in a Build it tab) | Verified as a limitation. For router or waterjet plates, export STEP and make the DXF in Onshape or CAM |
| 3D Builds: dimensioned drawings | Not supported. Build it can export full-size PDF templates | Use Onshape drawings |
| **Onshape** (team CAD) | No connector exists. The official REST API covers parts, features, assemblies and mates, mass properties, import/export, drawings and releases, with API keys a person creates. Read-only client: `scripts/onshape_client.py` | Live auth + document list **PASS**; live mass properties NOT TESTED yet. Setup: references/onshape-setup.md |
| SolidWorks, Autodesk Fusion | Not installed on the lead laptop | Spec-only: parameter tables + modeling steps |
| Local Python CAD (CadQuery) | Not installed. Would need the team's OK to install | Not available |

The team's CAD platform is **Onshape** (team-profile.md), the source of truth for the robot. For each of the ten
CAD workflows (create, modify, assemble, constrain, import, interference, mass, export, drawings,
revisions), references/cad-integrations.md says which run automatically, which need setup and
which need a person.

## Workflow

1. **Inputs:** the mechanism design (frc-mechanism-design), its parameter table, the material,
   and how it's made. No invented vendor dimensions: use the vendor's STEP or a cited drawing.
2. **Parameter table first** (references/parameter-tables.md). Every driving dimension becomes a
   named param with units and a source. This is the deliverable when live CAD isn't possible.
3. **Model** in a 3D Builds artifact (references/3d-builds-workflow.md), or give Onshape,
   SolidWorks or Fusion modeling steps from the table.
4. **Check:** mass vs. the weight budget (frc-robot-architecture budgets.md), CG location,
   clearance and interference through the range of motion, min wall, hole positions on the team's
   grid (0.5 in pitch for 2×1 tube and MK5i mounting; TODO: VERIFY the MK5i pitch on SDS's drawing).
5. **Export:** STEP for Onshape, CAM or other CAD. STL or 3MF for 3D printing. Say which export
   was verified and which was not.
6. **Hand-off:** the team imports the STEP into **Onshape** (the team's CAD, team-profile.md) for drawings, robot
   assembly and BOM. Mark every guessed size `// rough:` in the model and in the table.

## Vendor CAD
Motors are Kraken X60 and X44 only (team policy). Use WCP's official CAD for both, and model
motor clearance and wiring access around them.
Download from the vendor's own page (SDS publishes MK5i CAD, a layout drawing and an assembly
guide on its product page). Record the source and date in docs/engineering/knowledge-base/sources.md.
3D Builds imports vendor STEP for fit and clearance checks (tested with WCP's Kraken X60 STEP,
WCP-0940). Check key features (bolt circle, pilot, length) against the vendor drawing, because
the kernel can warn that parts of a file weren't read cleanly. Mass comes from the vendor's
published weight, since a STEP carries no material.

## Explaining to students
Show which params drive the design and let students change one and rebuild. Make them check the
CAD mass against a weighed part once it exists. That calibrates their trust in CAD numbers.

## Related skills
frc-mechanism-design · frc-engineering-calcs · frc-robot-architecture (budgets) ·
frc-test-and-reliability (design review) · frc-design-reviewer agent

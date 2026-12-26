# CAD integrations: what Claude can do, what needs setup, what needs a person

Investigated 2026-12-26. Re-check when a tool, plan or connector changes.

## Legend
- **AUTO ✔**: Claude does it now, **tested** (see cad-validation.md).
- **AUTO (documented)**: the tool's official docs describe it, but we haven't tested it. Treat
  it as unproven until a validation row exists.
- **NEEDS SETUP**: possible only after an integration is set up (keys, install, connector).
- **HUMAN**: a person does it in the CAD program. Claude prepares the inputs (parameter table,
  steps, files) and checks the outputs.
- **—**: not available.

## Tools found
| Tool | How Claude reaches it | State |
|---|---|---|
| 3D Builds artifact (Partdown text CAD, local kernel) | claude-artifacts server, "3D Builds" type | Working, tested |
| Onshape (team CAD) | **No connector** (MCP registry searched 2026-12-26). The official REST API ("Onshape API Explorer", developer docs at onshape-public.github.io) authenticates with OAuth2 or **API keys**. Keys act as the user who made them; individual accounts are capped at 2 active keys; the docs list per-plan API call limits [S-015] | **Set up read-only**: live auth + document list PASS (2026-12-26); mass and writes NOT TESTED |
| Onshape in the built-in browser | User signs in to the browser pane | Possible for viewing and simple clicks. Clicking through modeling isn't a dependable automation, so treat it as HUMAN |
| SolidWorks, Autodesk Fusion | Not installed on the lead laptop. Both have desktop scripting APIs that need the program installed | — (spec-only) |
| Local Python CAD (CadQuery, build123d) | Not installed | NEEDS SETUP (install needs approval). Overlaps with 3D Builds, so not recommended |

## The ten workflows
| # | Workflow | 3D Builds | Onshape via REST API | Onshape by hand | SolidWorks / Fusion |
|---|---|---|---|---|---|
| 1 | Create parts | **AUTO ✔** parametric parts with params, sketches, holes, fillets | AUTO (documented): create Part Studio, add features as JSON (cube, sketch, cylinder examples) | HUMAN | HUMAN from parameter table |
| 2 | Modify existing parts | **AUTO ✔** edit params or features; params overridable per use in an assembly | AUTO (documented): update or delete a feature; move the rollback bar | HUMAN | HUMAN |
| 3 | Create assemblies | **AUTO ✔** `.asm` with fixed and moving joints; STEP export keeps assembly structure | AUTO (documented): create assembly, insert parts, mate connectors, mates, transforms | HUMAN | HUMAN |
| 4 | Dimensions and constraints | **AUTO ✔** as named params, formulas and joint limits. No 2D sketch constraint solver | AUTO (documented) through feature parameters and configurations | HUMAN (sketch constraints) | HUMAN |
| 5 | Import vendor CAD | **AUTO ✔** WCP Kraken X60 STEP imported, measured (bolt circle, pilot, length match WCP's spec) and clearance-checked. Expect kernel warnings on some vendor files: check key features against the vendor drawing. No mass without a material | AUTO (documented): upload a file as a blob element, translated on import | HUMAN (drag in, or Onshape's standard content / vendor public documents) | HUMAN |
| 6 | Interference check | **AUTO ✔** exact `no_collisions`, `clearance`, `min_wall`, swept motion checks | — (no interference endpoint in the API guides) | HUMAN (Onshape's assembly tools) | HUMAN |
| 7 | Mass properties | **AUTO ✔** volume and mass per part and total, matched hand calculations | AUTO (documented): Part Studio mass properties endpoint | HUMAN | HUMAN |
| 8 | Export manufacturing files | **AUTO ✔** STEP (AP214, parts and assemblies), STL. 3MF for `made by print` parts (documented). DXF/SVG **only** for `made by laser` parts | AUTO (documented): STEP, STL, Parasolid, glTF exports (async and sync endpoints) | HUMAN (DXF of a face for the router is a common Onshape workflow) | HUMAN |
| 9 | Engineering drawings | **—** no dimensioned drawings. Build it tab gives full-size PDF templates and cut files only | AUTO (documented): create drawings from templates, add notes, centerlines, datums, symbols. Dimensioning not confirmed | **HUMAN (recommended)** | HUMAN |
| 10 | Design revisions | **AUTO ✔** every save is a version with a change note; history and restore in the page | AUTO (documented): release management (revisions, release candidates, part numbers) | HUMAN (versions, branches, releases) | HUMAN (PDM) |

## Recommended team workflow (while Onshape API access is read-only)
1. **Concept and sizing:** frc-mechanism-design + frc-engineering-calcs → parameter table.
2. **Fast parametric model in 3D Builds** (automatic): parts, assembly, clash and clearance
   checks, mass vs. the weight budget.
3. **STEP → Onshape** (person imports): the robot master assembly, drawings and router DXFs live in
   Onshape, the team's CAD of record.
4. **Release:** drawings and DXFs from Onshape. 3D Builds STEP/STL/3MF for prints. A revision
   in both, noted in the part log (frc-manufacturing).

Rule: Onshape is the **source of truth** for the robot. A 3D Builds model is a design study
until it's imported and reviewed there.

## Enabling Onshape automation
Started 2026-12-26: read-only client `scripts/onshape_client.py` (GET only, request-signature
auth, endpoints from Onshape's OpenAPI spec, server `api/v17`; 6 offline tests pass). Live auth and
document listing PASS (2026-12-26); live mass properties NOT TESTED yet. Setup: references/onshape-setup.md.

Original plan:
1. A mentor creates API keys in Onshape's developer portal (individual accounts: max 2 keys) and
   stores them as environment variables on the lead laptop. Never in the repo or chat.
2. Claude writes a small client against the **API Explorer's** documented endpoints, starting
   read-only (list documents, mass properties, export STEP), with tests against a scratch document.
3. Add a validation row for each endpoint before any workflow relies on it. Write operations
   (create or modify features) only in a scratch or branched document.

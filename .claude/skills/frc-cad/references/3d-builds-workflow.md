# 3D Builds workflow (claude-artifacts)

The 3D Builds artifact type ships its own detailed instructions and language reference. **Follow
those, not this summary,** whenever they differ: they change with releases. This file records
what the team needs to know and what was observed in the 2026-12-26 test.

## How it works
- Call the claude-artifacts `guide`, then `create_from_type` for the 3D Builds type. It returns
  the current instructions, which include its safety scope.
- The design is text (Partdown) under `project/` in the artifact: params, sketches, extrudes,
  holes, fillets, assemblies with joints, and `check` lines.
- The CAD kernel runs **on the local machine** under Node 22+ (Node v24 is installed on the lead
  laptop). It is launched by a checksum-verifying script, per the type's instructions.
- Kernel files download into the session scratchpad. STEP export and STEP import need extra
  kernel pieces (`piece-4`, `piece-5`).
- The person sees only saved versions. The artifact is private until they share it.

## Observed behavior (2026-12-26 test part: 2×1 tube corner gusset)
- Params with inch units, `made by cnc_router then drill`, and holes on a grid all built without
  errors.
- Reported mass 87 g, volume 32,070 mm³. A hand calculation gave about 86.6 g. They match.
- `--step` produced AP214 exact B-rep geometry (mm). It re-imported into the kernel with identical
  bounds and volume.
- `--dxf` and `--svg` refused a router part ("needs a part that is made by laser"). Use STEP into
  CAM or Onshape for router and waterjet DXFs.
- There's no dimensioned-drawing export. Do drawings in the team's main CAD.

## Tips for FRC parts
- Write sizes in the units the team uses (inches), with explicit units on every number.
- Make every driving size a `param` with a label, so students can adjust it in the page.
- Use `// why:` for decisions (e.g. the 0.5 in hole grid) and `// rough:` for guesses.
- Use `material "6061-T6"` (or the real alloy) so mass properties feed the weight budget.
- Use `check` lines for requirements: `check clearance(a, b) >= 0.25 inch`, `check mass < 1 lb`.

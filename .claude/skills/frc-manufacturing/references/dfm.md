# Process selection and design for manufacturability

## Process selection (confirm against the team's tools in team-profile.md)
| Part type | Preferred | Fallback without that tool |
|---|---|---|
| Flat aluminum plates, gussets | CNC router or waterjet | Printed template, then drill press and bandsaw; or buy COTS gussets |
| Brackets, spacers, guards, cable guides, sensor mounts | 3D print | Hand-cut polycarbonate, COTS spacers |
| Tube frames | Tube on a pattern grid (COTS pre-drilled tube) + rivets or bolts | Drill press with a drilling jig |
| Shafts (hex or round), cut to length | Buy pre-cut / cut with a saw + deburr | — |
| Turned features (bearing bores, custom shafts) | Lathe | Redesign around COTS parts |
| Polycarbonate panels, intake plates | Router or laser (only if the laser is rated for that material; check the maker's list) | Hand cut and drill |

## DFM rules (rules of thumb; use the team's machine limits once known)
- Use one hole size and fastener size wherever possible (fewer tools, fewer spares).
- Put holes on the team's grid (0.5 in pitch for 2×1 tube and MK5i, per frc-cad) so parts
  interchange.
- Inside corners on router parts need a radius at least the cutter radius. Say which cutter
  you assumed.
- Leave material around holes: a common rule of thumb is edge distance of at least about 1.5–2×
  the hole diameter. Check with a calculation for loaded holes.
- Avoid features that need a fixture you don't have (deep pockets, holes on angled faces).
- Design adjustments in (slots, eccentric center distance, shims) because the first build won't
  be perfect.
- Mark the critical dimensions (bearing bores, shaft centers, mating holes) and leave the rest
  loose.

## Tolerances and fits
- Bearing bores and press fits depend on the bearing maker's recommended fit and on what the
  machine actually holds. **Make a test coupon first** (a plate with several bore sizes) and pick
  the size that gives the fit you want on *your* machine.
- Printed holes come out undersize. Calibrate with a test print and record the offset per
  printer and material (references/3d-printing.md).
- Record the offsets the team measures in `docs/engineering/knowledge-base/measured-data.md`
  (create it on first use).

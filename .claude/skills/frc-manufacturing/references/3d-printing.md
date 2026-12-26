# 3D printing

Slicers recorded on the lead laptop: Bambu Studio and Creality Print (team-profile.md). Printer
models, nozzle sizes and the materials on hand aren't recorded (the team has printers). Ask before assuming an enclosed printer,
a hardened nozzle or a large build volume.

## Material choice (qualitative; check the filament maker's datasheet for numbers)
| Material | Use for | Watch out for |
|---|---|---|
| PLA | Fit checks, templates, low-load brackets away from motors | Creeps under load and softens with heat |
| PETG | General brackets, guards, cable guides | Strings; less stiff than PLA |
| ABS / ASA | Parts near warm motors, outdoor-type exposure | Warps; needs an enclosure and ventilation |
| Nylon, carbon-fiber nylon | Higher-load or impact parts, gears in light duty | Absorbs moisture (dry it); CF wears brass nozzles (needs a hardened nozzle) |
| TPU | Bumpers on sensors, compliant rollers, grip | Slow to print; flexible |

## Strength by design
- Layers are the weak direction. Orient so the main load runs **along** layers, not pulling them
  apart.
- Walls (perimeters) add more strength than infill. Raise wall count before infill for loaded
  parts.
- Use heat-set inserts or captured nuts instead of threading into plastic.
- Around a bolt clamping a printed part, use a washer or spacer so the plastic doesn't creep loose.
  Re-check the torque after the first matches.
- Printed parts in a load path (gussets on a climber, gear hubs) need the same safety-factor
  check as metal: frc-engineering-calcs, with cited material data.

## Calibration (do once per printer and material; record in measured-data.md)
Hole and peg test print → hole offset; wall-thickness check; a test print of the actual
bearing-pocket fit.

## File hand-off
3MF from frc-cad for Bambu Studio and Creality (it keeps units and orientation better than STL). Save
the slicer project file with the part revision in its name.

# Weight, CG, power and cost budgets

## Weight budget
- The limit comes from the 2027 manual (cite the rule). **Do not reuse an earlier season's limit.**
- Keep a reserve for wiring, fasteners, late changes and competition fixes. Allocate it explicitly
  as a line item, not as hope. Track three columns: allocated / CAD estimate / weighed.
- Sources, from best to worst: weighed part > CAD mass properties (with correct materials) >
  vendor spec > estimate. Label each line.

| Subsystem | Allocated (kg) | CAD (kg) | Weighed (kg) | Source | Owner |
|---|---|---|---|---|---|
| Drivetrain (modules, frame, battery?) | | | | | |
| Mechanism 1 | | | | | |
| Electrical and wiring | | | | | |
| Reserve | | | | | |
| **Total vs. limit** | | | | | |

Check whether the battery and bumpers count toward the weight limit in the 2027 manual. That
changes every year.

## CG budget
- Use `frc_calcs.combined_cg` with (mass, x, y, z) for each line. Get CG height from CAD mass
  properties.
- Check the tip angle and the tipping acceleration (`static_tip_angle_rad`, `tip_acceleration_mps2`)
  in the worst case: mechanism fully extended, toward the narrowest base direction.
- Compare the tip acceleration with the drivetrain's achievable acceleration
  (traction-limited: μg). If μg > g·d/h, the robot can tip itself under hard acceleration or
  braking. Mitigate with software acceleration limits when extended (frc-java), a lower CG, or a
  wider base.

## Power and current budget
- List every motor's expected peak and continuous stator current and its current limit. Total
  supply current determines battery sag (`battery_terminal_voltage`, with *measured* battery
  resistance) and brownout risk.
- Electrical rules (breakers, PDH channels) come from the 2027 manual and the frc-electrical skill.

## Cost budget
- The legal cost limits per part and per robot come from the 2027 manual. Track spend
  vs. budget per subsystem and include spares (frc-team-operations).

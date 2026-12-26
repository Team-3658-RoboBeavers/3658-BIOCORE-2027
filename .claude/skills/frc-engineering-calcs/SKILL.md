---
name: frc-engineering-calcs
description: FRC robot engineering calculations for Team 3658 - motor and gear ratio selection, mechanism speed and torque, elevator/arm/drivetrain/shooter timing, current draw, projectile trajectories, center of gravity and tipping, beam deflection and stress, battery voltage sag, wire voltage drop, sensitivity analysis and safety factors. Use whenever a design question needs numbers ("what gear ratio", "how fast will it lift", "will it tip", "how much current", "will this tube bend"), or to check someone else's calculation. Uses tested Python scripts and sourced motor data, and separates theory from measured results. Also for "check my math", free speed, holding current, battery or breaker load estimates.
---

# FRC engineering calculations

Numbers drive design decisions, so they must be right, traceable, and honest about their limits.
Every result here is a **theoretical prediction** until the team measures it.

## Rules

1. **State assumptions first.** List every input with units and where it came from (measured,
   CAD mass properties, vendor spec with link, or ASSUMED). Never invent a spec. If a value is
   missing, use a named placeholder and say what measurement would replace it.
2. **SI internally.** Convert at the edges (`IN`, `LB`, `LBF` in the script). Check units through
   every equation (dimensional analysis).
3. **Use the tested library**, not ad-hoc math, for anything it covers:
   `scripts/frc_calcs.py` (stdlib only). Its tests are `scripts/test_frc_calcs.py`; run them
   if you change the library: `python -I <skill>/scripts/test_frc_calcs.py`.
   Import pattern:
   ```
   python -I -c "import sys; sys.path.insert(0, r'<skill>/scripts'); import frc_calcs as fc; ..."
   ```
4. **Motor data comes only from `fc.MOTORS`** (Kraken X60 and X44, the team's only motors) (each entry carries its source URL) or from a
   vendor page you read in this session and cite. To add a motor, add it with its source and a test.
   See `references/motor-data.md` for what is verified and what is still missing.
5. **Report in this order:** governing equation → inputs (units, source) → intermediate values →
   result → sensitivity (±10% on the most uncertain input, `fc.sensitivity`) → safety margin →
   model limitations → the measurement that would validate it.
6. **Never present a prediction as performance.** Say "predicted" or "theoretical". Real
   mechanisms lose speed and force to friction, battery sag, controller limits and compliance.
   Design with margin. Common FRC practice is to not plan on more than about 80% of the
   theoretical free speed. Treat that as a rule of thumb, not a law, and replace it with your own
   measured ratio once you have data.

## Team motor policy

Every motor on the 2027 robot is a **Kraken X60 or Kraken X44** (team decision 2026-12-26, robot
repo CLAUDE.md). For any motor sizing:
- Use `fc.team_motor("x60")` or `fc.team_motor("x44")` (FOC data by default). Compare both when the choice isn't
  obvious, and pick the smaller one only if it meets the requirement with margin. That saves
  weight: about 1.2 lb vs. 0.75 lb each, including the Talon FX.
- **FOC data is the default.** Every CTRE device on the robot has a 2027 Phoenix Pro license
  (team-profile.md), and FOC is a Pro feature (CTRE feature breakdown, S-013). Say which data each
  result uses. For mechanisms where losing torque would be unsafe (climber, elevator holding a
  load), also report the trapezoidal result (`foc=False`) as a degraded-mode check, e.g. if a
  replacement motor isn't licensed yet.
- Don't size with any other motor. If no Kraken configuration can meet the requirement, say so
  and suggest more motors, a different ratio, or a counterbalance. A different motor would need a
  change request.

## Which function for which question

| Question | Function(s) | Reference |
|---|---|---|
| Motor constants, current at speed, speed under load | `DCMotor.kt/kv/resistance_ohm/current/speed_at_torque`, `.gearbox(n)` | formulas.md §1 |
| Drivetrain top speed, pushing force, wheel slip | `drive_free_speed_mps`, `wheel_force_n`, `traction_limit_n` | §2 |
| Elevator / linear time to height, peak current | `simulate_linear(gravity=True)` | §3 |
| Drive time to distance | `simulate_linear(gravity=False, max_force_n=traction)` | §3 |
| Best gear ratio | `sweep_ratio(lambda r: simulate_linear(...).time_s, ratios)` | §3 |
| Arm holding torque and current | `arm_gravity_torque_nm`, `arm_hold_current_a` | §4 |
| Shooter launch speed and angle | `projectile_speed_for_target`, `projectile_angles_for_target` | §5 |
| Tipping, CG | `combined_cg`, `static_tip_angle_rad`, `tip_acceleration_mps2` | §6 |
| Tube or beam bending | `rect_tube_area_moment`, `*_deflection`, `bending_stress_pa`, `safety_factor` | §7 |
| Brownout risk, wire drop | `battery_terminal_voltage`, `wire_voltage_drop` | §8 |
| Experimental uncertainty, test design | — | uncertainty.md |

For anything not covered (belt/chain sizing, spring selection, vibration, drag on game pieces),
show the hand calculation explicitly, cite the formula's source, and flag that it is not tested
code. If it will be reused, propose adding it to the library with a test.

## Known model limits (always mention the relevant ones)

- Linear DC motor model (same as WPILib `DCMotor`): ignores temperature, controller
  current-limit dynamics, FOC versus trapezoidal differences beyond the separate data rows, and
  free-current torque loss.
- `simulate_linear`: constant battery voltage, no deceleration phase, efficiency as one factor.
  Do not use it as a motion-profile design tool. That belongs to the frc-java skill (control tuning).
- Projectile functions ignore drag, spin and Magnus lift. They are a starting point for a test
  matrix, never final shooter tables.
- Beam formulas assume small deflection, a linear-elastic material, ideal supports, and no
  buckling or local wall crushing. Use the material's published yield strength for the specific
  alloy and temper, with a source.

## Explaining to students

Show the one equation that drives the answer and why the trade-off exists (for example: a higher
ratio means more force but a lower top speed, so there is a best ratio for the distance). Ask
students to predict before you calculate, then compare. That builds engineering judgment.

## Related skills

frc-robot-architecture (requirements and trade studies use these numbers) ·
frc-test-and-reliability (turning predictions into measured validation) ·
frc-java (control tuning, SysId, simulation in robot code)

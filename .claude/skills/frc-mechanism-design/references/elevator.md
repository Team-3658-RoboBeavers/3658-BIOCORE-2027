# Elevators and linear motion (A19)

## Concepts
- **Continuous rigging:** stages move together, constant cable or belt speed. Smoother, but more
  complex rigging.
- **Cascade rigging:** each stage moves relative to the one below. Faster top stage, but higher
  load on the first stage.
- **Single stage** when the height allows. It is always simpler.
- Linear slides or bearings: COTS elevator kits or bearing blocks on tube. Check the vendor's
  load rating, cited.

## Sizing
- Carriage plus payload mass (CAD mass properties), travel, and the time target from the
  requirement.
- `sweep_ratio(lambda r: simulate_linear(motor, n, r, drum_radius, mass, travel, current_limit_a=…).time_s, ratios)`.
  The sim gives the time to reach the target, not the time to stop at it. Add margin for the
  motion profile.
- For cascade rigging, the effective mass and travel seen by the motor differ from the payload's.
  State how they were reflected.
- Holding: gravity load × drum radius / ratio gives the motor holding torque. Check the holding
  current (`arm_hold_current_a` math applies with τ = m·g·r_drum). Consider a constant-force
  spring or gas spring to cut the holding current (pneumatics-springs.md).

## Must-haves
Hard stops at both ends (they must survive full-speed impact if the software fails), a homing
sensor or limit switch, a soft limit in code, a brake mode decision, cable management that follows
the stages, and the CG check with the elevator up (budgets.md tip check).

## Failure modes
Rigging slack or skip, stage binding (racking from one-side drive or a twisted drive shaft),
bearing wear, a rope or belt failure dropping the carriage, encoder slip losing position.

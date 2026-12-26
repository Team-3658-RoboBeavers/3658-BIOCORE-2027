# Arms, wrists, linkages (A20)

## Concepts
Single pivot arm, arm + wrist, four-bar linkage (keeps the end effector orientation), telescoping
arm (arm + linear stage).

## Sizing
- Worst-case gravity torque is at horizontal: `arm_gravity_torque_nm(m, L_cg, 0)`. Include the
  game piece and the wrist. L_cg comes from CAD.
- Motor and ratio: large reductions are common. Check the holding current
  (`arm_hold_current_a`) against the current limit and motor heating for sustained holds.
- Motion time: a rotary version of the linear sim isn't in the library yet. For a first
  estimate, convert to an equivalent linear problem or do a hand calculation, and mark it as
  untested.
- Backdrive: will the arm fall when disabled? Decide on purpose: brake mode, a counterbalance
  spring, or a non-backdrivable stage. Disabled behavior must be safe for people near the robot.
- Four-bar: check the linkage over the full range for toggle (singular) positions and link
  forces (static force analysis at the worst positions).

## Must-haves
An absolute encoder on the arm output, or a homing method; hard stops; soft limits; a defined
disabled behavior; wiring through the pivot with a service loop; CG and tip check at full
extension.

## Failure modes
Gear or belt stage overload from impacts on a long lever arm, encoder slip or offset loss,
backlash causing oscillation, pivot shaft deflection, wiring fatigue at the pivot.

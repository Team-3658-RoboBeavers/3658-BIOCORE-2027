# Climbers and lifting (A21)

Only if the 2027 manual has an endgame that rewards it. The climb geometry, height and timing
rules come from the manual.

## Sizing
- The load is the full robot mass (weighed), plus a dynamic factor for jerk at engagement.
  `simulate_linear(gravity=True)` with the robot mass gives the lift time and current. Check that
  feasibility clears with margin at **low battery voltage** (run at a reduced `voltage`).
- Structure: the climb load path goes through the frame. Check every member in the path
  (stress and deflection) with a safety factor. A climber failure can drop the robot.
- Holding after the match ends: decide how the robot stays up when disabled (ratchet, brake,
  non-backdrivable stage). Check the manual for rules about this.

## Must-haves
Positive engagement detection (sensor or driver feedback), a ratchet or brake, hard stops, a
rope, strap or hook inspection routine (pit checklist), and an emergency release procedure for
the field crew if the rules allow.

## Failure modes
Hook miss and misalignment (practice plus mechanical guides), ratchet pawl failure, rope or strap
wear, frame member bending under the climb load, a battery brownout mid-climb.

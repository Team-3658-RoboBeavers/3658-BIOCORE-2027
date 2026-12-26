# Shooters and launchers (A18)

Only relevant if the 2027 game rewards launching. Decide that from the manual, not by habit.

## Concepts
Flywheel (single wheel + hood, or dual wheels), catapult or puncher (stored energy, see
pneumatics-springs.md), hooded shooter with an adjustable angle.

## Sizing chain
1. Trajectory: `projectile_angles_for_target` / `projectile_speed_for_target` give the **no-drag**
   exit speed and angle for each target distance and height (field geometry from the manual).
   Real exit speed must be higher because of drag. Use the result to set the test matrix, not
   the final values.
2. Wheel surface speed ≈ exit speed / transfer efficiency. Efficiency depends on compression and
   wheel material and **must be measured** (exit speed with a high-speed video or chronograph).
3. Flywheel motor and ratio: speed-limited. Pick a ratio that reaches the target surface speed at
   roughly 70–85% of motor free speed. That leaves headroom for voltage sag and recovery. This is
   a common rule of thumb; check it against the measured recovery time.
4. **Recovery time** between shots matters for multi-shot cycles. More flywheel inertia means
   less speed drop per shot but a slower spin-up. Measure both.

## Controls (frc-java)
Velocity closed loop with feedforward. The "at speed" tolerance gates feeding. The shot table
(distance → speed, angle) is built from **measured** test data and interpolated, never only
calculated.

## Failure modes
Wheel delamination, inconsistent compression from game-piece wear, hood backlash, flywheel
imbalance and vibration, feeding before the shooter is at speed, and battery sag changing the
shot consistency (test with a half-charged battery too).

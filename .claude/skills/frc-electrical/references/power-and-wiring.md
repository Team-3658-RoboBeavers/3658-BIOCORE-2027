# Power budget, wiring and routing

## Power budget table (one per match phase)
| Load | Bus / circuit | Count | Peak A each | Continuous A each | Current limit set (supply / stator) | Source |
|---|---|---|---|---|---|---|
Peak values come from mechanism sizing (`fc` motor model at the operating point), not stall
current. Stall current only matters for jams and is why current limits exist.

Brownout check: V_terminal = V_oc − ΣI·R (`fc.battery_terminal_voltage`). Use a **measured**
battery-plus-wiring resistance; log it per battery ID. If the predicted voltage nears the
controller's brownout threshold (TODO: VERIFY for Systemcore), reduce limits, stagger
mechanisms in software, or shorten or upsize the main power path.

## Talon FX current limits (Phoenix 6)
- `CurrentLimitsConfigs`: `StatorCurrentLimit` limits torque and heat at the motor.
  `SupplyCurrentLimit` (with `SupplyCurrentLowerLimit`) limits battery draw. Names verified in the
  Phoenix 6 26.70.0-alpha-2 jar. The repo's swerve config already sets both.
- Choose values from the mechanism's need and the power budget. Record the source. Never copy
  another robot's numbers. Writing configs to devices needs approval (repo CLAUDE.md).

## Wire sizing
1. Minimum gauge per circuit from the manual (rules gate).
2. Drop check: ΔV = I·L_round-trip·Ω/m, using `fc.awg_ohm_per_m(awg)`. Long runs to the far end of
   the robot or to a mechanism on an arm are where drop matters. Aim for a small fraction of a
   volt at peak; state the target you used.

## Wiring standards (team practice, not rules)
- **Serviceability:** you can replace any motor, controller or sensor in the pit without
  removing other mechanisms. Leave slack loops at every connector.
- **Strain relief** at every connector and where wires leave a moving part. Connectors must never
  carry cable tension.
- **Moving joints:** route through the axis of rotation where possible. Use flexible, high-strand
  wire, a cable carrier or a service loop sized for the full range of motion, and check it at
  both travel limits in CAD (frc-cad) and on the robot.
- **Polarity and color:** consistent color convention, red/black power, CAN pairs kept twisted.
- **Labels** at both ends of every cable: bus and device ID (docs/CAN-Networks.md requires CAN
  labels).
- **Protection:** grommets or edge protection where wire passes through metal; keep wire away from
  belts, chain, gears and pinch points.
- **Pull test** every crimp. Inspect connectors after every event.

## Layout
Mount the controller, radio and power-distribution device where they're visible and reachable,
protected from game-piece impacts and metal chips, and where status lights are visible during
pit checks. Keep the radio and cameras clear of large metal shielding (check the radio maker's
guidance).

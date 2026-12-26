# Test plan templates

## Common header (every test)

```
Test ID: T-<subsystem>-<n>     Requirement(s): R-0xx      Date:     Lead:
Question this test answers: <one sentence>
Prediction: <value ± band, from frc-engineering-calcs or prior data>
Pass/fail criterion: <written BEFORE testing>
Configuration: robot/prototype version, git hash, battery ID + resting voltage, game piece condition
Hazards & controls: pinch points, stored energy, projectiles, who enables, e-stop, PPE
Procedure: numbered steps
Data recorded: <signals/log keys or manual columns>, n = <repeats>
Result: mean ± SD (n), pass/fail, observations, photos/video link
Next action:
```

## §Prototype (retire a design risk fast)
- One question per prototype. For example: "does a 2-roller intake with compliant wheels acquire
  the game piece from any orientation?"
- Build the cheapest thing that answers it (wood, polycarb, a drill motor is fine *for geometry
  questions*). Use the real motor and gearing when the question is about speed or force.
- Vary one parameter at a time (compression, roller speed, angle). Record the setting for every
  trial.
- Exit: the answer, a recommended parameter range, and the remaining unknowns.

## §Performance
- Cycle time, success rate, speed, accuracy. Use robot telemetry where possible (frc-java).
- Start every series with a charged battery and record its resting voltage. Repeat with a
  half-charged battery for the parameters that matter in matches.

## §Reliability
- Run many consecutive cycles (e.g. 50–100) at match pace and log every failure with its cause.
  Report: failures / cycles, failure modes found, and any wear (loose fasteners, belt or chain
  stretch, cracked parts).
- Inspect after the run: fasteners (witness marks), belts and chain, bearings, wires at moving
  joints.

## §Integration
- Interfaces first: handoffs between mechanisms, packaging interference across the full range of
  motion, wiring through joints, CAN and power under load (brownout check).
- Software: interlocks and safe states (actuator neutral on disable or interrupt), autonomous
  fail-stopped behavior. Follow the robot repo's commissioning docs and gates.

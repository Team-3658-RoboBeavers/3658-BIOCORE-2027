# Log analysis

## Sources
| Log | What it has | Tool |
|---|---|---|
| Driver Station logs | Brownouts, comms loss, CAN %, mode changes | FRC Driver Station log viewer |
| WPILib `.wpilog` | Robot telemetry (`Telemetry.log(...)` values in this repo) | AdvantageScope |
| Phoenix `.hoot` | Talon FX, CANcoder, Pigeon signals at high rate | Phoenix Tuner X (export), AdvantageScope (TODO: VERIFY hoot support for this Phoenix version) |
| PhotonVision | Camera latency, targets | PhotonVision UI |

`SignalLogger` (Phoenix) has `start()`, `stop()`, `setPath(...)`, `enableAutoLogging(...)` in the
pinned jar. Hoot replay and full export are Pro features (CTRE feature breakdown, S-013); the team
has Pro.

## Method (match or test problem)
1. Write the question first ("why did the arm drop at 1:42?").
2. Line up the timelines: Driver Station events, robot telemetry, motor signals.
3. Check power first (battery voltage minimum, supply current, brownout flags), then commands
   (what was scheduled), then the mechanism (setpoint vs. measured, stator current, temperature,
   faults).
4. One cause per hypothesis; find the signal that confirms or rules it out.
5. Record findings in frc-test-and-reliability failure-analysis.md with the log file name.

## What to log (keep it useful, not flooding)
Per mechanism: setpoint, measured position or velocity, applied voltage, stator and supply
current, temperature, faults, the active command name. Per robot: battery voltage, CAN utilization,
loop time, alliance and mode.

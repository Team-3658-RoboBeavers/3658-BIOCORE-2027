# Motor control and tuning (Kraken X60/X44, Phoenix 6)

API names below were checked in the pinned `phoenix6 wpiapi-java 26.70.0-alpha-2` jar
(2026-12-26). Signatures can change between alphas: check the jar or CTRE docs before using one
not already in the repo, and mark anything unchecked `// TODO: VERIFY`.

## Control requests (com.ctre.phoenix6.controls)
| Need | Request | Notes |
|---|---|---|
| Open loop | `VoltageOut` | Voltage compensates for battery sag better than duty cycle |
| Velocity (shooter, rollers) | `VelocityVoltage` | kS/kV feedforward + kP |
| Position with motion profile (arm, elevator, wrist) | `MotionMagicVoltage`, `MotionMagicExpoVoltage` | Profile configured in `MotionMagicConfigs` |
| Torque control | `TorqueCurrentFOC`, `MotionMagicTorqueCurrentFOC` | FOC-only (Pro). Gains are in amps, not volts |

FOC: voltage-based requests have `withEnableFOC(boolean)`. The team has 2027 Pro licenses on every
CTRE device (repo CLAUDE.md), so enable FOC. Handle the unlicensed case: `getIsProLicensed()` and
`getFault_UnlicensedFeatureInUse()` exist on Talon FX. Log them, and don't let a replacement
motor without a license silently misbehave.

## Gains (Slot0Configs: kS, kV, kA, kG, kP, kI, kD)
1. Get the mechanism model first (frc-engineering-calcs): ratio, inertia or mass, gravity load.
   Predict kV from the motor model (FOC data if FOC is on) and kG from the gravity torque.
2. Characterize on the real mechanism with a conservative output cap (Phoenix `SignalLogger` +
   SysId-style routines, or simple step tests). Every motion test needs explicit approval and the
   commissioning rules in docs/Robot-Commissioning.md.
3. Feedforward first (kS, kG, kV, kA), then raise kP until it tracks without oscillating. kD only
   if needed. kI rarely.
4. Record each gain with its source (measured log, date) in a comment. **Predicted gains are
   never labeled validated.**

## Current limits
`CurrentLimitsConfigs`: `StatorCurrentLimit` (torque and heat) and `SupplyCurrentLimit` /
`SupplyCurrentLowerLimit` (battery draw). Values come from the mechanism need and the electrical
power budget (frc-electrical), never copied from another robot.

## Soft limits and homing
Every positional mechanism gets software limits (`SoftwareLimitSwitchConfigs`, verified in the jar), a homing or absolute-encoder strategy, and a safe disabled state.
These are in the review checklist.

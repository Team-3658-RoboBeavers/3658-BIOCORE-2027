---
name: frc-electrical
description: FRC robot electrical and controls-hardware engineering for Team 3658 - Systemcore integration, power distribution and breakers, battery and brownout analysis, wire gauge and voltage drop, CAN bus topology and device IDs, Kraken X60/X44 and Talon FX wiring and current limits, sensors, radio and camera power, wiring standards and routing through moving joints, electrical troubleshooting, and electrical inspection readiness. Use for any question about robot wiring, power, CAN, brownouts, electrical layout or electrical rules. Also for planning CAN IDs and buses for new mechanisms and breaker or PDP channel choices.
---

# FRC electrical (Team 3658, 2027)

## Rules gate: check first
Electrical **rules** (breaker sizes per circuit, minimum wire gauge, battery, main breaker,
power-distribution and radio requirements, motor count) come from the 2027 manual's robot rules.
Read the `Manual status:` line in `docs/engineering/knowledge-base/game/README.md`.
- **Not yet added:** write "per manual, TBD" for any rule value. Don't copy earlier seasons'
  numbers as if they still apply. The Aug/Oct 2026 rule previews (max 18 motors; CANivore allowed in
  2027 only; Systemcore can't power servos or trigger relays) are in docs/Software-Compatibility.md.
  Call them **previews** until the manual confirms them.
- **Added:** cite each rule as `[R6xx, TUnn]` (frc-game-strategy citation format).

## Team facts (don't guess others)
- Controller: Systemcore. It takes **battery voltage directly; don't power it from a regulator**
  (SystemcoreTesting, in docs/Software-Compatibility.md).
- Motors: **Kraken X60 / X44 only**, integrated Talon FX, all on CAN (repo CLAUDE.md).
- CAN: five independent Systemcore buses, `CAN_S0`–`CAN_S4`, owned per docs/CAN-Networks.md. IDs must be
  unique per bus only. The drivetrain's 13 devices are on `CAN_S0`.
- Vision: 2× Orange Pi 5 on regulated 5 V, not raw battery (docs/PhotonVision-Setup.md).
- Power distribution: **CTRE PDP 2.0**. Radio: **Robot Radio V2 (VH-109)**. Batteries: **4–7 plus a
  battery analyzer**, so use measured resistance per battery ID (team-profile.md). Read channel
  counts, breaker ratings and radio power wiring from the CTRE and radio docs before quoting them
  (TODO: VERIFY). Never from memory.

## Method
1. **Inventory loads:** every motor (model, mechanism, expected peak and continuous current), the
   controller, radio, coprocessors, sensors. Kraken currents come from `fc.team_motor` and the
   mechanism sizing, not guesses.
2. **Power budget and brownout check:** sum simultaneous peak currents by match phase (for example
   driving plus intake running). Battery sag uses `fc.battery_terminal_voltage` with a **measured**
   resistance. Compare the result to the brownout threshold from the controller docs (TODO: VERIFY
   for Systemcore). Set Talon FX supply and stator current limits to keep the total in budget.
3. **Wire sizing:** current → gauge per the manual's minimums, then check drop with
   `fc.awg_ohm_per_m` and `fc.wire_voltage_drop` (round-trip length).
4. **CAN plan:** assign each device a bus and ID in docs/CAN-Networks.md *before* code uses it.
   See references/can-network.md.
5. **Layout and routing:** references/power-and-wiring.md (serviceability, strain relief, moving
   joints, labeling).
6. **Verify** with docs/Robot-Commissioning.md (termination at about 60 Ω unpowered, discovery in
   Tuner X, voltage logs). Results are predictions until measured on the robot.

## Safety (non-negotiable)
- Disconnect the battery before any wiring work. Never measure resistance on a powered bus.
- Never bypass a breaker, fuse or the main breaker, or exceed rule ratings.
- No device configuration changes (IDs, firmware, current limits written to devices) without a
  person's explicit per-action approval (repo CLAUDE.md).

## References
| Topic | File |
|---|---|
| Power budget, wiring standards, routing, connectors | references/power-and-wiring.md |
| CAN topology, IDs, bus load, CANivore | references/can-network.md |
| Fault-finding trees (brownout, CAN dropout, motor faults, radio) | references/troubleshooting.md |
| Electrical inspection readiness | references/inspection.md |

## Related
frc-engineering-calcs (numbers) · frc-java (current-limit and device config code) ·
frc-test-and-reliability (FMEA, readiness) · frc-design-reviewer agent · repo docs/CAN-Networks.md,
docs/Robot-Commissioning.md

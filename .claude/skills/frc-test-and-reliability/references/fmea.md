# FMEA (failure mode and effects analysis), FRC-adapted

## Worksheet

| Item / function | Failure mode | Effect in a match | S | Cause | O | Current detection / prevention | D | RPN | Action | Owner | After: S/O/D |
|---|---|---|---|---|---|---|---|---|---|---|---|

- **S, severity (1–10):** 10 = safety hazard or robot disabled for the match; 7 = loses a primary
  scoring function; 4 = slows a cycle; 1 = cosmetic.
- **O, occurrence (1–10):** from test and match data when available (failures per cycle);
  otherwise team judgment, labeled as such.
- **D, detection (1–10):** 1 = the robot or pit checklist reliably catches it before the match;
  10 = no warning until it fails on the field.
- RPN = S×O×D is for ranking only. **Any S ≥ 9 gets an action regardless of RPN.**

## Prompts by area (start the list from these)
- **Mechanical:** fastener loosening (vibration, no threadlocker or locknut), shaft retention,
  bearing walk-out, belt skip or tension loss, chain derail, polycarbonate or 3D-print cracking,
  pinch and shear points, hard-stop impacts.
- **Motors (Kraken X60/X44 only):** overheating on sustained holds or stalls, wrong current limits,
  a damaged shaft or pinion, a loose motor-mount screw, a Talon FX fault or brownout reset. One spare
  of each model covers every mechanism.
- **Electrical:** connector pull-out at moving joints, CAN break (one bus down = which
  mechanisms?), breaker trips, brownout under combined load, encoder cable damage, wire chafe.
- **Software:** stale sensor data, unhandled disconnect, command left running after an
  interrupt, mode transitions, autonomous on the wrong alliance, vision bad-pose fusion. Cross-check
  with the frc-code-reviewer agent's checklist.
- **Operational:** drive-team error, unclear controls, battery not charged, pit repair time.

## Design for rapid repair (F10)
For every S ≥ 7 item, record: the spare on hand, swap time (target in minutes, then measured),
tools needed, and the access path. If a swap needs the robot disassembled, that's a design finding.

---
name: frc-mechanism-design
description: FRC mechanism engineering for Team 3658 - swerve drivetrain and chassis, intakes, indexers and game-piece transport, shooters and launchers, elevators, arms and linkages, climbers, pneumatics, springs and counterbalances, and power transmission (gearboxes, belts, chain, shafts, bearings, couplings). Use when designing, choosing, sizing or improving a mechanism, comparing mechanism concepts, picking motors and gearing for one, or planning a mechanism's sensors, hard stops and serviceability. Also for counterbalancing (gas springs, constant-force springs, surgical tubing) and mechanism-level design choices.
---

# FRC mechanism design

Design mechanisms that score repeatably, survive contact, and can be repaired in the pit. This
skill holds the design method. Numbers come from **frc-engineering-calcs**, decisions go through
**frc-robot-architecture**, and validation goes through **frc-test-and-reliability**.

## Rules

1. **Start from the requirement** (requirement ID, game-piece and field facts with manual
   citations). Before Kickoff, describe mechanisms generically. Do not invent BIOCORE game pieces
   or field elements.
2. **Size with the tested library** (`frc_calcs`): motor and ratio, time to position, holding
   current, deflection. State inputs and sources. Label results predicted.
3. **No invented vendor specs.** Use `fc.MOTORS`, `fc.SDS_MK5I`, or a vendor page read and cited
   in this session. Mark anything else `TODO: VERIFY`.
4. **Every actuated mechanism gets a controls plan before any operator binding:** sensors
   (absolute encoder, limit or homing), hard stops, current limits, a safe state on disable,
   interlocks with neighboring mechanisms, and jam detection. These map to the robot repo's
   CLAUDE.md conventions, and the frc-java skill writes the code.
5. **Motors: Kraken X60 or Kraken X44 only** (team decision 2026-12-26), each with its integrated
   Talon FX on CAN. Size both with `fc.team_motor(...)` and pick by margin, weight and packaging.
   Size with FOC data (all CTRE devices are Pro-licensed for 2027). For load-holding mechanisms,
   also check the trapezoidal case so an unlicensed replacement motor isn't a safety problem. If neither
   fits, change the ratio, add a motor, or counterbalance. Never switch motor families without a
   change request. Leave room for the motor body and its wiring: X60 is 60 mm in diameter, X44 is
   44 mm, both about 75 mm long including the Talon FX (WCP specs: X60 + Talon FX 60 mm diameter,
   63.5 mm over the wire bump, 75 mm long, 11× #10-32 on a 2 in bolt circle, 3/4 in pilot; [S-016],
   matched by the vendor STEP in frc-cad references/cad-validation.md).
6. **Prefer proven, simple, adjustable designs** early. Build in adjustment (compression, center
   distance, hard-stop position) because the first prototype is never right.

## Workflow for one mechanism

1. Requirement → function (what it must do, how fast, how often, under what loads or contact).
2. Concepts: at least 2–3 options from the matching reference file, scored with a decision matrix.
3. Sizing: motor and ratio (sweep), structure (deflection and stress), weight vs. budget.
4. Detail: power transmission, bearings and shafts, hard stops, sensors, wiring path through the
   motion.
5. Prototype the riskiest assumption first (frc-test-and-reliability test-plan.md §Prototype).
6. Review (design-review.md, then the frc-design-reviewer agent) → CAD (frc-cad) → manufacture.

## References (load the one you need)

| Mechanism | File |
|---|---|
| Swerve drivetrain and chassis (MK5i) | references/drivetrain.md |
| Gears, belts, chain, shafts, bearings, couplings | references/power-transmission.md |
| Intakes, indexers, transport | references/intake-indexer.md |
| Shooters and launchers | references/shooter.md |
| Elevators and linear motion | references/elevator.md |
| Arms, wrists, linkages | references/arm.md |
| Climbers and lifting | references/climber.md |
| Pneumatics, springs, counterbalance | references/pneumatics-springs.md |

## Mechanism deliverable (what a finished design answer contains)

Concept comparison · chosen design and why · key dimensions as a parameter table (CAD-ready) ·
Kraken model (X60/X44), count and ratio with the calculation · material selection · estimated weight and cost (cited
or marked estimate) · sensors and controls plan · failure modes (FMEA rows) · maintenance access ·
integration notes (CG, packaging, wiring, neighboring mechanisms) · the prototype test that
validates it.

## Explaining to students

Make students sketch at least two concepts before CAD, and predict the motor current before the
calculation. Explain each design choice as a trade-off ("we used a belt here because…"), not as a
rule.

## Related skills
frc-engineering-calcs · frc-robot-architecture · frc-test-and-reliability · frc-cad · frc-java

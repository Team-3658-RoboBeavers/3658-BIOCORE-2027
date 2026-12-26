---
name: frc-robot-architecture
description: Whole-robot architecture and design decision-making for FRC Team 3658 - turning the game into measurable robot requirements, generating and comparing robot concepts, weighted decision matrices, trade studies, prioritizing capabilities, weight and center-of-gravity budgets, design freeze gates, and engineering change control. Use for "what robot should we build", "compare these designs", "which mechanism is worth it", "set our requirements", "weight budget", kickoff strategy-to-design work, or any decision that affects more than one subsystem. Also for choosing between mechanism options (elevator vs. arm, add a climber or improve the intake), going from Kickoff to a robot design, and whether a feature is worth its time, weight or cost.
---

# FRC robot architecture and design decisions

Goal: the most competitive robot that **this team** can build, program and maintain reliably with
its real students, time, budget and tools. Repeatable match performance beats ambitious
complexity.

## Hard rules

1. **Every requirement traces to a source.** That means an official game manual rule or section,
   a Team Update, a strategy analysis, or a team constraint. Before the official 2027 manual is
   in the knowledge base (`docs/engineering/knowledge-base/`), do not invent field geometry, scoring values, robot limits or
   game-specific mechanisms. Use the templates with placeholders.
2. **Numbers come from frc-engineering-calcs** (tested scripts) or from measurement, never from
   guesses. Label predicted versus measured.
3. **Recommend, don't decide.** Present the options, the scoring, and the sensitivity of the
   winner to the weights. Students and mentors make the final call.
4. **Be honest about team capacity.** A design the team can't finish, tune or repair is worth
   less than a simpler one that works every match.

## Workflow (kickoff to design freeze)

| Step | Output | Reference |
|---|---|---|
| 1. Understand the game | Game summary with rule citations (frc-game-strategy, once built) | — |
| 2. Strategy → priorities | Ranked capability list with expected point value per match | requirements.md §1 |
| 3. Requirements | Measurable requirements table (what, how much, how verified, source) | requirements.md |
| 4. Concepts | 3+ distinct whole-robot architectures, plus a "minimum viable robot" | concepts.md |
| 5. Selection | Weighted decision matrix + sensitivity check | decision-matrix.md |
| 6. Trade studies | Per-subsystem studies for the uncertain choices | decision-matrix.md §Trade studies |
| 7. Budgets | Weight and CG budget, power and current budget, cost budget | budgets.md |
| 8. Gates | Design reviews, design freeze, change control | gates.md |

## Evaluation criteria (use for every major recommendation)

Expected scoring impact · development time · manufacturing complexity (with the team's actual
tools) · cost · weight · reliability · repairability · programming complexity · driver usability
· testing required · competitive value. Weight them for this season in decision-matrix.md, and
write down the weights *before* scoring.

## Known team context (verify against the repo and knowledge base before relying on it)

- Drivetrain: SDS MK5i swerve, Kraken X60 drive and X44 steer (robot repo CLAUDE.md, "proposed").
  Ratio not verified (see frc-engineering-calcs references/motor-data.md).
- **Motors: Kraken X60 and X44 only** (team decision 2026-12-26). Count motors per concept in those
  terms for weight (≈1.2 lb / 0.75 lb each), cost, CAN load and the current budget.
- Controller: Systemcore. Vision: PhotonVision, 4 cameras on 2 Orange Pi 5s.
- Shop tools, budget, team size: **not yet recorded** in `docs/engineering/knowledge-base/team-profile.md`. Ask before assuming.

## Explaining to students

Make students fill in the decision matrix themselves before showing Claude's version, then
discuss where they differ. The value is in the argument about the weights, not in the final total.

## Related skills

frc-engineering-calcs · frc-test-and-reliability (prototype plans, FMEA, design reviews) ·
frc-game-strategy (2b) · frc-mechanism-design (2b) · frc-cad (2b) · frc-java

## Season workflow
The 13-stage workflow (game → requirements → concepts → architecture → CAD → electrical →
software → simulation → test → integration → optimization → competition prep → at-event
improvement) is in `docs/engineering/robot-workflow.md`, with outputs in `docs/engineering/season/`
and `records/`. Check the tracker with
`python -I .claude/skills/frc-robot-architecture/scripts/check_workflow.py`.

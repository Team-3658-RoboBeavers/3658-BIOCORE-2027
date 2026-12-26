# Robot engineering workflow (13 stages)

Phase 6 (2026-12-26). One path from Kickoff to the last match. Each stage says what goes in, what
comes out and where it is filed, which skills and agents help, and when the stage is done. Track
progress in `season/status.md` and check it with
`python -I .claude/skills/frc-robot-architecture/scripts/check_workflow.py`.

Rules for every stage:
- **People decide.** Claude drafts, calculates and reviews; mentors and students approve each gate.
- No game values before the manual is stored in `knowledge-base/game/` (Kickoff 2027-01-09).
- "Done" needs evidence on file and a named sign-off. Untested work is marked NOT TESTED.
- Claude never deploys, enables the robot, actuates hardware or changes device configuration
  without approval for that action (robot repo `CLAUDE.md`).

Weeks follow `.claude/skills/frc-team-operations/references/schedule.md`. Gates follow
`.claude/skills/frc-robot-architecture/references/gates.md`. Agent runs follow `agent-workflow.md`.

| # | Stage | Week | Output (filed at) | Skills | Agents | Done when (sign-off) |
|---|---|---|---|---|---|---|
| 1 | Understand the game | 0 | `season/game-analysis.md`; `knowledge-base/game/` | frc-game-strategy | frc-rules-checker | Every claim cites the manual; open questions listed (strategy lead + mentor) |
| 2 | Establish requirements | 0 | `season/requirements.md` | frc-robot-architecture, frc-game-strategy | frc-rules-checker | Each requirement measurable, with ID, priority, source rule and test method (team leads) |
| 3 | Generate concepts | 1 | `season/trade-studies.md` | frc-robot-architecture, frc-mechanism-design, frc-engineering-calcs | frc-calc-verifier | 3+ architectures with sketches, budgets and risks (design lead) |
| 4 | Select the architecture | 2 | `season/trade-studies.md` decision; concept review notes | frc-robot-architecture | frc-calc-verifier, frc-rules-checker | Weighted matrix with sensitivity check; concept review held (mentor + leads) |
| 5 | Develop CAD | 2–3 | Onshape; `season/design-packets/<subsystem>.md` | frc-cad, frc-mechanism-design, frc-manufacturing | frc-design-reviewer, frc-integration-auditor | PDR then CDR passed; BOM and drawings released (mechanical lead + mentor) |
| 6 | Engineer the electrical system | 3–5 | `season/electrical-plan.md`; `records/power-map.md`; CAN map in `docs/CAN-Networks.md` | frc-electrical | frc-integration-auditor, frc-design-reviewer | Every device has a CAN ID, PDP channel and breaker; wiring reviewed (electrical lead + mentor) |
| 7 | Develop robot software | 3–7 | Robot code (PRs) | frc-java | frc-code-reviewer | Code PR approved with CI; commissioning steps recorded (programming lead) |
| 8 | Simulate | 3–7 | `season/simulation-plan.md`; results in `records/test-log.md` | frc-java, frc-engineering-calcs | frc-calc-verifier | Each planned sim run recorded with the code commit; limits of sim stated (programming lead) |
| 9 | Prototype and test | 1–7 | Test plans and results in `records/test-log.md` | frc-test-and-reliability, frc-engineering-calcs | frc-calc-verifier | Each critical assumption has a dated test result (subsystem lead) |
| 10 | Integrate | 6 | `season/integration-checklist.md`; `records/defects.md` | frc-robot-architecture, frc-electrical, frc-java | frc-integration-auditor | Integration checklist passed on the robot; safety gates flipped only with evidence (mentor) |
| 11 | Optimize | 7–10 | `season/optimization-log.md`; ECRs in `records/change-log.md` | frc-test-and-reliability, frc-scouting-analytics | frc-performance-analyst | Each change shows before/after measurement (subsystem lead) |
| 12 | Prepare for competition | 8, 10 | `records/checklists.md`, `records/battery-log.md`, `records/fmea.md`, readiness report | frc-test-and-reliability, frc-team-operations, frc-electrical | frc-readiness-auditor, frc-rules-checker | Readiness rated per readiness.md; inspection self-check against the manual (drive coach + safety mentor) |
| 13 | Improve during competition | Events | `season/match-log.md`; `records/defects.md`; ECRs | frc-scouting-analytics, frc-test-and-reliability | frc-performance-analyst | Loop below followed; event review written within a week (team leads) |

## Stage details

**1. Understand the game.** Store the manual and Team Updates in `knowledge-base/game/` first
(game/README.md intake checklist). Then summarize scoring, field, match timing and robot limits
with citations (`.claude/skills/frc-game-strategy/references/manual-analysis.md`, `.claude/skills/frc-game-strategy/references/scoring-model.md`). Write
down questions for the official Q&A.

**2. Establish requirements.** Use `.claude/skills/frc-robot-architecture/references/requirements.md`. Every
requirement gets an ID, a number with units, a priority, the rule or strategy reason, and how it
will be tested. Budgets (weight, power, motors) start here (`.claude/skills/frc-robot-architecture/references/budgets.md`).

**3. Generate concepts.** At least three whole-robot architectures
(`.claude/skills/frc-robot-architecture/references/concepts.md`), each with rough calculations from frc_calcs
and its risks. Mechanism options per `.claude/skills/frc-mechanism-design/references/`.

**4. Select the architecture.** Weighted decision matrix with criteria from the requirements
(`.claude/skills/frc-robot-architecture/references/decision-matrix.md`). Run a sensitivity check: if a ±20 % weight change flips the winner, say
so. Output the chosen architecture, top risks and prototype list.

**5. Develop CAD.** Onshape is the source of truth (`frc-cad`). Parameter tables first, then
layout, then detail. Vendor CAD from `knowledge-base/catalog.md` item 11. Each subsystem gets a
design packet (template in `season/design-packets/TEMPLATE.md`) for PDR and CDR. DFM per
`.claude/skills/frc-manufacturing/references/dfm.md`.

**6. Engineer the electrical system.** Power map (motor → PDP 2.0 channel → breaker), CAN map,
wiring layout and protection (`.claude/skills/frc-electrical/references/power-and-wiring.md`, `.claude/skills/frc-electrical/references/can-network.md`).
PDP 2.0 has no per-channel current sensing, so current budgets use Talon FX telemetry.

**7. Develop robot software.** `frc-java` rules: pinned stack, Commands v3, version-verified APIs,
safety gates, unit tests. Every PR gets the frc-code-reviewer and CI. Commissioning follows
`docs/Robot-Commissioning.md`.

**8. Simulate.** Mechanism and drivetrain models from frc_calcs for sizing; WPILib simulation
(the robot project already enables the sim GUI) for command logic and autonomous paths. Record
what simulation can't show (contact, backlash, real friction) and test those in Stage 9.

**9. Prototype and test.** One test plan per critical assumption
(`.claude/skills/frc-test-and-reliability/references/test-plan.md`). Measured values go to the test log and,
when reused, to `knowledge-base/measured-data.md` (create on first measurement).

**10. Integrate.** Bring-up order: power, CAN, each mechanism alone at low output, then together.
Supervised by a mentor. Defects go to `records/defects.md`.

**11. Optimize.** Use logs (`.claude/skills/frc-java/references/log-analysis.md`) and practice data. One change
at a time, each with an ECR after design freeze and a before/after number.

**12. Prepare for competition.** Readiness per `.claude/skills/frc-test-and-reliability/references/readiness.md`;
inspection items from the manual (`.claude/skills/frc-electrical/references/inspection.md`); spares and pit per
`.claude/skills/frc-team-operations/references/spares-packing.md` and `.claude/skills/frc-team-operations/references/pit-and-events.md`; code release per
`.claude/skills/frc-java/references/release.md`.

## Stage 13: improve during competition (PROPOSED: team to adopt or change)

**Between matches (aim for under 15 minutes):**
1. Log the match in `season/match-log.md`: result, what failed, robot log file name.
2. Classify each problem: safety, robot fault, driver, strategy, field/other.
3. Decide with these rules, in order:
   - Safety issue: fix before the next match or withdraw the robot from the match. No exceptions.
   - Fault that will repeat and has a known, practiced fix (spare swap, re-tension, re-crimp): fix.
   - Change that hasn't been tested (new code, new part, new tune): don't, unless the lead and a
     mentor accept the risk and there is a way to undo it.
   - Strategy or driver issue: tell the drive team; change the plan, not the robot.
4. Record every fix in `records/defects.md` with what was done.

**Code changes at an event:** only with approval from the programming lead and a mentor; tested
on blocks or the practice field; committed on a branch with the previous release tagged so it can
be rolled back; entry in `records/change-log.md`. No firmware or device-config changes at the
event unless a device was replaced.

**Between events:** fix the event's failures first, then upgrades, each as an ECR with a test
(`.claude/skills/frc-robot-architecture/references/gates.md`). Run the frc-performance-analyst on match data and the frc-readiness-auditor again
before the next event.

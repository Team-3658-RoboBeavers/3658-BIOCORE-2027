# Master skills index, v10 (2026-12-26, Phase 7 quality standards)

## Skills

| Skill | Category | Status | Activates on | Depends on | Agents | Verification |
|---|---|---|---|---|---|---|
| frc-java | B, H05–H07 | Live (claude.ai + robot repo). **2d: control-tuning, pose-fusion, log-analysis references** | Any FRC/WPILib Java code work | Robot repo CLAUDE.md and docs | frc-code-reviewer | In use since 2026-12-03 |
| frc-engineering-calcs | D, A24–A25, H11 | **Built 2a**, MK5i data added 2b | Design questions needing numbers | docs/engineering/knowledge-base/sources.md | frc-design-reviewer | 27/27 script tests pass (incl. SDS published MK5i free speeds); triggering NOT TESTED |
| frc-robot-architecture | A01, A26–A27, E25, F01–F07, F11–F12, F17–F18 | **Built 2a** (`.claude/skills/`) | Robot concept, requirements, trade studies, budgets, freeze | calcs, game manual (after Kickoff) | (frc-design-reviewer) | Content review only; triggering NOT TESTED |
| frc-test-and-reliability | A36, A39–A40, F08–F10, F13–F16, F19, D18–D19 | **Built 2a** (`.claude/skills/`) | Test plans, FMEA, failure analysis, design reviews, readiness | calcs, architecture | frc-code-reviewer, (frc-design-reviewer) | Content review only; triggering NOT TESTED |
| frc-mechanism-design | A08–A23, A35 | **Built 2b** | Mechanism design questions | calcs, architecture | frc-design-reviewer | Content review only; triggering NOT TESTED |
| frc-cad | A02–A07, A33, A37–A38 | **Built 2b; Phase 3 capability matrix** | CAD models, drawings, exports, BOM structure | 3D Builds (verified), Onshape REST API (read-only client; live auth PASS) | frc-design-reviewer | 3D Builds: part, assembly, clash detection, mass, STEP (part + assembly), STL, revisions, vendor STEP import (Kraken X60), Onshape live auth + doc list PASS; 3MF, Onshape mass NOT TESTED |
| frc-game-strategy | E01–E12, E18–E24 | **Shell 2b; intake + citation checker 2c**; game content after Kickoff | Rules, scoring, match strategy | Official manual (S-009), knowledge-base/game/ | frc-rules-checker | 4/4 scoring-model + 6/6 citation-checker tests pass; triggering NOT TESTED |
| frc-electrical | C01–C20, B38 | **Built 2d**; rule values after Kickoff | Wiring, power, CAN, inspection | Manual electrical rules, repo CAN docs | frc-design-reviewer, frc-rules-checker | awg_ohm_per_m test passes; triggering NOT TESTED |
| frc-manufacturing | A28–A32, A34, G01–G02, G10–G11 | **Built 2d**; shop tools recorded (router, printers, mill, lathe, drill press) | DFM, machining, printing, QC | team-profile.md shop tools (OPEN) | frc-design-reviewer | Content review only; triggering NOT TESTED |
| frc-team-operations | G03–G09, G12–G17, G20 | **Built 2d**; dates and budget OPEN | BOM, budget, schedule, pit, spares, packing | xlsx skill | — | Content review only; triggering NOT TESTED |
| frc-scouting-analytics | E13–E17, F20, H13, B50 | **Built 2e** (core); game fields after Kickoff | Scouting, pick lists, match data | TBA API v3 (verified docs), manual | — | 5/5 analytics tests pass (OPR recovers known contributions); triggering NOT TESTED |
| Teaching (G18–G19) | — | Folded into every skill ("Explaining to students") | — | — | — | — |
| Advanced research (H01–H04, H08–H10, H12, H14–H15) | H | Deferred: needs a competitive-benefit case first | — | — | — | — |
| Not our stack: B03 C++, B04 RobotPy, B22 Limelight, B32 AdvantageKit, B40 REV, B13 PathPlanner | B | Not needed. Verify against the stack before adopting | — | — | — | — |

## Agents

| Agent | Reviews | Status |
|---|---|---|
| frc-code-reviewer | Java robot code (PRs) | In use since 2026-12-03 |
| frc-design-reviewer | Mechanism, CAD, electrical, calculation packages (read-only, recomputes critical numbers) | **Built 2b**; loads in new sessions. NOT TESTED |
| frc-rules-checker | Rule claims vs. the stored official manual, Team Updates, Q&A | **Built 2c**; status-gated until the manual is added. NOT TESTED |
| frc-integration-auditor | Whole robot: budgets, CAN map, power channels, interfaces, conflicting facts | **Built 4**; trial run 2026-12-26 (records/test-log.md), read-only |
| frc-calc-verifier | Recomputes calculations with frc_calcs.py (Python only) | **Built 4**; trial run 2026-12-26 (records/test-log.md) |
| frc-readiness-auditor | Safety, FMEA, batteries, spares, checklists before inspection and events | **Built 4**; trial run 2026-12-26 (records/test-log.md), read-only |
| frc-performance-analyst | Scouting, match, log and test data to ranked improvements (Python only) | **Built 4**; trial run 2026-12-26 (records/test-log.md) |
| frc-docs-auditor | Sources, untested claims, stale facts, links, secrets (citation checker only) | **Built 4**; trial run 2026-12-26 (records/test-log.md) |

Roles, gates and sign-offs: `agent-workflow.md`. Education mentor role: "Mentor mode" in the robot repo `CLAUDE.md`.

## Routing: which skill for which request

| Request | Primary skill | Also loads |
|---|---|---|
| "Design a high-performance swerve drivetrain." | **frc-mechanism-design** | calcs (ratio, speed, traction), architecture (budgets) |
| "Create a CAD-ready intake mechanism." | **frc-cad** | frc-mechanism-design, calcs |
| "Calculate the optimal gear ratio for this elevator." | **frc-engineering-calcs** | — |
| "Develop an autonomous scoring routine." | frc-java | frc-game-strategy (once the manual is out) |
| "Analyze our robot logs and identify performance problems." | **frc-java** (references/log-analysis.md) | frc-test-and-reliability (failure analysis) |
| "Evaluate our robot against the BIOCORE scoring objectives." | frc-game-strategy (after Kickoff) | **frc-robot-architecture** |
| "Generate a manufacturing-ready bill of materials." | frc-team-operations / frc-cad | xlsx |
| "Recommend the highest-value improvement before our next competition." | **frc-robot-architecture** (decision matrix) | **frc-test-and-reliability** (readiness, FMEA), scouting |
| "Is the robot ready for the event?" | **frc-test-and-reliability** | frc-java (release checklist) |
| "Will the robot tip with the elevator up?" | **frc-engineering-calcs** | architecture budgets.md |

Script test results: `records/test-log.md`.

Quality standards (Phase 7): `quality-standards.md` (definition of done per area, evidence labels,
safety list); enforced by agents, the PR template and the "engineering-checks" CI job.

Workflow (Phase 6): `robot-workflow.md` (13 stages: outputs, skills, agents, done-when, sign-off),
`season/` templates and `season/status.md` tracker (checked by
`frc-robot-architecture/scripts/check_workflow.py`), record templates in `records/`.

Knowledge base (Phase 5): `knowledge-base/catalog.md` (18 categories), `sources.md` (44 sources with
season, hardware, software version, type, status, review date; checked by
`frc-team-operations/scripts/check_sources.py`), `engineering-standards.md` (decided and OPEN).

## Maintenance
- Skills live in this repo under `.claude/skills/`; this index and the knowledge base live in `docs/engineering/`. Changes go by PR.
- Re-verify sources at Kickoff, at each Team Update, and at each vendor release (sources.md).
- After any skill change: run its script tests (if any) and its trigger evals (planned in Phase 9).

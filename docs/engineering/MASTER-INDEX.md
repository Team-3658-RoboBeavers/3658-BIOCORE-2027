# Master skills index, v13 (2026-12-26, Phase 8 master index)

Generated from `docs/engineering/skills-index.json` by
`python -I .claude/skills/frc-team-operations/scripts/build_index.py`. **Do not edit by hand.**

## Skills

| Skill | Category | Purpose | Agents | Verification |
|---|---|---|---|---|
| frc-java | B Software, H05–H07 | Robot code partner: Commands v3, CTRE Phoenix 6 swerve, PhotonVision, Choreo, Systemcore, tests, tuning, commissioning and competition debugging, with robot-safety rules and version-verified APIs. | frc-code-reviewer | In use since 2026-12-03 (claude.ai and robot repo). Triggering measured: 5/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). |
| frc-engineering-calcs | D Calculations, A24–A25, H11 | Tested Python calculations: motor and ratio selection, mechanism timing, current, trajectories, CG and tipping, deflection and stress, battery sag, wire drop, sensitivity. | frc-calc-verifier, frc-design-reviewer | Script tests PASS 27/27 (includes SDS published MK5i free speeds). Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). |
| frc-robot-architecture | A01, A26–A27, E25, F01–F07, F11–F12, F17–F18 | Whole-robot decisions: requirements, concepts, decision matrices, trade studies, weight and CG budgets, design gates, change control and the 13-stage workflow. | frc-integration-auditor, frc-design-reviewer, frc-calc-verifier | Workflow checker tests PASS 5/5; content review only. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 1/2 (Phase 9, 2026-12-26). |
| frc-test-and-reliability | A36, A39–A40, F08–F10, F13–F16, F19, D18–D19 | Test plans, FMEA, design reviews, failure analysis, repairability and competition readiness. | frc-readiness-auditor, frc-design-reviewer, frc-code-reviewer | Content review only. Triggering measured: 4/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). |
| frc-mechanism-design | A08–A23, A35 | Mechanism engineering: swerve and chassis, intakes, indexers, shooters, elevators, arms, climbers, pneumatics, springs and power transmission, for Kraken X60/X44. | frc-design-reviewer, frc-calc-verifier | Content review only; calc-verifier trial found its numeric claims consistent. Triggering measured: 5/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). |
| frc-cad | A02–A07, A33, A37–A38 | CAD: editable part and assembly models, parameter tables, STEP/STL exports, mass properties, clearance checks, vendor CAD import, Onshape API (read-only), drawings and BOM structure. | frc-design-reviewer, frc-integration-auditor | 3D Builds part, assembly, clash, mass, STEP, STL, revisions and vendor STEP import PASS; Onshape live auth and document list PASS; Onshape client offline tests PASS 6/6; 3MF and Onshape mass NOT TESTED. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 1/2 (Phase 9, 2026-12-26). |
| frc-game-strategy | E01–E12, E18–E24 | Game analysis and match strategy from the official manual: rule citations, Team Updates, scoring and cycle-time models, design-to-game alignment. | frc-rules-checker, frc-performance-analyst | Scoring model tests PASS 4/4; citation checker tests PASS 6/6. Game content pending until Kickoff. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). |
| frc-electrical | C01–C20, B38 | Electrical and controls hardware: Systemcore, PDP 2.0, breakers, battery and brownout, wire gauge and drop, CAN topology, Kraken/Talon FX wiring, sensors, radio, troubleshooting, inspection. | frc-integration-auditor, frc-design-reviewer, frc-rules-checker | Wire-resistance function covered by the calcs tests (PASS); content review only. Rule values after Kickoff. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). |
| frc-manufacturing | A28–A32, A34, G01–G02, G10–G11 | Design for manufacturability with the team's shop tools: CNC router, 3D printers, manual mill and lathe, drill press and bandsaw; fasteners, fits and quality control. | frc-design-reviewer | Content review only. Triggering measured: 6/6 should-load, 4/4 should-not-load (Phase 9, 2026-12-26). |
| frc-team-operations | G03–G09, G12–G17, G20 | BOM and budget (under $5k), ordering and lead times, build schedule to Chelsea (Mar 12–14) and Lakeview (Apr 1–3), pit operations, spares, packing, and knowledge-base upkeep, and the season maintenance process (version drift, Team Updates, skill issues). | frc-docs-auditor | Source checker tests PASS 6/6; index builder tests PASS 5/5; version checker tests PASS 6/6; registry and index checks PASS. Triggering measured: 6/6 should-load, 4/4 should-not-load (Phase 9, 2026-12-26). |
| frc-scouting-analytics | E13–E17, F20, H13, B50 | Scouting forms and data quality, TBA pre-scouting, team summaries, OPR-style estimates, pick lists and match briefs. | frc-performance-analyst | Analytics tests PASS 5/5 (OPR recovers known contributions). Game fields after Kickoff. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). |

Not built as skills:

- **Teaching (G18–G19):** No separate skill: Mentor mode in CLAUDE.md and the Student development standard in quality-standards.md
- **Advanced research (H01–H04, H08–H10, H12, H14–H15):** Deferred until there is a competitive-benefit case
- **Not our stack: C++ (B03), RobotPy (B04), Limelight (B22), AdvantageKit (B32), REV (B40), PathPlanner (B13):** Not needed; verify against the pinned stack before adopting

## Skill details

### frc-java

- **Category:** B Software, H05–H07
- **Purpose:** Robot code partner: Commands v3, CTRE Phoenix 6 swerve, PhotonVision, Choreo, Systemcore, tests, tuning, commissioning and competition debugging, with robot-safety rules and version-verified APIs.
- **Activates on:** Any FRC or WPILib Java work: writing or reviewing robot code, autonomous, vision, tuning, logs, deploy questions.
- **Depends on:** CLAUDE.md, docs/Software-Compatibility.md, docs/Robot-Commissioning.md
- **Agents:** frc-code-reviewer
- **Supported tools:** javap against the pinned vendordep jars, ./gradlew build (CI), WPILib simulation
- **Verification:** In use since 2026-12-03 (claude.ai and robot repo). Triggering measured: 5/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). Evidence: docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-java/references/commands-v3.md, .claude/skills/frc-java/references/review-checklist.md, .claude/skills/frc-java/references/verification.md, .claude/skills/frc-java/references/control-tuning.md, .claude/skills/frc-java/references/pose-fusion.md, .claude/skills/frc-java/references/log-analysis.md, .claude/skills/frc-java/references/release.md
- **Maintenance:** Re-check APIs at every WPILib or vendordep version change; after editing, re-upload frc-java-skill.zip to claude.ai and sync the personal agent copy.

### frc-engineering-calcs

- **Category:** D Calculations, A24–A25, H11
- **Purpose:** Tested Python calculations: motor and ratio selection, mechanism timing, current, trajectories, CG and tipping, deflection and stress, battery sag, wire drop, sensitivity.
- **Activates on:** Any design question that needs numbers: gear ratio, speed, torque, current, tipping, deflection.
- **Depends on:** docs/engineering/knowledge-base/sources.md
- **Agents:** frc-calc-verifier, frc-design-reviewer
- **Supported tools:** .claude/skills/frc-engineering-calcs/scripts/frc_calcs.py
- **Verification:** Script tests PASS 27/27 (includes SDS published MK5i free speeds). Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). Evidence: docs/engineering/records/test-log.md, .claude/skills/frc-engineering-calcs/scripts/test_frc_calcs.py, docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-engineering-calcs/references/formulas.md, .claude/skills/frc-engineering-calcs/references/motor-data.md, .claude/skills/frc-engineering-calcs/references/uncertainty.md
- **Maintenance:** Run the tests after any change; update motor data only from a registered source (sources.md).

### frc-robot-architecture

- **Category:** A01, A26–A27, E25, F01–F07, F11–F12, F17–F18
- **Purpose:** Whole-robot decisions: requirements, concepts, decision matrices, trade studies, weight and CG budgets, design gates, change control and the 13-stage workflow.
- **Activates on:** What robot to build, comparing designs, budgets, design freeze, change requests, what to improve next.
- **Depends on:** frc-engineering-calcs, docs/engineering/robot-workflow.md, docs/engineering/knowledge-base/game/README.md
- **Agents:** frc-integration-auditor, frc-design-reviewer, frc-calc-verifier
- **Supported tools:** .claude/skills/frc-robot-architecture/scripts/check_workflow.py
- **Verification:** Workflow checker tests PASS 5/5; content review only. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 1/2 (Phase 9, 2026-12-26). Evidence: docs/engineering/records/test-log.md, .claude/skills/frc-robot-architecture/scripts/test_check_workflow.py, docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-robot-architecture/references/requirements.md, .claude/skills/frc-robot-architecture/references/concepts.md, .claude/skills/frc-robot-architecture/references/decision-matrix.md, .claude/skills/frc-robot-architecture/references/budgets.md, .claude/skills/frc-robot-architecture/references/gates.md, docs/engineering/robot-workflow.md
- **Maintenance:** Update requirements and budgets after Kickoff; keep gate dates aligned with the build schedule.

### frc-test-and-reliability

- **Category:** A36, A39–A40, F08–F10, F13–F16, F19, D18–D19
- **Purpose:** Test plans, FMEA, design reviews, failure analysis, repairability and competition readiness.
- **Activates on:** How to test something, is it ready, why did it break, FMEA, readiness before an event.
- **Depends on:** frc-engineering-calcs, frc-robot-architecture, docs/engineering/records/test-log.md
- **Agents:** frc-readiness-auditor, frc-design-reviewer, frc-code-reviewer
- **Supported tools:** docs/engineering/records/fmea.md, docs/engineering/records/test-log.md
- **Verification:** Content review only. Triggering measured: 4/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). Evidence: docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-test-and-reliability/references/test-plan.md, .claude/skills/frc-test-and-reliability/references/fmea.md, .claude/skills/frc-test-and-reliability/references/design-review.md, .claude/skills/frc-test-and-reliability/references/failure-analysis.md, .claude/skills/frc-test-and-reliability/references/readiness.md
- **Maintenance:** Run the readiness check two weeks and two days before each event; keep the FMEA current after design changes.

### frc-mechanism-design

- **Category:** A08–A23, A35
- **Purpose:** Mechanism engineering: swerve and chassis, intakes, indexers, shooters, elevators, arms, climbers, pneumatics, springs and power transmission, for Kraken X60/X44.
- **Activates on:** Designing, choosing, sizing or improving a mechanism; comparing mechanism concepts.
- **Depends on:** frc-engineering-calcs, frc-robot-architecture
- **Agents:** frc-design-reviewer, frc-calc-verifier
- **Supported tools:** .claude/skills/frc-engineering-calcs/scripts/frc_calcs.py
- **Verification:** Content review only; calc-verifier trial found its numeric claims consistent. Triggering measured: 5/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). Evidence: docs/engineering/records/test-log.md, docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-mechanism-design/references/drivetrain.md, .claude/skills/frc-mechanism-design/references/intake-indexer.md, .claude/skills/frc-mechanism-design/references/shooter.md, .claude/skills/frc-mechanism-design/references/elevator.md, .claude/skills/frc-mechanism-design/references/arm.md, .claude/skills/frc-mechanism-design/references/climber.md, .claude/skills/frc-mechanism-design/references/pneumatics-springs.md, .claude/skills/frc-mechanism-design/references/power-transmission.md
- **Maintenance:** Re-check rule-dependent advice after Kickoff; verify the MK5i hole pitch (TODO: VERIFY).

### frc-cad

- **Category:** A02–A07, A33, A37–A38
- **Purpose:** CAD: editable part and assembly models, parameter tables, STEP/STL exports, mass properties, clearance checks, vendor CAD import, Onshape API (read-only), drawings and BOM structure.
- **Activates on:** Model, draw, CAD, export, or check the fit or weight of a robot part.
- **Depends on:** frc-mechanism-design, frc-manufacturing, 3D Builds artifact type, Onshape REST API
- **Agents:** frc-design-reviewer, frc-integration-auditor
- **Supported tools:** 3D Builds (Partdown text CAD), .claude/skills/frc-cad/scripts/onshape_client.py, Onshape (by hand)
- **Verification:** 3D Builds part, assembly, clash, mass, STEP, STL, revisions and vendor STEP import PASS; Onshape live auth and document list PASS; Onshape client offline tests PASS 6/6; 3MF and Onshape mass NOT TESTED. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 1/2 (Phase 9, 2026-12-26). Evidence: .claude/skills/frc-cad/references/cad-validation.md, docs/engineering/records/test-log.md, .claude/skills/frc-cad/scripts/test_onshape_client.py, docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-cad/references/cad-integrations.md, .claude/skills/frc-cad/references/cad-validation.md, .claude/skills/frc-cad/references/3d-builds-workflow.md, .claude/skills/frc-cad/references/parameter-tables.md, .claude/skills/frc-cad/references/onshape-setup.md
- **Maintenance:** Add a validation row for every new CAD capability claim; keep Onshape keys in environment variables only.

### frc-game-strategy

- **Category:** E01–E12, E18–E24
- **Purpose:** Game analysis and match strategy from the official manual: rule citations, Team Updates, scoring and cycle-time models, design-to-game alignment.
- **Activates on:** Any question about the 2027 game rules, scoring, field or match strategy.
- **Depends on:** docs/engineering/knowledge-base/game/README.md, docs/engineering/knowledge-base/sources.md
- **Agents:** frc-rules-checker, frc-performance-analyst
- **Supported tools:** .claude/skills/frc-game-strategy/scripts/match_model.py, .claude/skills/frc-game-strategy/scripts/check_citations.py
- **Verification:** Scoring model tests PASS 4/4; citation checker tests PASS 6/6. Game content pending until Kickoff. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). Evidence: docs/engineering/records/test-log.md, .claude/skills/frc-game-strategy/scripts/test_match_model.py, .claude/skills/frc-game-strategy/scripts/test_check_citations.py, docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-game-strategy/references/manual-analysis.md, .claude/skills/frc-game-strategy/references/scoring-model.md, docs/engineering/knowledge-base/game/rules-index.md
- **Maintenance:** Run Kickoff intake on 2027-01-09; log every Team Update and re-run the rules checker on affected docs.

### frc-electrical

- **Category:** C01–C20, B38
- **Purpose:** Electrical and controls hardware: Systemcore, PDP 2.0, breakers, battery and brownout, wire gauge and drop, CAN topology, Kraken/Talon FX wiring, sensors, radio, troubleshooting, inspection.
- **Activates on:** Wiring, power, breakers, CAN, brownouts, radio, electrical inspection.
- **Depends on:** frc-engineering-calcs, docs/CAN-Networks.md, docs/engineering/records/power-map.md
- **Agents:** frc-integration-auditor, frc-design-reviewer, frc-rules-checker
- **Supported tools:** .claude/skills/frc-engineering-calcs/scripts/frc_calcs.py
- **Verification:** Wire-resistance function covered by the calcs tests (PASS); content review only. Rule values after Kickoff. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). Evidence: docs/engineering/records/test-log.md, docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-electrical/references/power-and-wiring.md, .claude/skills/frc-electrical/references/can-network.md, .claude/skills/frc-electrical/references/inspection.md, .claude/skills/frc-electrical/references/troubleshooting.md
- **Maintenance:** Add breaker and wiring rules from the manual after Kickoff; keep the power map current.

### frc-manufacturing

- **Category:** A28–A32, A34, G01–G02, G10–G11
- **Purpose:** Design for manufacturability with the team's shop tools: CNC router, 3D printers, manual mill and lathe, drill press and bandsaw; fasteners, fits and quality control.
- **Activates on:** How to make a part, which process or material, tolerances, print settings, QC.
- **Depends on:** docs/engineering/knowledge-base/team-profile.md
- **Agents:** frc-design-reviewer
- **Supported tools:** Team shop tools (team-profile.md)
- **Verification:** Content review only. Triggering measured: 6/6 should-load, 4/4 should-not-load (Phase 9, 2026-12-26). Evidence: docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-manufacturing/references/dfm.md, .claude/skills/frc-manufacturing/references/machining.md, .claude/skills/frc-manufacturing/references/3d-printing.md, .claude/skills/frc-manufacturing/references/fasteners-joints.md, .claude/skills/frc-manufacturing/references/qc.md
- **Maintenance:** Record stock materials and fastener standards once the team decides (engineering-standards.md OPEN list).

### frc-team-operations

- **Category:** G03–G09, G12–G17, G20
- **Purpose:** BOM and budget (under $5k), ordering and lead times, build schedule to Chelsea (Mar 12–14) and Lakeview (Apr 1–3), pit operations, spares, packing, and knowledge-base upkeep, and the season maintenance process (version drift, Team Updates, skill issues).
- **Activates on:** BOM, budget, ordering, schedule, pit, spares, packing lists, source registry upkeep. Master skills index upkeep. Version drift and weekly maintenance checks.
- **Depends on:** docs/engineering/knowledge-base/team-profile.md, docs/engineering/knowledge-base/sources.md
- **Agents:** frc-docs-auditor
- **Supported tools:** .claude/skills/frc-team-operations/scripts/check_sources.py, .claude/skills/frc-team-operations/scripts/build_index.py, .claude/skills/frc-team-operations/scripts/check_versions.py, xlsx skill (spreadsheets)
- **Verification:** Source checker tests PASS 6/6; index builder tests PASS 5/5; version checker tests PASS 6/6; registry and index checks PASS. Triggering measured: 6/6 should-load, 4/4 should-not-load (Phase 9, 2026-12-26). Evidence: docs/engineering/records/test-log.md, .claude/skills/frc-team-operations/scripts/test_check_sources.py, .claude/skills/frc-team-operations/scripts/test_build_index.py, .claude/skills/frc-team-operations/scripts/test_check_versions.py, docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-team-operations/references/bom-budget.md, .claude/skills/frc-team-operations/references/schedule.md, .claude/skills/frc-team-operations/references/pit-and-events.md, .claude/skills/frc-team-operations/references/spares-packing.md, docs/engineering/knowledge-base/catalog.md, docs/engineering/maintenance.md, docs/engineering/records/skill-issues.md, docs/engineering/final-deliverables/README.md
- **Maintenance:** Weekly: check_versions.py --online and check_sources.py --online (docs/engineering/maintenance.md); review records/skill-issues.md.

### frc-scouting-analytics

- **Category:** E13–E17, F20, H13, B50
- **Purpose:** Scouting forms and data quality, TBA pre-scouting, team summaries, OPR-style estimates, pick lists and match briefs.
- **Activates on:** Scouting, pick lists, opponent analysis, match data.
- **Depends on:** docs/engineering/knowledge-base/game/README.md, The Blue Alliance API v3
- **Agents:** frc-performance-analyst
- **Supported tools:** .claude/skills/frc-scouting-analytics/scripts/scouting_analytics.py
- **Verification:** Analytics tests PASS 5/5 (OPR recovers known contributions). Game fields after Kickoff. Triggering measured: 6/6 should-load, 4/4 should-not-load, held-out 2/2 (Phase 9, 2026-12-26). Evidence: docs/engineering/records/test-log.md, .claude/skills/frc-scouting-analytics/scripts/test_scouting_analytics.py, docs/engineering/validation/validation-report.md
- **Documentation:** .claude/skills/frc-scouting-analytics/references/form-design.md, .claude/skills/frc-scouting-analytics/references/data-sources.md, .claude/skills/frc-scouting-analytics/references/event-scouting.md, .claude/skills/frc-scouting-analytics/references/pick-list.md
- **Maintenance:** Add game-specific fields after Kickoff; keep the TBA key in an environment variable.

## Agents

| Agent | Reviews | Tools | Status |
|---|---|---|---|
| frc-code-reviewer | Java robot code changes before a PR merges | Read, Grep, Glob | In use since 2026-12-03 |
| frc-design-reviewer | Mechanism, CAD, electrical and calculation packages | Read, Grep, Glob | Built; not trial-run |
| frc-rules-checker | Rule claims against the stored manual, Team Updates and Q&A | Read, Grep, Glob | Built; status-gated until the manual is stored |
| frc-integration-auditor | Whole robot: budgets, CAN map, power map, interfaces, conflicting facts | Read, Grep, Glob | Trial run 2026-12-26 |
| frc-calc-verifier | Recomputes calculations with frc_calcs | Read, Grep, Glob, Bash (python only) | Trial run 2026-12-26 |
| frc-readiness-auditor | Safety, FMEA, batteries, spares, checklists before inspection and events | Read, Grep, Glob | Trial run 2026-12-26 |
| frc-performance-analyst | Scouting, match, log and test data into ranked improvements | Read, Grep, Glob, Bash (python only) | Trial run 2026-12-26 |
| frc-docs-auditor | Sources, evidence labels, untested claims, stale facts, links, secrets | Read, Grep, Glob, Bash (checkers only) | Trial run 2026-12-26 |

Gates, sign-offs and when each agent runs: `docs/engineering/agent-workflow.md`.

## Routing: which skills activate for a request

Skills activate from their descriptions; this table is the intended routing. Whether Claude
actually loads these skills is tested by trigger evals (Phase 9).

| Request | Primary skill | Also loads | Agents to run | Notes |
|---|---|---|---|---|
| "Design a high-performance swerve drivetrain." | **frc-mechanism-design** | frc-engineering-calcs, frc-robot-architecture | frc-calc-verifier, frc-design-reviewer | Kraken X60/X44 on SDS MK5i; budgets from architecture |
| "Create a CAD-ready intake mechanism." | **frc-cad** | frc-mechanism-design, frc-engineering-calcs, frc-manufacturing | frc-design-reviewer | Parameter table first; game-piece size waits for the manual |
| "Calculate the optimal gear ratio for this elevator." | **frc-engineering-calcs** | frc-mechanism-design | frc-calc-verifier | simulate_linear and sweep_ratio; FOC and trapezoidal cases |
| "Develop an autonomous scoring routine." | **frc-java** | frc-game-strategy | frc-code-reviewer, frc-rules-checker | Choreo paths; PATH_FOLLOWING_VERIFIED stays false until tested; scoring after Kickoff |
| "Analyze our robot logs and identify performance problems." | **frc-java** | frc-test-and-reliability | frc-performance-analyst | frc-java log-analysis reference; .hoot logs need exporting first |
| "Evaluate our robot against the BIOCORE scoring objectives." | **frc-game-strategy** | frc-robot-architecture, frc-scouting-analytics | frc-rules-checker, frc-performance-analyst | Needs the stored manual (Kickoff 2027-01-09) |
| "Generate a manufacturing-ready bill of materials." | **frc-team-operations** | frc-cad, frc-manufacturing | frc-design-reviewer | BOM from Onshape structure; xlsx skill for the spreadsheet |
| "Recommend the highest-value robot improvement before our next competition." | **frc-robot-architecture** | frc-test-and-reliability, frc-scouting-analytics | frc-performance-analyst, frc-readiness-auditor | Decision matrix with measured data; one change request at a time |
| "Is the robot ready for the event?" | **frc-test-and-reliability** | frc-team-operations, frc-electrical, frc-java | frc-readiness-auditor, frc-rules-checker | readiness.md; code release checklist |
| "Will the robot tip with the elevator up?" | **frc-engineering-calcs** | frc-robot-architecture | frc-calc-verifier | static_tip_angle_rad and tip_acceleration_mps2 with CG from CAD |
| "How should we wire the PDP 2.0 and CAN bus?" | **frc-electrical** | frc-engineering-calcs | frc-integration-auditor | Power map template; breaker sizes from the manual |
| "Build our pick list for alliance selection." | **frc-scouting-analytics** | frc-game-strategy | frc-performance-analyst | check_quality before ranking |

## Related

- Workflow: `docs/engineering/robot-workflow.md` · Quality standards: `docs/engineering/quality-standards.md`
- Knowledge base: `docs/engineering/knowledge-base/catalog.md`, `sources.md`, `engineering-standards.md`
- Test evidence: `docs/engineering/records/test-log.md`

## Maintenance

- Edit docs/engineering/skills-index.json, then run python -I .claude/skills/frc-team-operations/scripts/build_index.py to regenerate MASTER-INDEX.md. Never edit MASTER-INDEX.md by hand.
- CI (engineering-checks) fails if the index is stale, a skill or agent is missing, a path doesn't exist, or a PASS claim has no test-log row.
- After any skill change: run its script tests and update its verification entry. Trigger evals: rerun docs/engineering/validation/run_trigger_evals.py after changing a skill description.
- Re-verify sources at Kickoff, each Team Update and each vendor release (sources.md).
- Continuous improvement process and event freeze: docs/engineering/maintenance.md.

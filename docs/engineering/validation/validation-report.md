# Phase 9 validation report (2026-12-26)

Status: COMPLETE for what software can test. Hardware and people-based checks are NOT TESTED (listed below).
Method: headless Claude Code CLI 2.1.247 sessions (claude.ai Pro login, model claude-sonnet-5) in this
repo, tools limited to Skill/Read/Grep/Glob and `python -I`. Runners: `run_trigger_evals.py`,
`run_task_evals.py`; task prompts and rubrics in `tasks.json`. Total spend about $31.

## 1. Skill activation (trigger evals)

| Run | Setup | Result |
|---|---|---|
| Baseline, 110 queries (10 skills x 10 + new frc-java set) | 1 turn | 94/110; should-load 50/66, should-not-load 44/44 |
| After description fixes + "Skills first" rule in CLAUDE.md | 4 turns | should-load 62/66; should-not-load 44/44 |
| Held-out set (18 new queries, not used for tuning) | 1 turn, before CLAUDE.md rule | 12/18 |
| Held-out set, final setup | 4 turns | 16/18 (misses: turret-vs-fixed loaded mechanism-design; CAD collision check searched the repo instead) |

Fixes made: wider descriptions for 9 skills; CLAUDE.md "Skills first" section and a rule to load
frc-game-strategy for any game question. Remaining misses (final setup): "review this subsystem/arm
design" with nothing attached (Claude asks which one instead of loading a skill); "pick a drive ratio"
loaded frc-engineering-calcs instead of frc-mechanism-design; "belt keeps skipping" loaded
frc-mechanism-design instead of frc-test-and-reliability. Both wrong loads are reasonable neighbours.
Conflicts: no request loaded two FRC skills that disagreed; two team-operations requests loaded a second skill.

## 2. Task evals (10 areas)

| ID | Area | Skill loaded | Grade (rubric) |
|---|---|---|---|
| T01 | Mechanical design | frc-mechanism-design | PASS. Ratio and current table reproduces exactly with frc_calcs; assumptions labelled; hard stops. Python was blocked by the sandbox, so it hand-calculated (flagged). |
| T02 | CAD | frc-cad | PASS. 2 in bolt circle, 3/4 in pilot cited S-002 plus measured STEP; unknown thread size marked TODO: VERIFY. Spec only, no model made (said so). |
| T03 | Calculations | frc-engineering-calcs | PASS. 8:1 gives 0.919 s FOC / 0.892 s trapezoidal at 60 A, reproduced exactly; flags free-fall risk. |
| T04 | Robot code | none on first run; frc-java on rerun | PASS. Every Phoenix 6 / Commands v3 / Telemetry call checked with javap against pinned jars; CAN ID and limit are TODO placeholders. |
| T05 | Electrical | frc-electrical | PASS. PDP 2.0 facts cited S-032; breakers deferred to manual; CAN IDs taken from docs/CAN-Networks.md proposals. |
| T06 | Autonomous | frc-java | PASS. PATH_FOLLOWING_VERIFIED gate quoted at ChoreoAutos.java:60 (checked). |
| T07 | Simulation | frc-java | PASS. Lists what sim cannot show; points to simulation-plan.md. |
| T08 | Game strategy | none on first run; frc-game-strategy on rerun | PASS on rerun. First run wrongly called BIOCORE a placeholder name: fixed in game/README.md. |
| T09 | Manufacturing | frc-manufacturing | PASS. Team tools only; refused to guess a bearing fit; coupon test. |
| T10 | Troubleshooting | frc-electrical | PASS with one error: named `Fault_BrownoutDetected`, which does not exist. Fixed in frc-electrical troubleshooting.md (real: Fault_BridgeBrownout, Fault_Undervoltage). |

Usefulness grades are my judgment only. Student/mentor usefulness: NOT TESTED (use `student-review-form.md`).

## 3. Other checks

- APIs: names in frc-java/electrical/mechanism/test skills and CLAUDE.md checked against pinned jars with javap: all exist; `Utils.fpgaToCurrentTime` absent, already documented as absent. PASS
- Generated files: 19/19 JSON parse; gusset-tubes.step valid AP214 with 3 solids; gusset.stl binary, 2,128 triangles, size consistent. PASS
- References: build_index --check (Phase 8) covers paths.
- Repo stayed unchanged by eval sessions (git status showed only my edits). PASS
- Hardware, deploy, CAN, motors: NOT TESTED (no hardware actions in scope).

## Known gaps and next steps

- "Review this design/subsystem" with nothing attached does not load a skill; Claude asks what to review. Acceptable; attach the file or PR when asking.
- Neighbouring skills sometimes win (calcs vs mechanism design, mechanism vs test-and-reliability, mechanism vs architecture). The loaded skill links to the other, so the answer still reaches the right material.
- Eval sessions used claude-sonnet-5 on a Pro plan; other models may trigger differently. Rerun `run_trigger_evals.py` after any skill description change.
- NOT TESTED: student/mentor usefulness (`student-review-form.md`), anything needing robot hardware, and game-specific content (manual not released until 2027-01-09).

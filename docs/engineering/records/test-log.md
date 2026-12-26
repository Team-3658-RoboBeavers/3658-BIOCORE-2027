# Test log

Dated record of tests actually run. A claim of "tested" or "PASS" elsewhere must point here or to a
skill's validation table (e.g. `.claude/skills/frc-cad/references/cad-validation.md`). Robot and bench tests get
rows here too, with the robot code commit and who ran them.

| Date | What | Command or procedure | Result | Run by |
|---|---|---|---|---|
| 2026-12-26 | frc-engineering-calcs library | `python -I .claude/skills/frc-engineering-calcs/scripts/test_frc_calcs.py` | PASS 27/27 | Claude (tooling session) |
| 2026-12-26 | frc-game-strategy scoring model | `python -I .claude/skills/frc-game-strategy/scripts/test_match_model.py` | PASS 4/4 | Claude |
| 2026-12-26 | frc-game-strategy citation checker | `python -I .claude/skills/frc-game-strategy/scripts/test_check_citations.py` | PASS 6/6 | Claude |
| 2026-12-26 | frc-scouting-analytics | `python -I .claude/skills/frc-scouting-analytics/scripts/test_scouting_analytics.py` | PASS 5/5 | Claude |
| 2026-12-26 | frc-cad Onshape client (offline) | `python -I .claude/skills/frc-cad/scripts/test_onshape_client.py` | PASS 6/6 | Claude |
| 2026-12-26 | Citation check, whole repo docs and skills | `python -I .claude/skills/frc-game-strategy/scripts/check_citations.py docs .claude` | PASS: 85 files, no issues | Claude |
| 2026-12-26 | Phase 4 agent trial runs (5 agents, real repo content) | Each agent definition followed by a general-purpose subagent | All 5 produced reports in format; definitions revised from trial notes (see agent-workflow.md) | Claude |
| 2026-12-26 | Source checker tests | `python -I .claude/skills/frc-team-operations/scripts/test_check_sources.py` | PASS 6/6 | Claude |
| 2026-12-26 | Source registry, offline (44 sources; all S-IDs cited in docs/.claude exist) | `python -I .claude/skills/frc-team-operations/scripts/check_sources.py` | PASS, 0 problems | Claude |
| 2026-12-26 | Source registry URLs, online | `... check_sources.py --online` | PASS: 43 load; S-044 (ASTM) blocked HTTP 403, noted in registry | Claude |
| 2026-12-26 | Workflow checker tests | `python -I .claude/skills/frc-robot-architecture/scripts/test_check_workflow.py` | PASS 5/5 | Claude |
| 2026-12-26 | Workflow tracker (blank season) | `python -I .claude/skills/frc-robot-architecture/scripts/check_workflow.py` | PASS: 0/13 done, 0 problems | Claude |
| 2026-12-26 | Path check of workflow doc and templates | inline script over backticked paths | PASS (measured-data.md intentionally created on first measurement) | Claude |
| 2026-12-26 | engineering-checks CI commands, run locally (Python 3.14) | 7 skill test suites + check_citations + check_sources + check_workflow | PASS (all) | Claude |
| 2026-12-26 | Index builder tests | `python -I .claude/skills/frc-team-operations/scripts/test_build_index.py` | PASS 5/5 | Claude |
| 2026-12-26 | Master index generated and checked (11 skills, 8 agents, 12 routes) | `python -I .claude/skills/frc-team-operations/scripts/build_index.py --check` | PASS, 0 problems | Claude |
| 2026-12-26 | Phase 9 trigger evals, baseline (110 queries, 11 skills) | `docs/engineering/validation/run_trigger_evals.py` (1 turn) | 94/110: should-load 50/66, should-not-load 44/44 | Claude |
| 2026-12-26 | Phase 9 trigger evals, final setup (after description fixes and CLAUDE.md "Skills first") | `run_trigger_evals.py --turns 4` | should-load 62/66, should-not-load 44/44, held-out 16/18 | Claude |
| 2026-12-26 | Phase 9 task evals (10 areas) | `docs/engineering/validation/run_task_evals.py`, graded against `tasks.json` rubrics | 10/10 PASS (T10 had one wrong fault name, fixed); numbers in T01/T03 reproduced with frc_calcs | Claude |
| 2026-12-26 | Phase 9 API check, skills vs pinned jars | javap over Phoenix 6 26.70.0-alpha-2, WPILib 2027.0.0-alpha-8 jars | PASS: all referenced names exist (Utils.fpgaToCurrentTime documented as absent) | Claude |
| 2026-12-26 | Phase 9 generated-file check | JSON parse; STEP header/schema; STL size | PASS: 19/19 JSON, STEP AP214 3 solids, STL 2,128 triangles | Claude |
| 2026-12-26 | Version checker tests | `python -I .claude/skills/frc-team-operations/scripts/test_check_versions.py` | PASS 6/6 | Claude |
| 2026-12-26 | Pinned version consistency, offline + online | `check_versions.py --online` | PASS offline (4 components, 0 problems); online: WPILib 2027.1-1.0-beta newer; Phoenix 6 jsonUrl HTTP 404; ChoreoLib current | Claude |

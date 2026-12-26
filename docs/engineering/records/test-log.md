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

# Test log

Dated record of tests actually run. A claim of "tested" or "PASS" elsewhere must point here or to a
skill's validation table (e.g. frc-cad `references/cad-validation.md`). Robot and bench tests get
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

---
name: frc-scouting-analytics
description: FRC scouting and match analytics for Team 3658 - scouting form and app design, scouting data model and data quality, pre-scouting from public data (The Blue Alliance API), team performance summaries, OPR-style contribution estimates, consistency and reliability metrics, pick lists and alliance-selection preparation, match strategy briefs against specific opponents, and scouting staffing for a small team at district events. Use for any question about scouting, team or match statistics, pick lists, or alliance selection. Also for pulling team lists, rankings or match results from The Blue Alliance or the FRC Events API, and writing a strategy brief for a specific upcoming match or opponents.
---

# FRC scouting and analytics (Team 3658)

## Gates: check first
- **Game fields:** read the `Manual status:` line in `docs/engineering/knowledge-base/game/README.md`.
  Until the manual is added, design only the **game-agnostic core** (references/form-design.md).
  No scoring actions, point values, field zones or 2027 alliance-selection details. Never borrow
  them from an earlier season.
- **Team facts** (team-profile.md): under 15 students; events **FIM District Chelsea (2027-03-12
  to 03-14)** and **FIM District Lakeview (2027-04-01 to 04-03)**. Staffing plans must fit a
  small team (references/event-scouting.md).

## Rules
1. **Data before opinions, but data has error bars.** Report n (matches seen) with every average.
   Treat a team with 3 matches as uncertain.
2. **Public data first, then our eyes.** Use TBA match results and OPR for every team. Spend
   human scouts on what public data can't show: reliability, defense, mechanism quality, driver
   skill, failure modes.
3. **Tested math only:** `scripts/scouting_analytics.py` (5 tests): `check_quality`,
   `team_summary`, `opr`, `rank_picks`. Say when a number is an estimate (OPR always is).
4. **The pick list is a people decision.** The script ranks by weights the strategy lead and
   drive team choose. It doesn't pick partners.
5. **Respect other teams.** Scouting notes are about robots and play, kept professional. They
   may be seen by others.
6. **API keys stay private:** never commit a TBA key. Read it from an environment variable.

## Workflow
1. **Before Kickoff:** core data model, roles, tools (references/form-design.md).
2. **Kickoff week:** add game fields from the manual with citations; dry-run the form on match
   video once it exists.
3. **Before each event:** pre-scout the team list from TBA (references/data-sources.md).
4. **At the event:** collect, run `check_quality` after every block of matches, fix gaps.
5. **Day before alliance selection:** summaries, OPR, picks (references/pick-list.md).
6. **After the event:** compare our robot's scouted numbers with our own logs. That calibrates
   both the scouts and the robot (frc-test-and-reliability).

## References
| Topic | File |
|---|---|
| Form design and data model | references/form-design.md |
| Public data (TBA API) | references/data-sources.md |
| Pick list and alliance-selection prep, match briefs | references/pick-list.md |
| Staffing and scouting at an event | references/event-scouting.md |

## Related
frc-game-strategy (rules, scoring model) · frc-team-operations (event logistics) · xlsx skill
(spreadsheets)

---
name: frc-game-strategy
description: 2027 FRC BIOCORE game analysis and match strategy for Team 3658 - reading and citing the official game manual, rule interpretation, tracking Team Updates and Q&A, scoring opportunity and cycle-time analysis, expected match contribution, autonomous/teleop/endgame strategy, alliance and defensive strategy, and design-to-game alignment. Use for any question about the 2027 game rules, scoring, field, match strategy, or what the robot should prioritize. Use it even before Kickoff: it checks whether the manual is stored and stops invented rules. Also for point values, endgame or auto scoring, penalties, Team Update or Q&A changes and what they mean for the design.
---

# FRC game strategy (BIOCORE 2027)

## Status gate: check first

Before answering, read the `Manual status:` line in `docs/engineering/knowledge-base/game/README.md`
and check sources.md (S-009, S-010).
- **If it says NOT YET ADDED:** say so. Do not invent field geometry, scoring
  values, match timing, robot limits, game pieces or game-specific mechanisms. Not even
  "probably", and never from earlier seasons. Offer the methods and templates below with
  placeholders, or help set up for Kickoff.
- **If it names a manual version:** every rule claim cites the manual section or rule number and the manual
  version or Team Update that last changed it.

## Rules

1. **Cite or don't claim.** Format: `[GM §6.4.2, v1 2027-01-09]` or `[G205, TU03]`. For
   interpretations, quote the rule text you rely on (short) and say "interpretation, not official".
   Recommend the official Q&A for anything ambiguous that matters.
2. **Official over community.** Community analysis (forums, other teams' videos) can suggest
   ideas but never overrides the manual, Team Updates or Q&A.
3. **Numbers are estimates.** Cycle times and success rates are assumptions until measured from
   our robot or from match video. Label them and run the sensitivity check.
4. **Strategy feeds design** through frc-robot-architecture (capability priorities →
   requirements). Changes after design freeze go through an ECR.

## Kickoff-day workflow (references/manual-analysis.md)
1. Get the official manual, field drawings and CAD from FIRST. Record them in sources.md with
   version and date. Save the game summary under `docs/engineering/knowledge-base/game/`.
2. Extract: match timeline, every scoring action and its points, ranking points, robot
   constraints (size, weight, extension, height), field elements and dimensions, game pieces,
   penalties that constrain design.
3. Score model: fill references/scoring-model.md's table and run `scripts/match_model.py` for
   candidate robot capability sets.
4. Rank capabilities by expected points per match and by risk. Hand the result to
   frc-robot-architecture.
5. Start the Team Update log (`game/team-updates.md`).

## Checking citations
- `python .claude/skills/frc-game-strategy/scripts/check_citations.py docs .claude` lists citations
  with no version tag and citations older than a Team Update or Q&A that changed that rule. Run it
  after every Team Update. It has 6 tests.
- The **frc-rules-checker** agent (read-only) checks whether claims match the stored rules. Use it
  before design reviews, design freeze and events.

## Related skills
frc-robot-architecture · frc-engineering-calcs · frc-scouting-analytics (planned) ·
frc-rules-checker agent

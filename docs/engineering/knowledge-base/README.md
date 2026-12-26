# Team 3658 engineering knowledge base

Skills cite this folder instead of carrying numbers inside their SKILL.md files.

| File | Contents |
|---|---|
| sources.md | Registry of every external source: URL, date, season, hardware, software version, type, status, review date |
| catalog.md | The 18 knowledge categories: which sources apply, status and gaps |
| engineering-standards.md | Team standards that are decided, and the open list |
| team-profile.md | Team facts that skills must not guess (tools, budget, people, hardware). Most items confirmed by the team 2026-12-26; open items are marked. |
| game/ | Kickoff intake: manual status, rules index, Team Update log (empty until Kickoff) |
| (as measured) measured-data.md | Measured efficiencies, μ, battery resistance, cycle times, with test IDs |

Maintenance: when any skill uses a new source, add it to sources.md and run
`python -I .claude/skills/frc-team-operations/scripts/check_sources.py`. At Kickoff, and after each Team
Update or vendor release, re-review the affected rows. Changes go through the same review process
as robot code: a PR with review.

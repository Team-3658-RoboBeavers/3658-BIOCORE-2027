# 2027 game knowledge base (BIOCORE)

Manual status: NOT YET ADDED (official manual expected at Kickoff, 2027-01-09)

Known before Kickoff [S-018]: the game is officially named **BIOCORE presented by Haas**, part of
the FIRST CANOPY season. Kickoff is 2027-01-09 at 12:00 ET, when FIRST also releases the game manual
encryption code. Nothing else about the game (rules, field, scoring, timing) is known yet.

Until the status line above names a manual version, skills and agents must treat every
game-specific claim as unverified and must not invent rules, dimensions, scores or timing.

## Files

| File | Contents | Filled when |
|---|---|---|
| summary.md | Game summary with a citation on every row (template in `.claude/skills/frc-game-strategy/references/manual-analysis.md`) | Kickoff day |
| rules-index.md | Design-relevant rules: number, short quote, meaning, design impact, confidence | Kickoff week |
| team-updates.md | Team Update and Q&A log; drives citation staleness checks | Every Team Update / Q&A answer |
| manual/ | The official PDFs as downloaded (manual, field drawings), named with version and date | Kickoff and each manual revision |

## Kickoff intake checklist
1. Download the manual and field drawings from FIRST's official site only. Put them in `manual/`
   with version and date in the file name, and record the URL and date in sources.md (S-009, S-010).
2. Change the `Manual status:` line to: `Manual status: ADDED, <version>, <date>; last Team Update: none`.
3. Fill summary.md, citing every row. Then fill rules-index.md for design-relevant rules.
4. Run the citation check (below) and the frc-rules-checker agent on the architecture and
   requirements docs.
5. Open a PR. Rule data gets the same review as robot code.

After each Team Update: add a row to team-updates.md, update the status line, run the check, and
fix every stale citation it lists.

## Citation check
From the repo root:
`python -I .claude/skills/frc-game-strategy/scripts/check_citations.py docs .claude`
It lists rule citations that have no version tag, and citations older than a Team Update that
changed that rule. It doesn't judge whether a claim is correct; the frc-rules-checker agent and
people do that.

# Pick list and alliance-selection prep

The alliance-selection process (how many alliances, picks, declines) is defined in the 2027
manual. Cite it once added; until then don't assume details.

## Method
1. **Know what our alliance needs.** From frc-game-strategy: which roles win matches this year,
   and what our robot does well and badly. Pick to complement, not to duplicate.
2. **Build per-team stats:** `team_summary` for each scouted metric (mean, stdev, n, recent mean),
   `opr` from official alliance scores (TBA), plus reliability (breakdowns per match).
3. **Hard filters** (`require`): must-have capabilities, minimum reliability.
4. **Weights:** set by the strategy lead and drive team; negative weights for fouls and
   breakdowns. Run `rank_picks`. Then **re-rank by people** using notes and video. The script is
   the starting order.
5. **Do-not-pick list:** robots with repeated unsafe or unreliable behavior, with the evidence.
6. **Live list during selection:** pass `exclude` (picked teams) and re-run. Keep a printed
   backup.
7. Weight recent matches more if a team fixed a problem (`recent_mean`). Check with their pit.

## Match strategy brief (per qualification match)
Partners' and opponents' strengths and weaknesses (summaries + notes), the likely opponent plan,
our plan and auto choice, defense yes/no, one-line endgame plan. Keep it to one page and give it
to the drive coach before queueing.

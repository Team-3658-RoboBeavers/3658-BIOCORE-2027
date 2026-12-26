# Scouting form and data model

## Game-agnostic core (build now)
| Field | Type | Why |
|---|---|---|
| event, match (e.g. Q12), team, alliance color, station | keys | joins with TBA data |
| scout name | text | follow up on odd data |
| robot showed up / moved in auto | yes-no | basic reliability |
| broke down / tipped / lost comms (with time) | yes-no + text | reliability is the top pick criterion for most alliances |
| defense played / received (rating 0–3) | int | public data doesn't show it |
| fouls observed | int + text | cross-check with the official foul totals |
| driver skill (rating 1–5) | int | subjective: keep the scale definitions on the form |
| notes | short text | anything the fields miss |

## Game fields (after Kickoff)
For each scoring action in `game/summary.md`, one count or yes-no field per match period, named
the same as in the scoring-model table (frc-game-strategy) so the analysis lines up. Cite the
rule each field comes from. Keep the form to what one scout can record live without missing play.

## Data rules
- One row per team per match. Columns match the CSV the script reads (`match`, `team`, metrics).
- Rating scales have written definitions on the form ("3 = stopped a scoring cycle most times").
- Run `check_quality` (duplicates, missing teams) after every block of matches.

## Tools (pick by team capacity)
| Option | Pros | Cons |
|---|---|---|
| Paper + spreadsheet entry | Zero tech risk | Entry time; transcription errors |
| Shared spreadsheet or form on phones/tablets | Fast to build | Needs connectivity; check event Wi-Fi rules |
| Dedicated scouting app (open source or built) | Best data | Build and test time the team may not have |
With fewer than 15 students, a spreadsheet-based form is usually the right first season choice.

# Manual analysis and rule tracking

## Game summary template (`docs/engineering/knowledge-base/game/summary.md`)

```
Source: 2027 Game Manual <version, date, URL>      Last Team Update applied: <TUnn, date>
Match timeline: auto <s> | teleop <s> | endgame window <s>   [cite]
Scoring actions: table below                                [cite each row]
Ranking points: <conditions>                                [cite]
Robot constraints: perimeter, height, extension, weight, bumpers, other   [cite each]
Field: key dimensions and elements, AprilTag layout source  [cite; link field CAD]
Game pieces: size, mass, material, quantity, how introduced [cite]
Design-relevant penalties: <rule, what it forbids>          [cite]
Open questions -> Q&A candidates
```

| Action | Period | Points | Where on field | Constraints | Cite |
|---|---|---|---|---|---|

## Reading the rules (interpretation discipline)
- Read the definitions section first. Many rules hinge on defined terms.
- For each design-relevant rule, record: rule text (short quote), plain-English meaning, what it
  forces or forbids in design, and our confidence (Clear / Ambiguous → Q&A).
- Never resolve an ambiguity in our favor without saying so. Design to the conservative reading
  until Q&A answers.

## Tracking (Team Updates and Q&A)

| Date | Source (TU nn / Q&A #) | Rule(s) changed | Change | Impact on our design / code / strategy | Action + owner |
|---|---|---|---|---|---|

After each Team Update, re-check every requirement and strategy claim that cites a changed rule.
Log rows go in `docs/engineering/knowledge-base/game/team-updates.md`. `scripts/check_citations.py`
lists stale citations mechanically. The frc-rules-checker agent checks the claims themselves.

## Field coordinates warning (software)
WPILib 2027.1 beta moved the field origin to the field center with +X toward blue (see
docs/Software-Compatibility.md). Field positions from the manual and CAD must be converted into
whatever convention the robot code uses at the time. Write down which convention every
coordinate table uses.

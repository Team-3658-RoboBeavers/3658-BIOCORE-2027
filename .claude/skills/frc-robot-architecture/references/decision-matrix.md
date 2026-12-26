# Weighted decision matrix and trade studies

## Procedure
1. Fix the criteria and **weights before scoring** (weights sum to 100). Record who set them.
2. Score each option 1–5 per criterion, with a one-line justification **and evidence** (a
   calculation, a prototype result, or a reference). A score with no justification gets flagged.
3. Total = Σ weight × score. Show the full table, not just the winner.
4. **Sensitivity check:** change each of the top three weights by ±25% and see whether the winner
   changes. If it does, the decision is close. Say so, and name the test that would break the tie.
5. Watch for an option that scores very low on reliability or schedule but wins on total. That's
   a warning sign. Show it explicitly.

## Default criteria (adjust weights per season)

| Criterion | Suggested starting weight | Evidence source |
|---|---|---|
| Expected scoring impact | 25 | strategy analysis |
| Reliability / repeatability | 15 | prototype tests, FMEA |
| Development time and schedule risk | 15 | team capacity |
| Manufacturing complexity (our tools) | 10 | frc-manufacturing |
| Programming and controls complexity | 10 | frc-java |
| Weight | 5 | budget |
| Cost | 5 | budget |
| Repairability | 5 | design-for-repair review |
| Driver usability | 5 | driver input |
| Testing required | 5 | test plan size |

These starting weights are a team-discussion starter, not a standard.

## Trade studies (one subsystem decision)

```
Decision: <e.g. elevator vs. arm for scoring at height H>
Requirement(s) driving it: R-0xx
Options: A, B, (C)
Calculations: <frc-engineering-calcs outputs for each option, with inputs>
Prototype data: <if any, with n and conditions>
Matrix: <subset of criteria>
Recommendation + confidence (High/Med/Low) + what would change it
```

## Performance per dollar and per pound
Value ratio = expected points contribution ÷ cost (or ÷ mass). Use it to choose between upgrades
when the budget or weight is tight. Never use it to justify cutting safety or reliability margin.

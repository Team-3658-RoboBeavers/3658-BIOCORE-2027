# Robot requirements document (template)

## §1 Capability priority (from strategy)

| Rank | Capability | Expected points or match value | Source (rule, analysis) | Must / Should / Could |
|---|---|---|---|---|
| 1 | `<capability>` | `<estimate + method>` | `<manual section or strategy doc>` | |

Expected value = points × success probability × attempts per match. Show the estimate method.
Before Kickoff, every row stays a placeholder.

## §2 Requirements table

Each requirement must be **measurable** and **verifiable**. "Fast intake" is not a requirement.
"Acquire a game piece from the floor in under X s from contact, 9 times out of 10" is.

| ID | Requirement | Metric and target | Source / rationale | Verification method | Status |
|---|---|---|---|---|---|
| R-001 | Robot meets the frame perimeter and height limits | per manual `<section>` | Game manual `<rule>` | CAD measurement + inspection checklist | open |
| R-0xx | `<mechanism performance>` | `<number, unit, success rate>` | strategy §1 rank `<n>` | `<test plan ID>` | open |

Verification methods: Analysis (calculation) · Inspection (look or measure) · Demonstration
(it works) · Test (measured against the target). Each Test links to a test plan in
frc-test-and-reliability.

## §3 Constraints

- Rules: robot weight, perimeter, height, extension, bumpers, electrical. **Cite the 2027 manual
  sections. Do not copy limits from earlier seasons.**
- Team: budget `<$>`, build hours `<h>`, machine tools `<list>`, student skill areas `<list>`.
- Carry-over: existing hardware and code (swerve, Systemcore, vision).

## §4 Change log

Every requirement change records the date, who approved it, why, and the affected subsystems.

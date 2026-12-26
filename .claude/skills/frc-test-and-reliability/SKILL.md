---
name: frc-test-and-reliability
description: Testing, validation and reliability engineering for FRC Team 3658 robots - prototype experiment plans, mechanism performance tests, integration tests, FMEA (failure mode and effects analysis), design reviews, failure analysis after a breakdown, design for rapid repair, competition readiness checks, and continuous improvement from test and match data. Use for "how do we test this", "is it ready", "why did it break", "what could fail", "review this design", "prototype plan", or before any event. Also for "are we ready for the event", reviewing a design before parts are cut, inspection prep, and fixing repeat failures.
---

# FRC testing and reliability

A mechanism that works once in the shop is not a mechanism that works in 12 qualification
matches. This skill turns claims into evidence and surfaces failures before they happen on the
field.

## Rules

1. **Status words mean something.** Predicted (calculation) → Demonstrated (it worked) →
   Measured (n trials, conditions recorded) → Validated (measured and met the requirement's
   acceptance band). Never upgrade a status without the evidence. Anything that needs hardware
   that wasn't tested is **NOT TESTED**.
2. **Write the acceptance criterion before the test**, tied to a requirement ID
   (frc-robot-architecture requirements.md).
3. **Safety first in every test plan:** hazards, guarding, who can enable, the e-stop plan, and
   PPE. Robot code tests follow the robot repo's commissioning procedure and safety gates. Claude
   never enables, deploys or actuates hardware.
4. **Fix root causes, not symptoms** (failure-analysis.md). At events, apply the dependable fix
   plus a fallback; do the redesign afterwards.

## What to use

| Situation | Reference |
|---|---|
| Plan a prototype or experiment | test-plan.md §Prototype |
| Measure mechanism performance or reliability | test-plan.md §Performance, §Reliability |
| Subsystem / integration test | test-plan.md §Integration |
| What could fail? | fmea.md |
| Something broke | failure-analysis.md |
| Design review (any discipline) | design-review.md |
| Event readiness | readiness.md |
| Statistics, sample sizes, uncertainty | frc-engineering-calcs references/uncertainty.md |

## Outputs
Test plans and results as tables (xlsx skill for spreadsheets, or a shared doc), FMEA
worksheets, review findings ranked by severity, and readiness reports with explicit NOT TESTED items.

## Explaining to students
Make students predict the result and write the pass/fail line before every test. When a test
fails, that is the valuable outcome. Celebrate finding the failure in the shop instead of on the field.

## Related skills
frc-engineering-calcs (predictions, uncertainty) · frc-robot-architecture (requirements, gates,
ECRs) · frc-java (software tests, commissioning, the frc-code-reviewer agent) · frc-team-operations
(spares, pit, maintenance, 2d)

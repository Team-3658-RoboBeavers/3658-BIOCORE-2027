# Design gates, freeze and change control

## Gates

| Gate | Entry criteria | Exit evidence |
|---|---|---|
| Concept review | Requirements v1, 3+ concepts, decision matrix | Selected architecture + top risks + prototype list |
| Preliminary design review (per subsystem) | Calcs, prototype data, CAD layout | Design-review checklist passed (frc-test-and-reliability), weight within allocation |
| Critical design review | Detailed CAD, BOM, manufacturing plan, wiring plan, control plan | Release to manufacturing |
| Integration review | Built subsystems, bench-tested | Integration test plan passed |
| Competition readiness | Driver practice hours, reliability tests | Readiness checklist (frc-test-and-reliability) |

Reviews are run by people. Claude can prepare the packet, and the review agents in
`docs/engineering/agent-workflow.md` (design reviewer, calc verifier, rules checker, integration
auditor) give read-only second opinions. **The team decides.** Stage-by-stage workflow:
`docs/engineering/robot-workflow.md`.

## Design freeze
- After freeze, changes go through change control. The default answer to "can we change it?" is
  "show the evidence and the risk".
- Freeze dates go on the build schedule (frc-team-operations).

## Engineering change request (ECR)

```
ECR-<n>  Date:  Requested by:
Change:  <what>
Why:     <evidence: test data, match data, failure>
Affects: <mechanical / electrical / software / strategy / weight / cost>
Risk if we do it / if we don't:
Test to validate:
Approved by: <mentor + subsystem lead>   Status:
```

Software changes also follow the robot repo's PR rules (review + CI). Claude never silently
modifies approved designs or validated robot code.

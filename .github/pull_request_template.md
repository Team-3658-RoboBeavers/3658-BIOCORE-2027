## What and why

## Checklist (docs/engineering/quality-standards.md)
Tick what applies; write "n/a" for areas this PR doesn't touch.

**Software**
- [ ] APIs checked against the pinned versions; unknowns marked `// TODO: VERIFY`
- [ ] Builds and tests pass in CI; simulation run where it applies
- [ ] frc-code-reviewer run on robot code changes
- [ ] No deploy, enable, firmware or device-config step done without approval; safety gates unchanged or changed with test evidence

**Mechanical / CAD**
- [ ] Calculations with units and margins (frc-calc-verifier run); material and tolerances stated
- [ ] Manufacturable with team tools; design reviewer run for PDR/CDR

**Electrical**
- [ ] Power map and CAN map updated; breaker and wire sizes cite the manual

**Strategy / rules**
- [ ] Rule claims cite the stored manual or Team Update (frc-rules-checker run)

**Docs and evidence**
- [ ] Claims labeled `[FACT S-0xx]`, `[ASSUMPTION]`, `[MEASURED date]` or `[SPECULATION]`
- [ ] "Tested" claims have a test-log row; untested items say NOT TESTED
- [ ] Engineering checks CI job passes

**Students**
- [ ] A student can explain the change; design changes include a **Why** section

# Engineering quality standards (mandatory)

Phase 7 (2026-12-26). These apply to every engineering output: designs, calculations, CAD,
code, wiring, strategy and documents, whether a person or Claude wrote it. Each item says what
enforces it. An output that misses an item is not done; mark it NOT TESTED or "draft" instead.
Mentors and students make the final call on every gate.

## Evidence labels (Research)
Separate what is known from what is guessed. In design packets, trade studies, reviews and
reports, label each claim that drives a decision:

| Label | Meaning | Must include |
|---|---|---|
| `[FACT S-0xx]` | Verified fact from a source | Registry ID (knowledge-base/sources.md) or game citation `[GM §x.y, vN]` |
| `[ASSUMPTION]` | Engineering assumption | Why it is reasonable and the test that will check it |
| `[MEASURED YYYY-MM-DD]` | Experimental finding | A matching row in `records/test-log.md` |
| `[SPECULATION]` | Idea or guess | Nothing; never use it to justify a gate |

Enforced by: frc-docs-auditor (flags unlabeled decision claims in design packets), reviewers at
each gate.

## Mechanical
- Calculations for every load, speed, current and deflection that sizes a part, using
  `frc_calcs` (or a shown formula), with units on every number. Enforced by: frc-calc-verifier.
- Margins stated: safety factor on structure and load paths, current headroom, traction vs.
  wheel force. Enforced by: frc-design-reviewer.
- Tolerances and fits on drawings for bearing bores, shaft fits and mating parts; default
  tolerances follow engineering-standards.md (currently OPEN: team decides).
- Material and stock stated (alloy, temper, thickness); properties as `[FACT]` or
  `[ASSUMPTION]`.
- Manufacturable with the team's tools (knowledge-base/team-profile.md) per
  `.claude/skills/frc-manufacturing/references/dfm.md`. Enforced by: frc-design-reviewer.
- Motors: Kraken X60 or X44, FOC and trapezoidal cases checked for load-holding mechanisms.
- Reviews: PDR and CDR per `robot-workflow.md` Stage 5, with the agent reports filed.

## Software
- Code review: every PR to `main` needs 1 approval, plus the frc-code-reviewer agent for robot code.
- Dependency verification: pinned versions only (docs/Software-Compatibility.md); every API
  checked against the pinned jar (javap) or docs for that version; unknowns marked
  `// TODO: VERIFY`. Enforced by: frc-java skill, frc-code-reviewer.
- Compilation and tests: CI "test (ubuntu-latest)" and "test (windows-latest)" run
  `./gradlew build` (required checks). Unit tests for logic that can be tested off-robot.
- Simulation: command logic and autonomous paths run in WPILib simulation before on-robot
  tests where possible (robot-workflow.md Stage 8).
- Safe deployment: no deploy, enable, actuation, firmware or device-config change without
  explicit approval for that action; mechanisms tested at low output first, supervised; the
  four safety gates stay false until their tests are recorded. Enforced by: robot repo
  `CLAUDE.md`, `docs/Robot-Commissioning.md`.

## Electrical
- Wiring verified against `records/power-map.md` and the CAN map (`docs/CAN-Networks.md`),
  device by device, with date and initials. Enforced by: frc-integration-auditor.
- Protection: every branch has a breaker sized per the manual (cited); wire gauge matches the
  breaker. PDP 2.0 has no per-channel current sensing: current budgets use Talon FX telemetry.
- Manufacturer compatibility: CTRE firmware, Phoenix version and license year match
  (Pro features need matching firmware, API and license year); WPILib, vendordeps and Systemcore
  image per the compatibility matrix (S-011).
- Compliance: inspection items checked against the stored manual
  (`.claude/skills/frc-electrical/references/inspection.md`). Enforced by: frc-rules-checker.

## Game strategy
- Every rule claim cites the stored official manual, Team Update or Q&A; never memory or past
  seasons. Enforced by: frc-rules-checker, `check_citations.py`.
- Scoring analysis shows its inputs (cycle times, success rates) and their source: measured,
  scouted or `[ASSUMPTION]`. Enforced by: frc-performance-analyst, reviewers.

## Safety (never bypassed)
Claude and the team never recommend or perform bypassing: robot safety systems (enable/disable,
the four code safety gates, current and soft limits, hard stops), protective devices (breakers,
fuses, guards, battery protection), inspection requirements, or competition safety rules.
A safety concern stops the work until a mentor resolves it.

## Student development
- Design packets, trade studies and reviews include a short **Why** section: the reasoning, the
  alternatives considered, and what to measure to check the choice.
- When a student asks to learn, Claude uses Mentor mode (robot repo `CLAUDE.md`): explains the
  principle, asks for a prediction, and leaves the decision with the student.
- Generated work is reviewed by a student who can explain it before it passes a gate.

## Automatic checks (CI)
The "engineering-checks" job (`.github/workflows/engineering-checks.yml`) runs on every push and
pull request: all skill script tests, the citation checker, the source registry checker
(offline) and the workflow tracker checker. To make it mandatory, a repo admin adds it as a
required status check in branch protection.

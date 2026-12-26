# Team 3658 engineering standards

Only decisions the team has made are recorded as standards. Everything else is **OPEN** until the
team decides; Claude must not fill those in.

## Decided
| Area | Standard | Decided by / source |
|---|---|---|
| Motors | Kraken X60 or X44 with integrated Talon FX on every actuator; other motors only by change request | Team, 2026-12-26 (team-profile.md) |
| Motor control | Phoenix 6 with 2027 Phoenix Pro licenses; FOC is the normal mode; check the trapezoidal case for load-holding mechanisms | Team, 2026-12-26 |
| Software stack | Java 25, WPILib/GradleRIO 2027.0.0-alpha-8, Commands v3, Systemcore, pinned vendordeps; WPILib 2027 beta not adopted | Robot repo CLAUDE.md, docs/Software-Compatibility.md |
| CAD | Onshape is the source of truth; 3D Builds for quick studies, exported as STEP | Team, 2026-12-26 (frc-cad) |
| Power distribution, radio | CTRE PDP 2.0 (S-032); Robot Radio VH-109 (S-033) | Team, 2026-12-26 |
| Safety gates | Four code gates stay false until their tests are recorded | Robot repo CLAUDE.md |
| Hardware actions | No deploy, enable, actuation, firmware or device-config change without explicit approval for that action | Robot repo CLAUDE.md |
| Sources and citations | External facts cite sources.md IDs; game rules cite `[GM §x.y, vN date]` or `[G205, TU03]` | sources.md, frc-game-strategy |
| Test evidence | "Tested" means a dated row in records/test-log.md or a validation table; otherwise NOT TESTED | records/test-log.md |
| Reviews | Gates, agents and human sign-offs per agent-workflow.md; code PRs need 1 approval and CI | agent-workflow.md, branch protection |

## OPEN (team to decide)
- Units for drawings and CAD (inch, metric or mixed) and default tolerances.
- Standard fasteners (thread sizes, head styles), threadlocker and torque practice.
- Standard tube sizes and wall thicknesses, plate thicknesses, and stock materials on hand.
- Bearing, shaft and hub standards (hex size, bearing families).
- Wiring standards: connector types, wire colors, labeling scheme, strain relief.
- CAN ID scheme for mechanisms (drivetrain IDs exist in code; the rest is unassigned).
- Part numbering and drawing revision scheme in Onshape.
- Battery numbering and the analyzer pass/retire threshold.

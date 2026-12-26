# Deliverable 14: remaining dependencies and human decisions (2026-12-26)

Claude cannot complete these; a person must. Mentors and students keep final authority.

## Decisions

| # | Decision | Context | Needed by |
|---|---|---|---|
| D1 | Stay on WPILib 2027.0.0-alpha-8 or move to 2027.1-1.0-beta (+ Phoenix 6 2027) | `08-robot-programming-integration.md` | 2027-01-02 |
| D2 | Adopt, change or reject Stage 13 (at-event code-change policy) | `../robot-workflow.md` (PROPOSED) | 2027-03-05 |
| D3 | Engineering standards still OPEN: units/tolerances, fasteners, stock, bearings/hex, wiring/connectors, mechanism CAN IDs, part numbering, battery numbering and retire threshold | `../knowledge-base/engineering-standards.md` | Before Stage 5 (2027-02-05) |
| D4 | Make `engineering-checks` a required status check on `main` | Repo admin setting | Any time |
| D5 | Adopt the weekly maintenance session and name who runs it | `../maintenance.md` | 2027-01-09 |
| D6 | Owners for each area in the roadmap | `13-roadmap.md` | Kickoff week |

## Actions only a person can do

| # | Action | Why |
|---|---|---|
| A1 | Confirm both Onshape API keys pasted in chat earlier are deleted in Onshape | They were exposed; the new key lives in environment variables |
| A2 | Re-upload `frc-java` to claude.ai (and any other skills used there) | Descriptions changed in Phase 9 |
| A3 | Check Pro license status of every CTRE device in Tuner X | FOC policy depends on it |
| A4 | Send an Onshape Part Studio link for the mass-property test | frc-cad mass check is NOT TESTED |
| A5 | Run 3–5 usefulness reviews with students and mentors | `../validation/student-review-form.md` |
| A6 | Find the current Phoenix 6 2027 vendordep URL in CTRE docs | Existing `jsonUrl` returns 404 |
| A7 | Record router capability on aluminum and machine offsets | frc-manufacturing guidance depends on it |

## External dependencies

- Official game manual and Team Updates (from 2027-01-09).
- Robot hardware for commissioning and the four safety gates.
- Vendor releases (WPILib, CTRE, Choreo, PhotonVision) and Systemcore images.

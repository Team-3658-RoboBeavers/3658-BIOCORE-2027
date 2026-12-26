# Source registry

Rules: official FIRST, WPILib and manufacturer sources outrank community sources. Community
material can supplement them but never override them. **No entry without a real URL or file
path.** "Verified" means someone read the source and checked the specific values used.
Re-review anything older than one release cycle before relying on it.

| ID | Source | URL / location | Published / version | Season | Applies to | Status | Last reviewed |
|---|---|---|---|---|---|---|---|
| S-001 | WCP Kraken X60 motor performance | https://docs.wcproducts.com/welcome/electronics/kraken-x60/kraken-x60-motor/overview-and-features/motor-performance.md | No date on page | any | Kraken X60 | **Verified** (values in frc_calcs.MOTORS) | 2026-12-26 |
| S-002 | WCP Kraken X60 physical specifications | …/kraken-x60-motor/overview-and-features/physical-specifications.md | No date on page | any | Kraken X60 | **Verified** (mass, dimensions) | 2026-12-26 |
| S-003 | WCP Kraken X44 motor performance | https://docs.wcproducts.com/welcome/electronics/kraken-x44/kraken-x44-motor/overview-and-features/motor-performance.md | No date on page | any | Kraken X44 | **Verified** | 2026-12-26 |
| S-004 | WCP Kraken X44 physical specifications | …/kraken-x44-motor/overview-and-features/physical-specifications.md | No date on page | any | Kraken X44 | **Verified** | 2026-12-26 |
| S-005 | CTRE Minion product page | https://store.ctr-electronics.com/products/minion-brushless-motor | — | any | Minion | **Not retrieved** (HTTP 429) | — |
| S-006 | SDS MK5i product page | https://www.swervedrivespecialties.com/products/mk5i-swerve-module | — | any | MK5i swerve | **Not retrieved** (HTTP 429) | — |
| S-007 | Robot repo CLAUDE.md and docs/ (CAN-Networks, Choreo-Autonomous, PhotonVision-Setup, Robot-Commissioning, Software-Compatibility) | github.com/Team-3658-RoboBeavers/3658-BIOCORE-2027 | main @ PR #9 | 2027 | Team stack | **Team source of truth** (internal) | 2026-12-26 |
| S-008 | WPILib documentation | https://docs.wpilib.org | Must match pinned GradleRIO 2027.0.0-alpha-8 | 2027 | Software | Official. Pages are cited per use in frc-java; not catalogued here yet | — |
| S-009 | 2027 FRC Game Manual (BIOCORE) | Released at Kickoff, 2027-01-09 | — | 2027 | Rules, field, scoring | **Pending**: add on release, then track Team Updates | — |
| S-010 | 2027 official field drawings and CAD | Released at Kickoff | — | 2027 | Field geometry | **Pending** | — |

## Pending categories (add as they are read, never pre-filled)
Team Updates · Systemcore docs · CTRE Phoenix 6 docs (pinned 26.70.0-alpha-2) · PhotonVision docs
(pinned dev build) · Choreo docs · REV (not our stack) · material property references (alloy and
temper) · wire gauge resistance tables · vendor CAD libraries.

# Source registry

Rules: official FIRST, WPILib and manufacturer sources outrank community sources. Community
material can supplement them but never override them. **No entry without a real URL or file
path.** "Verified" means someone read the source and checked the specific values used.
Re-review anything older than one release cycle before relying on it.

| ID | Source | URL / location | Published / version | Season | Applies to | Status | Last reviewed |
|---|---|---|---|---|---|---|---|
| S-001 | WCP Kraken X60 motor performance | https://docs.wcproducts.com/welcome/electronics/kraken-x60/kraken-x60-motor/overview-and-features/motor-performance.md | No date on page | any | Kraken X60 | **Verified** (values in frc_calcs.MOTORS) | 2026-12-26 |
| S-002 | WCP Kraken X60 physical specifications | https://docs.wcproducts.com/welcome/electronics/kraken-x60/kraken-x60-motor/overview-and-features/physical-specifications | No date on page | any | Kraken X60 | **Verified** (mass, dimensions) | 2026-12-26 |
| S-003 | WCP Kraken X44 motor performance | https://docs.wcproducts.com/welcome/electronics/kraken-x44/kraken-x44-motor/overview-and-features/motor-performance.md | No date on page | any | Kraken X44 | **Verified** | 2026-12-26 |
| S-004 | WCP Kraken X44 physical specifications | https://docs.wcproducts.com/welcome/electronics/kraken-x44/kraken-x44-motor/overview-and-features/physical-specifications.md | No date on page | any | Kraken X44 | **Verified** | 2026-12-26 |
| S-005 | CTRE Minion product page | https://store.ctr-electronics.com/products/minion-brushless-motor | — | any | Minion | **Partial**. Not used: the team runs Kraken X60/X44 only | 2026-12-26 |
| S-006 | SDS MK5i product page | https://www.swervedrivespecialties.com/products/mk5i-swerve-module | — | any | MK5i swerve | **Verified** (ratios, steer, wheel, weight → fc.SDS_MK5I; published free speeds reproduced by test) | 2026-12-26 |
| S-007 | Robot repo CLAUDE.md and docs/ (CAN-Networks, Choreo-Autonomous, PhotonVision-Setup, Robot-Commissioning, Software-Compatibility) | github.com/Team-3658-RoboBeavers/3658-BIOCORE-2027 | main @ PR #9 | 2027 | Team stack | **Team source of truth** (internal) | 2026-12-26 |
| S-008 | WPILib documentation | https://docs.wpilib.org | Must match pinned GradleRIO 2027.0.0-alpha-8 | 2027 | Software | Official. Pages are cited per use in frc-java; not catalogued here yet | — |
| S-009 | 2027 FRC Game Manual (BIOCORE) | Released at Kickoff, 2027-01-09 | — | 2027 | Rules, field, scoring | **Pending**: add on release, then track Team Updates | — |
| S-011 | SystemcoreTesting README: software and vendordep compatibility matrix | https://github.com/wpilibsuite/SystemcoreTesting | read 2026-12-26 | 2027 | WPILib ↔ vendordep ↔ Systemcore image | **Official** | 2026-12-26 |
| S-012 | WPILib 2027.1-1.0-beta release notes | https://github.com/wpilibsuite/allwpilib/releases/tag/v2027.1-1.0-beta | 2026-12-19 | 2027 | WPILib | **Official** (not adopted; see docs/Software-Compatibility.md) | 2026-12-26 |
| S-013 | CTRE Phoenix 6 feature breakdown (free vs. Pro) | https://v6.docs.ctr-electronics.com/en/stable/docs/migration/new-to-phoenix.html#feature-breakdown | stable docs (2026 season) | 2026; re-check for 2027 | Talon FX features: FOC is Pro-only | **Official** | 2026-12-26 |
| S-014 | The Blue Alliance developer API docs (Read API v3) | https://www.thebluealliance.com/apidocs | v3 | current | Base URL, X-TBA-Auth-Key auth, ETag caching | **Community (widely used)** | 2026-12-26 |
| S-015 | Onshape developer documentation (REST API guides, authentication, API keys) | https://onshape-public.github.io/docs/ | current | current | API capability matrix for frc-cad | **Official** | 2026-12-26 |
| S-016 | WCP Kraken product page, CAD & Drawings table (WCP-0940 X60 STEP, WCP-0941 X44 STEP, drawings, Onshape links) | https://wcproducts.com/products/kraken | STEP dated 2024-10-18 | current | Vendor CAD for packaging and clearance | **Official** | 2026-12-26 |
| S-017 | Onshape OpenAPI spec | https://cad.onshape.com/api/openapi | 1.225 (server api/v17) | current | Endpoint paths, parameters, scopes for onshape_client.py | **Official** | 2026-12-26 |
| S-010 | 2027 official field drawings and CAD | Released at Kickoff | — | 2027 | Field geometry | **Pending** | — |

## Pending categories (add as they are read, never pre-filled)
Team Updates · Systemcore docs · CTRE Phoenix 6 docs (pinned 26.70.0-alpha-2) · PhotonVision docs
(pinned dev build) · Choreo docs · REV (not our stack) · material property references (alloy and
temper) · wire gauge resistance tables · vendor CAD libraries.

# Source registry

Rules: official FIRST, WPILib and manufacturer sources outrank community sources. Community
material can supplement them but never override them. **No entry without a real URL or file
path that someone opened.** Re-review anything older than one release cycle before relying on it.
Check this file with `python -I .claude/skills/frc-team-operations/scripts/check_sources.py`.

**Type:** Official (FIRST, WPILib, the device maker, or the project's own docs) · Vendor (a seller
documenting its own product) · Community · Standard · Internal.
**Status:** Verified (the specific values we use were checked against the page) · Read (opened and
scope confirmed; no values taken yet) · Linked (URL loads; content not reviewed) · Pending (not
released yet) · Not opened (blocked or paywalled) · Not our stack · Superseded.

| ID | Source | URL / location | Published / version | Season | Hardware | Software version | Type | Status | Last reviewed |
|---|---|---|---|---|---|---|---|---|---|
| S-001 | WCP Kraken X60 motor performance | https://docs.wcproducts.com/welcome/electronics/kraken-x60/kraken-x60-motor/overview-and-features/motor-performance.md | No date on page | any | Kraken X60 | — | Official | Verified (values in frc_calcs.MOTORS) | 2026-12-26 |
| S-002 | WCP Kraken X60 physical specifications | https://docs.wcproducts.com/welcome/electronics/kraken-x60/kraken-x60-motor/overview-and-features/physical-specifications | No date on page | any | Kraken X60 | — | Official | Verified (mass, dimensions, bolt circle, pilot) | 2026-12-26 |
| S-003 | WCP Kraken X44 motor performance | https://docs.wcproducts.com/welcome/electronics/kraken-x44/kraken-x44-motor/overview-and-features/motor-performance.md | No date on page | any | Kraken X44 | — | Official | Verified | 2026-12-26 |
| S-004 | WCP Kraken X44 physical specifications | https://docs.wcproducts.com/welcome/electronics/kraken-x44/kraken-x44-motor/overview-and-features/physical-specifications.md | No date on page | any | Kraken X44 | — | Official | Verified | 2026-12-26 |
| S-005 | CTRE Minion product page | https://store.ctr-electronics.com/products/minion-brushless-motor | No date on page | any | Minion | — | Official | Not our stack (team runs Kraken X60/X44 only) | 2026-12-26 |
| S-006 | SDS MK5i product page | https://www.swervedrivespecialties.com/products/mk5i-swerve-module | No date on page | any | MK5i swerve | — | Official | Verified (ratios, steer, wheel, weight; not hole pitch) | 2026-12-26 |
| S-007 | Robot repo CLAUDE.md and docs/ (CAN-Networks, Choreo-Autonomous, PhotonVision-Setup, Robot-Commissioning, Software-Compatibility) | https://github.com/Team-3658-RoboBeavers/3658-BIOCORE-2027 | main @ PR #16 | 2027 | Team robot | Pinned stack (CLAUDE.md) | Internal | Verified (team source of truth) | 2026-12-26 |
| S-008 | WPILib documentation (stable = 2027 docs, "New for 2027") | https://docs.wpilib.org/en/stable/ | 2027 docs; written for 2027 beta, mentions alpha changes | 2027 | Systemcore | Team pins GradleRIO 2027.0.0-alpha-8: check alpha vs. beta differences | Official | Read | 2026-12-26 |
| S-009 | 2027 FRC Game Manual (BIOCORE) | Released at Kickoff 2027-01-09 on S-019 | — | 2027 | — | — | Official | Pending | 2026-12-26 |
| S-010 | 2027 official field drawings and CAD | Released at Kickoff on S-020 | — | 2027 | Field | — | Official | Pending | 2026-12-26 |
| S-011 | SystemcoreTesting README: software and vendordep compatibility matrix | https://github.com/wpilibsuite/SystemcoreTesting | read 2026-12-26 | 2027 | Systemcore | WPILib ↔ vendordep ↔ image | Official | Verified | 2026-12-26 |
| S-012 | WPILib 2027.1-1.0-beta release notes | https://github.com/wpilibsuite/allwpilib/releases/tag/v2027.1-1.0-beta | 2026-12-19 | 2027 | Systemcore | 2027.1-1.0-beta (not adopted; docs/Software-Compatibility.md) | Official | Read | 2026-12-26 |
| S-013 | CTRE Phoenix 6 feature breakdown (free vs. Pro) | https://v6.docs.ctr-electronics.com/en/stable/docs/migration/new-to-phoenix.html#feature-breakdown | stable docs (2026 season) | 2026; re-check for 2027 | Talon FX | Phoenix 6 | Official | Verified (FOC is Pro-only) | 2026-12-26 |
| S-014 | The Blue Alliance developer API docs (Read API v3) | https://www.thebluealliance.com/apidocs | v3 | current | — | TBA API v3 | Community | Verified (base URL, auth header, ETag) | 2026-12-26 |
| S-015 | Onshape developer documentation (REST API guides, authentication, API keys, limits) | https://onshape-public.github.io/docs/ | current | current | — | Onshape REST API | Official | Verified | 2026-12-26 |
| S-016 | WCP Kraken product page, CAD & Drawings table (WCP-0940 X60 STEP, WCP-0941 X44 STEP, drawings, Onshape links) | https://wcproducts.com/products/kraken | STEP dated 2024-10-18 | current | Kraken X60, X44 | — | Official | Verified (X60 STEP imported and measured) | 2026-12-26 |
| S-017 | Onshape OpenAPI spec | https://cad.onshape.com/api/openapi | 1.225 (server api/v17) | current | — | Onshape REST API v17 | Official | Verified | 2026-12-26 |
| S-018 | FIRST BIOCORE Game & Season page | https://www.firstinspires.org/programs/frc/game-and-season | read 2026-12-26: Kickoff 2027-01-09 12:00 ET; manual encryption code released at Kickoff | 2027 | — | — | Official | Read | 2026-12-26 |
| S-019 | FIRST Season Materials (game manual, Team Updates) | https://www.firstinspires.org/resources/library/frc/season-materials | Still shows 2026 REBUILT (Team Update 22) on 2026-12-26 | 2026 → 2027 at Kickoff | — | — | Official | Read | 2026-12-26 |
| S-020 | FIRST Playing Field page (drawings, Onshape and STEP field CAD) | https://www.firstinspires.org/resources/library/frc/playing-field | 2026 REBUILT assets on 2026-12-26; official field modeled in Onshape | 2026 → 2027 at Kickoff | Field | — | Official | Read | 2026-12-26 |
| S-021 | FRC Q&A system | https://frc-qa.firstinspires.org/ | Sign-in required; 2026 Q&A closed | 2027 after Kickoff | — | — | Official | Not opened (sign-in) | 2026-12-26 |
| S-022 | FIRST FRC Technical Resources (FIRST-curated external links) | https://www.firstinspires.org/resources/library/frc/technical-resources | read 2026-12-26 | any | — | — | Official | Read | 2026-12-26 |
| S-023 | FRC Events API documentation | https://frc-api-docs.firstinspires.org/ | current | current | — | FRC Events API | Official | Linked | 2026-12-26 |
| S-024 | WPILib Zero to Motion (Systemcore imaging, wiring, first program) | https://docs.wpilib.org/en/stable/docs/zero-to-motion/index.html | 2027 docs | 2027 | Systemcore | 2027 | Official | Read | 2026-12-26 |
| S-025 | WPILib Advanced Controls (PID, feedforward, profiles, state-space) | https://docs.wpilib.org/en/stable/docs/software/advanced-controls/introduction/index.html | 2027 docs | 2027 | — | 2027 | Official | Read | 2026-12-26 |
| S-026 | WPILib 2027 Java API reference | https://github.wpilib.org/allwpilib/docs/2027/java/index.html | 2027 | 2027 | — | 2027 (check against pinned alpha-8 with javap) | Official | Linked | 2026-12-26 |
| S-027 | WPILib Java examples | https://github.com/wpilibsuite/allwpilib/tree/main/wpilibjExamples | main branch (newest, may be ahead of alpha-8) | 2027 | — | allwpilib main | Official | Linked | 2026-12-26 |
| S-028 | WPILib releases | https://github.com/wpilibsuite/allwpilib/releases | current | 2027 | — | all releases | Official | Linked | 2026-12-26 |
| S-029 | CTRE Phoenix 6 docs, latest ("New for 2027": Systemcore only, CANBus objects required, set() → setThrottle(), field-center origin) | https://v6.docs.ctr-electronics.com/en/latest/docs/yearly-changes/yearly-changelog.html | 2027 release, vendordep frc2027.1-1 | 2027 | Talon FX, CANcoder, Pigeon 2 | Phoenix 6 2027 (ahead of pinned 26.70.0-alpha-2; not adopted) | Official | Read | 2026-12-26 |
| S-030 | CTRE Phoenix 6 hardware reference (CANcoder, Pigeon 2, Talon FX, current limits) | https://v6.docs.ctr-electronics.com/en/latest/docs/hardware-reference/index.html | latest | 2027 | CANcoder, Pigeon 2, Talon FX | Phoenix 6 | Official | Read | 2026-12-26 |
| S-031 | CTRE Phoenix6-Examples | https://github.com/CrossTheRoadElec/Phoenix6-Examples | main | current | Talon FX, CANcoder, Pigeon 2 | Phoenix 6 | Official | Linked | 2026-12-26 |
| S-032 | CTRE PDP 2.0 product page | https://store.ctr-electronics.com/products/pdp-2 | No date on page | 2027 | PDP 2.0 | — | Official | Verified (24 ATO slots, 40 A capable; no per-channel current monitoring: motor controllers report current; 9.21 × 4.08 × 1.40 in; 1.20 lb) | 2026-12-26 |
| S-033 | VH-109 FRC Radio documentation (Vivid Hosting, FIRST radio) | https://frc-radio.vivid-hosting.net/ | current | 2027 | Robot Radio VH-109 | Radio firmware (minimum version on page) | Official | Read | 2026-12-26 |
| S-034 | PhotonVision documentation | https://docs.photonvision.org/en/latest/ | latest | 2027 | Coprocessor, cameras | Team pins PhotonLib dev-v2027.0.0-alpha-2-89 | Official | Linked | 2026-12-26 |
| S-035 | Choreo documentation | https://choreo.autos/ | current | 2027 | — | Team pins ChoreoLib 2027.0.0-alpha-3 | Official | Linked | 2026-12-26 |
| S-036 | REV Robotics documentation | https://docs.revrobotics.com/ | — | — | REV devices | — | Official | Not our stack | 2026-12-26 |
| S-037 | NASA RAP Robotics Design Guide (listed by FIRST, S-022) | https://robotics.nasa.gov/nasa-rap-robotics-design-guide/ | — | any | — | — | Community | Linked | 2026-12-26 |
| S-038 | FRCDesign.org (listed by FIRST, S-022) | https://frcdesign.org/ | — | any | — | Onshape | Community | Linked | 2026-12-26 |
| S-039 | Onshape "CAD for Robotics" learning path (listed by FIRST, S-022) | https://learn.onshape.com/learn/learning-path/cad-for-robotics | — | any | — | Onshape | Official | Linked | 2026-12-26 |
| S-040 | ReCalc design calculator (listed by FIRST, S-022) | https://www.reca.lc/ | — | any | — | — | Community | Linked (cross-check only; frc_calcs is primary) | 2026-12-26 |
| S-041 | Controls Engineering in FRC (T. Veness, PDF) | https://file.tavsys.net/control/controls-engineering-in-frc.pdf | Date not read | any | — | — | Community | Linked | 2026-12-26 |
| S-042 | WCP FRC Build System docs | https://docs.wcproducts.com/welcome/frc-build-system | — | any | WCP structure, gearboxes | — | Vendor | Linked | 2026-12-26 |
| S-043 | Statbotics (EPA match statistics) | https://www.statbotics.io/ | current | current | — | — | Community | Linked | 2026-12-26 |
| S-044 | ASTM B258 (standard wire gauge diameters), basis of frc_calcs.awg_ohm_per_m with IACS copper resistivity | https://www.astm.org/b0258-18.html | B258-18 | any | Wire | — | Standard | Not opened (site refuses automated access; values match published AWG tables in the calcs tests) | 2026-12-26 |

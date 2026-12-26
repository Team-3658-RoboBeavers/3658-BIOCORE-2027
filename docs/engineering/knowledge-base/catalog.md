# Knowledge base catalog (18 categories)

Where to look for each kind of information, which sources apply (IDs in sources.md), and what is
missing. Official sources first; community sources only supplement them. Game-specific content
is empty on purpose until Kickoff (2027-01-09).

| # | Category | Sources | Status and gaps |
|---|---|---|---|
| 1 | 2027 FRC rules | S-009, S-019, S-021; game/README.md, game/rules-index.md | **Pending (Kickoff)**. No rule values anywhere until the manual is stored in `game/` |
| 2 | BIOCORE game documentation | S-018, S-019 | **Pending (Kickoff)**. Only the release date and encryption-code process are known |
| 3 | Official Team Updates | S-019; game/team-updates.md | **Pending**. Log each update with date and affected rules |
| 4 | Field CAD | S-010, S-020 | **Pending (Kickoff)**. FIRST models the field in Onshape (S-020); 2026 geometry must not be reused |
| 5 | WPILib documentation | S-008, S-025, S-026, S-027, S-028, S-012 | Read. Docs track 2027 beta; team pins alpha-8, so check APIs with javap before use |
| 6 | Systemcore documentation | S-024, S-011 | Read. Compatibility matrix (S-011) decides the image and vendordep versions |
| 7 | CTRE documentation | S-013, S-029, S-030, S-031, S-032 | Read. CTRE's latest docs describe the 2027 release, which is **ahead of the pinned 26.70.0-alpha-2**; don't copy 2027-only APIs |
| 8 | REV Robotics documentation | S-036 | Not our stack (CTRE only). No REV specs collected |
| 9 | Motor specifications | S-001 – S-004, S-016; frc_calcs.team_motor | Verified for Kraken X60 and X44, FOC and trapezoidal |
| 10 | Sensor specifications | S-030 (CANcoder, Pigeon 2), S-034 (cameras via PhotonVision) | Read. No sensor values used yet; add when a design needs them |
| 11 | Vendor CAD libraries | S-016 (WCP), S-006 (SDS), S-020 (field in Onshape); frc-cad references | WCP X60 STEP verified. SDS MK5i CAD and the MK5i hole pitch not yet checked |
| 12 | Mechanical engineering references | S-037, S-038, S-040, S-042; frc-mechanism-design, frc-engineering-calcs | Community and vendor only. Gap: material properties (alloy and temper) from an official or standard source |
| 13 | Electrical engineering references | S-024, S-032, S-033, S-044; frc-electrical | PDP 2.0 verified. Breaker sizes and wiring rules come from the manual after Kickoff |
| 14 | Control theory | S-025, S-041, S-013; frc-java control-tuning and pose-fusion references | Official WPILib first; Veness book as background |
| 15 | Robot programming examples | S-027, S-031, S-007 (team code) | Linked. Examples may target newer APIs than the pinned stack |
| 16 | Manufacturing guidelines | S-042, S-038; frc-manufacturing; team-profile.md (shop tools) | Vendor and community only. Team process lives in frc-manufacturing |
| 17 | Competition strategy | S-014, S-023, S-043; frc-game-strategy, frc-scouting-analytics | Data sources ready; game-specific strategy waits for the manual |
| 18 | Team-specific engineering standards | engineering-standards.md, team-profile.md, agent-workflow.md | Decided items recorded; open items listed for the team to decide |

Review schedule: at Kickoff, after each Team Update, at each vendor or WPILib release, and before
each event. Run the source checker (with `--online` when network is allowed) at each review.

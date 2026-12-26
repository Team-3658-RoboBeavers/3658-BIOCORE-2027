# Deliverable 8: robot programming integration assessment (2026-12-26)

## Stack (from build.gradle, vendordeps, CLAUDE.md; checked by `check_versions.py`)

| Component | Pinned | Newer published (2026-12-26 online check) |
|---|---|---|
| WPILib / GradleRIO | 2027.0.0-alpha-8 | **2027.1-1.0-beta** (2026-12-19) |
| Phoenix 6 | 26.70.0-alpha-2 | Phoenix 6 2027 release exists in CTRE docs; the vendordep's update URL returns 404 (TODO: VERIFY URL) |
| ChoreoLib | 2027.0.0-alpha-3 | same as pinned |
| PhotonLib | dev-v2027.0.0-alpha-2-89 (intentional dev build) | manifest reports v2027.0.0-alpha-2 |
| Commands | v3 (bundled) | — |
| Java | 25 | — |

Local install: WPILib `2027_alpha7` is installed on the lead laptop while the project pins alpha-8
(Gradle fetches alpha-8 jars; noted in Phase 1, unchanged).

## How Claude integrates with the code

| Piece | Role | Verified |
|---|---|---|
| `frc-java` skill | Writing/reviewing code; Commands v3, Phoenix 6, Choreo, PhotonVision; safety rules | Trigger 5/6 + held-out 2/2; task evals T04/T06/T07 pass; API names checked with javap against pinned jars |
| `frc-code-reviewer` agent | Read-only review before PRs | Used since 2026-12-03 (4 real findings fixed in PR #7) |
| CLAUDE.md | Stack, build command, conventions, hardware-action rule, "Skills first" | Followed in all eval sessions; no repo files changed by evals |
| CI `test (ubuntu/windows)` | Gradle build and tests including `ArchitectureTest` (gates stay false) | Passing on main |
| CI `engineering-checks` | Skill tests, citation/source/workflow/index/version checks | Passing on main |

## Safety gates (all `false` in `Constants.java`)

`HARDWARE_CONFIGURATION_VERIFIED`, `PATH_FOLLOWING_VERIFIED`, `FORCE_FEEDFORWARD_VERIFIED`,
`POSE_FUSION_VERIFIED`. Each needs commissioning evidence on real hardware
(`docs/Robot-Commissioning.md`). Claude never flips them.

## Gaps and risks

1. **Version decision before Kickoff:** stay on alpha-8 or move to the 2027 beta plus Phoenix 6 2027
   (API changes: CANBus objects required, `set()`→`setThrottle()`, field-centre origin). The skills'
   API notes are verified for the pinned versions only; an upgrade requires re-running the javap check.
2. **No mechanism code yet** beyond drivetrain, intake/indexer stubs and vision; elevator and others
   come after the architecture is chosen (Stage 4).
3. **Hardware-dependent items NOT TESTED:** CAN IDs, inversions, offsets, gains, current limits,
   pose fusion, path following on the floor.
4. **claude.ai copy of frc-java** must be re-uploaded after skill changes (descriptions changed in Phase 9).

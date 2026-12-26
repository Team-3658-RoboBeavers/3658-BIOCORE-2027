# Team 3658 BIOCORE 2027 — instructions for AI coding agents

Robot code for FIRST Systemcore. Student programmers maintain this code, so keep changes small,
readable, and explained. See README.md and docs/ for full detail; this file is the short version.

## Stack (check build.gradle and vendordeps/ before relying on this)

- Java 25, WPILib / GradleRIO **2027.0.0-alpha-8**, Gradle wrapper 9.4.1.
- **Commands v3** (`org.wpilib.command3`). Not Commands v2: do not import CommandsV2, `Subsystem`,
  or v2 examples. Mechanisms implement `Mechanism`; there is no automatic `periodic()`, so inputs
  are polled explicitly in `Robot.robotPeriodic()` via `RobotContainer.updateInputs()`.
- CTRE Phoenix 6 `26.70.0-alpha-2` swerve, ChoreoLib `2027.0.0-alpha-3` (low-level trajectory API
  only; its v2 AutoFactory helpers are intentionally unused), PhotonLib dev build, CameraServer.
- Package names are the 2027 ones (`org.wpilib.math`, `org.wpilib.units`, ...). Previous-season
  code and docs usually do not apply unchanged. Verify APIs against the pinned versions.
- Do not change dependency versions without checking the official Systemcore compatibility matrix
  (docs/Software-Compatibility.md).

## Build and test

Windows PowerShell, from this folder:

```powershell
$env:JAVA_HOME = 'C:\Users\Public\wpilib\2027_alpha7\jdk'   # WPILib-bundled JDK 25
.\gradlew.bat build --no-daemon      # compile + all JUnit tests
.\gradlew.bat simulateJava           # desktop simulation
```

Phoenix "CAN message is stale" warnings during tests are expected (no real bus). CI runs the same
build on Windows and Ubuntu (.github/workflows/build.yml). Never claim a build or test passed
unless you ran it and saw the result.

## Hardware (proposed, not yet discovered on a real robot)

- SDS MK5i L2 swerve: Kraken X60 drive, Kraken X44 steer, CANcoders, Pigeon2, all on `CAN_S0`.
- **Motor policy (team decision, 2026-12-26): every motor on the robot is a Kraken X60 or a Kraken
  X44**, each with its integrated Talon FX, controlled with Phoenix 6 `TalonFX`. No other motors or
  motor controllers without a reviewed change request. **CTRE licenses: the team holds 2027-season Phoenix Pro
  licenses for all its CTRE devices, registered with CTRE and activated on each device in Phoenix
  Tuner X** (team, 2026-12-26). So Field Oriented Control (FOC, Pro-only) is the normal mode. Per CTRE,
  Pro features work only when device firmware and the Phoenix API match the license year. The repo
  pins Phoenix `26.70.0-alpha-2`; confirm in Tuner X that each device shows Pro active on that
  firmware. A replacement device needs its license activated before it goes on the robot.
- `CAN_S1` intake, `CAN_S2` indexer (empty mechanism stubs), `CAN_S3` scoring and `CAN_S4`
  auxiliary reserved. Bus objects live in `RobotCAN.java`; IDs are unique per bus.
- Four PhotonVision cameras (`3658-front/rear/left/right`) on two Orange Pi 5s.
- Driver Xbox USB 0; operator Xbox USB 1 (no bindings yet).

CAN IDs, offsets, geometry, gear ratios, gains, and current limits in `Constants.java` and
`generated/TunerConstants.java` are **placeholders**. Never invent or "fix" them with guessed
values; use clearly marked placeholders and point to the commissioning step that measures them.

## Safety gates: do not flip

These stay `false` until the evidence in docs/Robot-Commissioning.md is recorded and reviewed:

- `Constants.Swerve.HARDWARE_CONFIGURATION_VERIFIED`: blocks real drivetrain startup.
- `Constants.Autonomous.PATH_FOLLOWING_VERIFIED` and `FORCE_FEEDFORWARD_VERIFIED`.
- `Constants.Vision.POSE_FUSION_VERIFIED` (pose fusion is not implemented).

`ArchitectureTest.unfinishedCalibrationCannotBeMistakenForVerified` asserts all four are
`false`. Changing one needs a separate reviewed change that also updates
that test with the commissioning evidence. Never just flip the boolean or skip the test.

## Code conventions

- Every actuator command declares mechanism ownership, has a telemetry name (`"Swerve.Brake"`),
  and leaves its output in a defined safe state (neutral) when it ends or is interrupted.
- Teleop bindings and defaults live inside the single `Controls.Teleop` session command so they
  end on disable; do not add bindings in `teleopInit` or the constructor.
- Autonomous fails stopped: invalid file, unknown alliance, timeout, or stale odometry → hold stopped
  with a status message. No built-in Choreo alliance flipping; blue and red paths are explicit.
- Use WPILib units and geometry types. Document coordinate frames (+X forward, +Y left, +Z up,
  CCW positive), signs, and units (rotations vs. degrees vs. radians) where values enter the code.
- No blocking calls or file parsing in periodic or command loops.
- Dashboard data goes through `org.wpilib.telemetry.Telemetry.log(...)` under a per-mechanism
  prefix (e.g. `Vision/...` → `/Telemetry/Vision/...`). Repeated identical values are skipped, so
  logging every loop is fine. Tests can assert published values with `MockTelemetryBackend`;
  note that it stores strings as `LogStringValue`.
- New mechanisms need current/output limits, travel limits or homing, interlocks, and a defined
  disabled behavior before any operator binding.

## Game rules and field data

The 2027 game details (rules, field dimensions, AprilTag layout, scoring) are unknown until
official FIRST releases, and Team Updates may change them. Cite the rule or section when it matters.
Do not reuse previous-season field geometry.
For any question about game rules, scoring, Team Updates or match strategy, load the
`frc-game-strategy` skill before answering, even before the manual is out: it holds the Kickoff intake steps.

## Skills first

When a request matches a skill in `.claude/skills/` (robot code, calculations, mechanisms, CAD,
electrical, manufacturing, testing and reviews, robot architecture, game strategy, scouting, team
operations), load that skill before searching the repo or answering. The intended routing is in
`docs/engineering/MASTER-INDEX.md`; Phase 9 measured how often it actually happens
(`docs/engineering/validation/validation-report.md`).

## Hardware actions

Never deploy, enable the robot, actuate hardware, flash firmware, or change device configuration
without explicit approval from a team member for that specific action.

## Claude tooling in this repo

- `.claude/skills/frc-java/`: the team's FRC Java skill (safety rules, verification, Commands v3
  patterns, review checklist). It loads automatically for FRC work or with `/frc-java`.
- `.claude/agents/frc-code-reviewer.md`: a read-only robot-safety reviewer. Give it the
  `git diff main...HEAD` output (it can't run git) before opening a PR.
- `.claude/agents/frc-design-reviewer.md`: a read-only reviewer for mechanism, CAD, electrical and
  calculation packages (not Java). Give it the design write-up, parameter table and calculations.
- `.claude/agents/frc-rules-checker.md`: a read-only checker of game-rule claims against
  `docs/engineering/knowledge-base/game/` (manual, Team Updates, Q&A). Until the manual is added
  there, it reports every game claim as unverified.
- More read-only agents (Phase 4): `frc-integration-auditor` (whole-robot budgets, CAN map,
  interfaces), `frc-calc-verifier` (recomputes calculations with frc_calcs.py),
  `frc-readiness-auditor` (safety, FMEA, event readiness), `frc-performance-analyst` (scouting,
  logs and tests to ranked improvements) and `frc-docs-auditor` (stale facts, sources, untested
  claims). When to run each: `docs/engineering/agent-workflow.md`. Agent verdicts are advice;
  mentors and students decide.
- Master skills index: `docs/engineering/MASTER-INDEX.md`, generated from
  `docs/engineering/skills-index.json` by `.claude/skills/frc-team-operations/scripts/build_index.py`
  (never edit the index by hand).
- Season maintenance (Phase 10): `docs/engineering/maintenance.md` (what to watch, weekly check,
  event freeze; recommend changes, never apply them silently). Skill problems go in
  `docs/engineering/records/skill-issues.md`. Final deliverables index: `docs/engineering/final-deliverables/README.md`.
- Quality standards (mandatory for all engineering outputs, with evidence labels):
  `docs/engineering/quality-standards.md`. CI job "engineering-checks" runs the skill tests and checkers.
- Season workflow: `docs/engineering/robot-workflow.md` (13 stages from game analysis to at-event
  improvement), outputs in `docs/engineering/season/` and `docs/engineering/records/`.
- Engineering skills (not robot code): `.claude/skills/frc-engineering-calcs/` (tested Python
  calculations; run `python -I .claude/skills/frc-engineering-calcs/scripts/test_frc_calcs.py`
  after changing them), `frc-robot-architecture/`, `frc-test-and-reliability/`, `frc-mechanism-design/`, `frc-cad/`,
  `frc-game-strategy/`, `frc-electrical/`, `frc-manufacturing/`, `frc-team-operations/` and
  `frc-scouting-analytics/`. Their sources,
  the team profile and the master skills index are in `docs/engineering/`.

## Mentor mode

When a student asks to learn ("teach me", "explain why", "help me figure out") rather than to get
an answer: explain the principle first, ask them to predict the result before showing it, let
them make the choice and explain the trade-offs of it, point out what to measure to check it, and
leave the decision with them. Keep the same accuracy rules: no invented numbers or rules.

This repo is the source of truth. The skill is also uploaded to the lead programmer's claude.ai
account (so it works in chat on any device), and the agent has a personal copy on their laptop.
Change either one here through a PR first, then re-upload the skill and copy the agent so they
stay identical.

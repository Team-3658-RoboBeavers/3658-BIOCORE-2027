# Software Compatibility Snapshot

Last checked December 26, 2026 against the official Systemcore testing matrix and release pages.
Earlier reviews are kept below for history.

## December 26, 2026 review

**Result: WPILib `2027.1-1.0-beta` was released on Dec 19, but this project should stay on
alpha-8 for now.** The official matrix
([SystemcoreTesting](https://github.com/wpilibsuite/SystemcoreTesting#third-party-library-compatibility-by-wpilib-version))
lists **no beta-compatible PhotonLib or ChoreoLib** (both ❌), and the beta is not compatible
with alpha-8 vendordeps.

| Component | Repo pin | Latest found Dec 26 | Action |
| --- | --- | --- | --- |
| WPILib / GradleRIO | 2027.0.0-alpha-8 | `2027.1-1.0-beta` (Dec 19) | Wait for PhotonLib and ChoreoLib beta releases, then migrate in its own PR |
| Phoenix 6 | 26.70.0-alpha-2 | Matrix: `v27.0.0-beta-1` for WPILib 2027.1-1.x | Only together with the WPILib migration |
| ChoreoLib | 2027.0.0-alpha-3 | alpha-3; no 2027.1 release | None |
| PhotonLib | dev-…-89-g4b8d9b50 | Dev tag now holds `dev-v2027.0.0-alpha-2-110-g10c8298f` (alpha-8 line) | Unchanged plan: update when the Orange Pis are flashed |
| Systemcore OS | Image 14–18 | Beta WPILib needs a `2027.1.x` image; alpha-8 needs 14–18 | **Check the image on new units on arrival**: a 2027.1.x image won't run alpha-8 code |
| Driver Station | 2027 alpha-8 | `2027.1.0-beta` pairs with the beta; the NI DS is not compatible with 2027.1.x images | Match the DS to the image |

Breaking changes in the beta that matter here (from its release notes):

- **Field coordinate system changed:** origin (0,0) at the center of the field, +X toward
  **blue** (rotated 180° from earlier). It affects Choreo paths, vision poses, alliance logic and
  autonomous. Re-check all of them during migration.
- `TimedRobot` `*Init`/`*Exit` methods are renamed to `*Start`/`*End`.
- The project must be re-imported (the WPILib import tool applies automated fixes), and the
  vendordeps must be re-added.

## December 2, 2026 review

**Result: no WPILib, Phoenix, or Choreo upgrade is available or needed.** PhotonLib is the only
pin that is no longer the latest compatible build.

| Component | Repo pin | Latest found Dec 2 | Action |
| --- | --- | --- | --- |
| WPILib / GradleRIO | 2027.0.0-alpha-8 | alpha-8 (Oct 30) is still the newest release | None |
| Phoenix 6 | 26.70.0-alpha-2 | Matrix still lists 26.70.0-alpha-2 for Alpha 7/8 | None |
| ChoreoLib | 2027.0.0-alpha-3 | alpha-3 is still the newest | None |
| PhotonLib | dev-…-89-g4b8d9b50 | Matrix says "latest dev release", now `dev-v2027.0.0-alpha-2-90-g36248706` | Update on the day the Orange Pis are flashed (see [PhotonVision Setup](PhotonVision-Setup.md) Step 1) |
| Systemcore OS | Image 14 or later | Image 18 (alpha18 / beta18, Oct 28); production units will have their own images | Flash the latest image for the unit's hardware revision on arrival |
| 2027 Driver Station | Alpha 7 or later | alpha-8 (Sep 14) | Install alpha-8 on driver laptops |
| AdvantageScope | Bundled with the WPILib installer | SystemcoreTesting now recommends the **2027 beta** (v27.0.0-beta-X) | Install the beta for viewing telemetry |

Programming laptops should run the **WPILib 2027 Alpha 8 installer**. A laptop with only the Alpha 7
install still builds this project, because Gradle downloads Alpha 8, but its VS Code and tools are
older.

### New information since November 17

- **Kickoff is January 9, 2027.** The BIOCORE Game Manual comes with Kickoff. No 2027 field or
  AprilTag layout has been published yet.
- **Systemcore shipping (FIRST, Dec 2):** secured teams can buy 4 GB units starting December 3, and
  shipping is expected in late December. All units ship with power input cables.
- **Systemcore power (SystemcoreTesting):** Systemcore expects battery voltage directly. Do **not**
  power it from a regulator (for example a VRM).
- **Known hardware issues** (USB 3 instability, eMMC stuck, lockups) are listed for alpha/beta/test
  units, **not production units**.
- **Wi-Fi:** from image 17, the Systemcore access point is `SYSTEMCORE-[RANDOM]`, with the password
  shown on the unit's display.
- **Rule previews (Aug 31 and Oct 22):** at most 18 motors per robot; CANivore is allowed for extra
  buses in 2027 only (removed for 2028); Systemcore can't power servos or trigger relays, so use a
  listed servo power device; the Robot Radio V2 (VH-109, 5 GHz, PoE) is new and V1/V1.5 stay legal.
  Confirm everything against the Game Manual at Kickoff.
- **WPILib 2027 changes that this project already handles:** NetworkTables 3, SmartDashboard, and
  Shuffleboard are removed (we use NT4, Tunables, and the new `Telemetry` API). An `OpModeRobot`
  framework exists alongside `TimedRobot`; this project stays on `TimedRobot` until Kickoff-era
  docs say otherwise. Windows 10 is no longer supported.

### December 2 references

- [FIRST: Systemcore shipping details (Dec 2, 2026)](https://www.firstinspires.org/community-blog/2026-systemcore-shipping-details)
- [FIRST: 2027 Kit of Parts reminders (Kickoff date)](https://www.firstinspires.org/community-blog/2026-kit-of-parts-reminder-for-2027)
- [FIRST: 2027 robot rule preview, part 2](https://www.firstinspires.org/community-blog/2026-event-robot-rule-preview-for-2027-season-part-2)
- [WPILib: New for 2027](https://docs.wpilib.org/en/latest/docs/yearly-overview/yearly-changelog.html)
- [Systemcore OS releases](https://github.com/LimelightVision/systemcore-os-public/releases)
- [2027 FIRST Driver Station releases](https://github.com/wpilibsuite/FirstDriverStation-Public/releases)
- [AdvantageScope 2027 (SystemcoreTesting)](https://github.com/wpilibsuite/SystemcoreTesting/blob/main/AdvantageScope.md)

## November 17, 2026 snapshot (history)

### Pinned set

| Component | Repository version | Requirement |
| --- | --- | --- |
| WPILib / GradleRIO | 2027.0.0-alpha-8 | Latest release listed by SystemcoreTesting; includes Commands v3 mode scopes and disabled safety fixes |
| ChoreoLib / GUI | 2027.0.0-alpha-3 | Official Alpha 7/8-compatible transitional release; low-level APIs with our v3 follower |
| Commands | v3, bundled with Alpha 8 | Official CommandsV3 manifest; CommandsV2 removed |
| CameraServer / OpenCV | Alpha 8 / 2027-4.13.0-3 | Official CameraServer manifest supplies cscore and OpenCV native dependencies needed by PhotonLib |
| Systemcore OS | Image 14 or later | Alpha 8 release requirement; select an image for the actual hardware revision |
| FIRST Driver Station | Alpha 7 or later | Alpha 8 release requirement; use the 2027 Driver Station for OpMode support |
| Phoenix 6 | 26.70.0-alpha-2 | Official compatibility matrix lists this for WPILib Alpha 7/8 |
| Phoenix firmware | 26.70.x | Firmware match for the pinned Phoenix API |
| PhotonLib | dev-v2027.0.0-alpha-2-89-g4b8d9b50 | Exact manifest currently published in PhotonVision's Dev release |
| PhotonVision | Matching development image on both Orange Pi 5 processors | Keep coprocessors and PhotonLib on the same build |
| Java | 25 | Project language/runtime baseline; tested with the installed WPILib JDK 25 |
| Gradle | 9.4.1 | Existing checked-in wrapper |

The vendor manifests retain their official 2027_alpha7 compatibility identifier: Alpha 8 is an
in-place compatible upgrade of Alpha 7. The WPILib projectYear value likewise identifies the import
generation; build.gradle pins the actual Alpha 8 dependency version. An Alpha 8 desktop build does
not install or upgrade the IDE, robot image, Driver Station, or firmware.

### Findings (November 17)

- FIRST's November 17 update supersedes the September sales announcement: Systemcore ordering now
  opens December 3, 2026, with shipping later in December. The 2 GB model is delayed to 2027.
- FIRST requires Systemcore as the main controller for official FRC events in 2027. The September
  announcement specifies a 4 GB unit in each team's Season Specific Box.
- Complete Molex SL cable kits will not be included in the Black Tote. FIRST says KitBot wiring
  cables and components for making Molex SL cables remain included; a crimper is not included.
- Five native CAN buses remain assigned by RobotCAN: CAN_S0 swerve, CAN_S1 intake, CAN_S2 indexer,
  CAN_S3 scoring reserve, CAN_S4 auxiliary. No CANivore or Motioncore is introduced.
- FIRST's rule preview permits CANivore for additional buses in 2027 as a transition measure;
  consult the final Game Manual and Team Updates at Kickoff.
- Choreo Alpha 3 is now pinned for trajectory loading/sampling with a native Commands v3 follower.
  Its AutoFactory/AutoRoutine/AutoChooser helpers remain Commands v2 and are unused. PathPlanner
  remains absent. Hold stopped is the default; real routes require explicit registration and commissioning.
- Phoenix and PhotonLib remain pinned because the current official matrix and PhotonVision Dev
  manifest still identify the existing versions. PhotonLib's floating latest URL is not used.
- All of this remains prerelease software. The existing real-hardware startup guard and
  pose-fusion guard remain false pending commissioning.

### Primary references (November 17)

- [FIRST November 17 Systemcore update](https://www.firstinspires.org/community-blog/2026-systemcore-on-sale-date-update)
- [FIRST Systemcore pricing and kit inclusion](https://community.firstinspires.org/2026-systemcore-pricing-and-availability)
- [FIRST 2027 rule preview](https://www.firstinspires.org/community-blog/2026-event-robot-rule-preview-for-2027-season-part-1)
- [WPILib Alpha 8 release and requirements](https://github.com/wpilibsuite/allwpilib/releases/tag/v2027.0.0-alpha-8)
- [Systemcore testing and compatibility matrix](https://github.com/wpilibsuite/SystemcoreTesting)
- [Phoenix compatibility](https://github.com/wpilibsuite/SystemcoreTesting/blob/main/CTR-Phoenix.md)
- [PhotonVision development release](https://github.com/PhotonVision/photonvision/releases/tag/Dev)
- [Official CameraServer manifest](https://github.com/wpilibsuite/allwpilib/blob/v2027.0.0-alpha-8/cameraserver/CameraServer.json)
- [Commands v3 documentation](https://docs.wpilib.org/en/latest/docs/software/commandbased/commands-v3/index.html)
- [Commands v2 migration guide](https://docs.wpilib.org/en/latest/docs/software/commandbased/commands-v3/migration-guide.html)
- [SDS MK5i information](https://www.swervedrivespecialties.com/products/mk5i-swerve-module)

## Upgrade and commissioning procedure

1. Review the current FIRST, WPILib, and vendor release notes and compatibility matrix.
2. Install the matching WPILib distribution on programming machines.
3. Update manifests only to versions explicitly compatible with that WPILib release.
4. Record the Systemcore image, Driver Station, firmware, Tuner X, and both PhotonVision images.
5. Run build, native lifecycle simulation tests, and desktop simulation.
6. Complete bench CAN discovery, disabled checks, and the Robot Commissioning checklist.
7. Record hardware validation separately from desktop build results.
## Migration validation (November 17, 2026)

- Windows desktop: gradlew.bat build --no-daemon passed with GradleRIO/WPILib Alpha 8
  and the installed WPILib JDK 25.
- All four JUnit tests passed, including the native Phoenix/PhotonVision lifecycle test.
- The test covers teleop default priority, brake/release, heading reset, reserved operator
  controls, autonomous and utility transitions, disabled cancellation, and teleop reentry.
- Actual PhotonCamera construction exposed missing cscore/OpenCV runtime libraries.
  Adding the official Alpha 8 CameraServer manifest resolved the native load failure.
- No physical coprocessors were connected during desktop testing; PhotonVision's
  disconnected-camera diagnostics are expected. Live frames and pose fusion remain unverified.
- CI now runs the build and tests on Linux and Windows.
- No deployment or hardware motion testing was performed. The CAN assignments, swerve constants,
  camera names/transforms, controller ports, and hardware verification gates are unchanged.

## Follow-up compatibility review (November 17, 2026)

The Alpha 8, Phoenix, and PhotonLib pins were rechecked against the current official matrix.
The Systemcore deployment target, Java 25 configuration, five CAN assignments, motor configuration,
camera assignment, and commissioning gates remain unchanged.

Three lifecycle fixes were added:

- Scope teleop defaults and bindings to an enabled Controls.Teleop command, rather than repeatedly
  installing robot-mode-scoped bindings from teleopInit. This prevents binding accumulation when
  disabled and enabled again without changing the selected mode.
- Give the held brake higher priority than heading reset.
- Replace Idle-only cleanup with a custom Phoenix request that explicitly applies NeutralOut
  to both motors of every module. The idle default uses the same neutral request.

The lifecycle regression test now covers those interactions and checks all eight simulated motor
control modes after active driving. The original migration's Windows and Ubuntu Actions jobs passed:
[Migration build](https://github.com/Team-3658-RoboBeavers/3658-BIOCORE-2027/actions/runs/44224109871).

Primary API references:
[Commands v3 scopes](https://docs.wpilib.org/en/latest/docs/software/commandbased/commands-v3/scopes.html),
[Phoenix Idle semantics](https://api.ctr-electronics.com/phoenix6/latest/java/com/ctre/phoenix6/swerve/SwerveRequest.Idle.html),
and [custom swerve requests](https://v6.docs.ctr-electronics.com/en/stable/docs/api-reference/mechanisms/swerve/swerve-requests.html).

Local verification: gradlew.bat build --no-daemon passed with all four tests, including the
expanded native lifecycle and motor-mode checks. No physical hardware was deployed or tested.

## Choreo preparation

See [Choreo Autonomous](Choreo-Autonomous.md) for the GUI version, unverified starter model, export
workflow, chooser, explicit alliance files, and physical acceptance requirements. The runtime contains
Commands v3 only. No real path following or force feedforward verification flag is enabled.

## Choreo review follow-up

The Alpha 8 / Choreo Alpha 3 / Phoenix version set remains unchanged and compatible. The native v3
routine now holds the drivetrain requirement across its entire child-command sequence. Regression
tests cover nested cancellation and confirm neutral output on cancellation.

Raw export validation prevents missing fields or library-filtered event markers from being silently
accepted. Kinematic checks include Choreo's acceleration-integrated intervals, with a small export
rounding allowance and unchanged hard controller caps. Runtime samples are checked before output.

Elapsed timing uses WPILib's monotonic clock. Deadline checks precede endpoint success, and invalid
odometry timestamps fail stopped. Tests include a delayed scheduler at an already-reached goal.
No physical commissioning flags, bus assignments, hardware configuration, or dependency pins changed.

References:
[WPILib Alpha 8 Timer source](https://github.com/wpilibsuite/allwpilib/blob/v2027.0.0-alpha-8/wpilibj/src/main/java/org/wpilib/system/Timer.java),
[Choreo Alpha 3 interpolation](https://github.com/SleipnirGroup/Choreo/blob/v2027.0.0-alpha-3/choreolib/src/main/java/choreo/trajectory/SwerveSample.java).

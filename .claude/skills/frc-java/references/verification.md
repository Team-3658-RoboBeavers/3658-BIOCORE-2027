# Verification

## Build and test

Use the JDK bundled with the matching WPILib install (2027 → Java 25; 2026 → Java 17). Windows:

```powershell
$env:JAVA_HOME = 'C:\Users\Public\wpilib\<year>\jdk'   # e.g. 2027_alpha7 or 2026
.\gradlew.bat build --no-daemon          # compile + all JUnit tests
.\gradlew.bat test --no-daemon --tests 'frc.robot.SomeTest'
.\gradlew.bat simulateJava               # desktop simulation (GUI + DS)
```

- Phoenix "CAN message is stale" warnings in desktop tests are expected (no real bus).
- Confirm test counts from `build/test-results/test/*.xml`, not just "BUILD SUCCESSFUL".
- Never edit Java sources with PowerShell 5.1 `Set-Content -Encoding utf8`: it writes a BOM that
  javac rejects. Use the editor tools or `sed`.

## Negative checks for safety logic

For any test that guards safety (gates, limits, neutral-on-exit), temporarily break the condition
(e.g. flip a `*_VERIFIED` flag with `sed`), run that test, confirm it **fails**, then restore with
`git checkout -- <file>` and confirm the restore. Never commit the broken state.

## Testing patterns

- Pure logic: extract static helpers (package-private) and unit-test edge cases: never/fresh/
  exactly-at-threshold/stale, NaN/infinite inputs, wrap-around angles.
- Telemetry (WPILib 2027): register `org.wpilib.telemetry.MockTelemetryBackend` with
  `TelemetryRegistry.registerBackend("", mock)`, call the code, assert
  `mock.getLastValue("/Path/key", Boolean.class)`. Strings are stored as
  `MockTelemetryBackend.LogStringValue`, so read `.value()`. Call `TelemetryRegistry.reset()` after.
- Hardware-backed lifecycle tests: `HAL.initialize()`, `DriverStationSim`, `XboxControllerSim`;
  assert running command names and actual motor control modes, not just command state.

## Dependency changes

1. Check the official compatibility matrix and release notes for the target versions.
2. Change one dependency per PR. Keep the vendordep JSON exactly as published by the vendor.
3. Build plus all tests locally, then CI on every OS in the workflow.
4. Record what was checked in the repo's compatibility doc.

## What desktop verification does NOT prove

Wiring, CAN timing, firmware, calibration, gains, mechanical safety, camera frames, and field
behavior. Report these as "requires bench/robot testing", with the specific supervised check.

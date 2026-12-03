# Commands v3 patterns (WPILib 2027)

Verified against **WPILib 2027.0.0-alpha-8** in Team 3658's robot repo. Re-verify after any WPILib
upgrade: v3 is prerelease and its API can change. Official docs:
https://docs.wpilib.org/en/latest/docs/software/commandbased/commands-v3/index.html

## Key differences from v2

| v2 | v3 |
| --- | --- |
| `Subsystem` / `SubsystemBase` | `org.wpilib.command3.Mechanism` |
| `CommandScheduler.getInstance()` | `Scheduler.getDefault()` |
| `periodic()` called automatically | **No automatic periodic.** Poll inputs yourself in `Robot.robotPeriodic()` before `scheduler.run()` |
| Requirements via `addRequirements` | Ownership via mechanism factories / `Command.requiring(...)` |
| Command groups | Coroutines: `coroutine.await(...)`, `fork`, `yield()`, `park()` |
| Interrupt/priority implicit | Explicit `withPriority(...)`; `Command.LOWEST_PRIORITY`, `Command.DEFAULT_PRIORITY` |

## Patterns used in the 3658 repo

```java
// Robot.robotPeriodic: inputs first, then scheduler
container.updateInputs();
scheduler.run();

// Repeating mechanism command with guaranteed safe cleanup
mechanism.runRepeatedly(() -> setControl(request.get()))
    .withPriority(priority)
    .whenExited(() -> setControl(neutralRequest)) // runs on end AND interruption
    .named("Swerve.TeleopDrive");

// One-shot action that still owns the mechanism (no races)
mechanism.run(coroutine -> seedFieldCentric()).named("Swerve.ResetFieldHeading");

// Teleop bindings scoped to one enabled session, so they end on disable and don't accumulate
RobotModeTriggers.teleop().whileTrue(
    Command.noRequirements(coroutine -> {
      configureTeleop();   // set defaults + button bindings
      coroutine.park();    // stay alive until the mode scope ends
    }).named("Controls.Teleop"));

// Sequence owning a mechanism for its whole lifetime
Command.requiring(drivetrain).executing(coroutine -> {
  coroutine.await(childCommand);  // children share parent ownership
}).named("Autonomous.Choreo[Name]");
```

## Pitfalls

- Bindings created in `teleopInit` or the constructor accumulate across re-enables. Scope them.
- A command that only stops calling the motor does not stop it. Apply an explicit neutral request
  in `whenExited`. (Phoenix `SwerveRequest.Idle` leaves module state unchanged.)
- Mechanisms that must poll sensors need an explicit call from `robotPeriodic`, in **every** mode
  including disabled.
- Choreo 2027 alpha's `AutoFactory`/`AutoRoutine`/`AutoChooser` target v2. Use the low-level
  trajectory API with a v3 follower instead.
- Dashboard choosers: `org.wpilib.tunable.Selectable` published with `Tunables.publish(key, chooser)`.
- `OpModeRobot` exists alongside `TimedRobot` in 2027. Don't migrate without a reason and docs.

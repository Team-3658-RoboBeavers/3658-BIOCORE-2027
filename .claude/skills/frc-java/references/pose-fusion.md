# Vision pose fusion

Repo state: `Constants.Vision.POSE_FUSION_VERIFIED = false`. `VisionSubsystem` only checks frames
from all four cameras. `CommandSwerveDrivetrain.acceptVisionMeasurement(pose, timestampSeconds,
stdDevs)` forwards to `addVisionMeasurement`. The gate's entry criteria are in
docs/PhotonVision-Setup.md §Pose-fusion gate. **Don't flip the gate in code without that evidence.**

## Before writing fusion code
- The official 2027 AprilTag layout is needed. It doesn't exist until Kickoff. Don't use an
  earlier season's layout.
- Field frame: WPILib 2027.1 beta moves the origin to field center (+X toward blue). The repo is
  on alpha-8. Write down which convention the layout and code use (docs/Software-Compatibility.md).

## Timestamps (common bug)
`addVisionMeasurement` must receive the timestamp in the time base the drivetrain's pose
estimator uses. Older Phoenix 6 code converted PhotonVision timestamps with
`Utils.fpgaToCurrentTime(...)`. **That method does not exist in 26.70.0-alpha-2.** Its `Utils` has
`getCurrentTimeSeconds()` and `getMonotonicTimeSeconds()`. Find out from CTRE's 2027 swerve docs or
examples which base `addVisionMeasurement` expects. Prove it on the bench by comparing a still
robot's vision and odometry timestamps. `// TODO: VERIFY` until then.

## Rejection filters (all required by the gate)
High ambiguity (single-tag), too far from tags, pose outside the field, sudden jumps versus
odometry, stale results. Scale standard deviations with distance and tag count. Log every
rejection reason so tuning uses data.

## Tests
Unit-test the filter logic (pure functions: inputs → accept/reject + std devs). Bench-test with
known robot positions. Unplugging any camera must not disturb odometry.

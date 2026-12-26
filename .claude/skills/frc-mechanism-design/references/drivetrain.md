# Swerve drivetrain and chassis (A08, A09)

## Team baseline (verify against the robot repo before relying on it)
- SDS MK5i, Kraken X60 drive, Kraken X44 steer, CANcoders, Pigeon2 (robot repo CLAUDE.md,
  "proposed, not discovered").
- Ratios from `fc.SDS_MK5I`: R1 7.03, R2 6.03, R3 5.27, steer 26:1, 4 in wheel. The code uses
  6.0268 (= R2; the repo calls it "L2"). Changing ratio means only swapping the motor pinion gear,
  per SDS.

## Choosing a drive ratio
1. From strategy: typical sprint distance on the 2027 field (after Kickoff), the need to push or
   resist defense, and the robot mass estimate.
2. Run `simulate_linear(gravity=False, max_force_n=traction_limit_n(m, μ))` for each ratio at the
   typical sprint distance. Use n = 4 drive motors, the drive current limit, and measured μ.
3. Compare time to distance, not just free speed. A higher free speed often loses over short
   distances.
4. Check the current: 4 drive motors at the current limit plus mechanisms gives the battery sag
   (budgets.md).

## Chassis (frame) notes
- The MK5i mounts directly to 2×1 in aluminum tube with 10-32 holes on 0.5 in pitch (SDS page),
  top- or bottom-mounted for different frame heights.
- Frame perimeter, height and bumper rules come from the **2027 manual**. Leave room for bumper
  mounting and battery access.
- Check tube bending under the worst-case load (mechanism reaction loads, impacts) with
  `rect_tube_area_moment` + the beam functions. Gussets at corners.
- Keep the CG low: battery placement, heavy mechanisms low (budgets.md CG check).

## Failure modes to design out
Module mounting fasteners loosening, wiring pinched by steering rotation, CANcoder or magnet
damage, tread wear changing the effective wheel diameter (odometry error: re-measure),
bevel-gear debris, frame cracking at holes near corners.

## Software interface (frc-java)
Coupling ratio (the code has a TODO to determine the MK5i azimuth/drive coupling), encoder
offsets, and inversions are all measured at commissioning. Never invent them.

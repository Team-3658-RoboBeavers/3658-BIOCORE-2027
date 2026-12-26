# Motor and module data: verification status

Only values read from a manufacturer page go in `scripts/frc_calcs.py` → `MOTORS`. Each entry's
`source` names the page and the date it was read. Manufacturers revise these numbers (WCP points
to CTRE's Motor Testing Lab for "the most up to date motor data"), so re-check them at Kickoff and
before any final design decision.

**Team policy (2026-12-26): Kraken X60 and X44 are the only motors on the robot.** Every CTRE device
has a 2027 Phoenix Pro license (2026-12-26), so the **FOC rows are the default**. Trapezoidal rows
are the degraded-mode check (an unlicensed replacement motor), mainly for load-holding mechanisms.

## Verified (read 2026-12-26)

| Key | Free speed (RPM) | Stall torque (N·m) | Stall current (A) | Free current (A) | Peak power (W) | Mass | Source |
|---|---|---|---|---|---|---|---|
| kraken_x60 | 6000 | 7.09 | 366 | 2 | 1108 | 1.2 lb (with Talon FX) | WCP docs, Kraken X60 motor performance and physical specifications |
| kraken_x60_foc | 5800 | 9.37 | 483 | 2 | 1405 | 1.2 lb | same |
| kraken_x44 | 7758 | 4.11 | 279 | 3 | 835 | 0.75 lb (with Talon FX) | WCP docs, Kraken X44 motor performance and physical specifications |
| kraken_x44_foc | 7368 | 5.01 | 329 | 3 | 966 | 0.75 lb | same |

URLs:
- https://docs.wcproducts.com/welcome/electronics/kraken-x60/kraken-x60-motor/overview-and-features/motor-performance.md
- https://docs.wcproducts.com/welcome/electronics/kraken-x60/kraken-x60-motor/overview-and-features/physical-specifications.md
- https://docs.wcproducts.com/welcome/electronics/kraken-x44/kraken-x44-motor/overview-and-features/motor-performance.md
- https://docs.wcproducts.com/welcome/electronics/kraken-x44/kraken-x44-motor/overview-and-features/physical-specifications.md

Assumption: nominal voltage is 12 V. It is not published on these pages; 12 V is the FRC and
WPILib convention.

## SDS MK5i swerve module (verified 2026-12-26) → `fc.SDS_MK5I`

Source: https://www.swervedrivespecialties.com/products/mk5i-swerve-module (ratios are published
as an image on that page, "MK5n_Gear_Ratios", which is shared with the MK5n).

| Item | Value |
|---|---|
| Drive ratios (tooth counts) | R1 7.03:1 (12:54, 32:25, 15:30) · R2 6.03:1 (14:54, 32:25, 15:30) · R3 5.27:1 (16:54, 32:25, 15:30) |
| Published free speed, Kraken X60 FOC / non-FOC (ft/s) | R1 14.4 / 14.9 · R2 16.8 / 17.4 · R3 19.2 / 19.9 |
| Steering ratio | 26:1 |
| Wheel | 4 in OD × 2.25 in wide tread (nominal; measure the effective diameter) |
| Weight | ~4.1 lb without motors and encoder; ~6.1 lb ready to run (X60 drive, X44 steer, encoder) |

`test_matches_sds_published_mk5i_free_speeds` reproduces all six published free speeds to ±0.05 ft/s.
That's an independent check of the motor and drivetrain math.

Naming note: SDS calls the MK5 ratios R1/R2/R3. The robot repo calls its ratio "L2" (the MK4-era
name), but its value (54/14)(25/32)(30/15) = 6.0268 is the MK5i **R2**.

## Partially verified

| Item | Published | Missing (blocks the motor model) | Source |
|---|---|---|---|
| CTRE Minion | Stall torque 3.1 N·m, peak power 610 W, 0.65 lb, 1.5 in dia × 2.85 in | Free speed, stall current, free current | https://store.ctr-electronics.com/products/minion-brushless-motor, read 2026-12-26 |

Minion is **not** in `fc.MOTORS` and is **not used** (team policy: Kraken only). Don't back-calculate the missing values. Use CTRE's motor
testing data once it's found and cited.

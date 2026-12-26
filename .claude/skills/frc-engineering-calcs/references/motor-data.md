# Motor and module data: verification status

Only values read from a manufacturer page go in `scripts/frc_calcs.py` → `MOTORS`. Each entry's
`source` names the page and the date it was read. Manufacturers revise these numbers (WCP points
to CTRE's Motor Testing Lab for "the most up to date motor data"), so re-check them at Kickoff and
before any final design decision.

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

## Not yet verified (TODO: VERIFY before use)

| Item | Why it matters | Status |
|---|---|---|
| CTRE Minion | Candidate mechanism motor | Store page returned HTTP 429 on 2026-12-26. Retry later. |
| SDS MK5i drive and steer ratios, wheel diameter | The team's drivetrain (memory: MK5i L2) | SDS page returned HTTP 429 on 2026-12-26. Retry later. |
| CTRE Motor Testing Lab curves | More detailed than the summary specs | Not read yet |

Until these are verified, any calculation using them must label the inputs ASSUMED.

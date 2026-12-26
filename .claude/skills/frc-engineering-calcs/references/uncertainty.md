# Measurement, uncertainty and experiment design (D17–D19)

## Before measuring
- Write the prediction and its acceptance band before the test, so the test can actually fail.
- Name the independent variable (what you change), the dependent variable (what you measure),
  and the controls (battery voltage at start, game-piece condition, same operator).
- Choose sample size: at least 5 repeats per setting for timing; more for shooters
  (scatter matters as much as the mean).

## Recording
- Log raw data (robot telemetry or a spreadsheet), not just averages. Record the battery's resting
  voltage, the date, the robot or code version (git hash), and the mechanism configuration.
- Prefer robot logs to stopwatches. A hand-timed stopwatch has a reaction error of roughly a
  tenth of a second or more, which swamps short motions.

## Analysis
- Report mean ± standard deviation and n. For a comparison, report the difference and whether it
  exceeds the scatter. Don't declare a winner from overlapping results.
- Measured/predicted ratio = the team's real efficiency factor. Store it in `docs/engineering/knowledge-base/`
  for future calculations.
- Propagation (independent inputs): for f = x·y or x/y, relative uncertainty ≈ √(rel_x² + rel_y²).

## Reporting language
- "Predicted" = from calculation. "Measured" = from a test with n and conditions.
  "Validated" = measured and within the acceptance band. Never mix them.

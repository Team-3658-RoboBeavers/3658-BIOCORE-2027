# Expected-points model

`scripts/match_model.py` (stdlib, tested) estimates one robot's expected points per match from a
scoring table. **It contains no 2027 game data.** You supply every value, with citations for the
points and labeled assumptions for the times and rates.

## Inputs (JSON)

```json
{
  "source": "2027 Game Manual v1, 2027-01-09 (cite sections per action)",
  "periods": {"auto": 15, "teleop": 135},
  "actions": [
    {"name": "<action>", "period": "teleop", "points": 0, "cite": "GM §x.y",
     "cycle_time_s": 0, "success_rate": 0.0, "max_count": null, "basis": "ASSUMED: estimate from prototype"}
  ],
  "fixed": [
    {"name": "<endgame action>", "points": 0, "success_rate": 0.0, "time_s": 0, "cite": "GM §x.y"}
  ]
}
```

The period lengths above are placeholders, not 2027 values.

## Method
- Repeated actions: cycles = floor(available_time / cycle_time), capped by `max_count` (game-piece
  supply or field limit). Expected points = cycles × points × success_rate.
- Fixed actions (e.g. an endgame task) reserve their time out of the period, then add
  points × success_rate.
- `sensitivity` shows how expected points move with ±20% cycle time. Use it to decide whether
  faster cycles or higher reliability is worth more.

## Limits
One robot, no defense, no alliance interaction, no ranking points, no game-piece contention.
Use it to compare capability sets, not to predict match scores. Alliance and match simulation is
a later extension (E10, E12).

"""Generic single-robot expected-points model. Contains NO game data: all inputs come from the user.

Usage: python -I match_model.py scoring.json
"""

from __future__ import annotations

import json
import math
import sys


def cycles(available_s: float, cycle_time_s: float, max_count: int | None = None) -> int:
    if cycle_time_s <= 0:
        raise ValueError("cycle_time_s must be > 0")
    n = max(0, math.floor(available_s / cycle_time_s))
    return n if max_count is None else min(n, max_count)


def evaluate(model: dict, cycle_scale: float = 1.0) -> dict:
    """Expected points per period and total. cycle_scale multiplies every cycle time."""
    periods = dict(model["periods"])
    result = {"by_action": {}, "by_period": {p: 0.0 for p in periods}, "total": 0.0}
    remaining = dict(periods)
    for f in model.get("fixed", []):
        period = f.get("period", "teleop")
        remaining[period] -= f.get("time_s", 0)
        if remaining[period] < 0:
            raise ValueError(f"fixed action {f['name']!r} needs more time than {period} has")
        pts = f["points"] * f["success_rate"]
        result["by_action"][f["name"]] = pts
        result["by_period"][period] += pts
    # Repeated actions in one period share its remaining time in list order (greedy, as listed).
    for a in model.get("actions", []):
        period = a["period"]
        ct = a["cycle_time_s"] * cycle_scale
        n = cycles(remaining[period], ct, a.get("max_count"))
        remaining[period] -= n * ct
        pts = n * a["points"] * a["success_rate"]
        result["by_action"][a["name"]] = pts
        result["by_period"][period] += pts
    result["total"] = sum(result["by_period"].values())
    return result


def sensitivity(model: dict, pct: float = 20.0) -> dict:
    return {f"{s:+g}% cycle time": evaluate(model, 1 + s / 100)["total"] for s in (-pct, 0, pct)}


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as fh:
        m = json.load(fh)
    print(json.dumps({"source": m.get("source"), **evaluate(m), "sensitivity": sensitivity(m)},
                     indent=2))

"""Game-agnostic FRC scouting analytics: data checks, team summaries, OPR, pick-list ranking.

No 2027 game data lives here. Metric names come from the team's scouting form, which is written
after the manual is released. Input is a list of dict rows (e.g. from csv.DictReader) with at least
`match` and `team` plus numeric metric columns.
"""
from __future__ import annotations

import csv
import math
import statistics
from collections import Counter, defaultdict


def load_csv(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check_quality(rows: list[dict], teams_per_match: int = 6) -> list[str]:
    """Duplicate (match, team) rows and matches with a team count other than teams_per_match."""
    issues = []
    pairs = Counter((r["match"], str(r["team"])) for r in rows)
    issues += [f"duplicate entry: match {m} team {t} ({n} rows)" for (m, t), n in pairs.items() if n > 1]
    per_match = defaultdict(set)
    for r in rows:
        per_match[r["match"]].add(str(r["team"]))
    issues += [f"match {m}: {len(t)} teams scouted, expected {teams_per_match}"
               for m, t in sorted(per_match.items()) if len(t) != teams_per_match]
    return issues


def team_summary(rows: list[dict], metric: str, recent: int = 3) -> dict[str, dict]:
    """Per team: n, mean, stdev, min, max, recent mean (last `recent` rows in input order)."""
    vals = defaultdict(list)
    for r in rows:
        v = r.get(metric)
        if v not in (None, ""):
            vals[str(r["team"])].append(float(v))
    out = {}
    for team, v in vals.items():
        out[team] = {"n": len(v), "mean": statistics.fmean(v),
                     "stdev": statistics.stdev(v) if len(v) > 1 else 0.0,
                     "min": min(v), "max": max(v), "recent_mean": statistics.fmean(v[-recent:])}
    return out


def _solve(a: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[piv][col]) < 1e-12:
            raise ValueError("singular system: not enough matches to separate teams")
        m[col], m[piv] = m[piv], m[col]
        for r in range(n):
            if r != col:
                f = m[r][col] / m[col][col]
                m[r] = [x - f * y for x, y in zip(m[r], m[col])]
    return [m[i][n] / m[i][i] for i in range(n)]


def opr(alliances: list[tuple[list, float]], ridge: float = 0.0) -> dict[str, float]:
    """Offensive Power Rating: least-squares per-team contribution to alliance score.

    alliances: [(team list, alliance score or metric total), ...], one entry per alliance per
    match. Minimizes sum((sum of team contributions - score)^2) + ridge * sum(contribution^2).
    A small ridge (e.g. 0.1) keeps early-event results stable when teams have few matches.
    OPR is an estimate: it can't separate partners who always play together, and it includes
    any points the opponents gave away (penalties) unless those are removed from the score.
    """
    teams = sorted({str(t) for ts, _ in alliances for t in ts})
    idx = {t: i for i, t in enumerate(teams)}
    n = len(teams)
    ata = [[0.0] * n for _ in range(n)]
    atb = [0.0] * n
    for ts, score in alliances:
        ids = [idx[str(t)] for t in ts]
        for i in ids:
            atb[i] += score
            for j in ids:
                ata[i][j] += 1.0
    for i in range(n):
        ata[i][i] += ridge
    return dict(zip(teams, _solve(ata, atb)))


def rank_picks(stats: dict[str, dict[str, float]], weights: dict[str, float],
               exclude: set[str] = frozenset(), require: dict[str, float] | None = None) -> list[tuple[str, float]]:
    """Rank teams by a weighted sum of z-scored metrics.

    stats: {team: {metric: value}}. weights: {metric: weight}; a negative weight means lower is
    better (e.g. fouls, breakdowns). require: {metric: minimum} hard filters. exclude: teams
    already picked or unavailable. Weights are the drive team and strategy lead's call, not
    this function's.
    """
    require = require or {}
    pool = {t: s for t, s in stats.items() if t not in exclude
            and all(s.get(k, -math.inf) >= v for k, v in require.items())}
    z = {}
    for metric in weights:
        vals = [s[metric] for s in pool.values() if metric in s]
        mu = statistics.fmean(vals) if vals else 0.0
        sd = statistics.pstdev(vals) if len(vals) > 1 else 0.0
        z[metric] = {t: ((s[metric] - mu) / sd if sd else 0.0) for t, s in pool.items() if metric in s}
    scored = [(t, sum(w * z[m].get(t, 0.0) for m, w in weights.items())) for t in pool]
    return sorted(scored, key=lambda x: (-x[1], x[0]))

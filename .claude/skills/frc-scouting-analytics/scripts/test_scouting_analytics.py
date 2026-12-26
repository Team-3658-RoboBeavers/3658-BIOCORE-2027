import itertools
import pathlib
import random
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import scouting_analytics as sa  # noqa: E402


class Analytics(unittest.TestCase):
    def test_opr_recovers_known_contributions(self):
        true = {str(t): float(t % 7 + 1) for t in range(100, 112)}
        teams = list(true)
        rng = random.Random(3658)
        alliances = []
        for _ in range(40):
            ts = rng.sample(teams, 3)
            alliances.append((ts, sum(true[t] for t in ts)))
        est = sa.opr(alliances)
        for t in teams:
            self.assertAlmostEqual(est[t], true[t], places=6)

    def test_opr_singular_without_ridge_but_solvable_with(self):
        alliances = [(["1", "2", "3"], 30.0)]
        with self.assertRaises(ValueError):
            sa.opr(alliances)
        est = sa.opr(alliances, ridge=0.1)
        self.assertAlmostEqual(sum(est.values()), 30.0 * 3 / 3.1, places=6)

    def test_quality_checks(self):
        rows = [{"match": "Q1", "team": t} for t in "123456"] + [{"match": "Q1", "team": "1"}]
        rows += [{"match": "Q2", "team": t} for t in "12345"]
        issues = sa.check_quality(rows)
        self.assertIn("duplicate entry: match Q1 team 1 (2 rows)", issues)
        self.assertIn("match Q2: 5 teams scouted, expected 6", issues)

    def test_team_summary(self):
        rows = [{"match": f"Q{i}", "team": "3658", "pts": v} for i, v in enumerate([2, 4, 6, 8])]
        s = sa.team_summary(rows, "pts", recent=2)["3658"]
        self.assertEqual((s["n"], s["mean"], s["recent_mean"], s["min"], s["max"]), (4, 5.0, 7.0, 2.0, 8.0))

    def test_rank_picks_weights_filters_and_exclusions(self):
        stats = {"A": {"pts": 30, "fouls": 3, "climb": 1}, "B": {"pts": 28, "fouls": 0, "climb": 1},
                 "C": {"pts": 40, "fouls": 1, "climb": 0}, "D": {"pts": 10, "fouls": 0, "climb": 1}}
        ranked = sa.rank_picks(stats, {"pts": 1.0, "fouls": -1.0}, require={"climb": 1})
        self.assertEqual([t for t, _ in ranked], ["B", "A", "D"])
        self.assertNotIn("B", [t for t, _ in sa.rank_picks(stats, {"pts": 1.0}, exclude={"B"})])


if __name__ == "__main__":
    unittest.main()

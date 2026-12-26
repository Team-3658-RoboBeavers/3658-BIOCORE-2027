"""Tests for match_model with made-up numbers (not game data). Run: python -I test_match_model.py"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import match_model as mm  # noqa: E402

MODEL = {
    "periods": {"auto": 15, "teleop": 100},
    "fixed": [{"name": "end", "period": "teleop", "points": 10, "success_rate": 0.5, "time_s": 20}],
    "actions": [
        {"name": "a_auto", "period": "auto", "points": 4, "cycle_time_s": 6, "success_rate": 1.0},
        {"name": "t_main", "period": "teleop", "points": 2, "cycle_time_s": 10, "success_rate": 0.8},
    ],
}


class MatchModel(unittest.TestCase):
    def test_cycles_floor_and_cap(self):
        self.assertEqual(mm.cycles(100, 30), 3)
        self.assertEqual(mm.cycles(100, 30, max_count=2), 2)
        with self.assertRaises(ValueError):
            mm.cycles(10, 0)

    def test_evaluate_hand_calc(self):
        r = mm.evaluate(MODEL)
        # auto: floor(15/6)=2 cycles * 4 = 8
        self.assertAlmostEqual(r["by_period"]["auto"], 8)
        # teleop: end 10*0.5=5, then (100-20)/10 = 8 cycles * 2 * 0.8 = 12.8
        self.assertAlmostEqual(r["by_period"]["teleop"], 17.8)
        self.assertAlmostEqual(r["total"], 25.8)

    def test_fixed_action_too_long(self):
        bad = {"periods": {"teleop": 10}, "fixed": [{"name": "x", "points": 1, "success_rate": 1, "time_s": 11}]}
        with self.assertRaises(ValueError):
            mm.evaluate(bad)

    def test_sensitivity_faster_cycles_score_more(self):
        s = mm.sensitivity(MODEL)
        self.assertGreater(s["-20% cycle time"], s["+0% cycle time"])
        self.assertGreater(s["+0% cycle time"], s["+20% cycle time"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

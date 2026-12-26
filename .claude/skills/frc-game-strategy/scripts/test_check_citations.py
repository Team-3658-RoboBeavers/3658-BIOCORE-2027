import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import check_citations as cc  # noqa: E402

LOG = """| Date | Source | Rule(s) | Change | Impact | Action |
|---|---|---|---|---|---|
| 2027-01-20 | TU03 | G205, R101 | x | y | z |
| 2027-01-27 | TU05 | GM §6.4.2 | x | y | z |
| 2027-01-22 | QA17 | R101 | x | y | z |
"""


class CheckCitations(unittest.TestCase):
    def setUp(self):
        self.tus, self.qas = cc.parse_log(LOG)

    def check(self, text):
        return cc.check_text(text, self.tus, self.qas, "f.md")

    def test_log_parsing(self):
        self.assertEqual(self.tus, {"G205": [3], "R101": [3], "GM§6.4.2": [5]})
        self.assertEqual(self.qas, {"R101": [17]})

    def test_citation_older_than_team_update_is_stale(self):
        issues = self.check("Height limit [G205, TU02].")
        self.assertEqual(len(issues), 1)
        self.assertIn("STALE: G205 changed in TU03", issues[0])

    def test_current_citation_passes(self):
        self.assertEqual(self.check("Height [G205, TU03] and [GM §6.4.2, TU05]"), [])

    def test_manual_version_only_counts_as_before_any_update(self):
        issues = self.check("[GM §6.4.2, v1 2027-01-09]")
        self.assertIn("STALE: GM§6.4.2 changed in TU05", issues[0])

    def test_missing_tag_and_qa_clarification(self):
        self.assertIn("no version", self.check("Weight [R101]")[0])
        issues = self.check("[R101, TU03]")
        self.assertEqual(len(issues), 1)
        self.assertIn("clarified by QA17", issues[0])
        self.assertEqual(self.check("[R101, TU03, QA17]"), [])

    def test_ignores_links_and_non_rule_brackets(self):
        self.assertEqual(self.check("[see G205](rules.md) and [TODO: VERIFY] [R1]"), [])


if __name__ == "__main__":
    unittest.main()

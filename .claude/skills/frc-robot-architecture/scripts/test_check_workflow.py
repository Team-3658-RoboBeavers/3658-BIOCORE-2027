import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import check_workflow as cw  # noqa: E402

HEAD = "| " + " | ".join(cw.COLUMNS) + " |\n|" + "---|" * 7 + "\n"


def table(overrides=None):
    overrides = overrides or {}
    lines = []
    for i in range(1, 14):
        r = {"Stage": str(i), "Name": f"S{i}", "Status": "Not started", "Owner": "—",
             "Gate date": "2027-01-15", "Evidence": "—", "Sign-off": "—"} | overrides.get(i, {})
        lines.append("| " + " | ".join(r[c] for c in cw.COLUMNS) + " |")
    return HEAD + "\n".join(lines) + "\n"


class CheckWorkflow(unittest.TestCase):
    def run_check(self, text, files=()):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            for f in files:
                (root / f).parent.mkdir(parents=True, exist_ok=True)
                (root / f).write_text("x", encoding="utf-8")
            return cw.check(cw.parse(text), root)

    def test_blank_tracker_is_clean(self):
        self.assertEqual(self.run_check(table()), [])

    def test_done_needs_existing_evidence_and_signoff(self):
        p = self.run_check(table({1: {"Status": "Done", "Evidence": "docs/missing.md"}}))
        self.assertTrue(any("no sign-off" in x for x in p))
        self.assertTrue(any("does not exist" in x for x in p))

    def test_done_with_evidence_passes(self):
        t = table({1: {"Status": "Done", "Evidence": "docs/a.md; https://cad.onshape.com/x", "Sign-off": "Mentor A"}})
        self.assertEqual(self.run_check(t, files=["docs/a.md"]), [])

    def test_bad_status_date_and_missing_stage(self):
        t = table({2: {"Status": "Finished", "Gate date": "soon"}}).replace("| 13 |", "| 14 |")
        p = self.run_check(t)
        self.assertTrue(any("status 'Finished'" in x for x in p))
        self.assertTrue(any("gate date" in x for x in p))
        self.assertTrue(any("1..13" in x for x in p))

    def test_skipped_needs_signoff(self):
        self.assertTrue(any("Skipped" in x for x in self.run_check(table({8: {"Status": "Skipped"}}))))


if __name__ == "__main__":
    unittest.main()

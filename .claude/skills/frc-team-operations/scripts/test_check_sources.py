import datetime as dt
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import check_sources as cs  # noqa: E402

HEAD = "| " + " | ".join(cs.COLUMNS) + " |\n|" + "---|" * len(cs.COLUMNS) + "\n"
TODAY = dt.date(2026, 12, 26)


def row(rid="S-001", url="https://example.org/a", typ="Official", status="Verified", reviewed="2026-12-26", src="Thing"):
    return f"| {rid} | {src} | {url} | v1 | 2027 | — | — | {typ} | {status} | {reviewed} |\n"


class CheckSources(unittest.TestCase):
    def problems(self, body):
        return cs.check_rows(cs.parse_registry(HEAD + body), TODAY, 365)

    def test_clean_registry(self):
        self.assertEqual(self.problems(row() + row("S-002", status="Pending", url="At Kickoff")), [])

    def test_duplicate_and_order(self):
        p = self.problems(row("S-002") + row("S-001") + row("S-002"))
        self.assertTrue(any("out of order" in x for x in p))
        self.assertTrue(any("duplicate" in x for x in p))

    def test_bad_type_status_and_shortened_url(self):
        p = self.problems(row(typ="Blog", status="Great", url="…/page"))
        self.assertTrue(any("Type" in x for x in p))
        self.assertTrue(any("Status" in x for x in p))
        self.assertTrue(any("shortened" in x for x in p))

    def test_verified_needs_full_url_and_stale_review(self):
        p = self.problems(row(url="somewhere", reviewed="2024-01-01"))
        self.assertTrue(any("needs a full URL" in x for x in p))
        self.assertTrue(any("older than" in x for x in p))

    def test_empty_cell_and_bad_header(self):
        self.assertTrue(any("empty 'Source'" in x for x in self.problems(row(src=""))))
        with self.assertRaises(ValueError):
            cs.parse_registry("| ID | Source |\n|---|---|\n| S-001 | x |\n")

    def test_unknown_citation_found(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "docs").mkdir()
            (root / ".claude").mkdir()
            reg = root / "docs" / "sources.md"
            reg.write_text(HEAD + row(), encoding="utf-8")
            (root / ".claude" / "a.md").write_text("uses [S-001] and [S-099]\n", encoding="utf-8")
            p = cs.check_citations(root, {"S-001"}, reg)
        self.assertEqual(len(p), 1)
        self.assertIn("S-099", p[0])


if __name__ == "__main__":
    unittest.main()

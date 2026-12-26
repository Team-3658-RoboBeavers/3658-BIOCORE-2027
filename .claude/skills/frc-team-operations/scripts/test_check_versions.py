import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_versions as cv  # noqa: E402

TABLE = """### Pinned set

| Component | Repository version | Requirement |
| --- | --- | --- |
| WPILib / GradleRIO | 2027.0.0-alpha-8 | x |
| Phoenix 6 | 26.70.0-alpha-2 | x |

### Next
| Phoenix 6 | 99 | not in pinned set |
"""


def make_repo(tmp: pathlib.Path, phoenix_dep="26.70.0-alpha-2", table=TABLE):
    (tmp / "vendordeps").mkdir()
    (tmp / "docs").mkdir()
    (tmp / "build.gradle").write_text('plugins {\n    id "org.wpilib.GradleRIO" version "2027.0.0-alpha-8"\n}\n', encoding="utf-8")
    (tmp / "vendordeps/Phoenix6.json").write_text(json.dumps({
        "name": "CTRE-Phoenix (v6)", "version": "26.70.0-alpha-2", "jsonUrl": "https://example.invalid/p6.json",
        "javaDependencies": [{"groupId": "com.ctre.phoenix6", "artifactId": "wpiapi-java", "version": phoenix_dep}]}), encoding="utf-8")
    (tmp / "vendordeps/CommandsV3.json").write_text(json.dumps({"name": "Commands v3", "version": "1.0.0"}), encoding="utf-8")
    (tmp / "docs/Software-Compatibility.md").write_text(table, encoding="utf-8")


class CheckVersionsTest(unittest.TestCase):
    def run_repo(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            make_repo(pathlib.Path(d), **kw)
            pins, problems, urls = cv.read_pins(pathlib.Path(d))
            table = cv.read_table((pathlib.Path(d) / "docs/Software-Compatibility.md").read_text(encoding="utf-8"))
            return pins, problems + cv.check_table(pins, table), urls

    def test_consistent_repo_passes_and_skips_bundled(self):
        pins, problems, urls = self.run_repo()
        self.assertEqual(problems, [])
        self.assertNotIn("Commands v3", pins)
        self.assertEqual(pins["WPILib"], "2027.0.0-alpha-8")

    def test_half_updated_manifest_is_caught(self):
        _, problems, _ = self.run_repo(phoenix_dep="26.70.0-alpha-3")
        self.assertTrue(any("wpiapi-java" in p for p in problems))

    def test_table_mismatch_is_caught_and_only_pinned_section_read(self):
        _, problems, _ = self.run_repo(table=TABLE.replace("| Phoenix 6 | 26.70.0-alpha-2", "| Phoenix 6 | 26.50.0"))
        self.assertTrue(any("Phoenix 6" in p and "26.50.0" in p for p in problems))

    def test_online_report_flags_newer_without_network(self):
        def fake(url):
            if "github" in url:
                return [{"tag_name": "v2027.0.0-beta-1"}, {"tag_name": "v2026.2.1"}]
            return {"version": "26.70.0-alpha-3"}
        lines = cv.online_report({"WPILib": "2027.0.0-alpha-8", "CTRE-Phoenix (v6)": "26.70.0-alpha-2"},
                                 {"CTRE-Phoenix (v6)": "u"}, fetch=fake)
        self.assertIn("NEWER AVAILABLE", lines[0])
        self.assertIn("NEWER OR DIFFERENT", lines[1])

    def test_online_report_survives_network_errors(self):
        def boom(url):
            raise OSError("offline")
        lines = cv.online_report({"WPILib": "x"}, {"A": "u"}, fetch=boom)
        self.assertTrue(all("could not check" in line for line in lines))

    def test_real_repo_is_consistent(self):
        root = pathlib.Path(__file__).resolve().parents[4]
        self.assertEqual(cv.main(["--root", str(root)]), 0)


if __name__ == "__main__":
    unittest.main()

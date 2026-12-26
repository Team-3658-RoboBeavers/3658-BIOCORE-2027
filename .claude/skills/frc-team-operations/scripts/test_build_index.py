import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build_index as bi  # noqa: E402


def skill(name, **kw):
    s = {"name": name, "category": "A", "purpose": "p", "activates_on": "a", "depends_on": [],
         "agents": ["rev"], "tools": [], "verification": {"summary": "Content review only.", "evidence": []},
         "docs": [], "maintenance": "m"}
    s.update(kw)
    return s


class BuildIndex(unittest.TestCase):
    def make(self, data, extra_files=(), log="| x | test_a.py | PASS |\n"):
        d = tempfile.TemporaryDirectory()
        root = pathlib.Path(d.name)
        (root / ".claude/skills/sk-a").mkdir(parents=True)
        (root / ".claude/skills/sk-a/SKILL.md").write_text("x", encoding="utf-8")
        (root / ".claude/agents").mkdir(parents=True)
        (root / ".claude/agents/rev.md").write_text("x", encoding="utf-8")
        (root / "docs/engineering/records").mkdir(parents=True)
        (root / bi.TEST_LOG).write_text(log, encoding="utf-8")
        for f in extra_files:
            (root / f).parent.mkdir(parents=True, exist_ok=True)
            (root / f).write_text("x", encoding="utf-8")
        self.addCleanup(d.cleanup)
        return root, bi.validate(data, root)

    def base(self, **kw):
        return {"version": 1, "updated": "d", "phase": "p", "skills": [skill("sk-a", **kw)],
                "agents": [{"name": "rev", "reviews": "r", "tools": "t", "status": "s"}],
                "routing": [{"request": "q", "primary": "sk-a", "also": [], "agents": ["rev"], "note": "n"}],
                "maintenance": ["m"]}

    def test_clean_data_passes_and_renders_all_fields(self):
        root, p = self.make(self.base())
        self.assertEqual(p, [])
        text = bi.render(self.base())
        for label in ["Category", "Purpose", "Activates on", "Depends on", "Agents", "Supported tools",
                      "Verification", "Documentation", "Maintenance"]:
            self.assertIn(f"**{label}:**", text)

    def test_missing_folder_entry_agent_and_path(self):
        data = self.base(agents=["ghost"], docs=["docs/nope.md"])
        data["skills"].append(skill("sk-b"))
        _, p = self.make(data)
        self.assertTrue(any("sk-b has no skill folder" in x for x in p))
        self.assertTrue(any("unknown agent ghost" in x for x in p))
        self.assertTrue(any("docs/nope.md does not exist" in x for x in p))

    def test_pass_without_evidence_and_unlisted_test(self):
        t = ".claude/skills/sk-a/scripts/test_a.py"
        _, p = self.make(self.base(verification={"summary": "PASS 3/3", "evidence": []}), extra_files=[t])
        self.assertTrue(any("PASS claimed without" in x for x in p))
        self.assertTrue(any("not listed in verification evidence" in x for x in p))

    def test_test_script_needs_log_row(self):
        t = ".claude/skills/sk-a/scripts/test_a.py"
        data = self.base(verification={"summary": "PASS", "evidence": [bi.TEST_LOG, t]})
        _, p = self.make(data, extra_files=[t], log="nothing here\n")
        self.assertTrue(any("has no row" in x for x in p))

    def test_routing_unknown_skill_and_stale_output(self):
        data = self.base()
        data["routing"][0]["also"] = ["sk-zzz"]
        root, p = self.make(data)
        self.assertTrue(any("unknown skill sk-zzz" in x for x in p))
        (root / bi.INDEX).write_text(json.dumps(self.base()), encoding="utf-8")
        (root / bi.OUT).write_text("old\n", encoding="utf-8")
        self.assertEqual(bi.main(["--root", str(root), "--check"]), 1)
        self.assertEqual(bi.main(["--root", str(root)]), 0)
        self.assertEqual(bi.main(["--root", str(root), "--check"]), 0)


if __name__ == "__main__":
    unittest.main()

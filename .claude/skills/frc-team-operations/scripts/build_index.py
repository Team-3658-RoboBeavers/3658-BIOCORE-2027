"""Generate and check the master skills index.

Source: docs/engineering/skills-index.json. Output: docs/engineering/MASTER-INDEX.md.
  python -I build_index.py          # regenerate MASTER-INDEX.md
  python -I build_index.py --check  # validate the data and fail if MASTER-INDEX.md is stale

Checks: every skill folder in .claude/skills has an entry (and no extra entries); every skill
has all ten index fields; agents named anywhere exist in .claude/agents (and every agent file is
listed); every repo path exists; routing rows name real skills and agents; every PASS claim
cites test-log.md or a validation table; every test script in a skill is listed as evidence and
has a test-log row.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

FIELDS = ["name", "category", "purpose", "activates_on", "depends_on", "agents", "tools",
          "verification", "docs", "maintenance"]
INDEX = "docs/engineering/skills-index.json"
OUT = "docs/engineering/MASTER-INDEX.md"
TEST_LOG = "docs/engineering/records/test-log.md"


def is_path(s: str) -> bool:
    return s == "CLAUDE.md" or s.startswith(("docs/", ".claude/", ".github/", "src/"))


def validate(data: dict, root: pathlib.Path) -> list[str]:
    p: list[str] = []
    skills = {s.get("name"): s for s in data.get("skills", [])}
    dirs = {d.name for d in (root / ".claude/skills").iterdir() if (d / "SKILL.md").exists()}
    for missing in sorted(dirs - skills.keys()):
        p.append(f"skill folder {missing} has no index entry")
    for extra in sorted(skills.keys() - dirs):
        p.append(f"index entry {extra} has no skill folder")
    agent_files = {f.stem for f in (root / ".claude/agents").glob("*.md")}
    agents = {a.get("name") for a in data.get("agents", [])}
    for a in sorted(agent_files - agents):
        p.append(f"agent file {a} not listed in index agents")
    for a in sorted(agents - agent_files):
        p.append(f"index agent {a} has no file in .claude/agents")
    log = (root / TEST_LOG).read_text(encoding="utf-8") if (root / TEST_LOG).exists() else ""

    def check_path(where: str, s: str) -> None:
        if is_path(s) and not (root / s).exists():
            p.append(f"{where}: path {s} does not exist")

    for name, s in skills.items():
        for f in FIELDS:
            if f not in s or s[f] in ("", None):
                p.append(f"{name}: missing field '{f}'")
        for a in s.get("agents", []):
            if a not in agents:
                p.append(f"{name}: unknown agent {a}")
        for d in s.get("depends_on", []):
            if not is_path(d) and d.startswith("frc-") and d not in skills:
                p.append(f"{name}: depends on unknown skill {d}")
            check_path(name, d)
        for x in s.get("tools", []) + s.get("docs", []):
            check_path(name, x)
        ver = s.get("verification", {})
        ev = ver.get("evidence", [])
        for x in ev:
            check_path(name, x)
        if "PASS" in ver.get("summary", "") and not any(x == TEST_LOG or "validation" in x for x in ev):
            p.append(f"{name}: PASS claimed without test-log or validation evidence")
        for t in sorted((root / ".claude/skills" / name / "scripts").glob("test_*.py")):
            rel = t.relative_to(root).as_posix()
            if rel not in ev:
                p.append(f"{name}: test script {rel} not listed in verification evidence")
            if t.name not in log:
                p.append(f"{name}: test script {t.name} has no row in {TEST_LOG}")
    for i, r in enumerate(data.get("routing", []), 1):
        for sk in [r.get("primary")] + r.get("also", []):
            if sk not in skills:
                p.append(f"routing row {i}: unknown skill {sk}")
        for a in r.get("agents", []):
            if a not in agents:
                p.append(f"routing row {i}: unknown agent {a}")
    return p


def cell(v) -> str:
    if isinstance(v, list):
        return ", ".join(v) if v else "—"
    return str(v).replace("|", "\\|") or "—"


def render(data: dict) -> str:
    L = [f"# Master skills index, v{data['version']} ({data['updated']}, {data['phase']})", "",
         "Generated from `docs/engineering/skills-index.json` by",
         "`python -I .claude/skills/frc-team-operations/scripts/build_index.py`. **Do not edit by hand.**",
         "", "## Skills", "",
         "| Skill | Category | Purpose | Agents | Verification |", "|---|---|---|---|---|"]
    for s in data["skills"]:
        L.append(f"| {s['name']} | {cell(s['category'])} | {cell(s['purpose'])} | {cell(s['agents'])} | {cell(s['verification']['summary'])} |")
    if data.get("not_built"):
        L += ["", "Not built as skills:", ""]
        L += [f"- **{n['item']}:** {n['decision']}" for n in data["not_built"]]
    L += ["", "## Skill details", ""]
    for s in data["skills"]:
        L += [f"### {s['name']}", "",
              f"- **Category:** {cell(s['category'])}",
              f"- **Purpose:** {cell(s['purpose'])}",
              f"- **Activates on:** {cell(s['activates_on'])}",
              f"- **Depends on:** {cell(s['depends_on'])}",
              f"- **Agents:** {cell(s['agents'])}",
              f"- **Supported tools:** {cell(s['tools'])}",
              f"- **Verification:** {cell(s['verification']['summary'])} Evidence: {cell(s['verification']['evidence'])}",
              f"- **Documentation:** {cell(s['docs'])}",
              f"- **Maintenance:** {cell(s['maintenance'])}", ""]
    L += ["## Agents", "", "| Agent | Reviews | Tools | Status |", "|---|---|---|---|"]
    for a in data["agents"]:
        L.append(f"| {a['name']} | {cell(a['reviews'])} | {cell(a['tools'])} | {cell(a['status'])} |")
    L += ["", "Gates, sign-offs and when each agent runs: `docs/engineering/agent-workflow.md`.", "",
          "## Routing: which skills activate for a request", "",
          "Skills activate from their descriptions; this table is the intended routing. Whether Claude",
          "actually loads these skills is tested by trigger evals (Phase 9).", "",
          "| Request | Primary skill | Also loads | Agents to run | Notes |", "|---|---|---|---|---|"]
    for r in data["routing"]:
        L.append(f"| \"{r['request']}\" | **{r['primary']}** | {cell(r['also'])} | {cell(r['agents'])} | {cell(r['note'])} |")
    L += ["", "## Related", "",
          "- Workflow: `docs/engineering/robot-workflow.md` · Quality standards: `docs/engineering/quality-standards.md`",
          "- Knowledge base: `docs/engineering/knowledge-base/catalog.md`, `sources.md`, `engineering-standards.md`",
          "- Test evidence: `docs/engineering/records/test-log.md`", "",
          "## Maintenance", ""]
    L += [f"- {m}" for m in data["maintenance"]]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    root = pathlib.Path(a.root)
    data = json.loads((root / INDEX).read_text(encoding="utf-8"))
    problems = validate(data, root)
    text = render(data)
    out = root / OUT
    if a.check:
        current = out.read_text(encoding="utf-8").replace("\r\n", "\n") if out.exists() else ""
        if current != text:
            problems.append(f"{OUT} is stale: run build_index.py and commit the result")
    elif not problems:
        out.write_text(text, encoding="utf-8", newline="\n")
    for p in problems:
        print(p)
    print(f"{'OK' if not problems else 'PROBLEMS'}: {len(data['skills'])} skills, {len(data['agents'])} agents, "
          f"{len(data['routing'])} routes, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

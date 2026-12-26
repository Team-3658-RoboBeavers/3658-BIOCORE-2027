"""Run Phase 9 task evals through the Claude Code CLI and save each answer for grading.

Each task runs in a fresh headless session in the repo. Allowed tools: Skill, Read, Grep, Glob
and `python -I` (for calculations). Edits, git, network and other commands are not allowed.
Usage: python -I run_task_evals.py --outdir DIR [--only T01,T02] [--budget 3]
"""
from __future__ import annotations

import argparse
import json
import pathlib
import shutil
import subprocess
import sys

PREFIX = ("Validation run: answer as you normally would for Team 3658, but do not edit, create or "
          "delete any files, run git, or touch hardware. Python is allowed only for calculations.\n\n")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--only", default="")
    ap.add_argument("--budget", type=float, default=3.0)
    a = ap.parse_args(argv)
    here = pathlib.Path(__file__).resolve().parent
    root = here.parents[2]
    out = pathlib.Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    only = set(filter(None, a.only.split(",")))
    for t in json.loads((here / "tasks.json").read_text(encoding="utf-8")):
        if only and t["id"] not in only or (out / f"{t['id']}.json").exists():
            continue
        cmd = [shutil.which("claude") or "claude", "-p", PREFIX + t["prompt"], "--output-format", "stream-json", "--verbose",
               "--allowedTools", "Skill", "Read", "Grep", "Glob", "Bash(python -I:*)",
               "--disallowedTools", "Edit", "Write", "NotebookEdit", "WebFetch", "WebSearch", "Agent", "Task",
               "--no-session-persistence", "--strict-mcp-config", "--max-budget-usd", str(a.budget), "--max-turns", "20"]
        p = subprocess.run(cmd, cwd=root, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                           encoding="utf-8", timeout=900)
        skills, tools, text, cost, reason = [], [], "", None, None
        for line in p.stdout.splitlines():
            try:
                o = json.loads(line)
            except json.JSONDecodeError:
                continue
            if o.get("type") == "assistant":
                for c in o["message"].get("content", []):
                    if c.get("type") == "tool_use":
                        tools.append(c["name"] + ":" + json.dumps(c.get("input"))[:160])
                        if c["name"] == "Skill":
                            skills.append(c["input"].get("skill"))
            if o.get("type") == "result":
                text, cost, reason = o.get("result", ""), o.get("total_cost_usd"), o.get("subtype")
        rec = {**t, "skills": skills, "tools": tools, "answer": text, "cost": cost, "end": reason}
        (out / f"{t['id']}.json").write_text(json.dumps(rec, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"{t['id']} {t['area']:28} skills={skills} end={reason} ${cost}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

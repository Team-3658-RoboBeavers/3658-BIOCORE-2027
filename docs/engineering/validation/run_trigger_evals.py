"""Run skill trigger evals through the Claude Code CLI (Phase 9).

For each query in .claude/skills/<skill>/evals/trigger-evals.json, starts a fresh headless
session in the repo with only the Skill and read tools allowed, stops after the first turn, and
records which skills were invoked. Needs a signed-in `claude` CLI; uses the account's usage.

Usage: python -I run_trigger_evals.py --out results.jsonl [--skills a,b] [--limit N] [--budget 0.5]
Re-running skips queries already in the output file.
"""
from __future__ import annotations

import argparse
import glob
import json
import pathlib
import shutil
import subprocess
import sys

DENY = ["Bash", "Edit", "Write", "NotebookEdit", "WebFetch", "WebSearch", "Agent", "Task"]


def run_one(query: str, budget: float, cwd: pathlib.Path, turns: int = 1) -> dict:
    cmd = [shutil.which("claude") or "claude", "-p", query, "--output-format", "stream-json", "--verbose",
           "--allowedTools", "Skill", "--disallowedTools", *DENY, "--no-session-persistence",
           "--strict-mcp-config", "--max-budget-usd", str(budget), "--max-turns", str(turns)]
    proc = subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True,
                          text=True, encoding="utf-8", timeout=300)
    skills, cost, model, err = [], None, None, None
    for line in proc.stdout.splitlines():
        try:
            o = json.loads(line)
        except json.JSONDecodeError:
            continue
        if o.get("type") == "assistant":
            for c in o["message"].get("content", []):
                if c.get("type") == "tool_use" and c.get("name") == "Skill":
                    skills.append(c.get("input", {}).get("skill"))
                if c.get("type") == "text" and c.get("text", "").startswith("Failed to authenticate"):
                    err = c["text"][:120]
        if o.get("type") == "result":
            cost = o.get("total_cost_usd")
            model = ",".join(o.get("modelUsage", {}).keys())
    return {"skills": skills, "cost": cost, "model": model, "error": err}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--skills", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--budget", type=float, default=0.5)
    ap.add_argument("--evals", default="", help="a JSON list with skill/query/should_trigger (held-out set)")
    ap.add_argument("--only-failed", default="", help="rerun only failures from this earlier results file")
    ap.add_argument("--turns", type=int, default=1, help="agent turns allowed; >1 lets it search before loading a skill")
    ap.add_argument("--negatives", action="store_true", help="only should_trigger=false queries")
    a = ap.parse_args(argv)
    root = pathlib.Path(__file__).resolve().parents[3]
    out = pathlib.Path(a.out)
    done = set()
    if out.exists():
        done = {(r["skill"], r["query"]) for r in map(json.loads, out.read_text(encoding="utf-8").splitlines())}
    wanted = set(filter(None, a.skills.split(",")))
    items = []
    if a.evals:
        items = [(i["skill"], i) for i in json.loads(pathlib.Path(a.evals).read_text(encoding="utf-8"))]
    else:
        for f in sorted(glob.glob(str(root / ".claude/skills/*/evals/trigger-evals.json"))):
            items += [(pathlib.Path(f).parts[-3], i) for i in json.loads(pathlib.Path(f).read_text(encoding="utf-8"))]
    if a.only_failed:
        failed = {(r["skill"], r["query"]) for r in map(json.loads, pathlib.Path(a.only_failed).read_text(encoding="utf-8").splitlines()) if not r["pass"]}
        items = [(s, i) for s, i in items if (s, i["query"]) in failed]
    if a.negatives:
        items = [(s, i) for s, i in items if not i["should_trigger"]]
    n = 0
    for skill, item in items:
        if wanted and skill not in wanted:
            continue
        if True:
            if (skill, item["query"]) in done:
                continue
            if a.limit and n >= a.limit:
                return 0
            r = run_one(item["query"], a.budget, root, a.turns)
            hit = skill in r["skills"]
            rec = {"skill": skill, "query": item["query"], "should_trigger": item["should_trigger"],
                   "invoked": r["skills"], "pass": hit == item["should_trigger"], **{k: r[k] for k in ("cost", "model", "error")}}
            with out.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(f"{'PASS' if rec['pass'] else 'FAIL'} {skill:24} want={item['should_trigger']!s:5} got={r['skills']} ${r['cost']}", flush=True)
            n += 1
            if r["error"]:
                print("stopping: " + r["error"])
                return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

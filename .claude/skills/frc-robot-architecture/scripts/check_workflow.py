"""Check the workflow tracker (docs/engineering/season/status.md).

Every one of the 13 stages must appear once, in order, with an allowed status and a valid gate
date. A stage marked Done must name a sign-off and point to evidence: one or more repo paths
(separated by ';') that exist, or an http(s) link (for Onshape or GitHub PRs). This keeps the
tracker from claiming more than the records show.

Usage: python -I check_workflow.py [--status PATH] [--root PATH]
Exit code 1 if any problem is found.
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import sys

STATUSES = {"Not started", "In progress", "Done", "Skipped"}
COLUMNS = ["Stage", "Name", "Status", "Owner", "Gate date", "Evidence", "Sign-off"]
EMPTY = {"", "—", "-"}


def parse(text: str) -> list[dict]:
    rows, header = [], None
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0] == "Stage":
            header = cells
        elif header and not set(cells[0]) <= {"-", ":"}:
            rows.append(dict(zip(header, cells)))
    if header != COLUMNS:
        raise ValueError("status header must be: " + " | ".join(COLUMNS))
    return rows


def check(rows: list[dict], root: pathlib.Path) -> list[str]:
    problems = []
    stages = [r.get("Stage", "") for r in rows]
    if stages != [str(i) for i in range(1, 14)]:
        problems.append(f"stages must be 1..13 once each, in order; found {stages}")
    for r in rows:
        s = f"stage {r.get('Stage', '?')}"
        status = r.get("Status", "")
        if status not in STATUSES:
            problems.append(f"{s}: status '{status}' not in {sorted(STATUSES)}")
        try:
            dt.date.fromisoformat(r.get("Gate date", ""))
        except ValueError:
            problems.append(f"{s}: gate date must be YYYY-MM-DD")
        if status == "Done":
            if r.get("Sign-off", "") in EMPTY:
                problems.append(f"{s}: Done with no sign-off")
            evidence = r.get("Evidence", "")
            if evidence in EMPTY:
                problems.append(f"{s}: Done with no evidence")
            else:
                for item in (e.strip().strip("`") for e in evidence.split(";")):
                    if item.startswith(("http://", "https://")):
                        continue
                    if not (root / item).exists():
                        problems.append(f"{s}: evidence '{item}' does not exist")
        if status == "Skipped" and r.get("Sign-off", "") in EMPTY:
            problems.append(f"{s}: Skipped needs a sign-off (who decided)")
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--status", default="docs/engineering/season/status.md")
    ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    try:
        rows = parse(pathlib.Path(a.status).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"error: {e}")
        return 1
    problems = check(rows, pathlib.Path(a.root))
    for p in problems:
        print(p)
    done = sum(r.get("Status") == "Done" for r in rows)
    print(f"{'OK' if not problems else 'PROBLEMS'}: {done}/13 stages done, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

"""Find FRC rule citations that can't be checked or that a later Team Update / Q&A changed.

Citation format (frc-game-strategy skill): [G205, TU03] or [GM §6.4.2, v1 2027-01-09].
A citation is a bracket group containing a rule number (one or two capitals + 3 digits) or a
manual section (GM §x.y). It does not judge whether the claim itself is right.

Usage: python check_citations.py [--log PATH] PATH [PATH ...]
Exit code 1 if any issue is found, so it can run in CI.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

DEFAULT_LOG = pathlib.Path("docs/engineering/knowledge-base/game/team-updates.md")
_BRACKET = re.compile(r"\[([^\[\]\n]+)\](?!\()")  # skip markdown links [text](url)
_RULE = re.compile(r"\b([A-Z]{1,2}\d{3})\b")
_SECTION = re.compile(r"GM\s*§\s*([\d.]*\d)")
_TU = re.compile(r"\bTU\s*0*(\d+)\b")
_QA = re.compile(r"\bQA\s*0*(\d+)\b")
_MANUAL_VERSION = re.compile(r"\bv\d+\b")


def parse_log(text: str) -> tuple[dict[str, list[int]], dict[str, list[int]]]:
    """Return ({rule: [TU numbers that changed it]}, {rule: [QA numbers]}) from the log table."""
    tus: dict[str, list[int]] = {}
    qas: dict[str, list[int]] = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or set(cells[0]) <= set("-: "):
            continue
        source, rules = cells[1], _RULE.findall(cells[2]) + ["GM§" + s for s in _SECTION.findall(cells[2])]
        tu, qa = _TU.search(source), _QA.search(source)
        for rule in rules:
            if tu:
                tus.setdefault(rule, []).append(int(tu.group(1)))
            if qa:
                qas.setdefault(rule, []).append(int(qa.group(1)))
    return tus, qas


def check_text(text: str, tus: dict[str, list[int]], qas: dict[str, list[int]], where: str = "") -> list[str]:
    issues = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for m in _BRACKET.finditer(line):
            body = m.group(1)
            rules = _RULE.findall(body) + ["GM§" + s for s in _SECTION.findall(body)]
            if not rules:
                continue
            loc = f"{where}:{lineno}: [{body}]"
            tu = _TU.search(body)
            cited_tu = int(tu.group(1)) if tu else (0 if _MANUAL_VERSION.search(body) else None)
            if cited_tu is None:
                issues.append(f"{loc} no version or Team Update tag; can't check staleness")
                continue
            cited_qa = {int(q) for q in _QA.findall(body)}
            for rule in rules:
                newer = sorted(n for n in tus.get(rule, []) if n > cited_tu)
                if newer:
                    issues.append(f"{loc} STALE: {rule} changed in " + ", ".join(f"TU{n:02d}" for n in newer))
                unseen = sorted(set(qas.get(rule, [])) - cited_qa)
                if unseen:
                    issues.append(f"{loc} check: {rule} clarified by " + ", ".join(f"QA{n}" for n in unseen))
    return issues


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("paths", nargs="+", type=pathlib.Path)
    ap.add_argument("--log", type=pathlib.Path, default=DEFAULT_LOG)
    args = ap.parse_args(argv)
    tus, qas = parse_log(args.log.read_text(encoding="utf-8")) if args.log.exists() else ({}, {})
    if not args.log.exists():
        print(f"note: no Team Update log at {args.log}; only missing version tags are checked")
    files = [f for p in args.paths for f in ([p] if p.is_file() else sorted(p.rglob("*.md")))]
    issues = []
    for f in files:
        issues += check_text(f.read_text(encoding="utf-8"), tus, qas, str(f))
    print("\n".join(issues) if issues else f"OK: {len(files)} files, no citation issues")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())

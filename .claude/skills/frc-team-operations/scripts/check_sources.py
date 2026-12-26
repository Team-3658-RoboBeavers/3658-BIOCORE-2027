"""Check the knowledge-base source registry (docs/engineering/knowledge-base/sources.md).

Offline checks: every row has all columns filled, IDs are unique and in order, Type and Status
use the allowed words, URLs look real, review dates are valid and not older than --max-age days,
and every S-0xx cited anywhere in docs/ or .claude/ exists in the registry.
--online also requests each http(s) URL once (GET, 20 s timeout) and reports failures. It sends
no credentials and no team data. Some vendor sites refuse automated requests (HTTP 403/429);
those are reported as "blocked", not as dead links.

Usage: python -I check_sources.py [--registry PATH] [--root PATH] [--max-age DAYS] [--online]
Exit code 1 if any problem is found.
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import sys
import urllib.error
import urllib.request

COLUMNS = ["ID", "Source", "URL / location", "Published / version", "Season", "Hardware",
           "Software version", "Type", "Status", "Last reviewed"]
TYPES = {"Official", "Vendor", "Community", "Standard", "Internal"}
STATUSES = ("Verified", "Read", "Linked", "Pending", "Not opened", "Not our stack", "Superseded")
ID_RE = re.compile(r"^S-\d{3}$")
CITE_RE = re.compile(r"\bS-(\d{3})\b")


def parse_registry(text: str) -> list[dict]:
    rows, header = [], None
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0] == "ID":
            header = cells
            continue
        if header is None or set(cells[0]) <= {"-", ":"}:
            continue
        rows.append(dict(zip(header, cells)) | {"_cells": len(cells), "_ncols": len(header)})
    if header != COLUMNS:
        raise ValueError(f"registry header must be: {' | '.join(COLUMNS)}")
    return rows


def check_rows(rows: list[dict], today: dt.date, max_age: int) -> list[str]:
    problems, seen, last = [], set(), 0
    for r in rows:
        rid = r.get("ID", "?")
        if r["_cells"] != r["_ncols"]:
            problems.append(f"{rid}: has {r['_cells']} cells, expected {r['_ncols']}")
            continue
        if not ID_RE.match(rid):
            problems.append(f"{rid}: ID must look like S-001")
            continue
        n = int(rid[2:])
        if rid in seen:
            problems.append(f"{rid}: duplicate ID")
        if n < last:
            problems.append(f"{rid}: out of order (after S-{last:03d})")
        seen.add(rid)
        last = max(last, n)
        for col in COLUMNS:
            if not r.get(col):
                problems.append(f"{rid}: empty '{col}' (use — when not applicable)")
        if r["Type"] not in TYPES:
            problems.append(f"{rid}: Type '{r['Type']}' not in {sorted(TYPES)}")
        if not r["Status"].startswith(STATUSES):
            problems.append(f"{rid}: Status must start with one of {list(STATUSES)}")
        loc = r["URL / location"]
        if "…" in loc or "..." in loc:
            problems.append(f"{rid}: shortened URL")
        if r["Status"].startswith(("Verified", "Read", "Linked")) and not loc.startswith(("http://", "https://")):
            problems.append(f"{rid}: status {r['Status'].split()[0]} needs a full URL")
        try:
            reviewed = dt.date.fromisoformat(r["Last reviewed"])
            if (today - reviewed).days > max_age and not r["Status"].startswith(("Not our stack", "Superseded")):
                problems.append(f"{rid}: last reviewed {reviewed}, older than {max_age} days")
        except ValueError:
            problems.append(f"{rid}: Last reviewed must be YYYY-MM-DD")
    return problems


def check_citations(root: pathlib.Path, ids: set[str], registry: pathlib.Path) -> list[str]:
    problems = []
    for base in ("docs", ".claude"):
        for f in (root / base).rglob("*.md"):
            if f.resolve() == registry.resolve():
                continue
            for i, line in enumerate(f.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                for num in CITE_RE.findall(line):
                    if f"S-{num}" not in ids:
                        problems.append(f"{f.relative_to(root)}:{i}: cites S-{num}, not in registry")
    return problems


def check_online(rows: list[dict]) -> list[str]:
    problems = []
    for r in rows:
        url = r.get("URL / location", "")
        if not url.startswith(("http://", "https://")):
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (FRC 3658 source check)"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                code = resp.status
        except urllib.error.HTTPError as e:
            code = e.code
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            problems.append(f"{r['ID']}: unreachable ({type(e).__name__})")
            continue
        if code in (403, 429):
            print(f"note {r['ID']}: blocked (HTTP {code}); check by hand")
        elif code >= 400:
            problems.append(f"{r['ID']}: HTTP {code} {url}")
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--registry", default="docs/engineering/knowledge-base/sources.md")
    ap.add_argument("--root", default=".")
    ap.add_argument("--max-age", type=int, default=365)
    ap.add_argument("--online", action="store_true")
    a = ap.parse_args(argv)
    reg, root = pathlib.Path(a.registry), pathlib.Path(a.root)
    try:
        rows = parse_registry(reg.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"error: {e}")
        return 1
    problems = check_rows(rows, dt.date.today(), a.max_age)
    problems += check_citations(root, {r["ID"] for r in rows}, reg)
    if a.online:
        problems += check_online(rows)
    for p in problems:
        print(p)
    print(f"{'OK' if not problems else 'PROBLEMS'}: {len(rows)} sources, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

"""Check that the robot's pinned software versions agree with each other, and (optionally) what is newer.

Offline (CI): reads GradleRIO from build.gradle and every vendordeps/*.json, then checks
  - each vendordep's javaDependencies use the vendordep's own version (no half-updated manifest),
  - the pinned table in docs/Software-Compatibility.md lists the same versions as the build files.
--online also fetches each vendordep's published jsonUrl and the WPILib GitHub releases list and
reports where a newer version is published. It only reports: upgrading is a reviewed change
(see docs/engineering/maintenance.md). Sends no credentials and no team data.

Usage: python -I check_versions.py [--root PATH] [--online]
Exit code 1 if an offline problem is found. Newer versions online are reported, not failures.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import urllib.request

GRADLERIO_RE = re.compile(r'id\s+"org\.wpilib\.GradleRIO"\s+version\s+"([^"]+)"')
# Vendordeps that ship with WPILib itself and carry placeholder versions (e.g. 1.0.0).
BUNDLED = {"CameraServer", "Commands v3"}
# Compatibility-table component names for each pinned item.
TABLE_NAMES = {"WPILib": "WPILib / GradleRIO", "ChoreoLib": "ChoreoLib / GUI",
               "CTRE-Phoenix (v6)": "Phoenix 6", "photonlib": "PhotonLib"}
WPILIB_RELEASES = "https://api.github.com/repos/wpilibsuite/allwpilib/releases?per_page=10"


def read_pins(root: pathlib.Path) -> tuple[dict, list[str], dict]:
    """Return ({name: version}, problems, {name: jsonUrl})."""
    pins, problems, urls = {}, [], {}
    m = GRADLERIO_RE.search((root / "build.gradle").read_text(encoding="utf-8"))
    if m:
        pins["WPILib"] = m.group(1)
    else:
        problems.append("build.gradle: GradleRIO version not found")
    for f in sorted((root / "vendordeps").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        name, ver = d.get("name", f.stem), d.get("version", "")
        if name in BUNDLED:
            continue
        pins[name] = ver
        if d.get("jsonUrl"):
            urls[name] = d["jsonUrl"]
        for dep in d.get("javaDependencies", []):
            if dep.get("groupId", "").startswith(("com.google", "org.ejml", "us.hebi")):
                continue
            if dep.get("version") != ver:
                problems.append(f"{f.name}: {dep.get('artifactId')} is {dep.get('version')}, manifest says {ver}")
    return pins, problems, urls


def read_table(text: str) -> dict:
    """Parse the '### Pinned set' table into {component: version cell}."""
    out, on = {}, False
    for line in text.splitlines():
        if line.startswith("### "):
            on = line.strip() == "### Pinned set"
            continue
        if on and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2 and cells[0] not in ("Component",) and not set(cells[0]) <= {"-", " "}:
                out[cells[0]] = cells[1]
    return out


def check_table(pins: dict, table: dict) -> list[str]:
    problems = []
    for name, ver in pins.items():
        comp = TABLE_NAMES.get(name)
        if comp is None:
            problems.append(f"no compatibility-table mapping for vendordep '{name}' (add it to TABLE_NAMES and the table)")
        elif comp not in table:
            problems.append(f"Software-Compatibility.md pinned table has no row '{comp}'")
        elif ver not in table[comp]:
            problems.append(f"Software-Compatibility.md lists {comp} as '{table[comp]}', build files pin {ver}")
    return problems


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "frc-version-check/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def online_report(pins: dict, urls: dict, fetch=fetch_json) -> list[str]:
    lines = []
    try:
        tags = [r["tag_name"].lstrip("v") for r in fetch(WPILIB_RELEASES) if r.get("tag_name", "").lstrip("v").startswith("2027")]
        newest = tags[0] if tags else None
        lines.append(f"WPILib: pinned {pins.get('WPILib')}, newest 2027 release on GitHub {newest}"
                     + (" (NEWER AVAILABLE)" if newest and newest != pins.get("WPILib") else ""))
    except Exception as e:  # report and continue; network failures are not robot problems
        lines.append(f"WPILib: could not check ({type(e).__name__})")
    for name, url in urls.items():
        try:
            pub = fetch(url).get("version")
            flag = " (NEWER OR DIFFERENT)" if pub and pub != pins[name] else ""
            lines.append(f"{name}: pinned {pins[name]}, published at jsonUrl {pub}{flag}")
        except Exception as e:
            lines.append(f"{name}: could not check {url} ({type(e).__name__})")
    return lines


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(pathlib.Path(__file__).resolve().parents[4]))
    ap.add_argument("--online", action="store_true")
    a = ap.parse_args(argv)
    root = pathlib.Path(a.root)
    pins, problems, urls = read_pins(root)
    problems += check_table(pins, read_table((root / "docs/Software-Compatibility.md").read_text(encoding="utf-8")))
    for p in problems:
        print("PROBLEM:", p)
    print(f"{'OK' if not problems else 'FAIL'}: {len(pins)} pinned components, {len(problems)} problems")
    if a.online:
        print("Online (report only; upgrades need a reviewed PR):")
        for line in online_report(pins, urls):
            print("  " + line)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

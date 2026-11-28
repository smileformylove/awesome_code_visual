#!/usr/bin/env python3
"""Check the Products/Open-Source list against live GitHub stars.

The main list must be in descending star order. Entries in the collapsed
Emerging projects block are checked against the 100-star boundary with a small
grace band because GitHub counts can change between runs.

Usage:
    GITHUB_TOKEN=... python scripts/check_star_order.py README.md
"""

from __future__ import annotations

import json
import os
import re
import sys
from urllib.request import Request, urlopen

BADGE_RE = re.compile(r"img\.shields\.io/github/stars/([\w.-]+/[\w.-]+)\.svg")
ENTRY_RE = re.compile(r"^(\d+)\.\s+\*\*\[([^\]]+)\]")
NESTED_RE = re.compile(r"^\s*-\s+\*\*\[([^\]]+)\]")
SECTION_START = "### Open-Source"
SECTION_END = "### Closed-Source / Hosted"
EMERGING_MARKER = "Emerging projects"
THRESHOLD = 100
GRACE = 10


def parse_entries(path: str):
    entries = []
    orphans = []
    lines = open(path, encoding="utf-8").readlines()
    in_section = False
    emerging = False
    current = None
    for lineno, line in enumerate(lines, start=1):
        if SECTION_START in line:
            in_section = True
            continue
        if SECTION_END in line:
            break
        if not in_section:
            continue
        if "<summary>" in line and EMERGING_MARKER in line:
            emerging = True
        ranked = ENTRY_RE.match(line)
        nested = NESTED_RE.match(line)
        if ranked:
            current = (int(ranked.group(1)), ranked.group(2), None)
        elif nested:
            current = (None, nested.group(1), None)
        badge = BADGE_RE.search(line)
        if badge:
            if current:
                entries.append((*current, badge.group(1), emerging))
                current = None
            else:
                orphans.append((lineno, badge.group(1)))
    return entries, orphans


def fetch_stars(repo: str, token: str) -> int | None:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-code-visual-star-check",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        req = Request(f"https://api.github.com/repos/{repo}", headers=headers)
        with urlopen(req, timeout=20) as response:
            return int(json.load(response)["stargazers_count"])
    except Exception as exc:
        print(f"WARN: could not fetch {repo}: {exc}", file=sys.stderr)
        return None


def main(argv: list[str]) -> int:
    path = argv[1] if len(argv) > 1 else "README.md"
    token = os.environ.get("GITHUB_TOKEN", "")
    entries, orphans = parse_entries(path)
    if not entries:
        raise SystemExit("No Products/Open-Source entries found")
    if orphans:
        for line, repo in orphans:
            print(f"ERROR: unclaimed star badge at line {line}: {repo}")
        return 1

    checked = []
    for position, name, _parent, repo, emerging in entries:
        stars = fetch_stars(repo, token)
        if stars is not None:
            checked.append((position, name, repo, stars, emerging))
    if not checked:
        raise SystemExit("No GitHub star counts could be fetched")

    for position, name, repo, stars, emerging in checked:
        label = " [emerging]" if emerging else ""
        print(f"{position or '-':>3} {stars:>8} {name} ({repo}){label}")

    failed = False
    main = [item for item in checked if not item[4]]
    inversions = [(left, right) for left, right in zip(main, main[1:]) if left[3] < right[3]]
    if inversions:
        failed = True
        print("\nOut of order:")
        for left, right in inversions:
            print(f"  {right[1]} ({right[3]}) should precede {left[1]} ({left[3]})")

    crossings = [
        item for item in checked
        if (not item[4] and item[3] < THRESHOLD - GRACE)
        or (item[4] and item[3] >= THRESHOLD + GRACE)
    ]
    if crossings:
        failed = True
        print("\nEntries on the wrong side of the 100-star boundary:")
        for item in crossings:
            print(f"  {item[1]} ({item[3]} stars)")

    if not failed:
        print("\nOK: star order and Emerging projects boundary pass.")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

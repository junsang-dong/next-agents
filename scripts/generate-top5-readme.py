#!/usr/bin/env python3
"""Generate README-CATEGORY-TOP5.md from README.md by GitHub star count."""

import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
OUTPUT = ROOT / "README-CATEGORY-TOP5.md"

CATEGORIES = [
    "Frameworks",
    "Testing and Evaluation",
    "Software Development",
    "Research",
    "Conversational / General Agents",
    "Game / Simulation",
    "Knowledge Management",
    "Automation",
]

GITHUB_RE = re.compile(
    r"https?://(?:www\.)?github\.com/([^/\s)]+)/([^/\s)#?]+)",
    re.IGNORECASE,
)
ITEM_RE = re.compile(r"^[-*]\s+\[")


def extract_repo(line: str) -> Optional[str]:
    match = GITHUB_RE.search(line)
    if not match:
        return None
    owner, repo = match.group(1), match.group(2)
    return f"{owner}/{repo}"


def fetch_stars(repos: Set[str]) -> Dict[str, int]:
    stars: Dict[str, int] = {}
    for repo in sorted(repos):
        try:
            result = subprocess.run(
                ["gh", "api", f"repos/{repo}", "--jq", ".stargazers_count"],
                capture_output=True,
                text=True,
                check=True,
                timeout=30,
            )
            stars[repo] = int(result.stdout.strip())
        except (subprocess.CalledProcessError, ValueError, subprocess.TimeoutExpired):
            stars[repo] = 0
            print(f"warning: failed to fetch stars for {repo}", file=sys.stderr)
    return stars


def parse_readme(text: str) -> Tuple[str, str, Dict[str, List[Tuple[int, str, Optional[str]]]]]:
    lines = text.splitlines()
    header_end = 0
    for i, line in enumerate(lines):
        if line.startswith("## Table of Contents"):
            header_end = i
            break

    header_lines = lines[:header_end]
    body_lines = lines[header_end:]

    categories: Dict[str, List[Tuple[int, str, Optional[str]]]] = {c: [] for c in CATEGORIES}
    current_category: Optional[str] = None
    item_index = 0

    for line in body_lines:
        if line.startswith("## ") and not line.startswith("### "):
            title = line[3:].strip()
            current_category = title if title in CATEGORIES else None
            continue

        if current_category == "Automation" and line.startswith("### "):
            # Merge Browser subsection into Automation pool.
            continue

        if current_category and ITEM_RE.match(line):
            repo = extract_repo(line)
            categories[current_category].append((item_index, line, repo))
            item_index += 1

    header = "\n".join(header_lines)
    return header, "\n".join(lines[header_end:]), categories


def build_output(header: str, categories: Dict[str, List[Tuple[int, str, Optional[str]]]], stars: Dict[str, int]) -> str:
    filter_note = (
        "> Each category below lists only the **top 5 repositories by GitHub stars** "
        "from the full [README.md](README.md)."
    )

    toc = """## Table of Contents

- [🤖 Awesome Agents](#-awesome-agents)
  - [Table of Contents](#table-of-contents)
  - [Frameworks](#frameworks)
  - [Testing and Evaluation](#testing-and-evaluation)
  - [Software Development](#software-development)
  - [Research](#research)
  - [Conversational / General Agents](#conversational--general-agents)
  - [Game / Simulation](#game--simulation)
  - [Knowledge Management](#knowledge-management)
  - [Automation](#automation)
"""

    parts = [header.rstrip(), "", filter_note, "", toc.rstrip()]

    for category in CATEGORIES:
        items = categories[category]
        ranked = sorted(
            items,
            key=lambda item: (-stars.get(item[2], 0) if item[2] else 0, item[0]),
        )
        top5 = ranked[:5]

        parts.append("")
        parts.append(f"## {category}")
        parts.append("")
        for _, line, _ in top5:
            parts.append(line)

    return "\n".join(parts) + "\n"


def main() -> None:
    text = README.read_text(encoding="utf-8")
    header, _, categories = parse_readme(text)

    all_repos: Set[str] = set()
    for items in categories.values():
        for _, _, repo in items:
            if repo:
                all_repos.add(repo)

    print(f"Fetching stars for {len(all_repos)} repositories...", file=sys.stderr)
    stars = fetch_stars(all_repos)

    output = build_output(header, categories, stars)
    OUTPUT.write_text(output, encoding="utf-8")

    print(f"Wrote {OUTPUT}", file=sys.stderr)
    for category in CATEGORIES:
        items = categories[category]
        ranked = sorted(
            items,
            key=lambda item: (-stars.get(item[2], 0) if item[2] else 0, item[0]),
        )
        print(f"\n{category}:", file=sys.stderr)
        for _, line, repo in ranked[:5]:
            name_match = re.match(r"^[-*]\s+\[([^\]]+)\]", line)
            name = name_match.group(1) if name_match else "?"
            count = stars.get(repo, 0) if repo else 0
            print(f"  {name}: {count:,} ({repo or 'no github'})", file=sys.stderr)


if __name__ == "__main__":
    main()

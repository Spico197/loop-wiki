#!/usr/bin/env python3
"""Catch high-impact Markdown constructs that commonly break in Obsidian tables."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


WIKILINK = re.compile(r"!?\[\[[^\]]+\]\]")
UNESCAPED_PIPE = re.compile(r"(?<!\\)\|")
DISPLAY_MATH = re.compile(r"(?<!\\)\$\$")
TABLE_SEPARATOR = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*$")
SKIP_DIRS = {
    ".agents",
    ".codex",
    ".git",
    ".llm-wiki",
    ".obsidian",
    ".wiki",
    "copilot",
    "node_modules",
    "site",
    "skills",
    "Sources",
}


def markdown_files(root: Path):
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        yield path


def is_table_row(line: str) -> bool:
    return line.lstrip().startswith("|") and line.rstrip().endswith("|")


def lint_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    issues: list[str] = []

    if len(DISPLAY_MATH.findall(text)) % 2:
        issues.append(f"{path}: unbalanced display-math delimiters ($$)")

    for number, line in enumerate(lines, 1):
        if not is_table_row(line):
            continue
        for match in WIKILINK.finditer(line):
            if UNESCAPED_PIPE.search(match.group(0)):
                issues.append(
                    f"{path}:{number}: unescaped Wikilink/embed alias pipe inside table"
                )
        if "$$" in line:
            issues.append(f"{path}:{number}: display math inside Markdown table")

    index = 0
    while index < len(lines):
        if is_table_row(lines[index]) and not TABLE_SEPARATOR.match(lines[index]):
            previous_is_table = index > 0 and is_table_row(lines[index - 1])
            if not previous_is_table:
                if index + 1 >= len(lines) or not TABLE_SEPARATOR.match(lines[index + 1]):
                    issues.append(
                        f"{path}:{index + 1}: table header is not followed by a separator row"
                    )
        index += 1
    return issues


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("vault", type=Path)
    args = parser.parse_args()
    root = args.vault.resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    issues = [issue for path in markdown_files(root) for issue in lint_file(path)]
    if issues:
        print("\n".join(issues))
        print(f"Obsidian lint failed with {len(issues)} issue(s).", file=sys.stderr)
        return 1
    print("Obsidian lint passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

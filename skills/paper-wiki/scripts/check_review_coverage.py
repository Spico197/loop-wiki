#!/usr/bin/env python3
"""Verify that a review links every in-scope paper card by stable ID."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


PAPER_LINK = re.compile(r"\[\[Papers/([^#|\\\]]+)(?:\\?\|[^\]]+)?\]\]", re.IGNORECASE)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("vault", type=Path)
    parser.add_argument("review", type=Path, help="Review path, absolute or relative to the Vault")
    args = parser.parse_args()

    root = args.vault.resolve()
    review = args.review if args.review.is_absolute() else root / args.review
    papers_dir = root / "Papers"
    if not papers_dir.is_dir():
        parser.error(f"missing paper directory: {papers_dir}")
    if not review.is_file():
        parser.error(f"missing review: {review}")

    paper_ids = {
        path.stem
        for path in papers_dir.glob("*.md")
        if not path.stem.lower().startswith(("00 ", "index"))
    }
    linked_ids = {match.group(1).strip() for match in PAPER_LINK.finditer(review.read_text(errors="replace"))}
    missing = sorted(paper_ids - linked_ids)
    unknown = sorted(linked_ids - paper_ids)

    print(f"Paper cards: {len(paper_ids)}")
    print(f"Linked paper IDs: {len(linked_ids & paper_ids)}")
    if missing:
        print("Missing: " + ", ".join(missing))
    if unknown:
        print("Unknown links: " + ", ".join(unknown))
    return 1 if missing or unknown else 0


if __name__ == "__main__":
    raise SystemExit(main())


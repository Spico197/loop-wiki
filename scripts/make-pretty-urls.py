#!/usr/bin/env python3
"""Add directory-style aliases for Quartz pages on static hosts.

Quartz emits ``papers/example.html`` while linking to ``papers/example``.
GitHub Pages artifact deployments do not resolve that extensionless URL, so
we also publish ``papers/example/index.html``. This keeps Quartz's clean links
working for direct visits, refreshes, and copied URLs.
"""

from __future__ import annotations

import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "site" / "public"
EXPECTED_PAPERS = len(list((ROOT / "Papers").glob("*.md")))


def make_pretty_urls() -> int:
    if not PUBLIC.is_dir():
        raise RuntimeError(f"Quartz output does not exist: {PUBLIC}")

    paper_pages = [page for page in (PUBLIC / "papers").glob("*.html") if page.name != "index.html"]
    if len(paper_pages) != EXPECTED_PAPERS:
        raise RuntimeError(
            f"Expected {EXPECTED_PAPERS} built paper pages, found {len(paper_pages)}"
        )

    created = 0
    for source in sorted(PUBLIC.rglob("*.html")):
        relative = source.relative_to(PUBLIC)
        if source.name == "index.html" or relative == Path("404.html"):
            continue
        destination = source.with_suffix("") / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        created += 1
    return created


if __name__ == "__main__":
    print(f"Created {make_pretty_urls()} directory-style page aliases.")

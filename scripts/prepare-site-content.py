#!/usr/bin/env python3
"""Prepare the public Quartz content tree from the editable Obsidian Vault.

The Vault remains the source of truth. This script copies only public learning
content, changes ``00 Home.md`` into Quartz's ``index.md``, and rewrites local
PDF evidence links to the corresponding public arXiv/OpenReview PDF.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "site" / "content"
PUBLIC_DIRS = (
    "Papers",
    "External Papers",
    "Topics",
    "Concepts",
    "Research Questions",
    "Reviews",
    "Notes",
    "Logs",
    "Views",
)
PUBLIC_ROOT_FILES = ("00 Home.md",)
PUBLIC_SUFFIXES = {".md", ".base", ".canvas"}

SOURCE_LINK = re.compile(r"^- \[(arxiv|openreview|paper)\]\((https?://[^)]+)\)\s*$", re.M)
PDF_PAGE_LINK = re.compile(
    r"\[\[Sources/PDF/([^#|\\\]]+)\.pdf#page=(\d+)\\?\|([^\]]+)\]\]"
)
PDF_FILE_LINK = re.compile(
    r"\[\[Sources/PDF/([^#|\\\]]+)\.pdf\\?\|([^\]]+)\]\]"
)


def public_pdf_url(source_url: str) -> str:
    if "arxiv.org/abs/" in source_url:
        return source_url.replace("/abs/", "/pdf/")
    if "arxiv.org/pdf/" in source_url:
        return source_url.removesuffix(".pdf")
    if "openreview.net/forum?id=" in source_url:
        return source_url.replace("/forum?id=", "/pdf?id=")
    if "openaccess.thecvf.com/" in source_url and "/html/" in source_url:
        return source_url.replace("/html/", "/papers/").removesuffix(".html") + ".pdf"
    if "aclanthology.org/" in source_url:
        return source_url.rstrip("/") + ".pdf"
    if "isca-archive.org/" in source_url and source_url.endswith(".html"):
        return source_url.removesuffix(".html") + ".pdf"
    if source_url == "https://www.alphaxiv.org/pdf/2610.looped-models-fixed-points":
        return "https://arxiv.org/pdf/2610.06833"
    if (
        source_url
        == "https://seed.bytedance.com/en/public_papers/recycler-cost-free-latent-reasoning-via-hidden-state-recycling"
    ):
        return "https://lf3-static.bytednsdoc.com/obj/eden-cn/hyvsmeh7uhobf/recycler_arxiv%20(2).pdf"
    return source_url


def collect_paper_sources() -> dict[str, str]:
    sources: dict[str, str] = {}
    for note in sorted((ROOT / "Papers").glob("*.md")):
        matches = SOURCE_LINK.findall(note.read_text(errors="replace"))
        if not matches:
            continue
        # Prefer the canonical arXiv/OpenReview entry over ancillary links.
        matches.sort(key=lambda item: {"arxiv": 0, "openreview": 1, "paper": 2}[item[0]])
        sources[note.stem] = public_pdf_url(matches[0][1])
    return sources


def rewrite_markdown(text: str, sources: dict[str, str]) -> tuple[str, int]:
    rewritten = 0

    def page_link(match: re.Match[str]) -> str:
        nonlocal rewritten
        paper_id, page, label = match.groups()
        source = sources.get(paper_id)
        if not source:
            return match.group(0)
        rewritten += 1
        clean_label = label.replace("\\|", "|")
        return f"[{clean_label}]({source}#page={page})"

    def file_link(match: re.Match[str]) -> str:
        nonlocal rewritten
        paper_id, label = match.groups()
        source = sources.get(paper_id)
        if not source:
            return match.group(0)
        rewritten += 1
        clean_label = label.replace("\\|", "|")
        return f"[{clean_label}]({source})"

    text = PDF_PAGE_LINK.sub(page_link, text)
    text = PDF_FILE_LINK.sub(file_link, text)
    text = text.replace("[[00 Home|", "[[index|").replace("[[00 Home]]", "[[index]]")
    return text, rewritten


def copy_public_content() -> tuple[int, int]:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True)
    sources = collect_paper_sources()
    copied = 0
    rewritten = 0

    inputs: list[Path] = [ROOT / name for name in PUBLIC_ROOT_FILES]
    for directory in PUBLIC_DIRS:
        source_dir = ROOT / directory
        if source_dir.exists():
            inputs.extend(path for path in source_dir.rglob("*") if path.is_file())

    for source in sorted(inputs):
        if source.suffix.lower() not in PUBLIC_SUFFIXES:
            continue
        relative = source.relative_to(ROOT)
        if relative.as_posix() == "00 Home.md":
            relative = Path("index.md")
        destination = OUTPUT / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        text = source.read_text(errors="replace")
        if source.suffix.lower() == ".md":
            text, count = rewrite_markdown(text, sources)
            rewritten += count
        destination.write_text(text)
        copied += 1

    attachments = ROOT / "Sources" / "Attachments"
    if attachments.exists():
        shutil.copytree(attachments, OUTPUT / "Sources" / "Attachments", dirs_exist_ok=True)

    unresolved = []
    for note in OUTPUT.rglob("*.md"):
        if "[[Sources/PDF/" in note.read_text(errors="replace"):
            unresolved.append(str(note.relative_to(OUTPUT)))
    if unresolved:
        raise RuntimeError(f"Unresolved local PDF links in public content: {unresolved[:10]}")
    expected = len(list((ROOT / "Papers").glob("*.md")))
    if len(sources) != expected:
        raise RuntimeError(f"Expected {expected} public paper sources, found {len(sources)}")
    return copied, rewritten


if __name__ == "__main__":
    copied, rewritten = copy_public_content()
    print(f"Prepared {copied} public files; rewrote {rewritten} PDF evidence links.")

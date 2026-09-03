from __future__ import annotations

import hashlib
import json
import subprocess
import time
from pathlib import Path
from typing import Dict

from .catalog import PaperRecord
from .config import Paths


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def download_pdf(record: PaperRecord, paths: Paths, attempts: int = 4) -> Path:
    destination = paths.pdfs / f"{record.paper_id}.pdf"
    if destination.exists() and destination.stat().st_size > 10_000:
        return destination
    primary_url = record.pdf_url
    if not primary_url:
        raise RuntimeError(f"No PDF URL for {record.paper_id}: {record.title}")
    urls = [primary_url]
    if "arxiv.org/pdf/" in primary_url:
        arxiv_id = primary_url.split("/pdf/", 1)[1].removesuffix(".pdf")
        urls = [
            f"https://arxiv.org/pdf/{arxiv_id}",
            # The export mirror can lag behind a newly published arXiv version.
            # Prefer the canonical endpoint so an explicit/latest version is
            # downloaded before falling back to the mirror.
            f"https://export.arxiv.org/pdf/{arxiv_id}",
            primary_url,
        ]
    paper_link = record.links.get("paper")
    if isinstance(paper_link, str) and paper_link.endswith(".pdf") and paper_link not in urls:
        urls.append(paper_link)
    partial = destination.with_suffix(".pdf.part")
    last_error = None
    for attempt in range(attempts):
        url = urls[attempt % len(urls)]
        try:
            subprocess.run(
                [
                    "curl",
                    "--fail",
                    "--location",
                    "--silent",
                    "--show-error",
                    "--retry",
                    "2",
                    "--connect-timeout",
                    "20",
                    "--max-time",
                    "300",
                    "--user-agent",
                    "LoopModelsWiki/0.1 personal-research",
                    "--output",
                    str(partial),
                    url,
                ],
                check=True,
            )
            if partial.stat().st_size < 10_000:
                raise RuntimeError(f"Downloaded file is too small: {url}")
            if partial.read_bytes()[:5] != b"%PDF-":
                raise RuntimeError(f"Downloaded content is not a PDF: {url}")
            partial.replace(destination)
            return destination
        except Exception as exc:
            last_error = exc
            partial.unlink(missing_ok=True)
            if attempt + 1 < attempts:
                time.sleep(min(2**attempt, 10))
    raise RuntimeError(f"Could not download {record.paper_id} from {urls}") from last_error


def source_fingerprint(record: PaperRecord, pdf_path: Path) -> Dict[str, str]:
    return {
        "paper_id": record.paper_id,
        "pdf_sha256": sha256_file(pdf_path),
        "source_url": record.pdf_url or "",
    }

from __future__ import annotations

import json
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional

import yaml

from .config import Paths, ensure_dirs


@dataclass
class PaperRecord:
    paper_id: str
    title: str
    authors: List[str]
    year: int
    published_date: str
    venue: str
    category: str
    mechanism_tags: List[str] = field(default_factory=list)
    focus_tags: List[str] = field(default_factory=list)
    domain_tags: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    description: str = ""
    links: Dict[str, object] = field(default_factory=dict)
    foundation: bool = False
    must_read: bool = False
    catalog_fit: str = "strict"

    @property
    def pdf_url(self) -> Optional[str]:
        arxiv = self.links.get("arxiv")
        if isinstance(arxiv, str) and arxiv:
            return arxiv.replace("/abs/", "/pdf/") + ("" if arxiv.endswith(".pdf") else ".pdf")
        for key in ("paper", "openreview"):
            value = self.links.get(key)
            if isinstance(value, str) and value.endswith(".pdf"):
                return value
            if key == "openreview" and isinstance(value, str) and "forum?id=" in value:
                return value.replace("forum?id=", "pdf?id=")
        return None

    @classmethod
    def from_yaml(cls, path: Path) -> "PaperRecord":
        data = yaml.safe_load(path.read_text()) or {}
        return cls(
            paper_id=path.stem,
            title=str(data.get("title", "")).strip(),
            authors=[str(x) for x in data.get("authors", [])],
            year=int(data.get("year") or 0),
            published_date=str(data.get("published_date", "")),
            venue=str(data.get("venue", "arXiv")),
            category=str(data.get("category", "")),
            mechanism_tags=list(data.get("mechanism_tags") or []),
            focus_tags=list(data.get("focus_tags") or []),
            domain_tags=list(data.get("domain_tags") or []),
            tags=list(data.get("tags") or []),
            description=str(data.get("desc", "")).strip(),
            links=dict(data.get("links") or {}),
            foundation=bool(data.get("foundation", False)),
            must_read=bool(data.get("must_read", False)),
            catalog_fit=str(data.get("catalog_fit", "strict")),
        )


def sync_catalog(
    paths: Paths, repo_url: str, commit: Optional[str] = None, dry_run: bool = False
) -> str:
    ensure_dirs(paths)
    if dry_run:
        cmd = ["git", "ls-remote", repo_url, "HEAD"]
        return subprocess.check_output(cmd, text=True).split()[0]
    if not (paths.catalog / ".git").exists():
        if paths.catalog.exists():
            shutil.rmtree(paths.catalog)
        subprocess.run(
            ["git", "clone", "--filter=blob:none", repo_url, str(paths.catalog)],
            check=True,
        )
    else:
        subprocess.run(["git", "fetch", "origin", "main"], cwd=paths.catalog, check=True)
    target = commit or "origin/main"
    subprocess.run(["git", "checkout", "--detach", target], cwd=paths.catalog, check=True)
    return subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=paths.catalog, text=True
    ).strip()


def load_records(paths: Paths, ids: Optional[Iterable[str]] = None) -> List[PaperRecord]:
    wanted = set(ids or [])
    records = []
    for path in sorted((paths.catalog / "papers").glob("*.yaml")):
        if path.name.startswith("_") or (wanted and path.stem not in wanted):
            continue
        records.append(PaperRecord.from_yaml(path))
    if wanted:
        missing = wanted - {r.paper_id for r in records}
        if missing:
            raise RuntimeError(f"Catalog is missing requested papers: {sorted(missing)}")
    return records


def record_to_dict(record: PaperRecord) -> Dict[str, object]:
    return {
        "paper_id": record.paper_id,
        "title": record.title,
        "authors": record.authors,
        "year": record.year,
        "published_date": record.published_date,
        "venue": record.venue,
        "category": record.category,
        "mechanism_tags": record.mechanism_tags,
        "focus_tags": record.focus_tags,
        "domain_tags": record.domain_tags,
        "tags": record.tags,
        "description": record.description,
        "links": record.links,
        "foundation": record.foundation,
        "must_read": record.must_read,
        "catalog_fit": record.catalog_fit,
    }


def write_catalog_manifest(paths: Paths, records: List[PaperRecord], commit: str) -> None:
    payload = {
        "source_commit": commit,
        "paper_count": len(records),
        "papers": {r.paper_id: record_to_dict(r) for r in records},
    }
    paths.manifest.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")


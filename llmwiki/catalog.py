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
    survey_sections: List[str] = field(default_factory=list)
    loop_topology: str = ""
    sharing: str = ""
    depth_control: str = ""
    claims: List[str] = field(default_factory=list)
    comparison: List[str] = field(default_factory=list)

    @property
    def pdf_url(self) -> Optional[str]:
        source_overrides = {
            # The catalog's alphaXiv slug resolves to a page whose primary
            # source metadata declares arXiv 2610.06833.
            "towards-looped-models-done-right-part-ii": "https://arxiv.org/pdf/2610.06833.pdf",
            # The catalog links to the ByteDance Seed landing page, which serves
            # this public PDF asset directly.
            "recycler-hidden-state-recycling": "https://lf3-static.bytednsdoc.com/obj/eden-cn/hyvsmeh7uhobf/recycler_arxiv%20(2).pdf",
        }
        if self.paper_id in source_overrides:
            return source_overrides[self.paper_id]
        arxiv = self.links.get("arxiv")
        if isinstance(arxiv, str) and arxiv:
            return arxiv.replace("/abs/", "/pdf/") + ("" if arxiv.endswith(".pdf") else ".pdf")
        for key in ("paper", "openreview"):
            value = self.links.get(key)
            if not isinstance(value, str):
                continue
            if value.endswith(".pdf") or "/pdf/" in value:
                return value
            if key == "openreview" and isinstance(value, str) and "forum?id=" in value:
                return value.replace("forum?id=", "pdf?id=")
            if "openaccess.thecvf.com/" in value and "/html/" in value:
                return value.replace("/html/", "/papers/").removesuffix(".html") + ".pdf"
            if "aclanthology.org/" in value:
                return value.rstrip("/") + ".pdf"
            if "isca-archive.org/" in value and value.endswith(".html"):
                return value.removesuffix(".html") + ".pdf"
        return None

    @classmethod
    def from_yaml(cls, path: Path) -> "PaperRecord":
        data = yaml.safe_load(path.read_text()) or {}
        survey_sections = [str(x) for x in data.get("survey_section") or []]
        primary_section = survey_sections[0] if survey_sections else ""

        # The upstream catalog replaced its legacy category/tag fields with a
        # closed survey taxonomy. Preserve the Vault's frontmatter contract
        # while retaining the richer upstream axes.
        if data.get("category"):
            category = str(data["category"])
        elif primary_section.startswith("applications/"):
            category = "applications"
        elif primary_section.startswith(
            ("foundations/", "capabilities/", "understanding/", "open-problems/")
        ):
            category = "analysis"
        else:
            category = "designs"

        loop_topology = str(data.get("loop_topology", ""))
        sharing = str(data.get("sharing", ""))
        depth_control = str(data.get("depth_control", ""))
        mechanism_tags = list(data.get("mechanism_tags") or [])
        if not mechanism_tags:
            mechanism_tags = [
                value
                for value in (loop_topology, sharing, depth_control)
                if value and value != "unspecified"
            ]
        focus_tags = list(data.get("focus_tags") or []) or survey_sections
        domain_tags = list(data.get("domain_tags") or [])
        if not domain_tags:
            domain_tags = [
                section.split("/", 1)[1]
                for section in survey_sections
                if section.startswith("applications/")
            ]
        return cls(
            paper_id=path.stem,
            title=str(data.get("title", "")).strip(),
            authors=[str(x) for x in data.get("authors", [])],
            year=int(data.get("year") or 0),
            published_date=str(data.get("published_date", "")),
            venue=str(data.get("venue", "arXiv")),
            category=category,
            mechanism_tags=mechanism_tags,
            focus_tags=focus_tags,
            domain_tags=domain_tags,
            tags=list(data.get("tags") or []),
            description=str(data.get("desc", "")).strip(),
            links=dict(data.get("links") or {}),
            foundation=bool(data.get("foundation", data.get("survey_core", False))),
            must_read=bool(data.get("must_read", False)),
            catalog_fit=str(data.get("catalog_fit", "strict")),
            survey_sections=survey_sections,
            loop_topology=loop_topology,
            sharing=sharing,
            depth_control=depth_control,
            claims=[str(x) for x in data.get("claims") or []],
            comparison=[str(x) for x in data.get("comparison") or []],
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
        "survey_sections": record.survey_sections,
        "loop_topology": record.loop_topology,
        "sharing": record.sharing,
        "depth_control": record.depth_control,
        "claims": record.claims,
        "comparison": record.comparison,
    }


def catalog_change_plan(paths: Paths, current: str, remote: str) -> Dict[str, object]:
    """Return an auditable catalog delta without changing checkout state."""
    if current == remote:
        return {
            "current": current,
            "remote": remote,
            "changed": False,
            "added": [],
            "updated": [],
            "removed": [],
            "expected_api_work": {"mineru_jobs": 0, "deepseek_card_calls": 0},
        }
    output = subprocess.check_output(
        ["git", "diff", "--name-status", current, remote, "--", "papers/*.yaml"],
        cwd=paths.catalog,
        text=True,
    )
    changes: Dict[str, List[Dict[str, str]]] = {
        "added": [],
        "updated": [],
        "removed": [],
    }
    status_map = {"A": "added", "M": "updated", "D": "removed"}
    for line in output.splitlines():
        if not line.strip():
            continue
        status, path = line.split("\t", 1)
        bucket = status_map.get(status[0])
        if not bucket or Path(path).name.startswith("_"):
            continue
        paper_id = Path(path).stem
        revision = current if bucket == "removed" else remote
        raw = subprocess.check_output(
            ["git", "show", f"{revision}:{path}"], cwd=paths.catalog, text=True
        )
        data = yaml.safe_load(raw) or {}
        changes[bucket].append(
            {"paper_id": paper_id, "title": str(data.get("title", "")).strip()}
        )
    for values in changes.values():
        values.sort(key=lambda item: item["paper_id"])
    return {
        "current": current,
        "remote": remote,
        "changed": True,
        **changes,
        "expected_api_work": {
            "mineru_jobs": len(changes["added"]),
            "deepseek_card_calls": len(changes["added"]) * 2,
        },
    }


def write_catalog_manifest(paths: Paths, records: List[PaperRecord], commit: str) -> None:
    payload = {
        "source_commit": commit,
        "paper_count": len(records),
        "papers": {r.paper_id: record_to_dict(r) for r in records},
    }
    paths.manifest.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")

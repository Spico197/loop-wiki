from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence

from .catalog import PaperRecord
from .cards import verify_evidence
from .config import Paths


REQUIRED_HEADINGS = [
    "## 作者与单位",
    "## 研究问题",
    "## 前人工作及其不足",
    "## 本文方法",
    "## 相较前人的优势",
    "## 关键实验与结果",
    "## 局限性",
    "## 相关论文",
    "## 可以继续思考",
    "## 原始资料",
]


def _is_escaped(text: str, index: int) -> bool:
    backslashes = 0
    index -= 1
    while index >= 0 and text[index] == "\\":
        backslashes += 1
        index -= 1
    return backslashes % 2 == 1


def _unescaped_count(text: str, character: str) -> int:
    return sum(
        1
        for index, value in enumerate(text)
        if value == character and not _is_escaped(text, index)
    )


def markdown_render_issues(text: str) -> List[str]:
    """Find Markdown constructs known to corrupt Obsidian note rendering."""
    issues: List[str] = []
    controls = sorted(
        {f"U+{ord(char):04X}" for char in text if ord(char) < 32 and char not in "\n\r\t"}
    )
    if controls:
        issues.append(f"ASCII control characters present: {', '.join(controls)}")

    table_width: Optional[int] = None
    for line_number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            width = _unescaped_count(stripped, "|")
            if table_width is None:
                table_width = width
            elif width != table_width:
                issues.append(
                    f"table column mismatch on line {line_number}: expected {table_width} delimiters, found {width}"
                )
            if re.search(r"\[\[[^\]\n]*?(?<!\\)\|[^\]\n]*\]\]", stripped):
                issues.append(f"table-unsafe wikilink alias on line {line_number}")
        else:
            table_width = None

    dollars = _unescaped_count(text, "$")
    if dollars:
        issues.append(
            f"unescaped dollar math delimiters present ({dollars}); extracted formulas must render literally"
        )
    return issues


def lint_wiki(paths: Paths, records: Sequence[PaperRecord]) -> List[str]:
    issues: List[str] = []
    record_map = {r.paper_id: r for r in records}
    for paper_id, record in record_map.items():
        note = paths.papers / f"{paper_id}.md"
        if not note.exists():
            issues.append(f"{paper_id}: missing paper note")
            continue
        text = note.read_text()
        lower = text.lower()
        for issue in markdown_render_issues(text):
            issues.append(f"{paper_id}: {issue}")
        if re.search(r"^doi\s*:", lower, re.M) or "doi.org/" in lower:
            issues.append(f"{paper_id}: DOI is visible")
        for heading in REQUIRED_HEADINGS:
            if heading not in text:
                issues.append(f"{paper_id}: missing heading {heading}")
        for author in record.authors:
            if author not in text:
                issues.append(f"{paper_id}: missing author {author}")
        if "[[Topics/" not in text and "[[Concepts/" not in text:
            issues.append(f"{paper_id}: orphaned from topic/concept graph")
        if f"[[Sources/PDF/{paper_id}.pdf" not in text:
            issues.append(f"{paper_id}: missing local PDF link")
        if not (paths.pdfs / f"{paper_id}.pdf").exists():
            issues.append(f"{paper_id}: local PDF file is missing")
        if not (paths.normalized / f"{paper_id}.json").exists():
            issues.append(f"{paper_id}: normalized document is missing")
        card_path = paths.system / "cards" / f"{paper_id}.json"
        if not card_path.exists():
            issues.append(f"{paper_id}: card data is missing")
        else:
            card = json.loads(card_path.read_text())
            for audit_issue in card.get("audit_issues", []):
                issues.append(f"{paper_id}: card audit issue: {audit_issue}")
    if paths.relations.exists():
        seen = set()
        for line_number, line in enumerate(paths.relations.read_text().splitlines(), start=1):
            if not line.strip():
                continue
            relation = json.loads(line)
            edge_id = relation.get("edge_id")
            if edge_id in seen:
                issues.append(f"relations:{line_number}: duplicate edge {edge_id}")
            seen.add(edge_id)
            if relation.get("status") == "accepted":
                for role, side in (("source", "source_evidence"), ("target", "target_evidence")):
                    evidence = relation.get(side) or {}
                    if not evidence.get("page") or not evidence.get("quote"):
                        issues.append(f"{edge_id}: accepted relation lacks {side}")
                        continue
                    document_path = paths.normalized / f"{relation.get(role)}.json"
                    if not document_path.exists():
                        issues.append(f"{edge_id}: missing normalized document for {role}")
                    else:
                        document = json.loads(document_path.read_text())
                        if verify_evidence({"evidence": evidence}, document):
                            issues.append(f"{edge_id}: {side} is not verified on its PDF page")
                for paper_id in (relation.get("source"), relation.get("target")):
                    note = paths.papers / f"{paper_id}.md"
                    if note.exists() and edge_id.split(":")[-1] not in note.read_text() and edge_id.split(":")[0] not in note.read_text():
                        issues.append(f"{edge_id}: relation is not visible in {paper_id}")
    # Scan only files that can enter Git. Traversing parser caches, Python
    # environments, and Quartz dependencies is both unbounded and unrelated to
    # this gate; the sanitized publication tree is checked separately.
    candidates = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=paths.root,
        check=True,
        capture_output=True,
    ).stdout.decode().split("\0")
    for relative in candidates:
        if not relative:
            continue
        path = paths.root / relative
        if not path.is_file() or ".git" in path.parts or path.name == ".env":
            continue
        if path.suffix.lower() in {".pdf", ".npy", ".sqlite", ".db", ".zip"}:
            continue
        try:
            text = path.read_text(errors="ignore")
        except OSError:
            continue
        if re.search(r"(?i)(MINERU|JINA|DEEPSEEK)_API_KEY\s*=\s*\S+", text):
            issues.append(f"secret-like assignment found in {path.relative_to(paths.root)}")
    return sorted(set(issues))

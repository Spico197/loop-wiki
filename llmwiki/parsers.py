from __future__ import annotations

import json
import re
import shutil
import time
import zipfile
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict, List, Optional

import fitz
import requests

from .catalog import PaperRecord
from .config import Paths
from .download import sha256_file


CanonicalDocument = Dict[str, Any]


class PaperParser(ABC):
    name = "base"

    @abstractmethod
    def parse(self, record: PaperRecord, pdf_path: Path, paths: Paths) -> CanonicalDocument:
        raise NotImplementedError


def _canonical(
    record: PaperRecord,
    pdf_path: Path,
    parser_name: str,
    pages: List[Dict[str, Any]],
    markdown: str,
    raw_dir: Optional[Path] = None,
) -> CanonicalDocument:
    return {
        "schema_version": 2,
        "document_id": record.paper_id,
        "metadata": {
            "title": record.title,
            "authors": record.authors,
            "year": record.year,
            "published_date": record.published_date,
            "venue": record.venue,
            "source_url": record.pdf_url,
            "pdf_sha256": sha256_file(pdf_path),
        },
        "pages": pages,
        "markdown": markdown,
        "parser": {
            "name": parser_name,
            "raw_output": str(raw_dir) if raw_dir else None,
        },
    }


class PyMuPDFParser(PaperParser):
    name = "pymupdf"

    def parse(self, record: PaperRecord, pdf_path: Path, paths: Paths) -> CanonicalDocument:
        document = fitz.open(pdf_path)
        pages: List[Dict[str, Any]] = []
        markdown_parts: List[str] = []
        for index, page in enumerate(document):
            blocks = []
            for block in page.get_text("blocks", sort=True):
                text = re.sub(r"[ \t]+", " ", block[4]).strip()
                if not text:
                    continue
                blocks.append(
                    {
                        "type": "text",
                        "text": text,
                        "page": index + 1,
                        "bbox": [round(float(v), 2) for v in block[:4]],
                    }
                )
            page_text = "\n\n".join(block["text"] for block in blocks)
            pages.append({"page": index + 1, "blocks": blocks, "text": page_text})
            markdown_parts.append(f"\n\n<!-- page:{index + 1} -->\n\n{page_text}")
        document.close()
        return _canonical(
            record, pdf_path, self.name, pages, "".join(markdown_parts).strip()
        )


class MinerUParser(PaperParser):
    name = "mineru"

    def __init__(self, api_key: str, base_url: str = "https://mineru.net/api/v4"):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")

    @property
    def headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def parse(self, record: PaperRecord, pdf_path: Path, paths: Paths) -> CanonicalDocument:
        output_dir = paths.parser_output / record.paper_id / "mineru"
        result_json = output_dir / "task-result.json"
        if not result_json.exists():
            if not record.pdf_url:
                raise RuntimeError("MinerU URL parsing requires a public PDF URL")
            response = self._request(
                "post",
                f"{self.base_url}/extract/task",
                headers=self.headers,
                json={
                    "url": record.pdf_url,
                    "model_version": "vlm",
                    "enable_formula": True,
                    "enable_table": True,
                    "language": "en",
                    "data_id": record.paper_id,
                },
                timeout=90,
            )
            submitted = response.json()
            if submitted.get("code") != 0:
                raise RuntimeError(f"MinerU submit failed: {submitted.get('msg')}")
            task_id = submitted["data"]["task_id"]
            result = self._poll(task_id)
            output_dir.mkdir(parents=True, exist_ok=True)
            result_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
            self._download_and_extract(result["data"]["full_zip_url"], output_dir)
        result = json.loads(result_json.read_text())
        return self._normalize(record, pdf_path, output_dir)

    def _request(self, method: str, url: str, attempts: int = 4, **kwargs):
        last_error: Optional[Exception] = None
        for attempt in range(attempts):
            try:
                response = requests.request(method, url, **kwargs)
                response.raise_for_status()
                return response
            except requests.RequestException as exc:
                last_error = exc
                if attempt + 1 < attempts:
                    time.sleep(min(2**attempt, 12))
        raise RuntimeError(f"MinerU request failed after {attempts} attempts: {url}") from last_error

    def _poll(self, task_id: str, timeout_seconds: int = 1800) -> Dict[str, Any]:
        deadline = time.time() + timeout_seconds
        while time.time() < deadline:
            response = self._request(
                "get",
                f"{self.base_url}/extract/task/{task_id}", headers=self.headers, timeout=60
            )
            result = response.json()
            data = result.get("data") or {}
            state = data.get("state")
            if state == "done":
                return result
            if state == "failed":
                raise RuntimeError(f"MinerU task failed: {data.get('err_msg', 'unknown')}")
            time.sleep(8)
        raise TimeoutError(f"MinerU task timed out: {task_id}")

    def _download_and_extract(self, url: str, output_dir: Path) -> None:
        archive = output_dir / "result.zip"
        with self._request("get", url, stream=True, timeout=180) as response:
            with archive.open("wb") as handle:
                for chunk in response.iter_content(1024 * 1024):
                    if chunk:
                        handle.write(chunk)
        with zipfile.ZipFile(archive) as zf:
            zf.extractall(output_dir / "extracted")

    def _normalize(
        self, record: PaperRecord, pdf_path: Path, output_dir: Path
    ) -> CanonicalDocument:
        extracted = output_dir / "extracted"
        markdown_files = sorted(extracted.rglob("full.md")) or sorted(extracted.rglob("*.md"))
        markdown = markdown_files[0].read_text(errors="replace") if markdown_files else ""
        content_files = sorted(extracted.rglob("*content_list.json"))
        pages_by_number: Dict[int, Dict[str, Any]] = {}
        if content_files:
            entries = json.loads(content_files[0].read_text(errors="replace"))
            for entry in entries:
                page_number = int(entry.get("page_idx", 0)) + 1
                page = pages_by_number.setdefault(
                    page_number, {"page": page_number, "blocks": [], "text": ""}
                )
                block_type = str(entry.get("type", "text"))
                text = str(
                    entry.get("text")
                    or entry.get("table_body")
                    or entry.get("img_caption")
                    or entry.get("equation")
                    or ""
                ).strip()
                if not text:
                    continue
                block = {
                    "type": block_type,
                    "text": text,
                    "page": page_number,
                    "bbox": entry.get("bbox"),
                }
                page["blocks"].append(block)
            for page in pages_by_number.values():
                page["text"] = "\n\n".join(x["text"] for x in page["blocks"])
        pages = [pages_by_number[k] for k in sorted(pages_by_number)]
        if not pages:
            fallback = PyMuPDFParser().parse(record, pdf_path, Paths())
            pages = fallback["pages"]
        else:
            # MinerU can merge a text block that crosses a physical page boundary
            # and assign the whole block to its first page.  Keep its rich blocks,
            # but add a text layer extracted independently from each real PDF page
            # for trustworthy evidence-page localization.
            native = PyMuPDFParser().parse(record, pdf_path, Paths())
            native_by_page = {int(x["page"]): x for x in native["pages"]}
            mineru_by_page = {int(x["page"]): x for x in pages}
            merged: List[Dict[str, Any]] = []
            for page_number in sorted(set(native_by_page) | set(mineru_by_page)):
                page = mineru_by_page.get(page_number)
                if page is None:
                    page = {
                        "page": page_number,
                        "blocks": native_by_page[page_number].get("blocks", []),
                        "text": native_by_page[page_number].get("text", ""),
                    }
                page["native_text"] = native_by_page.get(page_number, {}).get("text", "")
                merged.append(page)
            pages = merged
        return _canonical(record, pdf_path, self.name, pages, markdown, output_dir)


def parse_with_fallback(
    record: PaperRecord,
    pdf_path: Path,
    paths: Paths,
    mineru_api_key: Optional[str],
) -> CanonicalDocument:
    target = paths.normalized / f"{record.paper_id}.json"
    if target.exists():
        cached = json.loads(target.read_text())
        if (
            int(cached.get("schema_version", 0)) >= 2
            and cached.get("metadata", {}).get("pdf_sha256") == sha256_file(pdf_path)
        ):
            return cached
    errors: List[str] = []
    if mineru_api_key:
        try:
            canonical = MinerUParser(mineru_api_key).parse(record, pdf_path, paths)
        except Exception as exc:
            errors.append(f"mineru: {type(exc).__name__}: {exc}")
            canonical = PyMuPDFParser().parse(record, pdf_path, paths)
    else:
        canonical = PyMuPDFParser().parse(record, pdf_path, paths)
    canonical["parser"]["fallback_errors"] = errors
    target.write_text(json.dumps(canonical, ensure_ascii=False, indent=2) + "\n")
    return canonical

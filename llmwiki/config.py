from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

import yaml
from dotenv import load_dotenv


ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Paths:
    root: Path = ROOT

    @property
    def system(self) -> Path:
        return self.root / ".llm-wiki"

    @property
    def catalog(self) -> Path:
        return self.system / "catalog"

    @property
    def papers(self) -> Path:
        return self.root / "Papers"

    @property
    def pdfs(self) -> Path:
        return self.root / "Sources" / "PDF"

    @property
    def normalized(self) -> Path:
        return self.system / "normalized"

    @property
    def parser_output(self) -> Path:
        return self.system / "parser-output"

    @property
    def cache(self) -> Path:
        return self.system / "cache"

    @property
    def manifest(self) -> Path:
        return self.system / "manifest.json"

    @property
    def relations(self) -> Path:
        return self.system / "relations.jsonl"

    @property
    def index_db(self) -> Path:
        return self.system / "index.sqlite"

    @property
    def vectors(self) -> Path:
        return self.system / "vectors.npy"


def ensure_dirs(paths: Paths) -> None:
    for path in (
        paths.system,
        paths.papers,
        paths.pdfs,
        paths.normalized,
        paths.parser_output,
        paths.cache,
        paths.root / "External Papers",
        paths.root / "Notes",
    ):
        path.mkdir(parents=True, exist_ok=True)


def load_config(paths: Paths | None = None) -> Dict[str, Any]:
    paths = paths or Paths()
    load_dotenv(paths.root / ".env", override=False)
    data = yaml.safe_load((paths.root / "config" / "wiki.yaml").read_text())
    data["deepseek"]["card_model"] = os.getenv(
        "DEEPSEEK_CARD_MODEL", data["deepseek"]["card_model"]
    )
    data["deepseek"]["reasoning_model"] = os.getenv(
        "DEEPSEEK_REASONING_MODEL", data["deepseek"]["reasoning_model"]
    )
    data["deepseek"]["relation_model"] = os.getenv(
        "DEEPSEEK_RELATION_MODEL", data["deepseek"].get("relation_model", data["deepseek"]["card_model"])
    )
    data["jina"]["embedding_model"] = os.getenv(
        "JINA_EMBEDDING_MODEL", data["jina"]["embedding_model"]
    )
    data["jina"]["reranker_model"] = os.getenv(
        "JINA_RERANKER_MODEL", data["jina"]["reranker_model"]
    )
    return data


def require_secret(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required secret: {name}")
    return value

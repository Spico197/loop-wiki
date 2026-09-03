from __future__ import annotations

import json
import re
import sqlite3
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np
import yaml

from .api import JinaClient
from .config import Paths


@dataclass
class Chunk:
    chunk_id: str
    paper_id: str
    source_type: str
    title: str
    section: str
    page: int
    text: str


def _split_text(text: str, target: int = 1400) -> List[str]:
    paragraphs = [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
    chunks: List[str] = []
    current = ""
    for paragraph in paragraphs:
        if current and len(current) + len(paragraph) + 2 > target:
            chunks.append(current)
            current = paragraph
        else:
            current = (current + "\n\n" + paragraph).strip()
    if current:
        chunks.append(current)
    return chunks


def collect_chunks(paths: Paths) -> List[Chunk]:
    chunks: List[Chunk] = []
    for card_path in sorted((paths.system / "cards").glob("*.json")):
        paper_id = card_path.stem
        card = json.loads(card_path.read_text())
        title = ""
        frontmatter: Dict[str, Any] = {}
        note_path = paths.papers / f"{paper_id}.md"
        if note_path.exists():
            note_text = note_path.read_text()
            match = re.search(r"^title:\s*['\"]?(.*?)['\"]?\s*$", note_text, re.M)
            title = match.group(1) if match else paper_id
            frontmatter_match = re.match(r"^---\n(.*?)\n---\n", note_text, re.S)
            if frontmatter_match:
                frontmatter = yaml.safe_load(frontmatter_match.group(1)) or {}

        metadata = "\n".join(
            [
                f"标题: {title}",
                f"别名: {', '.join(str(x) for x in frontmatter.get('aliases', []))}",
                f"作者: {', '.join(str(x) for x in frontmatter.get('authors', []))}",
                f"年份: {frontmatter.get('year', '')}",
                "标签: "
                + ", ".join(
                    str(x)
                    for key in ("mechanism_tags", "focus_tags", "domain_tags", "model_tags")
                    for x in frontmatter.get(key, [])
                ),
            ]
        )
        chunks.append(
            Chunk(f"{paper_id}:paper", paper_id, "paper", title, "metadata", 0, metadata)
        )

        summary = str(card.get("one_sentence", "")).strip()
        if summary:
            chunks.append(
                Chunk(f"{paper_id}:card:summary", paper_id, "card", title, "summary", 0, summary)
            )
        problem = card.get("research_problem") or {}
        problem_text = str(problem.get("text", "")).strip()
        if problem_text:
            evidence = problem.get("evidence") or {}
            chunks.append(
                Chunk(
                    f"{paper_id}:question:problem",
                    paper_id,
                    "question",
                    title,
                    "research_problem",
                    int(evidence.get("page", 0) or 0),
                    problem_text,
                )
            )
        for index, question in enumerate(card.get("research_questions", [])):
            if str(question).strip():
                chunks.append(
                    Chunk(
                        f"{paper_id}:question:{index}", paper_id, "question", title,
                        "research_question", 0, str(question).strip()
                    )
                )

        claim_fields = {
            "related_work": lambda x: f"{x.get('work','')}: {x.get('approach','')} 不足: {x.get('limitation','')}",
            "method": lambda x: str(x.get("point", "")),
            "advantages": lambda x: str(x.get("point", "")),
            "experiments": lambda x: f"{x.get('setting','')}: {x.get('result','')}",
            "author_limitations": lambda x: str(x.get("point", "")),
        }
        for section, formatter in claim_fields.items():
            for index, item in enumerate(card.get(section, [])):
                text = formatter(item).strip()
                if not text:
                    continue
                evidence = item.get("evidence") or {}
                chunks.append(
                    Chunk(
                        f"{paper_id}:claim:{section}:{index}", paper_id, "claim", title,
                        section, int(evidence.get("page", 0) or 0), text
                    )
                )
        for index, limitation in enumerate(card.get("wiki_limitations", [])):
            if str(limitation).strip():
                chunks.append(
                    Chunk(
                        f"{paper_id}:claim:wiki_limitations:{index}", paper_id, "claim",
                        title, "wiki_limitations", 0, str(limitation).strip()
                    )
                )
        normalized = paths.normalized / f"{paper_id}.json"
        if not normalized.exists():
            continue
        document = json.loads(normalized.read_text())
        for page in document.get("pages", []):
            page_number = int(page.get("page", 0))
            for index, text in enumerate(_split_text(str(page.get("text", "")))):
                prefix = f"Paper: {title}\nPage: {page_number}\n"
                chunks.append(
                    Chunk(
                        f"{paper_id}:page:{page_number}:{index}",
                        paper_id,
                        "source",
                        title,
                        "source",
                        page_number,
                        prefix + text,
                    )
                )
    return chunks


def _connect(path: Path) -> sqlite3.Connection:
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def build_index(
    paths: Paths,
    jina: JinaClient,
    embedding_model: str,
    dimensions: int,
    batch_size: int = 32,
) -> int:
    chunks = collect_chunks(paths)
    reused: Dict[Tuple[str, str], List[float]] = {}
    meta_path = paths.system / "vector-meta.json"
    if paths.index_db.exists() and paths.vectors.exists() and meta_path.exists():
        old_meta = json.loads(meta_path.read_text())
        if (
            old_meta.get("model") == embedding_model
            and int(old_meta.get("dimensions", 0)) == dimensions
        ):
            old_connection = _connect(paths.index_db)
            old_rows = old_connection.execute(
                "SELECT row_id, chunk_id, text FROM chunks ORDER BY row_id"
            ).fetchall()
            old_matrix = np.load(paths.vectors)
            if old_matrix.shape == (len(old_rows), dimensions):
                for row in old_rows:
                    reused[(str(row["chunk_id"]), str(row["text"]))] = old_matrix[
                        int(row["row_id"]) - 1
                    ].tolist()
            old_connection.close()
    temp_db = paths.index_db.with_suffix(".tmp.sqlite")
    temp_vectors = paths.vectors.with_suffix(".tmp.npy")
    temp_db.unlink(missing_ok=True)
    temp_vectors.unlink(missing_ok=True)
    connection = _connect(temp_db)
    connection.executescript(
        """
        CREATE TABLE chunks (
          row_id INTEGER PRIMARY KEY,
          chunk_id TEXT UNIQUE NOT NULL,
          paper_id TEXT NOT NULL,
          source_type TEXT NOT NULL,
          title TEXT NOT NULL,
          section TEXT NOT NULL,
          page INTEGER NOT NULL,
          text TEXT NOT NULL
        );
        CREATE VIRTUAL TABLE chunks_fts USING fts5(
          title, section, text, content='chunks', content_rowid='row_id', tokenize='trigram'
        );
        """
    )
    vectors: List[Optional[List[float]]] = [None] * len(chunks)
    missing: List[int] = []
    for index, chunk in enumerate(chunks):
        cached = reused.get((chunk.chunk_id, chunk.text))
        if cached is not None:
            vectors[index] = cached
        else:
            missing.append(index)
    batches = [
        missing[offset : offset + batch_size]
        for offset in range(0, len(missing), batch_size)
    ]

    def embed_batch(indexes: List[int]) -> Tuple[List[int], List[List[float]]]:
        return indexes, jina.embed(
            [chunks[index].text for index in indexes],
            embedding_model,
            dimensions,
            "retrieval.passage",
        )

    # Jina calls dominate full-corpus rebuild time.  Keep concurrency bounded so
    # retries and rate limits remain predictable while preserving deterministic
    # row order in the final matrix.
    with ThreadPoolExecutor(max_workers=min(2, max(1, len(batches)))) as executor:
        futures = [executor.submit(embed_batch, indexes) for indexes in batches]
        for future in as_completed(futures):
            indexes, embedded = future.result()
            if len(embedded) != len(indexes):
                raise RuntimeError("Embedding response count does not match request count")
            for index, vector in zip(indexes, embedded):
                vectors[index] = vector
    complete_vectors = [x for x in vectors if x is not None]
    if len(complete_vectors) != len(chunks):
        raise RuntimeError("Embedding response count does not match chunk count")
    for index, vector in enumerate(complete_vectors):
        if len(vector) != dimensions:
            raise RuntimeError(
                f"Embedding dimension mismatch at row {index}: "
                f"expected {dimensions}, got {len(vector)}"
            )
    with connection:
        for row_id, chunk in enumerate(chunks, start=1):
            connection.execute(
                "INSERT INTO chunks VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    row_id,
                    chunk.chunk_id,
                    chunk.paper_id,
                    chunk.source_type,
                    chunk.title,
                    chunk.section,
                    chunk.page,
                    chunk.text,
                ),
            )
        connection.execute(
            "INSERT INTO chunks_fts(rowid, title, section, text) SELECT row_id, title, section, text FROM chunks"
        )
    connection.close()
    matrix = np.asarray(complete_vectors, dtype=np.float32)
    if matrix.shape != (len(chunks), dimensions) or not np.isfinite(matrix).all():
        raise RuntimeError("Embedding matrix is invalid or contains non-finite values")
    np.save(temp_vectors, matrix)
    temp_db.replace(paths.index_db)
    temp_vectors.replace(paths.vectors)
    (paths.system / "vector-meta.json").write_text(
        json.dumps(
            {"model": embedding_model, "dimensions": dimensions, "rows": len(chunks)},
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    )
    return len(chunks)


def _fts_query(query: str) -> str:
    terms = re.findall(r"[\w\u4e00-\u9fff-]+", query)
    return " OR ".join(f'"{term}"' for term in terms[:20] if len(term) >= 2)


def _explicit_paper_ids(query: str, rows: Sequence[sqlite3.Row]) -> List[str]:
    """Resolve paper titles/aliases explicitly mentioned in a query."""
    query_lower = query.lower()
    matches: Dict[str, int] = {}

    def mention_position(name: str) -> int:
        # Prevent a generic alias such as "Loop" from matching inside the
        # explicitly named model "LoopMoE".  Chinese text can still touch the
        # Latin model name directly because the boundary excludes only ASCII
        # letters and digits.
        pattern = rf"(?<![a-z0-9]){re.escape(name)}(?![a-z0-9])"
        match = re.search(pattern, query_lower)
        return match.start() if match else -1

    for row in rows:
        if row["source_type"] != "paper":
            continue
        names: List[str] = [str(row["title"])]
        for line in str(row["text"]).splitlines():
            if line.startswith("别名:"):
                names.extend(x.strip() for x in line.split(":", 1)[1].split(","))
        lookup_names = []
        for name in names:
            normalized_name = name.strip().lower()
            if len(normalized_name) < 3:
                continue
            lookup_names.append(normalized_name)
            if normalized_name.endswith("s") and len(normalized_name) > 4:
                lookup_names.append(normalized_name[:-1])
        positions = [mention_position(name) for name in lookup_names]
        positions = [x for x in positions if x >= 0]
        if positions:
            paper_id = str(row["paper_id"])
            matches[paper_id] = min(min(positions), matches.get(paper_id, len(query_lower)))
    return [paper_id for paper_id, _ in sorted(matches.items(), key=lambda x: (x[1], x[0]))]


def query_index(
    paths: Paths,
    jina: JinaClient,
    query: str,
    embedding_model: str,
    dimensions: int,
    reranker_model: str,
    evidence_limit: int = 8,
) -> List[Dict[str, Any]]:
    if not paths.index_db.exists() or not paths.vectors.exists():
        raise RuntimeError("Search index is missing. Run `llmwiki index` first.")
    meta_path = paths.system / "vector-meta.json"
    if not meta_path.exists():
        raise RuntimeError("Vector metadata is missing. Run `llmwiki index` to rebuild.")
    meta = json.loads(meta_path.read_text())
    if meta.get("model") != embedding_model or int(meta.get("dimensions", 0)) != dimensions:
        raise RuntimeError(
            "Vector index model or dimensions changed. Run `llmwiki index` to rebuild."
        )
    connection = _connect(paths.index_db)
    rows = connection.execute("SELECT * FROM chunks ORDER BY row_id").fetchall()
    explicit_papers = _explicit_paper_ids(query, rows)
    bm25_rows: List[sqlite3.Row] = []
    fts = _fts_query(query)
    if fts:
        try:
            bm25_rows = connection.execute(
                """SELECT c.*, bm25(chunks_fts) AS score
                   FROM chunks_fts JOIN chunks c ON c.row_id = chunks_fts.rowid
                   WHERE chunks_fts MATCH ? ORDER BY score LIMIT 30""",
                (fts,),
            ).fetchall()
        except sqlite3.OperationalError:
            bm25_rows = []
    # float32 matmul can emit spurious overflow warnings with some Accelerate
    # builds on macOS even for normalized vectors.  float64 is cheap at this wiki
    # scale and gives deterministic cosine ordering.
    matrix = np.asarray(np.load(paths.vectors), dtype=np.float64)
    if matrix.shape != (len(rows), dimensions) or not np.isfinite(matrix).all():
        connection.close()
        raise RuntimeError("Vector index is incompatible or corrupt. Run `llmwiki index`.")
    query_vector = np.asarray(
        jina.embed([query], embedding_model, dimensions, "retrieval.query")[0],
        dtype=np.float64,
    )
    if query_vector.shape != (dimensions,) or not np.isfinite(query_vector).all():
        connection.close()
        raise RuntimeError("Query embedding has an invalid dimension or value")
    dense_scores = np.einsum("ij,j->i", matrix, query_vector, optimize=False)
    dense_order = np.argsort(-dense_scores)[:30]
    scores: Dict[int, float] = {}
    for rank, row in enumerate(bm25_rows, start=1):
        scores[int(row["row_id"])] = scores.get(int(row["row_id"]), 0.0) + 1.0 / (60 + rank)
    for rank, index in enumerate(dense_order, start=1):
        row_id = int(index) + 1
        scores[row_id] = scores.get(row_id, 0.0) + 1.0 / (60 + rank)
    candidate_ids = [x[0] for x in sorted(scores.items(), key=lambda x: x[1], reverse=True)[:30]]
    for row in rows:
        if row["paper_id"] in explicit_papers and row["source_type"] != "source":
            row_id = int(row["row_id"])
            if row_id not in candidate_ids:
                candidate_ids.append(row_id)
    candidates = [dict(rows[row_id - 1]) for row_id in candidate_ids]
    reranked = jina.rerank(
        query,
        [x["text"] for x in candidates],
        reranker_model,
        min(len(candidates), max(40, evidence_limit * 5)),
    )
    ranked: List[Dict[str, Any]] = []
    for item in reranked:
        candidate = dict(candidates[int(item["index"])])
        candidate["relevance_score"] = float(item.get("relevance_score", 0.0))
        ranked.append(candidate)

    # Comparisons must not lose an explicitly named paper merely because another
    # paper has many highly similar chunks.  Reserve one best result per named
    # paper, then fill the remainder with a two-chunk-per-paper diversity cap.
    final: List[Dict[str, Any]] = []
    used_rows = set()
    per_paper: Dict[str, int] = {}
    for paper_id in explicit_papers:
        match = next(
            (
                x
                for x in ranked
                if x["paper_id"] == paper_id
                and x.get("section") not in {"wiki_limitations", "metadata"}
            ),
            None,
        )
        if match is not None:
            final.append(match)
            used_rows.add(int(match["row_id"]))
            per_paper[paper_id] = 1
    for candidate in ranked:
        if len(final) >= evidence_limit:
            break
        row_id = int(candidate["row_id"])
        paper_id = str(candidate["paper_id"])
        if row_id in used_rows or per_paper.get(paper_id, 0) >= 2:
            continue
        final.append(candidate)
        used_rows.add(row_id)
        per_paper[paper_id] = per_paper.get(paper_id, 0) + 1
    connection.close()
    return final


def format_query_results(results: Sequence[Dict[str, Any]]) -> str:
    if not results:
        return "知识库中没有检索到足够证据。"
    lines = ["# 检索证据", ""]
    for index, item in enumerate(results, start=1):
        locator = f"p.{item['page']}" if item.get("page") else item.get("section", "卡片")
        lines += [
            f"## {index}. [[Papers/{item['paper_id']}|{item['title']}]] · {locator}",
            "",
            item["text"].strip(),
            "",
        ]
    return "\n".join(lines)

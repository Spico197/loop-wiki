from __future__ import annotations

import json
import re
import sqlite3
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, Iterable, List, Sequence, Tuple

import numpy as np

from .api import DeepSeekClient
from .cards import (
    _esc,
    _wiki_link,
    canonical_concept_name,
    repair_evidence_quotes,
    verify_evidence,
)
from .catalog import PaperRecord
from .config import Paths


RELATION_TYPES = {
    "extends",
    "predecessor_of",
    "addresses_same_problem",
    "uses_same_mechanism",
    "alternative_to",
    "supports",
    "contradicts",
    "shares_bottleneck",
    "applies_to",
    "transfers_idea_from",
    "compares_with",
}


def _card_summary(paths: Paths, paper_id: str) -> Dict[str, Any]:
    card = json.loads((paths.system / "cards" / f"{paper_id}.json").read_text())

    def evidence(value: Any) -> Dict[str, Any]:
        value = value if isinstance(value, dict) else {}
        return {
            "page": value.get("page"),
            "section": value.get("section"),
            "quote": str(value.get("quote", ""))[:360],
        }

    def items(key: str, text_keys: Sequence[str]) -> List[Dict[str, Any]]:
        compact = []
        for item in card.get(key, []):
            compact.append(
                {
                    **{name: item.get(name) for name in text_keys if item.get(name)},
                    "evidence": evidence(item.get("evidence")),
                }
            )
        return compact

    return {
        "paper_id": paper_id,
        "one_sentence": card.get("one_sentence"),
        "research_problem": {
            "text": (card.get("research_problem") or {}).get("text"),
            "evidence": evidence((card.get("research_problem") or {}).get("evidence")),
        },
        "related_work": items(
            "related_work", ("work", "approach", "limitation", "related_paper_id")
        ),
        "method": items("method", ("point",)),
        "advantages": items("advantages", ("point", "basis")),
        "limitations": items("author_limitations", ("point",)),
        "concepts": card.get("concepts"),
    }


def candidate_pairs(paths: Paths, records: Sequence[PaperRecord], limit_per_paper: int = 4) -> List[Tuple[str, str]]:
    available = [r for r in records if (paths.system / "cards" / f"{r.paper_id}.json").exists()]
    if len(available) < 2:
        return []
    record_by_id = {r.paper_id: r for r in available}
    pairs: Dict[Tuple[str, str], float] = {}
    card_vectors: Dict[str, np.ndarray] = {}
    if paths.index_db.exists() and paths.vectors.exists():
        connection = sqlite3.connect(paths.index_db)
        rows = connection.execute(
            "SELECT row_id, paper_id FROM chunks WHERE source_type='card' ORDER BY row_id"
        ).fetchall()
        matrix = np.load(paths.vectors)
        grouped: Dict[str, List[np.ndarray]] = defaultdict(list)
        for row_id, paper_id in rows:
            grouped[paper_id].append(matrix[int(row_id) - 1])
        for paper_id, vectors in grouped.items():
            vector = np.mean(vectors, axis=0)
            norm = np.linalg.norm(vector)
            card_vectors[paper_id] = vector / norm if norm else vector
        connection.close()
    for index, left in enumerate(available):
        scored = []
        left_tags = set(left.mechanism_tags + left.domain_tags + left.tags)
        for right in available[index + 1 :]:
            right_tags = set(right.mechanism_tags + right.domain_tags + right.tags)
            shared = len(left_tags & right_tags)
            semantic = 0.0
            if left.paper_id in card_vectors and right.paper_id in card_vectors:
                semantic = float(card_vectors[left.paper_id] @ card_vectors[right.paper_id])
            score = shared * 0.15 + semantic
            if shared or semantic >= 0.45:
                scored.append((score, right.paper_id))
        for score, right_id in sorted(scored, reverse=True)[:limit_per_paper]:
            key = tuple(sorted((left.paper_id, right_id)))
            pairs[key] = max(score, pairs.get(key, -1.0))
    return [key for key, _ in sorted(pairs.items(), key=lambda x: x[1], reverse=True)]


RELATION_SYSTEM = """你是保守的学术知识图谱审计员。仅根据给出的两篇论文卡片及其中逐页证据判断关系。
允许的关系类型只有：extends, predecessor_of, addresses_same_problem, uses_same_mechanism, alternative_to, supports, contradicts, shares_bottleneck, applies_to, transfers_idea_from, compares_with。
只有双方卡片都提供了支持该关系的原文 evidence 才可给出 confidence >= 0.82。
方向定义：source extends target；source predecessor_of target；source applies_to target；source transfers_idea_from target。
predecessor_of、extends、transfers_idea_from 必须有后作对前作的明确引用、沿用或对比证据，不能只根据发表时间推断。
uses_same_mechanism 必须共享有辨识度的具体机制；“都是循环/Transformer/潜在推理”这样的宽泛相似不够。
addresses_same_problem 必须有高度一致的研究问题；同属一个主题不够。
如果只是弱相关、证据间接或需要常识补足，confidence 必须低于 0.82 或不返回关系。
每个候选对最多返回一个最有信息量的主关系。输出合法 JSON。"""


def build_relations(
    paths: Paths,
    records: Sequence[PaperRecord],
    client: DeepSeekClient,
    model: str,
    threshold: float,
    audit_model: str = "",
    batch_size: int = 5,
) -> List[Dict[str, Any]]:
    pairs = candidate_pairs(paths, records)
    prompt_version = 3
    version_path = paths.system / "relation-version.json"
    previous_version = 0
    if version_path.exists():
        previous_version = int(json.loads(version_path.read_text()).get("prompt_version", 0))
    if previous_version != prompt_version and paths.relations.exists():
        archive_dir = paths.cache / "relation-runs"
        archive_dir.mkdir(parents=True, exist_ok=True)
        archive = archive_dir / f"v{previous_version or 'legacy'}.jsonl"
        if not archive.exists():
            archive.write_text(paths.relations.read_text())
        paths.relations.write_text("")
    existing: Dict[str, Dict[str, Any]] = {}
    if paths.relations.exists():
        for line in paths.relations.read_text().splitlines():
            if line.strip():
                item = json.loads(line)
                existing[item["edge_id"]] = item
    processed_path = paths.system / "relation-pairs.json"
    processed: Dict[str, Dict[str, Any]] = {}
    if processed_path.exists() and previous_version == prompt_version:
        processed = json.loads(processed_path.read_text())
    for edge in existing.values():
        pair = edge.get("pair") or sorted([edge.get("source"), edge.get("target")])
        pair_key = "--".join(pair)
        processed.setdefault(pair_key, {"prompt_version": prompt_version, "status": "processed"})
    pending_batches: List[List[Tuple[str, str]]] = []
    for offset in range(0, len(pairs), batch_size):
        batch = pairs[offset : offset + batch_size]
        unresolved = [
            pair
            for pair in batch
            if processed.get("--".join(pair), {}).get("prompt_version") != prompt_version
        ]
        if unresolved:
            pending_batches.append(unresolved)

    def classify_batch(
        unresolved: List[Tuple[str, str]],
    ) -> Tuple[List[Tuple[str, str]], Dict[str, Any]]:
        payload = [
            {"pair": list(pair), "source": _card_summary(paths, pair[0]), "target": _card_summary(paths, pair[1])}
            for pair in unresolved
        ]
        prompt = f"""判断以下候选论文对是否存在有用的学术关系。每对最多返回 1 条主关系；没有足够证据就返回 0 条。
返回 {{"relations": [{{"source":"id", "target":"id", "type":"允许类型", "confidence":0到1, "rationale":"中文解释", "source_evidence":{{"page":1,"section":"...","quote":"..."}}, "target_evidence":{{"page":1,"section":"...","quote":"..."}}}}]}}。
方向性关系必须正确设置 source/target；对称关系可以沿候选顺序。

候选：
{json.dumps(payload, ensure_ascii=False)}
"""
        response = client.chat_json(
            model,
            RELATION_SYSTEM,
            prompt,
            f"deepseek-relations/v{prompt_version}/{'--'.join(unresolved[0])}",
            temperature=0.0,
        )
        return unresolved, response

    # Card ingestion already uses bounded concurrency.  Apply the same policy to
    # relation batches while keeping all graph mutation and checkpoint writes in
    # the main thread.
    with ThreadPoolExecutor(max_workers=min(3, max(1, len(pending_batches)))) as executor:
        futures = {
            executor.submit(classify_batch, unresolved): unresolved
            for unresolved in pending_batches
        }
        for future in as_completed(futures):
            unresolved = futures[future]
            try:
                _, response = future.result()
            except Exception as exc:
                failure_path = paths.system / "relation-failures.jsonl"
                with failure_path.open("a") as handle:
                    handle.write(
                        json.dumps(
                            {"pairs": [list(x) for x in unresolved], "error": str(exc)[:1000]},
                            ensure_ascii=False,
                        )
                        + "\n"
                    )
                continue
            returned = response.get("relations", [])
            unresolved_sets = {frozenset(pair) for pair in unresolved}
            for item in returned:
                relation_type = item.get("type")
                source, target = str(item.get("source", "")), str(item.get("target", ""))
                if relation_type not in RELATION_TYPES or not source or not target or source == target:
                    continue
                if frozenset((source, target)) not in unresolved_sets:
                    continue
                source_evidence = item.get("source_evidence") or {}
                target_evidence = item.get("target_evidence") or {}
                source_doc_path = paths.normalized / f"{source}.json"
                target_doc_path = paths.normalized / f"{target}.json"
                evidence_ok = source_doc_path.exists() and target_doc_path.exists()
                if evidence_ok:
                    source_document = json.loads(source_doc_path.read_text())
                    target_document = json.loads(target_doc_path.read_text())
                    repair_evidence_quotes({"evidence": source_evidence}, source_document)
                    repair_evidence_quotes({"evidence": target_evidence}, target_document)
                    evidence_ok = not verify_evidence(
                        {"evidence": source_evidence}, source_document
                    ) and not verify_evidence({"evidence": target_evidence}, target_document)
                confidence = float(item.get("confidence", 0.0))
                evidence_ok = bool(
                    evidence_ok
                    and source_evidence.get("page")
                    and source_evidence.get("quote")
                    and target_evidence.get("page")
                    and target_evidence.get("quote")
                )
                status = "accepted" if confidence >= threshold and evidence_ok else "pending"
                edge_id = f"{source}:{relation_type}:{target}"
                existing[edge_id] = {
                    "edge_id": edge_id,
                    "pair": sorted([source, target]),
                    "source": source,
                    "target": target,
                    "type": relation_type,
                    "confidence": confidence,
                    "rationale": str(item.get("rationale", "")),
                    "source_evidence": source_evidence,
                    "target_evidence": target_evidence,
                    "status": status,
                }
            # Persist completed batches so a later API failure never discards
            # paid work. The final write below canonicalizes ordering.
            partial = sorted(existing.values(), key=lambda x: x["edge_id"])
            paths.relations.write_text(
                "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in partial)
            )
            for pair in unresolved:
                processed["--".join(pair)] = {
                    "prompt_version": prompt_version,
                    "status": "processed",
                }
            processed_path.write_text(
                json.dumps(processed, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
            )
            version_path.write_text(
                json.dumps({"prompt_version": prompt_version}, ensure_ascii=False, indent=2) + "\n"
            )
    relations = sorted(existing.values(), key=lambda x: x["edge_id"])
    if audit_model:
        relations = audit_relations(paths, client, audit_model, relations, threshold)
    paths.relations.write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in relations)
    )
    version_path.write_text(
        json.dumps({"prompt_version": prompt_version}, ensure_ascii=False, indent=2) + "\n"
    )
    render_relation_sections(paths, records, relations)
    render_pending(paths, records, relations)
    generate_topic_pages(paths, records)
    return relations


RELATION_AUDIT_SYSTEM = """你是论文关系图谱的最终语义审计员。输入已经通过逐字引语核验，但关系标签仍可能过度推断。
只判断给出的两端引语和解释是否足以推出指定关系，不使用模型记忆。
- predecessor_of / extends / transfers_idea_from 必须看到明确引用、沿用或直接对比；仅时间更早、主题相似不成立。
- uses_same_mechanism 必须是相同的具体机制；仅都使用循环、Transformer、门控或潜在状态不成立。
- addresses_same_problem 必须回答同一研究问题；研究同一模型但分别做可解释性、稳定性或应用不成立。
- supports / contradicts 必须针对可比命题与实验条件；不能把角度不同当矛盾。
只有关系被证据直接蕴含时 valid=true 且 confidence>=0.82。输出合法 JSON。"""


def audit_relations(
    paths: Paths,
    client: DeepSeekClient,
    model: str,
    relations: Sequence[Dict[str, Any]],
    threshold: float,
    batch_size: int = 5,
) -> List[Dict[str, Any]]:
    audited = [dict(x) for x in relations]
    candidates = [
        x
        for x in audited
        if x.get("status") == "accepted" and not x.get("semantic_audit")
    ]
    for item in candidates:
        rationale = str(item.get("rationale", ""))
        if item.get("type") in {"predecessor_of", "extends", "transfers_idea_from"} and re.search(
            r"未(?:直接|明确)?引用|没有(?:直接|明确)?引用|并未(?:直接|明确)?引用", rationale
        ):
            item["status"] = "pending"
            item["semantic_audit"] = {
                "valid": False,
                "confidence": 0.0,
                "reason": "方向性谱系关系缺少明确引用、沿用或直接对比证据。",
            }

    candidates = [
        x
        for x in audited
        if x.get("status") == "accepted" and not x.get("semantic_audit")
    ]
    def persist_audit_checkpoint() -> None:
        paths.relations.write_text(
            "".join(
                json.dumps(x, ensure_ascii=False) + "\n"
                for x in sorted(audited, key=lambda value: value["edge_id"])
            )
        )

    persist_audit_checkpoint()
    batches = [
        (offset, candidates[offset : offset + batch_size])
        for offset in range(0, len(candidates), batch_size)
    ]

    def audit_batch(
        offset: int, batch: List[Dict[str, Any]]
    ) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
        payload = []
        for item in batch:
            payload.append(
                {
                    "edge_id": item["edge_id"],
                    "type": item["type"],
                    "source": item["source"],
                    "target": item["target"],
                    "rationale": item.get("rationale"),
                    "source_evidence": {
                        **(item.get("source_evidence") or {}),
                        "quote": str((item.get("source_evidence") or {}).get("quote", ""))[:420],
                    },
                    "target_evidence": {
                        **(item.get("target_evidence") or {}),
                        "quote": str((item.get("target_evidence") or {}).get("quote", ""))[:420],
                    },
                }
            )
        prompt = f"""逐条审计关系。返回：
{{"decisions":[{{"edge_id":"...","valid":true或false,"confidence":0到1,"reason":"中文短句"}}]}}

关系：
{json.dumps(payload, ensure_ascii=False)}
"""
        response = client.chat_json(
            model,
            RELATION_AUDIT_SYSTEM,
            prompt,
            f"deepseek-relation-audit/v1/{offset}",
            temperature=0.0,
            max_tokens=16384,
        )
        return batch, response

    with ThreadPoolExecutor(max_workers=min(3, max(1, len(batches)))) as executor:
        futures = {
            executor.submit(audit_batch, offset, batch): batch
            for offset, batch in batches
        }
        for future in as_completed(futures):
            batch = futures[future]
            try:
                _, response = future.result()
            except Exception as exc:
                with (paths.system / "relation-failures.jsonl").open("a") as handle:
                    handle.write(
                        json.dumps(
                            {"audit_edges": [x["edge_id"] for x in batch], "error": str(exc)[:1000]},
                            ensure_ascii=False,
                        )
                        + "\n"
                    )
                # Leave these edges unaudited so an incremental rerun retries
                # them instead of turning a transient API failure into rejection.
                continue
            decisions = {
                str(x.get("edge_id")): x
                for x in response.get("decisions", [])
                if isinstance(x, dict)
            }
            for item in batch:
                decision = decisions.get(item["edge_id"])
                confidence = float((decision or {}).get("confidence", 0.0))
                valid = bool((decision or {}).get("valid")) and confidence >= threshold
                item["semantic_audit"] = {
                    "valid": valid,
                    "confidence": confidence,
                    "reason": str((decision or {}).get("reason", "语义审计未返回结论。")),
                }
                if not valid:
                    item["status"] = "pending"
            persist_audit_checkpoint()
    return audited


def _replace_marker(text: str, name: str, content: str) -> str:
    pattern = re.compile(
        rf"<!-- LLMWIKI:{re.escape(name)}:START -->.*?<!-- LLMWIKI:{re.escape(name)}:END -->",
        re.S,
    )
    replacement = f"<!-- LLMWIKI:{name}:START -->\n{content.rstrip()}\n<!-- LLMWIKI:{name}:END -->"
    if not pattern.search(text):
        return text.rstrip() + "\n\n" + replacement + "\n"
    return pattern.sub(lambda _match: replacement, text)


def render_relation_sections(paths: Paths, records: Sequence[PaperRecord], relations: Sequence[Dict[str, Any]]) -> None:
    titles = {r.paper_id: r.title for r in records}
    by_paper: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for relation in relations:
        if relation.get("status") != "accepted":
            continue
        by_paper[relation["source"]].append(relation)
        by_paper[relation["target"]].append(relation)
    def locator(paper_id: str, evidence: Dict[str, Any]) -> str:
        section = _esc(evidence.get("section", ""))
        quote = _esc(evidence.get("quote", ""))
        if len(quote) > 180:
            quote = quote[:177] + "..."
        page = evidence.get("page")
        link = (
            _wiki_link(f"Sources/PDF/{paper_id}.pdf#page={page}", f"p.{page}")
            if page
            else "页码未定"
        )
        return f"§{section}, {link} — “{quote}”" if section else f"{link} — “{quote}”"

    for record in records:
        paper_id = record.paper_id
        items = by_paper.get(paper_id, [])
        note = paths.papers / f"{paper_id}.md"
        if not note.exists():
            continue
        if not items:
            note.write_text(
                _replace_marker(note.read_text(), "RELATIONS", "暂无已接受的论文—论文关系。")
            )
            continue
        lines = [
            "| 论文 | 关系 | 说明 | 本端证据 | 对端证据 | 置信度 |",
            "|---|---|---|---|---|---:|",
        ]
        for item in sorted(items, key=lambda x: float(x["confidence"]), reverse=True):
            other = item["target"] if item["source"] == paper_id else item["source"]
            relation = item["type"] if item["source"] == paper_id else f"{item['type']}（反向）"
            local_evidence = item["source_evidence"] if item["source"] == paper_id else item["target_evidence"]
            other_evidence = item["target_evidence"] if item["source"] == paper_id else item["source_evidence"]
            lines.append(
                f"| {_wiki_link(f'Papers/{other}', titles.get(other, other))} | `{relation}` | "
                f"{_esc(item['rationale'])} | {locator(paper_id, local_evidence)} | "
                f"{locator(other, other_evidence)} | {float(item['confidence']):.2f} |"
            )
        note.write_text(_replace_marker(note.read_text(), "RELATIONS", "\n".join(lines)))


def render_pending(paths: Paths, records: Sequence[PaperRecord], relations: Sequence[Dict[str, Any]]) -> None:
    titles = {r.paper_id: r.title for r in records}
    pending = [x for x in relations if x.get("status") == "pending"]
    lines = []
    for item in sorted(pending, key=lambda x: float(x.get("confidence", 0)), reverse=True):
        lines += [
            f"## {item['source']} → {item['target']} · `{item['type']}` · {float(item['confidence']):.2f}",
            "",
            f"- 来源：[[Papers/{item['source']}|{titles.get(item['source'], item['source'])}]]",
            f"- 目标：[[Papers/{item['target']}|{titles.get(item['target'], item['target'])}]]",
            f"- 理由：{item.get('rationale', '')}",
            "",
        ]
    content = "\n".join(lines) if lines else "暂无。"
    review = paths.root / "Reviews" / "Relation Review.md"
    review.write_text(_replace_marker(review.read_text(), "PENDING", content))


def generate_topic_pages(paths: Paths, records: Sequence[PaperRecord]) -> None:
    tags: Dict[str, List[PaperRecord]] = defaultdict(list)
    for record in records:
        if not (paths.papers / f"{record.paper_id}.md").exists():
            continue
        for tag in [record.category] + record.mechanism_tags + record.domain_tags:
            tags[tag].append(record)
    index_lines = ["# 主题索引", "", "主题页由论文卡片的目录元数据自动生成。", ""]
    all_relations: List[Dict[str, Any]] = []
    if paths.relations.exists():
        all_relations = [
            json.loads(line) for line in paths.relations.read_text().splitlines() if line.strip()
        ]
    titles = {r.paper_id: r.title for r in records}
    questions_by_tag: Dict[str, List[Tuple[str, str]]] = defaultdict(list)
    for tag, members in sorted(tags.items()):
        index_lines.append(f"- [[Topics/{tag}|{tag}]]（{len(members)}）")
        page = ["---", "type: topic", f"topic: {tag}", "---", "", f"# {tag}", "", "## 论文时间线", ""]
        member_ids = {x.paper_id for x in members}
        for record in sorted(members, key=lambda x: (x.year, x.paper_id)):
            page.append(f"- {record.year} · [[Papers/{record.paper_id}|{record.title}]]")
            card_path = paths.system / "cards" / f"{record.paper_id}.json"
            if card_path.exists():
                card = json.loads(card_path.read_text())
                for question in card.get("research_questions", []):
                    questions_by_tag[tag].append((record.paper_id, str(question)))
        page += ["", "## 已验证的论文关系", ""]
        relevant = [
            x
            for x in all_relations
            if x.get("status") == "accepted"
            and x.get("source") in member_ids
            and x.get("target") in member_ids
        ]
        if relevant:
            for item in relevant:
                page.append(
                    f"- [[Papers/{item['source']}|{titles.get(item['source'], item['source'])}]] "
                    f"— `{item['type']}` → [[Papers/{item['target']}|{titles.get(item['target'], item['target'])}]]："
                    f"{item.get('rationale', '')}"
                )
        else:
            page.append("- 暂无通过双端证据与语义审计的论文—论文关系。")
        safe_tag = tag.replace("/", "／")
        page += ["", "## 研究问题", "", f"详见 [[Research Questions/{safe_tag}|{tag} 研究问题]]。"]
        (paths.root / "Topics" / f"{tag}.md").write_text("\n".join(page) + "\n")
    (paths.root / "Topics" / "00 Topic Index.md").write_text("\n".join(index_lines) + "\n")
    concepts: Dict[str, List[str]] = defaultdict(list)
    for card_path in sorted((paths.system / "cards").glob("*.json")):
        card = json.loads(card_path.read_text())
        for concept in card.get("concepts", []):
            canonical = canonical_concept_name(concept)
            if canonical and card_path.stem not in concepts[canonical]:
                concepts[canonical].append(card_path.stem)
    concept_index = ["# 概念索引", ""]
    for concept, paper_ids in sorted(concepts.items()):
        safe = concept.replace("/", "／")
        concept_index.append(f"- [[Concepts/{safe}|{concept}]]（{len(paper_ids)}）")
        page = ["---", "type: concept", f"concept: {json.dumps(concept, ensure_ascii=False)}", "---", "", f"# {concept}", ""]
        for paper_id in paper_ids:
            page.append(f"- [[Papers/{paper_id}|{titles.get(paper_id, paper_id)}]]")
        (paths.root / "Concepts" / f"{safe}.md").write_text("\n".join(page) + "\n")
    (paths.root / "Concepts" / "00 Concept Index.md").write_text("\n".join(concept_index) + "\n")

    question_index = ["# 研究问题", "", "按主题汇总每篇论文直接回答的问题；条目由论文卡片确定性生成。", ""]
    for tag, items in sorted(questions_by_tag.items()):
        safe_tag = tag.replace("/", "／")
        question_index.append(f"- [[Research Questions/{safe_tag}|{tag}]]（{len(items)}）")
        page = ["---", "type: research-questions", f"topic: {tag}", "---", "", f"# {tag} · 研究问题", ""]
        for paper_id, question in items:
            page.append(f"- {question} — [[Papers/{paper_id}|{titles.get(paper_id, paper_id)}]]")
        (paths.root / "Research Questions" / f"{safe_tag}.md").write_text("\n".join(page) + "\n")
    (paths.root / "Research Questions" / "00 Question Index.md").write_text(
        "\n".join(question_index) + "\n"
    )

    _generate_review_pages(paths, records, all_relations)


def _generate_review_pages(
    paths: Paths, records: Sequence[PaperRecord], relations: Sequence[Dict[str, Any]]
) -> None:
    titles = {r.paper_id: r.title for r in records}
    lineage_types = {"extends", "predecessor_of", "transfers_idea_from", "applies_to"}
    lineage = [
        "# 方法谱系",
        "",
        "仅列出已通过双端原文与语义审计的方向性关系。",
        "",
    ]
    lineage_items = [
        x for x in relations if x.get("status") == "accepted" and x.get("type") in lineage_types
    ]
    if lineage_items:
        for item in lineage_items:
            lineage.append(
                f"- [[Papers/{item['source']}|{titles.get(item['source'], item['source'])}]] "
                f"— `{item['type']}` → [[Papers/{item['target']}|{titles.get(item['target'], item['target'])}]]："
                f"{item.get('rationale', '')}"
            )
    else:
        lineage.append("- 暂无足够强的方向性关系。")
    (paths.root / "Reviews" / "Method Lineage.md").write_text("\n".join(lineage) + "\n")

    controversy = ["# 争议结论", "", "`contradicts` 关系只有在命题和实验条件可比时才会自动接受。", ""]
    contradictions = [x for x in relations if x.get("type") == "contradicts"]
    if contradictions:
        for item in contradictions:
            controversy.append(
                f"- **{item.get('status')}** · [[Papers/{item['source']}|{titles.get(item['source'], item['source'])}]] "
                f"↔ [[Papers/{item['target']}|{titles.get(item['target'], item['target'])}]]：{item.get('rationale', '')}"
            )
    else:
        controversy.append("- 当前库内尚无证据充分的直接矛盾结论。")
    (paths.root / "Reviews" / "Controversies.md").write_text("\n".join(controversy) + "\n")

    open_questions = ["# 开放问题", "", "由作者明确局限、Wiki 保守推断和学习问题汇总；不等同于已验证结论。", ""]
    for record in records:
        card_path = paths.system / "cards" / f"{record.paper_id}.json"
        if not card_path.exists():
            continue
        card = json.loads(card_path.read_text())
        open_questions += [f"## {_wiki_link(f'Papers/{record.paper_id}', record.title)}", ""]
        for item in card.get("author_limitations", []):
            open_questions.append(f"- 作者局限：{_esc(item.get('point', ''))}")
        for item in card.get("wiki_limitations", []):
            open_questions.append(f"- {_esc(item)}")
        for item in card.get("study_questions", []):
            open_questions.append(f"- 可继续追问：{_esc(item)}")
        open_questions.append("")
    (paths.root / "Reviews" / "Open Questions.md").write_text(
        "\n".join(open_questions).rstrip() + "\n"
    )

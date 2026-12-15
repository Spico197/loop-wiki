from __future__ import annotations

import json
import difflib
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

import yaml

from .api import DeepSeekClient
from .catalog import PaperRecord
from .config import Paths


REQUIRED_CARD_KEYS = {
    "institutions",
    "author_affiliations",
    "one_sentence",
    "research_problem",
    "related_work",
    "method",
    "advantages",
    "experiments",
    "author_limitations",
    "wiki_limitations",
    "concepts",
    "research_questions",
    "study_questions",
}


# Quartz normalizes case, spaces, and hyphens when producing URL slugs. These
# source labels are semantically identical, so keep one stable Obsidian page
# instead of allowing one generated concept note to shadow another.
CONCEPT_ALIASES = {
    "depth recurrence": "Depth-Recurrence",
    "fixed-point iteration": "Fixed-Point Iteration",
    "fixed point iteration": "Fixed-Point Iteration",
    "kv-cache quantization": "KV Cache Quantization",
    "kv-cache sharing": "KV cache sharing",
    "kv-sharing": "KV Sharing",
    "looped mixture-of-experts": "Looped Mixture of Experts",
    "mixture of experts": "Mixture-of-Experts",
    "recursive-transformer": "Recursive Transformer",
    "sparse mixture-of-experts": "Sparse Mixture of Experts",
}


def canonical_concept_name(value: Any) -> str:
    concept = re.sub(r"\s+", " ", str(value or "")).strip()
    return CONCEPT_ALIASES.get(concept.casefold(), concept)


CARD_SYSTEM = """你是严谨的机器学习论文研究员，负责把论文原文整理为可审计的中文知识卡片。
只能使用输入中的论文原文和目录元数据。不得根据记忆补充作者、单位、数字、相关工作或结论。
所有事实性内容必须附 evidence，格式为 {page: 整数, section: 字符串, quote: 原文短句}。
相关工作的不足必须标明 claim_origin：paper_authors（本文作者的评价）或 wiki_comparison（基于所给证据的跨论文比较）。
优势必须标明 basis：claimed（作者声称）或 demonstrated（有本文实验支持）。
若原文未明确，使用“原文未明确说明”，不要猜测。输出单个合法 JSON 对象，不要 Markdown。"""


def _schema_prompt(record: PaperRecord, known_papers: List[Dict[str, str]], context: str) -> str:
    return f"""生成一张约 700–1200 中文字（作者表和证据引用不计）的论文卡片数据。

目录元数据：
{json.dumps({'paper_id': record.paper_id, 'title': record.title, 'authors': record.authors, 'year': record.year, 'venue': record.venue, 'description': record.description, 'tags': record.tags + record.domain_tags + record.mechanism_tags}, ensure_ascii=False)}

知识库内论文标题清单（仅用于 related_paper_ids 匹配，不可作为论文内容证据）：
{json.dumps(known_papers, ensure_ascii=False)}

返回字段必须为：
{{
  "institutions": ["论文署名单位原文"],
  "author_affiliations": [{{"author":"与目录作者完全一致", "institutions":["单位"], "mapping_status":"explicit|ambiguous|not_stated"}}],
  "one_sentence": "一句话结论",
  "research_problem": {{"text":"研究问题与背景", "evidence":{{"page":1,"section":"...","quote":"..."}}}},
  "related_work": [{{"work":"论文或方法", "approach":"此前怎样研究", "limitation":"本文指出的不足", "claim_origin":"paper_authors|wiki_comparison", "related_paper_id":"若能精确匹配清单则填写，否则空字符串", "evidence":{{"page":1,"section":"...","quote":"..."}}}}],
  "method": [{{"point":"方法要点", "evidence":{{"page":1,"section":"...","quote":"..."}}}}],
  "advantages": [{{"point":"相对前人优势", "basis":"claimed|demonstrated", "evidence":{{"page":1,"section":"...","quote":"..."}}}}],
  "experiments": [{{"setting":"实验对象/基线/数据集", "result":"结果及适用条件", "evidence":{{"page":1,"section":"...","quote":"..."}}}}],
  "author_limitations": [{{"point":"作者明确承认的局限", "evidence":{{"page":1,"section":"...","quote":"..."}}}}],
  "wiki_limitations": ["根据已列实验范围可保守推出的限制；必须使用‘Wiki 推断：’开头"],
  "concepts": ["2–6 个稳定英文概念或模型名"],
  "research_questions": ["1–3 个该论文直接回答的问题"],
  "study_questions": ["3 个由浅入深的学习问题"]
}}

论文原文（页码标记为 [PAGE n]）：
{context}
"""


def document_context(document: Dict[str, Any], max_chars: int = 100_000) -> str:
    pages = document.get("pages", [])
    if not pages:
        return str(document.get("markdown", ""))[:max_chars]
    selected: List[Dict[str, Any]] = []
    keywords = re.compile(
        r"abstract|introduction|related work|background|method|approach|experiment|result|discussion|limitation|conclusion",
        re.I,
    )
    for index, page in enumerate(pages):
        text = str(page.get("text", ""))
        if index < 4 or index >= max(0, len(pages) - 3) or keywords.search(text[:2000]):
            selected.append(page)
    seen = set()
    parts = []
    total = 0
    for page in selected + pages:
        number = int(page.get("page", 0))
        if number in seen:
            continue
        seen.add(number)
        text = str(page.get("text", "")).strip()
        piece = f"\n[PAGE {number}]\n{text}\n"
        if total + len(piece) > max_chars:
            continue
        parts.append(piece)
        total += len(piece)
    return "".join(parts)


def validate_card_shape(card: Dict[str, Any], record: PaperRecord) -> List[str]:
    issues = []
    missing = REQUIRED_CARD_KEYS - set(card)
    if missing:
        issues.append(f"missing keys: {sorted(missing)}")
    mappings = card.get("author_affiliations") or []
    mapped = {str(x.get("author")) for x in mappings if isinstance(x, dict)}
    for author in record.authors:
        if author not in mapped:
            issues.append(f"missing author affiliation row: {author}")
    return issues


def _normalized(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def verify_evidence(card: Dict[str, Any], document: Dict[str, Any]) -> List[str]:
    pages = {
        int(p.get("page", 0)): _normalized(
            "\n".join(
                x
                for x in (str(p.get("native_text", "")), str(p.get("text", "")))
                if x
            )
        )
        for p in document.get("pages", [])
    }
    issues: List[str] = []

    def walk(value: Any, location: str) -> None:
        if isinstance(value, dict):
            if {"page", "quote"}.issubset(value):
                try:
                    page = int(value.get("page"))
                except (TypeError, ValueError):
                    issues.append(f"{location}: invalid page")
                    return
                quote = _normalized(str(value.get("quote", "")))
                page_text = pages.get(page, "")
                if not quote or quote not in page_text:
                    tokens = [x for x in re.split(r"\W+", quote) if len(x) > 3]
                    overlap = sum(1 for x in tokens if x in page_text)
                    if not tokens or overlap / len(tokens) < 0.65:
                        issues.append(f"{location}: quote not verified on page {page}")
            for key, child in value.items():
                walk(child, f"{location}.{key}")
        elif isinstance(value, list):
            for index, child in enumerate(value):
                walk(child, f"{location}[{index}]")

    walk(card, "card")
    return issues


def repair_evidence_quotes(card: Dict[str, Any], document: Dict[str, Any]) -> None:
    """Replace paraphrased quotes and relocate evidence to the matching PDF page.

    Model-generated page numbers are occasionally off by one.  Looking only on the
    claimed page can therefore replace a good quote with an unrelated sentence.
    Prefer an exact normalized match anywhere in the document, then fall back to
    the closest sentence on the claimed page (or, if necessary, another page).
    """
    pages = {
        int(p.get("page", 0)): str(p.get("text", ""))
        for p in document.get("pages", [])
    }
    native_pages = {
        int(p.get("page", 0)): str(p.get("native_text", ""))
        for p in document.get("pages", [])
        if str(p.get("native_text", "")).strip()
    }

    def sentence_candidates(page_text: str) -> List[str]:
        # MinerU often wraps one sentence over multiple lines.  Collapse whitespace
        # before splitting so a complete, human-readable source sentence survives.
        compact_page = re.sub(r"\s+", " ", page_text).strip()
        return [
            x.strip()
            for x in re.split(r"(?<=[.!?。！？])\s+", compact_page)
            if x.strip()
        ]

    def score_candidate(candidate: str, normalized_quote: str) -> float:
        compact = _normalized(candidate)
        if len(compact) < 12:
            return 0.0
        quote_tokens = set(re.findall(r"[A-Za-z0-9]+", normalized_quote))
        tokens = set(re.findall(r"[A-Za-z0-9]+", compact))
        overlap = len(tokens & quote_tokens) / max(1, len(quote_tokens))
        sequence = difflib.SequenceMatcher(None, normalized_quote, compact).ratio()
        return 0.65 * overlap + 0.35 * sequence

    def best_exact(claimed_page: int, quote: str) -> Tuple[int, str]:
        normalized_quote = _normalized(quote)
        if not normalized_quote:
            return claimed_page, quote

        # Exact normalized matches are authoritative, including when the page is
        # wrong.  Return a complete sentence rather than the model's paraphrase.
        exact_native_pages = [
            page_number
            for page_number, page_text in native_pages.items()
            if normalized_quote in _normalized(page_text)
        ]
        if exact_native_pages:
            page_number = min(exact_native_pages, key=lambda x: abs(x - claimed_page))
            candidates = sentence_candidates(native_pages[page_number])
            enclosing = [x for x in candidates if normalized_quote in _normalized(x)]
            return page_number, min(enclosing, key=len)[:600] if enclosing else quote

        exact_content_pages = [
            page_number
            for page_number, page_text in pages.items()
            if normalized_quote in _normalized(page_text)
        ]
        if exact_content_pages:
            page_number = min(exact_content_pages, key=lambda x: abs(x - claimed_page))
            candidates = sentence_candidates(pages[page_number])
            enclosing = [x for x in candidates if normalized_quote in _normalized(x)]
            return page_number, min(enclosing, key=len)[:600] if enclosing else quote

        scored: List[Tuple[float, int, str]] = []
        search_pages = native_pages or pages
        search_order = [claimed_page] + [x for x in search_pages if x != claimed_page]
        for page_number in search_order:
            for candidate in sentence_candidates(search_pages.get(page_number, "")):
                scored.append((score_candidate(candidate, normalized_quote), page_number, candidate))
        if not scored:
            return claimed_page, quote
        score, page_number, candidate = max(
            scored,
            key=lambda x: (x[0], x[1] == claimed_page, -abs(x[1] - claimed_page)),
        )
        return (page_number, candidate[:600]) if score >= 0.55 else (claimed_page, quote)

    def walk(value: Any) -> None:
        if isinstance(value, dict):
            if {"page", "quote"}.issubset(value):
                try:
                    page = int(value.get("page"))
                except (TypeError, ValueError):
                    page = 0
                if pages:
                    repaired_page, repaired_quote = best_exact(
                        page, str(value.get("quote", ""))
                    )
                    value["page"] = repaired_page
                    value["quote"] = repaired_quote
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)

    walk(card)


def generate_card(
    record: PaperRecord,
    document: Dict[str, Any],
    known_records: Iterable[PaperRecord],
    client: DeepSeekClient,
    model: str,
) -> Tuple[Dict[str, Any], List[str]]:
    known = [
        {"paper_id": r.paper_id, "title": r.title}
        for r in known_records
        if r.paper_id != record.paper_id
    ]
    context = document_context(document)
    raw_card = client.chat_json(
        model,
        CARD_SYSTEM,
        _schema_prompt(record, known, context),
        f"deepseek-card/{record.paper_id}",
        temperature=0.1,
    )
    issues = validate_card_shape(raw_card, record) + verify_evidence(raw_card, document)
    audit_prompt = f"""审计并修正下面的论文卡片 JSON。删除或改写无法由原文支持的事实；修正作者单位映射；不得增加原文外的信息。
返回 {{"card": <完整修正卡片>, "issues": ["修正说明"]}}。

待审计卡片：
{json.dumps(raw_card, ensure_ascii=False)}

程序预审问题：
{json.dumps(issues, ensure_ascii=False)}

原文：
{context}
"""
    audited = client.chat_json(
        model,
        CARD_SYSTEM,
        audit_prompt,
        f"deepseek-card-audit/{record.paper_id}",
        temperature=0.0,
    )
    card = audited.get("card") if isinstance(audited.get("card"), dict) else raw_card
    repair_evidence_quotes(card, document)
    final_issues = validate_card_shape(card, record) + verify_evidence(card, document)
    card["audit_notes"] = [str(x) for x in audited.get("issues", []) if x]
    card["audit_issues"] = sorted(set(final_issues))
    return card, final_issues


def _yaml_frontmatter(record: PaperRecord, card: Dict[str, Any], source_commit: str) -> str:
    aliases = [record.title] + [x for x in record.tags if x and x != record.title]
    payload = {
        "type": "paper",
        "paper_id": record.paper_id,
        "title": record.title,
        "aliases": aliases,
        "authors": record.authors,
        "institutions": card.get("institutions") or [],
        "year": record.year,
        "published_date": record.published_date,
        "venue": record.venue,
        "category": record.category,
        "foundation": record.foundation,
        "must_read": record.must_read,
        "catalog_fit": record.catalog_fit,
        "mechanism_tags": record.mechanism_tags,
        "focus_tags": record.focus_tags,
        "domain_tags": record.domain_tags,
        "model_tags": record.tags,
        "survey_sections": record.survey_sections,
        "loop_topology": record.loop_topology,
        "sharing": record.sharing,
        "depth_control": record.depth_control,
        "claims": record.claims,
        "comparison": record.comparison,
        "status": "needs-review" if card.get("audit_issues") else "verified",
        "source_commit": source_commit,
    }
    return "---\n" + yaml.safe_dump(
        payload, allow_unicode=True, sort_keys=False, width=120
    ) + "---\n"


def _esc(value: Any) -> str:
    # PDF text layers sometimes expose font-encoded delimiter glyphs as ASCII
    # control characters.  They are invisible in Markdown and can corrupt an
    # Obsidian block, so map the common paired delimiters and remove the rest.
    delimiter_map = str.maketrans(
        {
            "\x00": "(",
            "\x01": ")",
            "\x02": "(",
            "\x03": ")",
            "\x08": "{",
            "\x10": "(",
            "\x11": ")",
            "\x12": "(",
            "\x13": ")",
        }
    )
    text = str(value or "").translate(delimiter_map)
    text = "".join(char if ord(char) >= 32 else " " for char in text)
    text = re.sub(r"\s+", " ", text).replace("|", "\\|").strip()
    # Extracted PDF text frequently contains partial or line-broken TeX wrapped
    # in dollar delimiters.  Letting Obsidian interpret those fragments as math
    # can consume the remainder of a table row or list item.  Preserve the
    # evidence verbatim for readers while displaying dollar signs literally.
    return re.sub(r"(?<!\\)\$", r"\\$", text)


def _wiki_link(path: str, label: Any) -> str:
    """Render an Obsidian wikilink that remains valid inside Markdown tables."""
    return f"[[{path}\\|{_esc(label)}]]"


def _evidence_link(record: PaperRecord, evidence: Any) -> str:
    if not isinstance(evidence, dict):
        return "证据位置未明确"
    page = evidence.get("page")
    section = _esc(evidence.get("section"))
    quote = _esc(evidence.get("quote"))
    locator = f"§{section}, " if section else ""
    if page:
        locator += _wiki_link(
            f"Sources/PDF/{record.paper_id}.pdf#page={page}", f"p.{page}"
        )
    if quote:
        return f"{locator} — “{quote}”"
    return locator or "证据位置未明确"


def render_card(record: PaperRecord, card: Dict[str, Any], source_commit: str) -> str:
    lines = [_yaml_frontmatter(record, card, source_commit), f"# {record.title}", ""]
    lines += ["> [!summary] 一句话结论", f"> {_esc(card.get('one_sentence'))}", ""]
    lines += ["## 作者与单位", "", "| 作者 | 论文署名单位 | 映射状态 |", "|---|---|---|"]
    mappings = {x.get("author"): x for x in card.get("author_affiliations", []) if isinstance(x, dict)}
    for author in record.authors:
        row = mappings.get(author, {})
        affiliations = "；".join(str(x) for x in row.get("institutions", [])) or "原文未明确个人—单位对应关系"
        lines.append(f"| {_esc(author)} | {_esc(affiliations)} | {_esc(row.get('mapping_status', 'not_stated'))} |")
    lines += [
        "",
        "**论文署名单位：** "
        + _esc("；".join(str(x) for x in card.get("institutions", [])) or "原文未明确说明"),
        "",
    ]
    problem = card.get("research_problem") or {}
    lines += ["## 研究问题", "", _esc(problem.get("text")), "", f"证据：{_evidence_link(record, problem.get('evidence'))}", ""]
    lines += ["## 前人工作及其不足", "", "| 前人工作 | 研究方式 | 本文指出的不足 | 判断来源 | 证据 |", "|---|---|---|---|---|"]
    for item in card.get("related_work", []):
        related_id = str(item.get("related_paper_id", "")).strip()
        work = (
            _wiki_link(f"Papers/{related_id}", item.get("work"))
            if related_id
            else _esc(item.get("work"))
        )
        origin = "本文作者评价" if item.get("claim_origin") == "paper_authors" else "Wiki 跨文比较"
        lines.append(f"| {work} | {_esc(item.get('approach'))} | {_esc(item.get('limitation'))} | {origin} | {_evidence_link(record, item.get('evidence'))} |")
    lines += ["", "## 本文方法", ""]
    for item in card.get("method", []):
        lines.append(f"- {_esc(item.get('point'))}（{_evidence_link(record, item.get('evidence'))}）")
    lines += ["", "## 相较前人的优势", ""]
    for item in card.get("advantages", []):
        basis = "实验支持" if item.get("basis") == "demonstrated" else "作者主张"
        lines.append(f"- **{basis}：** {_esc(item.get('point'))}（{_evidence_link(record, item.get('evidence'))}）")
    lines += ["", "## 关键实验与结果", ""]
    for item in card.get("experiments", []):
        lines.append(f"- **{_esc(item.get('setting'))}：** {_esc(item.get('result'))}（{_evidence_link(record, item.get('evidence'))}）")
    lines += ["", "## 局限性", "", "### 作者明确说明", ""]
    author_limits = card.get("author_limitations", [])
    if author_limits:
        for item in author_limits:
            lines.append(f"- {_esc(item.get('point'))}（{_evidence_link(record, item.get('evidence'))}）")
    else:
        lines.append("- 原文未明确说明。")
    lines += ["", "### Wiki 保守推断", ""]
    for item in card.get("wiki_limitations", []) or ["Wiki 推断：现有证据不足以进一步归纳。"]:
        lines.append(f"- {_esc(item)}")
    lines += ["", "## 相关概念与主题", ""]
    topic_links = [
        _wiki_link(f"Topics/{x}", x)
        for x in record.mechanism_tags + record.domain_tags + [record.category]
    ]
    concept_links = [
        _wiki_link(f"Concepts/{canonical_concept_name(x)}", x)
        for x in card.get("concepts", [])
    ]
    lines += [" · ".join(topic_links + concept_links), ""]
    lines += ["## 相关论文", "", "<!-- LLMWIKI:RELATIONS:START -->", "关系构建后自动更新。", "<!-- LLMWIKI:RELATIONS:END -->", ""]
    lines += ["## 可以继续思考", ""]
    for question in card.get("study_questions", []):
        lines.append(f"- {_esc(question)}")
    lines += [
        "",
        "## 原始资料",
        "",
        f"- {_wiki_link(f'Sources/PDF/{record.paper_id}.pdf', '本地 PDF')}",
    ]
    for key in ("arxiv", "openreview", "paper", "github", "project", "hf"):
        value = record.links.get(key)
        if isinstance(value, str) and value and "doi.org/" not in value.lower():
            lines.append(f"- [{key}]({value})")
    if card.get("audit_issues"):
        lines += ["", "> [!warning] 自动审计提示"]
        for issue in card["audit_issues"]:
            lines.append(f"> - {_esc(issue)}")
    return "\n".join(lines).rstrip() + "\n"


def write_card_data(paths: Paths, record: PaperRecord, card: Dict[str, Any], markdown: str) -> None:
    card_dir = paths.system / "cards"
    card_dir.mkdir(parents=True, exist_ok=True)
    (card_dir / f"{record.paper_id}.json").write_text(
        json.dumps(card, ensure_ascii=False, indent=2) + "\n"
    )
    (paths.papers / f"{record.paper_id}.md").write_text(markdown)

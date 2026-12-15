import json
from pathlib import Path

import numpy as np

from llmwiki.cards import (
    canonical_concept_name,
    repair_evidence_quotes,
    render_card,
    validate_card_shape,
    verify_evidence,
)
from json_repair import repair_json
from llmwiki.catalog import PaperRecord
from llmwiki.config import Paths, ensure_dirs
from llmwiki.cli import build_parser
from llmwiki.index import _explicit_paper_ids, build_index, query_index
from llmwiki.lint import markdown_render_issues
from llmwiki.relations import _replace_marker


def record():
    return PaperRecord(
        paper_id="1234.56789",
        title="A Loop Model",
        authors=["Ada Example"],
        year=2026,
        published_date="2026-01-02",
        venue="arXiv",
        category="designs",
        mechanism_tags=["flat-loop"],
        domain_tags=["reasoning"],
        links={"arxiv": "https://arxiv.org/abs/1234.56789"},
    )


def card():
    ev = {"page": 1, "section": "Introduction", "quote": "We study a loop model."}
    return {
        "institutions": ["Example University"],
        "author_affiliations": [{"author": "Ada Example", "institutions": ["Example University"], "mapping_status": "explicit"}],
        "one_sentence": "本文研究循环模型。",
        "research_problem": {"text": "如何复用计算层？", "evidence": ev},
        "related_work": [],
        "method": [{"point": "重复使用共享层。", "evidence": ev}],
        "advantages": [{"point": "参数更少。", "basis": "claimed", "evidence": ev}],
        "experiments": [{"setting": "示例", "result": "原文未明确说明", "evidence": ev}],
        "author_limitations": [],
        "wiki_limitations": ["Wiki 推断：实验范围有限。"],
        "concepts": ["weight tying"],
        "research_questions": ["共享层如何工作？"],
        "study_questions": ["什么是循环层？", "为什么共享参数？", "如何验证？"],
    }


def test_concept_aliases_avoid_quartz_slug_collisions():
    assert canonical_concept_name("depth recurrence") == "Depth-Recurrence"
    assert canonical_concept_name("Fixed-Point Iteration") == "Fixed-Point Iteration"
    assert canonical_concept_name("fixed point iteration") == "Fixed-Point Iteration"
    assert canonical_concept_name("KV-cache sharing") == "KV cache sharing"
    assert canonical_concept_name("Looped Mixture-of-Experts") == "Looped Mixture of Experts"


def test_card_shape_and_evidence():
    item = card()
    document = {"pages": [{"page": 1, "text": "We study a loop model."}]}
    assert validate_card_shape(item, record()) == []
    assert verify_evidence(item, document) == []


def test_evidence_repair_relocates_an_exact_quote():
    item = card()
    item["research_problem"]["evidence"] = {
        "page": 2,
        "section": "Introduction",
        "quote": "The exact sentence is wrapped over two lines.",
    }
    document = {
        "pages": [
            {
                "page": 1,
                "text": "We study a loop model. The exact sentence is wrapped\nover two lines. Another sentence.",
            },
            {"page": 2, "text": "A semantically similar but non-matching sentence."},
        ]
    }
    repair_evidence_quotes(item, document)
    evidence = item["research_problem"]["evidence"]
    assert evidence["page"] == 1
    assert evidence["quote"] == "The exact sentence is wrapped over two lines."
    assert verify_evidence(item, document) == []


def test_render_has_required_sections_and_no_doi():
    item = record()
    item.links["paper"] = "https://doi.org/10.1234/example"
    text = render_card(item, card(), "abc")
    assert "## 前人工作及其不足" in text
    assert "## 相较前人的优势" in text
    assert "Ada Example" in text
    assert "doi" not in text.lower()
    assert "[[Sources/PDF/1234.56789.pdf#page=1\\|p.1]]" in text
    assert "[[Sources/PDF/1234.56789.pdf\\|本地 PDF]]" in text


def test_rendered_table_links_do_not_create_extra_columns_or_controls():
    item = card()
    item["related_work"] = [
        {
            "work": "Prior | Work",
            "approach": "A",
            "limitation": "B",
            "claim_origin": "paper_authors",
            "related_paper_id": "1111.11111",
            "evidence": {
                "page": 1,
                "section": "Related Work",
                "quote": "KL \u0000$p(x | y)$\u0001",
            },
        }
    ]
    text = render_card(record(), item, "abc")
    row = next(line for line in text.splitlines() if "Prior" in line)
    unescaped_pipes = sum(
        1 for index, char in enumerate(row) if char == "|" and row[index - 1] != "\\"
    )
    assert unescaped_pipes == 6
    assert "[[Papers/1111.11111\\|Prior \\| Work]]" in row
    assert "KL (\\$p(x \\| y)\\$)" in row
    assert not any(ord(char) < 32 for char in row)
    assert markdown_render_issues(text) == []


def test_markdown_render_lint_finds_broken_table_links_and_math():
    text = "| A | B |\n|---|---|\n| [[Papers/x|X]] | $x | extra |\n"
    issues = markdown_render_issues(text)
    assert any("column mismatch" in issue for issue in issues)
    assert any("table-unsafe wikilink" in issue for issue in issues)
    assert any("dollar math" in issue for issue in issues)


def test_ingest_preserves_cards_by_default_and_allows_force():
    parser = build_parser()
    default = parser.parse_args(["ingest", "--ids", "1234.56789"])
    forced = parser.parse_args(["ingest", "--ids", "1234.56789", "--force-cards"])
    assert default.force_cards is False
    assert forced.force_cards is True


def test_prepare_supports_parser_only_resume():
    args = build_parser().parse_args(["prepare", "--all", "--workers", "2"])
    assert args.command == "prepare"
    assert args.all is True
    assert args.workers == 2


def test_catalog_loader_maps_new_survey_taxonomy(tmp_path):
    source = tmp_path / "2610.00001.yaml"
    source.write_text(
        """title: A New Loop Paper
authors: [Ada Example]
year: 2026
published_date: '2026-10-01'
venue: arXiv
survey_section:
  - architecture/hybrid
  - applications/vision
loop_topology: prelude-core-coda
sharing: expert-routed
depth_control: fixed
claims: [param-efficiency]
comparison: [iso-param]
survey_core: true
links:
  arxiv: https://arxiv.org/abs/2610.00001
"""
    )
    item = PaperRecord.from_yaml(source)
    assert item.category == "designs"
    assert item.foundation is True
    assert item.survey_sections == ["architecture/hybrid", "applications/vision"]
    assert item.mechanism_tags == ["prelude-core-coda", "expert-routed", "fixed"]
    assert item.focus_tags == ["architecture/hybrid", "applications/vision"]
    assert item.domain_tags == ["vision"]
    assert item.claims == ["param-efficiency"]
    assert item.comparison == ["iso-param"]


def test_non_arxiv_publication_pages_resolve_to_pdf_urls():
    item = record()
    item.links = {"paper": "https://aclanthology.org/P17-2027/"}
    assert item.pdf_url == "https://aclanthology.org/P17-2027.pdf"
    item.links = {
        "paper": "https://openaccess.thecvf.com/content/CVPR2026/html/Li_Example_CVPR_2026_paper.html"
    }
    assert item.pdf_url == "https://openaccess.thecvf.com/content/CVPR2026/papers/Li_Example_CVPR_2026_paper.pdf"
    item.paper_id = "towards-looped-models-done-right-part-ii"
    item.links = {"paper": "https://www.alphaxiv.org/pdf/2610.looped-models-fixed-points"}
    assert item.pdf_url == "https://arxiv.org/pdf/2610.06833.pdf"
    item.paper_id = "universal-speech-transformer"
    item.links = {"paper": "https://www.isca-archive.org/interspeech_2020/zhao20i_interspeech.html"}
    assert item.pdf_url == "https://www.isca-archive.org/interspeech_2020/zhao20i_interspeech.pdf"
    item.paper_id = "recycler-hidden-state-recycling"
    item.links = {
        "paper": "https://seed.bytedance.com/en/public_papers/recycler-cost-free-latent-reasoning-via-hidden-state-recycling"
    }
    assert (
        item.pdf_url
        == "https://lf3-static.bytednsdoc.com/obj/eden-cn/hyvsmeh7uhobf/recycler_arxiv%20(2).pdf"
    )


def test_marker_replacement_is_idempotent():
    source = "a\n<!-- LLMWIKI:X:START -->\nold\n<!-- LLMWIKI:X:END -->\nz\n"
    first = _replace_marker(source, "X", "new")
    second = _replace_marker(first, "X", "new")
    assert first == second
    assert "old" not in first


class FakeJina:
    def embed(self, texts, model, dimensions, task):
        rows = []
        for text in texts:
            vector = np.zeros(dimensions, dtype=float)
            vector[0] = 1.0 if "循环" in text or "loop" in text.lower() else 0.1
            vector[1] = 1.0 if "共享" in text else 0.1
            vector /= np.linalg.norm(vector)
            rows.append(vector.tolist())
        return rows

    def rerank(self, query, documents, model, top_n):
        return [
            {"index": index, "relevance_score": 1.0 - index / 100}
            for index in range(min(top_n, len(documents)))
        ]


def test_hybrid_index_roundtrip(tmp_path):
    paths = Paths(tmp_path)
    ensure_dirs(paths)
    (paths.system / "cards").mkdir()
    (paths.system / "cards" / "1234.56789.json").write_text(json.dumps(card(), ensure_ascii=False))
    paths.papers.mkdir(exist_ok=True)
    paths.papers.joinpath("1234.56789.md").write_text("---\ntitle: A Loop Model\n---\n")
    paths.normalized.joinpath("1234.56789.json").write_text(
        json.dumps({"pages": [{"page": 1, "text": "循环模型重复使用共享层。"}]}, ensure_ascii=False)
    )
    count = build_index(paths, FakeJina(), "fake", 4, 2)
    assert count > 0
    results = query_index(paths, FakeJina(), "循环共享层", "fake", 4, "fake", 3)
    assert results
    assert results[0]["paper_id"] == "1234.56789"


def test_query_rejects_incompatible_vector_metadata(tmp_path):
    paths = Paths(tmp_path)
    ensure_dirs(paths)
    (paths.system / "cards").mkdir()
    (paths.system / "cards" / "1234.56789.json").write_text(
        json.dumps(card(), ensure_ascii=False)
    )
    paths.papers.joinpath("1234.56789.md").write_text("---\ntitle: A Loop Model\n---\n")
    build_index(paths, FakeJina(), "fake", 4, 2)
    try:
        query_index(paths, FakeJina(), "循环", "different-model", 4, "fake", 3)
    except RuntimeError as exc:
        assert "rebuild" in str(exc)
    else:
        raise AssertionError("incompatible vector metadata was accepted")


def test_explicit_paper_alias_does_not_match_inside_longer_model_name():
    rows = [
        {
            "source_type": "paper",
            "title": "A Generic Loop Paper",
            "text": "别名: Loop",
            "paper_id": "generic",
        },
        {
            "source_type": "paper",
            "title": "LoopMoE Paper",
            "text": "别名: LoopMoE",
            "paper_id": "loopmoe",
        },
    ]
    assert _explicit_paper_ids("LoopMoE 如何工作？", rows) == ["loopmoe"]


def test_json_repair_handles_unescaped_latex_commands():
    malformed = r'{"quote":"x \geq 1 and \theta changes"}'
    repaired = repair_json(malformed, return_objects=True)
    assert isinstance(repaired, dict)
    assert "geq" in repaired["quote"]

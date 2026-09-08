# Minimal Vault design

## Default structure

Use this as a starting point, not a mandate to migrate a working Vault without permission:

```text
00 Home.md
AGENTS.md
README.md
Papers/                  one page per paper; full and lightweight cards coexist
Topics/                  field maps, research questions, and concept hubs
Reviews/                 long-form syntheses and comparison notes
Assets/                  publishable figures and diagrams used by Markdown
Sources/PDF/             immutable local PDFs; never publish or commit by default
.wiki/                   manifests, logs, relation ledger, parser/cache state
.obsidian/               reusable Vault settings; exclude workspace/session state
.github/workflows/       optional static-site deployment
```

Avoid separate `Concepts/`, `Research Questions/`, `External Papers/`, and method/domain subtrees until scale proves that they improve navigation. Put concepts and open questions in `Topics/` initially. Mark external or lightweight cards in frontmatter instead of creating another folder.

## Page promotion rules

- Every paper gets one stable card.
- Every active research direction gets a topic page.
- Create a standalone concept page only when it is reused by at least three papers, is a major taxonomy axis, or has accumulated substantial independent explanation.
- Create a separate comparison/review page when the synthesis has its own thesis and will be maintained, not just because two papers share a tag.
- Prefer links and frontmatter over deeply nested folders. Keep paths stable after publication.

## Stable identity

Use `Papers/<stable-id>.md`: arXiv ID without version when available, otherwise OpenReview/forum ID, DOI-derived safe ID, or a deterministic slug. Store version and source URL in frontmatter. Renaming a title must not rename the file.

Suggested paper frontmatter:

```yaml
---
title: "Exact Paper Title"
aliases:
  - "Short Model Name"
paper_id: "2502.05171"
version: "v2"
year: 2025
source: "arxiv"
source_url: "https://arxiv.org/abs/2502.05171v2"
scope: "core"          # core | external
card_level: "full"    # full | lightweight
topics:
  - "[[Topics/Latent computation]]"
status: "reviewed"     # queued | parsed | drafted | reviewed
---
```

Do not render DOI unless the user wants it. If retained for deduplication, keep it in `.wiki/manifest.json`, not human-facing notes.

## Paper card contract

Use explanatory Chinese prose by default and keep source names/quotes unchanged. A full card should include:

1. Title and one-sentence contribution.
2. Authors and author–institution mapping. If superscripts or correspondence are ambiguous, list all institutions and say the personal mapping is not reliable.
3. Research problem and why it matters.
4. Prior approaches, what the paper says is missing, and whether that criticism is the authors' claim or a wiki comparison.
5. Method and the causal reason it may improve on prior work.
6. Key experiments: datasets/tasks, baselines, parameter/FLOP/token/cache budgets, metrics, and major results.
7. Applicability conditions and failure boundaries.
8. Author-acknowledged limitations and separately labeled wiki-inferred limitations.
9. Related papers/topics with typed, evidenced relations.
10. Questions for further study and source links.
11. Evidence locators in the form `§Section, [[Sources/PDF/id.pdf#page=N|p.N]] — “short quote”` inside the private Vault.

Do not force a word count when the paper lacks evidence. Write “未找到足够证据” instead of filling a section from memory.

## Topic pages

A topic page should answer:

- What problem defines the topic, and what is outside its scope?
- Which design axes organize the literature?
- Which findings are supported, disputed, or setting-dependent?
- Which papers are seminal, closest, strongest current evidence, and useful counterexamples?
- What open questions and evaluation gaps remain?

Do not make a topic page a generated list of backlinks. Use a short curated map plus dynamic/backlink views if desired.

## Machine truth and human views

- `.wiki/manifest.json`: paper ID, title, source/version, file, hashes, parser version, status.
- `.wiki/relations.jsonl`: source, target, type, direction, rationale, evidence on both sides, confidence, review status.
- `.wiki/log.md`: append-only ingest/query/lint/publish history.
- Markdown relation sections are rendered deterministically from the ledger where automation is used; do not maintain two competing truths.


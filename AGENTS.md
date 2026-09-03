# Loop Models Wiki maintainer

This vault is an evidence-grounded personal research wiki. Human-facing content is Chinese; paper titles, author names, institution names, model names, and quoted evidence remain in their source language.

## Source boundaries

- `Sources/PDF/` contains immutable source papers.
- `.llm-wiki/normalized/` is derived parser output and may be rebuilt.
- `Papers/`, `External Papers/`, `Topics/`, `Concepts/`, and `Research Questions/` are the maintained wiki.
- Never expose, print, index, or copy `.env` or API credentials.
- DOI values are not rendered in notes, indexes, or answers.

## Answering questions

1. Treat the wiki as a closed corpus unless the user explicitly requests web research.
2. Run the `wiki-query` skill before answering corpus questions. For comparisons or historical development, also use `compare-papers` or `trace-lineage`.
3. Cite wiki notes with `[[Papers/<id>|Title]]` and cite the source locator as section/page when available.
4. Distinguish a paper author's claim from a cross-paper wiki inference.
5. If retrieved evidence is insufficient or contradictory, say so. Never fill gaps from memory.
6. Do not modify paper notes during ordinary Q&A. Use `save-insight` and obtain confirmation before filing an answer.

## Maintaining notes

- Paper filenames are stable IDs and must never be renamed to titles.
- Generated relation sections are owned by `.llm-wiki/relations.jsonl`; do not hand-edit them.
- Every paper must link to at least one topic or concept, but unsupported paper-to-paper links are forbidden.
- Before sync or bulk changes, show a dry-run summary. Run `wiki-lint` after changes.


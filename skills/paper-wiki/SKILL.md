---
name: paper-wiki
description: Build or maintain an evidence-grounded Obsidian paper wiki, including PDF ingestion, citation-lineage discovery, field surveys, incremental updates, quality checks, and Quartz/GitHub Pages publishing. Use for literature knowledge bases and research-topic wikis; do not use merely to summarize one paper without maintaining a wiki.
metadata:
  short-description: Build evidence-grounded Obsidian literature wikis
---

# Paper Wiki

Build a persistent, compounding research artifact rather than a chat-only RAG collection. The editable Obsidian Vault is the source of truth; a static site is a derived publication.

## Load only the guidance needed

- Read [references/karpathy-pattern.md](references/karpathy-pattern.md) when explaining or instantiating the LLM Wiki pattern.
- Read [references/vault-design.md](references/vault-design.md) when initializing a Vault, choosing its schema, or restructuring a messy one.
- Read [references/paper-ingestion.md](references/paper-ingestion.md) before parsing or summarizing papers, especially when MinerU or another PDF parser is involved.
- Read [references/literature-discovery.md](references/literature-discovery.md) when finding seminal work, nearest related work, forward citations, or hidden research lineages.
- Read [references/survey-writing.md](references/survey-writing.md) before writing or substantially revising a literature review.
- Read [references/obsidian-compatibility.md](references/obsidian-compatibility.md) before bulk-generating Markdown, tables, formulas, callouts, or links.
- Read [references/maintenance.md](references/maintenance.md) when adding papers or synchronizing an existing corpus.
- Read [references/publishing.md](references/publishing.md) when publishing the Vault with Quartz or another static-site generator.

## Operating contract

1. Inspect the existing Vault, local instructions, corpus manifest, and dirty Git state before deciding what to change. Preserve established stable IDs and human edits.
2. Agree on the corpus boundary and deliverables. Before bulk ingestion or structural migration, show a dry-run summary with counts, planned files, exclusions, and any paid/external API use.
3. Keep raw sources immutable. Generated parser output is reproducible cache; maintained Markdown and an auditable relation ledger are durable knowledge.
4. Every factual claim in a paper card must trace to the paper with a physical PDF page and, when available, a section and short source quote. Separate `paper_authors` claims from `wiki_inference` comparisons.
5. Use stable paper IDs as filenames. Titles, aliases, author names, institution names, model names, and quoted evidence stay in the source language; explanatory prose follows the Vault language.
6. Do not create paper-to-paper links merely to avoid orphan pages. A paper must join at least one topic, but semantic relations require evidence from both sides or explicit citation/experimental comparison.
7. Do not build embeddings or a vector database by default. Navigate with the maintained index, frontmatter, backlinks, citation graph, `rg`, and optional lexical/BM25 search. Add embeddings only if a later user explicitly requests them.
8. Prefer one strong topic page over many one-paper concept pages. Promote a concept to its own page only when it is a reusable hub, usually supported by at least three papers or repeated user questions.
9. Treat broad synthesis as a maintained product: integrate new evidence into topic pages and reviews, record contradictions, and update coverage ledgers. Do not append disconnected summaries.
10. Run format lint, link/coverage checks, and a static build after material changes. Inspect representative pages in both Obsidian and the published renderer.

## Default modes

### Initialize

Use the minimal structure and schemas in `vault-design.md`. Create only folders justified by actual content. Record source scope, naming rules, evidence rules, and maintenance behavior in the Vault's `AGENTS.md`.

### Ingest

Parse the PDF through a replaceable parser adapter, create or update the card, discover high-value backward and forward links, integrate the paper into topics and reviews, update the manifest/log, then lint. Parser success is not evidence success: audit page localization and visually check pages containing dense tables or formulas.

### Survey

Build a thesis, taxonomy, and evidence ledger before prose. Explain the field to a newcomer, organize papers by research problem and design tradeoff, compare only compatible experiments, and ensure every in-scope paper is linked without turning the review into a catalog.

### Maintain

Use the incremental checklist in `maintenance.md`. Recompute only affected pages and relations. Preserve manual prose unless new evidence requires a revision; state what changed and why.

### Publish

Publish a sanitized copy, never the working Vault blindly. Exclude credentials, PDFs, parser/cache artifacts, private notes, and local workspace state. Rewrite local evidence links to public paper URLs and verify deep links, search, backlinks, tables, formulas, and mobile layout after deployment.

## Completion checks

- Corpus manifest count, paper-card count, survey coverage, and built-page count agree.
- Required card sections and author–affiliation handling pass schema checks.
- Claims, comparisons, and accepted relations have locatable evidence.
- No broken or asymmetric generated links; no unsupported relation is presented as fact.
- Obsidian table aliases use escaped pipes, math delimiters balance, and representative formulas render.
- Re-running ingestion is idempotent and does not duplicate pages, log entries, relations, or paid API work.
- Git contains no credentials, raw PDFs, parser output, caches, or generated static output.

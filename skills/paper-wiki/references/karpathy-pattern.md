# Karpathy's LLM Wiki pattern

## Core idea

Conventional document RAG retrieves raw chunks and reconstructs an answer from scratch on every query. An LLM Wiki instead inserts a durable, structured Markdown layer between the user and raw sources. When a source arrives, the agent reads it once, extracts knowledge, and integrates that knowledge into existing pages. Cross-references, contradictions, comparisons, and topic synthesis persist and improve with every ingest and useful question.

The unit of value is therefore not an answer but a **maintained, compounding artifact**. Obsidian acts as the IDE, the agent acts as the programmer/maintainer, and the wiki acts as the codebase.

## Three layers

1. **Raw sources** are curated and immutable. Papers, articles, images, and datasets remain the source of truth.
2. **Wiki pages** are agent-maintained Markdown: source summaries, topic pages, comparisons, entity/concept pages when warranted, and evolving reviews.
3. **Schema/instructions** (`AGENTS.md` or equivalent) define structure, naming, evidence, ingest, query, and lint behavior. Humans and agents refine this contract as the domain evolves.

## Three recurring operations

- **Ingest:** summarize a new source, update the index and log, and revise every affected topic or synthesis page. One source may legitimately touch many maintained pages.
- **Query:** search the wiki first, synthesize an evidenced answer, and—with user confirmation—save durable comparisons or insights back into the wiki instead of losing them in chat history.
- **Lint:** find contradictions, stale claims, missing cross-references, orphans, weak topic coverage, and unanswered questions; propose sources or investigations that would close real gaps.

## Index and log

- The index is content-oriented: links, one-line scopes, dates, and coverage make moderate-sized wikis navigable without vector infrastructure.
- The log is chronological and append-only. Consistent headings such as `## [YYYY-MM-DD] ingest | Title` make it easy for humans and simple command-line tools to inspect recent work.

## Division of labor

The human curates sources, selects priorities, asks consequential questions, and reviews judgment calls. The agent handles extraction, filing, cross-linking, consistency, and bookkeeping. This addresses the traditional failure mode of personal wikis: maintenance cost grows faster than perceived value.

## What is optional

Specific folders, plugins, search engines, images, and output formats are implementation choices, not the pattern itself. Start with Markdown, an index, a log, and a disciplined schema. Add tooling only after an observed need. In particular, a paper wiki can remain effective with lexical search and citation links; embeddings are not required.


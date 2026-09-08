# Finding seminal, closest, and subsequent work

## Start from citation roles, not raw counts

For each paper, read the introduction, related work, method comparison, and experimental baselines. Classify backward citations by role:

- seminal problem or architecture;
- direct predecessor whose limitation motivates the paper;
- borrowed mechanism or theory;
- benchmark/dataset/evaluation protocol;
- strongest contemporary baseline;
- competing or contradictory approach.

Repeated references across several core papers are strong candidates, but repetition alone is not proof of conceptual importance. Record the exact passage that establishes each role.

## Forward citations

Resolve the paper to stable identifiers, then query a current scholarly graph such as OpenAlex or Semantic Scholar. Their API shapes change; inspect current official documentation rather than hard-coding undocumented fields. Useful patterns include:

- Semantic Scholar Graph API paper references/citations for `ARXIV:<id>`, DOI, or corpus ID.
- OpenAlex work resolution by DOI/arXiv ID followed by works that cite the resolved OpenAlex work ID.
- arXiv title/author/category searches for very recent work not yet present in citation graphs.
- Venue proceedings and author pages as verification sources.

Google Scholar can be a manual verification surface, but do not automate scraping that violates its terms. Deduplicate preprint, workshop, and published versions before ranking candidates.

## Candidate ranking without embeddings

Use a transparent evidence table rather than a vector score. Favor papers that satisfy several of these signals:

- directly cited as a predecessor, extension, or baseline;
- cited by multiple in-scope papers in the same role;
- shares the same research question and a discriminative mechanism;
- uses comparable datasets, budgets, and metrics;
- is a forward citation that materially extends, challenges, or audits the seed paper;
- anchors a highly connected co-citation/bibliographic-coupling cluster;
- is a survey, benchmark, or theory paper that explains the field's vocabulary;
- is a negative result or counterexample that changes the synthesis.

Citation count is one signal for historical authority, not a substitute for relevance. Normalize expectations by year and field. A recent low-citation paper can be the closest work; a famous paper can be peripheral.

## Citation frontier and stopping rule

Avoid unlimited snowballing. Maintain three sets:

1. **Core corpus:** papers the user explicitly wants fully summarized.
2. **Context set:** seminal predecessors, closest alternatives, and high-value forward citations needed to understand the core.
3. **Watchlist:** plausible candidates not yet important enough to ingest.

Create lightweight cards for context papers first. Promote one to a full card when it is repeatedly central, carries a key claim used in the review, or becomes necessary for a comparison. Stop expanding a branch when new candidates only repeat an already-covered method/problem, lack accessible evidence, or do not change the taxonomy, evidence, or open questions.

## Relation verification

Candidate recall may use citation edges, shared frontmatter, keyword/BM25 search, `rg`, common datasets, co-citation, and bibliographic coupling. The agent then verifies a typed relation with evidence.

Useful relation types include `extends`, `predecessor_of`, `addresses_same_problem`, `uses_same_mechanism`, `alternative_to`, `supports`, `contradicts`, `shares_bottleneck`, `applies_to`, `transfers_idea_from`, and `compares_with`.

Directional relations require explicit lineage evidence, not chronology. Symmetric similarity requires a specific common problem/mechanism, not “both use Transformers.” Store evidence from both papers, direction, rationale, confidence, and review status. Low-confidence links go to a review queue and must not appear as established prose.

## Finding a field's classics

Build a final reading list with distinct labels rather than one ranking:

- foundational idea;
- canonical architecture/method;
- authoritative survey or theory;
- standard benchmark/evaluation;
- representative modern scaling result;
- influential critique or negative result.

Explain why each item is on the list. If live citation counts were not retrieved, say that the selection reflects corpus centrality and field role rather than current citation rank.


# Incremental maintenance

## Add or update a paper

Before changes, identify the stable paper ID, whether it is new or a new version, and which generated/human sections are owned by automation. Show a dry-run for batch work.

For each paper:

1. Update the corpus catalog and `.wiki/manifest.json`; deduplicate arXiv, OpenReview, DOI, and published variants.
2. Download the immutable PDF and record URL, version, hash, and retrieval date.
3. Parse only when PDF hash or parser version changed. Preserve raw parser output and canonical normalized output in ignored cache.
4. Generate/repair the structured card and run evidence audit.
5. Render `Papers/<stable-id>.md` without overwriting unrelated human prose.
6. Add the paper to one or more existing topic pages; create a new topic only when the scope is genuinely new.
7. Refresh citation candidates and relation records only for the new/changed paper and its immediate neighbors.
8. Update affected review claims, comparison tables, insight bullets, open questions, and the coverage ledger. Do not rewrite the entire review if conclusions did not change.
9. Update home/index counts and append one log entry.
10. Run schema, evidence, link, Obsidian syntax, review-coverage, and static-build checks.

## Version updates

Treat a new arXiv version as the same paper ID. Compare hashes and source metadata, then identify changed sections before regeneration. Revalidate every quote/page locator used by the card, relations, topics, and reviews; page numbers often shift. Record material claim/result changes in the log.

## Removal and scope changes

Do not delete a card merely because the upstream list changed. Mark it out-of-scope or archived, remove it from active synthesis only after user intent is clear, and repair inbound links. Raw source deletion is a separate destructive action.

## Idempotency and caching

Cache keys should include paper ID, PDF hash, parser name/version, extraction schema version, and prompt/schema version. Do not include authorization headers. Re-running with identical inputs must not repeat download, MinerU, or LLM charges and must not duplicate logs or relations.

## Health checks

- manifest/card/source count mismatches;
- missing required sections or author rows;
- evidence quotes not present on declared physical pages;
- broken links, duplicate stable IDs, case-colliding files, or orphan topics;
- unsupported or asymmetric relation displays;
- survey papers missing from the coverage ledger;
- stale synthesis after newer evidence;
- secrets, PDFs, caches, workspace state, or static output staged in Git;
- Quartz build count and deployed deep-link failures.


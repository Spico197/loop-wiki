# Paper ingestion and PDF parsing

## Ingestion outcome

An ingest is complete only when the paper is parsed, summarized with verified evidence, connected to the topic map, reflected in affected synthesis, registered in the manifest/log, and linted. Saving a PDF or producing a standalone summary is not integration.

## Replaceable parser contract

Do not couple cards to MinerU's response format. Define a `PaperParser` interface that accepts a paper record and local PDF and returns a canonical document:

```json
{
  "schema_version": 1,
  "document_id": "stable-id",
  "metadata": {
    "title": "...",
    "authors": ["..."],
    "source_url": "...",
    "pdf_sha256": "..."
  },
  "pages": [
    {
      "page": 1,
      "printed_page": null,
      "blocks": [
        {"type": "text|title|table|equation|image", "text": "...", "bbox": [0,0,0,0]}
      ],
      "text": "...",
      "native_text": "..."
    }
  ],
  "markdown": "...",
  "parser": {"name": "mineru", "version": "...", "raw_output": "..."}
}
```

All downstream extraction consumes this schema. Implement fallback adapters such as PyMuPDF, GROBID, Marker, Docling, or `pdftotext` without changing the card generator.

## MinerU API flow

API contracts can change, so check the current MinerU documentation before implementing a new adapter. A known v4 flow is:

1. Read `MINERU_API_KEY` from process environment at runtime. Never print it, serialize it, put it in prompts, or include it in cache keys.
2. Submit a public PDF URL to `POST https://mineru.net/api/v4/extract/task` with bearer authentication. A typical payload is:

```json
{
  "url": "https://arxiv.org/pdf/2502.05171",
  "model_version": "vlm",
  "enable_formula": true,
  "enable_table": true,
  "language": "en",
  "data_id": "2502.05171"
}
```

3. Save the returned `task_id`, then poll `GET /api/v4/extract/task/{task_id}` at a respectful interval until `state` is `done` or `failed`. Use a bounded timeout, exponential retry for network/429/5xx errors, and honor `Retry-After`.
4. Download `full_zip_url`, verify it is a valid archive, and extract only into a paper-specific cache directory. Reject unsafe archive paths before extraction.
5. Parse `full.md` and `*content_list.json`. Convert zero-based `page_idx` to physical PDF pages, retain block type, text/table/equation content, bounding box, and figure/caption references.
6. Archive the raw response and record parser/model version plus PDF SHA-256. Reuse it when the same hash and parser version recur; a rerun must not create another paid task.

If the PDF is private or the current API requires upload URLs, use MinerU's documented batch-upload flow instead of inventing an endpoint. Sending the complete PDF to MinerU is allowed only when the user's scope and data policy permit it.

## Page-localization backstop

Rich layout parsers sometimes merge a block across physical pages and assign it to the first page. Independently extract each native PDF page with PyMuPDF and store it as `native_text`. Evidence verification should accept a quote only when it matches the declared physical page in either canonical block text or native text. Repair off-by-one page assignments by exact normalized matching before fuzzy matching.

Physical PDF page is the link target (`#page=N`). Printed page labels may be recorded separately but must not replace the physical locator.

## Evidence-first card generation

Extract a structured card before rendering Markdown. For every factual field use an evidence object:

```json
{
  "text": "中文归纳",
  "claim_origin": "paper_authors",
  "evidence": {"page": 6, "section": "4.2", "quote": "Exact short source sentence"}
}
```

Use `claim_origin: wiki_inference` only for a comparison derived from multiple verified sources. An advantage also needs a basis such as `claimed` or `demonstrated`.

Perform a second evidence audit after generation:

- Validate required fields and every author row.
- Verify quotes against declared pages.
- Confirm numbers include their experimental context.
- Check that “better”, “efficient”, and “scales” specify the baseline and budget.
- Reject author/institution guesses and uncited related-work criticism.
- Render representative formula/table pages to images when extraction looks suspicious.

## Failure behavior

- MinerU failure may fall back to a text-layer parser; record the fallback visibly in system metadata.
- Scanned or image-heavy PDFs require OCR or manual review.
- If formulas/tables cannot be reconstructed reliably, summarize their role and cite the page; do not fabricate LaTeX or cells.
- Put failed items in a retry queue with reason and last attempt. Continue independent papers, then report the unresolved set.


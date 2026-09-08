# Obsidian and Markdown compatibility

## Wikilinks in tables

Markdown table parsers treat an unescaped pipe as a cell boundary even inside a Wikilink. This breaks the first columns and the link:

```markdown
| Paper | Result |
|---|---|
| [[Papers/1234.56789|Model Name]] | ... |   <!-- broken -->
```

Use an escaped alias pipe inside table rows:

```markdown
| [[Papers/1234.56789\|Model Name]] | ... |
```

The same applies to embeds such as `![[figure.png\|500]]`. Outside tables, use the normal unescaped form `[[Papers/1234.56789|Model Name]]`.

## Table rules

- Keep a blank line before a table and include a valid separator row.
- A table row must remain one physical line. Use `<br>` sparingly; move long evidence and multi-paragraph explanations below the table.
- Escape literal pipes in cell text. In math, prefer `\mid`, `\vert`, or `\lVert` rather than a raw `|`.
- Do not put display math, nested lists, callouts, or fenced code blocks in a Markdown table.
- Very wide tables need horizontal-scroll CSS in the static site. Provide a prose summary for mobile readers.

## Math

- Inline math: `$x_{t+1}=F(x_t)$`.
- Display math: put `$$` on their own lines with a blank line around the block.
- Do not escape delimiters as `\$...\$` unless the page should show literal dollar signs.
- Do not splice extracted LaTeX blindly into prose. Normalize broken line wraps, unmatched braces, doubled escapes, `\tag`, and unsupported macros.
- Keep long equations out of callout titles. In callout bodies, every Markdown source line must retain the `>` prefix or the block may terminate.

## Frontmatter

- Use valid YAML, spaces rather than tabs, and quote strings containing `:`, `#`, brackets, or leading special characters.
- Prefer YAML lists over comma-separated pseudo-lists.
- Keep dates ISO-formatted and stable IDs as quoted strings so leading zeros or dotted IDs are not coerced.
- Do not put secrets, local absolute paths, or private parser/cache locations in publishable frontmatter.

## Links and filenames

- Keep paper filenames as safe stable IDs. Put full titles in `title` and `aliases`.
- Avoid filename characters that differ across platforms (`:`, `?`, `*`, `<`, `>`, `|`, quotes) and avoid case-only duplicates.
- URL-encode parentheses or other problematic characters in standard Markdown URLs when a renderer truncates them.
- Local evidence links may use `[[Sources/PDF/id.pdf#page=N|p.N]]`; the publication pipeline must rewrite them to public paper URLs.
- Obsidian Bases (`.base`) require static-renderer support. If the site generator lacks it, materialize a Markdown fallback page.

## Generated sections

Mark deterministic sections with stable comments, for example:

```markdown
<!-- PAPER-WIKI:RELATIONS:START -->
...
<!-- PAPER-WIKI:RELATIONS:END -->
```

Replace only the owned span. Never regenerate an entire note when a small owned block changes.

## Verification

Run:

```bash
python3 <skill>/scripts/lint_obsidian.py <vault>
```

Then open representative pages in Obsidian and the static renderer: one long paper card, one wide table, one equation-heavy page, one callout, and one review containing many links. A successful Markdown parser alone does not prove correct visual rendering.


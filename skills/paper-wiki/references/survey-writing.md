# Writing an accessible, connected literature review

## Plan the argument before the inventory

Start with a one-paragraph thesis: what changed in the field, which tension organizes it, and what a newcomer should understand after reading. Then build:

1. scope and terminology;
2. historical sources of the problem;
3. a taxonomy based on research questions or design choices;
4. evidence across comparable experimental settings;
5. consensus, setting-dependent findings, and contradictions;
6. practical/common-sense guidance;
7. unresolved questions and a curated reading path.

Do not use one subsection per paper. Within each section, let several papers advance one argument: predecessor → limitation → alternative solutions → evidence → remaining tension.

## Make it readable for newcomers

- Define the task and baseline before naming method families.
- Introduce one new axis at a time and give an intuitive example before notation.
- Explain why an experimental choice matters: matching parameters is different from matching FLOPs, tokens, latency, memory, or KV cache.
- Distinguish architecture, training objective, inference policy, and systems optimization.
- State the boundary of every “insight”; do not universalize a result from a synthetic or single-scale setting.
- Use bullet points for consolidated insights, common failure modes, and open questions—not as a substitute for narrative.

## Coverage without paper listing

Maintain a coverage ledger with paper ID, assigned theme, and at least one planned citation location. Every in-scope paper must contribute to a claim, comparison, counterexample, timeline, table, or annotated reading list. A compact appendix may map all papers to themes, but the main text must remain thematic.

Run `python3 <skill>/scripts/check_review_coverage.py <vault> <review.md>` before completion. A paper title merely appearing as plain text does not count; it needs a working Wikilink.

## Citation style in Obsidian

Use author–year prose while making either the author–year or work name clickable:

```markdown
[[Papers/2606.04438|Chen et al. (2026)]] 认为，在严格匹配参数与计算预算后，循环 MoE 的优势会随规模扩大。

这一结果提示容量与迭代深度需要联合设计（[[Papers/2606.04438|Chen et al., 2026]]；[[Papers/2607.16051|Gao et al., 2026]]）。

[[Papers/2510.25741|Ouro]] 将循环深度视为独立的 scaling axis（[[Papers/2510.25741|Zhu et al., 2025]]）。
```

For two authors, use both names consistently; for three or more, use `et al.`. Use the paper's publication/preprint year consistently. Multiple parenthetical citations should use a consistent order, normally chronological and then alphabetical. Do not write a bare title with no link or reference when attributing a claim.

Inside a Markdown table, escape the Wikilink alias pipe: `[[Papers/2606.04438\|LoopMoE]]`.

## Comparisons and experiment synthesis

Before stating that one method is better, align:

- model size and active/total parameters;
- training tokens/data and optimization budget;
- train and inference FLOPs;
- number of loop/recurrent steps;
- context length, KV cache, latency, and hardware when systems claims are involved;
- dataset split, metric, and evaluation protocol.

If settings differ, label the comparison “not controlled” and describe the trend rather than inventing a ranking. Tables should include a `Comparability` or `Budget matched?` column.

## Figures and equations

Use a figure only when it reveals structure that prose cannot: taxonomy, method lineage, data flow, or a tradeoff. Redraw conceptual schematics from verified facts and cite the supporting papers. Reuse a source figure only when license/permission allows it and include paper/page attribution. Never fabricate performance plots.

For equation-heavy comparisons, define notation outside the table and keep formulas short. A useful linear-attention table might compare:

| Family | Update form | Recurrent form | State size | Normalization |
|---|---|---|---|---|
| Method A | `$S_t = S_{t-1} + k_t v_t^\top$` | `$y_t = q_t^\top S_t$` | `$O(d^2)$` | denominator / gate |

In an Obsidian source table, escape any Wikilink alias pipe and avoid literal math `|`; prefer `\mid` or `\lVert\cdot\rVert` where appropriate. Put long derivations in display math below the table.

## Insight section

Useful review insights are conditional and decision-oriented, for example:

- **Compute:** extra recurrent depth helps only while state updates continue to make task-relevant progress.
- **Capacity:** parameter sharing can improve compute efficiency while reducing independent knowledge capacity; memory or experts may compensate.
- **Training–inference alignment:** deploying more steps than training exposed is a depth-extrapolation claim, not a free default.
- **Evaluation:** parameter matching alone is insufficient when FLOPs, tokens, cache, or latency differ.

Each bullet should cite multiple supporting or conflicting papers and state where the evidence does not generalize.

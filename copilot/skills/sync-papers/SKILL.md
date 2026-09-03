---
name: sync-papers
description: 检查 Awesome-Loop-Models 上游变化并以可审核方式增量入库。
---

# Sync Papers

1. 先运行 `.venv/bin/python -m llmwiki sync --dry-run`，向用户展示当前和远端 commit。
2. 只有用户确认后才运行 `.venv/bin/python -m llmwiki sync`。
3. 对新增 ID 先展示清单，再经确认运行 `llmwiki ingest --ids <逗号分隔ID>`。
4. 入库后依次运行 `llmwiki index`、`llmwiki relations`、`llmwiki dashboard` 和 `llmwiki lint`。
5. 任何失败都保留原有页面和索引，并报告 `.llm-wiki/failures.jsonl` 中的对应阶段。


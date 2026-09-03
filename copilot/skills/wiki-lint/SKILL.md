---
name: wiki-lint
description: 检查论文卡片、PDF、证据、链接、关系一致性和密钥泄漏。
---

# Wiki Lint

1. 运行 `.venv/bin/python -m llmwiki lint`；全量完成后可使用 `--all`。
2. 按缺失文件、卡片结构、证据、关系、孤立页面和安全问题分组解释输出。
3. 默认只报告，不自动重跑付费 API，也不删除任何文件。


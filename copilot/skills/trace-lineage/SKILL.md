---
name: trace-lineage
description: 追踪 Loop Models 的方法演化、隐含前身、分叉、争议和开放问题。
---

# Trace Lineage

1. 针对主题运行 `wiki-query`，读取相关 Topic/Concept 页面及高相关论文卡片。
2. 读取 `.llm-wiki/relations.jsonl` 中涉及这些论文的 accepted 关系。
3. 按时间组织为“前身 → 瓶颈 → 方法变化 → 证据 → 未解决问题”，不要只按引用次数排列。
4. 把明确引用关系与语义/机制推断分开标注；推断必须能指出两端证据。
5. 输出 Mermaid 时节点使用短标签，同时在正文给出完整论文链接。


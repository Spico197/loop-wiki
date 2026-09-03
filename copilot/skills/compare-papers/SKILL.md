---
name: compare-papers
description: 比较两篇或多篇 Loop Models 论文的问题、方法、优势、实验和局限。
---

# Compare Papers

1. 对比较问题运行 `wiki-query`，并读取用户指定的所有 `Papers/<id>.md`。
2. 输出紧凑表格，固定比较：研究问题、循环机制、训练方式、推理计算、实验条件、相对优势、局限。
3. 每一行都引用对应论文；不能把一篇论文的证据归给另一篇。
4. 只有关系清单或双方原文支持时，才使用“extends”“contradicts”等强关系词。
5. 默认只读，不把比较结果写回 Wiki。


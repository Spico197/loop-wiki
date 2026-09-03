---
name: wiki-query
description: 在 Loop Models Wiki 中进行闭库混合检索并返回带论文和页码定位的证据。
---

# Wiki Query

1. 在 Vault 根目录执行 `.venv/bin/python -m llmwiki query "<用户问题>"`。
2. 阅读返回的最多 8 个证据片段；必要时打开对应 `Papers/<id>.md` 补充上下文。
3. 只依据检索证据回答，使用 `[[Papers/<id>|标题]]` 和页码引用。
4. 明确区分作者主张、实验结果和 Wiki 推断；证据不足时说明不足。
5. 本技能是只读的，不修改任何页面。


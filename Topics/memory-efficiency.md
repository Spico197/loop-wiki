---
type: topic
topic: memory-efficiency
---

# memory-efficiency

## 论文时间线

- 2019 · [[Papers/1909.01377|Deep Equilibrium Models]]
- 2020 · [[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 2026 · [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 2026 · [[Papers/2604.21254|Hyperloop Transformers]]
- 2026 · [[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 2026 · [[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 2026 · [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 2026 · [[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 2026 · [[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 2026 · [[Papers/2607.16051|Loop the Loopies!]]
- 2026 · [[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 2026 · [[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]

## 已验证的论文关系

- [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]] — `uses_same_mechanism` → [[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]：两篇论文都使用权重共享的循环Transformer块进行迭代潜在推理，并研究自适应计算或深度外推。具体机制包括：权重共享的循环块、训练时随机采样循环深度、推理时自适应停止或深度扩展。这些是共享的有辨识度的具体机制。
- [[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]] — `uses_same_mechanism` → [[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]：两篇论文都研究循环Transformer，并采用前奏-共享-尾声架构或类似的分阶段循环设计，以解耦深度与参数。2608.04879使用单块循环ViT，2608.15062使用前奏-共享-尾声架构，两者共享'共享块循环'这一具体机制。

## 研究问题

详见 [[Research Questions/memory-efficiency|memory-efficiency 研究问题]]。

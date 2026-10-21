---
type: topic
topic: shifted-parallel
---

# shifted-parallel

## 论文时间线

- 2025 · [[Papers/2510.24824|Parallel Loop Transformer for Efficient Test-Time Computation Scaling]]
- 2026 · [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 2026 · [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 2026 · [[Papers/2608.08888|Full-bandwidth transformer]]
- 2026 · [[Papers/2609.03807|Free Pause Tokens]]
- 2026 · [[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 2026 · [[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]
- 2026 · [[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 2026 · [[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 2026 · [[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]

## 已验证的论文关系

- [[Papers/2510.24824|Parallel Loop Transformer for Efficient Test-Time Computation Scaling]] — `predecessor_of` → [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]：2606.18023 明确以 PLT（2510.24824）为研究对象，分析其循环数选择问题，并引用 PLT 的 CLP 机制作为核心效率机制。2606.18023 是后续工作，直接建立在 PLT 之上。
- [[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]] — `addresses_same_problem` → [[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]：两篇论文都针对循环语言模型解码延迟高的问题，且都采用自推测解码/流水线推测来加速；WFD 明确批评 draft-then-verify 的草稿与验证交替阶段，LoopAhead 则批评 LoopSpec 的流水线自推测仍受前驱深度限制。二者研究问题高度一致：如何在不损失输出的前提下并行化循环模型的推测解码。

## 研究问题

详见 [[Research Questions/shifted-parallel|shifted-parallel 研究问题]]。

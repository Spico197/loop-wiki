---
type: topic
topic: partial-adapter
---

# partial-adapter

## 论文时间线

- 2021 · [[Papers/2012.04124|Parameter Efficient Multimodal Transformers for Video Representation Learning]]
- 2025 · [[Papers/2410.01405|On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding]]
- 2025 · [[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 2026 · [[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 2026 · [[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 2026 · [[Papers/2605.03999|RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction]]
- 2026 · [[Papers/2605.16343|LoopQ: Quantization for Recursive Transformers]]
- 2026 · [[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 2026 · [[Papers/2606.31796|CHERRY: Compressed Hierarchical Experts with Recurrent Representational Yield]]
- 2026 · [[Papers/2609.03216|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]]
- 2026 · [[Papers/2609.11516|LoopVAE: Recurrent Depth Across Scales for Visual Tokenization]]
- 2026 · [[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]]
- 2026 · [[Papers/2609.35751|How to Loop MoE: Flatten the Experts, Untie the Attention]]
- 2026 · [[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]
- 2026 · [[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 2026 · [[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 2026 · [[Papers/2610.12582|One Model to Loop Them All: Elastic Latent Recurrence for Language Models]]
- 2026 · [[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 2026 · [[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]

## 已验证的论文关系

- [[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]] — `alternative_to` → [[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]：两篇论文都针对循环Transformer中动态深度控制的问题，但采用不同方法：TaH通过神经决策器选择性跳过潜在迭代，而LoopFormer通过时间与步长条件化使模型适应不同预算。它们互为替代方案。
- [[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]] — `uses_same_mechanism` → [[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]：两篇论文都采用深度/循环步条件化机制来调制共享循环 Transformer 块：LoopFormer 以归一化时间 t 和步长 Δt 生成调制信号，LARM 以 FiLM 深度条件根据绝对循环深度调节循环更新。二者共享“用循环深度条件化共享块以在不同深度实现不同变换”这一具体机制。

## 研究问题

详见 [[Research Questions/partial-adapter|partial-adapter 研究问题]]。

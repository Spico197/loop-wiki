---
type: topic
topic: vision
---

# vision

## 论文时间线

- 2020 · [[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 2026 · [[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 2026 · [[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 2026 · [[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 2026 · [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 2026 · [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 2026 · [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 2026 · [[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 2026 · [[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 2026 · [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 2026 · [[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 2026 · [[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 2026 · [[Papers/2608.20524|Frozen CLIP Priors for Robust Self-Supervised Poisson Inverse Problems]]

## 已验证的论文关系

- [[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]] — `uses_same_mechanism` → [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]：两篇论文都使用共享权重的循环 Transformer 块，通过重复应用同一模块来替代深层独立参数，并支持推理时可变循环次数。2604.09168 在视觉生成中使用循环块和 ILSD 训练；2605.30215 在多视图重建中使用循环块和可变 K 训练。两者共享“权重共享循环块”这一具体机制，且都强调参数效率和推理时计算可调。
- [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]] — `uses_same_mechanism` → [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]：两篇论文都使用深度平衡模型（DEQ）和固定点迭代机制，并采用无雅可比反向传播（JFB）进行训练。2605.19705 提出 i-DEQ 用于图像复原，2605.31215 提出 FP-MGM 用于掩码生成。两者共享 DEQ 的核心机制和训练技术，但应用领域不同。
- [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]] — `uses_same_mechanism` → [[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]：两篇论文都研究循环Transformer架构，具体采用共享权重的循环块（looped block）在深度上迭代，并探讨其与独立参数化深度的对比。2605.30215提出DéjàView，使用共享循环块进行多视图重建；2608.04879固定bViT架构，研究循环视觉Transformer的训练和推理范式。两者共享'共享权重循环块'这一具体机制，且都涉及与独立参数化深度的比较。

## 研究问题

详见 [[Research Questions/vision|vision 研究问题]]。

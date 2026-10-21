---
type: topic
topic: sampled-train
---

# sampled-train

## 论文时间线

- 2022 · [[Papers/2202.05826|End-to-end Algorithm Synthesis with Recurrent Networks: Extrapolation without Overthinking]]
- 2024 · [[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 2025 · [[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 2025 · [[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 2025 · [[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 2026 · [[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 2026 · [[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 2026 · [[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 2026 · [[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 2026 · [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 2026 · [[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 2026 · [[Papers/2609.19107|How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents]]
- 2026 · [[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 2026 · [[Papers/2610.05538|LiFT: Loop Flow Transformers]]
- 2026 · [[Papers/2610.12448|One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts]]
- 2026 · [[Papers/2610.12582|One Model to Loop Them All: Elastic Latent Recurrence for Language Models]]
- 2026 · [[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]]
- 2026 · [[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 2026 · [[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 2026 · [[Papers/2610.15218|Running Fewer Loops Removes Refusal Behaviour in Recurrent-Depth Language Models]]
- 2026 · [[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 2026 · [[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 2026 · [[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]

## 已验证的论文关系

- [[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]] — `uses_same_mechanism` → [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]：两篇论文都采用深度循环Transformer这一具体机制：2507.02199探测Huginn的深度循环架构（复用层增加每token计算深度），2605.30215将多视图重建显式化为单个共享循环Transformer块的K次递归应用。二者共享有辨识度的具体机制——在深度上重复应用共享Transformer块。
- [[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]] — `extends` → [[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]：2511.07384 明确以 2502.05171（Geiping et al. 2025）的深度循环 Transformer 为前作，指出其从零预训练且训练时使用大量循环迭代导致训练慢，并在此基础上提出将已有预训练非循环模型改造为深度循环模型，属于对前作方法的明确沿用与改进。
- [[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]] — `addresses_same_problem` → [[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]：两篇论文都研究循环语言模型在可变/扩展测试时计算预算下的潜在推理能力：LoopFormer提出预算条件化与捷径一致性训练以支持弹性深度，STARS提出谱半径正则化与随机循环采样以稳定测试时深度扩展，研究问题高度一致。
- [[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]] — `uses_same_mechanism` → [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]：两篇论文都使用共享权重的循环 Transformer 块，通过重复应用同一模块来替代深层独立参数，并支持推理时可变循环次数。2604.09168 在视觉生成中使用循环块和 ILSD 训练；2605.30215 在多视图重建中使用循环块和可变 K 训练。两者共享“权重共享循环块”这一具体机制，且都强调参数效率和推理时计算可调。
- [[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]] — `uses_same_mechanism` → [[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]：两篇论文都把共享 Transformer 核心循环多次作为推理深度预算，并采用无参数输入再注入（Eco-RNA 的输入投影 B 与 δ 注入、Tab-Loop 的 X0 再注入）以及跨深度训练。共享机制具体且有辨识度。
- [[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]] — `uses_same_mechanism` → [[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]：两篇论文都采用 prelude/共享循环核心/coda 的循环深度架构，并在训练时从 Poisson–lognormal 分布采样终端深度、使用截断反向传播；Eco-RNA 明确引用 Geiping et al. 与 Prairie et al. 的深度采样与截断反向传播做法，TTF 也采用同一配方。共享机制具体且有辨识度。

## 研究问题

详见 [[Research Questions/sampled-train|sampled-train 研究问题]]。

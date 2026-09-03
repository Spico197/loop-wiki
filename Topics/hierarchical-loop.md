---
type: topic
topic: hierarchical-loop
---

# hierarchical-loop

## 论文时间线

- 2025 · [[Papers/2506.21734|Hierarchical Reasoning Model]]
- 2026 · [[Papers/2602.11698|SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion]]
- 2026 · [[Papers/2603.05234|Recursive Inference Machines for Neural Reasoning]]
- 2026 · [[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 2026 · [[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 2026 · [[Papers/2604.17224|LASER: Low-Rank Activation SVD for Efficient Recursion]]
- 2026 · [[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 2026 · [[Papers/2605.19376|Generative Recursive Reasoning]]
- 2026 · [[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 2026 · [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 2026 · [[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 2026 · [[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 2026 · [[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 2026 · [[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 2026 · [[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 2026 · [[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 2026 · [[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 2026 · [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 2026 · [[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 2026 · [[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]

## 已验证的论文关系

- [[Papers/2506.21734|Hierarchical Reasoning Model]] — `predecessor_of` → [[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]：目标论文明确基于源论文的HRM架构，将其扩展到语言建模预训练，并针对语言建模进行了改进（如MagicNorm、任务完成目标等）。源论文提出HRM用于复杂推理任务，目标论文则将其应用于高效预训练，是直接的架构沿用和扩展。
- [[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]] — `addresses_same_problem` → [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]：两篇论文都研究HRM和TRM等循环推理模型中高层(H)和低层(L)状态的功能角色，并质疑将H视为全局、L视为局部的假设。2605.17811通过不对称输入注入研究共享权重模型中是否涌现不同角色，2605.20784通过交互局部性测量框架检验H和L更新的空间范围。两者都关注H/L状态的实际计算角色，而非仅凭标签假设。
- [[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]] — `predecessor_of` → [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]：2605.28919 提出分层循环推理模块（HRM）用于紧凑语言模型，2608.08113 明确引用HRM作为相关工作，指出其缺乏自然语言理解能力，并借鉴其递归推理思想，结合冻结LLM骨干解决语义鸿沟。

## 研究问题

详见 [[Research Questions/hierarchical-loop|hierarchical-loop 研究问题]]。

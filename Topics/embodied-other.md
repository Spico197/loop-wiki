---
type: topic
topic: embodied-other
---

# embodied-other

## 论文时间线

- 2025 · [[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 2026 · [[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 2026 · [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 2026 · [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]]
- 2026 · [[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 2026 · [[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 2026 · [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]]
- 2026 · [[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 2026 · [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 2026 · [[Papers/2606.18208|Looped World Models]]
- 2026 · [[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 2026 · [[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 2026 · [[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 2026 · [[Papers/2608.06727|bioMoR: Biology-Guided Mixture-of-Recursions for Effective Genomic Learning]]
- 2026 · [[Papers/2608.21207|Curriculum-Aware Interpolate-then-Refine: Learned Physiological Time-Series Imputation under Realistic Missingness]]
- 2026 · [[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]
- 2026 · [[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 2026 · [[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]]
- 2026 · [[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]
- 2026 · [[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 2026 · [[Papers/2609.37432|Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning]]
- 2026 · [[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]
- 2026 · [[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 2026 · [[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]

## 已验证的论文关系

- [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]] — `uses_same_mechanism` → [[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]：两篇论文都采用权重共享的递归模块在潜在空间进行迭代精炼，并配合截断时间反向传播（TBPTT）训练，使模型从任意初始化逐步精炼到稳定状态。这是有辨识度的具体机制共享，而非宽泛相似。
- [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]] — `uses_same_mechanism` → [[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]：两篇论文都采用共享权重的循环迭代细化机制：ITS-Mina 重复应用同一残差混合器堆栈 N 次，而 Looped SSMs 重复应用同一 SSM 块 L 次。两者都强调参数共享带来的参数效率，并都引用了 Universal Transformer 作为相关工作。
- [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]] — `uses_same_mechanism` → [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]：两篇论文都采用“权重共享的迭代细化”这一具体机制：ITS-Mina 将同一残差混合器堆栈重复应用 N 次以加深有效计算而不增加参数；MPCoT 对每个潜在假设用共享细化算子 F_theta 展开 K 步残差更新。两者共享可辨识的权重绑定迭代细化机制，而非仅宽泛的“循环/Transformer”相似。
- [[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]] — `uses_same_mechanism` → [[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]：两篇论文都探索了循环（looped）或递归（recursive）架构，通过重复使用同一层或块来提升参数效率。前者构建循环单层模型nanoTabPFN_looped，后者提出循环SSM。两者都利用深度循环（depth-recurrence）机制，但应用于不同模型（Transformer vs SSM）。共享的具体机制是深度循环。
- [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]] — `uses_same_mechanism` → [[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]：两篇论文都采用“共享递归模块多步精炼潜在状态 + 深度监督”的具体机制：MPCoT 对 M 条路径用共享细化算子 F_theta 做 K 步残差更新；RecRec 用共享递归模块 f_phi 做 n 步内循环更新潜在状态 z_t，并对每步偏好状态施加深度监督。二者共享权重共享递归精炼与逐步监督机制。

## 研究问题

详见 [[Research Questions/embodied-other|embodied-other 研究问题]]。

---
type: topic
topic: applications
---

# applications

## 论文时间线

- 2025 · [[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 2026 · [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 2026 · [[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 2026 · [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]]
- 2026 · [[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 2026 · [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 2026 · [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]]
- 2026 · [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 2026 · [[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 2026 · [[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 2026 · [[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 2026 · [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 2026 · [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]
- 2026 · [[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 2026 · [[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 2026 · [[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 2026 · [[Papers/2608.14856|BRAID: Learning Equilibrium Maps in Interdependent Security Games via Weight-Tied Iterative Graph Neural Networks]]
- 2026 · [[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 2026 · [[Papers/2608.20524|Frozen CLIP Priors for Robust Self-Supervised Poisson Inverse Problems]]
- 2026 · [[Papers/2608.21207|Curriculum-Aware Interpolate-then-Refine: Learned Physiological Time-Series Imputation under Realistic Missingness]]

## 已验证的论文关系

- [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]] — `uses_same_mechanism` → [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]：两篇论文都使用固定点方程作为核心机制：ANIE 将 fMRI 信号建模为固定点方程 T(u)+u_lat=u，HamEvo 将哈密顿量预测建模为学习 SCF 单步更新的不动点。两者都通过迭代求解固定点来获得最终结果，且都使用神经网络参数化的算子。
- [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]] — `uses_same_mechanism` → [[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]：两篇论文都使用共享的循环 Transformer 块，将深度迭代显式化，并将循环步数作为测试时计算旋钮。DéjàView 用于多视图 3D 重建，LARM 用于语音识别，但核心机制相同：共享块重复应用，步数可变，且都通过时间条件化（如时间区间或时钟嵌入）控制块更新。

## 研究问题

详见 [[Research Questions/applications|applications 研究问题]]。

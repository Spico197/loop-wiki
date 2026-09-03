---
type: topic
topic: analysis
---

# analysis

## 论文时间线

- 2023 · [[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 2025 · [[Papers/2410.01405|On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding]]
- 2025 · [[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 2025 · [[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 2025 · [[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 2026 · [[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 2026 · [[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]]
- 2026 · [[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 2026 · [[Papers/2604.07822|Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers]]
- 2026 · [[Papers/2604.09870|Relational Preference Encoding in Looped Transformer Internal States]]
- 2026 · [[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 2026 · [[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 2026 · [[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 2026 · [[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 2026 · [[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 2026 · [[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 2026 · [[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 2026 · [[Papers/2605.06609|Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent]]
- 2026 · [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 2026 · [[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 2026 · [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 2026 · [[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 2026 · [[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 2026 · [[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 2026 · [[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 2026 · [[Papers/2607.10681|LayerNorm as Implicit Gain Control in Looped Transformers]]
- 2026 · [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 2026 · [[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 2026 · [[Papers/2608.03263|The Ignition Is Real, and It Lives at the Readout: Latent composition, difficulty-clocked ignition, and the interface-constituted commit in a recurrent-depth reasoner]]
- 2026 · [[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 2026 · [[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 2026 · [[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 2026 · [[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 2026 · [[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]

## 已验证的论文关系

- [[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]] — `addresses_same_problem` → [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]：两篇论文都研究HRM和TRM等循环推理模型中高层(H)和低层(L)状态的功能角色，并质疑将H视为全局、L视为局部的假设。2605.17811通过不对称输入注入研究共享权重模型中是否涌现不同角色，2605.20784通过交互局部性测量框架检验H和L更新的空间范围。两者都关注H/L状态的实际计算角色，而非仅凭标签假设。

## 研究问题

详见 [[Research Questions/analysis|analysis 研究问题]]。

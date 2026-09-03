---
type: topic
topic: algorithmic-reasoning
---

# algorithmic-reasoning

## 论文时间线

- 2016 · [[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 2019 · [[Papers/1807.03819|Universal Transformers]]
- 2022 · [[Papers/2209.11142|A Generalist Neural Algorithmic Learner]]
- 2023 · [[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 2024 · [[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 2025 · [[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 2025 · [[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 2025 · [[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 2025 · [[Papers/2506.21734|Hierarchical Reasoning Model]]
- 2025 · [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]
- 2025 · [[Papers/2512.14693|Universal Reasoning Model]]
- 2026 · [[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]]
- 2026 · [[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 2026 · [[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 2026 · [[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 2026 · [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 2026 · [[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 2026 · [[Papers/2605.19376|Generative Recursive Reasoning]]
- 2026 · [[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 2026 · [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 2026 · [[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 2026 · [[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 2026 · [[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 2026 · [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 2026 · [[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 2026 · [[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 2026 · [[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 2026 · [[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 2026 · [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 2026 · [[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 2026 · [[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 2026 · [[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 2026 · [[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 2026 · [[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 2026 · [[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 2026 · [[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]

## 已验证的论文关系

- [[Papers/1807.03819|Universal Transformers]] — `predecessor_of` → [[Papers/2603.08082|Tiny Autoregressive Recursive Models]]：2603.08082明确引用Universal Transformer作为相关工作，并指出其未解决在固定自回归解码器块下迭代应放置何处的问题。Universal Transformer是循环Transformer的早期工作，2603.08082在此基础上进行受控计算放置研究。
- [[Papers/2409.15647|Looped Transformers for Length Generalization]] — `uses_same_mechanism` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：两篇论文都采用循环Transformer架构，通过重复应用共享模块进行深度推理，并都使用输入注入（input injection）来保持与原始输入的联系。2409.15647明确提到输入注入，2606.18206在方法中也有类似机制。
- [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]] — `predecessor_of` → [[Papers/2605.19943|Probabilistic Tiny Recursive Model]]：PTRM 论文明确以 TRM 为基础，针对其确定性递归陷入次优解的问题提出推理时注入噪声的改进方法，且无需重新训练即可应用于任何预训练 TRM。TRM 论文虽未提及 PTRM（因后者为后续工作），但 PTRM 对 TRM 的依赖和扩展关系明确。
- [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]] — `uses_same_mechanism` → [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]：两篇论文都研究HRM和TRM这两种紧凑递归推理模型，并都关注其内部机制。TRM 提出简化HRM的递归推理模型；2605.20784 则对HRM和TRM进行机制分析，提出交互局部性框架。两者共享'HRM/TRM递归推理'这一具体模型机制。
- [[Papers/2512.14693|Universal Reasoning Model]] — `compares_with` → [[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]：2604.21999 在相关工作部分明确将 URM（2512.14693）作为比较对象，指出 URM 采用 UT+ACT 编码器风格设计，使用 ConvSwiGLU 和 TBPTL，并达到 77.6% Sudoku 和 53.8% ARC-AGI-1。两篇论文都研究 Universal Transformer 在推理任务上的应用，但 2604.21999 关注记忆 token 和 ACT 初始化问题，与 URM 的机制不同。
- [[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]] — `uses_same_mechanism` → [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]：两篇论文都使用自适应计算时间（ACT）机制来决定递归步骤的停止。ANIRA-O使用在线停止机制，在每个循环步后预测停止概率；ReLIT也采用ACT机制，通过Halt Head预测基于置信度的停止概率。两者都在循环架构中动态决定计算深度，以实现高效推理。
- [[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]] — `uses_same_mechanism` → [[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]：两篇论文都采用Prelude-Recurrent-Coda架构，在共享循环核心上执行可变深度计算，并研究深度分配策略。ANIRA框架与2608.11233的改造方法在架构上高度相似，且都关注循环深度与计算分配。
- [[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]] — `extends` → [[Papers/1807.03819|Universal Transformers]]：目标论文明确引用源论文的Universal Transformer作为基础架构，并在此基础上引入记忆token和深度启动初始化等改进，属于对源工作的直接扩展。
- [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]] — `uses_same_mechanism` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：两篇论文都利用权重共享的循环动力学，将迭代过程视为动力系统，并关注不动点或吸引子作为解。它们都使用权重共享的迭代映射，并研究其收敛性质。
- [[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]] — `addresses_same_problem` → [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]：两篇论文都研究HRM和TRM等循环推理模型中高层(H)和低层(L)状态的功能角色，并质疑将H视为全局、L视为局部的假设。2605.17811通过不对称输入注入研究共享权重模型中是否涌现不同角色，2605.20784通过交互局部性测量框架检验H和L更新的空间范围。两者都关注H/L状态的实际计算角色，而非仅凭标签假设。
- [[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]] — `addresses_same_problem` → [[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]：两篇论文都针对循环推理模型（RRM）在推理时缺乏正确性保证或性能不足的问题，提出测试时干预方法来引导或约束推理过程，以提升最终解的质量。
- [[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]] — `uses_same_mechanism` → [[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]：两篇论文都采用循环潜在推理机制：BDH-CQ 在结构化潜在工作空间中执行迭代计算，而 LRT 使用循环精炼器迭代精炼连续潜在思维。两者都通过循环更新潜在状态来提升推理能力，且都强调参数效率。
- [[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]] — `addresses_same_problem` → [[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]：两篇论文都研究循环推理模型在测试时利用额外迭代（深度）的行为，并都关注如何使额外迭代可靠地提升性能。2608.18222 通过测量动力学状态（settling/marginal/drifting）提出深度安全条件，2608.24136 则通过主动引导潜在轨迹（RoFB）来改进冻结的循环推理模型，两者都针对测试时深度扩展的可靠性问题。

## 研究问题

详见 [[Research Questions/algorithmic-reasoning|algorithmic-reasoning 研究问题]]。

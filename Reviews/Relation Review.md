# 待审核论文关系

置信度不足或证据不完整的关系候选会出现在这里。

<!-- LLMWIKI:PENDING:START -->
## 1909.01377 → 2006.08656 · `extends` · 0.95

- 来源：[[Papers/1909.01377|Deep Equilibrium Models]]
- 目标：[[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 理由：MDEQ 明确扩展了 DEQ 框架，将单流平衡求解扩展到多尺度特征流，以适用于视觉任务。MDEQ 在相关工作部分直接引用 DEQ 并指出其局限，且方法上继承了隐式微分和 Broyden 求解器。

## 1909.01377 → 2604.11279 · `extends` · 0.95

- 来源：[[Papers/1909.01377|Deep Equilibrium Models]]
- 目标：[[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 理由：2604.11279明确将DEQ方法扩展到高光谱解混领域，引用并应用了DEQ的核心思想，属于方法上的扩展。

## 2409.15647 → 2606.29983 · `addresses_same_problem` · 0.95

- 来源：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：两篇论文都研究循环Transformer在长度泛化任务上的表现，但关注点不同：前者提出方法实现长度泛化，后者研究其训练不稳定性。后者明确引用前者作为相关工作，并指出其未研究训练可靠性问题，属于同一研究问题的不同方面。

## 2506.21734 → 2605.20784 · `applies_to` · 0.95

- 来源：[[Papers/2506.21734|Hierarchical Reasoning Model]]
- 目标：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 理由：2605.20784 将交互局部性框架应用于 HRM（即 2506.21734 提出的模型），分析其机制。

## 2506.21734 → 2606.03741 · `extends` · 0.95

- 来源：[[Papers/2506.21734|Hierarchical Reasoning Model]]
- 目标：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 理由：2606.03741明确以HRM（2506.21734）为骨干，引入子目标持久性机制，扩展了HRM的架构。目标论文在相关工作部分直接引用并指出HRM的局限性，并在此基础上提出改进。

## 2510.04871 → 2604.18839 · `predecessor_of` · 0.95

- 来源：[[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]
- 目标：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 理由：DRM论文明确将TRM作为主要基线，指出其局限性（无法解决大多数ARC-AGI-2问题，依赖深度监督），并在此基础上提出扩散式目标损坏与递归去噪训练。DRM是TRM的直接后续工作，旨在改进TRM的训练方法。

## 2510.04871 → 2606.18206 · `predecessor_of` · 0.95

- 来源：[[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]
- 目标：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 理由：FPRM 明确将 TRM 作为基线，并指出其 ACT 机制缺乏自适应性、post-norm 导致信号传播问题，从而提出固定点停止和 pre-norm 改进，是对 TRM 的直接继承与发展。

## 2510.25741 → 1807.03819 · `extends` · 0.95

- 来源：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 目标：[[Papers/1807.03819|Universal Transformers]]
- 理由：Ouro 论文明确将 Universal Transformer 视为循环 Transformer 的开创性工作，并在此基础上将其扩展到大规模预训练（7.7T tokens），引入自适应计算门控和熵正则化等新机制，是对 UT 思想的直接延伸和规模化验证。

## 2604.12946 → 2605.26733 · `uses_same_mechanism` · 0.95

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 理由：两篇论文都从动力系统视角分析循环语言模型的稳定性，并采用谱半径约束（Parcae约束注入参数谱范数，STARS正则化Jacobian谱半径）来保证稳定。它们共享具体机制：通过约束谱半径实现稳定循环。

## 1603.08983 → 2603.08391 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 目标：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 理由：两篇论文都使用自适应计算时间（ACT）机制，通过可学习的停止单元决定循环步数，并采用加权组合输出。具体机制包括：sigmoid终止单元、累积概率阈值、加权平均状态。

## 1807.03819 → 2405.16039 · `predecessor_of` · 0.90

- 来源：[[Papers/1807.03819|Universal Transformers]]
- 目标：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 理由：2405.16039明确将Universal Transformer (1807.03819)作为其基础架构，并针对其参数-计算比问题提出MoEUT解决方案。1807.03819是UT的原始论文，2405.16039在其基础上进行改进。

## 1807.03819 → 2502.17416 · `predecessor_of` · 0.90

- 来源：[[Papers/1807.03819|Universal Transformers]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：2502.17416明确引用1807.03819（Universal Transformer）作为循环Transformer的早期工作，并指出其关注困惑度而非下游推理任务，而本文则聚焦于循环模型的推理归纳偏置。2502.17416在1807.03819的基础上扩展了循环Transformer的应用与理解，因此1807.03819是2502.17416的前作。

## 1909.01377 → 2605.31215 · `predecessor_of` · 0.90

- 来源：[[Papers/1909.01377|Deep Equilibrium Models]]
- 目标：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 理由：DEQ（1909.01377）提出通过求解固定点实现常数内存的深度均衡模型，FP-MGM（2605.31215）明确引用DEQ作为相关工作，并借鉴其固定点思想应用于掩码生成模型，同时引入SJFB等训练方法。FP-MGM在方法上扩展了DEQ，将其应用于离散掩码生成场景。

## 2006.08656 → 2608.04879 · `predecessor_of` · 0.90

- 来源：[[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：MDEQ是隐式深度学习的多尺度扩展，而bViT研究单块循环视觉Transformer的极限，后者明确引用DEQ作为相关工作，并指出其根求解器在bViT上发散，表明bViT是对DEQ的后续研究。

## 2301.13196 → 2311.12424 · `predecessor_of` · 0.90

- 来源：[[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 目标：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 理由：2301.13196 从理论上展示了循环 Transformer 作为通用计算机的潜力，而 2311.12424 明确引用该工作，并在此基础上进行经验验证和训练方法研究。2311.12424 在相关工作部分提到 Giannou et al. (2023) 的工作，并指出其集中于经验验证循环架构。

## 2311.12424 → 2606.29983 · `predecessor_of` · 0.90

- 来源：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：2311.12424提出循环Transformer的训练方法（截断BPTT和输入注入），而2606.29983研究循环Transformer在长度外推中的稳定性问题，并引用Fan et al. (2024)等先前工作。2606.29983明确将循环Transformer的训练稳定性作为研究问题，并建立在先前循环Transformer工作的基础上。

## 2402.13572 → 2502.17416 · `predecessor_of` · 0.90

- 来源：[[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：2502.17416明确引用并扩展了2402.13572的工作。2402.13572提出AlgoFormer，将计算划分为前处理、循环和后处理，并证明循环Transformer能实现梯度下降等算法；2502.17416在此基础上进一步研究循环Transformer在语言模型中的推理归纳偏置，并引用2402.13572作为相关工作。

## 2405.16039 → 2607.16051 · `predecessor_of` · 0.90

- 来源：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：MoEUT是较早的循环MoE架构，Loopie论文明确引用MoEUT作为相关工作，并指出其局限（未与MoE缩放兼容、未在固定计算预算下比较），Loopie在此基础上提出层循环和计算匹配的缩放配方，是对MoEUT的扩展和改进。

## 2410.20672 → 2511.07384 · `predecessor_of` · 0.90

- 来源：[[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 目标：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 理由：2410.20672提出将预训练LLM转换为递归Transformer，而2511.07384在相关工作部分明确引用了2410.20672，并指出其局限性（需要低秩适配器，且更多循环导致性能下降），而本文提出更有效的转换方法。因此，2410.20672是2511.07384的前作。

## 2410.20672 → 2511.08577 · `predecessor_of` · 0.90

- 来源：[[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 目标：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 理由：TaH明确引用并批评了2410.20672（Bae et al., 2025）等动态递归方法在非最大深度时性能下降且需要完全重新训练，而TaH通过选择性迭代和深度感知LoRA克服这些局限。2410.20672是TaH的直接前作，TaH在其基础上改进。

## 2410.20672 → 2608.09444 · `predecessor_of` · 0.90

- 来源：[[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：2608.09444明确引用2410.20672作为连续深度批处理的先前工作，并指出其未实现端到端，而2608.09444提供了首个端到端实现。

## 2410.20672 → 2608.26973 · `predecessor_of` · 0.90

- 来源：[[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：RecursiveGPT (2608.26973) 明确引用了 Relaxed Recursive Transformers (2410.20672) 作为近期递归Transformer工作，并借鉴了其层绑定和轻量级深度特定适配的思想。RecursiveGPT 在有限数据预训练场景下应用递归权重共享和分解嵌入，是对前作的扩展和深化。

## 2502.05171 → 2604.07822 · `predecessor_of` · 0.90

- 来源：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 目标：[[Papers/2604.07822|Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers]]
- 理由：2502.05171提出深度循环Transformer（Huginn）用于隐空间推理，而2604.07822在相关工作部分引用了2502.05171，并指出其方法（如输入注入）在隐式推理中无效，但本文研究循环深度Transformer的系统泛化和深度外推。因此，2502.05171是2604.07822的前作。

## 2502.07827 → 2605.12466 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：两篇论文都利用不动点迭代和隐式微分来训练循环模型，以在推理时进行迭代细化，并都强调常数内存和自适应深度。

## 2507.07996 → 2511.08577 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 目标：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 理由：两篇论文都关注动态调整Transformer深度以提升推理效率，并都识别出过度思考现象，提出选择性跳过或重复层/迭代的方法。

## 2507.10524 → 2605.07721 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 目标：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 理由：两篇论文都针对循环Transformer的KV缓存管理问题，提出了通过共享或固定大小缓存来降低内存消耗的机制。MoR采用递归级KV缓存，仅缓存活跃token的KV对；MELT每层共享固定大小KV缓存并通过门控更新。两者都旨在解决循环深度增加导致KV缓存线性增长的问题，且都涉及缓存共享策略。

## 2510.25741 → 2605.20670 · `predecessor_of` · 0.90

- 来源：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：LT2明确引用Ouro作为其循环Transformer基线，并指出其全注意力循环在长上下文下的计算和内存开销问题，从而提出用线性/稀疏注意力替代。LT2在Ouro基础上改进，且Ouro是LT2的蒸馏源模型。

## 2512.14693 → 2604.18839 · `predecessor_of` · 0.90

- 来源：[[Papers/2512.14693|Universal Reasoning Model]]
- 目标：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 理由：URM（2512.14693）是TRM的扩展，在ARC-AGI上取得SOTA；DRM（2604.18839）明确将URM作为相关工作，并指出其训练崩溃无法复现，但DRM在相同数据上超越了URM所基于的TRM。DRM的论文中明确引用了URM，并指出其局限性，因此URM是DRM的前作。

## 2602.05999 → 2608.18222 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 目标：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 理由：两篇论文都研究循环深度推理器在测试时增加迭代步数对性能的影响，并关注如何使模型可靠地利用额外计算。2602.05999从理论角度证明更多计算能解决更难问题并泛化到更长视野，提出IRU架构；2608.18222则从动力学状态角度分析循环算子，提出深度安全条件和固定点目标。两者都关注计算量与推理能力的关系，但研究角度不同。

## 2602.07845 → 2608.09444 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都聚焦于循环语言模型（或循环架构）在推理时的自适应深度问题，并都指出标准批处理或固定深度推理无法高效支持不同 token 需要不同循环次数的场景。RD-VLA 在机器人控制领域提出潜在迭代推理，而 CDB 在语言模型推理系统层面解决连续深度批处理问题，研究问题高度一致。

## 2602.08864 → 2607.20519 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环Transformer中的自适应计算（adaptive computation）问题，特别是如何决定每个token的递归深度。ANIRA提出早期决策和在线停止两种机制，而后者则从轨迹-读出视角诊断自适应深度，两者都关注停止机制的设计和评估。

## 2603.01914 → 2608.03624 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都针对循环Transformer中固定迭代次数导致的计算浪费和潜在过度思考问题，提出token级自适应深度或引导机制来优化计算分配。

## 2603.05234 → 2605.19376 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2603.05234|Recursive Inference Machines for Neural Reasoning]]
- 目标：[[Papers/2605.19376|Generative Recursive Reasoning]]
- 理由：两篇论文都研究递归推理模型（RRMs）的局限性，并试图通过引入随机性或重加权来增强其推理能力。RIM 框架强调重加权组件，而 GRAM 强调随机潜在轨迹。研究问题高度一致，但方法不同。

## 2603.08082 → 2605.20784 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 目标：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 理由：两篇论文都研究 HRM 和 TRM 这类递归推理模型，并关注其内部机制。2603.08082 对 TRM 风格的分层细化进行受控评估，而 2605.20784 通过交互局部性框架分析 HRM 和 TRM 中的信息流。两者共享相同的模型家族和潜在迭代机制，但研究目标不同（前者比较计算放置，后者测量局部性）。

## 2603.19714 → 2607.16051 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都聚焦于循环语言模型（LoopLM）的训练和优化问题，特别是如何通过强化学习或预训练策略使循环模型在推理任务上超越标准Transformer。LoopRPT提出强化预训练框架，Loopie则提出层循环和计算匹配的缩放配方，两者都旨在解决循环模型在预训练中的挑战。

## 2604.11279 → 2605.09226 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 目标：[[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 理由：两篇论文都使用深度平衡模型（DEQ）作为核心机制，并利用隐式微分和不动点求解。DEQ-Unmix将高光谱解混重构为DEQ，而量子注入论文将量子信号注入图DEQ。两者都涉及DEQ的固定点求解和隐式微分，但应用领域不同（高光谱解混 vs 图学习）。共享的具体机制是DEQ框架和隐式微分。

## 2604.11279 → 2605.31215 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 目标：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 理由：两篇论文都采用深度均衡模型（DEQ）的固定点求解机制，用共享权重的隐式层替换部分网络，并通过隐式微分或类似方法实现常数内存训练。DEQ-Unmix用可训练卷积网络替换梯度算子并采用Anderson加速，FP-MGM用固定点块替换中间层并采用SJFB训练，两者共享'固定点迭代+隐式微分'的具体机制。

## 2604.14442 → 2606.01495 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 目标：[[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 理由：两篇论文都研究共享权重循环 Transformer（深度循环）中如何使权重共享有效，以匹配或超越独立层堆叠的性能。2604.14442 研究层级结构（快慢双速）是否比平坦迭代更有效，2606.01495 提出 CART 架构解决朴素循环模型性能不佳的问题。

## 2604.14442 → 2605.17811 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 目标：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 理由：两篇论文都研究共享权重循环Transformer中的双状态（快慢）层级循环机制。HRM-LM 使用 Fast 和 Slow 模块的双速循环，AIR 使用共享模型更新两个潜在状态（z_L 和 z_H），且都采用一步截断梯度训练。

## 2604.15259 → 2605.26733 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 目标：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 理由：两篇论文都从动力系统角度分析循环Transformer/语言模型的稳定性，并都使用Jacobian谱半径作为关键工具。2604.15259提出稳定性三轴框架，证明外层归一化对稳定性的作用；2605.26733提出JSRR正则化约束谱半径以保证稳定性。两者共享谱半径分析和固定点稳定性机制，但前者是理论分析，后者是训练方法。

## 2605.06609 → 2606.00605 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2605.06609|Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent]]
- 目标：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 理由：两篇论文都研究循环Transformer如何通过训练隐式学习算法（如梯度下降或幂法），并分析其训练动态和隐式偏置。它们都关注循环Transformer在特定任务（上下文学习或主成分预测）中的算法实现，且都涉及层归一化或归一化机制的影响。

## 2605.07721 → 2609.01343 · `predecessor_of` · 0.90

- 来源：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：SMELT论文在相关工作部分明确讨论了MELT（作为循环Transformer的一种），并指出其评估方法（固定模型大小）混淆了架构优势与额外FLOPs。SMELT旨在通过预算匹配（每token FLOPs、参数、KV cache）来更公平地评估循环架构，是对MELT等工作的直接回应和扩展。

## 2605.09165 → 2606.04438 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 理由：两篇论文都研究循环MoE架构，将MoE稀疏层与循环Transformer结合，并关注计算匹配下的扩展性。它们共享'循环+MoE'的具体机制，且都强调在固定计算预算下与标准Transformer或MoE基线比较。

## 2605.09165 → 2607.16051 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都研究循环MoE架构，将MoE与循环Transformer结合，并强调在固定计算预算下与标准Transformer或MoE基线比较。它们共享'循环+MoE'的具体机制，且都关注扩展性。

## 2605.09226 → 2605.31215 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 目标：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 理由：两篇论文都使用深度平衡模型（DEQ）的固定点求解机制，但分别应用于量子图学习和掩码生成模型，共享核心机制但领域不同。

## 2605.16048 → 2605.17811 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 目标：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 理由：两篇论文都研究共享权重的循环架构（looped SSM vs. shared-weight recurrent Transformer），并探索深度循环（depth-recurrence）或共享权重下的功能特化。它们共享'共享权重循环'这一具体机制，且都关注参数共享带来的归纳偏置或角色分工。

## 2605.17811 → 2608.08113 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都使用共享权重的循环Transformer在潜在空间中进行迭代推理，并都涉及多个潜在状态（AIR的z_H和z_L，ReLIT的x、y、z）的更新，且都采用截断梯度或类似技术进行训练。

## 2605.18464 → 2608.11233 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都采用循环潜在推理机制：PERL 在冻结的 CLIP 模型上通过共享的轻量级推理模块进行迭代潜在推理，而 2608.11233 将预训练模型改造为带权重共享循环块的架构，安装迭代潜在计算机制。两者都通过重复应用共享模块来增强推理能力，且都强调参数效率。

## 2605.19376 → 2605.21488 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2605.19376|Generative Recursive Reasoning]]
- 目标：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 理由：两篇论文都研究递归推理模型（如 HRM、TRM）的潜在动力学，并关注测试时扩展和吸引子/轨迹问题。GRAM 引入随机潜在轨迹以支持多假设推理，EqR 则通过塑造吸引子景观实现可靠的测试时扩展。两者都针对确定性递归模型的局限性，但解决方案不同（随机性 vs 吸引子塑造）。

## 2605.19943 → 2608.08113 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都针对递归推理模型（TRM）的局限性：PTRM指出TRM的确定性递归可能陷入次优解，ReLIT指出TRM缺乏自然语言理解能力。两者都旨在改进TRM的推理能力，但PTRM通过测试时噪声注入，ReLIT通过结合冻结LLM骨干。它们都明确引用TRM作为基础，并针对其推理或语义缺陷提出改进。

## 2605.19943 → 2605.20784 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 目标：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 理由：两篇论文都使用有限噪声激活修补作为因果探针来研究循环推理模型（TRM/HRM）的机制。2605.19943 在推理时向隐状态注入高斯噪声以生成多条轨迹，2605.20784 使用有限噪声激活修补测量因果空间范围。两者共享注入噪声并观察激活变化的具体机制，且都应用于 TRM 和 HRM。

## 2605.19943 → 2609.01117 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都使用循环精炼器（recurrent refiner）在潜在空间迭代更新状态，且都基于TRM（Tiny Recursive Model）的递归模块。PTRM在推理时注入噪声并并行运行多条轨迹，LRT则使用任务专用提议器与循环精炼器配对，两者共享TRM的递归精炼机制。

## 2605.20613 → 2608.08113 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都关注在资源受限条件下提升小模型的推理能力，HRM-Text通过层级循环架构和任务完成目标实现高效预训练，ReLIT通过冻结骨干加递归块实现高效推理，它们都试图解决小模型推理能力不足的问题。

## 2605.23872 → 2605.26106 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都研究循环Transformer在推理时增加计算以提升性能，且都关注训练-推理不匹配问题。Training-Free Looped Transformers在冻结模型上推理时循环，LoopMDM在扩散语言模型上训练时随机循环次数以匹配推理时的不同循环次数。两者都旨在解决循环深度在训练和推理之间的不一致。

## 2605.28919 → 2607.20519 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环Transformer中的自适应深度计算，特别是学习暂停机制的有效性。前者提出分层循环模块和自适应暂停机制，后者诊断学习暂停门与轨迹形成的耦合问题。它们共享相同的研究问题：如何有效实现自适应深度。

## 2605.30757 → 2607.16051 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都关注循环Transformer的表达能力或性能是否受限于其循环状态或参数，以及循环步数的影响。2605.30757从理论角度证明压缩循环的推理能力受持久状态大小限制，而2607.16051从实践角度研究在固定计算预算下循环Transformer能否匹配标准Transformer。两者都涉及循环深度与性能的关系。

## 2606.03741 → 2607.12945 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 目标：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 理由：两篇论文都采用层次化潜在推理机制，具体为双状态（快慢循环或推理/预测状态）的递归更新，并都涉及子目标或潜在兴趣的持久性/迭代细化。2606.03741使用封建式管理器-工人接口，高层发出子目标并持续P步；2607.12945使用双状态递归推理，中间推理状态S迭代更新，且都强调状态分离和迭代计算。

## 2606.04438 → 2607.16051 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都研究循环MoE架构，并强调在严格匹配计算预算（总参数、FLOPs）下与标准MoE或Transformer进行公平比较。LoopMoE 提出在匹配总参数和每token FLOPs条件下比较循环MoE与Vanilla MoE；Loopie 则提出计算匹配的缩放配方，在相同预训练计算预算下比较循环Transformer与标准Transformer。两者核心问题一致：循环架构在公平计算预算下是否优于标准架构。

## 2606.18208 → 2607.16051 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2606.18208|Looped World Models]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都使用循环Transformer架构，但具体机制不同：2606.18208 使用循环动力学核心和谱稳定性约束，2607.16051 使用层循环和计算匹配的缩放配方。虽然共享循环Transformer概念，但具体机制（如谱稳定性 vs 层循环）有辨识度差异，且两篇论文没有相互引用，因此不构成前作关系。但两者都针对循环Transformer的稳定性或扩展性问题，且都涉及自适应计算，因此可视为使用相同机制（循环Transformer）但具体实现不同。

## 2606.29983 → 2607.20519 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环Transformer中的自适应深度/停止机制问题。2606.29983关注训练时停止调度的选择对长度外推稳定性的影响，2607.20519诊断学习到的暂停门与轨迹形成的耦合问题，均聚焦于循环深度选择与停止规则的设计。

## 2607.10110 → 2607.16051 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都研究循环Transformer的扩展性和计算效率问题。前者关注状态空间骨干的循环深度和自适应退出，后者关注MoE循环Transformer在计算匹配下的性能。两者都涉及循环架构的扩展和计算效率，但具体问题不同。前者引用后者作为相关工作，指出其未研究自适应计算。

## 2607.10681 → 2608.17981 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2607.10681|LayerNorm as Implicit Gain Control in Looped Transformers]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都关注循环Transformer的稳定性与状态追踪能力，前者分析pre-LayerNorm循环Transformer的稳定性机制，后者提出再循环方法增强现成Transformer的状态追踪能力，均涉及循环动力学与状态更新。

## 2607.11116 → 2608.16085 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 目标：[[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 理由：两篇论文都关注循环深度模型（DEQ和循环深度Transformer）中隐式计算的有效性，特别是内部表示是否真正编码了推理过程。2607.11116发现DEQ的均衡退化为初始化，而2608.16085研究行为获取与内部可访问性的分离，两者都质疑表面指标下隐式计算的真实性。

## 2607.16051 → 2608.03624 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2607.16051|Loop the Loopies!]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都聚焦于循环 Transformer 架构，旨在提升推理性能并解决循环模型中的计算效率问题。2607.16051 关注在相同预训练计算预算下循环模型能否超越标准 Transformer，而 2608.03624 关注循环模型中的潜在过度思考和未分化计算问题，两者都试图通过改进循环机制来提升模型能力。

## 2607.28751 → 2608.03624 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都采用循环Transformer架构，通过参数共享的循环块沿深度扩展计算，并引入额外的可学习状态（寄存器或门控聚合）来引导循环过程。它们都关注循环深度带来的计算扩展，并针对循环中的中间状态缺乏引导问题提出解决方案。

## 2607.28989 → 2608.09888 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 目标：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 理由：两篇论文都关注隐式或循环模型中的潜在推理，并试图分解或理解其内部动态。SILVA将隐式层的固定点更新分解为刺激、局部交互、全局交互等组件，而BDH-CQ将上下文学习与循环潜在推理结合，并强调演示更新循环记忆。两者都研究循环潜在推理的机制，但SILVA侧重于分解固定点更新，BDH-CQ侧重于结合上下文学习。研究问题有重叠，但具体目标不同。

## 2608.16085 → 2608.18222 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 目标：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 理由：两篇论文都研究循环深度推理器的行为与内部机制，特别是测试时深度增加的影响。前者关注行为获取与内部可访问性的分离，后者关注动力学状态对深度外推的预测，但核心都是循环深度推理器的能力与可靠性。

## 2608.24136 → 2608.26556 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都研究循环Transformer/循环推理模型的推理动力学和计算时间。2608.24136关注如何通过主动引导潜在轨迹来改进冻结的循环推理模型，而2608.26556研究循环Transformer的推理时间由什么决定，并发现动力学相决定计算缩放。两者都聚焦于循环模型的推理过程，但具体问题不同：前者是测试时干预方法，后者是动力学相分析。然而，两者都涉及循环模型的推理动力学和计算成本，且都关注推理时的迭代行为。

## 2608.26556 → 2608.29376 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都研究循环/递归 Transformer 的推理动力学和计算时间。2608.26556 研究循环 Transformer 的推理时间由动力学相决定，2608.29376 研究递归模型在代码生成中的优势是否随训练时间变化。两者都关注循环模型的推理行为（计算时间或生成性能）如何随迭代/训练变化，并强调单检查点评估的不足。

## 2608.29376 → openreview-modr · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两篇论文都研究深度循环Transformer，并都明确引用Huginn作为基础模型。2608.29376研究TRM-AR（递归模型）与标准Transformer的对比，而openreview-modr在Huginn的循环模块中引入多分支路由。两者共享'深度循环Transformer'这一具体架构机制。

## 2609.01117 → openreview-chaingpt · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都采用循环递归机制在潜在空间中进行推理，并都明确引用了TRM（Tiny Recurrent Model）作为基础。2609.01117的循环精炼器直接采用TRM的递归模块，而openreview-chaingpt的循环深度方法也基于类似的递归思想。两者共享'通过循环递归在潜在空间迭代精炼'这一具体机制。

## 2402.13572 → 2608.11233 · `predecessor_of` · 0.88

- 来源：[[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：2402.13572提出AlgoFormer，将Transformer分为pre、loop、post三个部分，其中循环部分共享权重，用于算法学习。2608.11233将预训练模型改造为类似的prelude、recurrent block、coda结构，并安装循环机制。后者明确引用了前者的相关工作，并采用了类似的三区域架构，因此前者是后者的前身。

## 2502.07827 → 2510.25741 · `uses_same_mechanism` · 0.88

- 来源：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：两篇论文都探索在潜在空间中进行迭代计算（implicit SSM的固定点迭代 vs. LoopLM的循环深度），以增强推理能力。它们共享'潜在空间迭代'这一具体机制，且都旨在通过迭代细化提升模型性能。

## 2510.25741 → 2511.08577 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 目标：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 理由：两篇论文都研究循环Transformer中的自适应计算，针对均匀迭代导致过度思考的问题，提出选择性迭代或自适应退出机制。

## 2511.08577 → 2601.21582 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 目标：[[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]]
- 理由：两篇论文都关注深度循环Transformer中的潜在推理效率问题，特别是如何避免对所有token均匀迭代带来的计算浪费。TaH通过选择性迭代跳过简单token，Dreamer通过深度注意力缓解隐藏尺寸瓶颈，两者都旨在提升循环推理的效率和效果。

## 2602.08864 → 2608.09444 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都关注循环语言模型中的自适应深度推理，特别是每个 token 需要不同循环次数的问题。2602.08864 提出 ANIRA 框架支持每 token 可变深度，并研究计算分配策略；2608.09444 提出连续深度批处理（CDB）以高效支持这种自适应深度。两者都处理同一核心问题：如何让循环语言模型根据 token 难度动态调整计算量。

## 2604.11279 → 2605.19705 · `uses_same_mechanism` · 0.88

- 来源：[[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 目标：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 理由：两篇论文都采用深度平衡模型（DEQ）框架，通过不动点迭代求解问题，并利用隐式微分进行常数内存训练。它们都针对DEQ的计算成本或训练稳定性问题提出改进，如Anderson加速或惯性动量与重启机制。

## 2606.00605 → 2606.18524 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文都研究循环（权重共享）Transformer 的训练稳定性与深度缩放问题。前者关注层归一化对训练动态的影响，后者关注残差缩放规则，但核心都是循环架构中深度增加带来的训练挑战。

## 2606.18206 → 2608.18222 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 理由：两篇论文都研究循环深度推理器在测试时利用额外迭代的问题，并都关注固定点收敛和自适应停止。FPRM提出固定点收敛作为停止机制，CoRe论文分析循环算子的动力学状态并提出固定点目标。两者都针对循环模型在未见困难实例上可靠利用额外迭代的挑战，并都引用了TRM、HRM等相同基础工作。

## 2607.00341 → 2607.16051 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都研究循环Transformer的架构改进和扩展性。前者关注多跳推理中的表示错位问题，后者关注计算匹配下的扩展性。两者都涉及循环Transformer的泛化和效率，但具体问题不同。后者引用前者作为相关工作，指出其未在固定计算预算下比较。

## 2607.11116 → 2608.23725 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 目标：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 理由：两篇论文都关注深度均衡模型（DEQ）的训练和推理问题。2607.11116 发现 DEQ 可能发生'惰性恒等坍缩'，即隐式计算无效；2608.23725 提出响应重整化方法解决 DEQ 中近奇异伴随放大导致的梯度不可靠问题。两者都研究 DEQ 的隐式计算的有效性和稳定性，但一个关注推理时的退化，一个关注训练时的梯度问题。

## 2608.08113 → 2608.11233 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都关注如何将递归或循环机制集成到预训练语言模型中，ReLIT通过冻结骨干加递归块实现潜在推理，而2608.11233通过改造预训练模型为循环深度系统，它们都试图在不损害基础模型能力的前提下增强推理能力。

## 2608.20083 → 2609.01117 · `uses_same_mechanism` · 0.88

- 来源：[[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都采用迭代多跳推理与工作记忆/潜在状态更新机制，通过循环精炼潜在表示来逐步修正中间假设。SABET-QA使用可微工作记忆上的迭代多跳推理，LRT使用循环精炼器迭代精炼连续潜在思维。两者都强调通过迭代计算提升推理能力，且都涉及潜在状态的更新与精炼。

## 1511.08228 → 2301.13196 · `predecessor_of` · 0.85

- 来源：[[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 目标：[[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 理由：Neural GPU 首次提出通过循环共享参数块（CGRU）来学习算法并泛化到长输入，而 Looped Transformer 明确将固定权重 Transformer 置于循环中以模拟通用计算机，两者共享'循环共享层以增加有效深度'的核心机制，且后者在相关工作部分引用了循环 Transformer 的谱系，但未直接引用 Neural GPU。

## 1511.08228 → 2409.15647 · `predecessor_of` · 0.85

- 来源：[[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 目标：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 理由：Neural GPU 是早期通过循环架构实现算法学习与长度泛化的代表性工作，其核心思想（共享参数循环、并行计算、长度泛化）被后续循环 Transformer 工作继承与发展。2409.15647 在相关工作与背景中明确将循环架构与长度泛化作为研究动机，并引用早期循环模型（如 Universal Transformer）作为基础，而 Neural GPU 是该谱系的重要先驱。尽管 2409.15647 未直接引用 Neural GPU，但其研究问题（长度泛化）与机制（循环、共享参数）与 Neural GPU 高度一致，且时间上明显后于 Neural GPU，符合 predecessor_of 关系。

## 1511.08228 → 2506.21734 · `predecessor_of` · 0.85

- 来源：[[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 目标：[[Papers/2506.21734|Hierarchical Reasoning Model]]
- 理由：HRM论文将Neural GPU列为早期神经算法推理器，并指出其受限于过早收敛和BPTT内存开销，HRM通过层级收敛和一步梯度近似解决这些问题，是对Neural GPU的后续发展。

## 1603.08983 → 2502.05171 · `predecessor_of` · 0.85

- 来源：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 目标：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 理由：ACT通过可微的终止单元和平均场更新实现自适应计算步数，Huginn在隐空间中通过循环深度实现测试时计算扩展，两者都旨在根据任务复杂度动态调整计算量，且Huginn的截断展开训练与ACT的梯度处理有相似之处，但Huginn并未明确引用ACT，而是将其作为更广泛的相关工作的一部分。

## 1603.08983 → 2605.16048 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 目标：[[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 理由：两篇论文都使用自适应计算时间（ACT）机制来控制循环或递归模型中的计算步数。1603.08983 提出 ACT 用于 RNN，2605.16048 在循环 SSM 中采用类似的自适应停止机制（如 ACT 变体），并明确引用 Universal Transformer 中的 ACT 作为相关机制。

## 1807.03819 → 2507.02199 · `predecessor_of` · 0.85

- 来源：[[Papers/1807.03819|Universal Transformers]]
- 目标：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 理由：Universal Transformer 是深度循环 Transformer 的早期代表，其核心思想是在深度维度上循环应用共享参数。Huginn 作为深度循环 Transformer 的后续工作，明确引用了 Universal Transformer 作为基础，并针对其潜在推理能力进行探测。因此，Universal Transformer 是 Huginn 的前身。

## 1909.01377 → 2510.25741 · `predecessor_of` · 0.85

- 来源：[[Papers/1909.01377|Deep Equilibrium Models]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：DEQ 提出通过求解平衡点实现无限深度权重共享网络，而 Ouro 的 LoopLM 架构递归应用共享 Transformer 层，两者共享权重共享和隐式深度思想。Ouro 在相关工作部分明确引用了 DEQ 及其后续工作，并指出其将循环深度扩展到大规模预训练，因此 DEQ 是 Ouro 的前身。

## 2006.08656 → 2605.19705 · `predecessor_of` · 0.85

- 来源：[[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 目标：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 理由：i-DEQ明确基于DEQ框架，并引用MDEQ作为相关工作，且i-DEQ在DEQ基础上引入惯性加速，属于对DEQ的扩展。

## 2209.11142 → 2604.18839 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2209.11142|A Generalist Neural Algorithmic Learner]]
- 目标：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 理由：两篇论文都研究神经算法推理，旨在让模型学习执行算法任务。CLRS-30论文提出通用GNN处理器，DRM论文提出去噪递归模型，都关注算法学习中的泛化和训练稳定性问题。

## 2209.11142 → 2402.13572 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2209.11142|A Generalist Neural Algorithmic Learner]]
- 目标：[[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 理由：两篇论文都采用'编码-处理-解码'或'前处理-循环-后处理'的模块化架构，并都使用循环/迭代机制进行算法推理。2209.11142使用共享GNN处理器进行多步消息传递，2402.13572使用循环Transformer执行迭代算法。两者共享'通过循环应用处理器进行迭代算法推理'这一具体机制。

## 2209.11142 → 2609.01117 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2209.11142|A Generalist Neural Algorithmic Learner]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都采用'编码-处理-解码'范式，并都使用循环/迭代机制进行推理。2209.11142使用共享的GNN处理器进行多步消息传递，而2609.01117使用循环精炼器迭代更新潜在状态。两者共享'通过循环应用处理器进行迭代精炼'这一具体机制，且都强调参数效率。

## 2301.13196 → 2502.17416 · `predecessor_of` · 0.85

- 来源：[[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：2502.17416 在相关工作部分明确引用了 2301.13196（Giannou et al., 2023），指出其研究了循环解码器模型的理论性质，证明可模拟任意图灵机，但未关注推理归纳偏置。2502.17416 在此基础上进一步研究循环模型在语言建模中的推理归纳偏置，并超越算法和上下文学习任务。因此，2301.13196 是 2502.17416 的前作，后者明确引用并扩展了前者。

## 2310.10845 → 2507.07996 · `predecessor_of` · 0.85

- 来源：[[Papers/2310.10845|CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference]]
- 目标：[[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 理由：两篇论文都研究通过重复或跳过层来动态调整深度，但2310.10845提出CoTFormer，在训练时引入循环和路由器；2507.07996提出CoLa，在测试时通过MCTS动态跳过或重复层。后者明确引用前者作为相关工作，并指出其需要特殊训练，而CoLa是纯测试时适应，因此前者是后者的前作。

## 2310.10845 → 2602.11451 · `predecessor_of` · 0.85

- 来源：[[Papers/2310.10845|CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference]]
- 目标：[[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 理由：LoopFormer 在相关工作部分明确引用 CoTFormer 作为循环 Transformer 的早期工作，并指出其固定循环次数的局限，从而提出预算条件化方法，是对 CoTFormer 的继承与发展。

## 2311.12424 → 2502.17416 · `predecessor_of` · 0.85

- 来源：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：2502.17416 在相关工作部分明确引用了 2311.12424（Yang et al., 2023），指出其研究循环模型模拟迭代算法用于上下文学习，但未关注推理归纳偏置。2502.17416 在此基础上进一步研究循环模型在语言建模中的推理归纳偏置，并超越算法和上下文学习任务。因此，2311.12424 是 2502.17416 的前作，后者明确引用并扩展了前者。

## 2311.12424 → 2606.00605 · `predecessor_of` · 0.85

- 来源：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 目标：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 理由：2311.12424 提出循环Transformer架构及训练方法，2606.00605 分析带层归一化的循环线性Transformer的训练动态，并明确引用2311.12424作为相关工作，指出其未考虑LN。2606.00605 在2311.12424基础上进一步研究，属于后续工作。

## 2311.12424 → 2605.17811 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 目标：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 理由：两篇论文都使用带输入注入的循环Transformer架构，并研究其不动点行为。2311.12424 提出输入注入形式 Y_{t+1}=M(Y_t+P) 以避免输入影响消失，而 2605.17811 研究不对称输入注入（AIR）如何诱导功能特化。它们共享输入注入这一具体机制，但研究目的不同（前者用于上下文学习，后者用于角色分工）。

## 2402.13572 → 2603.08082 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 目标：[[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 理由：两篇论文都研究循环Transformer中迭代计算的位置与分配问题，前者提出AlgoFormer将计算划分为前处理、循环和后处理，后者系统比较不同计算放置轴（如绑定、双流）对泛化的影响，均关注如何有效利用循环深度。

## 2405.16039 → 2601.21582 · `predecessor_of` · 0.85

- 来源：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 目标：[[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]]
- 理由：MoEUT是较早的稀疏深度循环Transformer工作，Dreamer明确引用MoEUT并指出其缺乏稀疏基线比较且依赖多层DR核心，而Dreamer采用单层DR核心并引入深度注意力等新机制，是对MoEUT的改进和扩展。

## 2405.16039 → 2605.09165 · `predecessor_of` · 0.85

- 来源：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 目标：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 理由：2605.09165 明确引用 MoEUT 作为相关工作，并指出其结合了多种架构改动，无法隔离稀疏专家对循环扩展性的单独影响，从而在受控对比中聚焦于 MoE 层的作用，是对 MoEUT 的后续研究。

## 2409.15647 → 2602.08864 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 目标：[[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]]
- 理由：两篇论文都研究循环Transformer中的自适应计算（步数/深度）问题，并关注计算分配是否与任务复杂度对齐。2409.15647提出自适应步数循环Transformer以提升长度泛化，2602.08864则系统评估token级自适应计算是否与复杂度对齐，并发现自适应计算不带来算法泛化。两者共享核心研究问题：循环模型中自适应计算的有效性及其与任务复杂度的关系。

## 2410.01405 → 2605.18797 · `predecessor_of` · 0.85

- 来源：[[Papers/2410.01405|On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding]]
- 目标：[[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 理由：2410.01405 建立循环Transformer的逼近率并揭示其架构局限性，2605.18797 诊断循环Transformer训练不稳定性并提出全循环架构和注意力注入，两者均针对循环Transformer的架构缺陷，但2605.18797 未明确引用2410.01405，且研究问题不同（逼近率 vs 训练稳定性），故为弱相关。

## 2502.05171 → 2502.17416 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：两篇论文都研究循环Transformer（recurrent/looped transformers）在隐空间中进行推理，以扩展测试时计算或提升推理能力，并都关注与思维链（CoT）的对比。

## 2502.05171 → 1807.03819 · `extends` · 0.85

- 来源：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 目标：[[Papers/1807.03819|Universal Transformers]]
- 理由：Huginn 明确将 Universal Transformer 作为相关工作，并指出其训练目标（截断展开）与 UT 的差异，同时继承了 UT 的循环深度思想，但在架构、训练目标和规模上进行了扩展，属于对 UT 的延伸和发展。

## 2502.05171 → 1909.01377 · `extends` · 0.85

- 来源：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 目标：[[Papers/1909.01377|Deep Equilibrium Models]]
- 理由：Huginn 论文明确将 DEQ 作为相关工作，并指出其训练目标（推动轨迹到不动点）与本文的截断展开目标不同，但 Huginn 采用了 DEQ 的核心思想——在隐空间中通过循环深度进行推理，并扩展了 DEQ 的架构和训练方法，使其能够在大规模语言模型上实现测试时计算扩展。因此，Huginn 在 DEQ 的基础上进行了扩展。

## 2502.05171 → 2603.08391 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 目标：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 理由：两篇论文都采用循环Transformer架构，通过迭代应用共享层来增加有效深度，并都关注循环带来的推理能力提升及其与参数容量的权衡。

## 2502.17416 → 2605.30757 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都研究循环Transformer的推理能力与链式思维（CoT）的关系，但角度不同：前者从归纳偏置和模拟CoT的能力出发，后者从持久记忆预算和复杂性分离出发。它们共同关注循环模型在推理中的表达限制，但研究问题不完全一致，因此置信度中等偏高。

## 2502.17416 → 2605.23872 · `predecessor_of` · 0.85

- 来源：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：目标论文明确将源论文列为相关工作，并指出其方法（训练时循环）无法直接应用于冻结的预训练模型，从而引出其训练无关的循环方法。源论文提出循环Transformer在推理任务上的优势，目标论文则将其扩展到无需训练的推理时循环，是对源论文方法的直接延伸和对比。

## 2502.17416 → 2605.26106 · `predecessor_of` · 0.85

- 来源：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：2502.17416 提出循环Transformer在自回归语言模型中的推理归纳偏置，2605.26106 将其思想扩展到掩码扩散语言模型，并明确引用2502.17416作为相关工作，指出其聚焦参数效率而本文关注训练计算效率。

## 2506.21734 → 2507.02199 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2506.21734|Hierarchical Reasoning Model]]
- 目标：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 理由：两篇论文都关注潜在推理（latent reasoning）的有效性：HRM提出层级循环架构实现潜在推理，而Huginn探测研究检验深度循环Transformer是否涌现潜在CoT。两者都针对循环架构中的潜在推理机制，但HRM是提出方法，Huginn是评估方法，研究问题高度一致。

## 2506.21734 → 2608.08113 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2506.21734|Hierarchical Reasoning Model]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都针对循环Transformer中的自适应深度/停止机制问题。2606.29983关注训练时停止调度的选择对长度外推稳定性的影响，2607.20519诊断学习到的暂停门与轨迹形成的耦合问题，均聚焦于循环深度选择与停止规则的设计。

## 2506.21734 → 2510.25741 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2506.21734|Hierarchical Reasoning Model]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：两篇论文都采用循环Transformer架构在潜在空间进行迭代推理，并引入自适应计算时间机制（HRM的Q-learning停止决策与Ouro的熵正则化门控），共享'循环深度+自适应停止'这一具体机制。

## 2507.02199 → 2502.05171 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 目标：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 理由：两篇论文都聚焦于深度循环Transformer的隐空间推理能力，特别是潜在思维链（latent CoT）是否存在及其效果。Huginn论文提出通过循环深度实现隐空间推理，而探测论文则直接检验该模型是否真的涌现出潜在CoT，研究问题高度一致。

## 2507.02199 → 2602.07845 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 目标：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 理由：两篇论文都关注循环架构中的潜在推理（latent reasoning），并探讨其相对于显式思维链（CoT）的优势和局限性。2507.02199 研究深度循环 Transformer 是否表现出潜在思维链，而 2602.07845 提出在潜在空间进行迭代推理的 VLA 模型，以克服 CoT 在连续动作空间中的不足。两者都针对潜在推理的有效性和可解释性这一核心问题。

## 2507.07996 → 2608.08113 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都通过循环或重复Transformer层来增强推理能力，但CoLa在测试时对预训练LLM的层进行动态跳过/重复，而ReLIT在冻结骨干上训练递归块进行潜在空间迭代细化。两者共享'循环层以增加有效深度'的机制，但实现方式不同（测试时搜索 vs 训练递归块）。

## 2507.10524 → 2607.16051 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都研究循环Transformer在预训练计算预算下的效率问题，MoR关注参数共享与自适应计算，Loopie关注层循环与计算匹配的缩放，都旨在提升循环架构在固定计算下的性能。

## 2507.10524 → 2609.01343 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer中参数共享与自适应计算/深度扩展的权衡，并都关注在固定计算预算下提升效率。MoR强调统一参数共享与token级自适应深度，SMELT则强调在匹配FLOPs、参数和KV cache下循环带来的架构优势。两者核心问题一致：如何通过循环结构在有限参数下获得更深网络的效果。

## 2509.23314 → 2605.23872 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：两篇论文都关注循环深度Transformer的测试时计算分配问题。2509.23314研究循环深度Transformer的早停准则，2605.23872提出在冻结模型上循环层以提升性能，两者都涉及在推理时如何有效利用循环深度，但具体方法不同。

## 2509.23314 → 2606.18524 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文都研究循环深度Transformer的稳定性与超参数迁移问题，但角度不同：前者关注推理时的早停准则，后者关注训练时的残差缩放。它们共享对循环迭代几何和稳定性的关注，但研究问题并不完全一致。

## 2509.23314 → 2511.07384 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 目标：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 理由：两篇论文都研究循环深度Transformer（参数共享的循环块）的测试时计算扩展，都关注循环迭代的几何或训练动态，并都涉及自适应深度或循环次数调度。它们共享循环Transformer这一具体机制，并研究其训练或推理效率。

## 2510.25741 → 2507.02199 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 目标：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 理由：两篇论文都关注循环Transformer中的潜在推理（latent reasoning）问题，但角度不同：2507.02199探测Huginn是否表现出潜在思维链，而2510.25741提出LoopLM架构并研究其潜在推理能力。它们共享对循环深度模型内部推理机制的研究兴趣，但研究问题不完全一致（前者是探测验证，后者是架构设计与扩展），因此属于同一问题域但非完全相同的具体问题。

## 2510.25741 → 2608.08113 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都关注潜在推理和循环深度，Ouro探索大规模预训练下的循环语言模型，ReLIT探索将递归块嵌入冻结骨干以实现潜在推理，它们都试图通过循环深度提升推理能力。

## 2510.25741 → 2502.05171 · `extends` · 0.85

- 来源：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 目标：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 理由：目标论文提出在隐空间中通过循环深度扩展测试时计算，源论文将其推广到大规模预训练（7.7T tokens），并引入自适应计算门控和熵正则化，在更大规模上验证了循环深度作为扩展轴的有效性。源论文明确引用目标论文作为相关工作，并指出其工作是在更大规模上的扩展。

## 2510.25741 → 2606.04438 · `predecessor_of` · 0.85

- 来源：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 目标：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 理由：两篇论文都研究循环Transformer架构，但2510.25741（Ouro）是稠密循环LM，而2606.04438（LoopMoE）将其扩展到MoE主干，并明确引用了Ouro作为相关工作，指出其稠密循环的局限。LoopMoE在Ouro的基础上引入稀疏专家路由，属于对前作的扩展和后续工作。

## 2510.25741 → 1603.08983 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 目标：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 理由：两篇论文都提出了在循环神经网络/Transformer中通过门控机制实现自适应计算步数的方法，具体机制包括在每个时间步计算终止概率、累积概率达到阈值后停止、以及使用平均场或类似方式更新状态。Ouro论文明确引用了ACT作为相关工作，并采用了类似的累积概率阈值和门控训练方法。

## 2511.07384 → 2607.16051 · `predecessor_of` · 0.85

- 来源：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：2511.07384 提出将预训练非循环语言模型转换为深度循环模型的方法，而 2607.16051 研究循环 Transformer 在相同预训练计算预算下能否匹配或超越标准 Transformer，并提出了层循环和计算匹配的缩放配方。后者明确引用了前者的相关工作（如深度循环 Transformer 的预训练方法），并在此基础上进一步探索了循环架构的扩展性。

## 2602.05999 → 2604.15259 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 目标：[[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 理由：两篇论文都研究循环架构（IRU和循环Transformer）的测试时计算扩展能力。2602.05999形式化计算受限策略，证明更多计算能解决更难问题并泛化到更长视野，而2604.15259研究循环Transformer的稳定性与泛化，关注哪些架构选择能让模型外推到更难的问题。两者都关注循环模型通过增加迭代次数来提升推理能力，但具体问题不同：前者是RL策略，后者是Transformer的稳定性。

## 2602.05999 → 2605.30757 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文均聚焦于循环架构（或循环 Transformer）在推理中的计算与记忆资源限制问题。2602.05999 形式化计算受限策略，证明更多计算能解决更难问题并泛化到更长视野；2605.30757 则证明压缩循环 Transformer 的推理能力受持久状态大小限制，即使增加循环步数也无法超越小空间推理。两者都关注循环模型的计算深度与记忆预算对表达能力的影响，研究问题高度一致，尽管一个在 RL 领域、一个在形式语言领域，但核心问题相同。

## 2602.07845 → 1909.01377 · `extends` · 0.85

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/1909.01377|Deep Equilibrium Models]]
- 理由：RD-VLA 将 DEQ 的深度均衡思想扩展到视觉-语言-动作模型，通过权重共享的循环块在潜在空间迭代精炼，实现恒定内存和自适应计算。两者共享核心机制：将深度视为固定点迭代，使用隐式微分或截断BPTT训练，并强调常数内存。RD-VLA 明确引用 DEQ 作为相关工作，并借鉴其思想。

## 2602.07845 → 1603.08983 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 理由：两篇论文都使用循环网络中的自适应计算机制，通过可学习的终止条件动态调整计算步数。RD-VLA在潜在空间进行迭代精炼，并使用基于KL散度的停止准则，与ACT的终止单元和累积概率阈值机制在核心思想上高度一致。

## 2602.07845 → 2602.09080 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 理由：两篇论文都采用循环Transformer架构，通过权重共享的循环块在潜在空间进行迭代精炼，以实现自适应计算和测试时扩展。RD-VLA在机器人VLA模型中应用循环动作头，RecursiveVLM在多模态大模型中应用递归连接器，两者共享'权重共享循环块'这一具体机制，且都强调在潜在空间迭代细化而非输出空间推理。

## 2602.07845 → 2604.12946 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 理由：两篇论文都采用循环架构（recurrent/looped）在潜在空间进行迭代推理，并利用截断时间反向传播（TBPTT）训练，且都关注测试时计算扩展。RD-VLA在机器人VLA模型中应用循环块进行潜在迭代精炼，Parcae在语言模型中应用循环块进行稳定训练和缩放。两者共享'循环迭代推理'和'截断反向传播'的具体机制，但应用领域不同。

## 2602.09080 → 2605.30215 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 理由：两篇论文都采用循环Transformer架构，通过共享权重的循环块进行迭代细化，并支持推理时可变步数。RecursiveVLM在多模态大模型中应用递归连接器，DéjàView在多视图三维重建中应用循环块。两者共享'权重共享循环块'和'可变步数训练'的具体机制，且都强调在潜在空间迭代细化。

## 2602.09080 → 2607.28751 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 理由：两篇论文都采用循环Transformer架构，在固定token工作空间内沿深度扩展计算，并引入可学习的循环状态（递归连接器/检索寄存器）来跨步传递信息，且都强调中间步骤的单调改进或质量保证。

## 2602.10520 → 2605.26733 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2602.10520|Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models]]
- 目标：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 理由：两篇论文都针对循环语言模型（LoopLM）在强化学习或测试时扩展中遇到的稳定性与性能问题。RLTT 指出标准 RL 目标（GRPO）与 LoopLM 内部多步计算不匹配，导致训练失败；STARS 则诊断出 LoopLM 在测试时深度扩展时性能崩溃，源于潜在动力学不稳定。两者都关注如何让循环深度计算可靠地提升推理能力，属于同一研究问题。

## 2602.11451 → 2605.11011 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 目标：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 理由：两篇论文都致力于解决循环Transformer在可变计算预算下的推理问题，并都关注表示崩溃和训练稳定性。LoopFormer通过时间/步长条件化和捷径一致性训练实现弹性深度，而LoopUS通过后训练将预训练LLM转换为循环架构，并采用选择性门控和随机深度监督来稳定循环。它们共享核心问题：如何使循环模型在深度变化时保持稳定和有效。

## 2602.11698 → 2605.20613 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2602.11698|SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion]]
- 目标：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 理由：两篇论文都采用循环 Transformer 架构：SpiralFormer 通过多分辨率递归调度在循环 Transformer 中实现层级依赖学习，HRM-Text 采用双时间尺度层级循环架构。两者都关注循环深度带来的收益，并都引用了循环 Transformer 的相关工作。

## 2602.11698 → 2605.28919 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2602.11698|SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion]]
- 目标：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 理由：两篇论文都研究循环Transformer的变体，但具体机制不同：2602.11698 提出多分辨率递归调度，在不同循环迭代上使用不同序列分辨率；2605.28919 提出分层循环模块和自适应暂停机制。两者都涉及循环Transformer的递归更新，但具体机制（多分辨率 vs 分层循环）有辨识度差异，且两篇论文没有相互引用，因此不构成前作关系。但两者都关注循环Transformer的推理能力，且都涉及自适应计算，因此可视为使用相同机制（循环Transformer）但具体实现不同。

## 2603.01914 → 2605.12466 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：两篇论文都针对循环语言模型/循环Transformer在推理时使用固定迭代次数导致计算分配次优的问题，提出自适应深度机制。AdaPonderLM实现token级自适应深度，Attractor Models通过不动点求解实现自适应细化，均旨在解决固定迭代次数的局限性。

## 2603.01914 → 2605.26106 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都使用循环Transformer架构，并都引入了自适应停止机制（基于隐藏状态变化或门控概率）来动态调整循环次数，以实现推理时计算的自适应分配。它们共享了'循环+自适应停止'这一具体机制。

## 2603.04971 → 2605.09165 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 目标：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 理由：两篇论文都使用跨层共享专家池的MoE机制来增强循环或深度模型。2603.04971提出MOUE，通过跨层复用专家池引入虚拟宽度；2605.09165将稠密FFN替换为top-k MoE以解决循环语言模型的表达瓶颈。两者都利用MoE的稀疏激活和跨层参数共享来提升模型容量和效率。

## 2603.05234 → 2605.21488 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2603.05234|Recursive Inference Machines for Neural Reasoning]]
- 目标：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 理由：两篇论文都研究迭代式潜在推理模型在测试时扩展计算的问题，并都关注如何通过改进训练或架构来提升推理性能。RIM框架统一了TRM等模型，而EqR则从吸引子动力学角度分析迭代推理，两者都旨在解决固定计算深度限制和测试时扩展的可靠性问题。

## 2603.08391 → 2608.17981 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都关注循环Transformer的容量限制问题，并试图通过外部记忆或跨层信息流动来增强模型的状态追踪和知识存储能力。2603.08391通过记忆库补充容量，2608.17981通过再循环实现状态追踪，两者都旨在提升循环模型的表达能力。

## 2603.08391 → 2605.07721 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 目标：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 理由：两篇论文都研究循环Transformer，并引入可学习的门控机制来更新隐藏状态或记忆，以解决循环模型容量或内存问题。2603.08391使用门控记忆集成，2605.07721使用门控更新KV缓存，两者共享'门控循环更新'这一具体机制。

## 2603.19714 → 2607.20519 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都关注循环语言模型（LoopLMs）中自适应深度和退出机制的问题。LoopRPT 指出动态早退机制（如 Ouro 中的）引入不稳定性和信用分配问题，而 2607.20519 系统诊断了学习到的暂停门与轨迹形成的纠缠问题。两者都针对循环模型中退出策略与潜在推理的耦合问题，但研究角度不同（前者提出强化预训练框架，后者进行诊断分析）。

## 2603.19714 → 2605.20670 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都研究循环语言模型（LoopLM/Looped Transformer），并针对其计算效率或训练问题进行改进。LoopRPT 针对循环语言模型的强化预训练，LT2 针对循环 Transformer 的注意力机制替换，两者共享循环架构这一具体机制，并都关注循环带来的计算开销问题。

## 2603.21676 → 2605.30757 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2603.21676|Thinking Deeper, Not Longer: Depth-Recurrent Transformers for Compositional Generalization]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都研究循环Transformer的推理能力与计算深度/记忆的关系，但2603.21676关注深度循环的稳定性与泛化，2605.30757关注压缩循环的记忆限制，问题高度一致但角度不同。

## 2604.07822 → 2608.18171 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.07822|Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两篇论文都研究循环Transformer/语言模型，并都通过受控实验评估其组合泛化能力。2604.07822研究循环深度Transformer在隐式推理中的系统泛化和深度外推，2608.18171研究循环语言模型在组合式工具调用中的表现。两者共享循环架构和组合任务设置，但具体机制（隐式推理 vs 工具调用）不同，且没有直接引用关系。

## 2604.09168 → 2608.04879 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇论文都研究循环视觉Transformer（looped vision transformers）的架构与训练，关注参数共享、循环深度与性能的权衡，以及训练稳定性问题。ELT提出弹性循环Transformer和ILSD训练，bViT则对单块循环ViT进行受控实证研究，两者共享相同的研究问题：如何有效训练循环视觉Transformer并理解其行为。

## 2604.09168 → 2606.00114 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 目标：[[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 理由：两篇论文都采用递归Transformer架构，通过权重共享的循环块实现参数效率，并利用动态深度调整（任意时推理/自适应深度）在推理时灵活控制计算量。具体机制包括：共享循环块、动态深度调整、以及通过蒸馏或停止分数训练中间状态。

## 2604.09870 → 2605.20670 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.09870|Relational Preference Encoding in Looped Transformer Internal States]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都研究循环Transformer（looped transformer）的内部迭代状态或循环机制，但具体机制不同：前者关注偏好编码的探针分析，后者关注用线性/稀疏注意力替换二次注意力以提升效率。它们共享'循环迭代'这一宽泛概念，但缺乏有辨识度的具体机制。因此不满足uses_same_mechanism的高标准。

## 2604.09870 → 2605.30757 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.09870|Relational Preference Encoding in Looped Transformer Internal States]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都研究循环Transformer（looped transformer）的内部状态或循环机制，但具体机制不同：前者关注偏好编码的探针分析，后者关注压缩循环状态的计算复杂性。它们共享'循环Transformer'这一宽泛主题，但具体机制（探针 vs. 复杂性分析）不具辨识度，因此不构成强关系。

## 2604.11791 → 2605.12466 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：两篇论文都研究循环语言模型（looped language models）的内部动态和不动点行为，但角度不同：前者进行机制分析，后者提出新的架构（Attractor Models）以解决循环模型的不稳定性和内存问题。它们都关注循环模型中的不动点收敛和推理阶段，但研究问题不完全一致，前者是分析性问题，后者是构建性问题。然而，它们都涉及循环模型中的不动点收敛和推理阶段，且后者引用了前者的工作（Blayney et al. 2026），表明它们处理的是同一类问题。

## 2604.11791 → 2605.30757 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都研究循环Transformer的推理能力与内部动态，但角度不同：前者从机制分析角度研究循环块内的阶段与不动点，后者从理论复杂性角度研究压缩循环的记忆限制。它们都关注循环模型的潜在状态与推理能力，但研究问题不完全一致，因此置信度中等。

## 2604.12946 → 2502.05171 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 理由：两篇论文都聚焦于循环深度语言模型（looped/recurrent-depth LMs）的训练不稳定问题，并探索通过循环深度扩展测试时计算。Parcae 明确将 RDM（即 Huginn）作为其要解决的不稳定性的主要实例，并提出了稳定性约束。

## 2604.12946 → 2507.02199 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 理由：两篇论文都研究深度循环Transformer（如Huginn）的潜在推理机制，但角度不同：2507.02199探测潜在CoT是否存在，2604.12946则从稳定性角度分析循环架构。它们共同关注循环模型内部状态的可解释性和稳定性，但研究问题不完全一致，因此置信度中等偏高。

## 2604.12946 → 2510.25741 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：两篇论文都研究循环语言模型（Looped Language Models）在大规模预训练中的扩展行为，并关注训练稳定性问题。Parcae 明确提到先前循环模型训练不稳定，而 Ouro 也观察到类似问题并采用熵正则化等策略。两者共享核心研究问题：如何在固定参数预算下通过循环深度实现可预测的扩展。

## 2604.12946 → 2605.12466 · `predecessor_of` · 0.85

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：Attractor Models 明确将 Parcae 作为其循环语言模型基线之一，并指出其训练内存随循环数线性增长、推理时增加循环会导致性能下降等缺点，从而提出通过不动点求解和隐式微分来克服这些问题。这构成了对 Parcae 的直接继承与改进。

## 2604.14442 → 2605.20613 · `predecessor_of` · 0.85

- 来源：[[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 目标：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 理由：两篇论文都研究HRM架构在语言建模中的应用。2604.14442提出HRM-LM，将HRM用于语言建模，并指出其优势；2605.20613进一步提出HRM-Text，在HRM基础上引入MagicNorm、任务完成目标等改进，实现高效预训练。后者明确引用前者作为相关工作，并在此基础上发展，因此前者是后者的前作。

## 2604.15259 → 2605.30757 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都研究循环Transformer的测试时计算扩展能力，关注架构选择（如循环状态大小、归一化）如何影响模型外推到更难问题的能力。2604.15259从稳定性角度分析recall和外层归一化的必要性，2605.30757从记忆预算角度分析压缩循环状态的表达能力限制，两者共同关注循环Transformer在测试时深度扩展的泛化与稳定性问题。

## 2604.15259 → 2607.10681 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 目标：[[Papers/2607.10681|LayerNorm as Implicit Gain Control in Looped Transformers]]
- 理由：两篇论文都研究循环Transformer的稳定性问题，但角度不同：前者关注架构选择（recall、外层归一化）对泛化的影响，后者关注LayerNorm的隐式增益控制对稳定性的作用。两者都涉及循环动力学的稳定性分析，但研究问题不完全一致，前者更关注泛化，后者更关注稳定性机制。

## 2604.17224 → 2605.19943 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.17224|LASER: Low-Rank Activation SVD for Efficient Recursion]]
- 目标：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 理由：两篇论文都聚焦于Tiny Recursive Models（TRM）的递归推理机制，研究其潜在状态的计算特性。LASER研究TRM激活的低维子空间结构以压缩内存，PTRM研究TRM确定性递归可能陷入次优解的问题，两者都针对TRM的递归计算机制本身，但研究问题不同（内存压缩 vs 推理质量），故为同一问题域但非完全一致。

## 2604.17224 → 2608.08113 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.17224|LASER: Low-Rank Activation SVD for Efficient Recursion]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都关注递归模型（TRM）的潜在推理，并针对其训练或推理中的内存和计算效率问题提出改进。LASER解决激活内存瓶颈，ReLIT通过冻结骨干和递归块实现参数高效推理。

## 2604.17224 → 2605.20784 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.17224|LASER: Low-Rank Activation SVD for Efficient Recursion]]
- 目标：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 理由：两篇论文都研究递归模型（TRM）中的激活或状态，并利用低维子空间或局部性进行压缩或分析。LASER利用激活的低维线性子空间进行压缩，而交互局部性论文通过SAE特征和激活修补分析状态的空间局部性，两者都涉及对递归状态的低维或局部结构的利用。但具体机制不同：LASER使用幂迭代更新低秩基，而交互局部性使用SAE和激活修补。因此，它们共享对递归状态低维结构的关注，但具体方法不同，属于uses_same_mechanism。

## 2604.18839 → 2605.19943 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 目标：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 理由：两篇论文都针对 TRM 的确定性递归在推理时可能陷入次优解的问题，但解决方案不同：DRM 通过训练时引入扩散式噪声损坏来改进，PTRM 则通过推理时注入噪声并并行采样来改进。两者研究问题高度一致，但方法不同。

## 2604.18839 → 2606.18206 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 目标：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 理由：两篇论文都针对循环Transformer在推理任务中的训练和泛化问题，但提出的解决方案不同：DRM通过扩散式去噪训练，FPRM通过固定点收敛和信号传播改进。它们共享研究问题但方法不同，属于同一问题的不同解决路径。

## 2604.18839 → 2605.17811 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 目标：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 理由：两篇论文都研究共享权重的循环Transformer（looped transformer）在ARC-AGI或类似任务上的应用，且都关注循环内部状态的角色分工。DRM通过扩散损坏和递归去噪训练，使模型在递归过程中逐步细化；AIR则通过不对称输入注入使共享模型对两个潜在状态产生不同功能角色。两者都涉及共享权重循环模型中的状态特化，但具体机制不同：DRM使用扩散目标，AIR使用输入不对称性。然而，两者都利用循环深度和状态区分来提升推理能力，且都基于TRM架构。因此，它们共享了'共享权重循环Transformer'这一具体机制，但具体实现不同。

## 2604.18839 → 2605.20784 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 目标：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 理由：两篇论文都研究循环Transformer（TRM/HRM）在推理任务上的应用，但具体机制不同：2604.18839 提出去噪递归模型（DRM），通过扩散式目标损坏和多步递归去噪训练；2605.20784 提出交互局部性框架，通过有限噪声激活修补等探针分析循环状态的空间局部性。两者都涉及循环Transformer的递归更新，但具体机制（去噪训练 vs 激活修补）有辨识度差异，且两篇论文没有相互引用，因此不构成前作关系。但两者都关注循环Transformer的推理能力，且都涉及递归状态的处理，因此可视为使用相同机制（循环Transformer）但具体实现不同。

## 2604.21106 → 2605.12466 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：两篇论文都关注循环语言模型（looped language models）中循环次数与有效深度、训练计算和性能之间的权衡。2604.21106 通过等深度缩放定律量化每个循环的等效参数价值，而 2605.12466 提出吸引子模型以解决循环训练不稳定、内存线性增长和推理深度固定等问题。两者都旨在改进循环架构的效率和稳定性，但研究问题高度一致：如何有效利用循环深度。

## 2604.21106 → 2605.20670 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都聚焦于循环Transformer（looped transformer）的可扩展性问题：前者通过等深度缩放定律量化循环共享参数的价值（φ指数），后者则通过替换二次注意力为线性/稀疏注意力来降低循环的计算和内存成本。两者都旨在解决循环模型在训练和推理中因循环次数增加而带来的计算开销问题，但切入点不同（参数共享成本 vs 注意力复杂度）。

## 2604.21254 → 2607.16051 · `predecessor_of` · 0.85

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：2604.21254 提出Hyperloop Transformer，通过超连接改进循环Transformer的参数效率；2607.16051 提出Loopie系列循环MoE模型，在相同预训练计算预算下超越标准Transformer，并明确引用2604.21254作为相关工作，指出其聚焦参数效率而本文关注计算匹配。

## 2604.21254 → 2605.26106 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都采用循环Transformer架构，并具体使用'begin-middle-end'块结构，仅循环中间块（middle block），且都强调参数效率。Hyperloop Transformers 明确采用middle cycle策略，LoopMDM 也采用head/mid-block/tail划分并仅循环mid-block。这种共享的特定机制（选择性循环中间块）是两篇论文的核心方法。

## 2604.21254 → 2606.18023 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 理由：两篇论文都研究循环Transformer架构，并关注循环次数或循环结构对性能的影响。Hyperloop Transformers采用middle-cycle策略，仅循环中间块，而2606.18023研究并行循环Transformer中循环数的影响，两者共享循环Transformer这一具体机制，并都分析了循环带来的收益与成本。

## 2604.21999 → 2607.20519 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环Transformer中的自适应计算深度问题，特别是学习到的停止/暂停机制与训练目标之间的耦合问题。2604.21999研究ACT中的路由器初始化陷阱和深度启动初始化，2607.20519研究学习到的暂停门与轨迹形成的纠缠。两者都关注自适应深度机制的设计与诊断。

## 2604.21999 → 2608.24136 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：两篇论文都研究循环推理模型（如Universal Transformer）在Sudoku等组合推理任务上的推理能力提升，前者关注记忆token和ACT初始化，后者提出RoFB测试时干预方法，均旨在改进循环模型的推理性能。

## 2604.21999 → 2609.01117 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都采用循环精炼器（recurrent refiner）在潜在空间进行迭代推理，并都使用类似 TRM 的递归模块（快速与慢速状态）来更新潜在表示。2604.21999 在 Universal Transformer 上使用记忆 token 和 ACT，而 2609.01117 的循环精炼器明确采用 TRM 的递归模块，两者共享'通过循环更新潜在状态进行推理'的具体机制。

## 2604.27981 → 2609.01343 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都使用循环/权重共享的Transformer块来增加有效深度，并都涉及将循环块应用于部分层（中间层或全部）。2604.27981的ITS-Mina通过共享参数迭代细化，将残差混合器堆栈重复应用N次，而2609.01343的SMELT将MoE Transformer的中间一半层循环两次。两者都共享'通过重复应用共享块来增加有效深度'这一具体机制。

## 2605.06510 → 2605.09165 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 目标：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 理由：两篇论文都研究循环Transformer（权重共享层重复使用）的机制，并关注其训练稳定性和超参数迁移。2605.06510通过机制研究发现深度冗余，构建单层循环模型nanoTabPFN_looped，重复单层六次，性能与六层模型相当；2605.09165则研究循环语言模型，将稠密FFN替换为MoE层以解决扩展性缺陷，并利用循环边界作为早退点。两者共享'循环Transformer'这一具体机制，并都涉及迭代精化与深度冗余的利用。

## 2605.06510 → 2606.18524 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文都研究循环Transformer（权重共享层重复使用）的机制，并关注其训练稳定性和超参数迁移。2605.06510通过机制研究发现深度冗余，构建单层循环模型nanoTabPFN_looped，重复单层六次，性能与六层模型相当；2606.18524则从理论角度分析循环Transformer的残差缩放，提出1/N缩放以实现超参数迁移。两者共享'循环Transformer'这一具体机制，并都涉及迭代精化与深度冗余的利用。

## 2605.06609 → 2606.18524 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.06609|Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文均研究循环 Transformer 的理论性质，特别是其训练稳定性与表达能力。2605.06609 证明循环 Transformer 可实现上下文逻辑回归的归一化梯度下降，并分析其训练收敛性；2606.18524 则分析循环 Transformer 的残差缩放规则，以确保训练稳定与超参数迁移。两者都关注循环架构的权重共享特性及其对训练和表达能力的影响，核心机制——权重共享的循环 Transformer——具有高度辨识度，符合 uses_same_mechanism 关系。

## 2605.07721 → 2607.16051 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都关注循环Transformer的扩展性和效率问题，但MELT聚焦内存，Loopie聚焦计算匹配，问题不完全一致。

## 2605.07721 → 2606.18023 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 目标：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 理由：两篇论文都涉及循环Transformer中的KV缓存管理，MELT通过共享KV缓存和门控更新降低内存，而PLT通过跨循环位置偏移和门控滑动窗口注意力实现并行循环，它们都使用门控机制来管理循环中的KV缓存。

## 2605.09165 → 2605.12466 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：两篇论文都针对循环语言模型的扩展性问题提出改进：前者通过MoE替换稠密FFN，后者通过不动点求解和隐式微分。两者都旨在解决循环模型在固定计算下性能不如标准Transformer的问题，并都关注训练-推理不匹配。

## 2605.11011 → 2605.26106 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都采用选择性循环（selective looping）机制，将预训练模型的部分层作为循环块，并利用自适应早停或随机深度监督来稳定训练。它们共享'选择性循环+自适应计算'的具体机制。

## 2605.12466 → 2605.20670 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都针对循环Transformer（looped transformer）在扩展性上的核心瓶颈：循环导致的计算和内存开销随循环次数增长。Attractor Models 通过隐式微分和不动点求解实现常数内存和自适应深度；LT2 通过线性/稀疏注意力降低每次循环的二次复杂度。两者都旨在使循环架构更实用，但解决途径不同。

## 2605.12466 → 2605.23872 · `alternative_to` · 0.85

- 来源：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：两篇论文都针对循环Transformer的局限提出不同解决方案：Attractor Models通过训练时的不动点求解和隐式微分实现常数内存和自适应深度；Training-Free Looped Transformers则通过推理时的阻尼子步迭代在冻结模型上获得增益。两者方法不同但目标相似，互为替代方案。

## 2605.12578 → 2606.00114 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 目标：[[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 理由：两篇论文都采用块循环Transformer架构，通过重复应用单一Transformer块并利用状态记忆进行迭代处理，以实现参数高效和性能提升。

## 2605.16048 → 2606.18208 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 目标：[[Papers/2606.18208|Looped World Models]]
- 理由：两篇论文都采用循环Transformer/SSM架构，通过重复共享块来增加有效深度，并利用自适应计算（如早停或动态迭代）来提升推理效率。虽然一篇聚焦时间序列分类，另一篇聚焦世界建模，但它们共享了'深度循环'这一核心机制，且都强调参数共享和自适应深度。

## 2605.18464 → 2605.26106 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都使用循环Transformer或循环模块进行迭代潜在推理，并强调通过增加循环次数而非参数数量来扩展计算能力。具体机制包括：共享的循环模块、训练时随机采样循环深度、推理时自适应停止或深度扩展。这些是共享的有辨识度的具体机制。

## 2605.18464 → 2608.09888 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 目标：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 理由：两篇论文都采用循环潜在推理机制：PERL 在冻结的 CLIP 上通过共享的轻量级投影器迭代细化潜在表示，BDH-CQ 在循环记忆和潜在工作空间中迭代计算。两者都强调通过迭代计算而非增加参数来提升推理能力，且都引用了循环 Transformer 和潜在推理的相关工作。

## 2605.18464 → 2609.01117 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都使用循环精炼器在潜在空间进行迭代推理，且都强调参数效率。2605.18464在冻结CLIP上使用共享投影器进行迭代细化；2609.01117在冻结LLM上使用循环精炼器进行潜在思维修正。两者共享'循环精炼潜在表示'这一具体机制，但应用领域不同。

## 2605.18797 → 2605.26106 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都关注循环Transformer的训练不稳定问题，并提出了稳定训练的方法。FLT诊断出梯度振荡和残差爆炸，LoopMDM则通过选择性循环和随机循环次数来稳定训练。

## 2605.18797 → 2609.01343 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer的训练稳定性和扩展性，但FLT关注无参数稳定化，SMELT关注计算匹配下的缩放。

## 2605.19376 → 2608.08113 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.19376|Generative Recursive Reasoning]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都针对现有递归推理模型（如TRM）的局限性进行改进：GRAM 指出确定性递归模型无法处理多解和不确定性，ReLIT 指出纯递归模型缺乏自然语言语义理解。两者都旨在扩展递归推理模型的能力，但侧重点不同（概率多假设 vs 语义理解），属于同一研究问题下的不同子问题。

## 2605.19376 → 2605.20784 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.19376|Generative Recursive Reasoning]]
- 目标：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 理由：两篇论文都研究递归推理模型（如HRM、TRM）的内部机制，GRAM关注随机潜在轨迹和变分推断，而交互局部性则通过激活修补分析这些模型的空间局部性。两者都使用HRM和TRM作为测试平台，并关注其推理过程的内部状态。

## 2605.20613 → 2605.28919 · `extends` · 0.85

- 来源：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 目标：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 理由：CosmicFish-HRM扩展了HRM架构，将其应用于语言模型，并引入自适应暂停机制。

## 2605.20670 → 2609.01343 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer架构，共享'中间块循环'机制：LT2循环共享块以增加有效深度，SMELT采用prelude-recur-coda布局循环中间一半层。两者都强调循环次数对性能的影响，且都涉及推理时计算扩展。

## 2605.20784 → 2606.03741 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 目标：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 理由：两篇论文都研究层次化潜在推理模型（HRM）中的机制，关注高层状态与低层状态之间的交互及其对推理性能的影响。2605.20784 通过交互局部性测量高层状态更新的空间范围，2606.03741 通过子目标持久性机制调节高层对低层的引导，两者都试图理解高层状态如何影响低层处理，但研究问题不完全一致（前者关注空间局部性，后者关注时间持久性），因此置信度略低。

## 2605.20784 → 2606.26488 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：两篇论文都研究递归推理模型（HRM和TRM）的内部机制，并都使用激活修补或扰动技术来探测模型行为。2605.20784 使用有限噪声激活修补和SAE特征消融来测量交互局部性，而2606.26488 使用量化扰动和轨迹保真度来诊断压缩损伤。两者都通过干预激活来理解递归模型的计算，但具体机制不同，不过共享了“扰动激活以分析”的通用方法。

## 2605.20784 → 2608.08113 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都涉及对递归模型（HRM/TRM）的机制分析，使用激活修补或消融技术来理解模型内部状态的空间局部性。ReLIT虽然主要提出新架构，但其分析部分也使用了类似的探针方法，且都关注递归模型中的潜在推理机制。

## 2605.21488 → 2608.08113 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都关注迭代潜在推理模型在测试时扩展计算以提升推理能力的问题，并都涉及吸引子/固定点收敛的视角。EqR 研究如何通过训练干预塑造吸引子景观使测试时扩展可靠，ReLIT 则通过残差状态细化逐步塑造最终答案，两者都强调潜在动力学中的收敛行为。

## 2605.21488 → 2608.24136 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：两篇论文都研究循环推理模型（如HRM、TRM）的测试时计算扩展，都关注如何通过干预潜在动力学来提升推理性能，且都在Sudoku和Maze任务上评估。它们共享相同的基准和问题设定。

## 2605.21488 → 2607.12945 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 目标：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 理由：两篇论文都采用双状态递归推理机制，将推理状态与预测状态分离，并通过深度监督和截断反向传播训练，实现推理深度可扩展。具体机制包括：双状态更新、深度监督、截断梯度。

## 2605.23872 → 2607.16051 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都使用循环Transformer机制，但具体实现不同：前者在推理时对冻结模型进行阻尼子步迭代，后者在训练时采用层循环模式。它们共享'循环'这一宽泛机制，但具体技术细节（推理时vs训练时、块循环vs层循环）差异较大，且没有直接引用或对比。因此，虽然机制相似，但不够具体，confidence设为0.85。

## 2605.30215 → 2608.09888 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 目标：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 理由：两篇论文都采用循环潜在推理机制：DéjàView 在潜在 token 状态上重复应用共享 Transformer 块进行迭代细化，BDH-CQ 在结构化潜在工作空间中执行迭代计算。两者都将循环深度作为测试时计算轴，并强调参数效率。

## 2605.30757 → 2606.18023 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 目标：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 理由：两篇论文都研究循环Transformer的循环次数或状态大小对性能的影响。2605.30757从理论角度证明压缩循环的推理能力受持久状态大小限制，而2606.18023从实践角度研究并行循环Transformer的最佳循环数。两者都关注循环深度或状态预算与性能的关系。

## 2605.31215 → 2608.04879 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇论文都研究循环/权重共享的Transformer架构，并都涉及将残差循环块视为ODE离散化、使用固定点迭代或求解器进行推理。具体地，2605.31215将去噪器分解为显式预处理栈、隐式固定点块和显式后处理栈，并使用固定点求解器迭代；2608.04879则明确将残差循环块视为ODE，并比较不同求解器（Euler、Heun2、RK4）。两者共享'将循环块视为ODE离散化并用数值求解器迭代'这一具体机制。

## 2605.31215 → 2608.11233 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都采用固定点/循环深度机制来提升模型的计算深度，并都涉及将预训练模型改造为循环深度系统。FP-MGM使用固定点块替换部分去噪器，通过迭代次数控制有效深度；2608.11233将预训练模型改造为带权重共享循环块的架构。两者都利用权重共享和迭代计算，但应用领域不同（生成模型 vs 语言模型推理）。

## 2605.31215 → 2609.01343 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer（权重共享的Transformer块迭代应用），并关注其推理深度或计算时间。2605.31215提出固定点掩码生成模型（FP-MGM），通过共享权重的固定点块替换部分去噪器，实现自适应深度；2609.01343研究循环MoE Transformer，通过循环中间一半层增加有效深度。两者都利用权重共享的循环块来增加有效深度，并关注计算效率（训练/推理成本）。

## 2606.00114 → 2608.09444 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都涉及深度自适应推理，通过动态调整循环层数来平衡计算效率和性能，但具体机制不同：前者在图像语义通信中通过停止分数动态调整递归Transformer的深度，后者在循环语言模型推理中通过连续深度批处理调度不同token的循环次数。两者共享'自适应深度'这一核心机制，但应用场景和实现方式差异较大。

## 2606.00605 → 2607.10681 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 目标：[[Papers/2607.10681|LayerNorm as Implicit Gain Control in Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 中 LayerNorm 的作用，但角度不同：前者关注训练动态和算法隐式偏置，后者关注稳定性特性。它们都涉及 LayerNorm 对循环动力学的影响，但研究问题不完全一致，因此置信度中等。

## 2606.00605 → 2608.31067 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都研究循环Transformer（looped transformer）的深度循环机制，并关注其训练动态和稳定性。2606.00605分析带层归一化的循环线性Transformer在训练中收敛到幂法，而2608.31067提出一种通过深度感知位置编码和线性注意力实现电路归约的循环Transformer。两者都涉及循环Transformer的迭代计算和长度泛化，但具体机制不同：前者关注层归一化对训练动态的影响，后者关注位置编码和注意力机制实现精确计算。因此，它们共享循环Transformer这一宽泛机制，但具体实现和理论分析不同，属于uses_same_mechanism。

## 2606.01495 → 2606.04438 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 目标：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 理由：两篇论文都涉及循环Transformer架构，通过共享权重和循环展开来提升模型效率，但具体机制不同：CART通过冻结KV锚点和LTI门实现稳定循环，LoopMoE通过IterAdaLN和容量平衡策略实现循环MoE。两者共享'循环展开'这一机制，但实现细节和应用场景差异较大。

## 2606.03741 → openreview-chaingpt · `addresses_same_problem` · 0.85

- 来源：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都关注潜在推理（latent reasoning）中如何通过迭代计算提升推理能力，并都指出显式token序列（如CoT）的局限性。但具体研究问题不同：2606.03741聚焦于子目标持久性（commitment duration）对层次化潜在推理的影响，而ChainGPT聚焦于通过多子步状态更新和循环深度实现潜在推理。两者都试图解决潜在推理中的计算深度与效率问题，但切入点和机制不同。

## 2606.03741 → 2608.08113 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都使用层次化或递归的潜在推理机制，通过循环更新隐藏状态来逐步细化推理，并都涉及自适应计算时间或停止机制。

## 2606.04438 → 1807.03819 · `extends` · 0.85

- 来源：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 目标：[[Papers/1807.03819|Universal Transformers]]
- 理由：LoopMoE 明确将 Universal Transformer 的深度权重共享循环思想扩展到 MoE 主干，并针对其稠密循环的局限（参数与 FLOPs 耦合）提出严格受控的评估与容量平衡策略，属于对 UT 的扩展。

## 2606.04438 → 2607.00341 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 目标：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 理由：两篇论文都研究循环 Transformer 架构，并针对循环中的表示对称性或记忆问题进行改进。LoopMoE 通过迭代条件调制打破权重共享的对称性，DiscoLoop 通过同时携带离散和连续通道解决表示错位。两者都通过修改循环块的内部机制来提升循环模型的性能。

## 2606.04678 → 2608.15062 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都采用共享Transformer块循环应用于潜在序列的架构，并引入条件机制（LARM的FiLM深度条件与GRT的逐元素门控）来调节共享块在不同循环深度的行为，以解耦深度与参数并提升性能。

## 2606.06245 → 2608.03624 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都使用循环/迭代潜在状态细化机制，并采用软聚合（soft aggregation）来组合中间状态，且都强调在潜在空间进行推理以避免显式解码。MPCoT 使用多路径潜在假设的权重共享细化，并在动作解码前进行软聚合；LOOPMTP 使用循环 Transformer 的迭代细化，并通过学习的内容条件门控进行状态聚合。两者共享'迭代潜在细化 + 软聚合'这一具体机制。

## 2606.06245 → openreview-modr · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两篇论文均采用多分支潜在推理机制：MPCoT 初始化多个潜在假设并并行细化，MoDr 在循环模块中集成多个 LoRA 分支进行动态路由。两者都通过多路径探索增强推理能力，且都强调权重共享（MPCoT 共享细化算子，MoDr 共享循环块权重）以控制参数开销。尽管应用领域不同（VLA 控制 vs 语言推理），但核心机制——多分支潜在推理与权重共享——具有高度辨识度，符合 uses_same_mechanism 关系。

## 2606.06574 → 2607.00341 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2606.06574|Skip a Layer or Loop It? Learning Program-of-Layers in LLMs]]
- 目标：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 理由：两篇论文都研究如何通过循环或重复使用预训练层来提升推理能力，并都关注于解决固定深度前向传播的局限性。POLAR 通过允许跳过和重复层段来动态调整计算深度，而 DiscoLoop 则通过循环 Transformer 架构来改进多跳推理。两者都旨在通过更灵活的计算路径来超越标准的前向传播。

## 2606.06574 → 2608.08113 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.06574|Skip a Layer or Loop It? Learning Program-of-Layers in LLMs]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都使用循环/递归机制在潜在空间或层级别进行推理，并都利用冻结的预训练模型作为骨干。POLAR通过预测层执行程序（跳过/重复）在冻结LLM上实现动态推理，ReLIT则在冻结的TinyLlama骨干上嵌入可训练的递归块进行潜在推理。两者共享核心机制：在冻结的预训练模型上应用循环/递归处理，以实现高效推理。

## 2606.18023 → 2608.17981 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都通过引入跨层或跨循环的反馈连接来增强Transformer的状态追踪或细化能力，但具体机制不同：2606.18023使用并行循环Transformer（PLT）和跨循环位置偏移（CLP），而2608.17981使用再循环（recirculation）将深层激活泄漏回浅层。两者都涉及循环和状态更新，但机制细节有差异，因此属于共享同一大类机制但具体实现不同。

## 2606.18206 → 2607.20519 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环Transformer的自适应深度问题，特别是如何决定何时停止循环。FPRM提出基于固定点收敛的停止机制，而2607.20519诊断学习到的暂停门与轨迹形成之间的耦合，并探索后验读出。两者都关注循环模型的自适应计算和停止规则，但FPRM侧重于固定点收敛，而2607.20519侧重于轨迹-读出视角。

## 2606.18206 → 2608.24136 · `applies_to` · 0.85

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：FPRM提出了一种基于固定点收敛的停止机制，而RoFB是一种测试时干预方法，通过注入耦合力引导循环推理模型的潜在动力学。RoFB可以应用于FPRM等循环推理模型，以进一步提升其推理性能。虽然RoFB论文中未明确提及FPRM，但其方法适用于FPRM这类模型，且两者都关注循环推理模型的自适应计算。

## 2606.18206 → 2608.08113 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都采用循环潜在推理机制，通过迭代更新潜在状态来逐步改进推理，并都使用自适应计算时间（ACT）来决定停止循环。FPRM 使用固定点收敛作为停止信号，ReLIT 使用 ACT 机制动态决定是否停止。两者共享'循环潜在状态细化+自适应停止'这一具体机制。

## 2606.18208 → 2606.31779 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.18208|Looped World Models]]
- 目标：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 理由：两篇论文都使用循环Transformer架构（参数共享的循环块）进行潜在推理，并利用迭代细化潜在状态。LoopWM用于世界建模，LOTUS用于数学推理，但核心机制相同：通过循环迭代逐步精炼潜在表示，且都强调自适应深度。

## 2606.22462 → 2608.14856 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 目标：[[Papers/2608.14856|BRAID: Learning Equilibrium Maps in Interdependent Security Games via Weight-Tied Iterative Graph Neural Networks]]
- 理由：两篇论文都使用权重共享的循环图神经网络，通过迭代消息传递来逼近不动点或均衡，且都强调权重共享使参数数量与迭代深度无关。

## 2606.26488 → 2608.11233 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都研究递归推理模型（TRM/HRM）在压缩或改造后的行为，关注递归循环中误差累积或机制安装对推理能力的影响。2606.26488研究压缩对递归推理的破坏，2608.11233研究将预训练模型改造为递归系统以安装迭代机制，两者都聚焦于递归推理模型的内部机制与性能退化/提升。

## 2606.29983 → 2608.26556 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都研究循环Transformer在长度泛化或推理时的稳定性问题，但具体研究问题不同：前者关注训练时停止调度对跨运行方差和推理时循环深度敏感性的影响，后者关注推理动力学相（fold、Neimark-Sacker等）如何决定测试时计算缩放。两者都涉及循环深度和稳定性，但前者强调训练稳定性，后者强调推理成本由动力学相决定，问题并不高度一致。

## 2606.31796 → 2608.29376 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2606.31796|CHERRY: Compressed Hierarchical Experts with Recurrent Representational Yield]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都涉及循环Transformer或递归模型，并利用深度压缩或循环展开来增加有效深度。CHERRY通过相邻层平均压缩深度并循环展开恢复，TRM-AR通过递归共享块实现深度。两者都利用循环机制在参数效率下增加计算深度。

## 2607.02491 → 2609.01117 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都使用循环推理模型（RRM）的潜在状态来指导或增强推理，但具体机制不同：G-RRM 将 SE-RRM 的预测作为提示注入符号求解器，而 LRT 使用循环精炼器迭代精炼连续潜在思维。两者都涉及循环更新和潜在状态，但 G-RRM 关注符号求解器的搜索顺序，LRT 关注冻结 LLM 的潜在思维精炼。共享的机制是循环精炼潜在状态，但具体实现和目的不同。

## 2607.06527 → 2608.20083 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 目标：[[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]
- 理由：两篇论文都针对知识图谱问答中的多跳推理问题，都强调需要迭代或循环推理来修正中间错误，并处理语义鸿沟或方向歧义。它们都采用可微的迭代推理机制，而非单遍推理。

## 2607.06527 → 2608.17981 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都引入了跨深度和跨步骤的循环机制：RSF-GLLM 使用 GRU 引导的循环软流模块在推理步骤间传递状态，而 recirculation 将深层激活泄漏回浅层实现跨步骤循环。两者都旨在通过循环连接增强状态追踪或推理能力，且都强调与纯深度循环（如 looped transformer）的区别。

## 2607.10110 → 2607.20519 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环语言模型中的自适应深度或退出机制，旨在提高推理效率。CHASE 关注状态空间模型中的缓存孔问题，而后者诊断循环 Transformer 中自适应深度的轨迹-读出耦合问题。两者都涉及如何决定循环步数或何时退出，以平衡计算和性能。

## 2607.10541 → 2608.17981 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文均通过引入循环或递归机制来增强 Transformer 或推荐模型的状态追踪与精炼能力。RecRec 通过共享递归模块精炼潜在偏好状态，并引入校正门控防止漂移；Recirculation 通过将深层激活泄漏回浅层实现状态追踪，两者都利用循环更新来迭代改进表示，且都强调轻量级、免训练或低参数开销。尽管应用领域不同（推荐 vs 语言模型），但核心机制——循环精炼潜在状态——具有高度辨识度，符合 uses_same_mechanism 关系。

## 2607.10681 → 2607.20519 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2607.10681|LayerNorm as Implicit Gain Control in Looped Transformers]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环Transformer的稳定性/自适应深度问题。2607.10681分析pre-LayerNorm循环Transformer的稳定性特性，2607.20519诊断循环Transformer中的自适应深度。两者都关注循环Transformer的动力学行为，但具体问题不同（稳定性vs自适应深度）。

## 2607.15456 → 2607.18618 · `applies_to` · 0.85

- 来源：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 目标：[[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 理由：LLA论文提出的跨循环KV缓存压缩方法直接应用于循环Transformer（如Ouro模型），而LatentMT论文使用Ouro-2.6B-Thinking作为骨干进行机器翻译。LLA的压缩技术可应用于LatentMT的推理阶段，以减少KV缓存占用，提升服务效率。

## 2607.15456 → 2608.15062 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都研究循环权重共享Transformer，并都采用前奏-共享-尾声架构（prelude-shared-coda），且都关注循环轴上的低秩结构或门控机制来改善循环深度。具体地，LLA在循环轴上压缩KV缓存，GRT通过门控控制共享块的更新，两者都针对循环深度带来的内存或表示问题，但机制不同。然而，它们共享了循环权重共享Transformer和prelude-shared-coda架构这一具体机制，且都引用了Universal Transformers和Huginn等相同基础工作。

## 2607.16051 → 2608.15062 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2607.16051|Loop the Loopies!]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都研究循环Transformer在固定计算预算下与标准Transformer的比较，并针对循环深度与参数解耦的问题提出不同架构方案。

## 2607.16051 → openreview-modr · `predecessor_of` · 0.85

- 来源：[[Papers/2607.16051|Loop the Loopies!]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：目标论文明确基于源论文所采用的Huginn架构（深度循环Transformer），并针对其单一链式传播的局限性提出多分支动态路由改进。源论文展示了循环MoE语言模型在大规模预训练中的优势，目标论文则在其基础上增强推理的适应性和探索性。

## 2607.18618 → 2608.08113 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都采用冻结的预训练语言模型作为骨干，并附加轻量可训练模块进行潜在空间中的循环迭代推理。LatentMT 使用冻结的 Ouro 骨干加 LoRA 适配器，ReLIT 使用冻结的 TinyLlama 加递归块。

## 2607.18618 → 2609.01117 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都使用循环（递归）潜在推理机制：LatentMT 使用循环语言模型在隐藏状态中迭代精炼，LRT 使用循环精炼器迭代精炼潜在思维。两者都强调在潜在空间中进行多步迭代计算，而非显式思维链。

## 2607.20519 → 2608.08113 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都关注循环Transformer中的自适应计算时间（ACT）问题，并都指出学习到的暂停门（halting gate）存在局限性，探索了替代的停止规则（如置信度读出或自适应停止）。它们研究的问题高度一致：如何为循环模型设计有效的自适应停止机制。

## 2607.20519 → 2608.18222 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 目标：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 理由：两篇论文都研究循环Transformer/循环深度推理器在测试时增加迭代深度的影响，并诊断为何额外深度不能可靠提升性能。2607.20519从轨迹-读出视角诊断自适应深度，2608.18222从动力学状态（settling/marginal/drifting）角度研究测试时深度外推。两者都关注循环模型如何有效利用测试时计算，且都涉及固定先验/固定点目标等训练干预。

## 2607.27656 → 2608.15062 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都针对循环Transformer中共享块导致表示多样性受限的问题，提出通过门控或锚点机制来改善循环深度下的表示质量。

## 2607.28751 → 2608.08113 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都采用循环Transformer架构，通过参数共享的循环块沿深度扩展计算，并引入额外的可学习状态（寄存器或门控聚合）来引导循环过程。它们都关注循环深度带来的计算扩展，并针对循环中的中间状态缺乏引导问题提出解决方案。

## 2607.28989 → 2608.04879 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇论文都研究隐式层/循环网络，通过固定点迭代或循环块进行推理，并关注其推理深度或计算时间。2607.28989提出SILVA Networks，将隐式层的固定点更新分解为刺激、局部交互、全局交互、阻尼和读出五个显式组件；2608.04879研究单块循环视觉Transformer（bViT），通过重复应用一个共享块进行图像识别。两者都利用固定点迭代或循环机制，并关注求解器动力学或推理深度。

## 2607.28989 → 2608.14856 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 目标：[[Papers/2608.14856|BRAID: Learning Equilibrium Maps in Interdependent Security Games via Weight-Tied Iterative Graph Neural Networks]]
- 理由：两篇论文都研究隐式层/循环网络，通过固定点迭代或循环块进行推理，并关注其推理深度或计算时间。2607.28989提出SILVA Networks，将隐式层的固定点更新分解为刺激、局部交互、全局交互、阻尼和读出五个显式组件；2608.14856提出BRAID，一种基于权重共享迭代图神经网络的单次前向均衡求解器，通过将最佳响应动力学摊销为一次前向传播。两者都利用固定点迭代或循环机制，并关注求解器动力学或推理深度。

## 2608.03624 → 2609.01117 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都研究在循环架构中进行潜在空间推理，并针对循环模型中潜在状态缺乏引导或计算不足的问题提出改进。LOOPMTP 通过软对齐未来 token 嵌入来引导中间状态，LRT 则通过任务专用提议器和循环精炼器来生成和精炼潜在思维。两者都旨在提升循环模型的推理能力，且都关注潜在状态的利用和精炼。

## 2608.04879 → 2608.09888 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 目标：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 理由：两篇论文都使用循环/递归架构在潜在空间进行迭代推理，并强调参数共享和计算深度与参数解耦。2608.04879研究单块循环视觉Transformer（bViT）的循环机制，2608.09888提出BDH-CQ结合循环记忆更新和潜在空间迭代推理。两者共享'循环潜在推理'这一具体机制，但应用领域不同（视觉vs ARC任务）。

## 2608.08113 → 2608.17981 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都关注Transformer在推理时的计算效率和状态追踪能力，都通过引入循环机制（递归块或再循环）来增强模型在潜在空间中的迭代处理，且都强调无需重新训练或仅训练轻量模块。

## 2608.08113 → 2609.01343 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都探索了循环 Transformer 架构：ReLIT 在冻结的 LLM 骨干上嵌入轻量递归块进行潜在推理，SMELT 在 MoE Transformer 中循环中间一半层。两者都关注循环深度带来的收益，并都引用了循环 Transformer 的相关工作。

## 2608.08888 → 2608.18230 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2608.08888|Full-bandwidth transformer]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环/递归 Transformer 架构中的计算分配问题。2608.08888 关注通过潜在反馈加宽自回归反馈通道，2608.18230 关注在块内部循环哪个算子（混合器 vs FFN）。两者都旨在提高循环模型的计算效率，但具体问题不同。

## 2608.09444 → 2609.01117 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都涉及循环语言模型或循环推理模型，都关注如何高效利用循环深度进行推理，并都涉及自适应深度或循环次数的调度。它们共享循环Transformer这一具体机制，并研究其训练或推理效率。

## 2608.09888 → 2608.11233 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都采用循环潜在推理机制：BDH-CQ 在循环记忆和潜在工作空间中迭代计算，而 2608.11233 通过将预训练模型改造为权重共享的循环块来安装迭代潜在计算机制。两者都强调通过循环深度而非参数数量来增强推理能力，并都引用了循环 Transformer 和潜在推理的相关工作。

## 2608.11352 → 2608.29376 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都采用递归/循环机制来增加模型的有效深度，并都引用了Universal Transformer作为相关工作。2608.11352将解码器层视为ODE离散化，用高阶Runge-Kutta替代残差更新，本质上是循环应用同一解码器函数；2608.29376则通过递归共享块增加有效深度。两者共享'通过循环增加深度'这一具体机制，且都明确提及Universal Transformer作为基础。

## 2608.14856 → 2608.29376 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.14856|BRAID: Learning Equilibrium Maps in Interdependent Security Games via Weight-Tied Iterative Graph Neural Networks]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都使用权重共享的迭代网络（GNN或Transformer）来模拟递归或循环过程。BRAID使用权重共享的迭代GNN来摊销均衡求解，而TRM-AR使用递归共享块来增加深度。两者都利用权重共享和迭代计算，但具体架构和应用不同（博弈论 vs 代码生成）。共享的具体机制是权重共享的迭代计算。

## 2608.16085 → 2608.24136 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：两篇论文都研究循环深度推理模型，并都利用中间状态的读出（readout）信息来理解或引导推理过程。2608.16085 使用线性探针从隐藏状态读取未来答案信息，而 2608.24136 将中间预测的读出概率注入潜在动力学以引导推理。两者共享'从循环模型的中间状态提取读出信号'这一具体机制。

## 2608.17981 → 2608.18230 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.17981|Recirculation]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都探索了在 Transformer 内部引入循环机制以增强状态追踪或推理能力。再循环通过将深层激活泄漏回浅层实现跨深度和跨步骤的循环，而 MixerLoop 通过循环 Gated DeltaNet 混合器实现块内循环。两者都关注循环深度带来的收益，并都引用了循环 Transformer 的相关工作。

## 2608.17981 → 2609.01343 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.17981|Recirculation]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer，但具体机制不同：2608.17981提出推理期将深层激活泄漏回浅层（recirculation），而2609.01343训练时循环中间层块（looping）。两者都涉及跨深度和跨步骤的循环，但recirculation是推理期干预，looping是训练架构，机制细节不同，不构成共享有辨识度的具体机制。因此不返回关系。

## 2608.18171 → 2609.01343 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环语言模型（looped LM）在固定参数或计算预算下的性能优势，并都关注循环深度对下游任务的影响。2608.18171 在工具调用任务上评估循环模型，而 2609.01343 在预算匹配下研究循环 MoE 的缩放规律，两者都试图回答'循环是否带来架构优势'这一核心问题。

## 2608.18171 → 2609.01117 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都研究循环/循环Transformer在潜在空间进行迭代计算以提升推理能力。2608.18171研究循环语言模型在工具调用中的表现，2609.01117提出LRT使用循环精炼器在冻结LLM前进行潜在推理。两者共享'循环潜在推理'这一具体机制，但应用场景不同（工具调用vs符号/自然语言推理）。

## 2608.18222 → 2608.31067 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都关注循环深度推理器在测试时增加迭代步数时的行为（外推、稳定性），但具体问题不同：前者研究动力学状态与深度外推，后者研究电路归约的长度泛化。它们共享'测试时深度外推'这一主题，但研究问题不完全一致。

## 2608.18230 → 2608.26973 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都研究循环Transformer架构，通过权重共享在深度上重复应用Transformer块，以增加计算量而不按比例增加参数。它们都关注循环深度带来的收益和信号传播问题。

## 2608.20083 → 2608.24136 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：两篇论文都研究循环推理模型（通过迭代更新潜在状态进行推理），并关注其推理深度或计算时间。2608.20083提出SABET-QA，通过可微工作记忆上的迭代多跳推理进行时间知识图谱问答；2608.24136提出RoFB，通过将中间预测的读出概率转换为耦合力注入潜在动力学，引导循环推理模型的推理过程。两者都利用循环/迭代机制进行推理，并关注推理过程中的中间状态或读出信息。

## 2608.20083 → 2609.01343 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都采用迭代循环机制：SABET-QA通过可微工作记忆上的迭代多跳推理，SMELT通过循环Transformer的迭代层块，两者都通过重复应用共享模块来增强推理能力。

## 2608.23725 → 2608.31067 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都涉及深度平衡模型（DEQ）或隐式层的固定点求解，并关注信号传播或梯度稳定性问题。2608.23725 针对 DEQ 的隐式微分中的近奇异伴随放大问题提出响应重整化，2608.31067 则构造了一个可证明正确的循环 Transformer 用于电路归约，两者都处理固定点迭代的收敛和稳定性，但具体机制不同。

## 2608.24136 → 2609.01117 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都关注循环推理模型（recurrent reasoners）在推理时如何利用潜在状态或读出信号来引导或精炼推理，以提升性能。RoFB通过注入读出概率耦合项引导潜在动力学，LRT通过循环精炼器迭代修正潜在思维，两者都旨在改进循环推理的中间计算，而非仅依赖最终输出。

## 2608.24136 → 2608.31067 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都使用循环Transformer架构，通过共享计算块反复更新潜在状态来解决需要迭代推理的任务。RoFB针对循环推理模型（如TRM、AKOrN）进行测试时干预，而2608.31067构造了一个循环Transformer用于电路归约。两者共享'循环应用共享块'这一具体机制，且都涉及自主停机或门控机制来控制循环步数。

## 2608.26556 → 2609.01343 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer的测试时计算扩展（test-time compute scaling），关注循环深度增加时的性能变化和稳定性。2608.26556从动力学相角度分析计算时间，2609.01343从预算匹配角度分析循环的架构优势。它们都关注循环Transformer在推理时的深度扩展行为，但研究角度不同。

## 2608.26556 → 2608.31067 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都研究循环Transformer（权重共享的Transformer块迭代应用），并关注其推理深度或计算时间。2608.26556分析循环Transformer的动力学相（fold、Neimark-Sacker等）决定计算时间，而2608.31067提出一种循环Transformer架构，通过自主停机机制使迭代次数等于问题深度，从而实现长度泛化。两者共享'循环Transformer通过迭代共享块进行推理'这一具体机制，且都涉及推理步数（计算时间）与任务深度的关系。

## 2608.26973 → 2609.01117 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都使用递归（循环）Transformer 架构，通过共享权重在深度上迭代计算，并采用固定步数或自适应停止。2608.26973 的 RecursiveGPT 使用固定循环步数，2609.01117 的 LRT 使用循环精炼器迭代潜在思维，两者都借鉴了 Universal Transformer 的递归思想。

## 2608.29376 → 2609.01343 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer在匹配参数或计算预算下的性能优势，前者在等参数下比较TRM-AR与Transformer，后者在预算匹配下比较循环MoE与基线，均关注循环架构是否带来真实收益。

## 2608.29376 → 2608.31067 · `compares_with` · 0.85

- 来源：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都研究循环/递归 Transformer 在符号推理任务上的表现，但 2608.29376 关注代码生成，2608.31067 关注电路归约。2608.31067 在相关工作部分明确将标准循环 Transformer 作为对比基线，并指出其在长度泛化上的失败，而 2608.29376 则比较了递归模型与参数匹配/深度匹配的 Transformer。两者都涉及循环 Transformer 的能力评估，但任务和结论不同。

## 2608.31067 → 2609.01117 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都采用循环递归模块在潜在空间迭代精炼状态，并强调计算深度与参数规模解耦。2608.31067使用权重共享的循环Transformer通过迭代归约实现电路计算，2609.01117的LRT使用循环精炼器迭代更新潜在思维，两者共享'通过循环展开实现深度计算'的具体机制，且都涉及自主停机或固定迭代次数。

## 2608.31067 → 2609.01343 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer（looped transformer）架构，通过重复应用共享的Transformer块来增加有效深度。2608.31067提出一种通用Transformer，通过深度感知位置编码和自主停机实现电路归约；2609.01343研究在预算匹配下循环MoE Transformer的缩放规律。两者共享'循环应用共享Transformer块'这一具体机制，且都涉及循环次数对性能的影响。

## 2609.01117 → openreview-modr · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两篇论文都使用循环精炼器/循环模块在潜在空间进行迭代推理，且都强调参数高效（训练参数少于0.2%）。LRT采用TRM的递归模块（快速scratch状态和慢速整合状态），MoDr在Huginn的循环模块中集成LoRA分支。两者共享'循环潜在推理'这一具体机制，但LRT针对冻结LLM，MoDr针对深度循环Transformer，应用场景不同。

## 2609.01343 → openreview-chaingpt · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都采用循环 Transformer 架构，通过重复共享层块增加有效深度，并都涉及将推理移入潜在空间（SMELT 的循环中间层，ChainGPT 的潜在推理），但具体机制不同：SMELT 关注预算匹配下的缩放定律，ChainGPT 关注多子步状态更新与稀疏注意力。

## openreview-chaingpt → openreview-modr · `addresses_same_problem` · 0.85

- 来源：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两篇论文都针对深度循环 Transformer 的推理能力提升问题，但 ChainGPT 关注架构设计（RWKV-Product 和 SGSA），而 MoDr 关注在现有 Huginn 模型上引入多分支路由。研究问题高度一致，但方法不同。

## 1511.08228 → 2608.31067 · `predecessor_of` · 0.83

- 来源：[[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：Neural GPU 通过循环共享卷积门控单元实现算法学习与长度泛化，而 2608.31067 的循环 Transformer 通过迭代电路归约实现完美长度泛化，两者共享'循环共享层以增加深度并实现长度泛化'的核心机制，且后者在相关工作部分讨论了循环 Transformer 的谱系，但未直接引用 Neural GPU。

## 2602.09080 → 2608.08113 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都采用递归Transformer架构，通过共享权重的循环块迭代细化潜在状态，并利用深度监督或单调损失来稳定训练，实现推理时深度可扩展。具体机制包括：权重共享循环块、潜在状态迭代细化、深度监督训练。

## 2605.30757 → 2607.00341 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 目标：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 理由：两篇论文都研究循环Transformer的表达能力限制，特别是循环状态大小或表示方式对多步推理的影响。2605.30757从理论角度证明压缩循环状态大小限制推理能力，2607.00341从实证角度发现循环Transformer泛化不完美源于表示错位，并提出增加离散嵌入通道来改进。两者都关注循环Transformer在推理中的瓶颈，但一个侧重理论下界，一个侧重架构改进。

## 2606.03287 → 2608.09888 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 目标：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 理由：两篇论文都采用循环潜在推理机制，在隐式潜在空间中迭代更新状态，而非生成显式中间步骤，以实现参数高效和推理时计算扩展。

## 2606.06245 → 2609.01343 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都使用循环深度架构（recurrent-depth）来增加有效深度，通过重复应用共享块（MPCoT的潜在细化算子和SMELT的循环中间层），并都涉及权重共享和多次迭代。MPCoT在潜在空间进行多步细化，SMELT循环Transformer层，两者共享循环深度机制。

## 2607.06527 → 2609.01117 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都采用循环精炼机制在潜在/软状态空间中进行多步推理，并利用门控或残差修正来保持与原始输入的锚定，同时都强调可解释性和中间状态的质量。

## 2607.10110 → 2608.18171 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两篇论文都研究循环语言模型（looped language models）在特定下游任务上的表现：前者关注状态空间骨干（Mamba）上的自适应退出与缓存孔问题，后者关注组合式工具调用。虽然任务不同，但核心研究问题都是循环深度是否以及如何提升下游任务性能，并探索自适应推理的潜力。

## 2405.16039 → 2603.04971 · `predecessor_of` · 0.82

- 来源：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 目标：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 理由：2405.16039 提出 MoEUT，通过 MoE 和层分组实现共享层 Transformer 的高效训练；2603.04971 提出 MOUE，通过跨层复用专家池扩展 MoE 容量。后者引用了前者作为相关工作，并在此基础上进一步探索了跨层专家复用。

## 2502.07827 → 2511.07384 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 目标：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 理由：两篇论文都通过迭代共享块（隐式SSM的固定点迭代和深度循环模型的循环）来增强模型能力，并关注训练效率。隐式SSM通过固定点迭代实现非线性状态转移，而2511.07384通过循环改造将预训练模型转换为深度循环模型。它们都涉及循环架构中的迭代机制，但具体实现和目的不同。

## 2502.07827 → 2605.26733 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 目标：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 理由：两篇论文都通过迭代至不动点或循环迭代来增强模型表达能力，并关注循环稳定性。隐式SSM通过固定点迭代实现非线性状态转移，而STARS通过谱半径正则化稳定循环语言模型的动力学。它们都涉及循环架构中的稳定性问题，但具体机制不同（固定点迭代 vs 谱正则化），因此属于共享'循环稳定性'这一宽泛机制，但具体实现有差异。

## 2603.01914 → 2605.11011 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 理由：两篇论文都针对循环语言模型/循环Transformer在推理时使用固定迭代次数导致计算分配次优的问题，提出自适应深度机制。AdaPonderLM实现token级自适应深度，Attractor Models通过不动点求解实现自适应细化，均旨在解决固定迭代次数的局限性。

## 2603.19714 → 2605.11011 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 目标：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 理由：两篇论文都关注循环语言模型（LoopLM）的训练和优化，特别是如何通过强化学习或后训练框架提升其推理能力。LoopRPT 提出强化预训练框架，LoopUS 则提出后训练框架，两者都旨在解决循环架构中的信用分配和训练稳定性问题。

## 2604.12946 → 2608.11233 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都通过改造预训练Transformer为循环架构，利用权重共享的循环块实现迭代计算，并采用深度监督或稳定训练策略。具体机制包括：将预训练模型分割为前奏、循环块和尾声，以及中间状态监督。

## 2604.21254 → 2605.20670 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都研究循环Transformer架构，并关注循环带来的计算开销问题。Hyperloop通过超连接提升参数效率，LT2通过线性/稀疏注意力降低计算复杂度，两者共享循环Transformer这一具体机制，并都分析了循环带来的收益与成本。

## 2605.12578 → 2606.18206 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 目标：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 理由：两篇论文都使用循环Transformer架构，通过重复应用共享的Transformer块进行迭代推理。2605.12578在信道估计中应用块循环Transformer，2606.18206提出固定点推理模型，两者都涉及循环次数和信号传播问题。但具体机制不同：前者使用带状态记忆的循环块，后者使用固定点收敛停止机制。

## 2605.17811 → 2606.00605 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 目标：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 理由：两篇论文都研究循环Transformer（共享权重）的机制。AIR论文研究共享权重循环Transformer中两个潜在状态的功能特化，而LN论文分析带层归一化的循环线性Transformer的训练动态，揭示其收敛到幂法。两者都涉及循环Transformer的内部计算机制，但具体机制不同：AIR关注输入注入不对称性，LN关注层归一化的隐式偏置。然而，它们都使用循环Transformer作为研究对象，且都涉及潜在状态的迭代更新。

## 2605.26106 → 2608.03624 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都关注循环Transformer在推理任务中的性能提升，并都针对循环中的“过度思考”或“未分化计算”问题。2605.26106 通过选择性循环和自适应停止规则来优化循环次数，而2608.03624 通过软MTP对齐和门控聚合来引导中间状态。两者都旨在提高循环计算的效率，但研究问题不完全相同：前者关注训练计算效率，后者关注推理质量。

## 2606.26488 → 2608.08113 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都关注递归推理模型（如 TRM）的潜在状态迭代机制，并都指出这些模型在符号推理上表现出色但缺乏自然语言理解能力。2606.26488 研究压缩对递归推理模型的影响，2608.08113 则通过冻结 LLM 骨干解决语义鸿沟，两者都针对递归推理模型的局限性和改进。

## 2606.31779 → 2609.01343 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都使用循环Transformer架构，但LOTUS在潜在块上循环并监督CoT token，而SMELT在MoE模型上循环中间层。它们共享循环层以增加有效深度的机制，但应用场景和训练目标不同。

## 2607.06527 → 2608.08113 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都采用循环精炼机制在潜在/软状态空间中进行多步推理，并利用门控或残差修正来保持与原始输入的锚定，同时都强调可解释性和中间状态的质量。

## 2607.10541 → 2609.01117 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都采用递归精炼机制，通过共享递归模块迭代更新潜在状态，并都使用证据锚定或残差修正来防止漂移，但应用领域不同（序列推荐 vs 冻结LLM推理）。

## 2607.10681 → 2608.18230 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2607.10681|LayerNorm as Implicit Gain Control in Looped Transformers]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环Transformer的稳定性或计算分配问题，涉及循环块内的机制。2607.10681分析pre-LayerNorm循环Transformer的稳定性，2608.18230研究循环混合器与FFN的分配。两者都关注循环深度架构中的计算机制。

## 2607.11116 → 2608.20083 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 目标：[[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]
- 理由：两篇论文都采用迭代多跳推理机制，在潜在状态上重复更新以逐步精化预测，并利用工作记忆或状态记忆来存储中间信息。

## 2607.15456 → 2607.16051 · `applies_to` · 0.82

- 来源：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：LLA论文提出的跨循环KV缓存压缩方法针对循环权重共享Transformer，而Loopie论文提出的层循环MoE模型正是循环Transformer的一种实现。LLA的压缩方法可以应用于Loopie模型以减少推理时的KV缓存，从而提升服务效率。虽然Loopie论文未明确提及LLA，但LLA论文在实验中使用了Ouro和Huginn等循环模型，表明其方法适用于此类架构。

## 2608.03263 → 2608.03624 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2608.03263|The Ignition Is Real, and It Lives at the Readout: Latent composition, difficulty-clocked ignition, and the interface-constituted commit in a recurrent-depth reasoner]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都研究循环Transformer中的潜在计算问题，特别是中间状态或迭代的利用。2608.03263关注循环深度推理器中组合点火信号的真实性，2608.03624关注循环Transformer中潜在过度思考和未分化计算问题。两者都涉及循环迭代中潜在状态的引导或分化。

## 2608.04879 → 2608.20524 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 目标：[[Papers/2608.20524|Frozen CLIP Priors for Robust Self-Supervised Poisson Inverse Problems]]
- 理由：两篇论文都使用循环或迭代展开的架构：bViT 重复应用共享 Transformer 块，而 ADMM 展开将迭代优化展开为有限深度网络。两者都涉及将迭代过程参数化，但具体机制不同（循环网络 vs 优化展开），且应用领域差异大（图像识别 vs 逆问题）。

## 2608.08888 → 2608.11233 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2608.08888|Full-bandwidth transformer]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都关注如何将潜在状态或隐藏状态反馈到输入以增强推理，涉及循环或反馈机制。2608.08888提出全带宽Transformer，将顶层隐藏状态反馈到输入；2608.11233将预训练模型改造为循环深度系统，利用循环块进行迭代计算。两者都涉及隐藏状态在循环中的重用。

## 2608.11233 → 2608.18230 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都关注循环语言模型中循环深度和计算分配的问题。2608.11233 研究如何将预训练模型改造为循环深度系统，而 2608.18230 研究在块内部应循环哪个算子。两者都涉及循环深度和计算效率的权衡，但具体问题不同（前者关注安装机制，后者关注算子选择）。

## 2608.11233 → 2609.01117 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都研究如何将循环机制与预训练语言模型结合，以增强推理能力。2608.11233 通过改造预训练模型为循环深度系统，而2609.01117 在冻结LLM旁添加循环精炼器。两者都旨在利用循环计算提升推理，但具体方法不同：前者改造模型本身，后者保持模型冻结。研究问题有重叠但侧重点不同。

## 2608.11352 → 2608.15062 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都使用高阶Runge-Kutta方法或类似ODE求解器来改进Transformer的更新动力学。2608.11352将迭代精炼解码器的残差更新替换为RK-2/RK-4数值积分方案，而2608.15062虽然主要提出门控循环Transformer，但其相关工作中提到ODE视角，且其门控机制与残差更新相关。但2608.15062并未明确使用RK方法，因此共享机制不够具体。

## 2608.16085 → 2609.01117 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都使用循环深度Transformer（recurrent-depth transformer）进行潜在推理，并研究其内部机制。2608.16085分析循环深度推理器中行为获取与内部可访问性的关系，2609.01117提出LRT，使用循环精炼器在冻结LLM上迭代精炼潜在思维。两者共享循环深度和潜在推理机制，但具体架构和任务不同。

## 2608.20083 → openreview-chaingpt · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都采用迭代多跳推理机制，在潜在状态上进行多步更新，并使用门控机制融合中间状态。SABET-QA 使用可微工作记忆上的迭代多跳推理，ChainGPT 使用层内多子步状态更新和层间循环深度。两者都通过迭代细化潜在表示来增强推理能力，并采用门控聚合。

## 2310.10845 → 2605.30757 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2310.10845|CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都研究循环Transformer与思维链（CoT）的关系，但角度不同：CoTFormer 提出一种模拟CoT的架构，而 2605.30757 从理论上分析压缩循环与CoT的表达能力差异。它们都关注循环模型与CoT的对比，但研究问题不完全一致，前者是架构设计，后者是理论分析。

## 2409.15647 → 2607.20519 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环Transformer中的自适应深度/步数问题，并关注如何训练和评估自适应计算。2409.15647提出步数依赖监督和自适应推理，2607.20519则诊断自适应深度中轨迹形成与退出选择的耦合问题。两者共享核心问题：循环Transformer中自适应计算的有效训练与评估。

## 2507.07996 → 2510.25741 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：两篇论文都通过循环或重复Transformer层来增强推理能力，但CoLa在测试时对预训练LLM的层进行动态跳过/重复，而Ouro在预训练阶段引入循环深度。两者共享'循环层以增加有效深度'的机制，但实现方式不同（测试时搜索 vs 预训练循环）。

## 2509.23314 → 2607.13491 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 目标：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 理由：两篇论文都关注循环Transformer的稳定性与动态，但2509.23314侧重早停准则，2607.13491侧重残差缩放，问题相关但具体目标不同。

## 2511.07384 → 2605.23872 · `alternative_to` · 0.80

- 来源：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：两篇论文都涉及将预训练模型转换为循环模型以提升推理能力，但方法不同：2511.07384 需要训练（循环改造），而 2605.23872 无需训练，直接在推理时循环冻结的检查点。两者是解决同一问题的不同途径。

## 2601.21582 → 2605.12466 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：两篇论文都关注循环 Transformer 的隐藏状态瓶颈和训练不稳定问题，但 Dreamer 通过深度注意力缓解隐藏尺寸瓶颈，Attractor Models 通过不动点求解和隐式微分实现常数内存和稳定训练。两者研究问题有重叠但侧重不同，证据不足以达到高置信度。

## 2602.11451 → 2608.08113 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都关注循环Transformer在潜在空间中的推理能力，并都涉及表示崩溃和训练稳定性问题。LoopFormer通过时间/步长条件化和捷径一致性训练实现弹性深度，而ReLIT通过冻结骨干和可训练递归块进行潜在细化。它们都旨在解决循环深度增加时的表示退化问题，但方法不同。

## 2602.11698 → 2608.08113 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2602.11698|SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都关注循环Transformer中的潜在推理，但研究问题不同：SpiralFormer关注多分辨率递归以提升效率，ReLIT关注将递归推理与冻结LLM结合以解决语义鸿沟。问题有重叠但非高度一致。

## 2603.08391 → 2606.18023 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 目标：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 理由：两篇论文都研究循环Transformer的容量或性能限制，但具体问题不同：2603.08391关注循环模型缺乏存储容量，2606.18023关注循环数过多导致性能回退。研究问题不完全一致，但都涉及循环Transformer的局限性。

## 2603.08391 → 2605.20670 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都涉及循环Transformer的改进，但具体机制不同：2603.08391使用自适应循环和记忆库，而2605.20670使用线性或稀疏注意力替换二次注意力。两者都旨在提升循环Transformer的效率或能力，但机制不同，因此共享的机制是循环本身，但具体实现差异较大。

## 2604.07822 → 2605.30757 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2604.07822|Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都关注循环Transformer的推理能力及其限制。2604.07822研究循环深度Transformer在隐式推理中的深度外推能力，发现过度思考限制；2605.30757从理论角度证明压缩循环Transformer的推理能力受持久状态大小限制。两者都涉及循环架构的推理能力边界，但前者是实证研究，后者是理论分析，且问题表述不完全一致。

## 2604.07822 → 2608.17981 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2604.07822|Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都关注Transformer在隐式推理或状态追踪上的局限性，并探索通过循环机制（recurrent-depth或recirculation）来增强模型在单次前向传播中的组合或状态更新能力。

## 2604.11791 → 2605.11011 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 目标：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 理由：两篇论文都关注循环语言模型的内部动态和推理阶段，但前者是机制分析，后者是后训练框架。它们都涉及循环块内的表示动力学，但研究问题不同：前者分析阶段与不动点，后者解决层选择与稳定训练。因此置信度低于0.82。

## 2604.11791 → 2608.18171 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两篇论文都研究循环语言模型的内部动态和性能，但侧重点不同：2604.11791 关注机制分析，2608.18171 关注工具调用应用。虽然都涉及循环模型，但研究问题不同，因此关系较弱。

## 2604.21106 → 2605.09165 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 理由：两篇论文都研究循环语言模型的扩展性缺陷：前者通过等深度缩放定律量化循环的等效参数价值，后者通过isoFLOP对比发现稠密FFN是循环模型的表达瓶颈。两者都关注循环模型在固定计算下不如标准Transformer的问题，但研究角度不同（一个量化参数共享成本，一个提出MoE解决方案），且证据间接，故置信度低于0.82。

## 2604.21106 → 2606.18524 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文都研究循环Transformer的缩放规律和稳定性问题。前者提出等深度缩放定律和φ指数来量化循环共享参数的价值，后者则从理论角度分析循环架构下残差缩放的必要性（1/N vs 1/√N）。两者都关注循环次数对模型性能的影响，但前者侧重参数共享成本，后者侧重训练稳定性。

## 2604.25551 → 2605.30757 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都研究循环模型（RGNN和循环Transformer）的表达能力，特别是循环步数与状态记忆对推理能力的影响。虽然具体模型不同，但都关注循环模型的停止条件、收敛性和持久状态的作用，并探讨了与更强大推理机制（如分级模态μ演算或CoT）的关系。

## 2605.09165 → 2605.20670 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都针对循环Transformer的扩展性问题：前者通过MoE替换稠密FFN，后者通过线性/稀疏注意力替换全注意力。两者都旨在降低循环的计算成本并提升性能，但具体瓶颈不同（FFN vs 注意力）。

## 2605.11011 → 2607.16051 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都关注循环Transformer的扩展性和训练效率，但前者是后训练框架，后者是预训练配方，研究问题不完全一致。它们都试图解决循环模型在固定计算下不如标准Transformer的问题，但方法不同。

## 2605.18797 → 2605.20670 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都关注循环Transformer的扩展性问题：FLT 解决训练不稳定性，LT2 解决计算效率。虽然问题不同，但都属于循环Transformer实际应用的障碍，且都通过修改架构（FLT 的 FLA/AI，LT2 的线性/稀疏注意力）来改进。但具体问题不同，置信度中等。

## 2605.18797 → 2605.23872 · `alternative_to` · 0.80

- 来源：[[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：两篇论文都针对循环Transformer的训练/推理稳定性问题，但方法截然不同：FLT 通过修改架构（全循环架构和注意力注入）在训练时稳定高循环次数；2605.23872 则完全无需训练，在推理时对冻结模型进行阻尼子步迭代。两者是解决类似问题的不同方案。

## 2605.20613 → 2609.01343 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer架构，并都采用前奏-共享-尾声（prelude-shared-coda）布局，循环中间层。HRM-Text使用双时间尺度层级循环，SMELT循环中间一半层。两者都关注循环深度带来的有效深度增加，并都引用了Huginn等相同基础工作。但HRM-Text强调高效预训练，SMELT强调预算匹配下的缩放定律，具体机制不同。

## 2605.20670 → 2605.23872 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：两篇论文都关注循环Transformer的计算效率问题：LT2通过替换注意力机制降低每次循环成本，Training-Free Looped Transformers通过推理时循环冻结模型。两者都旨在使循环在推理时可行，但具体问题不同（LT2关注训练和推理成本，后者关注无需训练）。

## 2605.23872 → 2606.31779 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 目标：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 理由：两篇论文都关注循环Transformer在推理时的应用，但LOTUS训练循环模型，而2605.23872在推理时循环冻结模型。它们都旨在提升推理性能，但方法不同。

## 2605.23872 → 2609.01343 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都关注循环Transformer的评估问题：SMELT指出以往循环模型评估混淆了架构优势与额外FLOPs，提出预算匹配；训练无关循环方法也强调在冻结模型上循环时需保持分布，避免额外计算带来的偏差。但两者研究问题不完全一致（一个关注训练时架构，一个关注推理时应用），且证据间接，故置信度低于0.82。

## 2605.26733 → 2605.30757 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都关注循环语言模型或循环 Transformer 的推理能力与稳定性。STARS 通过正则化稳定循环动力学，后者从理论角度分析压缩循环的推理能力限制。两者都涉及循环模型的深度扩展和潜在状态的有效性，但研究角度不同（一个实证，一个理论）。

## 2606.01495 → 2606.06574 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 目标：[[Papers/2606.06574|Skip a Layer or Loop It? Learning Program-of-Layers in LLMs]]
- 理由：两篇论文都关注动态深度推理，但前者是训练循环架构，后者是在冻结模型上动态跳过/重复层。它们解决的问题不同：前者是参数效率，后者是推理时计算自适应。

## 2606.18524 → 2608.26556 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都研究循环Transformer的动力学与稳定性，但前者关注训练时的残差缩放与超参数迁移，后者关注推理时的动力学相与计算成本。虽然都涉及循环架构的稳定性，但研究问题不同，前者是训练稳定性，后者是推理动力学。

## 2606.31779 → 2608.03624 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都关注循环Transformer中潜在推理的监督和效率问题，但具体研究问题有差异：LOTUS针对潜在推理与显式CoT的性能差距，LOOPMTP针对潜在过度思考和未分化计算。它们都使用循环和潜在表示，但监督方式不同（直接CoT监督 vs 软MTP对齐）。

## 2606.31779 → 2607.16051 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都涉及循环Transformer，但LOTUS专注于潜在推理与CoT对齐，Loopie专注于预训练计算匹配的缩放。它们共享'循环'机制，但具体目标和方法差异较大，且没有直接引用或对比。因此，机制相似但不够具体，confidence设为0.8。

## 2606.31796 → 2607.16051 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2606.31796|CHERRY: Compressed Hierarchical Experts with Recurrent Representational Yield]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都涉及循环Transformer架构，通过权重共享和循环展开来提升模型效率，但具体机制不同：CHERRY通过深度压缩（相邻层平均）和循环展开恢复深度，Loopie通过层循环（layer-loop）模式在固定计算预算下提升性能。两者共享'循环展开'这一机制，但实现细节和应用场景差异较大。

## 2606.31796 → 2608.26973 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2606.31796|CHERRY: Compressed Hierarchical Experts with Recurrent Representational Yield]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都涉及循环Transformer架构，通过权重共享和循环展开来提升模型效率，但具体机制不同：CHERRY通过深度压缩（相邻层平均）和循环展开恢复深度，RecursiveGPT通过递归权重共享和分解嵌入在有限数据下扩展计算。两者共享'循环展开'这一机制，但实现细节和应用场景差异较大。

## 2607.13491 → 2608.15062 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都关注循环Transformer的稳定训练和性能，但具体问题不同：前者提出残差缩放规则（DeepLoop）解决参数共享导致的训练不稳定，后者提出门控循环Transformer（GRT）解决简单权重共享导致的表示多样性坍缩。虽然都涉及循环架构的改进，但研究问题并不高度一致。

## 2607.15456 → 2608.17981 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都关注循环Transformer的推理效率问题：LLA通过压缩跨循环KV缓存来减少内存，recirculation通过推理期架构修改增强状态追踪。虽然具体方法不同，但都旨在改进循环Transformer的实用性和效率。

## 2607.18618 → 2608.03624 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都研究循环语言模型（looped LM）在推理中的应用，但前者聚焦机器翻译，后者聚焦通用推理任务，研究问题不同。

## 2607.18618 → 2609.01343 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer（LoopLM）在特定任务中的应用，并关注循环深度的影响。LatentMT将潜在推理循环语言模型应用于机器翻译，SMELT研究MoE循环Transformer的缩放规律。两者共享'循环Transformer'这一机制，但具体实现和任务不同，且SMELT更关注预算匹配下的架构优势，而LatentMT关注翻译质量与循环深度的关系。机制相似但不够具体，置信度低于0.82。

## 2607.20519 → 2609.01117 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都研究循环 Transformer 中的自适应深度或循环推理，但具体问题不同：2607.20519 关注如何诊断和优化自适应深度中的退出选择；2609.01117 关注如何用循环精炼器在冻结 LLM 上生成潜在思维。两者都涉及循环架构和推理深度，但研究问题差异较大，因此置信度较低。

## 2608.03624 → 2609.01343 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer的深度扩展与计算效率，但侧重点不同：LOOPMTP关注缓解潜在过度思考和未分化计算，SMELT关注在预算匹配下循环的架构优势。虽然都涉及循环Transformer，但研究问题不完全一致，证据不足以支持高置信度。

## 2608.08888 → 2608.17981 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2608.08888|Full-bandwidth transformer]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都通过将深层隐藏状态反馈到浅层来增强Transformer的状态追踪能力，但具体机制不同：全带宽Transformer在训练中引入潜在反馈解码，而再循环是推理期的免训练干预。两者共享'跨层反馈'这一机制，但实现方式差异较大，且全带宽Transformer需要训练，再循环免训练。机制相似但不够具体，置信度低于0.82。

## 2608.09888 → 2609.01343 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都涉及循环Transformer（looped transformer）的深度循环机制，但具体应用不同：2608.09888将循环潜在推理与上下文学习结合用于ARC任务，2609.01343研究MoE循环Transformer的缩放定律。两者共享循环深度这一机制，但具体实现和目的差异较大，因此置信度较低。

## 2608.15062 → 2608.18230 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环Transformer中如何选择循环的算子或层，以在保持深度收益的同时提高效率，但具体问题和方法不同，证据不足以达到高置信度。

## 2608.15062 → 2609.01343 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 在匹配计算预算下的性能，但 GRT 关注门控机制和参数效率，SMELT 关注 MoE 和缩放定律，具体问题和方法不同，证据不足以达到高置信度。

## 2608.23725 → 2608.26556 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都关注循环或深度平衡模型的动力学与稳定性问题。2608.23725处理DEQ中近奇异Jacobian导致的梯度放大问题，2608.26556研究循环Transformer的动力学相（fold、Neimark-Sacker等）对推理计算时间的影响。两者都涉及迭代映射的收敛行为，但具体问题不同：前者关注训练稳定性，后者关注推理成本。

## 2608.26973 → 2608.29376 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都研究递归Transformer在有限数据或小规模下的表现，但具体问题不同：RecursiveGPT关注有限数据预训练，而2608.29376关注代码生成中的评估方法。它们共享递归架构和参数效率的主题，但研究问题并不高度一致。

## 2608.29376 → 2609.01117 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都使用递归/循环Transformer架构（TRM）进行推理，并都强调在冻结或预训练模型上添加递归模块。2608.29376研究TRM-AR在代码生成中的表现，2609.01117则提出LRT，将任务专用提议器与递归精炼器配对，在冻结LLM上迭代精炼潜在思维。两者共享核心机制：使用递归/循环模块进行潜在推理，并利用预训练模型。

## 2609.01343 → openreview-modr · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两篇论文都基于深度循环Transformer（如Huginn）的架构，但具体机制不同：前者研究循环中间层并匹配计算预算，后者在循环模块中引入LoRA多分支路由。虽然都涉及循环Transformer，但具体机制（预算匹配 vs 多分支路由）并不相同。

## 2507.02199 → 2604.07822 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 目标：[[Papers/2604.07822|Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers]]
- 理由：两篇论文都研究循环Transformer的推理机制，但2507.02199关注潜在思维链的存在性，2604.07822关注系统泛化和深度外推。两者都涉及循环架构的推理能力，但研究问题不同，且2507.02199对Huginn的发现与2604.07822的受控实验结论不完全一致。

## 2511.08577 → 2608.08113 · `uses_same_mechanism` · 0.75

- 来源：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都使用潜在推理和循环机制，但TaH是动态循环Transformer，ReLIT是冻结骨干加递归块。它们共享'潜在迭代'和'循环'的宽泛概念，但具体架构和训练方法差异较大，且没有直接引用或对比。因此，机制相似但不够具体，confidence设为0.75。

## 2601.21582 → 2605.26106 · `uses_same_mechanism` · 0.75

- 来源：[[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都采用循环 Transformer 架构，但 Dreamer 强调深度注意力混合，LoopMDM 强调选择性循环中间层，具体机制不同，且缺乏直接引用或对比，置信度较低。

## 2602.10520 → 2608.08113 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2602.10520|Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都涉及循环语言模型的潜在推理，但前者关注强化学习中的信用分配，后者关注将递归块嵌入冻结骨干进行潜在推理。它们都处理循环模型的潜在状态，但研究问题不同，因此置信度低于0.82。

## 2602.10520 → 2609.01117 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2602.10520|Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都涉及循环语言模型中的潜在推理，但RLTT关注强化学习中的信用分配，而LRT关注冻结解码器下的潜在精炼。它们共享潜在推理和循环架构的主题，但具体研究问题不同。

## 2602.11451 → 2607.16051 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都研究循环Transformer的扩展性和训练稳定性，但关注点不同。LoopFormer关注可变计算预算下的弹性深度，而Loopie关注在相同预训练计算预算下匹配标准Transformer性能。它们都涉及循环架构的训练效率，但具体问题和方法差异较大。

## 2603.08082 → 2608.08113 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都研究递归模型中的潜在推理，但2603.08082关注计算放置的受控比较，而2608.08113关注将递归推理与冻结LLM结合。问题有重叠但非高度一致。

## 2604.17224 → 2606.26488 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2604.17224|LASER: Low-Rank Activation SVD for Efficient Recursion]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：两篇论文都研究递归推理模型（TRM）的压缩，但前者关注激活内存压缩，后者关注量化等模型压缩，问题不同。

## 2605.07277 → 2608.31067 · `uses_same_mechanism` · 0.75

- 来源：[[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都使用权重共享的循环/迭代机制，但2605.07277用于多解发现，2608.31067用于电路归约，具体机制差异较大。

## 2605.12466 → 2605.26106 · `uses_same_mechanism` · 0.75

- 来源：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都利用循环Transformer的迭代精炼机制，但 Attractor Models 使用不动点求解和隐式微分，LoopMDM 使用随机循环次数和选择性循环。两者共享循环精炼的核心思想，但具体机制不同，且 LoopMDM 应用于扩散语言模型，因此置信度较低。

## 2605.26733 → 2607.16051 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都关注循环Transformer的扩展性和稳定性问题，但具体问题不同：2605.26733关注测试时深度扩展的稳定性，2607.16051关注预训练计算匹配下的性能。研究问题不完全一致，但都涉及循环模型的扩展性。

## 2605.30757 → 2606.18524 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文都研究循环Transformer的理论性质，但2605.30757关注压缩循环状态对表达能力的影响，2606.18524关注残差缩放与超参数迁移。问题不同，证据不足以支持高置信度。

## 2606.18524 → 2607.27656 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都关注循环Transformer的训练稳定性与深度外推，但前者聚焦残差缩放与超参数迁移，后者聚焦源控制与锚点不变性。虽然都涉及循环架构的稳定性，但具体问题不同。

## 2607.27656 → 2609.01343 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都关注循环Transformer的深度外推和计算效率，但SCSE侧重锚点不变性，SMELT侧重预算匹配下的架构优势，问题不完全一致，证据不足。

## 2607.28751 → 2608.11352 · `uses_same_mechanism` · 0.75

- 来源：[[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 目标：[[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 理由：两篇论文都涉及循环深度和迭代精炼，但具体机制不同：前者是参数共享的循环块和可学习寄存器，后者是Runge-Kutta数值积分。它们共享的只是'迭代精炼'这一宽泛概念，不满足高置信度要求。

## 2608.09444 → 2608.17981 · `uses_same_mechanism` · 0.75

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都涉及循环Transformer的推理优化，但CDB关注系统级调度，再循环关注架构级反馈。两者共享'循环Transformer'这一机制，但具体方法不同，且CDB是训练后推理系统，再循环是免训练架构修改。机制相似但不够具体，置信度低于0.82。

## 2608.16085 → 2608.17981 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两篇论文都研究循环深度 Transformer 的内部机制，但前者关注行为获取与内部可访问性的分离，后者关注通过再循环增强状态追踪。研究问题有重叠但侧重点不同，置信度中等。

## 2608.18230 → 2609.01343 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环Transformer中循环的架构设计（循环哪些部分、如何匹配计算预算），但具体问题不同：MixerLoop关注块内算子选择，SMELT关注预算匹配下的循环收益。它们都涉及循环的效率和有效性，但研究角度和规模不同。

## 2608.21207 → 2608.29376 · `addresses_same_problem` · 0.75

- 来源：[[Papers/2608.21207|Curriculum-Aware Interpolate-then-Refine: Learned Physiological Time-Series Imputation under Realistic Missingness]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都涉及循环或递归模型，但问题领域不同：2608.21207处理生理时间序列插补，2608.29376处理代码生成。两者都使用循环架构，但研究问题差异较大，不构成高度一致的研究问题。

## 2609.01117 → 2609.01343 · `uses_same_mechanism` · 0.75

- 来源：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都涉及循环Transformer或递归推理，但LRT专注于冻结LLM的潜在推理，SMELT专注于MoE循环Transformer的缩放定律。它们共享循环深度和潜在状态更新的概念，但具体机制差异较大。LRT使用任务专用提议器和循环精炼器，SMELT循环中间层。两者都引用了TRM等基础工作，但研究问题不同。

## 2502.17416 → 2606.18524 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文都研究循环Transformer的训练稳定性和深度扩展，但角度不同。2502.17416关注循环模型的推理归纳偏置和参数效率，而2606.18524关注残差缩放规则和超参数迁移。它们都涉及循环架构的稳定性，但具体问题和方法差异较大。

## 2601.21582 → 2607.16051 · `uses_same_mechanism` · 0.70

- 来源：[[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都使用循环和MoE，但Dreamer是深度循环注意力混合，Loopie是层循环MoE。它们共享'循环'和'MoE'的宽泛概念，但具体机制（深度循环vs层循环、注意力混合vs标准MoE）差异较大，且没有直接引用或对比。因此，机制相似但不够具体，confidence设为0.7。

## 2602.05999 → 2608.31067 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都关注计算量与模型性能的关系，但前者在RL中研究计算受限策略，后者在Transformer中研究电路归约，问题背景不同。

## 2602.09080 → 2606.00114 · `uses_same_mechanism` · 0.70

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 理由：两篇论文都使用递归Transformer架构，但具体机制不同：前者针对多模态LLM，使用递归连接器和单调递归损失；后者针对图像语义通信，使用递归视觉Transformer和动态深度/宽度调整。虽然都涉及递归，但具体机制（如递归连接器 vs 动态停止）并不相同，因此置信度较低。

## 2603.08082 → 2607.20519 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环Transformer中计算分配和自适应深度，但前者关注计算放置，后者关注轨迹-读出解耦，问题有重叠但不完全一致，证据不足。

## 2605.11011 → 2606.31779 · `uses_same_mechanism` · 0.70

- 来源：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 目标：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 理由：两篇论文都涉及循环Transformer和潜在推理，但LoopUS是后训练框架，LOTUS是训练方法。它们共享'循环'和'潜在细化'的宽泛概念，但具体方法（后训练vs从头训练、选择性门控vs直接监督）差异较大，且没有直接引用或对比。因此，机制相似但不够具体，confidence设为0.7。

## 2605.20784 → 2605.21488 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 目标：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 理由：两篇论文都研究迭代推理模型（HRM、TRM）的机制，但前者关注交互局部性测量，后者关注吸引子动力学与测试时扩展。虽然都涉及HRM和TRM，但研究问题不同。

## 2605.26733 → 2607.13491 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 目标：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 理由：两篇论文都研究循环Transformer的训练稳定性，但具体问题不同：STARS关注测试时深度扩展的稳定性，DeepLoop关注残差缩放规则。它们都涉及循环模型的稳定性，但机制和解决方案不同。

## 2605.28919 → 2606.26488 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：两篇论文都研究递归推理模型在资源受限环境下的行为，但CosmicFish-HRM关注自适应推理深度，而2606.26488关注压缩对推理的影响。它们共享递归模型和效率的主题，但具体问题不同。

## 2605.28919 → openreview-modr · `uses_same_mechanism` · 0.70

- 来源：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两篇论文都涉及深度循环Transformer中的自适应计算，2605.28919提出分层循环模块和自适应暂停机制，openreview-modr提出基于LoRA的多分支动态路由。共享的机制是循环深度和自适应计算，但具体实现不同，缺乏有辨识度的具体机制证据，因此置信度中等。

## 2606.18023 → 2608.15062 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都研究循环Transformer的深度扩展和性能，但具体问题不同：2606.18023关注循环数选择，2608.15062关注深度与参数解耦。研究问题不完全一致，但都涉及循环深度的影响。

## 2606.18208 → 2608.04879 · `uses_same_mechanism` · 0.70

- 来源：[[Papers/2606.18208|Looped World Models]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇论文都使用循环Transformer架构，并采用谱稳定性约束和自适应计算。LoopWM用于世界建模，bViT用于图像识别，但共享循环块和稳定性机制。

## 2606.22462 → 2608.09444 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都涉及循环模型的测试时计算，但 AdaR 针对图模型，CDB 针对语言模型，且具体问题不同（感受野适应 vs 批处理效率）。研究问题不够一致，置信度较低。

## 2607.10541 → 2608.08113 · `uses_same_mechanism` · 0.70

- 来源：[[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都采用递归精炼潜在状态的方法，并都使用深度监督和残差更新，但应用领域不同（推荐 vs 逻辑推理），且具体实现有差异。

## 2607.13491 → 2608.26556 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都研究循环Transformer的稳定性，但前者关注残差缩放，后者关注动力学相，问题不同。

## 2608.15062 → 2608.29376 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都研究循环/递归Transformer与标准Transformer在参数效率和深度上的比较，但GRT关注语言建模的验证损失，TRM-AR关注代码生成的拟合和生成。研究问题不完全一致，但都涉及循环架构的优势评估。

## 2608.18230 → 2609.01117 · `uses_same_mechanism` · 0.70

- 来源：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都涉及循环精炼和潜在推理，但MixerLoop关注块内算子选择，LRT关注冻结LLM的潜在精炼。机制有相似但具体实现不同。

## 2511.07384 → 2605.26106 · `addresses_same_problem` · 0.65

- 来源：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都研究循环Transformer的训练效率，但应用场景不同。2511.07384关注将预训练模型转换为深度循环模型以提升数学推理，而2605.26106关注在掩码扩散语言模型中应用循环以提升训练效率。它们都涉及循环架构的训练计算效率，但具体问题和方法差异较大。

## 2607.12945 → 2607.20519 · `uses_same_mechanism` · 0.65

- 来源：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都涉及循环/递归模型中的深度监督和自适应深度，2607.12945提出双状态递归推理和深度监督，2607.20519诊断循环Transformer中的自适应深度。共享的机制是深度监督和循环深度，但具体实现和目的不同，缺乏有辨识度的具体机制证据，因此置信度中等。

## 2301.13196 → 2606.29983 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：两篇论文都涉及循环Transformer的深度外推和计算，但前者是理论构造，后者是训练稳定性，问题差异较大，证据不足。

## 2507.02199 → 2511.07384 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 目标：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 理由：两篇论文都研究深度循环Transformer的推理能力，但2507.02199关注潜在CoT的存在性探测，2511.07384关注如何高效训练循环模型，研究问题不同，仅共享主题。

## 2604.25551 → 2606.22462 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 目标：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 理由：两篇论文都研究循环图模型的表达能力与收敛性，但前者关注理论表达力等价，后者关注实际自适应推理，问题不完全一致。

## 2605.19376 → 2607.02491 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2605.19376|Generative Recursive Reasoning]]
- 目标：[[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 理由：两篇论文都关注循环推理模型在组合问题上的应用，但 GRAM 关注多解覆盖和概率推理，G-RRM 关注与符号求解器结合的正确性保证，研究问题不同，证据不足。

## 2605.19705 → 2608.20524 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 目标：[[Papers/2608.20524|Frozen CLIP Priors for Robust Self-Supervised Poisson Inverse Problems]]
- 理由：两篇论文都涉及即插即用（PnP）或正则化去噪（RED）框架，但具体机制不同：i-DEQ 使用显式正则化和惯性动量，而目标使用 ADMM 展开和冻结 CLIP 先验。共享的机制过于宽泛，不足以构成高置信度的 uses_same_mechanism。

## 2606.03741 → 2606.26488 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：两篇论文都涉及层次化推理模型（HRM），但前者研究子目标持久性，后者研究压缩，问题不同。

## 2606.18208 → 2608.15062 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2606.18208|Looped World Models]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都使用循环Transformer架构，但具体机制不同：LoopWM强调谱稳定性约束和自适应早停，GRT强调逐元素门控和深度采样。共享的只是宽泛的循环Transformer概念，缺乏有辨识度的具体机制。

## 2606.18524 → 2606.29983 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：两篇论文都关注循环Transformer的训练稳定性问题，但具体问题不同：前者关注残差缩放和学习率迁移，后者关注长度外推的跨运行方差和推理时循环深度敏感性。虽然都涉及稳定性，但研究问题并不高度一致，因此置信度较低。

## 2606.26488 → 2607.16051 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都涉及递归/循环Transformer架构，但2606.26488研究压缩对递归推理模型的影响，2607.16051提出层循环MoE模型并研究其扩展性。共享的机制是递归/循环深度，但具体实现和关注点不同，缺乏有辨识度的具体机制证据，因此置信度较低。

## 2607.00341 → 2608.18230 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环Transformer的架构改进，但具体问题不同：DiscoLoop关注多跳推理中的表示错位，MixerLoop关注块内算子选择与计算效率。虽然都涉及循环Transformer，但研究问题差异较大，证据不足。

## 2608.03263 → 2608.18230 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.03263|The Ignition Is Real, and It Lives at the Readout: Latent composition, difficulty-clocked ignition, and the interface-constituted commit in a recurrent-depth reasoner]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环深度推理器/循环语言模型中的内部计算机制，但具体问题不同：前者关注组合点火信号的真实性，后者关注块内算子选择。研究问题不一致，证据不足。

## 2608.09444 → 2608.29376 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都关注循环语言模型（looped LMs）的推理效率问题，但2608.09444聚焦于系统级批处理调度，2608.29376聚焦于模型评估方法，问题不同。

## 2512.14693 → 2606.18206 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2512.14693|Universal Reasoning Model]]
- 目标：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 理由：两篇论文都研究循环Transformer在推理任务上的性能，但 URM 关注非线性增强和优化稳定性，FPRM 关注信号传播和自适应停止，具体问题不同，证据不足。

## 2602.07845 → 2607.15456 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 理由：两篇论文都涉及循环Transformer的推理效率，但RD-VLA关注潜在空间迭代精炼和自适应停止，LLA关注KV缓存压缩。共享的只是循环Transformer背景，具体机制不同。

## 2605.07721 → 2608.03624 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都针对循环Transformer的推理效率问题，但具体问题不同：前者关注KV缓存内存随推理深度线性增长，后者关注潜在过度思考和未分化计算。虽然都涉及循环模型的效率，但研究问题并不高度一致。

## 2605.19943 → 2606.26488 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：两篇论文都研究TRM的推理能力，但2605.19943关注通过噪声注入提升推理准确率，2606.26488关注压缩对推理的影响，问题不同，仅共享TRM架构。

## 2606.22462 → 2608.17981 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两者都引入循环机制以增强模型能力，但具体机制不同：AdaR在图上循环，recirculation在Transformer层间循环，且应用领域不同。

## 2608.09888 → 2608.24136 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：两篇论文都涉及循环潜在推理模型，但2608.09888关注上下文学习与循环潜在推理结合，2608.24136提出测试时干预方法RoFB引导循环推理。共享的机制是循环潜在推理，但具体实现和目的不同，缺乏有辨识度的具体机制证据，因此置信度较低。

## 2608.17981 → 2608.18171 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.17981|Recirculation]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两篇论文都涉及循环Transformer的应用，但前者关注推理期状态追踪，后者关注工具调用。虽然都利用循环机制，但研究问题不同，证据不足。

## 2301.13196 → 2605.17811 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 目标：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 理由：两篇论文都使用循环Transformer，但前者是理论构造，后者是训练动力学研究。共享的机制是循环Transformer，但具体实现和目的不同，证据不足。

## 2603.04971 → 2607.16051 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都涉及MoE和循环/复用，但2603.04971提出跨层复用专家池的MOUE架构，2607.16051提出层循环的Loopie模型，研究问题不同，仅共享MoE和深度复用主题。

## 2603.21676 → 2608.18171 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2603.21676|Thinking Deeper, Not Longer: Depth-Recurrent Transformers for Compositional Generalization]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两篇论文都使用循环Transformer，但前者聚焦于垂直思维链和组合泛化，后者聚焦于工具调用，具体机制不同，证据不足。

## 2606.03287 → 2608.04879 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两者都使用循环Transformer结构，但BA-T用于3D重建，bViT用于图像分类，且具体循环方式不同。

## 2606.04678 → 2607.16051 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都使用循环Transformer架构，但2606.04678用于ASR，2607.16051用于语言模型，且具体机制（如深度条件、层循环）不同，共享的只是宽泛的循环概念。

## 2607.12945 → 2608.08113 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都涉及递归推理和潜在状态，但2607.12945应用于序列推荐，2608.08113应用于逻辑推理，领域不同，仅共享递归推理机制。

## 2608.03624 → 2608.18230 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环Transformer的架构改进，但具体问题不同：前者关注通过MTP引导缓解潜在过度思考和未分化计算，后者关注块内算子选择（循环混合器而非FFN）。虽然都涉及循环模型的设计，但研究问题并不高度一致。

## 1603.08983 → 2606.22462 · `transfers_idea_from` · 0.30

- 来源：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 目标：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 理由：两篇论文都涉及自适应计算时间，但目标论文未明确引用源论文，且具体机制不同：源论文在RNN上使用sigmoid终止单元，目标论文在循环图模型中使用步信息。没有明确引用或沿用证据，不能仅凭概念相似推断。

## 2607.02491 → 2608.16085 · `uses_same_mechanism` · 0.30

- 来源：[[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 目标：[[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 理由：两篇论文都涉及循环Transformer，但具体机制不同：前者使用符号等变循环推理模型指导符号求解器，后者使用循环深度Transformer研究内部可访问性。没有共享有辨识度的具体机制，且研究问题不同。

## 2608.23725 → 2608.24136 · `addresses_same_problem` · 0.30

- 来源：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：两篇论文都涉及循环/深度平衡模型的训练或推理问题，但具体问题不同：前者关注DEQ隐式微分的梯度稳定性，后者关注循环推理模型的测试时干预。没有证据表明它们解决相同的研究问题。

## 2607.02491 → 2608.08113 · `uses_same_mechanism` · 0.25

- 来源：[[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都涉及循环推理模型，但具体机制不同：前者使用符号等变循环推理模型指导符号求解器，后者使用冻结LLM骨干加可训练递归块进行潜在推理。没有共享有辨识度的具体机制，且研究问题不同。

## 2605.07277 → 2606.00605 · `uses_same_mechanism` · 0.20

- 来源：[[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 目标：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 理由：两篇论文都涉及循环或迭代动力学，但具体机制不同：前者使用权重共享动力学表示多解吸引子，后者使用带层归一化的循环线性Transformer学习幂法。没有共享有辨识度的具体机制，且研究问题不同。

## 2606.22462 → 2607.06527 · `uses_same_mechanism` · 0.20

- 来源：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 目标：[[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 理由：两篇论文都涉及循环图模型，但具体机制不同：前者使用步信息和表示-目标关系实现自适应推理，后者使用GRU引导的循环软流模块进行知识图谱问答。没有共享有辨识度的具体机制，且研究问题不同。

## 2608.23725 → 2609.01117 · `uses_same_mechanism` · 0.20

- 来源：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都涉及循环/深度模型中的潜在状态迭代，但具体机制不同：前者是DEQ的隐式微分伴随求解，后者是循环精炼器对潜在思维的迭代修正。没有共享有辨识度的具体机制。

## 2608.31067 → openreview-chaingpt · `uses_same_mechanism` · 0.20

- 来源：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都涉及循环Transformer和深度推理，但具体机制不同：前者通过电路归约和自主停机实现精确计算，后者通过RWKV-Product和SGSA实现潜在推理。没有共享有辨识度的具体机制。

## 2608.31067 → openreview-modr · `uses_same_mechanism` · 0.20

- 来源：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两篇论文都涉及循环Transformer架构，但具体机制不同：前者通过深度感知位置编码和线性注意力实现电路归约，后者通过LoRA多分支路由增强循环模块。没有共享有辨识度的具体机制。
<!-- LLMWIKI:PENDING:END -->


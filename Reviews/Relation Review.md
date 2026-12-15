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

## 2510.04871 → 2506.21734 · `extends` · 0.95

- 来源：[[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]
- 目标：[[Papers/2506.21734|Hierarchical Reasoning Model]]
- 理由：TRM 明确以 HRM 为前作，指出其复杂且可能次优，并在此基础上提出更简单的单网络递归模型，去掉层次结构、固定点定理和一步梯度近似，属于对 HRM 的明确沿用与改进。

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

## 2611.22426 → 2510.24824 · `extends` · 0.95

- 来源：[[Papers/2611.22426|InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers]]
- 目标：[[Papers/2510.24824|Parallel Loop Transformer for Efficient Test-Time Computation Scaling]]
- 理由：InfuseLoop 明确以 vanilla PLT 为基线和前作，指出其训练损失尖峰与循环间信息流受限问题，并在保留 PLT 的 G-SWA 与 KV 共享设计基础上加入跨轨迹状态聚合，属于对 PLT 的直接扩展。

## 2608.13141 → 2111.05297 · `extends` · 0.93

- 来源：[[Papers/2608.13141|MergeOver: Post-Training Token Merging for Recursive Vision Transformers]]
- 目标：[[Papers/2111.05297|Sliced Recursive Transformer]]
- 理由：MergeOver 明确以 SReT 为基座，在其递归权重共享架构上接入 ToMe 令牌合并，属于对 SReT 的后训练扩展；双方证据均直接点名 SReT 的递归共享与计算瓶颈。

## 2610.16427 → 2605.19943 · `alternative_to` · 0.93

- 来源：[[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]
- 目标：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 理由：GAR 与 PTRM 都针对 TRM 确定性递归陷入坏盆地的问题，在测试时通过多次重试/rollout 提升准确率；GAR 明确将 PTRM 作为对比方法，指出其扰动推理状态 z 且对所有谜题抽取新轨迹，而 GAR 改为仅对 halting head 拒绝的谜题重采样答案状态 y，二者构成同一问题下的替代方案。

## 1603.08983 → 2603.08391 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 目标：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 理由：两篇论文都使用自适应计算时间（ACT）机制，通过可学习的停止单元决定循环步数，并采用加权组合输出。具体机制包括：sigmoid终止单元、累积概率阈值、加权平均状态。

## 1807.03819 → 2405.16039 · `predecessor_of` · 0.90

- 来源：[[Papers/1807.03819|Universal Transformers]]
- 目标：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 理由：2405.16039明确将Universal Transformer (1807.03819)作为其基础架构，并针对其参数-计算比问题提出MoEUT解决方案。1807.03819是UT的原始论文，2405.16039在其基础上进行改进。

## 1807.03819 → 2409.15647 · `predecessor_of` · 0.90

- 来源：[[Papers/1807.03819|Universal Transformers]]
- 目标：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 理由：2409.15647 在相关工作中明确讨论 Universal Transformer，指出其采用循环Transformer架构但基于NTP且未使用步数依赖监督，并在此基础上提出FOP与步数依赖训练。这是后作对前作的明确引用与对比，构成 predecessor_of 关系。

## 1807.03819 → 2502.17416 · `predecessor_of` · 0.90

- 来源：[[Papers/1807.03819|Universal Transformers]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：2502.17416明确引用1807.03819（Universal Transformer）作为循环Transformer的早期工作，并指出其关注困惑度而非下游推理任务，而本文则聚焦于循环模型的推理归纳偏置。2502.17416在1807.03819的基础上扩展了循环Transformer的应用与理解，因此1807.03819是2502.17416的前作。

## 1908.06315 → implicitly-defined-neural-networks-for-sequence-labeling · `predecessor_of` · 0.90

- 来源：[[Papers/1908.06315|Implicit Deep Learning]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：目标论文提出隐式定义神经网络（INN），用整条隐藏状态序列的耦合非线性方程组替代因果 RNN；来源论文系统建立隐式深度学习框架，并在相关工作中明确将 Kolter 等的 Deep Equilibrium Models 等隐式序列建模工作列为后续突破，而 INN 正是同一隐式不动点/方程组思路在序列标注上的早期实例。来源论文的框架性表述与目标论文的隐式方程方法高度一致，且来源论文发表于 2019–2020 年，目标论文为其后隐式序列建模工作的直接前身。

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

## 2402.04029 → 2006.08591 · `alternative_to` · 0.90

- 来源：[[Papers/2402.04029|Positive concave deep equilibrium models]]
- 目标：[[Papers/2006.08591|Monotone operator equilibrium networks]]
- 理由：pcDEQ 明确将 monDEQ 作为替代方案：两者都旨在为 DEQ 提供不动点存在唯一性与迭代收敛保证，但 monDEQ 依赖单调算子理论、需复杂参数化与 FFT 卷积逆，pcDEQ 则用非负权重与凹激活、标准不动点迭代实现更简单的保证。

## 2402.13572 → 2502.17416 · `predecessor_of` · 0.90

- 来源：[[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：2502.17416明确引用并扩展了2402.13572的工作。2402.13572提出AlgoFormer，将计算划分为前处理、循环和后处理，并证明循环Transformer能实现梯度下降等算法；2502.17416在此基础上进一步研究循环Transformer在语言模型中的推理归纳偏置，并引用2402.13572作为相关工作。

## 2405.16039 → 2607.16051 · `predecessor_of` · 0.90

- 来源：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：MoEUT是较早的循环MoE架构，Loopie论文明确引用MoEUT作为相关工作，并指出其局限（未与MoE缩放兼容、未在固定计算预算下比较），Loopie在此基础上提出层循环和计算匹配的缩放配方，是对MoEUT的扩展和改进。

## 2409.15647 → 1603.08983 · `extends` · 0.90

- 来源：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 目标：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 理由：Looped Transformer 论文在讨论自适应推理时明确以 ACT/PonderNet 作为停止机制的先例，并在此基础上提出步数依赖训练与循环 Transformer 架构，属于对 ACT 思想的沿用与扩展。

## 2410.11268 → 2410.08292 · `contradicts` · 0.90

- 来源：[[Papers/2410.11268|Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent]]
- 目标：[[Papers/2410.08292|Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?]]
- 理由：两篇论文研究同一问题（线性循环 Transformer 的上下文线性回归/多步梯度下降），但结论相反：2410.08292 证明梯度流收敛到实现多步预条件梯度下降的全局最优解，而 2410.11268 指出其误差界随循环次数 T 指数增长、需 exp(Ω(T)) 样本，并给出随 T 指数衰减的误差界，直接反驳前者的样本复杂度结论。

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

## 2506.21734 → 2605.28919 · `extends` · 0.90

- 来源：[[Papers/2506.21734|Hierarchical Reasoning Model]]
- 目标：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 理由：CosmicFish-HRM 明确以 HRM 为基础，将 HRM 的分层循环推理核心嵌入解码器语言模型，并加入可学习自适应暂停机制，使原本面向谜题任务的 HRM 扩展为开放文本自回归语言模型。目标论文在相关工作和方法中直接引用并改造 HRM，属于后作对前作的明确沿用与扩展。

## 2507.07996 → 2511.08577 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 目标：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 理由：两篇论文都关注动态调整Transformer深度以提升推理效率，并都识别出过度思考现象，提出选择性跳过或重复层/迭代的方法。

## 2507.10524 → 2605.07721 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 目标：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 理由：两篇论文都针对循环Transformer的KV缓存管理问题，提出了通过共享或固定大小缓存来降低内存消耗的机制。MoR采用递归级KV缓存，仅缓存活跃token的KV对；MELT每层共享固定大小KV缓存并通过门控更新。两者都旨在解决循环深度增加导致KV缓存线性增长的问题，且都涉及缓存共享策略。

## 2510.04871 → 2605.28919 · `extends` · 0.90

- 来源：[[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]
- 目标：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 理由：2605.28919 明确以 HRM 为基础构建 CosmicFish-HRM，将 HRM 的层级循环核心嵌入语言模型并加入自适应暂停机制；而 2510.04871 提出 TRM 作为对 HRM 的简化与改进。2605.28919 在相关工作中讨论 HRM 并沿用其层级循环结构，属于对 HRM 谱系（含 TRM 简化思想）的扩展应用。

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

## 2603.05234 → 2605.19943 · `extends` · 0.90

- 来源：[[Papers/2603.05234|Recursive Inference Machines for Neural Reasoning]]
- 目标：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 理由：RIM论文将TRM形式化为RIM实例（SimRIM，Reweighter为恒等），并引入重加权组件扩展TRM；PTRM论文直接基于TRM提出推理时噪声注入方法。RIM明确以TRM为基线并扩展其框架，构成对TRM的扩展关系。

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

## 2604.12946 → towards-looped-models-done-right-part-ii · `extends` · 0.90

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：后作明确将 Parcae 的输入注入作为最强基线进行对比，并指出其未约束携带状态沿输入方向的分量，进而提出 OrthoInj 改进，构成对前作方法的明确沿用与扩展。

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

## 2604.21106 → 2609.01343 · `compares_with` · 0.90

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：SMELT 在 Related Work 中明确讨论 Schwethelm et al. 的等深度缩放定律与循环等价指数 φ，并指出其固定 FLOPs 会缩小循环模型唯一参数、缺陷可能反映参数损失而非循环本身，构成直接的方法对比与批评。

## 2604.21254 → 2606.01495 · `compares_with` · 0.90

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 理由：CART 在 Related Work 中明确将 Hyperloop Transformers 列为对比对象，指出其每次循环重新计算 K、V 且无显式谱半径保证，而 CART 采用冻结 KV 锚点和 LTI 门，构成直接的方法对比。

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

## 2605.26797 → recycler-hidden-state-recycling · `compares_with` · 0.90

- 来源：[[Papers/2605.26797|Latent Recurrent Transformer: Architecture Exploration, Training Strategies, and Scaling Behavior]]
- 目标：[[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]
- 理由：Recycler 在相关工作中明确将自身与 Latent Recurrent Transformer 对比：两者都把上一 token 的高层状态注入当前 token，但 Recycler 使用更简单的加性适配器与浅层 MTP 式多遍近似，而 LRT 使用 KV 投影与残差注入。双方卡片均提供了该对比的原文证据。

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

## 2606.18208 → 2510.25741 · `extends` · 0.90

- 来源：[[Papers/2606.18208|Looped World Models]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：LoopWM 将 Ouro 等循环语言模型的循环架构迁移到世界建模，明确引用 Ouro 作为循环语言模型代表，并指出其未涉及动作条件状态转移或环境模拟，从而在循环架构基础上扩展到新领域。

## 2606.18208 → 2607.16051 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2606.18208|Looped World Models]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都使用循环Transformer架构，但具体机制不同：2606.18208 使用循环动力学核心和谱稳定性约束，2607.16051 使用层循环和计算匹配的缩放配方。虽然共享循环Transformer概念，但具体机制（如谱稳定性 vs 层循环）有辨识度差异，且两篇论文没有相互引用，因此不构成前作关系。但两者都针对循环Transformer的稳定性或扩展性问题，且都涉及自适应计算，因此可视为使用相同机制（循环Transformer）但具体实现不同。

## 2606.29983 → 2607.20519 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环Transformer中的自适应深度/停止机制问题。2606.29983关注训练时停止调度的选择对长度外推稳定性的影响，2607.20519诊断学习到的暂停门与轨迹形成的耦合问题，均聚焦于循环深度选择与停止规则的设计。

## 2607.00774 → 2111.05297 · `extends` · 0.90

- 来源：[[Papers/2607.00774|Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers]]
- 目标：[[Papers/2111.05297|Sliced Recursive Transformer]]
- 理由：SoftMoR 在递归 ViT 上引入软混合聚合，明确把 SReT 列为递归权重共享的先行工作并指出其未解决中间递归表示利用问题，属于对 SReT 递归范式的扩展。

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

## 2608.23725 → 1909.01377 · `extends` · 0.90

- 来源：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 目标：[[Papers/1909.01377|Deep Equilibrium Models]]
- 理由：2608.23725 明确以 DEQ（1909.01377）的隐式微分伴随系统为对象，指出其近奇异 Jacobian 导致伴随放大问题，并提出响应重整化方法改进 DEQ 的反向传播，属于对前作框架的明确沿用与扩展。

## 2608.24136 → 2608.26556 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都研究循环Transformer/循环推理模型的推理动力学和计算时间。2608.24136关注如何通过主动引导潜在轨迹来改进冻结的循环推理模型，而2608.26556研究循环Transformer的推理时间由什么决定，并发现动力学相决定计算缩放。两者都聚焦于循环模型的推理过程，但具体问题不同：前者是测试时干预方法，后者是动力学相分析。然而，两者都涉及循环模型的推理动力学和计算成本，且都关注推理时的迭代行为。

## 2608.24136 → 2612.08401 · `predecessor_of` · 0.90

- 来源：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 目标：[[Papers/2612.08401|Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering]]
- 理由：2612.08401 在相关工作与实验中明确将 RoFB 作为前作进行对比：指出 RoFB 的排斥力只作用于单次读出内的 token 对、不保留历史，并在 36 个检查点上与 push 直接比较。这是后作对前作的明确引用与对比证据。

## 2608.26556 → 2608.29376 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都研究循环/递归 Transformer 的推理动力学和计算时间。2608.26556 研究循环 Transformer 的推理时间由动力学相决定，2608.29376 研究递归模型在代码生成中的优势是否随训练时间变化。两者都关注循环模型的推理行为（计算时间或生成性能）如何随迭代/训练变化，并强调单检查点评估的不足。

## 2608.29376 → openreview-modr · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两篇论文都研究深度循环Transformer，并都明确引用Huginn作为基础模型。2608.29376研究TRM-AR（递归模型）与标准Transformer的对比，而openreview-modr在Huginn的循环模块中引入多分支路由。两者共享'深度循环Transformer'这一具体架构机制。

## 2608.31067 → 2409.15647 · `compares_with` · 0.90

- 来源：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 目标：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 理由：2608.31067 在实验对比中明确将 Fan et al. (2025) 的循环 Transformer（即 2409.15647）作为基线，指出其在训练深度之外迅速崩溃至随机水平，而自身构造保持精确。这是后作对前作的明确对比证据。

## 2609.01117 → openreview-chaingpt · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都采用循环递归机制在潜在空间中进行推理，并都明确引用了TRM（Tiny Recurrent Model）作为基础。2609.01117的循环精炼器直接采用TRM的递归模块，而openreview-chaingpt的循环深度方法也基于类似的递归思想。两者共享'通过循环递归在潜在空间迭代精炼'这一具体机制。

## 2609.01449 → 2610.18649 · `transfers_idea_from` · 0.90

- 来源：[[Papers/2609.01449|Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：2610.18649 明确将 TRM 的训练/推理机制（深监督、截断递归、自适应停机、演绎格）移植到消息传递网络，而 2609.01449 的共享更新正是以 TRM 式循环 Transformer 为基础；两者共享截断反传与循环精化机制，且 2610.18649 明确以 TRM 为前作进行迁移。

## 2609.16485 → 1909.01377 · `extends` · 0.90

- 来源：[[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]]
- 目标：[[Papers/1909.01377|Deep Equilibrium Models]]
- 理由：后作明确以原始 DEQ 为前作，指出其常数内存优势并未消除前向求根与反向线性求解的工作量，并在此基础上提出带证书的延拓推理与训练修复框架，属于对前作的明确扩展。

## 2609.31360 → 2606.06574 · `contradicts` · 0.90

- 来源：[[Papers/2609.31360|Programs-of-Layers in LLMs through the Lens of Cortical Areas]]
- 目标：[[Papers/2606.06574|Skip a Layer or Loop It? Learning Program-of-Layers in LLMs]]
- 理由：目标论文提出 POLAR 学习路由器可在冻结模型上预测跳过/重复层程序并提升准确率；源论文明确复现该工作，报告其学习路由器在 pass@1 上的增益无法复现、top-1 始终塌缩为标准前向传播，构成直接矛盾。

## 2609.34488 → 2602.05999 · `extends` · 0.90

- 来源：[[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]
- 目标：[[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 理由：FlexLoop明确以IRU/循环计算用于DRL为前作，指出其固定深度训练导致循环深度特化，并在其基础上提出弹性后训练框架，属于明确沿用并改进前作。

## 2609.34538 → 2610.21594 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两篇论文都针对循环 Transformer 自回归解码延迟高的问题，并都采用自推测解码/流水线推测解码来加速，研究问题高度一致；且双方都明确引用/对比 LoopSpec 等同类工作。

## 2609.34585 → 2610.18649 · `transfers_idea_from` · 0.90

- 来源：[[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：TRM4CO 明确以 Tiny Recursive Model 的潜递归与测试时计算扩展为骨干，而目标文明确将 TRM 的深监督、截断递归、自适应停机与演绎格等训练/推理机制移植到消息传递网络，并直接引用 TRM（Jolicoeur-Martineau, 2025）作为来源；这是清晰的后作对前作机制的沿用与迁移证据。

## 2609.34585 → 2610.16427 · `uses_same_mechanism` · 0.90

- 来源：[[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]
- 目标：[[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]
- 理由：两篇论文都基于 Tiny Recursive Model 的权重共享递归精化机制（潜状态 z 与答案状态 y、深度监督、halting head），机制具体一致；TRM4CO 还明确引用 TRM 作为骨干。

## 2609.40305 → 2611.22757 · `predecessor_of` · 0.90

- 来源：[[Papers/2609.40305|Looped Diffusion Transformer]]
- 目标：[[Papers/2611.22757|LoopPrune: Recurrent Pruning for Looped Diffusion Transformers]]
- 理由：LoopPrune 明确以 Looped-DiT 为被剪枝对象，指出其重复注意力与 MLP 带来内存和推理成本，并直接在其上做循环感知剪枝；这是后作对前作模型的明确沿用与对比。

## 2609.40305 → 2612.02451 · `predecessor_of` · 0.90

- 来源：[[Papers/2609.40305|Looped Diffusion Transformer]]
- 目标：[[Papers/2612.02451|Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers]]
- 理由：LoopCache 明确以 Looped-DiT 为加速对象，指出其每个采样步仍运行完整网络导致采样慢，并沿用其共享块循环结构设计缓存；属于后作对前作模型的明确沿用。

## 2610.02185 → 2609.24196 · `extends` · 0.90

- 来源：[[Papers/2610.02185|Decoding Looped Transformers Better for (Almost) Free]]
- 目标：[[Papers/2609.24196|LoopCD: Loop-wise Contrastive Decoding for Improving Reasoning in Looped Language Models]]
- 理由：2610.02185（LoopCD）明确引用并扩展2609.24196的LoopCD方法：前者将后者基于早期/最终循环logits对比的解码扩展为隐藏状态与logits两种引导空间、自适应强度，并在四个模型族上验证及减半循环次数。

## 2610.02383 → 2605.20670 · `compares_with` · 0.90

- 来源：[[Papers/2610.02383|The Surprising Effectiveness of Shared Memory in Looped Transformers]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：LPT 论文在相关工作与实验中明确将 LT2 混合循环架构作为对比对象：指出 LT2 虽减少全注意力缓存数量，但每个剩余全注意力层在每次递归仍需独立全上下文缓存，并在五次递归时报告 H-LPT 相对 LT2 的困惑度、准确率与内存对比。

## 2610.16427 → 2510.04871 · `extends` · 0.90

- 来源：[[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]
- 目标：[[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]
- 理由：2610.16427 明确以 TRM 为基座，针对其失败轨迹提出 Gated Answer Resampling，在 TRM 的答案状态 y 上做测试时重采样，属于对 TRM 的直接扩展。

## 2610.18547 → 2610.23302 · `transfers_idea_from` · 0.90

- 来源：[[Papers/2610.18547|Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：Spatial-TRM 明确沿用 TRM 的潜在递归精化机制（z/y 双状态、共享两层 Transformer、每周期 4 次 z 更新后 1 次 y 更新、训练期停机头），并将其迁移到自然图像空间上下文预测；ICS 则是在冻结 TRM 类递归推理器上做输入条件搜索。两者共享 TRM 这一具体机制，但 Spatial-TRM 的迁移对象是 TRM 本身而非 ICS，因此以 transfers_idea_from 指向 ICS 证据不足。更准确地说，二者是同一 TRM 机制的两个下游应用，但候选对要求给出双方证据支持的关系；Spatial-TRM 卡片明确引用 TRM 并说明“adapt this latent refinement mechanism”，而 ICS 卡片也以 TRM 为基座并引用其深度缩放。由于 ICS 并非 Spatial-TRM 的直接前作，且 Spatial-TRM 未引用 ICS，不能判 extends/predecessor_of。二者共享“冻结/紧凑递归推理器 + 测试时重复精化”的具体机制，可判 uses_same_mechanism。

## 2610.20951 → 2510.25741 · `extends` · 0.90

- 来源：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：LEV 明确以 Ouro 等原生循环语言模型为骨干，把其循环深度机制用于多选题决策模型，并联合训练所有深度、加装一致性停止器，属于对 Ouro 循环架构的后续扩展应用。

## 2610.23036 → towards-looped-models-done-right-part-ii · `predecessor_of` · 0.90

- 来源：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：Part II 明确引用并沿用 Part I 的 Huginn 式设计与固定宽深度先验（引用 [2]），在其基础上研究不动点与成本削减，构成明确的后作对前作的沿用与对比。

## 2610.23302 → 2510.04871 · `extends` · 0.90

- 来源：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 目标：[[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]
- 理由：Spatial-TRM明确沿用TRM的潜在递归精化机制（z/y两状态、共享网络、深度监督、学习停机），并将其从离散抽象推理迁移到自然图像空间上下文预测。

## 2610.26030 → 2604.21106 · `extends` · 0.90

- 来源：[[Papers/2610.26030|Truncate or Not? A Scaling Study of Looped Transformers with Truncated Backpropagation]]
- 目标：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 理由：2610.26030 明确引用 Iso-Depth（2604.21106）并指出其只对全BPTT与半长反向传播分别拟合缩放律、未联合建模前向与反向循环数；本文在其基础上提出同时建模前向循环数T与反向循环数B的统一有效参数缩放律，属于明确的后作扩展。

## 2610.30128 → 2611.29462 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2610.30128|Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation]]
- 目标：[[Papers/2611.29462|MoR4Rec: Mixture-of-Recursion for Sequential Recommendation]]
- 理由：两篇论文都针对序列推荐中固定深度模型对所有交互项施加统一计算深度、无法按项分配计算的问题，并提出物品级自适应递归深度方案。

## 2610.38822 → 2611.19649 · `alternative_to` · 0.90

- 来源：[[Papers/2610.38822|CopyLoop: Fast Looped Transformer Decoding via Context Copying and Shallow Screening]]
- 目标：[[Papers/2611.19649|LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers]]
- 理由：两篇论文都针对循环 Transformer 自回归解码延迟高的问题，提出免训练的投机解码加速方案，但机制不同：CopyLoop 用上下文复制后缀加浅层筛选，LoopFill 用后缀树与浅层循环预测合并成草稿树。LoopFill 明确将 LoopSpec/WaveFront 等流水线自投机方法列为对比基线，并指出其只沿循环深度起草单个 token 的局限；CopyLoop 也以 LoopSpec/WaveFront 为基线。二者构成同一问题下的替代方案。

## 2611.08977 → 2605.21488 · `alternative_to` · 0.90

- 来源：[[Papers/2611.08977|Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model]]
- 目标：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 理由：EBR 明确将 EqR 列为相关工作，并指出 EqR 学习无约束循环更新，而 EBR 通过能量梯度下降定义动力学，使驻点对应梯度消失；两者都针对循环潜在推理的收敛与测试时计算，但机制不同，构成替代关系。

## 2611.19649 → 2609.17184 · `extends` · 0.90

- 来源：[[Papers/2611.19649|LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers]]
- 目标：[[Papers/2609.17184|LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers]]
- 理由：LoopFill 明确将 LoopSpec/WaveFront 作为基线，指出其只沿循环深度起草单个 token、加速比受 T/d 限制且拒绝后强制重启，并在此基础上引入后缀树多 token 草稿与浅层循环预测合并到同一草稿树，属于对前作的明确沿用与扩展。

## 2611.19896 → 2611.30205 · `compares_with` · 0.90

- 来源：[[Papers/2611.19896|LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models]]
- 目标：[[Papers/2611.30205|PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency]]
- 理由：PackLoop 在相关工作与实验中明确将 LoopSkim 作为对比基线，指出其未对 pass 成本建模，并在重实现后报告 PackLoop 相对 LoopSkim 的加速比；LoopSkim 则聚焦单请求流水线自投机，二者构成直接可比关系。

## 2611.20404 → 2608.08888 · `extends` · 0.90

- 来源：[[Papers/2611.20404|Latent Feedback Is a Compute and Data Amplifier]]
- 目标：[[Papers/2608.08888|Full-bandwidth transformer]]
- 理由：2611.20404 在相关工作中直接讨论 Full-bandwidth Transformer，并指出其以更多 token 而非更多轮数比较，本文在其潜在反馈机制上做数据受限缩放律分析，属于明确沿用与扩展。

## 2611.24301 → 2612.11533 · `addresses_same_problem` · 0.90

- 来源：[[Papers/2611.24301|LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers]]
- 目标：[[Papers/2612.11533|LoopMax: Aggressive Speculative Decoding for Looped Transformers]]
- 理由：两篇论文都针对循环 Transformer 自投机解码中“每 token 需多次遍历循环权重、且每循环维护独立 KV 缓存导致长上下文解码延迟与内存流量高”的同一核心问题，并都提出无损加速方案。

## 2611.28227 → 2002.09402 · `extends` · 0.90

- 来源：[[Papers/2611.28227|Feedback Shortcut: Speculative Decoding for Latent Feedback Transformers]]
- 目标：[[Papers/2002.09402|Addressing Some Limitations of Transformers with Feedback Memory]]
- 理由：Feedback Shortcut 明确以 Feedback Transformer 为前作，指出其顺序反馈依赖破坏投机解码，并在此基础上提出状态对齐替身与流水线修正。

## 2611.28227 → 2611.20404 · `extends` · 0.90

- 来源：[[Papers/2611.28227|Feedback Shortcut: Speculative Decoding for Latent Feedback Transformers]]
- 目标：[[Papers/2611.20404|Latent Feedback Is a Compute and Data Amplifier]]
- 理由：Feedback Shortcut 明确以潜在反馈 Transformer 为对象，针对其顺序反馈破坏投机解码的问题提出状态对齐与流水线修正，属于对前作模型与训练设置的直接沿用和扩展。

## 2611.30205 → 2611.05150 · `extends` · 0.90

- 来源：[[Papers/2611.30205|PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency]]
- 目标：[[Papers/2611.05150|What Sets the Serving Speed of Looped Language Models? Measurements and Optimizations Graded by Exactness]]
- 理由：PackLoop 明确以 Lu et al. (2026) 的 vllm-rlt 块模式为对照，指出其把并发下投机失效归因于 GPU 饱和，而 PackLoop 将成本定位到 KV 读取行并证明共享行后高负载下投机仍有利；这是对前作引擎/调度方案的明确沿用与改进。

## 2611.33896 → 2611.40037 · `alternative_to` · 0.90

- 来源：[[Papers/2611.33896|Looped Models are Fast Multi-Token Predictors]]
- 目标：[[Papers/2611.40037|Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers]]
- 理由：两文都针对循环 Transformer 的自推测解码，但路线不同：Floodgates 用 LoRA 训练掩码槽位在单次浅层循环并行起草多 token 并读取最终循环前缀缓存；LoopAhead 免训练，用早期 bonus logits 与块波前流水线推进多 token。二者互为替代方案。

## 2611.33896 → 2612.03418 · `alternative_to` · 0.90

- 来源：[[Papers/2611.33896|Looped Models are Fast Multi-Token Predictors]]
- 目标：[[Papers/2612.03418|LoopD: Diffusion Drafting for Looped Language Models]]
- 理由：两篇论文都针对循环语言模型的自推测解码，且都使用 LoRA 适配浅层循环并行起草多个 token；但 Floodgates 读取最终循环前缀缓存、起草与验证交替，LoopD 只读取第一层循环缓存、采用扩散蒸馏并与跨深度验证重叠。双方卡片均明确将对方列为对比方法，属于同一问题的替代方案。

## 2611.33948 → 2611.02857 · `extends` · 0.90

- 来源：[[Papers/2611.33948|Where to Approximate: Understanding and Accelerating Looped Multi-View Reconstruction]]
- 目标：[[Papers/2611.02857|Solv3R: 3D Looped Transformer as a Multi-view Solver]]
- 理由：Déjà Vite 明确以 Solv3R 为前作：Solv3R 使循环更新与迭代索引无关并研究随机扰动下的稳定性，Déjà Vite 在此基础上研究近似操作误差的传播并设计加速调度，属于对前作的直接扩展与对比。

## 2611.34821 → 2609.01343 · `contradicts` · 0.90

- 来源：[[Papers/2611.34821|LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文在预算匹配下对循环 MoE 的收益来源给出相反结论：SMELT 报告循环中间层在匹配参数、FLOPs 与 KV cache 时优于未循环基线并节省训练 FLOPs；而 2611.34821 明确以 SMELT 为对照，构造非重访控制后声称参数重访本身几乎不带来收益，收益来自网络形状、残差缩放与优化器设置。双方均直接点名对方并给出可核对的实验证据。

## 2611.37142 → 2610.35556 · `alternative_to` · 0.90

- 来源：[[Papers/2611.37142|Towards One-Loop Inference for Looped Language Models]]
- 目标：[[Papers/2610.35556|LoopFold: Parallelizing Recurrent Depth in Looped Transformers]]
- 理由：两文都针对循环语言模型串行深度带来的解码延迟，用第一轮循环预测后续状态；LoopFold 并行运行骨干并校正输出，而 2611.37142 直接预测晚状态、省略中间骨干调用，二者是同一问题的不同替代方案，且后者明确引用前者。

## 2611.40037 → 2612.03418 · `predecessor_of` · 0.90

- 来源：[[Papers/2611.40037|Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers]]
- 目标：[[Papers/2612.03418|LoopD: Diffusion Drafting for Looped Language Models]]
- 理由：LoopD 明确将 LoopAhead 列为现有流水线自推测方法，并指出其依赖额外辅助网络、起草仍占顺序步骤，随后提出用 LoRA 扩散草稿器并行起草 token 块作为改进；这是后作对前作的明确引用与对比。

## 2612.11715 → 2605.30215 · `extends` · 0.90

- 来源：[[Papers/2612.11715|LoopViM: Looped Visual Memory Transformer]]
- 目标：[[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 理由：LoopViM 明确以 DVLT（即 2605.30215 的循环多视图重建基线）为对照，指出其权重共享虽消除参数增长但未消除稠密 token 上反复全局注意力的 O(RN²) 代价，并在此基础上用持续工作记忆替代全全局注意力，属于对前作的直接扩展与改进。

## 2612.14712 → 2510.25741 · `compares_with` · 0.90

- 来源：[[Papers/2612.14712|Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：DMO 论文明确将 Ouro 的期望交叉熵加退出分布正则作为对比基线，并给出理论分解（期望交叉熵 = 混合负对数似然 + KL(π∥r)）与实验比较，属于直接对比关系。

## 2111.05177 → 2604.11279 · `applies_to` · 0.88

- 来源：[[Papers/2111.05177|On Training Implicit Models]]
- 目标：[[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 理由：源论文提出幻影梯度（phantom gradient）作为隐式模型（DEQ）的轻量级近似反向传播方法；目标论文DEQ-Unmix将深度平衡模型应用于高光谱解混，并采用隐式微分进行训练。目标论文的隐式微分训练正是源论文所研究的隐式模型梯度计算场景，属于将源方法的应用领域扩展。

## 2402.04029 → 2609.30277 · `extends` · 0.88

- 来源：[[Papers/2402.04029|Positive concave deep equilibrium models]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：SheafDEQ 明确以 SubDEQ（即 pcDEQ 的次齐次 DEQ 框架）为基础，指出其图实现使用固定归一化邻接算子的局限，并扩展为状态依赖的自适应 sheaf 传播，同时沿用其正次齐次收缩保证唯一均衡与收敛。这是后作对前作框架的明确沿用与扩展。

## 2402.13572 → 2608.11233 · `predecessor_of` · 0.88

- 来源：[[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：2402.13572提出AlgoFormer，将Transformer分为pre、loop、post三个部分，其中循环部分共享权重，用于算法学习。2608.11233将预训练模型改造为类似的prelude、recurrent block、coda结构，并安装循环机制。后者明确引用了前者的相关工作，并采用了类似的三区域架构，因此前者是后者的前身。

## 2410.15059 → 1908.06315 · `extends` · 0.88

- 来源：[[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]
- 目标：[[Papers/1908.06315|Implicit Deep Learning]]
- 理由：DEAR 明确将神经算法推理重构为在 GNN 处理器上求解不动点方程，并采用 DEQ 式根求解器；1908.06315 系统建立了隐式预测规则与不动点方程框架，DEAR 是对该隐式/平衡框架在算法推理任务上的明确沿用与扩展。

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

## 2603.01914 → 2607.20519 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都研究循环语言模型中的 token 级自适应深度/早退问题：AdaPonderLM 提出迭代特定 MLP 门控与单调持久掩码实现 token 级自适应深度，2607.20519 系统诊断循环 Transformer 中自适应深度的轨迹-读出耦合问题并比较学习门与后验读出。研究问题高度一致，均关注循环模型中何时停止迭代以及门控/读出机制的有效性。

## 2603.08082 → 2604.18839 · `compares_with` · 0.88

- 来源：[[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 目标：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 理由：2603.08082 在受控自回归设置下评估 TRM 风格递归，发现完整自回归 TRM 无一致收益；2604.18839 提出 DRM 并明确以 TRM 为基线比较，报告 DRM 在 ARC-Easy 上比 TRM 提升近 5%。两篇卡片均提供直接对比 TRM 的原文证据，构成明确的 compares_with 关系。

## 2604.11279 → 2605.19705 · `uses_same_mechanism` · 0.88

- 来源：[[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 目标：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 理由：两篇论文都采用深度平衡模型（DEQ）框架，通过不动点迭代求解问题，并利用隐式微分进行常数内存训练。它们都针对DEQ的计算成本或训练稳定性问题提出改进，如Anderson加速或惯性动量与重启机制。

## 2605.11011 → 2609.03379 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 目标：[[Papers/2609.03379|RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory]]
- 理由：两文都研究将预训练LLM改造为权重共享循环块以在测试时扩展潜空间计算，并都关注循环稳定性与自适应停机/早停；RecurTrace明确将LoopUS列为同类方法并指出其停机过度花费循环。

## 2605.12466 → 2211.09961 · `extends` · 0.88

- 来源：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 目标：[[Papers/2211.09961|Path Independent Equilibrium Models Can Better Exploit Test-Time Computation]]
- 理由：Attractor Models 明确以 Deep Equilibrium Models 为前作，把循环语言模型的迭代细化转化为输出嵌入空间中的不动点求解，并用隐式微分训练；平衡模型论文则系统研究平衡模型的不动点、路径无关性与测试时迭代扩展。前者是对后者不动点/隐式微分框架在语言建模上的明确沿用与扩展。

## 2605.21488 → 2607.11116 · `contradicts` · 0.88

- 来源：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 目标：[[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 理由：EqR 主张迭代推理模型通过塑造任务条件吸引子景观，使测试时深度/广度扩展可靠地提升推理准确率；而 2607.11116 通过受控实验证明一个带学习初始化的 DEQ 发生“惰性恒等坍缩”，其不动点求解退化为复制初始状态，绕过求解器对精度无影响，即隐式迭代计算可能静默无效。两者对“迭代/均衡推理是否真正进行计算并可从测试时扩展中获益”给出相反结论。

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

## 2607.28751 → 2610.22075 · `compares_with` · 0.88

- 来源：[[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：2610.22075 在相关工作与问题设定中明确把 ReLoop-UME 归为“不剪枝直接循环预训练 VLM”的路线，并与之对比：其指出这类方法参数量近乎不变，而本文走剪枝后再循环以降低参数足迹。这是后作对前作的明确对比证据，方向为 2610.22075 对比 2607.28751。

## 2608.08113 → 2608.11233 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都关注如何将递归或循环机制集成到预训练语言模型中，ReLIT通过冻结骨干加递归块实现潜在推理，而2608.11233通过改造预训练模型为循环深度系统，它们都试图在不损害基础模型能力的前提下增强推理能力。

## 2608.20083 → 2609.01117 · `uses_same_mechanism` · 0.88

- 来源：[[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都采用迭代多跳推理与工作记忆/潜在状态更新机制，通过循环精炼潜在表示来逐步修正中间假设。SABET-QA使用可微工作记忆上的迭代多跳推理，LRT使用循环精炼器迭代精炼连续潜在思维。两者都强调通过迭代计算提升推理能力，且都涉及潜在状态的更新与精炼。

## 2608.31067 → 1807.03819 · `extends` · 0.88

- 来源：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 目标：[[Papers/1807.03819|Universal Transformers]]
- 理由：2608.31067 明确以 Universal Transformer（1807.03819）的权重共享循环架构为基础，通过深度感知位置编码、线性注意力与自主停机构造出可证明精确的电路归约模型，属于对 UT 框架的明确沿用与扩展。

## 2609.01449 → 2610.23302 · `transfers_idea_from` · 0.88

- 来源：[[Papers/2609.01449|Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：2610.23302 明确沿用 TRM 的潜在精化机制（两状态递归、深监督、自适应停机）并迁移到空间上下文预测；2609.01449 的共享更新同样以 TRM 式循环 Transformer 为基础，两者共享权重共享递归精化与截断反传机制，且 2610.23302 明确以 TRM 为前作。

## 2609.28809 → 2610.18649 · `transfers_idea_from` · 0.88

- 来源：[[Papers/2609.28809|Stream Recursion Model (SRM)]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：2610.18649 明确将微小递归模型（TRM）的训练与推理机制——深监督、截断递归、自适应停机、离散演绎格——移植到权重共享的递归消息传递网络上；SRM 则是对 HRM 多流递归架构的改造，二者同属 HRM/TRM 递归精化谱系。2610.18649 的原文直接说明其机制来自 TRM，因此可视为从该谱系转移思想。

## 2609.30277 → implicitly-defined-neural-networks-for-sequence-labeling · `extends` · 0.88

- 来源：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：SheafDEQ 明确将隐式定义的神经网络（INN）作为深度均衡模型（DEQ）的前身：INN 用牛顿-克雷洛夫方法求解隐式方程组，而 SheafDEQ 在 DEQ 框架下引入 sheaf 传播与次齐次收缩保证。SheafDEQ 的均衡更新与隐式微分继承自 INN/DEQ 路线，属于对后者的扩展。

## 2609.36636 → 2610.23036 · `addresses_same_problem` · 0.88

- 来源：[[Papers/2609.36636|What Makes Recurrence Effective in Looped Language Models?]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇论文都在受控预训练条件下拆解循环语言模型的设计轴：源文研究层与迭代的分配、历史状态注入与时间步条件化如何决定循环有效性；目标文把循环位置（prelude–loop–coda 包络）、输入注入与循环状态组织三条轴拆开逐一归因。二者共享同一研究问题——循环语言模型中哪些设计选择带来增益。

## 2610.06949 → 2609.37818 · `extends` · 0.88

- 来源：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 目标：[[Papers/2609.37818|Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue]]
- 理由：AdaLoop 在引言中明确把 Thinking-in-Depth（即 LoopSLM 的循环潜推理路线）列为前作，并指出其面向副语言对话、未覆盖通用音频理解基准，随后提出问题条件化自适应停机来扩展该路线；这是后作对前作的明确引用与对比。

## 2610.23036 → 2611.34276 · `uses_same_mechanism` · 0.88

- 来源：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 目标：[[Papers/2611.34276|Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation]]
- 理由：两文共享同一套具体机制：prelude–core–coda 三明治拓扑、共享 Core 循环、以及每步向循环状态注入固定 prelude 表示。前者把该设计拆解归因并证明其优于 Ouro，后者在此基础上提出门控内循环状态更新与跨阶段残差，属于同一机制谱系。

## 2611.27610 → 1908.06315 · `extends` · 0.88

- 来源：[[Papers/2611.27610|Circular Predictive Coding Unlocks Effective Depth]]
- 目标：[[Papers/1908.06315|Implicit Deep Learning]]
- 理由：CPCN 论文明确将深度平衡模型（DEQ）作为其等价对象，并证明环形预测编码网络的零能量平衡态等价于 DEQ 固定点、可用平衡传播近似隐式梯度；而 1908.06315 正是建立隐式不动点模型与良定性/训练理论的基础工作。CPCN 在 DEQ 固定点框架上扩展出环形预测编码实现，构成对隐式不动点模型理论的明确沿用与扩展。

## 2611.31154 → 2610.25076 · `extends` · 0.88

- 来源：[[Papers/2611.31154|Attention Latent Feedback]]
- 目标：[[Papers/2610.25076|P2N: Reusing Deep Representations for Greater Effective Depth]]
- 理由：ALF 明确把 P2N 归入“预先固定跨位置链接”的既有设计，并在此基础上改为按内容动态选择前一位置更深层输出，属于对 P2N 的明确引用与扩展。

## 2611.31154 → 2611.20404 · `extends` · 0.88

- 来源：[[Papers/2611.31154|Attention Latent Feedback]]
- 目标：[[Papers/2611.20404|Latent Feedback Is a Compute and Data Amplifier]]
- 理由：2611.31154 的 ALF 明确针对 2611.20404 所代表的潜在反馈路线（前一位置最终状态注入下一 token 输入）进行扩展：改为每个子层通过注意力读取前一位置自身及更深层输出，并在 MoE 模型上验证，属于对潜在反馈 Transformer 的明确后续改进。

## 2611.31513 → 2604.12946 · `extends` · 0.88

- 来源：[[Papers/2611.31513|How to build and train your recurrent-depth model: A fixed-point perspective]]
- 目标：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 理由：Sparrow 论文明确把 Parcae 的输入注入与谱范数约束纳入其理论框架：将加性输入注入证明为 Halpern 迭代，并指出 Parcae 的谱范数约束只覆盖部分矩阵，进而提出联合行范数与谱范数约束的 Sparrow 优化器作为 Muon 的直接替代。这是后作对前作机制的明确沿用与扩展。

## 2611.33468 → 2511.07384 · `extends` · 0.88

- 来源：[[Papers/2611.33468|Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models]]
- 目标：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 理由：GradSplat 的循环语言模型改造与深度课程直接沿用 McLeish et al. 2026（即 2511.07384）的循环改造路线，并在此基础上提出偏好写回，属于明确的后作对前作的沿用与扩展。

## 2611.40037 → 2610.21594 · `alternative_to` · 0.88

- 来源：[[Papers/2611.40037|Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两篇都解决循环 Transformer 解码延迟高的问题，但路线不同：2610.21594 训练轻量前瞻草稿器并做反馈引导调度；2611.40037 提出免训练、利用早期 bonus logits 与块波前流水线的方案，并明确与 LoopSpec 等自推测流水线对比。

## 1807.05353 → 2610.22796 · `predecessor_of` · 0.86

- 来源：[[Papers/1807.05353|Recurrent Stacking of Layers for Compact Neural Machine Translation Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：2610.22796 在相关工作部分明确将 Universal Transformers 等共享深度循环工作列为前驱，并说明本文关注的是细化内部的转移；1807.05353 的 RSNMT 正是跨层共享参数、循环堆叠的早期工作，且其卡片明确引用 Universal Transformer 作为相似方法。虽然 2610.22796 未直接引用 1807.05353，但其对共享深度循环范式的定位与 1807.05353 的核心贡献高度一致，可视为该范式的后续发展。

## 2009.06211 → 2609.35274 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2009.06211|Implicit Graph Neural Networks]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两篇论文都研究循环/隐式 GNN 的不动点均衡问题，但目标相反：IGNN 追求唯一良定均衡以捕获长程依赖，而多吸引子 GNN 明确把多均衡视为资源，以表示集合值等变映射。后者在 related_work 中直接引用 IGNN 作为唯一均衡/适定性路线的代表，并指出压缩条件排除依赖初始化的多解，构成同一研究问题的对立立场。

## 2107.05407 → universal-speech-transformer · `alternative_to` · 0.86

- 来源：[[Papers/2107.05407|PonderNet: Learning to Ponder]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：PonderNet 与 Universal Speech Transformer 都解决“按输入动态分配计算深度/步数”的问题，且都基于 ACT 式停机机制；PonderNet 用几何分布+KL 正则的可微概率模型替代 ACT 的启发式损失，而后者直接沿用 ACT 为每个时间步计算停机概率。两者构成同一问题下的替代方案，且双方证据均明确指向 ACT 机制。

## 2204.08442 → 2605.12466 · `predecessor_of` · 0.86

- 来源：[[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：Attractor Models 明确将经典 DEQ 作为前作并沿用其不动点求解与隐式微分训练机制，同时指出 DEQ 从零初始化隐藏状态、平衡点不在输出嵌入空间等局限，并在此基础上提出输出嵌入空间中的吸引子模型。

## 2204.08442 → 2103.12803 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 目标：[[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]]
- 理由：DEQ-Flow 明确采用非精确梯度（如 1-step 梯度，A=I）近似 IFT 逆 Jacobian 以几乎消除反向传播成本，这与 JFB 省略 Jacobian 逆、仅保留零阶项的核心机制一致。

## 2207.00787 → 2602.07845 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]
- 目标：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 理由：两文都把迭代精炼视为不动点过程，并用隐式微分/一阶 Neumann 近似替代展开反向传播，从而获得常数反向复杂度；这是有辨识度的具体机制共享，而非泛泛的“循环”相似。

## 2310.07096 → polymorphic-universal-transformer · `addresses_same_problem` · 0.86

- 来源：[[Papers/2310.07096|Sparse Universal Transformer]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两篇论文都针对 Universal Transformer 的核心缺陷：共享参数递归导致计算随深度增长且表示同质化/难以扩展。SUT 用 SMoE 与动态停机降低计算并保持参数效率；PUT 用条件稀疏子空间、SiLU 门控与深度稀疏调度缓解秩坍缩并降低计算。研究问题高度一致（在共享参数递归框架内同时解决计算开销与表示退化），且双方卡片均给出明确证据。

## 2310.10845 → 2507.10524 · `predecessor_of` · 0.86

- 来源：[[Papers/2310.10845|CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference]]
- 目标：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 理由：CoTFormer 提出在重复应用共享块时让 token 关注之前所有重复的中间表示，并用路由器按预算分配计算；MoR 明确将 MoD 的路由思想迁移到递归 Transformer，并在相关工作与路由策略讨论中把 token 级自适应深度作为核心，二者构成同一递归/权重共享+token级自适应计算路线的先后关系。MoR 虽未逐字引用 CoTFormer，但其对递归 Transformer 固定深度局限的批评与 CoTFormer 的 Mixture of Repeats 目标高度一致，且 MoR 的 expert-choice/token-choice 路由与 CoTFormer 的 top-k 路由器形成明确的方法演进。

## 2402.13572 → 2605.23872 · `predecessor_of` · 0.86

- 来源：[[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：AlgoFormer 提出带 pre/loop/post 结构的循环 Transformer 并在训练时融入循环；后作明确将 Looped Transformers 作为训练时循环的代表，指出其循环结构与训练参数不可分离、无法用于冻结检查点，并以其 naive loop 作为对比基线，构成明确的前作-后作沿用与对比关系。

## 2410.08292 → 2610.14456 · `predecessor_of` · 0.86

- 来源：[[Papers/2410.08292|Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：2610.14456 在相关工作与问题设定中明确引用并对比了循环 Transformer 训练动力学（含 Gatmiry et al. 2024 一类工作），指出其关注训练动力学本身，而本文关注训练块在超过训练深度后的运行行为，构成明确的后作对前作的沿用与推进。

## 2410.20672 → 2611.16265 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 目标：[[Papers/2611.16265|Rectified Looped Transformer]]
- 理由：两文都研究循环/递归Transformer的层间参数共享与循环深度计算，且都关注循环加深带来的稳定性与性能问题；2410.20672提出递归Transformer及松弛LoRA，2611.16265针对直接反馈导致的隐状态尺度增长与扰动放大提出剩余时间插值反馈，问题高度一致。

## 2410.21698 → 2610.14456 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2410.21698|On the Role of Depth and Looping for In-Context Learning with Task Diversity]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都研究循环/权重共享 Transformer 在训练深度之外继续展开（外推）时的行为与可靠性：2410.21698 证明 Looped Transformer 在任务多样化线性回归中具有可证明的鲁棒性并刻画深度作用；2610.14456 则刻画训练后冻结块在更深测试深度展开时的有限成功窗口。二者共享“循环 Transformer 深度外推是否安全/何时有害”这一核心问题，且各自卡片都提供了明确的问题陈述证据。

## 2507.10524 → 2609.39967 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 目标：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 理由：两篇论文都针对递归/循环Transformer中“固定深度导致无法按token或按难度自适应分配计算”的问题：MoR指出多数递归Transformer退化为固定深度、无法实现真正的token级自适应计算；2609.39967则指出HRM/TRM/URM等递归推理器同时改变架构与训练流程、优化不稳定，需在统一流水线中隔离因素并给出稳定配方。二者研究问题高度一致（递归架构的自适应计算与优化），但方法路径不同，故取对称的addresses_same_problem。

## 2507.10524 → 2609.15160 · `extends` · 0.86

- 来源：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 目标：[[Papers/2609.15160|T-LoopFormer: Token-Level Elastic-Depth Looped Transformers for Latent Reasoning With Dynamic Routing]]
- 理由：T-LoopFormer 明确沿用 MoR 的 token-choice 路由与递归级 KV cache 思路，并针对其固定深度/非因果路由问题提出 token 级弹性深度与 gather–scatter 压缩，属于对 MoR 的扩展。

## 2508.16745 → 2605.30757 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2508.16745|Beyond Memorization: Extending Reasoning Depth with Recurrence, Memory and Test-Time Compute Scaling]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两文都研究循环/迭代式测试时计算能否真正扩展多步推理能力，并都指出仅增加循环步数或有效深度存在瓶颈：前者用1dCA基准发现固定深度模型在k≥2崩溃、ACT仅增加约一个有效推理步，后者从理论上论证压缩循环的推理受持久状态大小限制而非循环步数。研究问题高度一致。

## 2509.23314 → 2610.32246 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 目标：[[Papers/2610.32246|Do Halting Heads Really Save Compute in Looped Language Models?]]
- 理由：两文都针对循环深度 Transformer 的测试时计算分配与早停/退出问题：前者提出基于二阶差分的早停准则，后者系统测量停止头预测步数与实际批处理成本之间的差距，研究问题高度一致。

## 2510.25741 → 2507.10524 · `extends` · 0.86

- 来源：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 目标：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 理由：Ouro（2510.25741）在相关工作部分明确引用并定位 Mixture-of-Recursions（2507.10524）为结合递归参数效率与自适应 token 级路由的先进变体，并在其基础上将 LoopLM 扩展到 7.7T token 预训练规模、引入熵正则化门控与 Q-exit 推理策略，构成对 MoR 思路的沿用与扩展。

## 2511.07384 → 2605.26733 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 目标：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 理由：两篇论文都研究深度循环语言模型在测试时增加循环深度以扩展推理计算的问题。源论文提出将预训练非循环模型改造为深度循环模型并利用测试时计算扩展提升数学推理；目标论文则诊断循环语言模型在测试时深度扩展时性能崩溃的问题，并提出稳定化框架。两者共享高度一致的研究问题：如何让循环语言模型在测试时深度扩展中有效提升推理性能。

## 2511.08577 → 2608.09444 · `shares_bottleneck` · 0.86

- 来源：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都围绕循环语言模型的深度自适应推理展开，并共同指出一个核心瓶颈：不同 token 需要不同循环次数，导致标准批处理/统一前向传播失效。TaH 通过选择性潜在迭代与迭代决策器在模型层面处理该问题，CDB 则在系统层面通过连续深度批处理调度解决同一瓶颈，二者构成共享瓶颈关系。

## 2601.10679 → 2609.34585 · `predecessor_of` · 0.86

- 来源：[[Papers/2601.10679|Are Your Reasoning Models Reasoning or Guessing? A Mechanistic Analysis of Hierarchical Reasoning Models]]
- 目标：[[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]
- 理由：2609.34585 明确把 HRM/TRM 的潜递归作为其骨干来源，并称本文是首个把潜递归应用到该规模组合优化的工作，构成对前作机制的沿用与扩展；2601.10679 则对 HRM 的固定点与递归机制做机制分析，为后续递归模型提供理解基础。

## 2602.07845 → 2602.05999 · `extends` · 0.86

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 理由：RD-VLA 将“用权重共享循环块在潜在空间迭代精炼、以固定参数换取可变计算”的思路从 RL 策略迁移到 VLA 动作头，并明确补足了 2602.05999 自述的两项局限：固定循环步数（RD-VLA 引入自适应停止）与未探索 Transformer 架构（RD-VLA 在 Transformer 骨干上实现循环深度）。两篇卡片均给出对应原文证据，构成后作对前作思路的沿用与扩展。

## 2602.08864 → 2604.21999 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]]
- 目标：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 理由：两篇论文都研究循环Transformer中token级自适应计算（ACT/退出深度）的分配机制及其与任务复杂度的对齐问题：2602.08864提出复杂度可控协议检验计算分配是否与真实复杂度对齐，2604.21999在单块UT+ACT上研究记忆token与递归深度如何支持推理并诊断路由器初始化陷阱。二者共享高度一致的研究问题——token级计算分配是否有效、如何诊断其失败模式。

## 2602.11698 → 2604.14442 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2602.11698|SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion]]
- 目标：[[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 理由：两篇论文都聚焦于共享权重循环Transformer中迭代精炼为何有效、需要何种内部结构的问题：SpiralFormer指出早期循环Transformer在同等计算下不如非递归基线，并提出多分辨率递归作为改进；HRM-LM论文则直接追问共享权重循环需要什么样的内部结构，并比较层级双速循环与平坦迭代。两者研究问题高度一致。

## 2602.17993 → 2607.15178 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2602.17993|Turbo Connection: Reasoning as Information Flow from Higher to Lower Layers]]
- 目标：[[Papers/2607.15178|T^2MLR: Transformer with Temporal Middle-Layer Recurrence]]
- 理由：两篇论文都针对标准 Transformer 固定层数导致有效推理深度受限、且循环/潜在推理方法推理开销随循环次数增长的问题，提出跨 token 的深到浅信息回注以在不增加自回归延迟的前提下提升有效深度。

## 2603.01914 → 2510.25741 · `extends` · 0.86

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：AdaPonderLM 明确将 Ouro 列为自适应方法之一，并针对其依赖硬监督/预训练后引入的局限提出端到端自监督 token 级门控，属于对 Ouro 一类循环自适应模型的改进与延伸。

## 2603.02193 → 2610.11570 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2603.02193|Symbol-Equivariant Recurrent Reasoning Models]]
- 目标：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 理由：两篇论文都针对 HRM/TRM 式循环推理模型（RRM）在数独、ARC-AGI 等结构化推理任务上的不足：SE-RRM 指出 RRM 只靠数据增强隐式处理符号对称性、样本效率低；InfiLoop 指出 carry-last 状态传递导致 latent overthinking、深层循环准确率下降。二者共享同一研究问题——如何改进 RRM 的循环机制以提升结构化推理的鲁棒性与可扩展性，且都以 TRM/HRM 为主要对比基线。

## 2603.05234 → 2609.34585 · `extends` · 0.86

- 来源：[[Papers/2603.05234|Recursive Inference Machines for Neural Reasoning]]
- 目标：[[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]
- 理由：RIM 论文明确将 TRM 形式化为 RIM 实例（SimRIM），并指出其缺乏对隐状态更新的系统解释；TRM4CO 则直接以 TRM 为骨干，在潜状态上迭代并扩展测试时计算。两者共享 TRM 递归骨干，RIM 对 TRM 的扩展/统一框架与 TRM4CO 对 TRM 的应用形成明确的前后作关系。

## 2603.21676 → 2607.27656 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2603.21676|Thinking Deeper, Not Longer: Depth-Recurrent Transformers for Compositional Generalization]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究循环Transformer在共享权重下的深度循环稳定性与外推问题：前者提出深度循环Transformer并强调稳定20步以上循环，后者提出SCSE以控制共享转换在输入条件参考点的响应并改善外推深度上的语言建模。研究问题高度一致。

## 2604.09168 → 2607.15456 · `shares_bottleneck` · 0.86

- 来源：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 目标：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 理由：两篇论文都围绕循环/权重共享Transformer展开：ELT关注循环生成模型在任意循环次数下的质量与计算权衡，LLA则明确指出循环权重共享Transformer解码时每个循环步骤都要存储独立K/V缓存，导致缓存随循环次数增长成为推理内存瓶颈。二者共享“循环次数增加带来推理开销/内存压力”这一具体瓶颈，且都试图通过循环轴上的设计来缓解。

## 2604.09870 → 2607.13491 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2604.09870|Relational Preference Encoding in Looped Transformer Internal States]]
- 目标：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 理由：两篇论文都明确以循环 Transformer（looped transformer，共享参数块跨迭代复用）为研究对象和机制基础：2604.09870 在 Ouro 循环 Transformer 的逐迭代隐藏状态上做偏好探针，2607.13491 针对循环 Transformer 的共享参数多次访问推导残差缩放规则。共享的是有辨识度的具体机制（同一物理块跨深度/迭代复用），而非宽泛的“Transformer”相似。

## 2604.11279 → 2006.08656 · `extends` · 0.86

- 来源：[[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 目标：[[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 理由：DEQ-Unmix 将深度平衡模型（DEQ）框架迁移到高光谱解混任务，并明确采用隐式微分实现常数内存反向传播，属于对 MDEQ 所代表的隐式平衡模型范式的后续扩展应用；两篇卡片均提供了关于 DEQ/隐式微分与常数内存机制的具体证据。

## 2604.11791 → 2607.27656 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都聚焦循环Transformer在循环深度上的内部动态与稳定性问题：2604.11791 机制分析循环块是否收敛到不动点及注意力模式是否稳定；2607.27656 则指出共享循环块在输入条件参考点仍可能产生非零更新，导致一致性负担，并据此设计锚点不变性。二者研究问题高度一致，均关心循环块在重复应用下的状态演化与稳定性。

## 2604.11791 → 2612.04683 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两篇论文都研究循环语言模型重复应用共享块时的内部动态与额外循环的收益/行为：前者分析循环块收敛到不动点及推理阶段，后者追问额外计算应继续循环更深还是分支更宽。研究问题高度一致，均聚焦循环深度带来的计算与表示行为。

## 2604.21106 → 2608.15062 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都研究循环/共享块Transformer中参数共享与有效深度的权衡：2604.21106量化每个循环相当于多少唯一参数（φ），2608.15062设计门控循环架构以在isoFLOPs/isoPARAMS下改善这一权衡。二者共享同一核心问题——循环共享块的参数效率与深度解耦。

## 2604.21106 → 2610.41720 · `predecessor_of` · 0.86

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 理由：UpLoop 在相关工作部分明确引用并对比了 2604.21106 的缩放定律工作，指出其在匹配计算深度时更多循环反而更差，而计算匹配收益此前只在稀疏循环 MoE 上报告；UpLoop 正是针对这一空白提出在参数、token 与训练 FLOPs 均匹配条件下训练循环模型。

## 2604.21254 → 2609.01343 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的参数/计算效率问题，且都采用“仅循环中间块”的架构，并都在预算匹配下评估循环是否带来真实架构优势。Hyperloop 关注参数效率（约一半参数达到深度匹配基线），SMELT 关注在每 token FLOPs、总参数、KV cache 匹配下的计算效率。两者共享高度一致的研究问题：循环 Transformer 在匹配预算下是否优于非循环基线。

## 2605.06510 → 2502.17416 · `extends` · 0.86

- 来源：[[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：目标论文（2502.17416）提出循环Transformer以少参数实现深度推理并展示推理归纳偏置；源论文（2605.06510）在表格基础模型上验证深度冗余并构建单层循环模型，其相关工作中明确引用Gong et al., 2025（即2502.17416）作为循环Transformer提升性能的代表工作，属于在循环机制思想上的后续沿用与扩展。

## 2605.09165 → 2608.09444 · `supports` · 0.86

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：2605.09165 论证循环模型在循环边界处具有天然的早退优势（输出分布更早收敛，无需额外训练信号），而 2608.09444 正是利用这一循环边界早退性质构建连续深度批处理系统，并在 Ouro/Huginn 上实现加速。前者为后者的核心前提提供了实证支持。

## 2605.09226 → 2009.06211 · `extends` · 0.86

- 来源：[[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 目标：[[Papers/2009.06211|Implicit Graph Neural Networks]]
- 理由：目标论文明确将 IGNN 作为隐式图模型的基础工作引用，并在其不动点算子框架上引入量子信号注入路径，属于对 IGNN 的扩展。

## 2605.12466 → 2608.23725 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 目标：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 理由：两篇论文都聚焦于隐式微分/不动点模型（DEQ类）中伴随系统与Jacobian近奇异导致的梯度不稳定问题，并都试图在保留有效平衡敏感度的同时控制逆响应。Attractor Models 通过输出嵌入空间的不动点求解与隐式微分训练来稳定细化；Response Renormalization 则直接针对DEQ伴随系统中近奇异Jacobian的放大问题提出选择性重整化。两者研究问题高度一致。

## 2605.12578 → 2609.13640 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 目标：[[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]
- 理由：两文都采用“单一共享 Transformer 块循环应用并带状态记忆/残差更新”的具体机制：BRT 将同一块带记忆状态循环用于信道估计，FlowTSFM 用单个权重绑定块按 ODE 式残差更新循环展开编码器深度。

## 2605.12578 → 2609.36108 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 目标：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 理由：两篇论文都采用“单个共享 Transformer 块带状态记忆循环应用”的具体机制：BRT 将同一块带记忆状态反复应用以迭代精化估计，LoopICL 将单个共享 axial 块循环展开并保留状态。

## 2605.18464 → 2608.08113 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都采用“冻结骨干 + 轻量可训练模块 + 跨步共享的迭代潜在细化”这一具体机制：PERL 在冻结 CLIP 上共享 thought projector 迭代更新池化表示，ReLIT 在冻结 TinyLlama 上共享递归块迭代细化潜在思考状态。共享模块跨推理步复用、容量随计算步数而非参数增长，是有辨识度的共同机制，而非宽泛的“潜在推理”相似。

## 2605.19705 → 2106.14342 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 目标：[[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]]
- 理由：两篇论文都针对 DEQ 训练不稳定与不动点求解收敛慢这一同一核心问题，分别以 Jacobian 正则化和惯性重启加速来缓解，问题高度一致。

## 2605.19943 → 2610.09876 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 目标：[[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 理由：两篇论文都基于 Tiny Recursive Model (TRM) 的权重共享递归精炼机制：PTRM 在 TRM 的深度递归隐状态上注入噪声并并行采样轨迹，PaTh 则把 TRM 式递归推理器嵌入每个去噪步、沿用其深度监督步与隐状态更新结构。二者共享有辨识度的 TRM 递归精炼机制。

## 2605.20670 → 2607.27656 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究循环 Transformer 在共享块反复迭代下的有效深度与状态轨迹管理问题：LT2 关注循环带来的计算瓶颈与循环协同，SCSE 关注共享块在训练及外推深度上对隐藏状态轨迹的一致性控制，研究问题高度一致。

## 2605.21488 → 2606.22462 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 目标：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 理由：两篇论文都研究循环/迭代式模型在测试时通过调整迭代步数实现自适应计算的问题：EqR 沿深度与广度扩展测试时计算，AdaR 通过归一化步信息在不改参数下调整测试时迭代预算。研究问题高度一致，且双方证据均明确指向测试时计算扩展与迭代预算自适应。

## 2605.21488 → 2608.26556 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都聚焦于循环/迭代式潜在推理模型在测试时扩展计算时的行为机制：EqR 研究迭代推理的吸引子动力学如何使深度与广度扩展可靠提升准确率，2608.26556 研究循环 Transformer 的推理动力学相如何决定测试时计算成本。二者共享同一核心问题——迭代潜在推理的测试时计算扩展由何种潜在动力学决定——而非仅同属一个主题。

## 2605.23872 → 2610.41720 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 目标：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 理由：两文都聚焦循环Transformer的中间块循环：前者研究冻结检查点推理时循环中间块，后者研究训练时对共享中间块循环并匹配计算预算，问题高度一致。

## 2605.26106 → 2610.42030 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 目标：[[Papers/2610.42030|There Is No Free Loop: When Does Looping a Trained Model Pay for Its Inference Compute?]]
- 理由：两篇论文都追问循环深度在固定计算预算下是否真正划算：LoopMDM 主张选择性循环在匹配训练 FLOPs 下优于非循环基线，而 2610.42030 系统检验事后加循环能否在等参数与等 FLOPs 两项基线下存活，二者研究问题高度一致。

## 2605.26797 → 2611.31154 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2605.26797|Latent Recurrent Transformer: Architecture Exploration, Training Strategies, and Scaling Behavior]]
- 目标：[[Papers/2611.31154|Attention Latent Feedback]]
- 理由：两文都提出跨token的潜在循环反馈：把前一位置的高层隐状态注入当前token的注意力/残差路径，并采用两遍并行训练、单遍解码。机制高度一致且具体（KV/注意力注入+并行训练），构成有辨识度的共享机制。

## 2605.30215 → 2606.03287 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 目标：[[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 理由：两篇论文都针对前馈式三维重建 Transformer 依赖深层独立参数解码器、缺乏显式迭代精化的问题，提出用共享/可重复的轻量 Transformer 层在隐式 token 空间中进行迭代精化，以更少参数达到相当或更优的重建质量。研究问题高度一致：用显式迭代替代深层堆叠参数。

## 2605.30215 → 2502.05171 · `extends` · 0.86

- 来源：[[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 目标：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 理由：DéjàView 将 Huginn 所代表的循环深度/隐空间迭代思想迁移到多视图三维重建，并明确以共享循环块替代深层独立参数；其 related work 直接对比 Universal Transformers 等循环架构，且方法上沿用随机采样循环次数、共享块迭代等 Huginn 式设计，属于对循环深度范式的扩展应用。

## 2605.30215 → 2606.01495 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 目标：[[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 理由：两篇论文都采用共享权重的循环 Transformer 块作为核心机制：DéjàView 将单个共享循环块应用 K 次并引入时间条件门控，CART 同样以共享权重核心块循环 R 次并引入 LTI 门控。二者共享“共享权重循环块 + 门控/条件化更新”这一有辨识度的具体机制，而非仅宽泛地都属于循环 Transformer。

## 2605.30757 → 2606.31779 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 目标：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 理由：两篇论文都聚焦于同一核心问题：循环/潜在推理器与显式链式思维（CoT）在测试时计算上的表达能力与效率差异。2605.30757 从理论上证明压缩循环状态受持久记忆预算限制，而 CoT 通过增长暂存空间实现更强表达；2606.31779 则从实践上指出潜在推理在超过 1B 参数时性能不如显式 CoT，并试图通过并行监督弥合这一差距。两者共享“潜在/循环推理 vs. 显式 CoT”的对比框架，且都关注循环状态/潜在表示作为关键资源。

## 2606.01495 → 2608.11233 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都研究深度循环/权重共享 Transformer 的可行性问题：CART 关注如何让权重共享有效工作并验证参数效率，2608.11233 关注能否将预训练稠密模型改造为循环深度系统并安装稳定迭代机制。二者共享同一核心研究问题——深度循环架构能否在语言模型中有效工作。

## 2606.01495 → 2610.26030 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 目标：[[Papers/2610.26030|Truncate or Not? A Scaling Study of Looped Transformers with Truncated Backpropagation]]
- 理由：两文都采用 prelude–共享循环核心–coda 的深度循环 Transformer 架构，并共享权重跨循环迭代；这是具体且有辨识度的架构机制。

## 2606.04438 → 2609.35751 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 目标：[[Papers/2609.35751|How to Loop MoE: Flatten the Experts, Untie the Attention]]
- 理由：两篇论文都在固定专家参数与每 token 专家计算预算下研究循环 MoE 的架构设计：LoopMoE 关注循环 MoE 与 Vanilla MoE 的严格匹配比较及容量平衡，Foil 关注专家在循环块中的分布与注意力归属；Foil 明确将 Loop-MoE 列为前作并指出其未研究专家分布问题。

## 2606.06245 → 2609.21108 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 目标：[[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]]
- 理由：两文都在策略内部用权重共享的残差算子对潜在/动作提案做 K 步迭代细化，再交给下游解码或采样；机制具体且可辨识（共享 F_theta 的残差更新、多步展开、终态用于动作输出），而非泛泛的“迭代”相似。

## 2606.18206 → 2612.12889 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2612.12889|Depth Is Not Enough: Compositional Generalization in Looped Transformers]]
- 理由：两文都研究循环Transformer在推理任务上的泛化/外推能力，且都指出循环次数增加带来的有效深度与信号传播问题；2612.12889明确引用2606.18206的Fixed-Point Reasoners作为相关循环模型工作。

## 2606.18524 → 2610.14456 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都研究循环（权重共享）Transformer 在训练后改变循环次数时的行为：前者关注循环次数增大时的残差缩放与超参数迁移，后者关注固定深度训练后向更深测试深度外推的窗口与失效条件，研究问题高度一致。

## 2606.26488 → 2609.26487 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 目标：[[Papers/2609.26487|When Recursive Models Finish Computing]]
- 理由：两篇论文都研究递归推理模型（TRM）在名义推理预算下输出错误时，如何区分“计算失败”与“计算尚未完成”，并都通过延长递归步数来检验这一现象。2606.26488 指出压缩会破坏全局推理，2609.26487 则直接证明名义 16 步下的许多“失败”其实是未完成计算，二者研究问题高度一致。

## 2606.29983 → 2607.10110 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 目标：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 理由：两篇论文都研究循环语言模型的自适应计算/停止问题：源论文研究循环Transformer的训练时停止调度如何影响长度外推稳定性，目标论文研究循环Mamba的自适应退出及缓存孔问题。两者共享“循环深度模型在推理时如何选择计算深度”这一核心问题，且目标论文明确引用并对比了源论文所讨论的Ouro退出门方法。

## 2607.00341 → 2611.28808 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇论文都研究循环 Transformer 在多跳推理中如何组合存储事实，并都指出仅看最终输出不足以解释循环深度上的检索与组合过程；DiscoLoop 关注循环中桥接实体表示错位，2611.28808 则直接测量存储事实在各循环深度何时可读以及中间实体表示的因果作用，研究问题高度一致。

## 2607.00774 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.86

- 来源：[[Papers/2607.00774|Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都研究视觉 Transformer 中的递归/权重共享与 token 级动态深度分配，并都把现有 MoR 式硬深度选择视为未能充分利用递归中间表示的问题；SoftMoR 用软混合聚合所有递归步输出，Edge-RecViT 用边缘感知排序器分配 token 深度，二者针对同一递归 ViT 设计问题提出不同解法。

## 2607.12945 → 2609.01117 · `transfers_idea_from` · 0.86

- 来源：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：RecRec 明确将 TRM 的双状态递归推理（scratchpad/answer 交替更新、共享权重块、深度监督）迁移到序列推荐，并把 TRM 的 answer 状态对应为潜在兴趣 M、scratchpad 对应为中间推理状态 S；LRT 同样以 TRM 的递归精炼器作为其循环精炼器核心，并明确引用 TRM 作为其计算引擎来源。两篇论文都从 TRM 迁移了同一套双状态递归推理机制，因此构成共享同一来源思想的迁移关系。

## 2607.16051 → 2610.19975 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2607.16051|Loop the Loopies!]]
- 目标：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 理由：两篇论文都聚焦循环MoE在固定计算预算下能否优于标准Transformer/非循环基线这一核心问题，并都采用预算匹配的对照设置；Loopie研究层循环与计算匹配缩放，LatentLoop在匹配参数、KV缓存与FLOPs下改进循环MoE。

## 2607.18618 → 2608.18171 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两文都使用循环语言模型（共享Transformer栈重复应用、循环深度作为可控变量）这一具体机制，且都基于Ouro系列循环模型并禁用/利用自适应早退。机制辨识度足够，非宽泛相似。

## 2607.20519 → 2608.09444 · `shares_bottleneck` · 0.86

- 来源：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都围绕循环语言模型的自适应深度推理，且都指出学习到的暂停门/退出机制是核心瓶颈：前者诊断暂停门将轨迹形成与退出选择耦合导致性能不佳，后者指出动态早退导致批次内循环次数不一致、标准批处理失效。二者共享“自适应退出/暂停门难以高效且有效使用”的瓶颈。

## 2607.27656 → 2502.17416 · `extends` · 0.86

- 来源：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：SCSE 论文明确以循环 Transformer 为对象，针对其共享块在训练与外推深度上的轨迹一致性问题提出源中心状态演化方法，属于对 2502.17416 所建立循环 Transformer 范式的直接扩展；2502.17416 提供了循环 Transformer 的定义与推理归纳偏置证据，2607.27656 提供了针对该架构的改进证据。

## 2608.06727 → 2611.29462 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2608.06727|bioMoR: Biology-Guided Mixture-of-Recursions for Effective Genomic Learning]]
- 目标：[[Papers/2611.29462|MoR4Rec: Mixture-of-Recursion for Sequential Recommendation]]
- 理由：两篇论文都采用 Mixture-of-Recursions 的核心机制：共享 Transformer 块并在 token/物品级用路由器分配递归深度；bioMoR 明确以 MoR 为骨干并加入生物感知路由，MoR4Rec 明确将 MoR 范式引入序列推荐。

## 2608.09444 → 2603.19714 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 理由：两篇论文都聚焦循环语言模型（Looped LMs）的推理效率问题：2603.19714 通过强化预训练改善潜在迭代推理与早退策略，2608.09444 则针对不同 token 循环次数不同导致标准批处理失效的问题提出连续深度批处理。二者共同研究循环 LM 的自适应深度推理与早退机制，问题高度一致。

## 2608.09444 → 2610.00673 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 理由：两篇论文都围绕循环语言模型（looped LM）的实用化展开：前者解决循环次数可变导致的标准批处理失效与推理调度问题，后者解决循环模型训练成本高、收益难以归因的问题；二者共同指向“循环语言模型如何高效训练与部署”这一核心问题，且都明确以 Ouro/Huginn 等循环架构为对象。

## 2608.15062 → 2610.26030 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 目标：[[Papers/2610.26030|Truncate or Not? A Scaling Study of Looped Transformers with Truncated Backpropagation]]
- 理由：两文都研究循环Transformer在固定算力/参数预算下如何分配深度与参数，并比较循环深度与标准深度的扩展行为；GRT明确讨论isoFLOPs/isoPARAMS下循环模型的扩展律，后者则联合建模前向与反向循环数的缩放律。

## 2608.15062 → 2610.41720 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 目标：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 理由：两篇论文都针对循环 Transformer 在固定参数下增加有效深度但带来额外计算/内存开销的问题，并都在 isoFLOPs 或计算匹配约束下评估循环架构相对稠密基线的收益；GRT 明确讨论 isoFLOPs 与 isoPARAMS 两种机制，UpLoop 则追问参数、token 与训练 FLOPs 均匹配时循环是否仍优于稠密模型。

## 2608.16085 → 2611.28808 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两文都研究循环深度Transformer中隐藏状态在推理过程中何时变得可读/可访问，并指出仅看最终输出不足以刻画内部信息何时可用；2608.16085研究训练时间上的行为获取与探针可访问性，2611.28808研究推理循环深度上的事实可读性与中间表示因果作用，问题高度一致。

## 2608.23725 → 2609.16485 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 目标：[[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]]
- 理由：两篇论文都聚焦深度平衡模型（DEQ）隐式微分/训练中的数值病态问题：前者处理近奇异残差 Jacobian 导致的伴随放大，后者处理 DEQ 训练中参数到输出方向不足与隐式求解成本，并都涉及 Tikhonov 正则化与隐式 Jacobian 求解。

## 2609.01449 → 2611.08977 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.01449|Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning]]
- 目标：[[Papers/2611.08977|Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model]]
- 理由：两篇论文都针对循环/递归推理模型在潜在状态上迭代时缺乏显式进展度量、难以判断何时停止与如何改进的问题，并都在 Sudoku-Extreme 上以迭代求解器形式验证。

## 2609.01449 → 2610.18547 · `shares_bottleneck` · 0.86

- 来源：[[Papers/2609.01449|Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning]]
- 目标：[[Papers/2610.18547|Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners]]
- 理由：2610.18547 指出递归推理器（含 TRM 式循环）在深度缩放时可能收敛到错误吸引子，而 2609.01449 的持久隐藏状态迭代求解器同样依赖固定更新映射的收敛；两者共享“迭代同一更新映射可能陷入错误吸引子”的瓶颈，且 2610.18547 明确以 TRM 为基线讨论该问题。

## 2609.01924 → 2610.23036 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.01924|Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇论文都围绕 Ouro 与 Huginn 两种循环 Transformer 架构的差异展开：2609.01924 从可解释性角度追问循环结构如何重塑工作区读写接口，2610.23036 从架构归因角度拆解 prelude–loop–coda 包络与输入注入的贡献。二者共享同一核心问题——Ouro 与 Huginn 的循环设计差异带来什么后果，且都明确以这两个模型为比较对象。

## 2609.02982 → 2009.06211 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]
- 目标：[[Papers/2009.06211|Implicit Graph Neural Networks]]
- 理由：两篇论文都把目标解/表示定义为不动点方程的解，并用不动点迭代求解；IGNN 用隐式图均衡方程，equation recast 用规范逆算子的不动点迭代，机制具体且可辨识。

## 2609.09691 → 2610.22796 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.09691|Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 中共享块在连续轮次之间缺少专门状态、只能靠隐状态携带跨轮信息的问题，并分别用循环骨干与因果潜工作区来改进共享深度细化。

## 2609.13640 → 2609.15498 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]
- 目标：[[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 理由：两文都直接研究“循环（权重共享）Transformer 与堆叠独立层 Transformer 的受控比较”：FlowTSFM 用单个共享块替代 K 个独立层并比较精度/效率，BVIT 固定其他变量只改变参数共享并比较表示与动力学。研究问题高度一致，且双方都有明确证据。

## 2609.15498 → 2608.04879 · `extends` · 0.86

- 来源：[[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：2609.15498 在单块循环 Transformer 的受控比较框架下，进一步刻画循环与堆叠架构的表示和动力学差异，并明确以权重共享这一单一变量做机制研究，是对 2608.04879 所固定 bViT 受控实证表征的后续扩展。

## 2609.16665 → 2610.23036 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.16665|Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇论文都研究循环 Transformer 的测试时/循环深度扩展问题：源论文分析额外循环更新为何会损害参考答案效用并给出步长收缩干预，目标论文在受控条件下拆解循环语言模型的设计轴并比较 Ouro 与 Huginn 式循环。二者共享同一研究问题——循环深度带来的额外迭代是否以及如何有益——且目标论文明确以 Ouro 为对照架构，源论文的干预实验也直接使用 Ouro 模型。

## 2609.19107 → universal-speech-transformer · `extends` · 0.86

- 来源：[[Papers/2609.19107|How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：2609.19107 明确把 Universal Transformer 系列（含循环 Transformer）作为前作背景，指出其循环数固定或随机、不提供模型增长，并在 prelude–core–coda 框架下加入边界算子与训练中增长循环数，属于对循环 Transformer 思路的明确沿用与扩展。

## 2609.19521 → 2508.16745 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.19521|LSTM-UT and Recurrent-Depth Transformers on Cellular Automata]]
- 目标：[[Papers/2508.16745|Beyond Memorization: Extending Reasoning Depth with Recurrence, Memory and Test-Time Compute Scaling]]
- 理由：两文都在受控元胞自动机任务上检验循环/递归深度模型能否真正执行多步状态传播与回忆，而非仅让历史可用；研究问题高度一致。

## 2609.23033 → 2610.23036 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇论文都聚焦循环语言模型（looped LM）这一对象：WFD 研究其解码延迟瓶颈并提出免训练并行解码，Part I 研究其架构设计轴（包络、输入注入、循环状态）并做受控归因。二者共享同一研究问题域——如何让循环语言模型在保持权重共享优势的同时更有效/更高效地工作，且都明确以 Ouro 与 Huginn 为分析对象。

## 2609.24196 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.24196|LoopCD: Loop-wise Contrastive Decoding for Improving Reasoning in Looped Language Models]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都聚焦循环语言模型（LoopLMs）的循环/迭代行为问题：LoopCD 关注循环不稳定导致的困难 token 与推理错误，Part II 关注循环带来的训练/解码/预填充/RL 成本并研究不动点。二者共享同一研究对象（循环语言模型）且都试图通过理解循环迭代动态来改进其推理表现与效率，研究问题高度一致。

## 2609.26487 → 2604.18839 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.26487|When Recursive Models Finish Computing]]
- 目标：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 理由：两篇都针对循环 Transformer（TRM 类）在固定名义推理预算下输出错误时无法区分“计算失败”与“计算尚未完成”的问题：DRM 通过多步递归去噪训练改善长轨迹学习，本文则延长同一 TRM 递归到 512 步并刻画完成时刻的状态动力学，研究问题高度一致。

## 2609.26487 → 2610.11570 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.26487|When Recursive Models Finish Computing]]
- 目标：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 理由：两篇论文都研究循环推理器在测试时延长迭代后出现的“名义预算下失败/退化”问题：2609.26487 指出固定预算下错误无法区分失败与未完成，延长到 512 步可大幅提升求解率；2610.11570 指出 carry-last 导致 latent overthinking、准确率随深度先升后降，并要让更多迭代持续带来有用计算。研究问题高度一致，且双方都提供了明确的问题陈述证据。

## 2609.28809 → 2610.23302 · `transfers_idea_from` · 0.86

- 来源：[[Papers/2609.28809|Stream Recursion Model (SRM)]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：Spatial-TRM 明确沿用 Tiny Recursive Model（TRM）的潜在精化机制与自适应停机思想，并将其迁移到自然图像空间上下文预测；SRM 则是对 HRM 多流递归架构的改造，二者共享 HRM/TRM 递归精化谱系。Spatial-TRM 的原文明确说明其递归精化机制来自 TRM，而 SRM 与 TRM 同属该递归模型家族，因此可视为 Spatial-TRM 从该谱系转移思想。

## 2609.29768 → 2610.08830 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]
- 目标：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 理由：两篇论文都采用跨层权重复用（循环/共享块）这一具体机制来减少参数并增加有效深度：2609.29768 在流匹配 TTS 中系统比较七种权重复用布局（如 CYCLE、SEQUENCE、部分共享），2610.08830 在多模态大模型中用共享递归块（MoR 块）替换中间层。两者共享“共享 Transformer 块被多次调用”的辨识度机制，而非仅宽泛的循环相似。

## 2609.29812 → 2610.21594 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.29812|FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两篇论文都针对循环 Transformer 推理效率低这一同一问题：FlashLoop 指出每次循环都要完整执行 Transformer 并缓存一套新 KV，导致 FLOPs 与 KV 缓存随循环深度线性增长；LoopAhead 指出生成每个 token 仍需完成全部循环并反复访问权重，导致解码延迟高。二者分别从 KV 缓存/计算与解码延迟两个侧面处理同一循环推理开销问题。

## 2609.30277 → 2204.08442 · `extends` · 0.86

- 来源：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 目标：[[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 理由：SheafDEQ 明确沿用 SubDEQ 的次齐次收缩框架，而 SubDEQ 本身是对 DEQ 光流估计（2204.08442）所代表的 DEQ 范式的扩展；SheafDEQ 将 DEQ 从光流推广到图上的自适应 sheaf 均衡，属于对 DEQ 隐式均衡框架的后续扩展。

## 2609.31360 → 2507.07996 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.31360|Programs-of-Layers in LLMs through the Lens of Cortical Areas]]
- 目标：[[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 理由：两篇论文都研究冻结预训练LLM在测试时通过跳过或重复连续层块来按输入动态调整深度，以提升准确率与效率；2609.31360明确复现并审计PoLar的MCTS层程序搜索，与2507.07996的CoLa问题高度一致。

## 2609.33540 → 2610.11570 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.33540|Reasoning on the Simplex: Geometric Fixed-Point Models]]
- 目标：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 理由：两篇论文都针对循环推理器在测试时增加迭代时状态更新不可靠的问题：GFPR 指出自由潜空间中的小残差不保证固定点，InfiLoop 指出 carry-last 会让噪声更新覆盖已解状态（latent overthinking）。二者都把“如何让更多迭代持续产生有用计算而不破坏状态”作为核心研究问题，且都在 Sudoku-Extreme 等任务上以 7M 规模与 FPRM/TRM 对比。

## 2609.34585 → 2610.15106 · `transfers_idea_from` · 0.86

- 来源：[[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：TRM4CO 明确将潜递归（Tiny Recursive Model）从谜题类推理任务迁移到组合优化，并自称是首个在该规模上应用潜递归的工作；RELAGRAM 则明确以 TRM 为背景，研究潜递归能否迁移到图组合优化的神经路由。两者共享同一具体机制（TRM 式潜状态递归 + 深度监督），且 RELAGRAM 的动机正是检验该迁移是否成立，构成清晰的思想迁移关系。

## 2609.35274 → 1908.06315 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 目标：[[Papers/1908.06315|Implicit Deep Learning]]
- 理由：两篇论文都研究隐式/循环模型的不动点良定性与多解问题：1908.06315 建立良定性条件（唯一解）并指出方程可能无解或不唯一；2609.35274 则把多平衡点视为资源，研究集合值等变映射与唯一平衡点的阻碍。二者共享同一核心问题——不动点方程的解集结构及其对模型表达能力的影响。

## 2609.35274 → 2006.08591 · `contradicts` · 0.86

- 来源：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 目标：[[Papers/2006.08591|Monotone operator equilibrium networks]]
- 理由：monDEQ 主张隐深度网络应保证唯一平衡点并用单调算子分裂稳定求解；多吸引子 GNN 论文则明确把多平衡点视为资源，并证明全局压缩（唯一平衡点的充分条件）在加权三角形族上无法几乎必然收敛到有效解，直接与 monDEQ 所依赖的唯一性/收缩路线对立。

## 2609.36108 → 2610.20951 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 目标：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 理由：两篇论文都把循环 Transformer 的推理深度与参数量解耦，并采用学习式早退/停机门按输入分配循环次数；LoopICL 用冻结主干的 MLP 早退门，LEV 用逐深度逻辑回归停止器预测与最深答案一致，机制高度可辨识。

## 2609.36636 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.36636|What Makes Recurrence Effective in Looped Language Models?]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环语言模型在训练视界之外的测试时循环扩展：源文追问额外循环是否仍提供有用计算及哪些架构因素决定其有效性，目标文追问不动点能否解释并削减随循环深度增长的成本、以及如何塑造不动点使捷径成立。二者共享同一核心问题——循环深度超出训练视界后的行为与可利用性。

## 2609.37379 → 2610.40325 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.37379|Looped Transformers as Optimizers]]
- 目标：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 理由：两文都研究循环 Transformer 的循环转移/循环设计如何在参数高效下有效扩展深度，并都指出循环收益与设计选择缺乏统一理解；2609.37379 提出统一优化框架比较多种循环转移，2610.40325 系统比较七种循环设计并分析收益随预算饱和/反转。研究问题高度一致。

## 2609.39892 → 2610.25998 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]
- 目标：[[Papers/2610.25998|Internalizing Chain-of-thought into Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 中共享参数在多次循环迭代间如何执行不同计算：前者从机制上检验状态能否因果选择冻结层的下一步计算，后者从理论上构造把多步 CoT 折叠进同一共享块多次迭代的循环 Transformer。

## 2609.40305 → 2610.17877 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2609.40305|Looped Diffusion Transformer]]
- 目标：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 理由：两篇论文都研究扩散 Transformer 中共享循环块在训练深度之外是否仍能带来收益，以及如何稳定循环；Looped-DiT 诊断朴素循环不稳定并设计深监督与自调制注意力，LoopREG 则指出朴素循环超出训练深度会退化，并把循环块放在表示监督位置。研究问题高度一致。

## 2610.00368 → 2611.36219 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 目标：[[Papers/2611.36219|Looped-WAM: Efficient Robotic Manipulation via Looped World Action Modeling]]
- 理由：两文都在权重共享的循环/递归转移单元上引入学习到的退出/继续门，按输入或候选动态决定内部迭代深度，属于同一具体机制（自适应循环深度+学习门控），但应用场景不同。

## 2610.00673 → 2610.20951 · `supports` · 0.86

- 来源：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 目标：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 理由：2610.20951 明确以 Ouro 等原生循环语言模型为骨干，并依赖其循环步提升精度；2610.00673 提供更便宜的两阶段从零训练配方与稠密到循环的转换配方，直接降低此类循环骨干的训练成本，构成对 LEV 所用骨干训练方法的支持。

## 2610.01153 → 2601.21582 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]
- 目标：[[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]]
- 理由：两篇论文都针对深度循环/MoE 模型在 FLOPs 匹配条件下扩展循环深度收益递减、深层循环不稳定的问题，并都提出稳定深层循环的机制；研究问题高度一致。

## 2610.01153 → 2603.04971 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]
- 目标：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 理由：两文都针对循环/跨层复用 MoE 在深层循环下的可扩展性与稳定性问题：MOUE 通过跨层复用专家池扩展容量，LOOM 则解决循环 MoE 深层循环的方差增长与专家选择坍缩，研究问题高度一致。

## 2610.01926 → 2610.40325 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.01926|LAST: Looped Audio Spectrogram Transformer]]
- 目标：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 理由：两文都研究循环复用 Transformer 块以在不增加参数的情况下获得额外有效深度，并追问循环收益在何种条件下成立；LAST 在音频分类中比较类 token 循环与全 token 循环，后者系统比较全栈/中段循环及循环收益的饱和与反转，问题高度一致。

## 2610.02383 → 2610.25998 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.02383|The Surprising Effectiveness of Shared Memory in Looped Transformers]]
- 目标：[[Papers/2610.25998|Internalizing Chain-of-thought into Looped Transformers]]
- 理由：两篇论文都针对循环 Transformer 中每次递归各自维护全上下文 KV 缓存、导致上下文内存随递归深度线性增长的问题，并都提出跨递归共享/复用 KV 缓存的方案；研究问题高度一致。

## 2610.02383 → 2610.40325 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.02383|The Surprising Effectiveness of Shared Memory in Looped Transformers]]
- 目标：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 理由：两篇论文都研究循环 Transformer 在固定参数下复用权重时的收益与代价：前者系统研究共享记忆作为训练期归纳偏置对质量与内存的影响，后者系统比较不同循环设计在参数、训练算力与推理效率约束下的收益。二者共享“循环复用是否以及何时带来质量收益”的核心问题，且都涉及全栈循环与并行循环设计。

## 2610.05109 → 2610.30824 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 目标：[[Papers/2610.30824|Loop to Look Better: Learning Adaptive Depth for Question-Guided Perception in Vision-Language Models]]
- 理由：两篇论文都采用共享权重的循环 Transformer 块，并引入输入/任务条件化的调制（LoopMoEVR 的退化条件低秩循环嵌入与 IterAda3DN；LoopLook 的任务条件化调制），且都使用自适应深度/退出机制。

## 2610.05109 → 2612.09152 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 目标：[[Papers/2612.09152|LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation]]
- 理由：两文都采用参数共享的循环 Transformer 块，并依据输入/内容自适应决定循环次数：LoopMoEVR 用深度预测器在 {3,4,5} 中选择迭代次数，LoopHR 用细节感知循环分配按窗口内容决定 L_min/L_max。共享的是“循环共享块 + 内容自适应深度”这一具体机制，而非泛泛的循环架构。

## 2610.05265 → 2610.23036 · `applies_to` · 0.86

- 来源：[[Papers/2610.05265|Loopy: Low-Bit Quantization Framework for Looped Language Models]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：LOOPY 的量化方法在 Ouro 与 Huginn 等循环语言模型上验证；目标论文正是对 Ouro 与 Huginn 两种循环架构做受控拆解，并明确把二者作为比较对象。LOOPY 的评估对象覆盖目标论文所研究的架构族，属于方法应用于该架构族的关系。

## 2610.06949 → 2611.40542 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 目标：[[Papers/2611.40542|Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video]]
- 理由：两篇都在循环潜变量精炼中采用基于当前状态的自适应停机机制，按输入难度决定迭代次数，属于有辨识度的具体机制共享。

## 2610.08830 → universal-speech-transformer · `extends` · 0.86

- 来源：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：MoR-MLLM 在相关工作部分明确把 Universal Transformer 列为递归模型，并指出其固定递归深度导致计算低效、对语义复杂 token 表达不足，随后以逐 token 专家选择路由的自适应递归深度作为改进，构成对 Universal Transformer 固定深度递归的明确沿用与扩展。

## 2610.09876 → 2610.33288 · `transfers_idea_from` · 0.86

- 来源：[[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 目标：[[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 理由：PaTh 明确沿用 TRM 的递归精炼结构（深度监督步、隐状态更新、halting head），而 TRP 明确以 TRM 为直接前作并沿用其截断梯度方案；两篇共享同一 TRM 式递归精炼机制，但 PaTh 将其迁移到扩散去噪，TRP 将其迁移到机器人策略。

## 2610.10381 → 2610.21594 · `shares_bottleneck` · 0.86

- 来源：[[Papers/2610.10381|ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两篇论文都针对循环 Transformer 解码阶段的核心瓶颈：每个 token 需完成全部循环并反复访问权重/产生独立 KV，导致延迟与内存开销。ResidualQuant 从 KV 缓存随循环深度增长切入，LoopAhead 从每 token 全深度串行计算切入，二者共享同一底层瓶颈（循环深度带来的解码成本），但分别从存储与调度两侧解决，不构成同一问题或机制复用。

## 2610.10623 → 2612.12385 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.10623|Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models]]
- 目标：[[Papers/2612.12385|LoopDistill: Student-Aware Knowledge Distillation for Looped Language Models]]
- 理由：两篇论文都针对循环语言模型（LoopLM）后训练/蒸馏中中间循环缺乏直接监督、不同循环深度读出行为不一致的问题，并提出跨循环的监督方案；研究问题高度一致。

## 2610.14594 → 2610.30824 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 目标：[[Papers/2610.30824|Loop to Look Better: Learning Adaptive Depth for Question-Guided Perception in Vision-Language Models]]
- 理由：两文都在预训练/固定骨干上采用共享权重循环块，并以学习到的门控/置信度决定是否提前退出，属于同一具体机制（权重共享循环+自适应退出），但应用领域不同。

## 2610.14594 → universal-speech-transformer · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都采用“循环深度作为可控计算轴 + 按置信度/停机概率自适应决定迭代步数”的具体机制：SpikCTU 的置信度早退与 Universal Speech Transformer 的 ACT 停机共享同一辨识度高的机制核心（逐步累积停机概率、达到阈值即停止），且双方证据均明确指向该机制。

## 2610.14998 → 2610.41819 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 目标：[[Papers/2610.41819|ElTab: Elastically Looped Tabular Transformers]]
- 理由：两篇论文都研究表格基础模型中循环 Transformer 的深度与参数解耦问题：Tab-Loop 追问 ICL 阶段是否需要每层独立参数，ElTab 则解决循环模型无法按推理计算预算弹性停止的问题。二者共享“表格 ICL 中循环深度作为可调资源”的核心研究问题，且均以 TabICLv2/TabPFN 为基线。

## 2610.14998 → 2610.23036 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇论文都采用权重共享的循环 Transformer 块，并在每次循环应用前把输入表示重新注入潜状态；Tab-Loop 的“无参数输入再注入”与 2610.23036 的“持续输入注入”是同一具体机制，且两文都把它作为循环深度可行的关键组件。

## 2610.14998 → towards-looped-models-done-right-part-ii · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都采用“共享循环块 + 无参数输入再注入”这一具体机制：Tab-Loop 在每次块应用前把缓存的编码输入 X0 加回当前状态；Part II 则把持续输入注入（prelude 条件写入）作为循环语言模型的核心设计轴，并明确其增益。二者共享可辨识的机制组合，而非仅泛泛的“循环”。

## 2610.17877 → 2611.22757 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 目标：[[Papers/2611.22757|LoopPrune: Recurrent Pruning for Looped Diffusion Transformers]]
- 理由：两篇论文都针对循环扩散 Transformer 在训练深度之外复用共享块时性能退化的问题：LoopREG 研究如何让循环块在训练视界之外仍有用，LoopPrune 研究循环扩散 Transformer 的剪枝与循环位置恢复，二者共享“循环深度外推/循环贡献”这一核心问题。

## 2610.18649 → 2610.23302 · `transfers_idea_from` · 0.86

- 来源：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：2610.18649 明确将微小递归模型（TRM）的深监督、截断递归、自适应停机与离散演绎格等训练/推理机制移植到消息传递网络；2610.23302 则明确沿用 TRM 的潜在精化机制与学习式停机（并引用 ACT），把同一套递归精化思想迁移到自然图像空间上下文预测。两文共享可辨识的 TRM 递归精化+深监督+学习停机机制，且双方均给出对 TRM 的明确沿用证据，构成跨任务的思想迁移关系。

## 2610.19768 → 2311.12424 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 目标：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 理由：两篇都研究循环 Transformer 在迭代超过训练深度时的行为：前者区分计算、保持与复用并分析过度思考，后者研究循环 Transformer 的固定点迭代与训练方法，问题高度一致。

## 2610.19975 → 2612.13385 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 目标：[[Papers/2612.13385|Scaling Looped Language Models: Regularization and Efficiency in Depth]]
- 理由：两篇论文都研究循环 MoE 在匹配参数/算力预算下如何改进循环结构：LatentLoop 在 SMELT 的预算匹配框架下重新分配两次访问的算力，MiMiMo 则在约 700B MoE 上比较不同循环方式与共享内容，并明确把从零训练的循环 MoE 工作列为相关背景。二者共享“循环 MoE 的预算匹配与循环设计”这一核心问题，但规模与任务不同，故置信度略低于 0.9。

## 2610.22796 → 2611.37142 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 目标：[[Papers/2611.37142|Towards One-Loop Inference for Looped Language Models]]
- 理由：两篇论文都针对循环 Transformer 在共享块多轮细化中“轮次间状态传递/信息流”这一核心问题：前者指出连续轮次缺少专门状态来交换因果前缀摘要，后者追问第一轮状态是否足以预测后续轮次状态以减少串行循环。研究问题高度一致，均聚焦循环深度细化中的跨轮状态信息。

## 2610.23036 → 2610.41720 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 目标：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 理由：两文都针对循环语言模型在参数/计算预算约束下如何有效训练与部署共享循环块这一核心问题：前者系统拆解循环拓扑、输入注入与循环状态设计，后者追问能否在参数、token 与训练 FLOPs 均匹配稠密基线的条件下训练出更优循环模型。

## 2610.23353 → 2610.26747 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 目标：[[Papers/2610.26747|recAMPLIFY: Large-Scale Pretraining of Recursive Protein Language Models]]
- 理由：两文都采用权重共享的递归精化核心：RTSM 将同一注意力精化模块在多个 cycle 中重复应用，recAMPLIFY 将权重共享的递归 Transformer 核心重复应用；这是有辨识度的具体机制，而非宽泛的“循环”相似。

## 2610.24998 → 2101.00234 · `compares_with` · 0.86

- 来源：[[Papers/2610.24998|Block Recursive Transformers for Structured Parameter Sharing]]
- 目标：[[Papers/2101.00234|Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers]]
- 理由：BRT 论文在相关工作与引言中明确把 Subformer 列为“研究共享哪些参数/如何放松共享约束”的一类方法，并指出其关注点不同于本文的复用拓扑；双方卡片均给出对应原文，构成明确的对比关系。

## 2610.27559 → 2610.34563 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.27559|Exploring Recurrent-Depth Language Models for Multitask Clinical Text Processing]]
- 目标：[[Papers/2610.34563|Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks]]
- 理由：两篇论文都采用“循环深度/权重共享 Transformer 块”这一具体机制：前者评估 Ouro 等循环深度语言模型在临床 NLP 上的表现，后者将 CLIP 编码器的 Transformer 块循环复用。双方证据均明确描述共享块重复执行，属于可辨识的具体机制共享，而非宽泛的“Transformer”相似。

## 2610.27559 → 2611.38273 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2610.27559|Exploring Recurrent-Depth Language Models for Multitask Clinical Text Processing]]
- 目标：[[Papers/2611.38273|Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting]]
- 理由：两篇论文都围绕 Ouro-1.4B 这一循环深度 Transformer 展开：前者将其作为临床多任务微调与评估对象，后者直接读取并改写其权重以改善深度缩放。共享的具体机制是 Ouro 的循环深度/共享层栈计算，而非泛泛的 Transformer 相似。

## 2610.28489 → 2610.33360 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.28489|Asymmetric Looped Transformers: Fixed Global Representations for an Iterative Decoder]]
- 目标：[[Papers/2610.33360|LSTM-Style Looped Transformers with Shared KV Caches]]
- 理由：两篇论文都研究循环 Transformer 中权重共享与 KV 缓存组织的问题：AsymLoop 关注如何把上下文构建与迭代精炼分离并复用 Global KV，另一篇关注在循环核心内共享单一 KV 缓存并修复续写惩罚。二者研究问题高度一致，均围绕循环 Transformer 的缓存复用与计算组织。

## 2610.32246 → 2611.12293 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.32246|Do Halting Heads Really Save Compute in Looped Language Models?]]
- 目标：[[Papers/2611.12293|Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models]]
- 理由：两篇论文都研究循环深度语言模型在测试时如何分配/停止计算：前者系统测量停止头在循环语言模型中的实际节省与批处理成本，后者质疑单深度停止视角并提出跨深度预算分配。二者共享“循环深度下如何决定计算量”的核心问题，但前者聚焦停止头收益测量，后者聚焦非嵌套深度候选的组合分配，故为同一问题的不同侧面。

## 2610.38422 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.38422|Deeper Backpropagation or More Updates? Training Looped Language Models Across Budgets]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环语言模型中截断反向传播（TBPTT）的窗口选择问题：前者在等训练时间预算下比较 K4/K8 反向窗口并分析预算变化时窗口最优性，后者主张当循环状态接近不动点时端点可替代整条轨迹，从而支持截断反传。二者共享“循环模型训练中保留多少末尾循环迭代梯度”这一具体研究问题，且双方卡片均给出明确证据。

## 2610.38422 → 2611.13378 · `shares_bottleneck` · 0.86

- 来源：[[Papers/2610.38422|Deeper Backpropagation or More Updates? Training Looped Language Models Across Budgets]]
- 目标：[[Papers/2611.13378|Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders]]
- 理由：两篇论文都针对循环语言模型在训练/推理中因重复循环带来的计算与缓存开销，并都采用“只对末尾若干循环反传/只保留最后一轮 KV”的截断策略；2611.13378 明确引用 Parcae 的门控注入与 last-round KV 共享，2610.38422 则在 Parcae 上系统研究反向窗口 K4/K8 的预算权衡。二者共享“循环深度与反向/缓存开销的权衡”这一具体瓶颈，但研究问题不同（训练窗口选择 vs 推理 KV 缓存），故为 shares_bottleneck 而非 addresses_same_problem。

## 2610.38951 → 2003.12039 · `transfers_idea_from` · 0.86

- 来源：[[Papers/2610.38951|GradSplat: Gradients Inside the Forward Pass for Feed-Forward 3D Gaussian Splatting]]
- 目标：[[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 理由：GradSplat 在相关工作与精修机制中明确把 RAFT 列为“学习优化过程/循环更新”的代表，并沿用其核心思想：用学习到的循环更新算子迭代修正预测（RAFT 迭代修正光流，GradSplat 迭代修正高斯参数），属于跨任务的思想迁移。

## 2610.41720 → 2610.26030 · `compares_with` · 0.86

- 来源：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 目标：[[Papers/2610.26030|Truncate or Not? A Scaling Study of Looped Transformers with Truncated Backpropagation]]
- 理由：UpLoop 在相关工作与问题设定中直接对比并发缩放律工作（含 Wang et al. 2026 等），指出匹配计算深度时联合优化模型规模与数据后更多循环反而更差，而计算匹配收益此前只在稀疏循环 MoE 上报告；本文则给出稠密循环模型在参数、token、FLOPs 全匹配下优于稠密基线的结果，构成对同一计算匹配问题的直接对照。

## 2610.41825 → 2611.19446 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.41825|Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn]]
- 目标：[[Papers/2611.19446|Architectures and KV Replay for Depth-Recurrent Language Models]]
- 理由：两篇论文都针对深度循环语言模型中“共享权重但各循环迭代的 KV 状态不共享、导致推理内存随循环深度增长”这一同一问题：前者研究多平面 KV 缓存的量化与比特分配，后者研究跨迭代 KV 共享/重放以降低 KV 内存。

## 2610.42030 → 2610.28871 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2610.42030|There Is No Free Loop: When Does Looping a Trained Model Pay for Its Inference Compute?]]
- 目标：[[Papers/2610.28871|How Much Gradient Does Truncated Backprop Lose in Looped Transformers?]]
- 理由：两文都针对循环 Transformer 的循环深度带来的训练/推理代价问题：前者检验事后加循环在等参数与等 FLOPs 下是否划算，后者测量截断反传在每个 k 上丢失多少梯度并评估截断训练代价，研究问题高度一致。

## 2611.16265 → 2611.37814 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2611.16265|Rectified Looped Transformer]]
- 目标：[[Papers/2611.37814|Rectifying Latent Dynamics inside Looped Transformers]]
- 理由：两篇论文都针对循环 Transformer 在加深循环时隐状态动态失稳、性能随循环深度变化的问题：RLT 指出直接反馈导致隐状态尺度增长与扰动放大，RLD 则把过度思考归因于首轮更新过大与后期持续漂移，并都提出稳定循环反馈/更新的方案。

## 2611.22737 → 2609.26487 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2611.22737|Proximal Targets: Training Looped Refiners on Problems with Many Correct Answers]]
- 目标：[[Papers/2609.26487|When Recursive Models Finish Computing]]
- 理由：两篇都研究 TRM 类循环精炼器在固定名义步数下失败的原因：前者指出多答案问题中深度监督目标导致混合损失下界，后者指出名义预算下失败可能是计算未完成而非能力不足，均针对循环精炼器的失败诊断与改进。

## 2611.28603 → 2611.31154 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2611.28603|Bridging Teacher-Student Capability Gaps with Recurrent Computation]]
- 目标：[[Papers/2611.31154|Attention Latent Feedback]]
- 理由：两文都采用“把前一位置的高层/最终状态反馈到当前token计算”的跨位置递归机制，并都用两遍/多遍并行教师强制前向近似顺序递归、单遍解码；2611.28603明确引用Huang et al. (2026a)的跨token循环，2611.31154则把该机制扩展为逐子层注意力读取。

## 2611.29704 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.86

- 来源：[[Papers/2611.29704|Loop-Count Schedules in Looped Transformers: An Empirical Study]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环 Transformer 中循环次数调度与循环状态收敛/不动点之间的关系：前者追问训练时采样循环次数 R 的哪一性质产生收敛区间，后者追问循环状态接近不动点时端点能否替代整条轨迹并据此削减训练、解码与 RL 成本。二者共享“循环次数调度如何影响循环状态收敛”这一核心问题，且双方卡片均给出明确证据。

## 2611.29843 → 2611.20404 · `extends` · 0.86

- 来源：[[Papers/2611.29843|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]]
- 目标：[[Papers/2611.20404|Latent Feedback Is a Compute and Data Amplifier]]
- 理由：2611.29843 明确把“潜在反馈”作为其核心机制，并指出已有潜在反馈设计多在预训练阶段构建、加到预训练模型上收益很小；它提出时间残差以在预训练模型上改装潜在反馈。2611.20404 正是系统研究潜在反馈 Transformer 的工作，因此前者可视为对后者所研究机制的后作扩展/改装。

## 2611.32452 → 2611.38273 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2611.32452|The Teacher Is Already Inside: Self-Distilling Looped Language Models Beyond Their Last Loop]]
- 目标：[[Papers/2611.38273|Language Models Can Manufacture and Scale Looped Transformers via Weight Rewriting]]
- 理由：两篇论文都针对循环语言模型（Ouro-1.4B）在部署/测试时循环深度上的性能问题：ELPSD 研究如何直接训练部署的最后一层循环以提升推理表现，Altum 研究为何深度缩放停在训练深度附近并如何在不训练的情况下改写权重以改善深度缩放。二者共享“循环模型在部署循环深度上表现不足”这一核心问题，但方法路径不同（训练 vs 权重编辑）。

## 2611.33896 → 2612.11533 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2611.33896|Looped Models are Fast Multi-Token Predictors]]
- 目标：[[Papers/2612.11533|LoopMax: Aggressive Speculative Decoding for Looped Transformers]]
- 理由：两篇论文都针对循环语言模型自推测解码中“浅层循环起草、最终循环前缀缓存复用、无损验证”的同一核心问题，并都指出既有方法每次循环只起草一个 token 或验证成本难以摊薄。

## 2611.33948 → 2612.11715 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2611.33948|Where to Approximate: Understanding and Accelerating Looped Multi-View Reconstruction]]
- 目标：[[Papers/2612.11715|LoopViM: Looped Visual Memory Transformer]]
- 理由：两篇论文都针对循环式多视图重建 Transformer 中每步全局注意力代价过高的问题，并都在共享循环块内通过近似/压缩全局通信来降低计算，同时保持重建质量。

## 2611.33952 → 2603.04971 · `extends` · 0.86

- 来源：[[Papers/2611.33952|DuoMI: Dual Mutual Information Regularization for Expert Reuse in Looped Transformers]]
- 目标：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 理由：DuoMI 明确将 MoUE 列为共享专家池的既有架构，并在其固定架构上进一步提出跨轮路由正则，属于对 MOUE 的沿用与扩展。

## 2611.34276 → 2608.15062 · `extends` · 0.86

- 来源：[[Papers/2611.34276|Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：2611.34276 采用与 GRT 相同的 Prelude–Core–Coda 循环结构，并在其门控状态更新基础上增加跨阶段残差与参数再分配，属于对 GRT 的直接扩展。

## 2611.34821 → 2611.36567 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2611.34821|LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?]]
- 目标：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 理由：两篇论文都聚焦循环 Transformer 在匹配计算预算下的训练与缩放问题，并都质疑/分析循环带来的收益是否来自参数共享本身，而是与残差缩放、网络形状等设计选择混杂。2611.34821 明确追问参数重访本身带来什么，2611.36567 则研究循环 Transformer 在匹配计算下如何有效训练、缩放并保持竞争力，二者研究问题高度一致。

## 2611.37142 → 2608.26973 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2611.37142|Towards One-Loop Inference for Looped Language Models]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都针对循环/递归 Transformer 在有限计算预算下如何有效扩展的问题：RecursiveGPT 研究有限数据预训练中通过递归共享块解耦参数量与每 token 计算量；2611.37142 研究循环语言模型中额外循环带来的串行计算开销，并追问如何用更少循环达到同等或更好效果。二者共享“循环深度与计算效率权衡”这一核心研究问题，且双方卡片均给出明确问题陈述证据。

## 2611.37142 → 2612.12433 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2611.37142|Towards One-Loop Inference for Looped Language Models]]
- 目标：[[Papers/2612.12433|Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers]]
- 理由：两文都研究循环Transformer在测试时重复应用共享块时的计算开销与循环轮数问题：前者追问首轮状态是否足以预测晚轮状态以减少串行循环，后者追问循环何时真正扩展表达能力、冻结KV何时成为瓶颈。研究问题高度一致，均围绕循环轮数与计算效率的权衡。

## 2611.41582 → 2611.31977 · `alternative_to` · 0.86

- 来源：[[Papers/2611.41582|Mixture of Looped Modalities]]
- 目标：[[Papers/2611.31977|Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth]]
- 理由：MoLo 与 Dooop 都研究循环扩散/流匹配 Transformer 的深度可调性，但路线不同：Dooop 通过蒸馏预训练非循环教师得到可任意循环数的学生，MoLo 则让图像与文本各自拥有独立循环核心与深度网格，在推理时按模态分配深度。两者构成同一问题下的替代方案。

## 2612.00989 → 2612.08874 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2612.00989|Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers]]
- 目标：[[Papers/2612.08874|LoopTransX: Lossless Acceleration of Looped Transformer Decoding on Mobile NPUs]]
- 理由：两篇论文都针对循环 Transformer 的自推测解码：利用浅层循环起草、全深度验证，并分析草稿深度/窗口与验证成本之间的权衡。2612.00989 系统实证草稿深度与窗口的联合选择，2612.08874 则针对同一类自推测解码在移动 NPU 上的顺序依赖与 KV 访问开销提出改进，研究问题高度一致。

## 2612.02451 → 2612.09152 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2612.02451|Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers]]
- 目标：[[Papers/2612.09152|LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation]]
- 理由：两篇论文都针对 Looped-DiT 在推理时重复运行共享块导致采样慢的问题，并都采用免训练、按内容/收敛情况自适应决定循环或缓存步数的思路；LoopCache 用循环更新决定预热结束，LoopHR 用细节感知循环分配决定窗口深度，研究问题高度一致。

## 2612.02451 → 2612.17080 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2612.02451|Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers]]
- 目标：[[Papers/2612.17080|LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers]]
- 理由：两篇论文都针对循环 Transformer 在推理阶段的计算开销问题：LoopCache 通过免训练缓存加速 Looped-DiT 采样，LoopExit 通过 prefill 中途退出削减循环 Transformer 的 prefill 计算与 KV 缓存。二者共享“循环模型推理成本高、需在不改架构/不加参数下降低计算”的核心问题，但具体场景（扩散采样 vs 语言模型 prefill）不同，故置信度略低于最高档。

## 2612.03418 → 2612.04683 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2612.03418|LoopD: Diffusion Drafting for Looped Language Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两篇论文都针对循环语言模型“每 token 必须顺序通过全部循环深度、解码延迟高”这一核心问题：LoopD 通过浅层循环并行起草 token 块实现无损加速，另一篇则通过最后一轮循环并行分支减少顺序循环次数并加快生成。二者研究问题高度一致，但方法机制不同，故归为同一问题。

## 2612.10823 → 2612.15928 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2612.10823|TinyLoop: Selective Block Looping Makes Parameter-Efficient DiTs]]
- 目标：[[Papers/2612.15928|LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine]]
- 理由：两文都把预训练稠密 Transformer 通过权重共享的循环复用转化为参数高效模型，并都采用“先压缩/量化、再以蒸馏恢复”的路线；TinyLoop 在剪枝后为保留块分配循环次数并做循环感知恢复训练，LoopBit 则把稠密检查点蒸馏为共享三值核心加逐遍低秩修正的循环模型。共享的具体机制是权重共享循环块加蒸馏式恢复，而非泛泛的“循环/Transformer”。

## 2612.10865 → 2612.11715 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]
- 目标：[[Papers/2612.11715|LoopViM: Looped Visual Memory Transformer]]
- 理由：两篇论文都针对循环多视图重建 Transformer 的推理深度与计算代价问题：LoopMap 通过循环聚合器与重注入图像编码提升有效深度，LoopViM 则用紧凑工作记忆替代全全局注意力以降低循环步的 O(RN²) 代价。二者共享“循环 Transformer 用于多视图 3D 重建”这一高度一致的研究问题，但方法机制不同，故不判为 uses_same_mechanism。

## 2612.11715 → 2612.12494 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2612.11715|LoopViM: Looped Visual Memory Transformer]]
- 目标：[[Papers/2612.12494|Looped Foundation Transformer for Video Geometry]]
- 理由：两篇论文都针对循环 Transformer 在多视图/视频 3D 重建中反复对稠密视觉 token 做全局注意力导致计算随循环深度增长的问题，并都提出以共享权重循环结构在固定参数下增加迭代深度；LoopViM 用紧凑工作记忆替代全全局注意力，LoFT 用时间局部-全局注意力与相机状态反馈，问题高度一致。

## 2612.12433 → 2607.20594 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2612.12433|Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers]]
- 目标：[[Papers/2607.20594|When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers]]
- 理由：两篇论文都追问权重共享循环 Transformer 的循环究竟实现何种计算机制、循环何时真正扩展表达能力，并都指出循环并非自动执行逐步迭代计算；研究问题高度一致。

## 2612.14712 → universal-speech-transformer · `addresses_same_problem` · 0.86

- 来源：[[Papers/2612.14712|Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都针对循环/共享层 Transformer 中“固定深度对所有输入一视同仁”的问题，研究如何为不同 token/时间步分配自适应计算深度；前者在循环语言模型中用退出头与混合似然训练，后者在语音识别中为每个时间步动态决定编码器/解码器层数。

## 2612.15467 → 2612.17080 · `addresses_same_problem` · 0.86

- 来源：[[Papers/2612.15467|MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design]]
- 目标：[[Papers/2612.17080|LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers]]
- 理由：两篇论文都针对循环语言模型在服务场景中按不同循环深度处理请求时的效率问题：MixLoop 关注异构深度请求的批处理调度与 KV 内存管理，LoopExit 关注 prefill 阶段循环深度带来的计算与持久 KV 开销；二者共享“循环深度是推理计算旋钮、需在服务中高效利用”的核心问题。

## 2612.15928 → 2612.16395 · `uses_same_mechanism` · 0.86

- 来源：[[Papers/2612.15928|LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine]]
- 目标：[[Papers/2612.16395|Thinking is Talking: Looped Transformers Natively Support Latent Communication]]
- 理由：两文都基于循环Transformer的共享循环计算接口：LoopBit在中间层周期上反复应用共享三值核心并带每遍低秩修正，2612.16395则直接利用循环Transformer反复应用共享模块Fθ的接口在实例间传递循环状态。共享的循环接口是具体且有辨识度的机制。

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

## 1810.06682 → 2605.16048 · `transfers_idea_from` · 0.85

- 来源：[[Papers/1810.06682|Trellis Networks for Sequence Modeling]]
- 目标：[[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 理由：TrellisNet 提出跨深度权重绑定与输入注入，并证明截断循环网络是其稀疏特例；Looped SSMs 明确把“跨层重复使用同一块”的深度循环范式从 Transformer 扩展到 SSM，并引用 Universal Transformer 等作为该范式的来源。虽然 Looped SSMs 未直接引用 TrellisNet，但其核心机制（跨深度权重共享+输入注入）与 TrellisNet 一致，属于对同一思想的迁移应用。

## 1909.01377 → 2510.25741 · `predecessor_of` · 0.85

- 来源：[[Papers/1909.01377|Deep Equilibrium Models]]
- 目标：[[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 理由：DEQ 提出通过求解平衡点实现无限深度权重共享网络，而 Ouro 的 LoopLM 架构递归应用共享 Transformer 层，两者共享权重共享和隐式深度思想。Ouro 在相关工作部分明确引用了 DEQ 及其后续工作，并指出其将循环深度扩展到大规模预训练，因此 DEQ 是 Ouro 的前身。

## 2006.08656 → 2605.19705 · `predecessor_of` · 0.85

- 来源：[[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 目标：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 理由：i-DEQ明确基于DEQ框架，并引用MDEQ作为相关工作，且i-DEQ在DEQ基础上引入惯性加速，属于对DEQ的扩展。

## 2111.05177 → 2502.07827 · `transfers_idea_from` · 0.85

- 来源：[[Papers/2111.05177|On Training Implicit Models]]
- 目标：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 理由：隐式SSM论文明确将幻影梯度（phantom gradient）作为其训练方法的核心组件，而幻影梯度正是2111.05177提出的。目标论文在概念列表中列出Phantom Gradient，并在方法中沿用该近似梯度训练隐式模型，构成明确的思想迁移。

## 2202.05826 → towards-looped-models-done-right-part-ii · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2202.05826|End-to-end Algorithm Synthesis with Recurrent Networks: Extrapolation without Overthinking]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都围绕“循环网络在测试/推理时迭代到不动点、并利用不动点性质”这一具体机制：recall 论文的模型收敛到不动点，因此无需停止规则即可在大量迭代下保持性能；looped models 论文主张循环状态接近不动点时端点可替代整条轨迹，并据此设计截断反传、终端 KV 共享等。二者共享“循环迭代收敛到不动点”这一可辨识机制。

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

## 2310.07096 → universal-speech-transformer · `extends` · 0.85

- 来源：[[Papers/2310.07096|Sparse Universal Transformer]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：SUT 明确以 Universal Transformer 为基础，指出其计算复杂度 L²P 问题，并通过稀疏专家混合与 stick-breaking 停机扩展 UT，属于对 UT 的明确沿用与改进。Universal Speech Transformer 同样基于 UT 但面向语音识别，二者共享 UT 基础，但 SUT 的扩展对象是通用 UT 而非语音版本；不过 SUT 论文明确引用并讨论 UT 的停机机制与计算问题，可视为对 UT 家族的扩展。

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

## 2402.04029 → 2609.35274 · `contradicts` · 0.85

- 来源：[[Papers/2402.04029|Positive concave deep equilibrium models]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：pcDEQ 的核心主张是必须保证不动点存在且唯一、标准迭代几何收敛，才能获得稳定可用的隐式模型；2609.35274 则明确论证多个平衡点是资源而非缺陷，并证明唯一平衡点（全局压缩）会阻碍表示集合值等变映射。两者在“隐式/循环模型应追求唯一不动点还是多吸引子”这一核心设计立场上直接对立，且双方均给出明确理论证据。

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

## 2410.15059 → 1803.06396 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]
- 目标：[[Papers/1803.06396|Reviving and Improving Recurrent Back-Propagation]]
- 理由：两篇论文都使用不动点/隐函数方程求解循环网络的稳态，而非展开固定步数：1803.06396 用隐函数定理与 Neumann 级数近似循环反向传播的稳态梯度；2410.15059 将 GNN 处理器输出定义为不动点方程 H*=P_UE(H*) 并用 DEQ 式根求解器求解。二者共享“以不动点方程替代逐步展开”这一有辨识度的具体机制，但应用领域不同（RNN 梯度 vs 神经算法推理），故为 uses_same_mechanism。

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

## 2509.23314 → 2611.12293 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 目标：[[Papers/2611.12293|Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models]]
- 理由：两篇论文都研究循环深度Transformer的测试时计算分配：前者提出基于二阶差分的早停准则以决定循环何时停止，后者质疑单深度停止视角并提出跨深度预算组合分配。二者共享“循环深度下如何决定计算量/何时停止”的核心问题，但前者是单轨迹早停，后者是多深度候选分配。

## 2509.23314 → 2511.07384 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 目标：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 理由：两篇论文都研究循环深度Transformer（参数共享的循环块）的测试时计算扩展，都关注循环迭代的几何或训练动态，并都涉及自适应深度或循环次数调度。它们共享循环Transformer这一具体机制，并研究其训练或推理效率。

## 2510.10089 → 2410.08292 · `extends` · 0.85

- 来源：[[Papers/2510.10089|What Makes Looped Transformers Perform Better Than Non-Recursive Ones]]
- 目标：[[Papers/2410.08292|Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?]]
- 理由：2510.10089 明确引用并讨论 Gatmiry et al. (2024)（即 2410.08292）关于循环 Transformer 在线性回归上下文学习中的理论保证，并指出其仅限线性回归、未从损失景观几何解释一般推理优势，从而将工作扩展到 River-V-Valley 景观与 SHIFT 训练策略。这是后作对前作的明确引用与对比。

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

## 2602.02156 → 2609.39967 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2602.02156|LoopViT: Scaling Visual ARC with Looped Transformers]]
- 目标：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 理由：两文都研究权重共享循环 Transformer 在算法/抽象推理任务上的有效深度与动态退出/停机问题：前者用熵阈值动态退出，后者系统分析递归推理模型的优化与稳定化，研究问题高度一致。

## 2602.02156 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2602.02156|LoopViT: Scaling Visual ARC with Looped Transformers]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都采用权重共享的递归 Transformer 与 token 级动态深度分配：Loop-ViT 用熵阈值动态退出，Edge-RecViT 用 EARR 为 token 分配递归深度；共享“权重共享递归 + token 自适应深度”这一有辨识度的具体机制。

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

## 2602.11451 → 2609.19107 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 目标：[[Papers/2609.19107|How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents]]
- 理由：两篇论文都研究循环 Transformer 的循环深度/计算预算如何影响性能与缩放：LoopFormer 研究可变循环预算下的条件化训练，后者研究循环深度增长与边界算子对预训练缩放指数的影响，均关注循环深度与计算效率的关系。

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

## 2603.29057 → universal-speech-transformer · `transfers_idea_from` · 0.85

- 来源：[[Papers/2603.29057|LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：LA-Sign 明确把 Universal Transformer 式循环架构作为其方法来源，在相关工作中引用 Universal Transformer 类循环架构并指出该训练范式在手语领域基本未被探索；Universal Speech Transformer 则首次把 Universal Transformer 引入语音识别并做动态深度改造。LA-Sign 将“共享参数循环 Transformer 替代层堆叠”这一思想迁移到手语识别，属于跨领域思想迁移。

## 2603.29057 → 2607.22083 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2603.29057|LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition]]
- 目标：[[Papers/2607.22083|Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model]]
- 理由：两篇论文均以 Looped Transformer（复用同一层栈做额外一遍前向）作为核心架构，用循环深度在固定参数预算下提升有效计算深度；机制具体一致，故判为 uses_same_mechanism。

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

## 2604.12946 → 2604.21106 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 理由：两文都研究循环语言模型在固定参数预算下的缩放规律与循环次数价值。Parcae提出稳定参数化与缩放定律，2604.21106直接引用Parcae并指出其设置中深度、推理FLOPs和KV缓存随循环增长，无法隔离每个循环的参数价值，进而提出循环等价指数φ。双方证据明确指向同一研究问题。

## 2604.12946 → 2605.12466 · `predecessor_of` · 0.85

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：Attractor Models 明确将 Parcae 作为其循环语言模型基线之一，并指出其训练内存随循环数线性增长、推理时增加循环会导致性能下降等缺点，从而提出通过不动点求解和隐式微分来克服这些问题。这构成了对 Parcae 的直接继承与改进。

## 2604.14442 → 2605.20613 · `predecessor_of` · 0.85

- 来源：[[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 目标：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 理由：两篇论文都研究HRM架构在语言建模中的应用。2604.14442提出HRM-LM，将HRM用于语言建模，并指出其优势；2605.20613进一步提出HRM-Text，在HRM基础上引入MagicNorm、任务完成目标等改进，实现高效预训练。后者明确引用前者作为相关工作，并在此基础上发展，因此前者是后者的前作。

## 2604.14442 → 2604.18839 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 目标：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 理由：两篇论文都采用共享权重的循环 transformer 作为核心架构，并在此基础上引入层级/多步递归细化：HRM-LM 使用 Fast/Slow 双速共享模块迭代 M=N×T 次；DRM 则在循环 transformer 上展开 k 步递归去噪。二者共享“共享权重循环 + 多步迭代细化”这一具体机制，且均以 TRM/HRM 谱系为背景。

## 2604.15259 → 2605.30757 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 目标：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 理由：两篇论文都研究循环Transformer的测试时计算扩展能力，关注架构选择（如循环状态大小、归一化）如何影响模型外推到更难问题的能力。2604.15259从稳定性角度分析recall和外层归一化的必要性，2605.30757从记忆预算角度分析压缩循环状态的表达能力限制，两者共同关注循环Transformer在测试时深度扩展的泛化与稳定性问题。

## 2604.15259 → 2606.29983 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：两篇论文都研究循环 Transformer 在测试时增加迭代/循环深度时的外推稳定性：前者提出不动点稳定性框架解释 recall 与外层归一化的作用，后者研究随机停止调度与学习停止规则以稳定长度外推；研究问题高度一致。

## 2604.15259 → 2607.10681 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 目标：[[Papers/2607.10681|LayerNorm as Implicit Gain Control in Looped Transformers]]
- 理由：两篇论文都研究循环Transformer的稳定性问题，但角度不同：前者关注架构选择（recall、外层归一化）对泛化的影响，后者关注LayerNorm的隐式增益控制对稳定性的作用。两者都涉及循环动力学的稳定性分析，但研究问题不完全一致，前者更关注泛化，后者更关注稳定性机制。

## 2604.17224 → 2605.19376 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.17224|LASER: Low-Rank Activation SVD for Efficient Recursion]]
- 目标：[[Papers/2605.19376|Generative Recursive Reasoning]]
- 理由：两篇论文都研究递归潜在推理模型（如 TRM）的训练与推理效率/表达能力。2604.17224 针对 TRM 递归展开中激活存储的内存瓶颈，提出低秩激活压缩以支持更深推理；2605.19376 则指出确定性递归模型（包括 TRM）无法维持不确定性、探索多假设，提出随机潜在轨迹以支持概率多假设推理。两者共享“递归潜在计算如何更有效/更强大”的研究问题，且都以 TRM 为关键基线或对象。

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

## 2604.18839 → 2607.16237 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 目标：[[Papers/2607.16237|Quantizing Recursive Reasoning Models]]
- 理由：两文都研究权重共享递归推理模型（TRM 等）在反复应用同一转移算子时的行为与稳定性：DRM 关注递归去噪训练轨迹与测试时自应用的一致性，量化文关注同一转移算子在低比特下反复应用产生的漂移。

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

## 2604.21106 → 2611.34821 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2611.34821|LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?]]
- 理由：两篇论文都追问循环/参数重访本身在匹配计算与参数预算下究竟带来多少收益：2604.21106 测量一个循环相当于多少独立参数（循环等价指数 φ），2611.34821 在匹配参数、FLOPs 与 KV cache 下分离参数重访本身的贡献。研究问题高度一致。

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

## 2605.03999 → 2611.29180 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.03999|RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction]]
- 目标：[[Papers/2611.29180|loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning]]
- 理由：两文都把单个权重共享的 Transformer 块重复 T 次作为循环核心，并配合逐循环条件化与自适应停机（ACT/熵引导 ACT）来稳定循环动力学；机制具体且一致。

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

## 2605.07721 → 2607.10110 · `shares_bottleneck` · 0.85

- 来源：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 目标：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 理由：MELT论文指出循环语言模型（如Ouro）的KV缓存随推理深度线性增长导致内存瓶颈，并提出固定大小KV缓存共享；CHASE论文指出在状态空间骨干上执行早期退出会导致缓存孔（cache holes）使困惑度退化，并提出缓存孔适配。两者都面对循环模型中缓存状态与推理深度耦合导致的瓶颈，且都引用Ouro作为基线。

## 2605.07721 → 2606.18023 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 目标：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 理由：两篇论文都涉及循环Transformer中的KV缓存管理，MELT通过共享KV缓存和门控更新降低内存，而PLT通过跨循环位置偏移和门控滑动窗口注意力实现并行循环，它们都使用门控机制来管理循环中的KV缓存。

## 2605.09165 → 2605.12466 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：两篇论文都针对循环语言模型的扩展性问题提出改进：前者通过MoE替换稠密FFN，后者通过不动点求解和隐式微分。两者都旨在解决循环模型在固定计算下性能不如标准Transformer的问题，并都关注训练-推理不匹配。

## 2605.09165 → polymorphic-universal-transformer · `shares_bottleneck` · 0.85

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两篇论文都指出循环/递归 Transformer 中稠密 FFN 是表达瓶颈：2605.09165 假设稠密 FFN 的逐 token 不变性在循环中被放大，PUT 指出重复应用同一算子导致表示同质化、过平滑与秩坍缩，并用条件稀疏子空间缓解。二者共享“循环中稠密 FFN 导致表达瓶颈/表示坍缩”的具体机制性瓶颈，但研究问题不同（isoFLOP 扩展律 vs 表示秩与深度稀疏），故不判为 addresses_same_problem。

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

## 2605.12466 → 2611.27610 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 目标：[[Papers/2611.27610|Circular Predictive Coding Unlocks Effective Depth]]
- 理由：两文都把循环细化表述为不动点/平衡态求解：Attractor Models 在输出嵌入空间求不动点并用隐式微分训练；CPCN 证明其零能量平衡态等价于 DEQ 固定点并用平衡传播近似隐式梯度。共享“固定点求解+隐式梯度”这一具体机制。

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

## 2605.19705 → 2610.39701 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 目标：[[Papers/2610.39701|DEQ-Stereo: Deep Euilibrium Video Stereo Matching via Adaptive Convergence]]
- 理由：两篇论文都将迭代细化改写为深度平衡（DEQ）不动点问题，并用数值求解器（i-DEQ 的惯性/重启迭代；DEQ-Stereo 的 Broyden 求解器）替代固定迭代次数，同时用隐式微分训练。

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

## 2605.23872 → 2610.33517 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 目标：[[Papers/2610.33517|One Model, Two Paths: Balancing Single-Pass and Looped Performance in Language Models]]
- 理由：两文都针对“冻结/预训练模型在推理时循环中间层”这一设定，并都指出朴素循环会偏离后循环层训练分布、损害单次前向质量；前者用阻尼子步保持训练分布，后者用联合监督与冻结教师保持单次前向质量，问题高度一致。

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

## 2607.13491 → 2502.17416 · `extends` · 0.85

- 来源：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：DeepLoop 针对循环 Transformer 的残差缩放问题提出修正指数，明确以循环 Transformer 为研究对象并改进其训练稳定性，属于对 2502.17416 循环 Transformer 范式的扩展；2502.17416 提供了循环 Transformer 的定义与参数共享机制证据。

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

## 2607.16237 → 2609.26487 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2607.16237|Quantizing Recursive Reasoning Models]]
- 目标：[[Papers/2609.26487|When Recursive Models Finish Computing]]
- 理由：两篇论文都研究权重共享递归推理模型（TRM 等）在延长递归步数时的行为：前者分析低比特量化下递归转移的漂移与收缩，后者分析延长递归到 512 步时完成计算的局部稳定性。二者共享“递归推理模型在多次迭代中的状态演化与稳定性”这一核心问题，但一个关注量化、一个关注完成动力学。

## 2607.16237 → 2610.11570 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2607.16237|Quantizing Recursive Reasoning Models]]
- 目标：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 理由：两篇论文都研究权重共享递归推理器在多次迭代中状态轨迹的稳定性：前者关注量化扰动导致的轨迹漂移与收缩，后者关注 carry-last 状态替换导致的潜过思考与已解状态被覆盖；二者都试图解释并改善递归深度增加时性能退化的问题。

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

## 2608.23725 → 2610.39701 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 目标：[[Papers/2610.39701|DEQ-Stereo: Deep Euilibrium Video Stereo Matching via Adaptive Convergence]]
- 理由：两文都针对深度平衡模型（DEQ）隐式微分/不动点求解的稳定性与收敛问题：前者控制近奇异伴随放大以稳定梯度，后者用 Broyden 求解器与 ConvSGU 阻尼保证不动点收敛，研究问题一致。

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

## 2609.09691 → 2608.26973 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2609.09691|Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都在有限数据预训练场景下使用深度维权重共享的循环 Transformer 块，以固定物理层数重复应用来增加有效深度并减少参数量；Looped GPT-BERT 与 RecursiveGPT 都明确采用共享块递归。

## 2609.15498 → 2610.34563 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 目标：[[Papers/2610.34563|Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks]]
- 理由：两文都以“直接复用未改动的标准 Transformer 块、不引入层特定变换”的严格权重共享递归作为核心机制：BVIT 复用单个块 12 次与 12 层独立 ViT 做受控对比；2610.34563 明确把 bViT 式“标准块直接跨有效深度复用、无层特定变换”作为其递归 CLIP 的严格递归形式。双方均给出该具体机制证据。

## 2609.19934 → 2610.14456 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2609.19934|Beyond Depth Truncation: Controlled Evaluation of Depth Utilization in Recursive Language Models]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都针对“循环 Transformer 在训练深度之外改变循环次数时，模型质量如何随深度变化”这一评估/理论问题：DCP 追问深度截断曲线实际测量了什么并分解块应用次数、不同深度与读出校准；后者刻画固定深度 K 训练后冻结块在更深 T>K 展开时的有限成功窗口与何时额外循环有害。研究问题高度一致。

## 2609.21108 → 2610.33288 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]]
- 目标：[[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 理由：REFINEPPO 与 TRP 都在策略内部用共享权重的残差/递归模块对动作提案做有限步迭代精化，并以终态提案作为动作输出；共享的具体机制是权重绑定的迭代动作精化，而非泛泛的循环网络。

## 2609.27373 → 2609.34538 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2609.27373|Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models]]
- 目标：[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 理由：两篇论文都针对循环深度语言模型推理时每个循环步重复执行完整全局注意力/循环计算导致的高成本问题，分别从路由支撑复用和深度异步前缀读取两个角度提出免训练加速方案，研究问题高度一致。

## 2609.27373 → 2610.23036 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2609.27373|Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇论文都研究循环深度语言模型（recurrent-depth / looped LM）的内部机制与设计：WISE 研究循环深度上注意力路由与表示精炼的演化并提出免训练路由复用；Part I 拆解循环语言模型的包络、输入注入与循环状态三条设计轴。二者共享“循环深度语言模型如何组织其循环计算与信息流”这一研究问题，且都以 Huginn 等循环架构为分析对象。

## 2609.30277 → 2611.27610 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 目标：[[Papers/2611.27610|Circular Predictive Coding Unlocks Effective Depth]]
- 理由：两文都以不动点/均衡方程定义表示，并用隐式微分或平衡传播近似隐式梯度来训练；SheafDEQ 用正次齐次收缩保证唯一均衡，CPCN 证明其零能量平衡态等价于 DEQ 固定点并用 EP 逼近隐式梯度。

## 2609.35748 → 2610.20951 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2609.35748|Improving Test-Time Scaling with Adaptive Looped Transformers]]
- 目标：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 理由：两篇论文研究高度一致的问题：循环 Transformer 在测试时如何按需分配迭代深度以提升准确率–算力效率。TaH2 提出逐 token 迭代决策器与前瞻深度监督；LEV 提出按题分配循环深度并用一致性停止器。两者都直接处理“循环模型深度固定/未充分利用”的同一核心问题。

## 2609.37432 → universal-speech-transformer · `extends` · 0.85

- 来源：[[Papers/2609.37432|Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：Looped Actor 明确以 Universal Transformer 为循环 transformer 架构源头，并在其基础上把循环 transformer 骨干与状态相关迭代次数结合用于 RL 策略；Universal Speech Transformer 则是把 Universal Transformer 的逐时间步动态深度用于语音识别。Looped Actor 在相关工作中引用并沿用了 Universal Transformer 的循环归纳偏置与自适应计算思想，属于对 Universal Transformer 谱系的扩展。

## 2609.37432 → 2610.00368 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2609.37432|Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning]]
- 目标：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 理由：两篇论文都把循环/递归计算视为可分配预算，并用学习到的停机头按输入决定是否继续；Looped Actor 以动作分布 KL 稳定为停机判据，DeepJEPA 以 continue head 预测潜预测改进是否值得继续，机制同源。

## 2609.37432 → 2610.30128 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2609.37432|Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning]]
- 目标：[[Papers/2610.30128|Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation]]
- 理由：两篇论文都采用“权重共享的循环 Transformer 块 + 自适应停机/深度路由”这一具体机制：Looped Actor 反复应用共享块并以输出分布 KL 稳定为停机判据，LoopRec 反复应用共享块并以逐物品门控决定停止或继续。二者共享可辨识的“共享块循环 + 自适应停止”机制，但应用领域不同。

## 2609.38426 → 2605.17811 · `extends` · 0.85

- 来源：[[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]
- 目标：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 理由：LoopVL 明确沿用 HRM 式 L/H 双堆栈循环架构（HRM 即 AIR 论文所对比的独立参数双模块基线），并将其扩展到视觉-语言模型；AIR 则研究共享权重下 L/H 角色分工。LoopVL 对 HRM 架构的沿用构成对前作思路的扩展。

## 2609.38426 → 2610.11570 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]
- 目标：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 理由：两篇论文都使用循环 Transformer 的潜状态迭代机制：共享块反复更新潜状态并在循环间传递；InfiLoop 明确针对 carry-last 循环推理器（TRM/HRM 式）改进状态组合，而 LoopVL 的 L/H 嵌套循环正属于同一类循环潜状态计算。

## 2609.40316 → 2610.01153 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2609.40316|Scaling Laws for Looped Mixture of Experts]]
- 目标：[[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]
- 理由：两文都研究循环 MoE 在固定架构下循环次数增加时收益递减/饱和的问题：2609.40316 用有界循环映射刻画循环增益饱和并联合建模稀疏度，2610.01153 指出循环 MoE 大模型额外迭代收益迅速递减并设计稳定深层循环的配方。研究问题高度一致。

## 2610.05538 → 2610.14998 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2610.05538|LiFT: Loop Flow Transformers]]
- 目标：[[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 理由：两篇论文都研究循环 Transformer 在训练深度之外是否仍能带来收益，以及如何通过训练/监督设计使推理深度成为可调的计算轴。LiFT 关注循环扩散 Transformer 的深度外推，Tab-Loop 关注表格 ICL 中循环深度作为推理旋钮，二者共享“循环深度能否在训练视界外有用”这一核心问题。

## 2610.09013 → 2611.33722 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2610.09013|Enabling Dynamic Computation in Looped LMs]]
- 目标：[[Papers/2611.33722|Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models]]
- 理由：两篇论文都针对循环语言模型的早退/自适应深度问题：前者解决 KV 缓存与退出分布同质化，后者解决浅层预测质量与退出策略学习，研究问题高度一致。

## 2610.23036 → 2610.23353 · `transfers_idea_from` · 0.85

- 来源：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：RTSM 明确以 TRM 式权重共享递归精化（与 Part I 所研究的循环/共享深度家族同源）为基础，并沿用其深度监督、仅最后 cycle 反传与学习式停止等训练配方，属于将循环精化思想迁移到时间序列分类。

## 2610.34639 → 2611.28808 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2610.34639|Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇论文都研究循环语言模型（Ouro 家族）中多跳检索/推理如何随循环深度展开：前者检验后轮循环的注意力查询移植能否挽救早轮两跳失败并区分桥接检索与答案复制，后者追踪存储事实与中间桥接实体表示在各循环深度的可读性及其因果作用。二者共享“循环深度如何逐步实现多跳桥接检索”这一高度一致的研究问题，双方证据明确。

## 2610.41720 → 2609.37379 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 目标：[[Papers/2609.37379|Looped Transformers as Optimizers]]
- 理由：两文都研究循环 Transformer 的循环转移与训练计算效率：OperLoop 追问如何设计有效的循环转移并统一其优化视角，UpLoop 追问能否在参数、token 与训练 FLOPs 均匹配稠密基线的条件下训练循环模型。共同聚焦循环 Transformer 的转移设计与计算预算问题。

## 2610.41819 → 2604.09168 · `transfers_idea_from` · 0.85

- 来源：[[Papers/2610.41819|ElTab: Elastically Looped Tabular Transformers]]
- 目标：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 理由：ElTab 将弹性深度训练与早退自蒸馏原则迁移到表格循环 Transformer，其相关工作中明确引用循环 Transformer 与早退网络，而 ELT 正是循环内自蒸馏实现任意时推理的视觉生成工作，构成明确的思想迁移。

## 2611.02333 → 2612.14712 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2611.02333|When Does Adaptive Halting Win? Selection Rules Matter in Looped Language Models]]
- 目标：[[Papers/2612.14712|Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model]]
- 理由：两篇论文都研究循环语言模型的“自适应退出/深度分配”问题：前者在冻结 Ouro-1.4B 上比较不同停止信号与操作点选择规则，后者指出带退出头的循环模型在随机退出下等价于深度混合模型，并比较期望交叉熵与混合负对数似然目标。二者研究问题高度一致，均围绕循环深度上的退出分布与训练/选择目标。

## 2611.22426 → 2611.31154 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2611.22426|InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers]]
- 目标：[[Papers/2611.31154|Attention Latent Feedback]]
- 理由：两篇论文共享有辨识度的具体机制：用学习到的伪查询/查询对多个候选隐藏状态做注意力加权聚合，再以学习尺度混合进当前流。InfuseLoop 明确受 Attention Residuals 启发，用伪查询 w_r 对源状态做 softmax 加权；ALF 同样以 softmax 权重 β 对前一位置各深度输出做注意力并按学习比例 ρ 混合。

## 2611.26275 → 2611.30844 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2611.26275|dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement]]
- 目标：[[Papers/2611.30844|DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers]]
- 理由：两文都采用“Prelude–共享中间循环块–Coda”的循环结构，并让循环次数随状态/条件变化：dLoop 在提交前对同一掩码状态额外循环 k 次，DyLoMo-DiT 按噪声水平分配 r=1/3 次循环。共享的是中间层权重共享循环 + 条件化循环深度的具体机制。

## 2611.28971 → 2610.26666 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2611.28971|When Wrong Answers Remain Unsettled: Failure Dynamics in Recurrent Reasoners]]
- 目标：[[Papers/2610.26666|Nested Shared-Operator Recursion on ARC-AGI-1: An Empirical Study of HRM, TRM and URM]]
- 理由：两文都研究HRM等递归深度推理模型在ARC/Sudoku类任务上的失败与计算行为：前者测量HRM错误终态在继续递归后是否保持答案，追问计算是完成还是被停止；后者在参数匹配下检验嵌套共享算子递归是否带来预测优势，并指出精确求解率接近零。共同聚焦递归推理模型的计算有效性与失败机制。

## 2611.32067 → 2612.09015 · `uses_same_mechanism` · 0.85

- 来源：[[Papers/2611.32067|LoopDVR: Looped Transformer for Efficient Dense Visual Recognition]]
- 目标：[[Papers/2612.09015|JELLO: Learning to Loop Diffusion Transformers for Reward Alignment]]
- 理由：两篇论文都采用跨层权重共享的循环 Transformer 块，并配合轻量适配器为不同深度提供深度特定变换，以在不增加参数的情况下复用预训练骨干。

## 2611.37142 → 2612.04683 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2611.37142|Towards One-Loop Inference for Looped Language Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两篇论文都研究循环语言模型推理时如何减少串行循环开销：前者用预测器跳过中间循环，后者把最后一轮循环分支并行化，研究问题高度一致。

## 2612.03418 → 2611.19649 · `alternative_to` · 0.85

- 来源：[[Papers/2612.03418|LoopD: Diffusion Drafting for Looped Language Models]]
- 目标：[[Papers/2611.19649|LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers]]
- 理由：两文解决同一问题（循环Transformer解码延迟），但LoopD用LoRA扩散草稿器并行起草token块，LoopFill用后缀树+浅层循环免训练草稿，属于同一问题的替代方案。

## 2612.12433 → 2605.20670 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2612.12433|Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 中每轮刷新全部上下文 KV 带来的 O(Tn²) 注意力开销与 T 倍 KV 缓存问题，并探讨冻结/复用 KV 或替换注意力以降低循环成本时对表达能力与精度的影响，研究问题高度一致。

## 2612.12433 → 2612.12889 · `addresses_same_problem` · 0.85

- 来源：[[Papers/2612.12433|Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers]]
- 目标：[[Papers/2612.12889|Depth Is Not Enough: Compositional Generalization in Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 在增加循环深度时的表达能力与泛化边界：2612.12433 分析每轮刷新 KV 与冻结 KV 对表达能力的差异，2612.12889 分析循环模型在需推断操作数位置时增加迭代无法弥补外推失败。二者共同追问循环深度何时真正带来能力扩展。

## openreview-chaingpt → openreview-modr · `addresses_same_problem` · 0.85

- 来源：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两篇论文都针对深度循环 Transformer 的推理能力提升问题，但 ChainGPT 关注架构设计（RWKV-Product 和 SGSA），而 MoDr 关注在现有 Huginn 模型上引入多分支路由。研究问题高度一致，但方法不同。

## 1807.05353 → 2610.11472 · `predecessor_of` · 0.84

- 来源：[[Papers/1807.05353|Recurrent Stacking of Layers for Compact Neural Machine Translation Models]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：2610.11472 在相关工作部分将循环 Transformer（looped transformers）列为对演化隐藏状态反复应用共享块的范式，并引用 HRM/TRM 等作为该范式的代表；1807.05353 的 RSNMT 是跨层共享参数、循环堆叠的早期工作，且其卡片明确引用 Universal Transformer 作为相似方法。两者构成前驱-后续关系。

## 1807.05353 → 2610.14456 · `predecessor_of` · 0.84

- 来源：[[Papers/1807.05353|Recurrent Stacking of Layers for Compact Neural Machine Translation Models]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：2610.14456 在相关工作部分将 Universal Transformers 等参数共享深度模型列为循环 Transformer 的经验前驱，并指出这些工作确立了循环的经验前景但未刻画训练后冻结块在超过训练深度展开时的行为；1807.05353 的 RSNMT 正是跨层共享参数、循环堆叠的早期实证工作，且其卡片明确引用 Universal Transformer 作为相似方法。两者构成前驱-后续理论刻画的关系。

## 2006.08656 → 2608.23725 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 目标：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 理由：两篇论文都研究深度平衡模型（DEQ）的隐式微分与平衡求解问题。MDEQ提出多尺度平衡求解以扩展隐式深度学习至视觉任务，Response Renormalization则针对DEQ隐式微分中近奇异Jacobian导致的伴随放大问题提出控制方法。二者共享DEQ隐式微分这一核心研究问题，且目标论文明确以DEQ为背景。

## 2111.05297 → 1909.11942 · `extends` · 0.84

- 来源：[[Papers/2111.05297|Sliced Recursive Transformer]]
- 目标：[[Papers/1909.11942|ALBERT: A Lite BERT for Self-supervised Learning of Language Representations]]
- 理由：SReT 在视觉 Transformer 中沿深度方向递归共享权重，与 ALBERT 的跨层参数共享思路一致；ALBERT 明确将跨层参数共享作为核心设计并讨论其正则化与泛化收益，SReT 将其迁移到视觉领域并加入切片分组注意力以控制递归计算开销，属于对跨层共享机制的延续与扩展。

## 2204.08442 → 2612.10865 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 目标：[[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]
- 理由：两篇论文都把循环迭代细化重构为共享层的隐式/循环求解：DEQ Flow 用黑盒求解器求共享更新算子的固定点，LoopMap 则循环复用同一多视图聚合器并重注入输入以增加有效深度。

## 2310.07096 → 2605.09165 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2310.07096|Sparse Universal Transformer]]
- 目标：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 理由：两篇论文都研究循环/共享参数 Transformer 在固定计算下扩展性不足的问题，并都采用 top-k MoE 稀疏 FFN 作为核心手段来解耦参数与计算。SUT 用 SMoE 降低 UT 的 L²P 计算；2605.09165 通过 isoFLOP 受控实验证明稠密 FFN 是循环 LM 的表达瓶颈，替换为 top-k MoE 后恢复扩展性。研究问题与核心机制高度重合。

## 2311.12424 → 2604.09168 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 目标：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 理由：两篇论文都采用带输入注入的循环权重共享 Transformer 作为核心机制：前者提出 Y_{t+1}=M(Y_t+P) 的输入注入循环架构，后者复用同一块参数并显式优化展开的中间循环状态。二者共享“输入注入 + 权重共享循环块”这一有辨识度的具体机制，而非仅宽泛地都属于循环 Transformer。

## 2410.08292 → 2610.11472 · `predecessor_of` · 0.84

- 来源：[[Papers/2410.08292|Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：2610.11472 在相关工作部分引用循环 Transformer 文献（含 HRM/TRM 等），并明确以循环更新潜在状态作为多步计算的归纳偏置，将 2410.08292 所刻画的循环 Transformer 训练动力学作为其方法动机的前作。

## 2502.05171 → 2202.05826 · `extends` · 0.84

- 来源：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 目标：[[Papers/2202.05826|End-to-end Algorithm Synthesis with Recurrent Networks: Extrapolation without Overthinking]]
- 理由：Huginn 明确沿用 Schwarzschild et al. (2021b) 的随机采样迭代次数训练方式，并在核心循环块中通过适配器把输入嵌入 e 与状态 s 拼接、每步注入 e，这与 recall 架构“每轮拼接原始输入以防遗忘”的做法一致，属于对前作循环深度训练与输入保持机制的明确沿用。

## 2502.05171 → 2602.09080 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 目标：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 理由：两篇论文都采用“Prelude + 权重共享循环核心块 + Coda”的深度循环架构，并在循环中注入输入嵌入以稳定迭代；Huginn明确用适配器矩阵A拼接嵌入e与状态s，RecursiveVLM用递归连接器把深层表示映射回输入嵌入空间。机制具体且一致。

## 2506.21734 → 2603.08391 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2506.21734|Hierarchical Reasoning Model]]
- 目标：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 理由：两篇论文都研究循环/层级循环Transformer作为隐式推理架构，关注循环深度带来的推理收益与容量/稳定性限制；HRM提出层级循环与一步梯度近似，2603.08391则系统分析自适应循环与记忆库对推理和常识任务的影响，研究问题高度重叠。

## 2507.02199 → 2611.39477 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 目标：[[Papers/2611.39477|MoTA: Moment-Tilted Attention for Looped Transformers]]
- 理由：两篇论文都针对循环 Transformer 的“每轮迭代究竟在计算什么、隐藏状态如何引导后续计算”这一核心问题：前者探测 Huginn 的循环隐藏状态是否形成潜在思维链，后者追问标准循环注意力只靠隐藏状态更新引导后续读取、下一轮检索目标隐含的问题。研究问题高度一致，均聚焦循环迭代内部计算的可解释性与状态作用。

## 2507.07996 → 2603.19714 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 目标：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 理由：两篇论文都研究循环/重复层架构中“计算深度与样本难度不匹配”的问题：CoLa在测试时通过跳过或重复层为不同输入动态分配深度，以纠正简单任务冗余计算和困难任务深度不足；LoopRPT则针对循环语言模型的潜在迭代步骤做强化预训练，使早期循环步骤能更好推理困难token，并实现准确率-计算量的帕累托改进。二者研究问题高度一致：如何让循环/重复计算按输入难度自适应分配。

## 2507.07996 → 2605.26106 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都采用“将预训练/训练 Transformer 的层视为可重复模块，通过重复（循环）层来动态调整有效深度”的具体机制。CoLa 在测试时通过 MCTS 搜索跳过或重复层；LoopMDM 在训练时选择性循环中早期层并共享权重。共享机制是层重复/循环以扩展有效深度，而非仅宽泛的“循环 Transformer”。

## 2507.10524 → 2612.14712 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 目标：[[Papers/2612.14712|Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model]]
- 理由：两篇论文都研究循环 Transformer 中固定递归深度导致计算分配不灵活的问题，并探索 token 级自适应深度/退出机制；MoR 指出固定深度递归无法实现真正的 token 级自适应计算，DMO 则针对带退出头的循环语言模型的自适应深度训练目标。

## 2510.10089 → 2606.18524 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2510.10089|What Makes Looped Transformers Perform Better Than Non-Recursive Ones]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文都针对循环 Transformer 的训练动态与优化稳定性：前者从损失景观几何解释循环架构的优化优势，后者分析循环次数增大时的残差缩放与学习率稳定性，研究问题高度一致。

## 2510.14961 → 2610.23036 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2510.14961|Efficient Parallel Samplers for Recurrent-Depth Models]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇论文都研究循环语言模型的设计与效率问题：前者关注循环深度模型生成慢并给出采样加速方案，后者系统拆解循环语言模型的架构设计轴（包络、输入注入、状态组织）以理解其增益来源。二者共享“如何让循环语言模型更有效/更可用”的核心问题。

## 2511.07384 → 2605.30215 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 目标：[[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 理由：两篇论文都采用“模型手术/循环改造”机制：从已有预训练模型（或预训练编码器）中选取部分层构成共享循环块，通过重复应用该块实现深度循环，并保留非共享的前缀/后缀层。2511.07384明确将预训练非循环模型转换为深度循环模型，选取部分层构成prelude、recurrent block和coda；2605.30215从DINOv2初始化的逐视图token出发，应用单个共享循环Transformer块K次，并保留解码器头。两者共享有辨识度的具体机制：利用预训练表示初始化共享循环块，而非从零训练循环架构。

## 2511.08577 → 2603.19714 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 目标：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 理由：两篇论文都针对循环语言模型中'均匀/固定潜在迭代'的低效与信用分配问题：TaH 发现潜在过度思考并选择性跳过迭代，LoopRPT 指出标准RL与循环架构的隐式推理不匹配并做逐步信用分配。二者研究问题高度一致——如何为循环模型的潜在迭代提供自适应/密集监督以提升推理效率。

## 2511.08577 → 2609.03216 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 目标：[[Papers/2609.03216|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]]
- 理由：两篇论文都采用“共享主干 + 按输入难度/置信度路由、仅对困难样本执行额外轮次”的自适应计算机制：TaH 用轻量决策器判断 token 是否继续潜在迭代，ProgResViT 用熵置信度路由决定是否进入更高分辨率/更宽子网的第二轮；二者都通过共享块重复执行并条件化阶段来渐进精化表示。

## 2602.02156 → universal-speech-transformer · `extends` · 0.84

- 来源：[[Papers/2602.02156|LoopViT: Scaling Visual ARC with Looped Transformers]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：Loop-ViT 明确把 Universal Transformer 的权重共享循环作为思想来源，并在视觉 ARC 上引入循环 ViT 与无参数熵退出；Universal Speech Transformer 则把 UT 的 ACT 动态深度迁移到语音识别。两者共享权重共享循环+动态停机机制，但 Loop-ViT 在视觉域做了架构扩展。

## 2602.02156 → 2609.36108 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2602.02156|LoopViT: Scaling Visual ARC with Looped Transformers]]
- 目标：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 理由：两文都采用单个权重共享Transformer块循环展开，并配合无参数/轻量早退机制控制循环深度，机制具体且可辨识。

## 2602.11451 → 2611.28575 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 目标：[[Papers/2611.28575|LoopSight: Looped Vision Transformers with Gated Prediction Memory]]
- 理由：两篇论文都关注循环Transformer在推理时按需调整循环深度/预算，并处理不同深度下读出或预测稳定性的问题；LoopSight明确将LoopFormer列为支持可变推理预算的相关工作。

## 2602.11451 → 2611.37814 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 目标：[[Papers/2611.37814|Rectifying Latent Dynamics inside Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 在测试时改变循环深度时的性能退化问题：LoopFormer 关注固定循环次数导致无法在可变计算预算下工作、深度偏离训练分布时表示退化；RLD 关注测试时扩展的过度思考（性能随循环次数先升后降）与深度外推失败。

## 2602.17993 → 2611.22426 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2602.17993|Turbo Connection: Reasoning as Information Flow from Higher to Lower Layers]]
- 目标：[[Papers/2611.22426|InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers]]
- 理由：两篇论文都研究如何在不显著增加推理成本的前提下扩展 Transformer 的有效深度：TurboConn 通过跨 token 高层到低层回注，InfuseLoop 通过循环间跨轨迹隐藏状态聚合来改善深度扩展。

## 2603.01914 → 2603.19714 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 理由：两篇论文都针对循环语言模型中固定迭代次数导致 token 级计算分配次优的问题：AdaPonderLM 用自监督 MLP 门控和单调持久掩码实现 token 级早退，LoopRPT 用强化预训练为潜在迭代步骤提供密集信用分配以改善早退策略。二者研究问题高度一致，且 LoopRPT 明确讨论 Ouro 等循环模型的动态早退不稳定与信用分配问题，与 AdaPonderLM 的动机直接对应。

## 2603.02193 → 2604.18839 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2603.02193|Symbol-Equivariant Recurrent Reasoning Models]]
- 目标：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 理由：两篇论文都针对HRM/TRM式循环推理模型在ARC-AGI等结构化推理任务上的局限提出改进：SE-RRM通过符号等变架构提升样本效率与泛化，DRM通过扩散式目标损坏与多步递归去噪改进训练轨迹。二者共享“如何改进循环推理模型在ARC-AGI上的表现”这一研究问题，但方法路径不同。

## 2603.02193 → 2610.10996 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2603.02193|Symbol-Equivariant Recurrent Reasoning Models]]
- 目标：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 理由：两篇论文都研究循环潜推理模型在数独、迷宫等结构化任务上的预测稳定性/泛化问题：SE-RRM 关注 RRM 因缺少符号等变性而样本效率低、难以泛化；ImR 关注潜状态不收敛到不动点时预测随循环深度不稳定。二者都以 HRM/TRM 式循环推理为背景，并都在 Sudoku-Extreme 类任务上评估，研究问题高度一致。

## 2603.02193 → 2610.15106 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2603.02193|Symbol-Equivariant Recurrent Reasoning Models]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：SE-RRM 与 RELAGRAM 都基于 TRM 式潜递归：维护答案状态 y 与工作区/推理状态 z，用同一网络反复精化，并采用深度监督与状态 detach；SE-RRM 在符号等变层上实例化该机制，RELAGRAM 在边 token 上实例化。

## 2603.29057 → 2608.29376 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2603.29057|LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：LA-Sign 与 TRM-AR 都采用共享参数块递归复用（循环深度）来增加有效深度而不增加参数，并都以参数匹配/深度匹配的对照来论证循环的收益；机制具体一致，故判为 uses_same_mechanism。

## 2604.09168 → 2605.26733 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 目标：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 理由：两篇论文都研究循环Transformer在推理时改变循环次数（任意时/测试时深度扩展）时的质量与稳定性问题：ELT关注中间循环表示不可解释、难以在较少循环时保持质量，并提出循环内自蒸馏；STARS关注循环语言模型在测试时增加深度时性能崩溃，并从动力系统角度提出稳定化训练。研究问题高度一致。

## 2604.09168 → 2611.30844 · `shares_bottleneck` · 0.84

- 来源：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 目标：[[Papers/2611.30844|DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers]]
- 理由：两篇论文都针对循环扩散 Transformer 的深度分配问题：ELT 指出循环中间表示不可解释、难以在较少循环时保持质量，DyLoMo-DiT 指出循环扩散 Transformer 保留稠密 FFN、参数与计算绑定且各噪声水平深度一致。二者共享“循环深度/参数与计算耦合、需按条件分配循环次数”的具体瓶颈，但方法路线不同（自蒸馏弹性推理 vs 噪声依赖循环+MoE），故不判为 extends 或 addresses_same_problem。

## 2604.12946 → 2605.23872 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：两篇论文都直接处理循环 Transformer 的稳定性/有效性问题：Parcae 通过谱范数约束和 LTI 门控稳定循环训练，并指出朴素循环会不稳定；2605.23872 明确指出朴素循环会使迭代离开训练分布并导致性能崩溃，进而提出阻尼子步迭代。二者共享“循环 Transformer 的迭代稳定性”这一高度一致的研究问题。

## 2604.14442 → 2606.03741 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 目标：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 理由：两篇论文都研究共享权重快慢层级循环（HRM 式）在语言建模/潜在推理中的内部结构与协调问题：2604.14442 考察层级结构是否优于平坦迭代，2606.03741 考察快慢层之间如何通过子目标持久性实现显式协调。研究问题高度一致。

## 2604.18839 → 2606.03741 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 目标：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 理由：两篇论文都研究循环/潜在推理架构中的多步隐藏状态更新与承诺问题：DRM 关注从损坏目标出发的多步递归去噪轨迹，Subgoal-Augmented HRM 关注子目标持久性对层次化潜在推理的影响；核心问题高度一致。

## 2604.21106 → 2611.31513 · `shares_bottleneck` · 0.84

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2611.31513|How to build and train your recurrent-depth model: A fixed-point perspective]]
- 理由：两篇论文都聚焦循环深度 Transformer 的截断反向传播（TBPTT）这一具体机制：前者把截断反向传播作为案例研究，测量其使循环等价指数 φ 从 0.46 降至 0.38；后者以截断反向传播为何可行、潜状态为何不漂移为核心问题，并证明输入注入等价于 Halpern 迭代从而给出收敛保证。二者共享同一瓶颈/机制。

## 2605.09165 → 2511.08577 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 理由：两篇论文都研究循环 Transformer 的计算效率与表达能力问题：TaH 关注均匀迭代导致的过度思考与计算浪费，并通过选择性迭代和早退改善；2605.09165 关注稠密循环层的表达瓶颈及循环边界作为早退点。二者共享“循环模型需按 token/深度自适应分配计算”的核心问题，且 2605.09165 在 Related Work 中讨论了 Mixture of Recursions 等 token 级递归深度方法。

## 2605.09165 → 2610.00673 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 理由：两篇论文都关注循环语言模型在固定计算下的扩展性与训练配方问题：前者研究稠密循环层表达瓶颈及 MoE 稀疏化，后者研究更便宜的循环训练配方与稠密到循环的转换，并都在受控计算预算下与稠密基线比较。

## 2605.18797 → 2607.27656 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都针对循环 Transformer 在共享块反复应用时的训练/推理稳定性与一致性问题。FLT 诊断梯度振荡和残差爆炸并做无参数架构修改；SCSE 针对加性注入循环中共享转换在输入条件参考点产生非零更新的“源驱动自由度”问题，提出锚点不变性。两者研究问题高度一致：如何让共享循环块在多次循环下保持稳定、一致的动态。

## 2605.18797 → 2612.12433 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 目标：[[Papers/2612.12433|Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers]]
- 理由：两篇论文都聚焦循环 Transformer 的循环次数扩展问题：前者诊断高循环次数下的训练不稳定并提出稳定化修改，后者分析循环何时真正扩展表达能力以及冻结 KV 缓存何时成为瓶颈。二者共同研究循环深度增加时的有效性与限制，问题高度一致。

## 2605.19705 → 2607.11116 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 目标：[[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 理由：两篇论文都直接研究深度均衡模型（DEQ）的不动点求解行为：i-DEQ 关注 DEQ 训练不稳定与求解成本高，并引入惯性/重启来稳定和加速不动点求解；2607.11116 则诊断 DEQ 的不动点求解退化为复制初始化（惰性恒等坍缩），并分析求解器迭代与计算是否真正发生。二者共享高度一致的研究问题——DEQ 的不动点求解是否有效、稳定。

## 2605.20670 → 2608.03624 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都针对循环 Transformer 的循环迭代质量与效率问题：LT2 通过替换注意力降低循环成本并增强循环协同，LOOPMTP 通过 MTP 软对齐缓解循环中的潜在过度思考与未分化计算，均旨在提升循环 Transformer 的有效深度利用。

## 2605.26733 → 2611.29171 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 目标：[[Papers/2611.29171|What Makes Recurrence Generalize Across Lengths?]]
- 理由：两篇论文都研究循环 Transformer 在超出训练深度/长度时的外推能力：STARS 从动力系统视角诊断循环语言模型测试时深度扩展的性能崩溃并加以稳定，2611.29171 在受控状态追踪任务上系统考察循环 Transformer 的长度泛化条件。二者共享“循环计算能否在训练范围之外可靠外推”这一研究问题。

## 2605.26733 → 2311.12424 · `extends` · 0.84

- 来源：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 目标：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 理由：STARS 明确以循环 Transformer 的固定点/迭代计算传统为背景，将循环 LM 的推理视为收敛到稳定有效固定点的动态过程，并引入 Jacobian 谱半径正则化来保证该固定点的渐近稳定性。这直接沿用并扩展了早期循环 Transformer 工作（输入注入、不动点迭代）的核心思想，从经验验证推进到动力系统稳定性分析。

## 2605.30757 → 2608.26556 · `shares_bottleneck` · 0.84

- 来源：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都研究循环 Transformer 的测试时计算成本/能力由什么决定。2605.30757 指出压缩循环的推理能力受持久循环状态大小（记忆预算）限制，而非循环步数；2608.26556 则表明测试时计算缩放由循环动力学相（如 fold 相）决定，而非仅由架构或任务决定。两者共同挑战“增加循环步数即可提升推理”的直觉，并识别出不同的瓶颈资源（记忆预算 vs. 动力学相），但都指向循环推理的测试时计算受限于非步数的结构性因素。

## 2606.03287 → 2608.08113 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都采用“冻结/固定语义锚 + 轻量可训练递归块迭代精炼潜在状态”的具体机制：BA-T 用单层可复用 Transformer 层在隐式 token 空间迭代更新相机与几何 token；ReLIT 用冻结 TinyLlama 骨干提供语义锚 x，再由轻量递归块迭代精炼潜在思考状态 z。二者共享可辨识的“锚定语义 + 权重共享递归精炼”机制。

## 2606.04438 → 2609.40316 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 目标：[[Papers/2609.40316|Scaling Laws for Looped Mixture of Experts]]
- 理由：两篇论文都研究循环 MoE 架构在匹配参数/计算预算下的有效性与扩展行为：LoopMoE 在严格匹配总参数、每 token FLOPs 与激活子层比例下比较循环 MoE 与 Vanilla MoE；Loop Scaling Laws 则联合建模循环次数与 MoE 稀疏度的缩放律，并比较循环 MoE 与非循环 MoE。二者共享“循环+稀疏如何带来有效容量增益”的核心问题。

## 2606.06245 → 2610.33288 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 目标：[[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 理由：两篇论文都在 VLA/机器人控制策略中采用“权重共享的循环潜状态精炼”机制：2606.06245 对 M 个潜在假设用共享细化算子 F_theta 做 K 步残差更新；2610.33288 用单个共享 Transformer 块 Uθ 递归精炼高/低层潜状态。二者共享“共享权重循环精炼潜状态”这一具体机制，但前者强调多路径假设与软聚合，后者强调跨控制步持久 carry，故为 uses_same_mechanism。

## 2606.14498 → 2609.02982 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]
- 目标：[[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]
- 理由：两文都把预测建模为学习一个单步更新算子并求其不动点：HamEvo 学习 SCF 单步更新算子并用 Anderson 加速求不动点，equation recast 学习规范逆算子并用不动点迭代求解目标参数。

## 2606.24898 → 2611.28808 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2606.24898|Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇论文都追问循环 Transformer 中“逐循环监督/读出接口”如何决定中间循环状态的可读性与可监督性：2606.24898 指出逐循环交叉熵只控制读出暴露的变量（尺度盲点），2611.28808 则测量存储事实在各循环深度的可读性并发现逐循环监督配合深度专用读出可使首轮即可读。二者研究问题高度一致。

## 2606.26488 → 2605.20613 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 目标：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 理由：两文都关注递归推理模型（TRM/HRM 家族）的实际部署与效率：前者研究边缘压缩下递归推理的精度保持，后者研究小预算高效预训练，共同问题是递归模型在资源受限条件下的可用性。

## 2606.26488 → 2610.33288 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 目标：[[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 理由：两文都围绕 TRM 式递归潜状态精炼机制：TRM 用单个共享网络反复精炼潜状态并跨步携带 carry；TRP 明确沿用 TRM 的共享块递归精炼与截断梯度方案，并把 carry 跨控制步持久化。共享的是有辨识度的具体机制而非宽泛的“循环”。

## 2606.29983 → 2608.09444 · `shares_bottleneck` · 0.84

- 来源：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都聚焦循环语言模型在推理时循环深度可变所带来的核心困难：2606.29983 指出推理时循环次数敏感且训练停止调度决定计算轨迹选择，2608.09444 指出每 token 循环次数不同导致标准批处理失效、需要深度感知调度。二者共享“循环深度可变导致推理/训练不稳定或低效”这一瓶颈。

## 2607.00341 → 2608.04879 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇论文都研究循环/权重共享Transformer架构的泛化与效率问题：DiscoLoop 探究循环Transformer在多跳推理中泛化不完美的原因并提出架构改进；bViT 研究单块循环ViT在匹配FLOPs或参数内存时的精度-参数权衡及外推鲁棒性。两者共享“循环深度与参数共享如何影响泛化/效率”的核心研究问题。

## 2607.00341 → 2612.03418 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 目标：[[Papers/2612.03418|LoopD: Diffusion Drafting for Looped Language Models]]
- 理由：两篇论文都针对循环 Transformer 的固有缺陷提出架构改进：DiscoLoop 指出循环 Transformer 泛化不完美并引入离散嵌入通道，LoopD 指出循环 Transformer 解码延迟高并引入浅层循环扩散草稿器。二者共享“循环 Transformer 的循环机制如何改进”这一研究问题，但具体缺陷与任务不同，故置信度中等。

## 2607.00774 → 2610.22796 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2607.00774|Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都采用共享 Transformer 块在深度上重复应用的循环 Transformer 机制，并都引入 token 级路由/混合权重来组合或选择不同递归步的表示；SoftMoR 的软混合权重与因果潜工作区的槽读取权重在机制层面高度相似。

## 2607.10541 → 2602.05999 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 目标：[[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 理由：两文都针对“单次前向固定计算、无法按难度迭代精炼表示”这一核心问题，并都采用共享递归模块在潜在空间反复更新状态、以固定参数换取可变计算。RecRec 明确批评固定深度架构不能递归精炼共享全局状态，与 2602.05999 对静态策略/固定计算的批评高度一致，研究问题高度重合。

## 2607.10681 → 2608.26556 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2607.10681|LayerNorm as Implicit Gain Control in Looped Transformers]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都研究循环 Transformer 的推理动力学：前者分析 pre-LayerNorm 循环的稳定性（谱半径、非正规雅可比、收缩），后者分析推理计算时间由定点结构与分岔（fold、Neimark–Sacker）决定。二者共享'循环迭代的收敛/稳定性动力学决定行为'这一核心问题，且后者明确引用并对比前者的非沉降轨迹发现。

## 2607.13491 → 2605.16048 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 目标：[[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 理由：两篇论文都研究“深度循环/参数共享”这一具体机制在不同模型族中的训练与效果问题：Looped SSM 首次将深度循环引入 SSM 并分析共享块重复的归纳偏置，DeepLoop 分析循环 Transformer 中共享参数被多次访问导致的残差缩放稳定性问题。二者共享同一核心问题——共享参数跨深度重复使用时的训练行为与稳定性，而非仅同属循环主题。

## 2607.13491 → 2611.30581 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 目标：[[Papers/2611.30581|A Pipeline-Parallel System for Depth-Recurrent Models]]
- 理由：两篇论文都关注深度循环 Transformer 在共享参数被多次访问时的训练问题：DeepLoop 从残差缩放稳定性角度修正循环访问带来的梯度相关性，Loop-PP 从流水线并行系统角度处理共享块跨阶段重复访问与循环反馈；共同问题是循环模型训练中共享参数多次访问带来的系统/优化挑战。

## 2607.16237 → 2603.02193 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2607.16237|Quantizing Recursive Reasoning Models]]
- 目标：[[Papers/2603.02193|Symbol-Equivariant Recurrent Reasoning Models]]
- 理由：两篇论文都研究HRM/TRM式权重共享递归推理模型在Sudoku与ARC-AGI上的行为与改进；前者分析低比特量化下的轨迹漂移，后者通过符号等变架构提升泛化，问题对象和基准高度一致。

## 2607.18618 → 2608.29376 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都研究循环/递归权重共享架构在具体生成任务上的实际效用，并都质疑单检查点或教师强制指标能否代表自由生成质量：LatentMT 考察循环深度对翻译质量的影响，TRM-AR 考察递归模型在代码自由生成中的优势是否随训练轨迹保持。

## 2607.20519 → 2607.27656 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究循环Transformer在训练与外推深度上的轨迹/状态演化问题：前者从轨迹-读出视角诊断自适应深度，指出共享循环块需管理整个隐藏状态轨迹；后者提出源中心状态演化以控制共享转换在输入条件参考点的响应，改善深度外推。二者共享同一核心问题——共享循环块如何在整个循环深度轨迹上保持一致性。

## 2607.28989 → 2009.06211 · `extends` · 0.84

- 来源：[[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 目标：[[Papers/2009.06211|Implicit Graph Neural Networks]]
- 理由：SILVA 将隐式层的固定点更新显式分解为刺激、局部交互、全局交互、阻尼和读出，直接针对 IGNN 等隐式图模型将更新视为整体的做法进行结构化扩展。

## 2607.28989 → 2608.23725 · `transfers_idea_from` · 0.84

- 来源：[[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 目标：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 理由：目标论文明确将 SILVA 的集体矩阵 Γ 特化纳入其响应重整化框架，并讨论其奇异值修改的适用条件，表明目标论文借鉴并扩展了源论文的 SILVA 结构化隐式层思想。源论文提出 SILVA 将固定点更新分解为刺激、局部交互、全局交互和阻尼；目标论文在方法中专门讨论 SILVA 特化，说明存在明确的思想传递与沿用。

## 2608.02870 → 2611.31154 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2608.02870|Maglev: Sliding Recurrent Memory]]
- 目标：[[Papers/2611.31154|Attention Latent Feedback]]
- 理由：两篇论文都采用两遍并行训练（prefiller/decoder 或 Jacobi 两遍）来训练跨位置反馈，并在推理时以单遍解码缓存前一位置状态；Maglev 的循环 K/V 注入与 ALF 的跨位置注意力读取共享“前一位置状态经注意力注入当前计算”的具体机制。

## 2608.04879 → 2608.26973 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都研究在参数受限或数据受限场景下，通过循环/递归共享Transformer块来解耦参数与计算深度，并评估其相对于标准独立参数化深度的优劣。源论文在视觉任务上受控比较循环与独立深度，目标论文在有限数据语言预训练中研究递归权重共享的扩展优势，核心问题高度一致。

## 2608.08113 → 2608.29376 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都研究递归/循环Transformer在自然语言任务上的实际收益与评估方式：2608.08113将递归块嵌入冻结LLM做潜在推理，2608.29376系统评估递归模型TRM-AR在自然语言到代码生成中相对参数/深度匹配基线的优势是否在自由生成和训练轨迹中保持。二者共同关注递归深度能否替代参数宽度、以及如何可靠评估递归模型。

## 2608.09444 → 2612.14712 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2612.14712|Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model]]
- 理由：两篇论文都针对循环语言模型中“每个 token 需要不同循环次数”的自适应深度推理问题：2608.09444 解决不同循环次数导致标准批处理失效的推理调度问题，2612.14712 解决带退出头的自适应深度模型训练目标与混合似然不一致的问题。二者研究问题高度一致，均围绕循环 LM 的 token 级自适应深度。

## 2608.09888 → 2611.28575 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 目标：[[Papers/2611.28575|LoopSight: Looped Vision Transformers with Gated Prediction Memory]]
- 理由：两篇论文都在 ARC-AGI 上研究循环潜在推理模型如何从演示中学习未见变换并提升准确率：BDH-CQ 将上下文学习与循环潜在推理结合，LoopSight 改进循环视觉 Transformer 的读出稳定性；二者共享“循环潜在计算用于 ARC 抽象推理”的研究问题。

## 2608.11233 → 2610.26030 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 目标：[[Papers/2610.26030|Truncate or Not? A Scaling Study of Looped Transformers with Truncated Backpropagation]]
- 理由：两篇都研究循环深度 Transformer 的循环机制与深度外推/缩放，前者关注将预训练模型改造为循环深度系统并刻画外推边界，后者关注前向与反向循环数的联合缩放律，研究问题高度一致。

## 2608.11233 → 2610.41720 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 目标：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 理由：两篇论文都聚焦同一核心问题：如何让预训练/稠密 Transformer 通过权重共享的循环块获得额外迭代计算，同时控制参数与训练成本。前者研究将预训练稠密模型改造为循环深度系统并评估参数预算，后者研究在参数、token 与训练 FLOPs 均匹配稠密基线的条件下训练循环模型。研究问题高度一致。

## 2608.18171 → universal-speech-transformer · `addresses_same_problem` · 0.84

- 来源：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都研究循环/共享块 Transformer 的额外迭代计算是否带来收益：前者在组合式工具调用中检验循环深度与自适应推理，后者在语音识别中检验逐时间步动态深度。共同问题是循环深度/迭代计算对任务性能的作用，但应用领域不同，故置信度略低。

## 2608.20524 → 2611.14947 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2608.20524|Frozen CLIP Priors for Robust Self-Supervised Poisson Inverse Problems]]
- 目标：[[Papers/2611.14947|One Block Is Enough: LoopMR for Accelerated MRI Reconstruction]]
- 理由：两篇论文都采用展开式迭代重建架构：将优化迭代展开为有限深度网络，并在每次迭代中复用共享模块（LoopMR 复用同一 Restormer 块，本文展开 ADMM 并复用冻结 CLIP 先验解码器），同时把数据一致性步骤与先验/正则化步骤解耦。

## 2609.03216 → 2610.05109 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2609.03216|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]]
- 目标：[[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 理由：两篇论文都采用参数共享的循环/迭代执行机制：ProgResViT 让同一 ViT 主干的所有块在多个渐进轮次中重复执行，LoopMoEVR 让同一组 LoopLayer 在多次迭代中重复执行；共享主干跨轮/跨迭代复用是二者可辨识的具体机制。

## 2609.03379 → 2610.21323 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.03379|RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory]]
- 目标：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 理由：两篇论文研究高度一致的问题：在冻结的预训练骨干上加入权重共享的循环/迭代计算以增加有效深度，并用自适应停机按输入难度分配计算量。RecurTrace 在冻结 Qwen3 中段循环块上做序列级停机；AdaLoop 在冻结视觉编码器上循环复用层并用答案稳定性停止。

## 2609.03379 → 2611.07736 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.03379|RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory]]
- 目标：[[Papers/2611.07736|Extending Reasoning in Typed Decision Models via Looping]]
- 理由：两篇论文都针对“在冻结或预训练模型的中段权重绑定循环块上增加隐空间循环深度，并按输入自适应选择循环次数”的问题：RecurTrace 用 Loop Memory Attention 与 oracle 蒸馏停机头，RELOAD 用阻尼欧拉循环与请求级控制器。研究问题高度一致，且都强调不增加参数、按难度分配测试时计算。

## 2609.03807 → 2611.29843 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2609.03807|Free Pause Tokens]]
- 目标：[[Papers/2611.29843|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]]
- 理由：两篇论文都在标准 Transformer 主残差流之外增加一条共享权重的并行/携带流，并让该流与主状态流交互：free pause 的预测流与状态流共享全部骨干权重、仅对状态流 key/value 形成 query；temporal residual 增加第二条跨 token 携带的残差流 B，每个子层读取两流加权和并写入两流。二者共享“额外残差/并行流 + 权重共享”的具体机制，但目标不同（下一词预测质量 vs 跨 token 潜在反馈），故不判为同一问题。

## 2609.05988 → 2611.12293 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.05988|DART: Distributional Adversarial Recurrent Training for Algorithm Learning]]
- 目标：[[Papers/2611.12293|Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models]]
- 理由：两篇论文都关注循环推理模型在测试时迭代中的不稳定性与深度利用问题：DART 从解空间不平衡角度缓解困难输入上的迭代不稳定，2611.12293 指出更深循环可能丢失浅层正确答案、不同深度成功集合非嵌套；二者共享“循环深度迭代的稳定性与有效利用”问题。

## 2609.09691 → 2610.14456 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.09691|Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都关注循环 Transformer 在固定深度训练后继续展开时的行为与收益，一篇在 BabyLM 小模型上实证循环次数的影响，另一篇从理论上刻画训练后冻结块的外推窗口。

## 2609.11516 → 2610.34157 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2609.11516|LoopVAE: Recurrent Depth Across Scales for Visual Tokenization]]
- 目标：[[Papers/2610.34157|LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth]]
- 理由：两篇论文都采用“共享核心块 + 循环深度”的具体机制来解耦计算深度与参数量：LoopVAE 用同一组四块核心在多个空间尺度与循环步上重复执行，LoopGR 用共享解码器与共享轻量上下文更新器做分层循环；二者都明确以循环深度（recurrent depth）作为参数高效扩展手段。

## 2609.16665 → 2609.34218 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.16665|Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers]]
- 目标：[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]
- 理由：两文都针对循环语言模型中额外循环/共享更新在早期与后期循环位置效果不均的问题：2609.16665 分析单次循环更新对参考答案效用的方向与幅度，2609.34218 分析共享 LoRA 更新的后期循环偏置并提出循环级掩码。共同问题是循环深度上共享更新的有效性分布。

## 2609.16665 → 2610.22796 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.16665|Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 中共享块重复应用带来的信息传递问题：源论文分析单次循环更新对参考答案效用的影响并区分方向与幅度，目标论文指出连续轮次之间缺少专门状态让各位置交换因果前缀摘要，并引入因果潜工作区。二者共享“共享深度细化中轮次间信息如何组织”的研究问题，且目标论文的对照架构包含锚定共享循环，与源论文分析的循环更新机制直接相关。

## 2609.19107 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.19107|How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都聚焦循环语言模型（looped transformer）的循环深度/不动点行为及其计算效率：2609.19107 研究循环深度与模型增长对缩放指数的影响，目标论文研究循环状态接近不动点时如何削减训练、解码、预填充与 RL 的循环成本，研究问题高度一致。

## 2609.19818 → 2610.10625 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]]
- 目标：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 理由：两篇论文都在冻结的预训练骨干上通过轻量、参数高效的门控/桥接模块实现受控循环精炼：CoReLoop 用 LoopBridge 与 UpdateGate 在冻结 SSL 编码器上做循环精炼，SafeBridge 用选择性门控状态桥与深度特定调制在循环语言模型上跨深度注入状态。二者共享“冻结骨干 + 轻量门控状态桥接/调制”这一有辨识度的具体机制，且双方证据明确。

## 2609.19934 → 2612.15632 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.19934|Beyond Depth Truncation: Controlled Evaluation of Depth Utilization in Recursive Language Models]]
- 目标：[[Papers/2612.15632|When Do Two Hops Suffice? Learning Reusable Composition in Looped Transformers]]
- 理由：两文都针对深度循环/递归Transformer在推理时深度截断或超出训练深度后的行为与评估问题：前者审计深度截断评估指标混淆了哪些因素，后者研究浅层监督下循环Transformer越过训练深度即崩溃的机制与修复，问题高度一致。

## 2609.20623 → 2610.38951 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]
- 目标：[[Papers/2610.38951|GradSplat: Gradients Inside the Forward Pass for Feed-Forward 3D Gaussian Splatting]]
- 理由：两篇论文都针对前馈 3DGS 预测的高斯在推理时存在冗余或误差、需要在不重训骨干的情况下进行后处理/循环精修的问题。PhGS 用重要性剪枝加循环精修，GradSplat 用梯度条件循环更新，研究问题高度一致。

## 2609.21870 → 2111.05297 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 目标：[[Papers/2111.05297|Sliced Recursive Transformer]]
- 理由：两篇论文都聚焦参数高效模型在少样本/数据受限下的泛化与表示利用问题：SReT 问如何在不增大模型规模下提升参数利用率，NCA 论文问参数高效模型在少样本下如何避免记忆并学习可泛化抽象。

## 2609.23033 → 2609.34538 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]
- 目标：[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的自推测解码加速：WFD 用波前批量融合草稿与验证，DAS 研究草稿应读取已验证前缀的哪个循环深度表示。二者共享同一核心问题——循环模型逐 token 串行循环导致解码延迟，且都通过浅层草稿加全深度验证来摊销成本。

## 2609.23033 → 2610.22796 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环/共享块 Transformer 的推理与信息流问题：WFD 关注循环模型解码时跨递归深度的批量并行与 KV 流量，Causal Latent Workspaces 关注共享深度细化中轮次之间缺少专门状态交换因果前缀摘要。二者共享“循环深度细化内部的信息组织与计算效率”这一研究问题，且都以共享块循环 Transformer 为对象。

## 2609.24042 → 2204.08442 · `extends` · 0.84

- 来源：[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 目标：[[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 理由：Q-DEQ 在相关工作里明确引用 Bai et al. 的光流 DEQ 工作（2204.08442）作为共享计算模块跨任务有效的证据，并在此基础上把 DEQ 前向求解的 Anderson 系数搜索改写为局部 QUBO 离散优化并加入 W8A8 量化，属于对 DEQ 求解器层面的后续扩展。

## 2609.26487 → 2610.10996 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.26487|When Recursive Models Finish Computing]]
- 目标：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 理由：两篇论文都关注循环潜推理模型在多次更新后潜状态不收敛/继续变化所导致的预测不稳定问题：2609.26487 研究完成计算前后递归状态如何变化、输出正确是否意味着内部稳定；2610.10996 研究潜状态不收敛到不动点时如何保持预测稳定。问题核心一致，双方均有明确证据。

## 2609.27373 → 2611.40037 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.27373|Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models]]
- 目标：[[Papers/2611.40037|Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers]]
- 理由：两篇论文都针对循环深度语言模型推理中每个循环步重复执行完整自注意力的高成本问题：WISE 在后期复用已稳定的注意力路由支撑以降低路由成本，LoopAhead 通过早期 logits 草稿与块波前流水线并行推进多 token 以加速循环解码。研究问题同属循环 Transformer 推理效率瓶颈。

## 2609.29768 → 2610.42030 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]
- 目标：[[Papers/2610.42030|There Is No Free Loop: When Does Looping a Trained Model Pay for Its Inference Compute?]]
- 理由：两文都直接追问“循环/权重复用是否值得其代价”：前者在固定块调用预算下比较复用布局与参数效率，后者在等参数与等 FLOPs 双基线下检验事后加循环是否划算，研究问题高度一致。

## 2609.30277 → 2006.08591 · `extends` · 0.84

- 来源：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 目标：[[Papers/2006.08591|Monotone operator equilibrium networks]]
- 理由：SheafDEQ 明确把 MIGNN（即 monDEQ 的单调算子路线）列为既有隐式 GNN 的约束式构造之一，并指出其以强单调/正交参数化换取良定性、限制了可学习循环动力学；SheafDEQ 保留唯一均衡与收敛保证，但改用正性、尺度不变与次齐次性替代强单调约束，属于对同一问题的机制性扩展。

## 2609.31360 → 2610.08830 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.31360|Programs-of-Layers in LLMs through the Lens of Cortical Areas]]
- 目标：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 理由：两篇论文都针对“LLM 对所有输入使用固定深度前向传播、无法按输入难度分配计算”这一问题：2609.31360 复现 PoLar 的逐输入层程序搜索（跳过/重复层块），2610.08830 用逐 token 自适应递归深度替代固定层数。研究问题高度一致：如何在不改变预训练模型架构的前提下，按输入动态路由计算深度。

## 2609.33306 → 2612.09015 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]]
- 目标：[[Papers/2612.09015|JELLO: Learning to Loop Diffusion Transformers for Reward Alignment]]
- 理由：两篇论文都针对“预训练 Transformer 的循环复用”这一具体问题：LoopTrack 用共享参数循环块替代逐块独立参数以降低跟踪器参数开销，JELLO 则指出预训练 DiT 权重未必适合重复执行、需联合学习循环调度与权重适配，二者共同关注循环块在预训练模型上的有效部署。

## 2609.34488 → 2609.36108 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]
- 目标：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 理由：两文都针对循环/权重共享模型在固定训练深度下缺乏深度弹性的问题：FlexLoop 发现循环 RL 策略存在深度特化并做后训练弹性化，LoopICL 则用循环 Transformer 在推理时以循环次数换精度并配早退门；研究问题高度一致（循环深度与计算预算的解耦），但领域不同（RL vs 表格 ICL），故置信度略低于 0.85。

## 2609.34585 → 2610.26747 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]
- 目标：[[Papers/2610.26747|recAMPLIFY: Large-Scale Pretraining of Recursive Protein Language Models]]
- 理由：两篇论文都以权重共享的递归 Transformer 核心作为骨干，通过重复应用同一块在潜状态上迭代来扩展测试时计算，并都涉及自适应停机/深度分配。TRM4CO 用 Tiny Recursive Model 的共享块循环更新潜状态与答案状态；recAMPLIFY 将 AMPLIFY 编码器拆为权重共享递归核心并加 Gated Mixture Recurrence 自适应停机。共享机制具体且有辨识度。

## 2609.35274 → implicitly-defined-neural-networks-for-sequence-labeling · `extends` · 0.84

- 来源：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：INN 用隐式方程组求解序列隐藏状态，本质是追求唯一不动点的隐式定义网络；2609.35274 明确以“唯一平衡点/适定性”路线为对照，证明压缩型唯一平衡点算子无法表示集合值解，并构造多吸引子循环 GNN 突破该限制。这是对隐式平衡点建模范式的明确理论扩展与对比。

## 2609.35748 → 2610.00673 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.35748|Improving Test-Time Scaling with Adaptive Looped Transformers]]
- 目标：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 理由：两篇论文都研究循环语言模型在测试时/训练时的有效深度与计算分配问题：TaH2 关注循环模型在测试时缩放中的准确率–算力斜率，LoopLM 配方关注循环模型训练稳定性、退出机制与循环收益的受控评估。

## 2609.35748 → 1603.08983 · `transfers_idea_from` · 0.84

- 来源：[[Papers/2609.35748|Improving Test-Time Scaling with Adaptive Looped Transformers]]
- 目标：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 理由：TaH2 的逐 token 迭代决策器与停止机制明确承接 ACT 的“按输入难度自适应决定计算步数”思想：ACT 用 sigmoid 终止单元与时间惩罚学习可变步数，TaH2 用学习式决策器与前瞻深度监督决定循环深度。二者共享自适应计算/停止这一具体机制脉络。

## 2609.36636 → 2610.22075 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.36636|What Makes Recurrence Effective in Looped Language Models?]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都研究循环深度作为测试时算力扩展手段的有效性：源文考察循环语言模型在训练视界之外的额外循环能否提升推理，目标文考察循环 VLM 的测试时深度稳定性与扩展。二者共享同一问题——循环深度在推理时能否带来可扩展的收益。

## 2609.37432 → 2610.23353 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2609.37432|Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：Looped Actor 与 RTSM 都采用权重共享的循环精化模块反复更新潜状态，并保留学习式停机/深监督训练配方；RTSM 明确以 TRM 式递归精化为骨架，Looped Actor 以 FPRM 为骨架，二者共享“共享块迭代精化 + 停机”的具体机制。

## 2609.38426 → 2610.15106 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：两篇论文都采用“共享同一组 Transformer 块反复执行、在循环间传递潜状态”的循环深度机制，而非堆叠独立层；LoopVL 的 L/H 模块循环与 RELAGRAM 的边 token 递归块在机制层面同属循环 Transformer 潜状态迭代。

## 2609.39892 → 2610.40325 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]
- 目标：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 理由：两篇论文都研究循环 Transformer 中“循环是否真的带来可复用计算”这一核心问题：前者追问权重共享是否意味着每个循环执行相同操作，后者系统比较不同循环设计在参数、训练算力与推理效率约束下的收益与饱和/反转。二者共享同一研究问题域，但方法路径不同。

## 2609.40305 → 2611.36567 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2609.40305|Looped Diffusion Transformer]]
- 目标：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 理由：两篇论文都研究循环 Transformer 在固定参数下以重复共享块增加计算深度的有效训练与缩放问题：Looped-DiT 诊断朴素循环不稳定并引入深监督与自调制注意力，Loo-P 研究循环次数与唯一深度变化时的残差缩放与超参数迁移，问题高度一致。

## 2610.00673 → 2609.36108 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 目标：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 理由：两篇论文都针对循环/共享块 Transformer 的训练稳定性与循环深度利用问题：LoopICL 研究循环次数采样、残差缩放与早退门，2610.00673 研究循环语言模型的退出门坍缩、深度固定与平滑退出损失，研究问题高度一致。

## 2610.00673 → 2610.09013 · `supports` · 0.84

- 来源：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 目标：[[Papers/2610.09013|Enabling Dynamic Computation in Looped LMs]]
- 理由：2610.09013 针对 Ouro 式循环 LM 的早退与 KV 缓存问题，依赖 Ouro 训练出的退出门控；2610.00673 给出更便宜的两阶段训练配方并分析退出门坍缩与恢复条件，为 2610.09013 所依赖的循环骨干提供可复现的训练基础，属于支持关系。

## 2610.01153 → 2610.35544 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]
- 目标：[[Papers/2610.35544|StateLoop: Persistent State for Looped Transformers]]
- 理由：两篇论文都针对循环 Transformer 深层循环时隐藏状态不稳定、早期信息难以跨迭代保留的问题：LOOM 用残差缩放、嵌入重注入与 Looping Residual 稳定深层循环，StateLoop 引入跨迭代门控持久状态以显式保留早期信息。研究问题高度一致。

## 2610.04198 → 2610.32246 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.04198|ALoDLM: Adaptively Looped Diffusion Language Models]]
- 目标：[[Papers/2610.32246|Do Halting Heads Really Save Compute in Looped Language Models?]]
- 理由：两篇论文都研究循环/递归深度模型中逐token自适应退出与计算分配：ALoDLM在扩散语言模型内用ExitGate学习逐token退出深度，后者系统测量循环语言模型中停止头的实际节省与批处理成本。二者共享“逐token提前退出能否真正节省计算”的核心问题，但前者提出新方法，后者做测量与诊断。

## 2610.05538 → 2611.30844 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.05538|LiFT: Loop Flow Transformers]]
- 目标：[[Papers/2611.30844|DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers]]
- 理由：两篇论文都研究循环扩散 Transformer 中参数、计算与深度解耦的问题：LiFT 通过共享循环 core 与深度条件化让训练深度之外的循环继续提升生成质量，DyLoMo-DiT 通过权重共享循环与按噪声水平分配循环次数解耦参数、计算与深度，研究问题高度一致。

## 2610.05538 → 2610.19552 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2610.05538|LiFT: Loop Flow Transformers]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两篇论文都采用 prelude–recurrent core–coda 的循环 Transformer 布局，并共享两个有辨识度的具体机制：从对数正态泊松分布采样循环次数，以及截断的随时间反向传播（TBPTT）。LiFT 的 prelude–core–coda 分解与 TTF 的循环块结构一致，且 TTF 明确引用 Geiping et al. 的 log-normal Poisson 深度采样与 TBPTT 训练配方。

## 2610.06949 → 2610.08830 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 目标：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 理由：两篇论文都针对多模态大模型中固定计算深度的问题，主张按输入或 token 的复杂度自适应分配递归深度；AdaLoop 用问题条件化停机单元，MoR-MLLM 用逐 token 专家选择路由。研究问题高度一致。

## 2610.06949 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都采用“共享参数循环模块 + 输入条件化动态深度分配”的具体机制：AdaLoop 用权重共享的循环潜变量块并以停机单元自适应决定迭代次数；Edge-RecViT 用共享隐藏层递归 Transformer 并以 EARR 为每个 token 预测递归深度。机制具有可辨识的具体共性（共享权重迭代 + 动态深度），而非宽泛相似。

## 2610.07730 → 2610.10623 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.07730|SanSi: A Looped Typed Decision Model for System 1.5 Thinking]]
- 目标：[[Papers/2610.10623|Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models]]
- 理由：两篇论文都研究循环语言模型（Looped LM）的推理能力与后训练：SanSi 研究循环带来的准确率增益、代价与概率变化，LoopOPD 研究如何对 LoopLM 的中间循环进行有效后训练。二者共享“循环计算如何转化为推理能力”的核心问题，且都基于 Ouro 系列循环骨干。

## 2610.07730 → 2610.41825 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.07730|SanSi: A Looped Typed Decision Model for System 1.5 Thinking]]
- 目标：[[Papers/2610.41825|Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn]]
- 理由：两篇都以循环语言模型（Ouro 系列）为对象，关注循环带来的计算/缓存代价：SanSi 量化循环相对单次通过的准确率增益与 7.7 倍计算代价，2610.41825 研究循环模型 KV 缓存随循环深度线性增长时的量化误差与比特分配。二者共同聚焦循环深度模型的计算与存储成本问题，但一个侧重决策准确率、一个侧重缓存量化。

## 2610.08518 → 2609.21870 · `extends` · 0.84

- 来源：[[Papers/2610.08518|2D Spatial Reasoning with Adaptive Neural Cellular Automata]]
- 目标：[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 理由：后作以标准 NCA 为基线，指出其空间与时间不变的固定感知野限制长程依赖，并将更新规则扩展为输入依赖、空间与时间可变的可变形卷积感知；前作正是对 NCA 隐藏通道内部动力学与固定更新规则的分析，后作在此基础上改进感知模块。

## 2610.08830 → 2611.27823 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 目标：[[Papers/2611.27823|Mixture of Latent Recursions for Low-Rank Adaptation]]
- 理由：两者都采用权重共享的递归块加逐 token 自适应路由/停机来决定递归深度，属于有辨识度的具体机制共享；MoLR 还明确对比了 MoR 的 expert-choice 路由。

## 2610.09013 → 2612.14712 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.09013|Enabling Dynamic Computation in Looped LMs]]
- 目标：[[Papers/2612.14712|Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model]]
- 理由：两篇论文都针对循环语言模型中按 token 自适应分配循环深度的问题：前者解决早退无法真正节省计算与 KV 内存、退出分布趋同的问题，后者解决退出头训练目标与混合似然不一致导致退出分布退化的问题，研究问题高度一致。

## 2610.10625 → universal-speech-transformer · `applies_to` · 0.84

- 来源：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：SafeBridge 的深度特定调制与选择性状态桥接是面向循环/递归深度模型（LoopLM）的通用对齐技术，其相关工作报告 Universal Transformer 为循环深度语言模型的源头架构；Universal Speech Transformer 正是将 Universal Transformer 的逐时间步动态深度应用于语音识别。前者提供跨深度安全对齐方法，后者提供循环深度在语音域的实例，构成方法可应用到的关系，但非直接引用或沿用。

## 2610.12448 → 2610.41819 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.12448|One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts]]
- 目标：[[Papers/2610.41819|ElTab: Elastically Looped Tabular Transformers]]
- 理由：两篇论文都研究用单个共享循环块替代多层堆叠，并让同一模型在推理时按计算预算弹性改变循环深度；问题设定高度一致（视觉 ViT 与表格 Transformer 两个领域）。

## 2610.12582 → 2612.06316 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.12582|One Model to Loop Them All: Elastic Latent Recurrence for Language Models]]
- 目标：[[Papers/2612.06316|LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers]]
- 理由：两文都研究循环/共享块 Transformer 在推理时以循环次数作为计算旋钮、在单循环或较少循环下保持与非循环基线相当性能的问题；ELR 明确以 one-loop tax 为研究问题，LoopDrive 以循环替代深度堆叠且不牺牲性能为目标。

## 2610.14594 → 2610.23353 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两篇论文都采用“权重共享的递归精化模块反复作用于同一状态、并以深度监督/停止头控制迭代”的具体机制：SpikCTU 的共享 Continuous Thinking Unit 与 RTSM 的权重共享单状态精化（y←R_θ(y+X)）在机制层面高度一致，且双方证据均明确描述该共享递归更新。

## 2610.15106 → 2610.18649 · `transfers_idea_from` · 0.84

- 来源：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：RELAGRAM 明确把 TRM 的“维护解状态 y 与潜推理状态 z、反复用同一网络精修 z 再更新 y、配合深度监督与状态 detach”机制迁移到图组合优化（CVRP）的边 token 上；目标论文则把 TRM 的深监督、截断递归、自适应停机等机制迁移到消息传递网络。二者都以后作身份沿用 TRM 的具体训练/推理机制，构成可辨识的机制迁移。

## 2610.15106 → 2610.23036 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：RELAGRAM 与 2610.23036 都采用权重共享的循环核心，并在每次循环更新时把输入表示加回潜状态；RELAGRAM 的 z_t = F_θ(z_{t-1}+y_{t-1}+x) 与 2610.23036 的输入写入算子 D(z_t,v)=α⊙z_t+δ⊙W_in v 属于同一类持续输入注入机制。

## 2610.15218 → 2610.31633 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.15218|Running Fewer Loops Removes Refusal Behaviour in Recurrent-Depth Language Models]]
- 目标：[[Papers/2610.31633|BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing]]
- 理由：两文都研究循环深度语言模型在推理时改变循环次数所带来的后果与应对：前者测量降低循环数对安全行为的损害并提出随机循环训练修复，后者研究跨循环共享 KV-cache 时循环深度变化导致的质量退化并提出随机深度预训练加 BeNice! 后训练修复。核心问题高度一致——循环深度可变时如何保持模型行为。

## 2610.18127 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.18127|Monitoring latent reasoning in looped language models]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都研究循环语言模型每次迭代的潜在状态行为：前者用机制可解释性透镜检查迭代是否收敛、答案何时确定及噪声稳健性，后者以不动点解释并削减循环深度带来的训练、解码、预填充与 RL 成本，共享“循环状态是否收敛/不动点”这一核心问题。

## 2610.18649 → openreview-chaingpt · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都采用“权重共享的循环深度 + 自适应停机”这一具体组合：2610.18649 用三层嵌套循环（内层消息传递、外层 cycle 更新答案状态、深监督步）并配自适应停机；ChainGPT 用层间循环深度（递归推理核心迭代细化潜在状态）并配基于熵的早停。二者共享“重复应用共享块并在满足置信/稳定性条件时停止”的机制，而非仅同属递归 Transformer 主题。

## 2610.19552 → 2611.39477 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 目标：[[Papers/2611.39477|MoTA: Moment-Tilted Attention for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的迭代深度计算：前者从动力系统预测角度分析循环线性注意力与 DMD/Koopman 的等价并设计测试时预测框架，后者研究循环 Transformer 中下一轮注意力检索目标如何显式引导，均聚焦循环深度如何被有效利用。

## 2610.19768 → 2611.28808 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇论文都研究循环 Transformer 中隐藏状态随循环深度如何变得可读/可保持，并都使用逐循环读出（tuned lens/读出探针）与干预来区分“可读”与“可复用/因果使用”。2610.19768 关注答案首次可读后状态尚不可冻结复用，2611.28808 关注存储事实何时可读及中间实体表示的因果作用，问题高度一致。

## 2610.19975 → 2611.19827 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 目标：[[Papers/2611.19827|When Does Reusing Layers Help Multimodal Embeddings?]]
- 理由：两篇论文都研究循环 Transformer 中“额外循环访问是否真正带来收益”的问题：LatentLoop 在匹配预算下重新分配两次访问的算力并检验循环 MoE 的收益，后者系统检验在通用嵌入模型中额外循环层是否真正提升检索质量并区分“使用额外一遍”与“额外一遍提升模型”。二者共享“循环深度/额外访问的实际收益与公平比较”这一研究问题，双方证据明确。

## 2610.21323 → 2611.40542 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 目标：[[Papers/2611.40542|Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video]]
- 理由：两篇论文都研究在视觉-语言模型中用循环共享层在已有视觉证据上做多步推理，并都需要决定何时停止循环；AdaLoop 循环视觉编码器层并用答案稳定性停止，VLoop 循环问题 token 与潜槽并用 ALDER 学习停止，研究问题高度一致。

## 2610.24998 → 2610.41720 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.24998|Block Recursive Transformers for Structured Parameter Sharing]]
- 目标：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 理由：两篇论文都研究递归/循环 Transformer 的参数共享与执行深度组织：2610.24998 提出块级复用拓扑，2610.41720 提出中间块循环并在匹配训练 FLOPs 下训练循环模型，核心问题都是如何在共享参数下组织深度复用。

## 2610.26747 → 2611.07736 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2610.26747|recAMPLIFY: Large-Scale Pretraining of Recursive Protein Language Models]]
- 目标：[[Papers/2611.07736|Extending Reasoning in Typed Decision Models via Looping]]
- 理由：两文都在预训练Transformer的中间块上做权重共享循环，并用门控/阻尼更新控制每轮状态写入，以在不增加参数的情况下扩展测试时计算；recAMPLIFY的残差门控与RELOAD的阻尼欧拉更新共享“共享块+受控残差更新”的具体机制。

## 2610.27628 → 2610.32246 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.27628|PAR: Progress-Aligned Recurrence for Length Generalization in State Tracking]]
- 目标：[[Papers/2610.32246|Do Halting Heads Really Save Compute in Looped Language Models?]]
- 理由：两篇论文都研究循环语言模型在测试时增加迭代深度的问题：PAR 关注额外迭代能否帮助解决更长问题并引入学习式停止，后者系统测量停止头能否真正节省迭代计算，二者共享“循环深度与停止/迭代收益”这一核心问题。

## 2610.30066 → 2610.15218 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.30066|Looped Uniform Diffusion Language Models]]
- 目标：[[Papers/2610.15218|Running Fewer Loops Removes Refusal Behaviour in Recurrent-Depth Language Models]]
- 理由：两文都研究循环深度语言模型中循环次数作为推理时可控计算轴的问题：前者研究循环次数对 UDLM 训练/推理质量的影响，后者研究降低循环数对安全行为的影响，问题高度一致。

## 2610.30066 → 2611.26275 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.30066|Looped Uniform Diffusion Language Models]]
- 目标：[[Papers/2611.26275|dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement]]
- 理由：两篇论文都研究扩散语言模型中通过循环复用共享 Transformer 块来增加去噪器有效深度、提升预测质量与效率的问题；前者在 UDLM 中循环去噪器，后者在 LLaDA 中于提交前循环共享中间层。

## 2610.31421 → 2610.33517 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.31421|How Depth Growth and Looping Shape In-Context Learning in Language Models]]
- 目标：[[Papers/2610.33517|One Model, Two Paths: Balancing Single-Pass and Looped Performance in Language Models]]
- 理由：两文都研究循环Transformer在预训练语言模型中的行为与质量权衡：前者比较循环/深度增长模型的上下文学习获得与保持，后者研究循环路径与单次前向共享权重时的质量保持问题。

## 2610.31943 → 2611.06206 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.31943|Agreement rather than normalisation keeps depth reusable in looped language models]]
- 目标：[[Papers/2611.06206|Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining]]
- 理由：两文都追问循环深度在训练预算之外是否仍可复用、以及循环与堆叠深度在匹配计算下如何比较：前者直接检验超出训练循环预算的额外循环步是否可用，后者在匹配推理计算下比较循环模型与 48 层标准模型。研究问题高度一致。

## 2610.31943 → 2611.19446 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.31943|Agreement rather than normalisation keeps depth reusable in looped language models]]
- 目标：[[Papers/2611.19446|Architectures and KV Replay for Depth-Recurrent Language Models]]
- 理由：两篇论文都研究循环语言模型在推理时重复应用共享块所带来的问题：前者追问训练循环与推理循环拓扑一致性及循环边界归一化，后者追问跨循环迭代的 KV 状态共享与推理内存，均聚焦循环深度在推理阶段的可复用性与代价。

## 2610.33360 → 2611.36567 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.33360|LSTM-Style Looped Transformers with Shared KV Caches]]
- 目标：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 理由：两文都研究循环 Transformer 在参数共享/权重绑定下的训练与损失代价问题：前者研究共享 KV 缓存与权重绑定的损失代价，后者研究循环 Transformer 在匹配计算下的有效训练与参数—性能权衡，问题高度一致。

## 2610.34436 → 2611.34821 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.34436|Prefix Keys and Values Matter Late: RIPE Caching for Self-Speculative Decoding in Looped Language Models]]
- 目标：[[Papers/2611.34821|LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?]]
- 理由：两篇论文都在匹配预算下追问循环/参数重访本身是否带来真实收益，并都指出既有循环模型报告把重访与其他设计因素混在一起；2610.34436 检验最深平面 KV 共享的收益来源，2611.34821 检验参数重访本身的贡献，问题一致。

## 2610.34563 → 2610.40325 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.34563|Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks]]
- 目标：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 理由：两篇论文都研究 Transformer 块在深度方向循环复用（looped/recursive Transformer）的可行性与收益：前者考察 CLIP 编码器块循环复用能否保持可迁移能力，后者系统比较不同循环设计在参数、训练算力与推理效率约束下的收益。核心研究问题一致。

## 2610.38479 → 2612.00301 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.38479|Recurrent Bipartite Graph Neural Networks for QC-MDPC Error Decoding in McEliece Cryptosystems]]
- 目标：[[Papers/2612.00301|Recurrence Strikes Back: Efficient Neural Decoding Beyond Transformers]]
- 理由：两篇论文都研究 Tanner 图上的神经消息传递解码，并都强调以循环/迭代状态替代纯前馈展开、在共享参数下跨迭代求解约束；R-BGNN 用节点 GRU 记忆打破极限环，NSF 用稀疏循环约束求解器替代注意力原语。

## 2610.41819 → 2611.29171 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2610.41819|ElTab: Elastically Looped Tabular Transformers]]
- 目标：[[Papers/2611.29171|What Makes Recurrence Generalize Across Lengths?]]
- 理由：两篇都研究循环 Transformer 在推理时改变循环次数（早退/截断或超出训练长度）时性能如何退化或泛化：ElTab 训练中间循环可预测以支持弹性深度，本文系统考察循环深度外推的条件，核心问题一致。

## 2611.04137 → 2611.30205 · `shares_bottleneck` · 0.84

- 来源：[[Papers/2611.04137|LoopKV: Loop-Aware KV Cache Compression for Serving Looped Transformers]]
- 目标：[[Papers/2611.30205|PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency]]
- 理由：两文都针对循环语言模型每循环保留独立KV cache导致的KV读取/内存瓶颈：LoopKV通过逐单元量化与跨循环共享减少KV存储与读取字节，PackLoop指出并发解码成本由每循环KV读取行数主导并共享行。共享同一具体瓶颈。

## 2611.07211 → 2612.02451 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.07211|Not All Loops Cost the Same: Phase-Dependent Depth for Serving Looped Transformers]]
- 目标：[[Papers/2612.02451|Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers]]
- 理由：两篇论文都针对循环 Transformer 推理阶段的计算开销问题，提出免训练的服务/缓存方案：前者按预填充与解码阶段分配循环深度以提升吞吐，后者用循环更新量自适应决定预热并复用速度以加速 Looped-DiT 采样。二者共享“循环模型推理慢、需免训练加速”的问题，但机制不同，故不判为 uses_same_mechanism。

## 2611.08236 → 2611.36567 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.08236|Beyond Quadratic Attention: Separable Gaussian Operators for ODE Vision Transformers]]
- 目标：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 理由：两篇论文都研究循环 Transformer 在跨深度共享参数时的训练/推理行为与可扩展性：前者系统评估 SSoG 在循环与连续深度 Transformer 中的表现，后者研究循环 Transformer 在匹配计算下的有效训练与缩放，问题高度一致。

## 2611.09458 → 2611.03932 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.09458|Left-Right-Consistent Iterative Stereo Matching via Cross-Injection]]
- 目标：[[Papers/2611.03932|CoReMatch: Recurrent Continuous Coordinate Refinement for Real-Time Robotic Feature Matching]]
- 理由：两文都采用 RAFT 风格的卷积 GRU 迭代细化器作为核心机制：CoReMatch 用共享参数的循环 Transformer 更新连续坐标，Cross-Injection 在 RAFT 风格 GRU 细化阶段注入左右不一致性，共享可辨识的迭代细化机制。

## 2611.10822 → 2611.25595 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.10822|Learning When to Think: Adaptive Internal Computation for Reinforcement Learning]]
- 目标：[[Papers/2611.25595|LoopedWAM: Looped World Action Models for Elastic Inference]]
- 理由：两篇论文都研究迭代/循环计算中的自适应计算分配：AIC 学习每个状态停止细化的深度，LoopedWAM 通过弹性自蒸馏让单一检查点在不同动作深度与采样步数间切换，以在精度与计算成本间折中。

## 2611.12293 → 2611.40542 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.12293|Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models]]
- 目标：[[Papers/2611.40542|Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video]]
- 理由：两篇论文都研究循环深度模型在测试时如何决定“循环多少步/何时停止”的自适应计算分配问题：2611.12293 质疑单深度停止视角，提出跨深度预算组合分配；2611.40542 用 ALDER 学习何时停止循环。二者共享“循环深度下的自适应停止/计算分配”这一高度一致的研究问题，但方法路径不同（组合分配 vs 强化学习停止头），故为 addresses_same_problem。

## 2611.13378 → 2611.39477 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.13378|Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders]]
- 目标：[[Papers/2611.39477|MoTA: Moment-Tilted Attention for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的循环深度与跨轮状态处理：前者关注跨轮 KV 缓存增长并采用最后一轮 KV 共享，后者关注循环注意力中下一轮检索目标隐式的问题；二者共享“循环迭代间状态如何传递/复用”的核心问题，但具体机制不同。

## 2611.14947 → 2611.05234 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.14947|One Block Is Enough: LoopMR for Accelerated MRI Reconstruction]]
- 目标：[[Papers/2611.05234|ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals]]
- 理由：两篇论文都采用循环Transformer的核心机制：跨深度重复使用同一个共享Transformer块，而非为每个深度学习独立权重；LoopMR在MRI重建中复用单个Restormer块，ARLoop在全栈循环Transformer中重复共享层栈。

## 2611.19827 → 2612.13385 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.19827|When Does Reusing Layers Help Multimodal Embeddings?]]
- 目标：[[Papers/2612.13385|Scaling Looped Language Models: Regularization and Efficiency in Depth]]
- 理由：两篇论文都在追问循环 Transformer 的额外循环是否真正带来收益：前者在视觉-语言嵌入检索中区分“使用额外一遍”与“额外一遍提升模型”，后者在约 700B MoE 上追问应构建哪种循环以及循环在 agentic 任务上是否仍然有效。研究问题高度一致，均为循环深度计算的有效性与设计选择。

## 2611.21921 → 2610.34639 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.21921|Latent Fact Composition under Next-Token Training]]
- 目标：[[Papers/2610.34639|Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models]]
- 理由：两篇都研究循环 Transformer 中两跳组合/检索的跨循环机制：前者用 Baton 槽流检验桥实体如何进入第二循环并分析 OOD 泛化，后者用跨循环查询移植检验后轮查询如何重定向两跳检索，研究问题高度一致。

## 2611.25595 → 2612.06316 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.25595|LoopedWAM: Looped World Action Models for Elastic Inference]]
- 目标：[[Papers/2612.06316|LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers]]
- 理由：两篇论文都采用“在预训练/已有 Transformer 块中选取连续块作为共享循环核心、首尾块保留为 prelude/coda”的循环化机制，并配合蒸馏/LoRA 适配。LoopedWAM 明确从 Wan2.1 复制首尾块与连续早中期块作为 core，LoopDrive 也以循环块替代深度堆叠并用蒸馏加 LoRA 训练，机制具有辨识度地相似。

## 2611.26275 → 2611.33468 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.26275|dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement]]
- 目标：[[Papers/2611.33468|Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models]]
- 理由：两篇论文都采用 Prelude–共享循环核心–Coda 的循环语言模型结构，并在每次循环中注入固定输入表示；dLoop 的 Prelude 锚定输入注入与偏好写回论文的循环核心输入注入属于同一具体机制。

## 2611.27823 → 2611.34923 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.27823|Mixture of Latent Recursions for Low-Rank Adaptation]]
- 目标：[[Papers/2611.34923|Mixture-of-Loops Transformer]]
- 理由：两文都针对循环/递归 Transformer 中跨循环或跨深度传递信息与计算分配的问题：MoLR 在 LoRA 潜在空间内用共享递归变换和逐 token 阈值路由决定递归深度，MoLT 则追问相邻循环之间应传递什么，并以 KV 记忆替代单一残差流。研究问题高度一致，但具体机制不同。

## 2611.27962 → 2410.20672 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.27962|Model Carving: Training Transformers That Optimize Their Own Topology]]
- 目标：[[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 理由：两篇论文都研究如何减少Transformer/循环Transformer的推理计算与参数：2410.20672通过层间参数共享和连续深度批处理降低部署成本，2611.27962通过训练中门控移除子层得到更小、更省计算的循环Transformer。

## 2611.28227 → 2611.28603 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.28227|Feedback Shortcut: Speculative Decoding for Latent Feedback Transformers]]
- 目标：[[Papers/2611.28603|Bridging Teacher-Student Capability Gaps with Recurrent Computation]]
- 理由：两篇论文都使用跨 token 的潜在反馈/递归机制：Feedback Shortcut 处理潜在反馈 Transformer 中前一位置顶层状态反馈到下一位置输入所造成的投机解码障碍；跨 token 循环蒸馏则把前一 token 的最终层状态反馈到当前 token 的计算中。二者共享“将前一 token 高层状态反馈进当前 token 计算”这一具体机制，但应用目标不同。

## 2611.29180 → 2611.32067 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.29180|loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning]]
- 目标：[[Papers/2611.32067|LoopDVR: Looped Transformer for Efficient Dense Visual Recognition]]
- 理由：两篇论文都研究稠密视觉预测中通过权重共享的循环 Transformer 替代深层前馈堆叠，以在保持计算深度的同时减少参数；问题设定高度一致。

## 2611.29180 → 2612.10823 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.29180|loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning]]
- 目标：[[Papers/2612.10823|TinyLoop: Selective Block Looping Makes Parameter-Efficient DiTs]]
- 理由：两篇论文都研究用权重共享的循环/重复执行替代物理层堆叠，以在减少参数的同时保持有效计算深度：loopxDINO 用循环交叉注意力解码器替代深层前馈解码器，TinyLoop 则在深度剪枝后通过选择性块循环恢复 DiT 的有效计算深度。

## 2611.29843 → 2002.09402 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.29843|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]]
- 目标：[[Papers/2002.09402|Addressing Some Limitations of Transformers with Feedback Memory]]
- 理由：两文都通过跨token携带隐藏状态实现潜在反馈：Feedback Transformer将各层表示合并为记忆供后续时间步注意，时间残差则增加跨token携带的第二残差流；机制具体且可辨识。

## 2611.30581 → 2612.04683 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.30581|A Pipeline-Parallel System for Depth-Recurrent Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两文都研究深度循环 Transformer 的训练/计算扩展问题：Loop-PP 解决跨阶段循环反馈下的流水线并行训练系统支持，另一文研究循环语言模型中额外计算应继续循环还是分支，均围绕深度循环模型的可扩展训练与计算分配。

## 2611.33468 → 2610.31633 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.33468|Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models]]
- 目标：[[Papers/2610.31633|BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing]]
- 理由：两篇论文都研究循环语言模型中额外循环深度的作用与训练方式：前者分析深度诱导的预测偏好并写回共享循环核心，后者研究如何通过随机深度与后训练使循环模型可靠地共享 KV-cache；共同关注循环深度带来的计算/表示复用问题。

## 2611.33468 → 2611.13378 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.33468|Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models]]
- 目标：[[Papers/2611.13378|Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders]]
- 理由：两篇论文都聚焦循环深度语言模型中额外循环的作用与训练方式：前者追问额外循环改变了预测分布的什么并据此指导共享循环核心学习，后者研究循环位置、随机深度训练与跨轮 KV 共享，均属循环深度语言模型的核心问题。

## 2611.33722 → 2612.14712 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.33722|Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models]]
- 目标：[[Papers/2612.14712|Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model]]
- 理由：两文都研究循环/共享权重模型中“在哪个深度退出”的自适应深度问题：FLUENT 训练退出门控在预测代价与深度惩罚间权衡，DMO 则分析退出分布诱导的混合似然并让退出深度随输入变化，研究问题高度一致。

## 2611.33948 → 2611.38227 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.33948|Where to Approximate: Understanding and Accelerating Looped Multi-View Reconstruction]]
- 目标：[[Papers/2611.38227|LoopVGGT: Training-Free Looped Vision Geometry Transformers]]
- 理由：两文都研究循环式多视图几何 Transformer 的推理计算组织：Déjà Vite 研究循环重建中近似误差传播与按步骤调度，LoopVGGT 研究在冻结前馈几何模型上引入循环推理以提升几何预测，问题高度一致。

## 2611.34199 → 2611.41903 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.34199|Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers]]
- 目标：[[Papers/2611.41903|LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control]]
- 理由：两文都采用双流扩散 Transformer，让 RGB 与几何/点图保持独立隐状态、共享 Transformer 权重，并通过 RGB 到几何的侧向连接耦合；这是有辨识度的具体机制。

## 2611.34276 → 2612.10513 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.34276|Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation]]
- 目标：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 理由：两篇论文都围绕循环 MoE 语言模型展开：前者研究其循环核心与参数分配设计，后者针对同一类循环 MoE 模型的解码效率提出投机解码框架，二者共享循环 MoE 这一具体模型设定。

## 2611.36219 → 2611.10822 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.36219|Looped-WAM: Efficient Robotic Manipulation via Looped World Action Modeling]]
- 目标：[[Papers/2611.10822|Learning When to Think: Adaptive Internal Computation for Reinforcement Learning]]
- 理由：两篇论文都采用权重共享的循环/迭代计算块，并在推理时通过轻量门控头自适应决定迭代深度（AIC 的停止概率头与 Looped-WAM 的自适应退出门），以在计算成本与性能间动态分配深度；机制具体且可辨识。

## 2611.37142 → 2610.11472 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2611.37142|Towards One-Loop Inference for Looped Language Models]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两篇论文都针对循环语言模型多轮串行循环带来的推理开销，研究如何用更少循环或并行精炼替代逐轮串行计算，同时保持预测质量；研究问题高度一致。

## 2611.39477 → 2612.12494 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.39477|MoTA: Moment-Tilted Attention for Looped Transformers]]
- 目标：[[Papers/2612.12494|Looped Foundation Transformer for Video Geometry]]
- 理由：两文都采用循环 Transformer 架构：在迭代间复用共享的 Transformer 块，并把上一轮/上一阶段的输出作为反馈信号引导下一轮计算；MoTA 用读出的目标引导下一轮注意力，LoFT 用相机状态反馈精化下一轮特征。

## 2611.41903 → 2612.03196 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.41903|LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control]]
- 目标：[[Papers/2612.03196|LoopT^3: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction]]
- 理由：两篇论文都采用“权重共享的循环 Transformer 核心 + 多出口/迭代精炼”这一具体机制：LoopCA 将骨干拆为固定 pre、共享 core 与 post，core 重复 L 次且每个出口直接监督；LoopT3 用 24 层权重共享循环 TTT 网络迭代修正高斯，并对每个状态 G(0)…G(K) 施加监督。共享核心与多出口监督是具辨识度的具体机制，而非宽泛的“循环”相似。

## 2611.41903 → 2612.06316 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2611.41903|LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control]]
- 目标：[[Papers/2612.06316|LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers]]
- 理由：两文都把预训练 Transformer 骨干拆为固定 pre、共享 core 与 post，并让 core 重复 L 次、每次使用逻辑深度专属条件模块；LoopCA 的循环多出口计算与 LoopDrive 的区间条件循环共享这一具体机制。

## 2612.00301 → 2612.10865 · `uses_same_mechanism` · 0.84

- 来源：[[Papers/2612.00301|Recurrence Strikes Back: Efficient Neural Decoding Beyond Transformers]]
- 目标：[[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]
- 理由：两篇论文都把循环/迭代共享参数的计算作为核心机制：NSF 用共享转移参数的循环约束求解器迭代更新 Tanner 图状态，LoopMap 用共享多视图聚合器循环作用于潜状态并每轮重注入输入，均以迭代次数换取有效深度。

## 2612.02451 → 2612.10513 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2612.02451|Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers]]
- 目标：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 理由：两篇论文都针对循环 Transformer/循环模型在推理时每步需运行完整网络、采样/解码开销高的问题，分别提出免训练的缓存加速与免训练的投机解码加速，研究问题高度一致。

## 2612.04683 → 2611.19649 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 目标：[[Papers/2611.19649|LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers]]
- 理由：两文都针对循环语言模型自回归解码中串行循环带来的延迟问题：LoopFill 通过流水线投机解码加速，分支混合通过并行运行最后一轮循环减少串行块应用次数，研究问题高度一致。

## 2612.04683 → 2612.12433 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 目标：[[Papers/2612.12433|Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 中额外计算应如何分配：前者比较最后一轮循环分支与多加一轮循环，后者分析每轮刷新 KV 与冻结 KV 的循环在表达能力和计算开销上的差异，核心问题都是循环深度与计算分配的有效性。

## 2612.12107 → 2612.13385 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2612.12107|RecScale: Stack Less, Loop More for Parameter-Efficient Scaling in Sequential Recommendation]]
- 目标：[[Papers/2612.13385|Scaling Looped Language Models: Regularization and Efficiency in Depth]]
- 理由：两篇论文都研究循环/参数共享Transformer在固定参数预算下增加有效深度的参数-性能权衡：RecScale刻画递归参数共享与逐深度适配的权衡，MiMiMo在700B MoE上比较循环与深度upcycling并分析共享专家带来的正则化收益。

## 2612.12433 → 2612.15632 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2612.12433|Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers]]
- 目标：[[Papers/2612.15632|When Do Two Hops Suffice? Learning Reusable Composition in Looped Transformers]]
- 理由：两文都研究循环Transformer在有限循环轮数下的表达能力与长程组合泛化：前者给出冻结KV的轮数下界，后者分析浅层监督下跨循环状态漂移导致的深度墙。

## 2612.15632 → 2611.28808 · `addresses_same_problem` · 0.84

- 来源：[[Papers/2612.15632|When Do Two Hops Suffice? Learning Reusable Composition in Looped Transformers]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇都研究循环 Transformer 在浅层监督下跨循环状态如何被保持与复用：前者用等待状态一致性解决长链漂移，后者测量存储事实何时可读及中间表示是否被后续计算因果使用。

## 2612.15928 → recycler-hidden-state-recycling · `addresses_same_problem` · 0.84

- 来源：[[Papers/2612.15928|LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine]]
- 目标：[[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]
- 理由：两文都针对标准Transformer固定深度/仅靠离散token传递信息导致长链推理受限的问题，探索在不增加参数或解码成本的前提下通过循环/隐藏状态复用扩展测试时计算：LoopBit用低比特循环层恢复长链推理，Recycler用跨token隐藏状态回收提升推理与数学能力。

## 1511.08228 → 2110.07732 · `addresses_same_problem` · 0.83

- 来源：[[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 目标：[[Papers/2110.07732|The Neural Data Router: Adaptive Control Flow in Transformers Improves Systematic Generalization]]
- 理由：两篇论文都研究神经网络在算法任务上的长度/深度泛化：Neural GPU 用共享卷积门控循环单元学习二进制乘法等算法并外推到未见长度；NDR 用权重共享 Transformer 加 copy gate 与 geometric attention 在组合查表、算术与 ListOps 上实现系统性泛化。共同问题是让模型学到可复用的算法/控制流而非记忆训练长度。

## 1511.08228 → 2502.17416 · `predecessor_of` · 0.83

- 来源：[[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：2502.17416 在相关工作中明确讨论循环 Transformer 的理论与实证谱系，并将自身定位为超越此前循环/参数共享工作（关注困惑度或算法任务）而聚焦下游推理归纳偏置；Neural GPU 作为早期高度并行循环计算架构属于该谱系的前作，且被后作以循环计算/深度视角对比。

## 1511.08228 → 2608.31067 · `predecessor_of` · 0.83

- 来源：[[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：Neural GPU 通过循环共享卷积门控单元实现算法学习与长度泛化，而 2608.31067 的循环 Transformer 通过迭代电路归约实现完美长度泛化，两者共享'循环共享层以增加深度并实现长度泛化'的核心机制，且后者在相关工作部分讨论了循环 Transformer 的谱系，但未直接引用 Neural GPU。

## 1511.08228 → 2605.06510 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 目标：[[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 理由：两篇论文都使用共享权重的循环/迭代计算机制：Neural GPU通过多次应用共享的卷积门控循环单元（CGRU）处理二维状态，并采用参数共享松弛将多组参数合并为单一共享参数；nanoTabPFN_looped通过训练和推理时重复单层六次构建循环单层模型。两者共享有辨识度的具体机制：在固定参数预算下重复应用同一共享块以增加有效计算深度，而非堆叠独立层。

## 1603.08983 → 2603.19714 · `predecessor_of` · 0.83

- 来源：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 目标：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 理由：ACT 是自适应计算时间/暂停机制的奠基工作，LoopRPT 明确在循环语言模型的早退门与信用分配问题背景下工作，其退出策略与逐步奖励设计建立在 ACT 式暂停/早退范式之上；LoopRPT 讨论的早退机制与 ACT 的暂停单元属于同一谱系，且后作对前作范式有明确沿用。

## 1807.05353 → 2611.06206 · `addresses_same_problem` · 0.83

- 来源：[[Papers/1807.05353|Recurrent Stacking of Layers for Compact Neural Machine Translation Models]]
- 目标：[[Papers/2611.06206|Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining]]
- 理由：两篇论文都研究跨层共享参数的循环堆叠 Transformer 能否在减少参数或固定预算下保持或提升语言表现：前者比较循环堆叠与独立层 NMT 的质量与参数量，后者在固定词预算下比较循环与加层的语法泛化，问题高度一致。

## 1810.06682 → 2607.20594 · `addresses_same_problem` · 0.83

- 来源：[[Papers/1810.06682|Trellis Networks for Sequence Modeling]]
- 目标：[[Papers/2607.20594|When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers]]
- 理由：两篇论文都研究跨深度权重共享的循环/卷积序列模型，并关注其实际计算机制与序列建模能力之间的关系。

## 2003.12039 → 2611.38227 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 目标：[[Papers/2611.38227|LoopVGGT: Training-Free Looped Vision Geometry Transformers]]
- 理由：两文都采用权重共享的循环更新算子对中间表示做迭代精化，RAFT的循环更新算子与LoopVGGT的窗口阻尼迭代在机制上同属权重共享循环精化。

## 2006.08656 → 2502.07827 · `predecessor_of` · 0.83

- 来源：[[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 目标：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 理由：MDEQ 将 DEQ 扩展到多尺度视觉任务；后作在方法部分明确引用 DEQ 作为其隐式不动点建模的基础，并在此基础上提出隐式 SSM。MDEQ 是 DEQ 家族的前作，后作沿用其不动点/隐式微分思想。

## 2104.06022 → 2607.27656 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2104.06022|Lessons on Parameter Sharing across Layers in Transformers]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究跨层/循环参数共享 Transformer 中共享块如何承担不同深度角色的问题：2104.06022 放松单层共享为 M 层参数构造 N 层，2607.27656 则针对共享循环块在输入条件参考点产生非零更新的问题提出 SCSE，研究问题一致。

## 2310.10845 → 2603.19714 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2310.10845|CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference]]
- 目标：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 理由：两篇论文都研究循环/权重共享 Transformer 在推理时按预算自适应分配计算的问题：CoTFormer 用可学习路由器在推理时按预算分配重复计算，LoopRPT 通过强化预训练改善循环语言模型的早退与计算-准确率权衡。研究问题高度一致，均涉及循环架构的 token 级自适应计算与早退。

## 2310.10845 → 2604.21999 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2310.10845|CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference]]
- 目标：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 理由：两篇论文都研究Universal Transformer式共享权重循环架构中自适应计算时间（ACT）路由与递归深度的交互问题：CoTFormer提出Mixture of Repeats在推理时按预算分配计算，并指出自适应与非自适应模型存在性能差距；UTM论文则研究ACT路由器初始化陷阱（浅层停滞）及记忆token与递归深度的替代关系。两者共享同一核心研究问题。

## 2402.04029 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.83

- 来源：[[Papers/2402.04029|Positive concave deep equilibrium models]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两篇论文都研究隐式定义神经网络（通过求解不动点/非线性方程组定义表示）的良定性与数值求解问题。pcDEQ 关注 DEQ 不动点存在唯一性与迭代收敛的形式化保证；INN 关注用隐式方程组替代因果 RNN 并用 Newton-Krylov 求解。共同问题是隐式模型的解的存在性与求解可靠性，但应用领域不同（图像分类 vs 序列标注），故置信度略低于 0.85。

## 2410.01405 → 2611.16265 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2410.01405|On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding]]
- 目标：[[Papers/2611.16265|Rectified Looped Transformer]]
- 理由：两篇论文都研究循环Transformer的循环动力学与深度行为：TMLT用时间步调制缓解循环架构的表达局限，RLT用剩余时间插值控制循环状态推进以抑制尺度增长与扰动放大，均针对循环Transformer随循环加深的行为问题。

## 2502.07827 → 2611.27610 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 目标：[[Papers/2611.27610|Circular Predictive Coding Unlocks Effective Depth]]
- 理由：两篇论文都通过迭代至不动点/平衡态来隐式定义深度，并借助隐函数定理或平衡传播获得隐式梯度；前者把不动点迭代引入 SSM 状态转移，后者把环形预测编码网络的零能量平衡态等价于 DEQ 固定点。

## 2507.10524 → 2604.21999 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 目标：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 理由：两篇论文都研究递归/循环Transformer中自适应计算（token级动态深度）的机制与训练问题：MoR 通过路由器为每个token分配递归深度并设计KV缓存；UTM 研究单块Universal Transformer结合ACT时记忆token的作用及路由器初始化陷阱。两者共享“递归架构中如何按需分配计算深度”的研究问题。

## 2510.10089 → 2610.22796 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2510.10089|What Makes Looped Transformers Perform Better Than Non-Recursive Ones]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 中共享块在深度上重复应用所带来的归纳偏置与收益：2510.10089 从损失景观几何解释 Looped-Attn 相对 Single-Attn 的优势；2610.22796 研究在共享深度细化中引入因果潜工作区以改善字节级语言建模。二者共享“循环/共享深度细化为何以及如何有用”的研究问题，且各自卡片提供了明确的问题陈述。

## 2510.14961 → 2610.22075 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2510.14961|Efficient Parallel Samplers for Recurrent-Depth Models]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都关注循环深度模型在推理/部署时的成本问题：前者解决循环深度 Transformer 自回归生成慢，后者解决视觉语言模型中循环带来的推理成本高并改造预训练 VLM 为循环结构。二者均以“循环深度带来的推理开销”为核心问题。

## 2512.14693 → 2608.31067 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2512.14693|Universal Reasoning Model]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都研究通用 Transformer 在符号/算法推理任务上的能力与长度泛化：URM 通过短卷积和截断循环反向传播提升 ARC-AGI 等推理任务表现，另一篇通过深度感知位置编码、线性注意力和自主停机实现电路归约与完美长度泛化。二者共享“通用 Transformer 的算法推理与泛化”这一高度一致的研究问题，且双方证据均明确涉及该问题。

## 2602.02156 → 2111.14576 · `extends` · 0.83

- 来源：[[Papers/2602.02156|LoopViT: Scaling Visual ARC with Looped Transformers]]
- 目标：[[Papers/2111.14576|Recurrent Vision Transformer for Solving Visual Reasoning Problems]]
- 理由：Loop-ViT 与 RViT 都采用深度维权重共享的循环视觉 Transformer；Loop-ViT 明确将权重共享循环作为迭代算法执行机制，并加入混合卷积-注意力块与熵阈值动态退出，可视为对 RViT 式循环视觉 Transformer 的扩展。

## 2602.09080 → 2604.09168 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 理由：两文都针对循环 Transformer 的中间循环表示不可解释/不可靠、难以在任意循环次数下保持质量的问题，并分别用单调递归损失和循环内自蒸馏使中间步骤可预测，从而支持按计算预算的任意时推理。研究问题高度一致。

## 2602.09080 → 2608.08113 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都采用递归Transformer架构，通过共享权重的循环块迭代细化潜在状态，并利用深度监督或单调损失来稳定训练，实现推理时深度可扩展。具体机制包括：权重共享循环块、潜在状态迭代细化、深度监督训练。

## 2603.02193 → 2610.09876 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2603.02193|Symbol-Equivariant Recurrent Reasoning Models]]
- 目标：[[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 理由：两篇论文都试图把 TRM/HRM 式递归推理机制用于数独等规则约束任务：SE-RRM 在符号空间内建等变性以提升数独与 ARC-AGI 表现；PaTh 则研究如何把同样的递归推理迁移到像素空间，在像素化数独、迷宫等任务上求解。二者共享“用循环推理器解决结构化约束满足问题”的核心研究问题，且都以 TRM 为关键基线。

## 2603.08391 → 2608.09444 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都围绕循环语言模型的自适应/可变循环深度展开：前者研究自适应逐层循环与记忆库对下游性能的影响，后者研究因每token循环次数不同而破坏标准批处理的问题并实现连续深度批处理。二者共同关注循环深度可变性带来的建模与系统挑战，但侧重不同（建模容量 vs 推理调度），故置信度略低于0.85。

## 2604.07822 → 2606.18524 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2604.07822|Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文都研究循环深度 Transformer 在增加循环次数时的训练稳定性与深度外推问题。源论文通过受控实验展示循环深度 Transformer 能实现深度外推，同时揭示过度思考这一局限；目标论文则从残差缩放角度分析循环架构在增大循环次数 N 时的训练不稳定问题，并提出 1/N 缩放规则以实现超参数迁移。两者共享核心问题：循环深度增加时如何保持稳定并有效外推。

## 2604.09870 → 2608.04879 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2604.09870|Relational Preference Encoding in Looped Transformer Internal States]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇论文都以循环/权重共享Transformer的内部迭代状态为研究对象：前者探针分析Ouro循环Transformer各循环迭代隐藏状态是否编码人类偏好，后者在固定单块循环ViT上受控比较循环深度与独立参数化深度、ODE求解器阶数和深度监督对外推鲁棒性的影响。二者共同关注“循环迭代状态/循环深度如何影响模型内部表征与下游行为”这一研究问题。

## 2604.21254 → 2611.36567 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 理由：两篇论文都研究循环 Transformer 在匹配计算/深度下如何通过改进循环块内的残差结构来提升参数效率：Hyperloop 在循环中块上应用超连接，Loo-P 用模块级与访问级结构化残差系数。二者共享“循环 Transformer 的残差分配/参数效率”这一具体研究问题。

## 2604.21254 → 2101.00234 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2101.00234|Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers]]
- 理由：两文都采用“首尾层独立、仅中间层共享”的 sandwich/middle-cycle 权重共享结构来降低参数：Subformer 只共享 2≤l≤L−1 层，Hyperloop 只循环 middle 块，机制具体对应。

## 2604.21999 → 2609.39967 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 目标：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 理由：两篇论文都研究递归Transformer/UT+ACT在算法推理任务上的训练与优化问题：2604.21999研究单块UT+ACT中记忆token的作用及ACT路由器初始化导致的浅层停滞陷阱；2609.39967研究HRM/TRM/URM式递归推理器的优化不稳定与稳定化配方。二者共享“递归推理模型如何被优化与稳定”的核心问题，但具体机制与结论不同，故取addresses_same_problem。

## 2605.03999 → 2609.03216 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2605.03999|RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction]]
- 目标：[[Papers/2609.03216|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]]
- 理由：RD-ViT 与 ProgResViT 都在单一共享 ViT 主干内通过重复执行共享块/子网络实现自适应计算，并共享“共享块 + 逐轮条件化/门控”的具体机制；RD-ViT 用 LTI 注入与深度 LoRA 做逐循环适配，ProgResViT 用 PSG 做逐轮条件化，机制层面高度一致，故判为 uses_same_mechanism。

## 2605.06609 → 2607.27656 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2605.06609|Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究循环 Transformer 在共享块重复应用下的行为与训练/泛化：前者从理论上刻画 softmax 注意力循环 Transformer 执行归一化梯度下降并给出 OOD 泛化界，后者从架构上控制共享转换在输入条件锚点的响应以改善训练及外推深度上的语言建模。二者共享“循环深度下共享块如何保持稳定有效”的核心问题，但切入点（理论 vs 架构）不同，故不判为 extends。

## 2605.19943 → 2610.33288 · `transfers_idea_from` · 0.83

- 来源：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 目标：[[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 理由：TRP 明确以 TRM 的“单个小网络反复精炼潜状态”作为其递归精炼机制来源，并在 Related Work 中直接引用 TRM 说明其架构简化；PTRM 则是在 TRM 推理时注入噪声并并行采样轨迹。TRP 对 TRM 的沿用与对比有明确引用证据，方向为 TRP 从 TRM 迁移思想。

## 2605.30757 → 2607.00341 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 目标：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 理由：两篇论文都研究循环Transformer的表达能力限制，特别是循环状态大小或表示方式对多步推理的影响。2605.30757从理论角度证明压缩循环状态大小限制推理能力，2607.00341从实证角度发现循环Transformer泛化不完美源于表示错位，并提出增加离散嵌入通道来改进。两者都关注循环Transformer在推理中的瓶颈，但一个侧重理论下界，一个侧重架构改进。

## 2605.30757 → 2607.27656 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都关注循环 Transformer 中共享循环块在重复应用时的行为约束。2605.30757 从理论上分析压缩循环状态（持久记忆预算）对推理能力的限制；2607.27656 则从架构上指出加性注入循环中共享转换在输入条件参考点仍产生非零更新，形成源驱动自由度，并引入锚点不变性来约束循环。两者都研究循环状态/共享转换的稳定性与可控性对循环推理有效性的影响，问题高度一致。

## 2605.31215 → 2204.08442 · `extends` · 0.83

- 来源：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 目标：[[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 理由：2605.31215 将 DEQ 式固定点层从连续扩散/自回归模型迁移到掩码生成，并明确引用 DEQ 作为隐式深度方法；2204.08442 是 DEQ 光流估计的固定点求解与解析求导工作，二者构成方法沿用/扩展关系。

## 2606.03287 → 2608.09888 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 目标：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 理由：两篇论文都采用循环潜在推理机制，在隐式潜在空间中迭代更新状态，而非生成显式中间步骤，以实现参数高效和推理时计算扩展。

## 2606.06245 → 2609.01343 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都使用循环深度架构（recurrent-depth）来增加有效深度，通过重复应用共享块（MPCoT的潜在细化算子和SMELT的循环中间层），并都涉及权重共享和多次迭代。MPCoT在潜在空间进行多步细化，SMELT循环Transformer层，两者共享循环深度机制。

## 2606.29983 → 2612.14712 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 目标：[[Papers/2612.14712|Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model]]
- 理由：两篇论文都关注循环 Transformer 中训练时循环深度/停止调度的选择问题：2606.29983 研究训练时停止调度如何影响长度外推的稳定性与可靠性，2612.14712 研究带退出头的循环语言模型中退出分布与训练目标（期望交叉熵 vs 混合似然）的错配。二者共享“循环深度/退出调度在训练中如何被正确选择”的问题。

## 2607.06527 → 2609.01117 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都采用循环精炼机制在潜在/软状态空间中进行多步推理，并利用门控或残差修正来保持与原始输入的锚定，同时都强调可解释性和中间状态的质量。

## 2607.10110 → 2608.18171 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两篇论文都研究循环语言模型（looped language models）在特定下游任务上的表现：前者关注状态空间骨干（Mamba）上的自适应退出与缓存孔问题，后者关注组合式工具调用。虽然任务不同，但核心研究问题都是循环深度是否以及如何提升下游任务性能，并探索自适应推理的潜力。

## 2607.10110 → 2608.31067 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都研究循环/通用 Transformer 在推理任务上的长度外推与自适应计算：CHASE 研究 Looped Mamba 的自适应退出与长度泛化，后者研究通用 Transformer 通过电路归约实现完美长度泛化；研究问题高度一致。

## 2607.13491 → 2609.34218 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 目标：[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]
- 理由：两篇论文都研究循环 Transformer 中共享参数被多次访问带来的训练问题：DeepLoop 分析共享参数多次访问导致的梯度相关性与残差缩放稳定性，Loop Dropout 发现共享 LoRA 更新在循环中偏向后期位置并设计训练规则；共同问题是循环模型中共享更新跨循环访问的有效性。

## 2607.16237 → 2610.15106 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2607.16237|Quantizing Recursive Reasoning Models]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：两篇论文都研究权重共享递归推理器在反复应用同一转移算子时的状态传递与误差累积问题：前者分析量化扰动在递归轨迹中的收缩与漂移，后者分析 carry-last 状态传递导致潜状态信息丢失与过思考；二者共享“递归转移中状态如何保持/漂移”的核心问题。

## 2608.02870 → 2609.34538 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2608.02870|Maglev: Sliding Recurrent Memory]]
- 目标：[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 理由：两篇论文都关注循环 Transformer 在推理时的效率问题：Maglev 通过有界 KV 缓存和逐 token 循环记忆降低长上下文成本，DAS 则针对循环 Transformer 自回归解码中每 token 多次串行循环导致的高延迟，提出深度异步自推测解码。

## 2608.04879 → 2608.14856 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 目标：[[Papers/2608.14856|BRAID: Learning Equilibrium Maps in Interdependent Security Games via Weight-Tied Iterative Graph Neural Networks]]
- 理由：两篇论文都采用权重共享的迭代/循环传播机制：源论文的bViT将单个Transformer块重复应用T次，目标论文的BRAID将权重共享的GRU更新单元在图上展开K轮。两者共享“权重绑定迭代算子”这一具体机制，尽管应用领域不同。

## 2608.06727 → 2609.36108 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2608.06727|bioMoR: Biology-Guided Mixture-of-Recursions for Effective Genomic Learning]]
- 目标：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 理由：两文都基于循环/权重共享 Transformer 块并采用自适应计算：bioMoR 使用 Mixture-of-Recursions 的 token 级递归深度路由；LoopICL 使用单共享块循环并配学习式早退门。共享“共享块循环 + 按 token/状态自适应决定计算深度”的具体机制，双方均有原文证据。

## 2608.09444 → 2609.39967 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 理由：两篇论文都围绕循环/递归共享块模型的有效深度与计算分配展开：前者解决循环语言模型因每 token 循环次数不同导致的批处理与推理效率问题，后者隔离递归推理模型中影响性能的循环优化与稳定因素，共同关注循环深度如何被有效利用。

## 2608.29376 → 2606.04678 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 目标：[[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 理由：两文都研究将循环/递归深度作为测试时计算轴在具体任务上的收益：前者在代码生成上比较递归与参数/深度匹配对照，后者在 ASR 上以循环深度换取识别性能，研究问题一致。

## 2609.03216 → 2609.19818 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.03216|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]]
- 目标：[[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]]
- 理由：两篇论文都在冻结或共享的主干上通过多轮循环精炼表示，并用输入相关的不确定性/停止信号决定是否继续额外轮次：ProgResViT 用熵阈值路由轮次，CoReLoop 用停止头决定是否继续循环精炼；循环精炼加自适应停止是二者共享的具体机制。

## 2609.03379 → 2509.23314 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.03379|RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory]]
- 目标：[[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 理由：两文都针对循环深度 Transformer 的测试时计算分配问题，指出固定循环次数或简单早停准则的不足，并设计基于循环迭代状态的停机/早停机制；2609.03379 用 oracle 蒸馏停机头，2509.23314 用加速度准则，研究问题高度一致。

## 2609.03379 → 2610.23353 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.03379|RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两篇论文都在冻结的预训练骨干上插入权重绑定的循环精化模块，并配合由正确性/损失改进信号监督的自适应停机（RecurTrace 的 oracle 蒸馏停机头；RTSM 沿用 TRM 的基于正确性的停止分数与深度监督）。共享的具体机制是“权重共享循环精化 + 学习式停机/深度监督”。

## 2609.13640 → 2610.35556 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]
- 目标：[[Papers/2610.35556|LoopFold: Parallelizing Recurrent Depth in Looped Transformers]]
- 理由：两篇论文都针对循环/权重共享 Transformer 的深度组织问题：FlowTSFM 把编码器深度改写为共享块的循环分位数传输轨迹，LoopFold 则解决循环 Transformer 递归深度导致串行解码延迟的问题。二者都研究如何以共享块循环替代独立层堆叠并处理其计算/深度结构。

## 2609.15160 → 2610.00673 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.15160|T-LoopFormer: Token-Level Elastic-Depth Looped Transformers for Latent Reasoning With Dynamic Routing]]
- 目标：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 理由：两文都研究循环（参数共享）语言模型的训练/推理效率与稳定性：T-LoopFormer 关注固定递归深度导致的次优计算分配与解码延迟，本文关注循环模型训练配方昂贵、退出门坍缩与稠密转循环退化。共同问题是循环语言模型如何以可控成本获得有效深度，但方法路径不同。

## 2609.15498 → 2610.22796 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都以循环/权重共享 Transformer 为对象，研究共享块在深度上重复应用时的内部表示与信息通路：BVIT 论文刻画循环与堆叠架构的表示与动力学差异，CAUSAL LATENT WORKSPACES 论文研究共享深度细化中轮次之间缺少专门状态的问题并引入因果潜工作区。二者共享“共享块跨深度重复应用时表示如何演化/信息如何在轮次间传递”的研究问题。

## 2609.15498 → 2611.06206 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 目标：[[Papers/2611.06206|Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining]]
- 理由：两篇论文都研究循环/权重共享Transformer与堆叠独立层Transformer在匹配计算或参数下的行为差异：前者在ECG分类上做受控机制比较，后者在BabyLM预训练中比较循环深度与加层。二者共享“循环深度与独立层堆叠如何权衡”的核心问题，但任务域与结论不同。

## 2609.21605 → 2611.24576 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 目标：[[Papers/2611.24576|Late Entry in Looped Language Models]]
- 理由：两文都研究循环语言模型在测试时如何分配有限计算：前者比较额外时间步（思考 token）与更大物理深度，后者比较把有限轮次花在最初 K 轮还是最后 K 轮，核心问题高度一致。

## 2609.21870 → 2609.29755 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 目标：[[Papers/2609.29755|On Growth and Form, and Function: Reusable Regulatory Handles Control Phenotypic Variation]]
- 理由：两文都研究参数高效NCA的隐藏/调控表示如何被迁移或调制：前者考察隐藏通道状态的可迁移性，后者考察预训练NCA权重空间中低秩调控方向的可迁移性，问题高度一致。

## 2609.24042 → 2610.18174 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 目标：[[Papers/2610.18174|Looped Reasoning Finishes Earlier Than You Think]]
- 理由：两篇论文都研究循环/隐式深度模型的收敛与求解器行为：Q-DEQ 把 DEQ 前向求解的方向系数搜索改写为离散 QUBO 优化并做 W8A8 量化；QRR 分析循环推理模型中慢振荡模式如何主导收敛速率并据此设计商空间收敛与停止准则。二者共享“循环/定点求解的收敛动力学与求解器设计”这一核心问题。

## 2609.26487 → 2610.09876 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.26487|When Recursive Models Finish Computing]]
- 目标：[[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 理由：两篇论文都使用 Tiny Recursive Model（TRM）式递归推理器作为核心机制：2609.26487 直接在 TRM 架构上做延长递归与 Jacobian 分析；2610.09876 的 Thinker 明确沿用 TRM 的深度监督递归结构（N_sup 个监督步、每步内 H 次答案更新、L 次隐状态更新）。这是有辨识度的具体机制共享，而非宽泛的“循环”相似。

## 2609.27373 → 2610.14456 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.27373|Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 在测试时增加循环深度后的行为与收益边界：WISE 追问后期循环是否仍需全局注意力路由，2610.14456 刻画训练后冻结块在超过训练深度展开时的有限外推窗口。二者共同关注循环深度扩展的有效性与失效条件。

## 2609.28809 → 2610.33288 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.28809|Stream Recursion Model (SRM)]]
- 目标：[[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 理由：两篇论文都采用“单个共享 Transformer 块在多个潜状态流/槽上反复精炼并跨步携带状态”的具体递归机制：SRM 用流间注意力连接多个流并硬编码 step-function 调用顺序，TRP 用同一共享块在高层/低层潜状态上做嵌套递归精炼并跨控制步携带 carry。二者共享可辨识的递归精炼+持久潜状态机制，且都明确以 HRM/TRM 为对照。

## 2609.33306 → 2611.36567 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]]
- 目标：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 理由：两篇论文都以“共享 Transformer 块循环执行”作为核心机制：LoopTrack 用共享循环单元 Tθ 循环 K 次执行模板-搜索交互；Loo-P 采用 P 个 Prelude、L 个共享 Core 块重复 R 次的 sandwich 拓扑。二者共享循环权重共享这一具体机制，但分别面向视觉跟踪与通用缩放/超参迁移，问题不同。

## 2609.34218 → 2612.04683 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两文都研究循环语言模型中共享循环计算的有效利用：前者关注共享 LoRA 更新在循环深度上的适配偏置，后者关注额外循环收益递减时应如何分配计算，均围绕循环深度与共享参数的有效性。

## 2609.34538 → recycler-hidden-state-recycling · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 目标：[[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]
- 理由：两文都利用循环/递归 Transformer 中已计算出的隐藏状态作为跨步反馈信号来提升后续预测：DAS 让浅层草稿读取全深度前缀 value 表示，Recycler 把上一 token 顶层隐藏状态经适配器加回当前输入。

## 2609.35748 → universal-speech-transformer · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.35748|Improving Test-Time Scaling with Adaptive Looped Transformers]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两者都采用“共享 Transformer 层重复应用 + 逐 token 自适应停机/深度决策”的具体机制：TaH2 用共享骨干加逐 token 迭代决策器，Universal Speech Transformer 用 ACT 为每个时间步计算停机概率决定层数。机制高度可辨识且一致，但应用领域不同（LLM 推理 vs 语音识别），故为 uses_same_mechanism 而非 addresses_same_problem。

## 2609.37379 → 2610.22075 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.37379|Looped Transformers as Optimizers]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两文都研究循环 Transformer 的循环转移/循环层设计：2609.37379 从优化视角推导循环转移，2610.22075 在预训练 VLM 上剪枝后循环并用线性适配器注入前序表示。二者共享循环层间信息传递这一核心问题。

## 2609.37818 → 2610.08830 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.37818|Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue]]
- 目标：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 理由：LoopSLM 与 MoR-MLLM 都在多模态大模型中复用共享 Transformer 块做循环深度扩展，以增加有效计算而不复制权重；两者都涉及按输入/ token 分配递归深度的设计，机制可辨识。

## 2609.37905 → 2610.34157 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]
- 目标：[[Papers/2610.34157|LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth]]
- 理由：两篇论文都采用“共享递归参数 + 低秩适配器路由”的参数高效递归机制：RECAP 在共享交互骨干上按递归步施加低秩残差适配器并聚合多条递归路由，LoopGR 通过共享解码器与轻量上下文更新器实现分层循环深度。二者共享“共享递归骨干 + 低秩/轻量适配实现多路径递归”这一具体机制，双方证据明确。

## 2609.38426 → 2610.10996 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]
- 目标：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 理由：两篇论文都基于循环块反复更新潜状态、并在多次循环后读取表示进行预测的循环潜推理机制；ImR 针对循环潜状态不收敛时的预测稳定性，LoopVL 的 L/H 循环同样在多次模块调用后由 H 状态送入语言建模头。

## 2609.39892 → 2611.28808 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇论文都研究循环 Transformer 中“每个循环实际执行什么计算”这一机制问题：前者证明权重共享不意味着每循环重复同一操作，进入状态可选择冻结层的转移；后者追踪存储事实在各循环深度何时可读及中间实体表示的因果作用。二者都超越最终输出、分析循环内部状态与中间监督的作用，问题高度一致。

## 2609.39892 → 2612.04683 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两篇论文都研究权重绑定的循环 Transformer 中循环边界隐状态的处理：2609.39892 在循环边界加入线性映射 J 改变进入冻结共享块的状态以选择不同转移，2612.04683 在最后一轮循环从原始状态与学习到的偏移状态并行运行并门控混合。二者共享“在循环边界对隐状态施加学习到的变换以改变共享块计算”的具体机制。

## 2610.00673 → 2603.19714 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 目标：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 理由：两篇论文都针对循环语言模型的训练与推理效率问题：2610.00673 给出从零训练与稠密转循环的实用配方，2603.19714 提出面向循环语言模型的强化预训练框架，均旨在解决循环架构训练成本高、信用分配与早退不稳定等同一核心问题。

## 2610.01926 → 2610.34563 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2610.01926|LAST: Looped Audio Spectrogram Transformer]]
- 目标：[[Papers/2610.34563|Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks]]
- 理由：两者都采用权重共享的循环 Transformer 块在深度方向复用参数以增加有效深度，且都关注循环执行中表示稳定性/迭代区分问题；机制具体且可辨识。

## 2610.04198 → 2611.40542 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2610.04198|ALoDLM: Adaptively Looped Diffusion Language Models]]
- 目标：[[Papers/2611.40542|Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video]]
- 理由：两文都采用“只对少量 token/潜槽反复应用共享循环核心、其余上下文缓存复用”的循环潜精炼机制，并配以学习到的逐 token/逐问题停机策略：ALoDLM 用 ExitGate 与条件 NELBO 学逐 token 退出，VLoop 用 ALDER 学何时停止。

## 2610.05265 → 2612.07682 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.05265|Loopy: Low-Bit Quantization Framework for Looped Language Models]]
- 目标：[[Papers/2612.07682|Loop2Vec: Depth-Recurrent LLMs as Reasoning Retrievers]]
- 理由：两篇论文都围绕深度循环 LLM（Ouro、Huginn 等）的循环通道展开：LOOPY 研究循环核心在目标部署深度上的低比特量化表示选择，Loop2Vec 研究预训练循环能否在转换为稠密检索器后继续承担推理计算。二者共享“循环深度是循环 LLM 的关键变量、需在部署/转换后保留其作用”的研究问题，但方法路径不同。

## 2610.06949 → universal-speech-transformer · `extends` · 0.83

- 来源：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：AdaLoop 在音频语言模型中引入自适应深度循环精炼，其设计动机直接来自 ACT/Universal Transformer 路线，并在相关工作中引用该路线；Universal Speech Transformer 则是将 Universal Transformer 与 ACT 引入语音识别的早期工作。AdaLoop 将自适应深度从语音识别扩展到通用音频语言模型，属于对前作思路的沿用与扩展。

## 2610.07940 → 2612.04683 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.07940|Hybrid Latent Attention for Looped Language Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两篇论文都针对循环语言模型随循环次数增加带来的效率/收益问题：HLA 处理每循环各自缓存 KV 导致缓存随循环数倍增的问题，分支混合论文处理每增加一轮循环收益递减、额外计算应串行加深还是并行加宽的问题。二者共同聚焦循环语言模型深度扩展的成本与收益权衡。

## 2610.10623 → 2612.03418 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.10623|Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models]]
- 目标：[[Papers/2612.03418|LoopD: Diffusion Drafting for Looped Language Models]]
- 理由：两篇论文都针对循环语言模型的后训练与推理效率问题：前者用终端循环作为教师对中间循环做蒸馏，后者用浅层循环做扩散草稿以加速解码，研究问题高度一致。

## 2610.10625 → 2610.22796 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 在多个循环深度上的行为与利用：SafeBridge 关注跨循环深度的安全一致性并施加深度特定调制/桥接，Causal Latent Workspaces 关注共享深度细化中轮次间的信息交换并引入因果潜工作区。二者共享“循环深度内部状态如何跨轮次组织与调制”这一研究问题，但目标（安全对齐 vs 语言建模困惑度）不同，故为同一问题域而非同一具体问题。

## 2610.10996 → 2610.33288 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 目标：[[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 理由：两篇论文都采用“固定共享循环块反复更新潜状态、并在有限深度内对多次迭代结果做聚合/精炼”的具体机制：ImR 用循环块 f_x 迭代潜状态并以经验测度平均预测头输出；TRP 用同一共享 Transformer 块 Uθ 递归精炼高/低层潜状态并跨步携带。二者共享权重共享递归精炼这一有辨识度的机制。

## 2610.14594 → 2610.22075 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都采用“共享循环块反复执行 + 线性适配器注入前序/上下文表示”的具体机制：SpikCTU 的共享 CTU 加低秩阶段适配器与 RR-VLM 的循环块加线性输入注入适配器在机制上高度对应，且双方证据均明确描述该适配器注入。

## 2610.16427 → 2610.18649 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：两篇论文都研究 TRM 式递归推理模型在结构化谜题（Sudoku-Extreme 等）上的失败与恢复：GAR 追问失败携带在哪个状态、测试时算力应花在加深还是重启；目标论文追问 TRM 的截断递归等近似迁移到消息传递网络后是否仍有效、如何提升 Sudoku-Extreme 等任务的表现。二者共享高度一致的研究问题——递归推理模型在结构化约束满足任务上的有效性与失败机制。

## 2610.18649 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都采用“共享隐藏层递归 + 逐 token/逐顶点动态深度分配”的具体机制：2610.18649 用共享消息传递块做嵌套循环，并为每个顶点产生停机 logit 决定计算深度；Edge-RecViT 用 head/shared hidden/tail 三组参数、token 在共享 hidden 中按 EARR 预测深度迭代。二者共享“参数共享的递归块 + 细粒度动态深度”这一辨识度较高的机制组合。

## 2610.21594 → recycler-hidden-state-recycling · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 目标：[[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]
- 理由：两篇论文都利用循环/递归Transformer的早期或上一隐藏状态作为额外信息源来改进解码：LoopAhead从早期循环状态预测未来token，Recycler把上一token顶层隐藏状态经轻量适配器回收到当前输入。

## 2610.24135 → 2410.01405 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.24135|Inside the Loop: A Mechanistic Study of Weight-Tied Transformers on Depth-Bound Algorithmic Tasks]]
- 目标：[[Papers/2410.01405|On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding]]
- 理由：两篇论文都研究循环 Transformer 的迭代计算本质：2410.01405 从逼近率角度分析循环架构的表达能力与局限，2610.24135 在受控任务上检验循环迭代是否形成可解码的迭代算法而非模拟深堆叠，共同聚焦循环 Transformer 每次迭代在计算什么。

## 2610.25998 → 2610.40325 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.25998|Internalizing Chain-of-thought into Looped Transformers]]
- 目标：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 理由：两文都研究循环Transformer中循环深度与计算/上下文开销的权衡：前者分析每迭代独立KV缓存下折叠CoT的复杂度，后者系统比较不同循环设计在不同预算下的收益。

## 2610.31633 → 2612.03907 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.31633|BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing]]
- 目标：[[Papers/2612.03907|Recurloop Transformer: Superposition Across Depth and Tokens]]
- 理由：两文都针对循环语言模型推理时的KV缓存开销问题：前者研究跨循环KV共享的机制与训练方法，后者研究垂直深度循环与水平跨token循环统一时的KV缓存与解码效率。

## 2610.31943 → 2609.19521 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.31943|Agreement rather than normalisation keeps depth reusable in looped language models]]
- 目标：[[Papers/2609.19521|LSTM-UT and Recurrent-Depth Transformers on Cellular Automata]]
- 理由：两篇都研究循环深度 Transformer 在训练深度之外的外推能力：2609.19521 比较 BUT/CoTFormer 并提出 LSTM-UT 以改善深度外推与延迟回忆；2610.31943 追问循环语言模型深度复用依赖循环边界归一化还是训练-推理拓扑一致。问题高度一致。

## 2610.31943 → 2611.28808 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.31943|Agreement rather than normalisation keeps depth reusable in looped language models]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇论文都研究循环语言模型在推理过程中循环深度如何影响状态/读出行为：一篇追问循环边界归一化与训练-推理拓扑一致性对深度复用的作用，另一篇研究存储事实在循环深度上何时变得可读。二者都聚焦循环深度上的中间状态与读出动态，问题高度相关。

## 2610.32492 → 2612.15928 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.32492|Accordion: Elastic-Depth Inference via Fixed-Prefix Layer Looping]]
- 目标：[[Papers/2612.15928|LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine]]
- 理由：两文都研究循环 Transformer 在固定参数下通过重复层扩展有效深度以提升推理能力，并都关注循环深度与性能/预算之间的权衡，研究问题高度一致。

## 2610.33517 → 2610.34436 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.33517|One Model, Two Paths: Balancing Single-Pass and Looped Performance in Language Models]]
- 目标：[[Papers/2610.34436|Prefix Keys and Values Matter Late: RIPE Caching for Self-Speculative Decoding in Looped Language Models]]
- 理由：两篇论文都研究循环语言模型中共享权重/循环平面带来的质量与效率权衡：前者关注单次前向与循环路径共享权重时的质量保持，后者关注循环 KV 平面共享的代价与修复。

## 2610.34157 → 2611.41903 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2610.34157|LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth]]
- 目标：[[Papers/2611.41903|LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control]]
- 理由：两篇论文都采用“共享核心块循环 + 多出口/分层循环”的具体机制：LoopGR 用共享解码器与轻量上下文更新器构成分层循环深度，LoopCA 把骨干拆为固定 pre、共享 core 与 post 并重复 core 且对每个出口监督。二者共享可辨识的循环共享核心与多出口计算机制，但应用领域不同。

## 2610.37833 → 2611.25210 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2610.37833|Depth through Recurrence: Towards Ultra-Efficient On-Device ASR]]
- 目标：[[Papers/2611.25210|Recurrent Vision Language Models Solve the Shell Game]]
- 理由：两文都采用权重共享的循环块/递归计算来替代固定深度堆叠：Edge-ASR 用少量共享 Conformer 块循环组合近似深层编码器，RecurrentVLM 在注意力层内按帧组递归重算自身输出的 KV。共享“权重共享循环块”这一具体机制，但任务与递归轴不同。

## 2610.40325 → 2605.18797 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 目标：[[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 理由：两文都系统研究循环 Transformer 的循环收益与稳定性：FLT 诊断高循环次数下的梯度振荡与残差爆炸并提出稳定化修改，2610.40325 则考察循环收益的饱和、反转与不稳定并改进并行循环设计，问题高度一致。

## 2610.40325 → 2611.06206 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 目标：[[Papers/2611.06206|Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining]]
- 理由：两文都在固定预算下比较“循环复用共享权重”与“增加独立权重深度”的取舍：前者系统比较全栈/中段循环与加倍深度在参数与训练 FLOPs 约束下的收益，后者在固定词预算与匹配推理计算下比较循环模型与 24/48 层标准模型。研究问题高度一致。

## 2611.07736 → 2612.09152 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2611.07736|Extending Reasoning in Typed Decision Models via Looping]]
- 目标：[[Papers/2612.09152|LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation]]
- 理由：两篇论文都采用“在预训练/冻结主干上对中间块做权重共享循环、并按输入自适应分配循环次数”的具体机制：RELOAD 循环中间块 G 并用请求级控制器选 1–4 次循环；LoopHR 复用 Looped-DiT 的共享中层块循环，并按窗口内容（收敛分数）分配 L_min–L_max 次循环。

## 2611.11275 → 2611.29704 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2611.11275|WiFo-R: Wireless Foundation Model with Recurrent Channel Representation]]
- 目标：[[Papers/2611.29704|Loop-Count Schedules in Looped Transformers: An Empirical Study]]
- 理由：两文都采用参数共享的循环 Transformer 骨干，通过重复应用共享块并在不同循环深度提供多个工作点/容量；2611.11275 用循环深度提供多种潜表示容量，2611.29704 用循环次数调度与门控控制共享块的重复应用。共享的具体机制是参数共享的深度方向循环复用。

## 2611.16265 → 2610.24135 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.16265|Rectified Looped Transformer]]
- 目标：[[Papers/2610.24135|Inside the Loop: A Mechanistic Study of Weight-Tied Transformers on Depth-Bound Algorithmic Tasks]]
- 理由：两文都聚焦循环Transformer的迭代计算行为：前者研究循环反馈导致的状态尺度增长与扰动放大并改进反馈规则，后者研究循环迭代实际计算什么、是否形成可解码的中间状态；问题高度相关但侧重不同。

## 2611.18113 → 2612.10823 · `shares_bottleneck` · 0.83

- 来源：[[Papers/2611.18113|Folding Language Models into Themselves]]
- 目标：[[Papers/2612.10823|TinyLoop: Selective Block Looping Makes Parameter-Efficient DiTs]]
- 理由：两篇论文都处理“共享块循环时如何为不同循环步骤/保留块分配不同行为或执行次数”的问题：Concertina 指出已有权重共享方法用对所有 token 相同的固定更新适配共享块，TinyLoop 指出循环 Transformer 研究关注如何训练共享块重复执行、而非在剪枝后保留块之间分配执行次数。二者共享“循环步骤缺乏差异化适配/分配”的具体瓶颈，但任务域不同（LLM 蒸馏 vs DiT 压缩），故不判为 addresses_same_problem。

## 2611.19827 → 2610.30824 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.19827|When Does Reusing Layers Help Multimodal Embeddings?]]
- 目标：[[Papers/2610.30824|Loop to Look Better: Learning Adaptive Depth for Question-Guided Perception in Vision-Language Models]]
- 理由：两文都追问循环/额外视觉计算是否真正带来收益：LoopLook 研究问题条件化视觉循环能否补足证据获取瓶颈，另一文则检验循环层在通用嵌入中是否真正提升检索，问题高度相关。

## 2611.21921 → 2612.04683 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2611.21921|Latent Fact Composition under Next-Token Training]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两文都在循环 Transformer 的最后一轮循环上做并行分支/多起点处理：前者用槽流把第一循环的桥实体 embedding 传入第二循环，后者让最后一轮循环从原始状态与学习偏移状态并行运行并门控混合；共享“循环末段多路径并行+门控/槽传递”的具体机制。

## 2611.25210 → 2606.18023 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.25210|Recurrent Vision Language Models Solve the Shell Game]]
- 目标：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 理由：两篇论文都关注循环/递归 Transformer 中循环次数与计算深度如何影响性能：2606.18023 研究并行循环 Transformer 的最佳循环数及收益-成本权衡；2611.25210 指出固定深度 VLM 每个 token 状态转移次数有限，通过按帧组递归增加时间方向状态转移。二者共享“循环深度/次数是核心设计变量”的研究问题。

## 2611.25369 → 2612.02451 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.25369|Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models]]
- 目标：[[Papers/2612.02451|Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers]]
- 理由：两篇论文都针对循环 Transformer 的推理效率瓶颈提出免训练缓存方法：前者压缩循环轴上的视觉 KV 缓存，后者在 Looped-DiT 上做免训练步级缓存，均以不改变模型、不重新训练为前提。

## 2611.25595 → 2612.12494 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2611.25595|LoopedWAM: Looped World Action Models for Elastic Inference]]
- 目标：[[Papers/2612.12494|Looped Foundation Transformer for Video Geometry]]
- 理由：两篇论文都采用“prelude–共享循环 core–coda”的权重共享循环 Transformer 结构，并让同一组共享块在多次迭代中重复执行以增加有效深度而不增加参数。LoopedWAM 明确以 3 块 prelude、6 块共享 core、3 块 coda 循环执行；LoFT 也以两个各自跨迭代共享权重的循环 Transformer 块重复执行。

## 2611.27610 → 2607.11116 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.27610|Circular Predictive Coding Unlocks Effective Depth]]
- 目标：[[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 理由：两文都关注深度均衡/隐式迭代模型是否真正进行有效计算：前者证明环形预测编码网络的零能量平衡态等价于DEQ固定点并可用平衡传播训练；后者通过受控实验揭示带学习初始化的DEQ发生惰性恒等坍缩、求解退化为复制初始状态。二者共同追问隐式迭代计算的有效性与固定点性质。

## 2611.28575 → 2611.32067 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2611.28575|LoopSight: Looped Vision Transformers with Gated Prediction Memory]]
- 目标：[[Papers/2611.32067|LoopDVR: Looped Transformer for Efficient Dense Visual Recognition]]
- 理由：两篇论文都采用循环 Transformer 的共享核心/权重复用机制，并引入深度特定的轻量适配或门控来保留层间差异；LoopSight 的共享核心与 LoopDVR 的循环骨干共享属于可辨识的具体机制。

## 2611.29171 → 2612.04683 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.29171|What Makes Recurrence Generalize Across Lengths?]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两篇论文都研究循环 Transformer 在训练范围之外继续增加循环计算时的泛化/收益问题：前者考察循环深度外推在状态追踪任务上的边界，后者考察额外循环收益递减时是否应改为分支更宽，核心问题都是循环计算的可扩展性。

## 2611.29462 → 2611.33722 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2611.29462|MoR4Rec: Mixture-of-Recursion for Sequential Recommendation]]
- 目标：[[Papers/2611.33722|Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models]]
- 理由：两文都在共享 Transformer 块的循环架构上使用学习到的门控/路由器为不同输入分配递归深度，并配合 KV 复用或缓存；机制具体一致（token 级动态递归深度+门控），但任务域不同。

## 2611.29704 → 2611.39477 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.29704|Loop-Count Schedules in Looped Transformers: An Empirical Study]]
- 目标：[[Papers/2611.39477|MoTA: Moment-Tilted Attention for Looped Transformers]]
- 理由：两篇都研究循环 Transformer 的循环次数/循环计算如何影响训练与推理表现：2611.29704 研究训练时循环次数采样下界对门控与收敛的影响，MoTA 研究如何让一轮注意力读取显式引导下一轮读取以改善循环计算效果。二者共享“循环 Transformer 中循环计算如何被有效利用”的问题，但一个关注循环次数调度、一个关注跨循环注意力目标。

## 2611.30205 → 2611.25369 · `shares_bottleneck` · 0.83

- 来源：[[Papers/2611.30205|PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency]]
- 目标：[[Papers/2611.25369|Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models]]
- 理由：两文都指出循环语言模型解码时每循环重复读取 KV 状态是核心瓶颈：FoldCache 通过折叠循环轴视觉 KV 降低缓存，PackLoop 通过行打包减少每 token 的 KV 读取行数。

## 2611.30844 → 2611.36567 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.30844|DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers]]
- 目标：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 理由：两篇论文都研究循环 Transformer 在匹配参数/计算预算下的有效训练与扩展：DyLoMo-DiT 通过权重共享循环与稀疏专家解耦参数、计算与深度；Loo-P 通过结构化残差与超参数迁移使循环 Transformer 在匹配计算下保持有效学习率。二者共享“循环 Transformer 如何在匹配计算下有效扩展”的问题。

## 2611.31094 → 2611.03526 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.31094|Unlocking the Power of Loops in Pretrained LLMs with Loop Residuals]]
- 目标：[[Papers/2611.03526|Library of Layers (LoL): Adaptively Ordering Transformer Layers at Runtime]]
- 理由：两篇论文都针对循环 Transformer 中早期循环输出被压缩进狭窄残差通路、限制后续循环利用信息的问题，分别提出循环感知键/残差窗口与动态层库路由来改善跨循环信息流。

## 2611.32067 → 2612.10823 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2611.32067|LoopDVR: Looped Transformer for Efficient Dense Visual Recognition]]
- 目标：[[Papers/2612.10823|TinyLoop: Selective Block Looping Makes Parameter-Efficient DiTs]]
- 理由：两篇论文都采用“分组后组内共享 Transformer 块权重、以轻量深度特定变换/循环索引区分各次执行”的具体机制：LoopDVR 用表示相似度分组、组末层初始化与逐层 Loop Adapter，TinyLoop 用分组深度剪枝、保留块循环与循环索引嵌入，机制具有可辨识的具体共性。

## 2611.33468 → 2202.05826 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2611.33468|Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models]]
- 目标：[[Papers/2202.05826|End-to-end Algorithm Synthesis with Recurrent Networks: Extrapolation without Overthinking]]
- 理由：两篇论文都围绕“权重共享循环网络在测试时增加迭代次数”的机制展开：前者用更深循环执行产生的偏好作为监督写回共享循环核心，后者用 recall 架构与渐进损失使循环网络在测试时可迭代数千次而不退化。双方证据均明确涉及共享循环块与迭代深度扩展。

## 2611.33722 → 2610.30128 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.33722|Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models]]
- 目标：[[Papers/2610.30128|Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation]]
- 理由：两篇论文都研究循环/共享权重模型中的自适应深度与早退问题：LoopRec 用物品级门控决定递归深度，FLUENT 用退出门控学习何时停止循环，问题高度一致。

## 2611.36567 → 2612.02451 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 目标：[[Papers/2612.02451|Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers]]
- 理由：两篇论文都关注循环 Transformer/循环 DiT 在固定参数下通过重复共享块增加计算深度所带来的训练与推理效率问题：Loo-P 研究循环次数与唯一深度变化时的有效学习率与超参数迁移，LoopCache 研究循环 DiT 采样时每步重复运行共享块导致的推理缓慢，并利用循环更新信号自适应缓存。

## 2611.36567 → 2612.11715 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 目标：[[Papers/2612.11715|LoopViM: Looped Visual Memory Transformer]]
- 理由：两文都采用 sandwich 拓扑（Prelude–共享 Core 重复 R 次–Coda）并在循环核心内做残差/状态分配设计：Loo-P 用模块级与访问级残差系数调节每次访问的残差更新，LoopViM 在共享循环视觉核心内维护持续工作记忆并做 Gather/Broadcast 交换。共享的是具体的 sandwich 循环核心机制。

## 2611.37814 → 2612.15928 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.37814|Rectifying Latent Dynamics inside Looped Transformers]]
- 目标：[[Papers/2612.15928|LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine]]
- 理由：两篇论文都关注循环Transformer在测试时增加循环深度时的稳定性与深度外推问题：RLD分析过度思考与后期漂移并稳定高循环深度，LoopBit则处理低比特循环模型在深层循环下门控关闭、推理崩溃的问题。

## 2611.38227 → 2612.11435 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.38227|LoopVGGT: Training-Free Looped Vision Geometry Transformers]]
- 目标：[[Papers/2612.11435|Latent Depth Recursion Reveals Post-Training Dynamics in Multimodal LLMs]]
- 理由：两篇论文都研究冻结预训练模型上的免训练循环/递归推理是否有效：LoopVGGT 在冻结多视图几何模型上于推理时引入循环并取得提升；2612.11435 则检验免训练循环方法在完整后训练流程后是否仍保留递归预算，并发现其增益可能消失。二者围绕同一问题——免训练循环推理在已训练模型上的有效性与边界——形成直接对话。

## 2611.40542 → 2612.17080 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2611.40542|Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video]]
- 目标：[[Papers/2612.17080|LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers]]
- 理由：两篇论文都关注循环 Transformer 在推理阶段的计算分配问题：2611.40542 通过只循环问题 token 与潜槽并学习何时停止来降低循环推理成本；2612.17080 通过 prefill 中途退出、仅让末尾 token 进入剩余 Core 轮次来削减 prefill 计算与持久 KV。二者都针对循环深度带来的推理开销并设计选择性/提前退出机制。

## 2612.04683 → 2608.04879 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇论文都研究循环 Transformer 中“额外计算应如何花费”的问题：2608.04879 在固定单块循环 ViT 上比较循环深度与独立参数化深度在匹配 FLOPs/参数内存下的权衡；2612.04683 在循环语言模型中比较“继续循环更深”与“分支更宽”在等 FLOPs 下的效果。二者共享“循环深度 vs 其他计算扩展方式的权衡”这一核心问题，双方均有明确问题陈述证据。

## 2612.08401 → 2612.12889 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2612.08401|Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering]]
- 目标：[[Papers/2612.12889|Depth Is Not Enough: Compositional Generalization in Looped Transformers]]
- 理由：两篇论文都研究循环推理模型在迭代计算中的失败与改进：push 针对失败尝试停滞在错误答案/不动点的问题，2612.12889 针对循环 Transformer 在需推断操作数位置时无法外推的问题；二者共享“循环迭代计算为何失败、如何诊断与修复”的研究问题。

## 2612.12434 → 2612.17080 · `addresses_same_problem` · 0.83

- 来源：[[Papers/2612.12434|RiboLoop: A parameter-efficient and interpretable RNA foundation Model]]
- 目标：[[Papers/2612.17080|LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的计算效率与参数共享问题：RiboLoop 通过共享层循环提升计算深度并追踪迭代精化，LoopExit 通过 prefill 中途退出减少循环轮次的计算与 KV 开销。二者共同关注循环 Transformer 中重复计算的组织与效率。

## 2612.14915 → recycler-hidden-state-recycling · `alternative_to` · 0.83

- 来源：[[Papers/2612.14915|Scaling Latent Width: Dynamic-Width Looped Transformers for Non-Monotonic Constraint Satisfaction]]
- 目标：[[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]
- 理由：两者都试图在不增加参数的情况下扩展潜空间计算：DWLB 在单次预测内沿宽度轴并行维护多个隔离假设槽，Recycler 则跨解码步回收上一 token 的隐藏状态；二者是扩展潜空间计算的不同替代路线。

## 2612.15632 → 2612.16395 · `uses_same_mechanism` · 0.83

- 来源：[[Papers/2612.15632|When Do Two Hops Suffice? Learning Reusable Composition in Looped Transformers]]
- 目标：[[Papers/2612.16395|Thinking is Talking: Looped Transformers Natively Support Latent Communication]]
- 理由：两篇论文都利用标准全因果循环 Transformer 的共享循环接口与连续隐状态：Wait-CS 通过保持/收缩等待状态使循环可外推，NLC 则直接复用同一循环接口在实例间传递隐状态。二者共享“循环接口作为可复用状态通道”的具体机制。

## 2106.04279 → 2611.25210 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2106.04279|Staircase Attention for Recurrent Processing of Sequences]]
- 目标：[[Papers/2611.25210|Recurrent Vision Language Models Solve the Shell Game]]
- 理由：两篇论文都采用“在注意力层内对自身输出递归重算键值/隐藏状态”的具体机制：Staircase/Ladder通过共享权重Transformer core对token递归处理N步并缓存隐藏状态；RecurrentVLM明确受Recurrent Transformer启发，在每层用自身输出经同一投影重算键值形成递归KV缓存。二者共享有辨识度的递归KV/状态重算机制，但应用域不同（语言建模 vs 视频状态追踪）。

## 2402.01107 → 2609.39892 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2402.01107|Simulation of Graph Algorithms with Looped Transformers]]
- 目标：[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]
- 理由：两文都研究循环 Transformer 的共享层在多次循环中实际执行何种计算：前者构造性证明固定权重循环 Transformer 可逐步模拟图算法，后者检验每个循环是否重复同一计算及状态如何选择冻结层的转移。

## 2405.16039 → 2603.04971 · `predecessor_of` · 0.82

- 来源：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 目标：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 理由：2405.16039 提出 MoEUT，通过 MoE 和层分组实现共享层 Transformer 的高效训练；2603.04971 提出 MOUE，通过跨层复用专家池扩展 MoE 容量。后者引用了前者作为相关工作，并在此基础上进一步探索了跨层专家复用。

## 2409.15647 → 2609.34488 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 目标：[[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]
- 理由：两篇论文都研究循环 Transformer 的深度自适应能力：前者通过步数依赖训练与自适应推理实现长度泛化，后者发现循环 RL 策略存在深度特化并提出深度弹性后训练，核心问题都是循环深度能否按需变化并保持可靠性能。

## 2502.07827 → 2511.07384 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 目标：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 理由：两篇论文都通过迭代共享块（隐式SSM的固定点迭代和深度循环模型的循环）来增强模型能力，并关注训练效率。隐式SSM通过固定点迭代实现非线性状态转移，而2511.07384通过循环改造将预训练模型转换为深度循环模型。它们都涉及循环架构中的迭代机制，但具体实现和目的不同。

## 2502.07827 → 2605.26733 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 目标：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 理由：两篇论文都通过迭代至不动点或循环迭代来增强模型表达能力，并关注循环稳定性。隐式SSM通过固定点迭代实现非线性状态转移，而STARS通过谱半径正则化稳定循环语言模型的动力学。它们都涉及循环架构中的稳定性问题，但具体机制不同（固定点迭代 vs 谱正则化），因此属于共享'循环稳定性'这一宽泛机制，但具体实现有差异。

## 2507.10524 → 2606.18208 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2507.10524|Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation]]
- 目标：[[Papers/2606.18208|Looped World Models]]
- 理由：两篇论文都采用“共享层栈递归 + 轻量路由器/退出门实现token级或转移级自适应深度”的具体机制：MoR用轻量路由器为每个token分配递归深度，LoopWM用轻量退出门按转移复杂度决定循环深度。机制具体且一致。

## 2511.07384 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.82

- 来源：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究深度循环语言模型的训练与推理成本问题：前者通过循环改造、循环次数课程与数据课程降低训练成本并利用测试时计算，后者研究不动点假设下截断反传、终端KV共享等削减随循环深度增长的成本，问题高度相关。

## 2602.10520 → 2609.34218 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2602.10520|Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models]]
- 目标：[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]
- 理由：两篇论文都针对循环语言模型（Ouro 等）中“共享更新/奖励在循环深度上分配不均”的问题：2602.10520 指出标准 GRPO 只奖励最终潜在状态，与多步循环计算不匹配，提出轨迹级信用分配；2609.34218 发现标准 LoRA 更新偏向后期循环位置，提出循环级掩码与重缩放。二者都研究循环深度上的信用/适配分配失衡。

## 2603.01914 → 2605.11011 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 理由：两篇论文都针对循环语言模型/循环Transformer在推理时使用固定迭代次数导致计算分配次优的问题，提出自适应深度机制。AdaPonderLM实现token级自适应深度，Attractor Models通过不动点求解实现自适应细化，均旨在解决固定迭代次数的局限性。

## 2603.08082 → 2606.26488 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：两篇论文都研究递归推理模型（TRM/HRM类）在受控条件下的行为与失效模式：前者在匹配块传递预算下研究迭代计算放置对泛化的影响，并发现自回归TRM无一致收益；后者系统研究递归推理模型压缩时局部预测保留但全局推理崩溃的现象。两者共享“递归推理模型在何种条件下失效/收益有限”的研究问题。

## 2603.19714 → 2605.11011 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 目标：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 理由：两篇论文都关注循环语言模型（LoopLM）的训练和优化，特别是如何通过强化学习或后训练框架提升其推理能力。LoopRPT 提出强化预训练框架，LoopUS 则提出后训练框架，两者都旨在解决循环架构中的信用分配和训练稳定性问题。

## 2604.09168 → 2606.18208 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 目标：[[Papers/2606.18208|Looped World Models]]
- 理由：两篇论文都将循环Transformer/权重共享循环块应用于传统语言建模之外的领域（视觉生成 vs 世界建模），并共同关注循环深度带来的参数效率与任意时/自适应计算。核心问题一致：如何用共享循环块在固定参数下增加有效深度并支持动态计算。

## 2604.12946 → 2608.11233 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两篇论文都通过改造预训练Transformer为循环架构，利用权重共享的循环块实现迭代计算，并采用深度监督或稳定训练策略。具体机制包括：将预训练模型分割为前奏、循环块和尾声，以及中间状态监督。

## 2604.21254 → 2605.20670 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两篇论文都研究循环Transformer架构，并关注循环带来的计算开销问题。Hyperloop通过超连接提升参数效率，LT2通过线性/稀疏注意力降低计算复杂度，两者共享循环Transformer这一具体机制，并都分析了循环带来的收益与成本。

## 2605.07277 → 2605.12466 · `alternative_to` · 0.82

- 来源：[[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 目标：[[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 理由：两文都使用权重共享动力学/不动点求解，但目标不同：分岔模型利用多个稳定平衡点表示多解集，而 Attractor Models 追求单一输入相关的吸引子用于语言建模。分岔模型在相关工作中明确将自己与关注单一唯一不动点的隐式/平衡模型区分开，构成替代关系。

## 2605.12578 → 2606.18206 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 目标：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 理由：两篇论文都使用循环Transformer架构，通过重复应用共享的Transformer块进行迭代推理。2605.12578在信道估计中应用块循环Transformer，2606.18206提出固定点推理模型，两者都涉及循环次数和信号传播问题。但具体机制不同：前者使用带状态记忆的循环块，后者使用固定点收敛停止机制。

## 2605.16343 → 2610.22796 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2605.16343|LoopQ: Quantization for Recursive Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的共享块复用机制：前者研究循环语言模型在低比特量化下的退化与恢复，后者研究循环 Transformer 中共享深度细化之间的信息通路设计。二者均以“共享块循环复用”为研究对象，但具体问题（量化 vs 架构）不同，属于同一问题域下的不同侧面。

## 2605.16343 → 2610.24135 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2605.16343|LoopQ: Quantization for Recursive Transformers]]
- 目标：[[Papers/2610.24135|Inside the Loop: A Mechanistic Study of Weight-Tied Transformers on Depth-Bound Algorithmic Tasks]]
- 理由：两篇论文都研究循环 Transformer 中“共享块被反复迭代时内部状态/计算如何演化”的问题：LoopQ 研究递归块复用下循环间激活分布变化与状态复用导致的量化误差累积，后者研究每次迭代实际计算什么、是否形成可解码的逐迭代中间状态。二者都聚焦循环迭代内部状态轨迹这一具体问题。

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

## 2608.08888 → 2608.26973 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2608.08888|Full-bandwidth transformer]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都针对标准Transformer在推理/预训练中“每token计算与表示能力耦合、无法在固定参数或数据下有效扩展计算”的问题：全带宽Transformer通过潜在反馈把顶层隐藏状态送回栈底，使非言语化状态获得新的深度预算；RecursiveGPT通过递归共享块解耦参数量与每token计算量，在有限数据下扩展计算。二者研究问题一致：如何在不按比例增加参数的情况下为每个token提供更多有效计算。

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

## 2609.19818 → polymorphic-universal-transformer · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两篇论文都在冻结或共享的 Transformer 骨干上通过循环/递归精炼状态，并引入门控或路由控制每步更新：CoReLoop 用 UpdateGate 混合端点、循环专用 LoRA 精炼；PUT 用条件稀疏子空间与深度稀疏调度在共享参数下逐步改变功能，共享“循环精炼 + 门控/路由”的具体机制。

## 2609.21870 → 2611.14947 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 目标：[[Papers/2611.14947|One Block Is Enough: LoopMR for Accelerated MRI Reconstruction]]
- 理由：两篇论文都采用跨迭代/跨发育步的隐藏状态注入或潜变量传递来复用共享计算：NCA 注入教师隐藏通道，LoopMR 在共享 Restormer 块间传递潜变量图像。

## 2609.24042 → 2609.35274 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两篇论文都研究权重共享循环/均衡模型的定点求解与训练：Q-DEQ 关注 DEQ 前向求解器系数选择与低位量化，SheafDEQ 关注隐式 GNN 均衡的唯一性与收敛性。二者共享核心问题——如何让权重共享的定点迭代在保持可训练性的同时获得可靠收敛/部署效率，但侧重点不同（求解器离散化 vs 均衡良定性）。

## 2609.27032 → 2610.08830 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]
- 目标：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 理由：两篇论文都使用“共享权重递归块 + 轻量路由/门控决定每步是否更新”的具体机制：LexLattice 的 NCA 每步乘占用掩码并共享局部更新；MoR-MLLM 用专家选择路由器逐 token 决定是否进入共享子模块。两者都通过共享递归模块与逐步门控实现自适应计算，机制相似度足够具体。

## 2609.27032 → 2610.22075 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都采用“共享权重的小型循环/递归模块反复精炼隐状态”这一具体机制：LexLattice 用 8 步共享局部更新的二维 NCA 整合器；RR-VLM 用共享递归块加线性适配器循环执行。两者都强调以极少参数通过迭代获得额外计算深度，机制辨识度足够。

## 2609.28809 → 2609.34585 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2609.28809|Stream Recursion Model (SRM)]]
- 目标：[[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]
- 理由：SRM 与 TRM4CO 都基于 HRM/TRM 的多流/递归潜状态架构：SRM 用流间注意力替代简单相加，TRM4CO 用 TRM 的权重共享递归块迭代潜状态。二者共享“多流/递归潜状态迭代”的具体机制。

## 2609.34218 → 2609.25778 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]
- 目标：[[Papers/2609.25778|Statistical Gains from Looped Estimation under Parameter Budgets]]
- 理由：两篇都围绕循环/共享参数结构的有效性问题：2609.25778 在共同参数预算下比较循环共享与非共享表示的统计风险，2609.34218 发现循环语言模型中共享 LoRA 更新存在后期循环偏置并提出训练规则使共享更新在整个循环中有效；同属循环共享结构的适配/有效性问题。

## 2609.35748 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2609.35748|Improving Test-Time Scaling with Adaptive Looped Transformers]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两者都采用“共享/递归 Transformer 层 + 逐 token 动态深度分配”的具体机制：TaH2 用逐 token 迭代决策器决定循环深度，Edge-RecViT 用 EARR 为每个 token 预测递归深度。机制可辨识且一致，但任务领域不同（LLM 推理 vs 视觉分类），故为 uses_same_mechanism。

## 2609.37379 → 2610.21594 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2609.37379|Looped Transformers as Optimizers]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两文都研究循环 Transformer 的循环机制：2609.37379 研究循环转移设计，2610.21594 研究循环语言模型解码时利用早期循环状态做前瞻草稿。二者共享循环 Transformer 的循环深度/状态利用这一研究问题。

## 2609.39456 → 2610.22075 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2609.39456|Mutual Equilibrium: Multimodal Representation Learning through Reciprocal Feedback]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都研究视觉-语言模型中的迭代/循环计算：MEQ 用耦合不动点迭代反复精炼两模态表示，RR-VLM 用循环层块增加 VLM 的有效深度；二者都关注“单次前馈融合/固定深度不足、需要迭代计算”这一核心问题。

## 2610.02741 → 2611.28808 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2610.02741|On the Chain-of-Thought Monitorability of Looped Language Models]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇论文都研究循环 Transformer 中随循环深度变化的中间表示可读性/可监控性，并都通过改变循环深度来考察额外隐式计算对可读信息的影响。

## 2610.10625 → 2610.19975 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 目标：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 理由：两篇论文都研究循环 Transformer 在多次循环访问下的内部状态与预算分配：SafeBridge 关注跨循环深度的安全监督与深度特定调制，LatentLoop 关注两次循环访问间的非对称算力分配与残差系数。二者共享“循环深度内部如何分配/调制计算”的问题域，但目标（安全 vs 语言建模效率）不同，属同一主题下的相关问题。

## 2610.10625 → 2610.22075 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都围绕循环 Transformer 的循环深度展开：SafeBridge 研究跨循环深度的安全对齐，RR-VLM 研究对预训练 VLM 剪枝后安装循环深度以复用权重。二者共享“循环深度模型如何改造/对齐”的问题域，但具体问题（安全 vs 参数效率）不同，属同一主题下的相关问题而非同一具体问题。

## 2610.14252 → 2610.31633 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 目标：[[Papers/2610.31633|BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing]]
- 理由：两篇论文都研究循环语言模型（middle-looped架构）的训练与推理效率问题：2610.14252关注跨深度训练代价高、如何用固定优先训练压缩自适应深度训练；2610.31633关注循环推理时KV-cache随循环次数线性增长、如何通过随机深度预训练与BeNice!后训练实现KV-shareability。二者同属循环语言模型效率优化问题，但具体目标不同（训练算力 vs 推理内存），故取addresses_same_problem。

## 2610.14594 → 2611.19827 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 目标：[[Papers/2611.19827|When Does Reusing Layers Help Multimodal Embeddings?]]
- 理由：两篇论文都研究循环/迭代计算是否真正带来收益以及如何控制循环深度：SpikCTU 用置信度早退自适应调整循环步数，LoopVL 论文则系统检验额外循环遍数是否提升检索嵌入；共同关注循环计算的有效性与自适应控制。

## 2610.14982 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `shares_bottleneck` · 0.82

- 来源：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都研究循环/递归深度分配在训练分布外的失效：SpikCTU 揭示深图上过早宣布可达（premature flood），Edge-RecViT 揭示全参数共享导致表征坍塌与深度分配坍塌；两者共享“递归深度分配在超出训练范围时退化”的瓶颈，且双方证据均明确描述该失效。

## 2610.14982 → universal-speech-transformer · `shares_bottleneck` · 0.82

- 来源：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都关注循环/迭代推理在训练分布之外（更深或更多步）的可靠性问题：SpikCTU 指出循环脉冲状态会导致预测波动与过早停止，Universal Speech Transformer 指出动态深度往往偏小需设最小深度；两者共享“迭代深度在训练范围外不稳定”的瓶颈，且双方证据均明确提及该问题。

## 2610.14982 → 1909.11942 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 目标：[[Papers/1909.11942|ALBERT: A Lite BERT for Self-supervised Learning of Language Representations]]
- 理由：两篇论文都采用循环/共享参数的消息传递或 Transformer 处理器：ALBERT 跨层共享全部参数；2610.14982 的循环算法推理器用约 20 万参数的 GRU 消息传递步在数百步中复用。二者共享有辨识度的具体机制——权重共享的循环处理器。

## 2610.14998 → 2610.19552 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两篇论文都采用共享块循环加无参数输入再注入的循环深度架构，并在训练时从 Poisson 分布采样循环次数、使用截断反向传播；Tab-Loop 的输入再注入与 TTF 的拼接式输入注入对应。共享机制具体且有辨识度。

## 2610.16368 → 2611.07211 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2610.16368|LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers]]
- 目标：[[Papers/2611.07211|Not All Loops Cost the Same: Phase-Dependent Depth for Serving Looped Transformers]]
- 理由：两篇都针对循环语言模型部署效率：LoopQuant 处理循环共享模块在低比特量化下的跨循环分布漂移与误差传播，LoopDuet 处理循环 Transformer 服务时预填充/解码循环预算耦合；同属循环模型高效部署问题。

## 2610.17877 → 2610.23036 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：LoopREG 与 Part II 都采用“把表示监督/输入写入共置于共享循环块、并在推理时增加循环次数以换取精度”的具体机制：LoopREG 把循环块放在受表示监督的深度并在推理时扩展 K_infer；Part II 则系统研究 prelude–loop–coda 包络与持续输入注入对循环深度收益的影响。二者共享可辨识的“受监督共享循环 + 推理期深度扩展”机制组合。

## 2610.34639 → 2612.15632 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2610.34639|Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models]]
- 目标：[[Papers/2612.15632|When Do Two Hops Suffice? Learning Reusable Composition in Looped Transformers]]
- 理由：两篇论文都研究循环语言模型/循环 Transformer 中跨循环的表示传递与两跳组合检索：前者分析 Ouro 中后轮循环的查询如何重定向两跳检索、能否移植到早轮；后者研究浅层监督下循环 Transformer 的等待状态漂移如何导致深度组合失败，并用 Wait-CS 保持等待状态。共同问题是跨循环状态/查询接口是否可复用，属于同一研究问题。

## 2610.40325 → 2610.14456 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的循环次数/深度选择问题：前者系统比较不同循环设计与循环数对质量的影响，后者理论刻画训练后循环块可安全外推的深度窗口，问题高度一致。

## 2610.40325 → 2611.19446 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 目标：[[Papers/2611.19446|Architectures and KV Replay for Depth-Recurrent Language Models]]
- 理由：两篇论文都研究循环 Transformer 在参数/算力/推理内存约束下的设计选择：前者系统比较全栈循环、中段循环、循环专属适配器与并行循环等设计，并指出循环收益随约束变化；后者研究深度循环模型推理时 KV 内存随循环深度增长的问题，比较循环混合、专用工作区与跨迭代 KV 重放等设计。二者共同关注循环深度带来的资源约束与设计权衡。

## 2611.02333 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.82

- 来源：[[Papers/2611.02333|When Does Adaptive Halting Win? Selection Rules Matter in Looped Language Models]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都研究循环/递归 Transformer 在推理时按输入动态决定停止或递归深度（自适应早退），以在精度预算内节省计算；问题设定一致，分别面向语言模型与视觉 Transformer。

## 2611.05304 → 2611.40037 · `shares_bottleneck` · 0.82

- 来源：[[Papers/2611.05304|LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers]]
- 目标：[[Papers/2611.40037|Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers]]
- 理由：两篇论文都指出循环 Transformer 的同一瓶颈：每个循环步各自存储/遍历 KV，导致 KV cache 随循环步数线性增长、顺序递归使解码代价高。LoopVQ 直接以该 KV 增长为动机，LoopAhead 则以顺序递归与重复验证开销为动机。

## 2611.06206 → 2611.37142 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2611.06206|Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining]]
- 目标：[[Papers/2611.37142|Towards One-Loop Inference for Looped Language Models]]
- 理由：两文都研究循环Transformer在固定预算下用重复共享块替代更多独立层，并评估循环深度对语言建模/语法泛化的影响；前者比较循环与48层标准模型，后者用晚状态预测减少循环次数。

## 2611.08236 → 2611.14947 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2611.08236|Beyond Quadratic Attention: Separable Gaussian Operators for ODE Vision Transformers]]
- 目标：[[Papers/2611.14947|One Block Is Enough: LoopMR for Accelerated MRI Reconstruction]]
- 理由：两文都采用跨深度共享同一 Transformer 块的循环权重共享机制：SSoG 论文将其实例化于循环 Transformer，LoopMR 在每次迭代复用同一个 Restormer 块。

## 2611.16265 → 2611.27962 · `shares_bottleneck` · 0.82

- 来源：[[Papers/2611.16265|Rectified Looped Transformer]]
- 目标：[[Papers/2611.27962|Model Carving: Training Transformers That Optimize Their Own Topology]]
- 理由：两篇论文都指出循环 Transformer 的循环深度/计算分配是固定或均匀的：RLT 批评直接反馈使隐状态尺度增长、扰动放大且对循环次数敏感，Model Carving 批评 Transformer 每层以固定顺序执行同构子层、架构在训练前固定。二者共享“循环/深度结构固定、缺乏按需分配”的具体瓶颈，但方法路线不同（流启发插值反馈 vs 训练中门控移除子层），故不判为 addresses_same_problem。

## 2611.19446 → 2611.30581 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2611.19446|Architectures and KV Replay for Depth-Recurrent Language Models]]
- 目标：[[Papers/2611.30581|A Pipeline-Parallel System for Depth-Recurrent Models]]
- 理由：两文都针对深度循环Transformer的实际部署瓶颈：前者研究跨迭代KV缓存共享以降低推理内存，后者研究循环感知流水线并行以降低训练显存并提升吞吐。

## 2611.19446 → 2612.04683 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2611.19446|Architectures and KV Replay for Depth-Recurrent Language Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两文都针对深度循环语言模型中循环深度带来的推理成本问题：前者研究跨循环 KV 状态共享以降低内存，后者研究以并行分支替代额外串行循环以降低延迟，问题域一致。

## 2611.19827 → 2611.32175 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2611.19827|When Does Reusing Layers Help Multimodal Embeddings?]]
- 目标：[[Papers/2611.32175|LoopFit: Retrofitting Pretrained Diffusion Transformers with Recurrent Refinement]]
- 理由：两文都追问“给预训练模型加装循环层是否真能带来收益”，并都通过受控对照区分额外计算被使用与额外计算真正提升性能；研究问题高度一致。

## 2611.19896 → 2611.05234 · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2611.19896|LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models]]
- 目标：[[Papers/2611.05234|ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals]]
- 理由：两篇论文都基于循环Transformer的共享块重复执行机制：LoopSkim利用循环语言模型每个中间深度的读出头做投机验证，ARLoop则在全栈循环Transformer中重复共享层栈并改进跨深度残差聚合。

## 2611.22737 → 2611.28808 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2611.22737|Proximal Targets: Training Looped Refiners on Problems with Many Correct Answers]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇论文都研究循环精炼器/循环 Transformer 的深度监督与中间状态行为：前者指出单一存储答案的深度监督导致混合损失下界，后者研究逐循环监督与中间状态可读性。二者共同关注循环模型在深度监督下的中间状态与目标选择问题。

## 2611.31513 → 2611.34821 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2611.31513|How to build and train your recurrent-depth model: A fixed-point perspective]]
- 目标：[[Papers/2611.34821|LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?]]
- 理由：两篇论文都追问循环/权重共享架构中“重复访问参数”本身的价值与理论依据：2611.31513 从不动点与 Halpern 迭代视角分析循环深度模型的输入注入与截断反向传播，2611.34821 在匹配预算下分离参数重访本身的贡献并发现其几乎为零。二者共享“循环/参数重访是否以及为何有效”这一核心问题。

## 2611.33722 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.82

- 来源：[[Papers/2611.33722|Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都在权重共享的循环/递归 Transformer 上使用学习到的门控或排序器为不同输入/token 分配递归深度并提前退出，机制具体一致（动态递归深度+学习门控），但分别用于语言/机器人任务与视觉分类。

## 2612.08401 → 2612.14712 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2612.08401|Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering]]
- 目标：[[Papers/2612.14712|Direct Mixture Optimization: Your Looped Language Model is Secretly a Finite Mixture Model]]
- 理由：两篇论文都研究循环语言/推理模型在迭代深度上的行为与改进：push 通过推理时引导帮助被困轨迹逃逸，DMO 通过混合似然目标改善自适应退出深度；二者共享“循环深度迭代中的训练/推理信号与深度利用”问题。

## 2612.10513 → 2611.34821 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 目标：[[Papers/2611.34821|LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?]]
- 理由：两篇论文都针对循环 MoE 模型：前者研究其解码时的专家内存带宽瓶颈并提出投机解码，后者研究循环 MoE 中参数重访本身的收益，均聚焦循环 MoE 的实际效率与收益问题。

## 2612.13385 → 2611.27962 · `addresses_same_problem` · 0.82

- 来源：[[Papers/2612.13385|Scaling Looped Language Models: Regularization and Efficiency in Depth]]
- 目标：[[Papers/2611.27962|Model Carving: Training Transformers That Optimize Their Own Topology]]
- 理由：两文都研究循环 Transformer 中权重共享/重复执行带来的正则化与泛化收益：Model Carving 在循环族上验证计算最优优势，MiMiMo 在 700B MoE 上验证循环的自正则化与 token 效率。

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

## 2604.07822 → 2609.33144 · `addresses_same_problem` · 0.80

- 来源：[[Papers/2604.07822|Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers]]
- 目标：[[Papers/2609.33144|Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers]]
- 理由：两文都研究循环深度 Transformer 的深度外推/长度泛化及其失效（过度思考、超出训练视野后崩溃），问题高度一致；但双方未明确互相引用，证据为各自问题陈述，故置信度略低于 0.82。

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

## 2609.15498 → 2610.14982 · `shares_bottleneck` · 0.80

- 来源：[[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇论文都关注循环/迭代推理器在训练分布之外（更深、更大或分布外输入）的失败：BVIT 论文发现堆叠 ViT 在远离数据流形时特征扩张、跨患者敏感度离散度大，而权重共享模型更中性；premature flood 论文发现循环算法推理器在深且稠密的图上过早宣布节点可达。共享的瓶颈是“循环/迭代模型在分布外深度或规模上的行为不可靠”，但具体任务与机制不同，故置信度略低。

## 2609.35751 → 2012.04124 · `uses_same_mechanism` · 0.80

- 来源：[[Papers/2609.35751|How to Loop MoE: Flatten the Experts, Untie the Attention]]
- 目标：[[Papers/2012.04124|Parameter Efficient Multimodal Transformers for Video Representation Learning]]
- 理由：Foil 与多模态 Transformer 论文都在 Transformer 中做跨层参数共享以减少参数：Foil 让专家与路由器跨循环共享、仅注意力逐遍独立，多模态论文让每个 Transformer 内部各层共享参数并配合低秩分解；共享权重这一具体机制相同，但 Foil 额外涉及 MoE 专家布局，故置信度略低于 0.82 门槛之上但接近。

## 2410.20672 → 2502.17416 · `addresses_same_problem` · 0.78

- 来源：[[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 目标：[[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 理由：两文都研究“用循环/参数共享 Transformer 以更少参数获得深度推理能力”这一核心问题：2410.20672 将预训练 LLM 转为递归 Transformer 并保持性能；2502.17416 论证循环模型以少参数模拟深网络并展现推理归纳偏置。研究问题高度一致，但双方卡片未提供互相引用或直接对比证据，故置信度低于 0.82。

## 2604.15259 → 2612.12889 · `addresses_same_problem` · 0.78

- 来源：[[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 目标：[[Papers/2612.12889|Depth Is Not Enough: Compositional Generalization in Looped Transformers]]
- 理由：两文都追问循环 Transformer 在测试时增加迭代能否外推到更难问题，以及哪些架构/机制决定这种外推；前者从不动点稳定性理论分析 recall 与外层归一化，后者从语法推断与操作数访问角度归因外推失败。问题高度一致但切入角度不同，证据未达到 0.82。

## 2604.21254 → 2608.15062 · `addresses_same_problem` · 0.78

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两文都针对循环Transformer在深度匹配/等计算下通常不如非循环基线的问题，提出改进的循环架构以提升参数效率并保持计算效率；研究问题高度一致（如何让循环深度在参数效率与建模质量间取得优势），但具体机制不同（超连接 vs 门控），故主关系定为同一问题。

## 2605.03999 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.78

- 来源：[[Papers/2605.03999|RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都采用循环深度/权重共享 Transformer 块重复应用，并结合 token 级自适应计算（ACT halting 或 EARR 动态深度分配）来按需分配计算。共享机制具体且可辨识：共享块循环 + token 级动态深度。但双方未互相引用或对比，且任务不同（医学分割 vs ImageNet 分类），因此置信度略低于 0.82。

## 2606.31779 → 2610.11472 · `addresses_same_problem` · 0.78

- 来源：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两文都针对潜在推理中自回归潜在 token 生成造成的串行延迟瓶颈，提出用循环 Transformer 对并行潜在块/工作区进行迭代精炼，研究问题高度一致；但双方未互相引用，故未达0.82。

## 2608.06727 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.78

- 来源：[[Papers/2608.06727|bioMoR: Biology-Guided Mixture-of-Recursions for Effective Genomic Learning]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都基于 Mixture-of-Recursions 式的 token 级动态递归深度分配：bioMoR 用 MoR 路由决定每个基因/通路 token 的递归步数，Edge-RecViT 用 EARR 为每个视觉 token 分配递归深度。共享'MoR 式 token 级动态递归深度'这一有辨识度的具体机制，但未显示直接引用或沿用，置信度较高但未达 0.82。

## 2608.18222 → 2610.14456 · `addresses_same_problem` · 0.78

- 来源：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究循环深度模型在测试时增加迭代/深度时的外推行为与失效边界：前者测量有限时间动力学状态并给出深度安全条件，后者理论刻画训练深度 K 后冻结块可安全外推的测试深度窗口。问题高度一致，但双方未明确互相引用，故未达 0.82。

## 2610.35556 → 2611.19649 · `addresses_same_problem` · 0.78

- 来源：[[Papers/2610.35556|LoopFold: Parallelizing Recurrent Depth in Looped Transformers]]
- 目标：[[Papers/2611.19649|LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers]]
- 理由：两文都针对循环 Transformer 因循环间串行依赖导致解码延迟高的问题，并都通过并行化不同循环深度的计算来缓解；但 LoopFold 侧重训练期预测-校正折叠深度，LoopFill 侧重免训练投机解码，问题高度一致但方法路径不同。

## 2612.15632 → 2612.12889 · `addresses_same_problem` · 0.78

- 来源：[[Papers/2612.15632|When Do Two Hops Suffice? Learning Reusable Composition in Looped Transformers]]
- 目标：[[Papers/2612.12889|Depth Is Not Enough: Compositional Generalization in Looped Transformers]]
- 理由：两文都研究循环 Transformer 在训练深度之外的外推失败，但 2612.12889 聚焦操作数位置推断，2612.15632 聚焦等待状态漂移与一致性训练，问题相关但侧重点不同。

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

## 2107.05407 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.72

- 来源：[[Papers/2107.05407|PonderNet: Learning to Ponder]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两者都关注“按输入/token 动态分配计算深度以节省计算”，但 PonderNet 是通用可微停机概率模型，Edge-RecViT 是视觉 Transformer 的 token 级递归深度分配，问题设定与机制差异较大，仅属同一主题下的弱相关，证据不足以给出高置信关系。

## 2510.10089 → 2610.14982 · `shares_bottleneck` · 0.72

- 来源：[[Papers/2510.10089|What Makes Looped Transformers Perform Better Than Non-Recursive Ones]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇论文都触及循环/迭代推理器在超过训练深度后继续运行时的退化问题：2510.10089 讨论 Looped-Attn 的训练动态与景观，2610.14982 则直接展示循环算法推理器在深图上过早宣布可达（premature flood）。但 2510.10089 并未明确讨论“深度外推失败”这一瓶颈，证据间接，故置信度低于 0.82。

## 2602.05999 → 2607.12945 · `transfers_idea_from` · 0.72

- 来源：[[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 目标：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 理由：RecRec明确将TRM（Tiny Recursion Model）的双状态递归推理思想迁移到序列推荐任务中，将TRM的answer state对应为潜在兴趣M，scratchpad对应为中间推理状态S。但TRM并非2602.05999这篇论文，2602.05999提出的是IRU架构和计算受限策略的形式化。两篇论文之间没有直接的引用或沿用关系，只是都涉及递归计算的思想，关系较弱。

## 2603.21676 → 2606.18524 · `shares_bottleneck` · 0.72

- 来源：[[Papers/2603.21676|Thinking Deeper, Not Longer: Depth-Recurrent Transformers for Compositional Generalization]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两文都面对循环/深度循环 Transformer 在深循环下的训练稳定性瓶颈：2603.21676 用 LayerScale、身份偏置门控循环等技巧实现 20+ 步稳定循环；2606.18524 则系统分析并证明需要 1/N 残差缩放才能避免深循环下隐藏状态爆炸。两者共享“深循环不稳定”这一瓶颈，但未互相引用，且一为架构技巧、一为缩放理论，故置信度低于 0.82。

## 2605.03999 → 2610.05109 · `uses_same_mechanism` · 0.72

- 来源：[[Papers/2605.03999|RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction]]
- 目标：[[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 理由：两篇论文都使用循环 Transformer（共享块重复迭代）并结合 MoE 与自适应/动态深度分配：RD-ViT 用共享 ViT 块循环 + ACT + 可选 MoE；LoopMoEVR 用循环 MoE + 动态深度预测器。共享机制具体（循环共享块 + MoE + 动态深度），但应用领域（医学分割 vs 4K 视频复原）和具体设计差异较大，且双方未互相引用或对比，置信度低于 0.82。

## 2605.06510 → 2609.13640 · `uses_same_mechanism` · 0.72

- 来源：[[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 目标：[[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]
- 理由：两文都采用权重共享的单层/单块循环Transformer替代多层独立堆叠：前者在表格基础模型上构建nanoTabPFN_looped重复单层六次，后者在时间序列基础模型上用单个共享块做ODE式循环更新。共享“权重绑定循环块”这一具体机制，但应用领域与训练目标不同，且双方未互相引用，置信度低于0.82。

## 2605.12578 → 2606.18208 · `uses_same_mechanism` · 0.72

- 来源：[[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 目标：[[Papers/2606.18208|Looped World Models]]
- 理由：两篇论文都采用参数共享的循环 Transformer 块进行迭代精炼，并保持参数量固定。但 BRT 用于信道估计并带状态记忆，LoopWM 用于世界建模并加入谱稳定性约束，具体机制有差异，证据不足以给出高置信度。

## 2605.31215 → 2606.14498 · `uses_same_mechanism` · 0.72

- 来源：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 目标：[[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]
- 理由：两文都将生成/预测建模为学习一个单步更新算子的不动点，并用隐式微分/不动点求解器进行训练与推理；但应用领域（掩码生成 vs Kohn-Sham哈密顿量）和具体更新算子差异很大，且无相互引用，属于共享抽象机制而非同一具体机制，置信度中等。

## 2606.18023 → 2608.08888 · `addresses_same_problem` · 0.72

- 来源：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 目标：[[Papers/2608.08888|Full-bandwidth transformer]]
- 理由：两篇论文都关注自回归 Transformer 中每个 token 的计算效率与深度利用问题：2606.18023 研究并行循环 Transformer 的循环数选择（额外循环的收益-成本权衡），2608.08888 研究通过加宽解码反馈通道让隐藏状态重新获得深度预算。二者共享“如何在不增加过多成本的前提下为每个 token 提供更多有效计算/深度”的问题，但具体机制和任务场景差异较大，证据为间接相关，故置信度低于 0.82。

## 2607.22083 → 2610.22796 · `uses_same_mechanism` · 0.72

- 来源：[[Papers/2607.22083|Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都使用权重共享的循环 Transformer（同一层栈多遍前向）作为核心架构，但前者是固定两遍循环用于通用智能体模型，后者在四轮循环中加入因果潜工作区。共享'权重共享循环 Transformer'这一具体机制，但未显示直接引用或沿用，置信度中等。

## 2609.01449 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.72

- 来源：[[Papers/2609.01449|Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两者都研究迭代式神经网络如何跨迭代传递信息并收敛到稳定解：INN 用隐式方程组求解整条隐藏状态序列，2609.01449 用持久隐藏状态迭代求解；但任务与机制差异较大（序列标注 vs 扩散去噪），证据间接，置信度低于 0.82。

## 2609.39892 → 2610.14456 · `addresses_same_problem` · 0.72

- 来源：[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇都研究循环 Transformer 在训练深度之外继续展开时的行为：前者用图游走任务分析每循环计算是否相同及状态路由，后者理论刻画深度外推窗口。研究问题有实质重叠但侧重不同（机制 vs 理论保证），未达到高度一致，故低于 0.82。

## 2610.07730 → 2610.31943 · `addresses_same_problem` · 0.72

- 来源：[[Papers/2610.07730|SanSi: A Looped Typed Decision Model for System 1.5 Thinking]]
- 目标：[[Papers/2610.31943|Agreement rather than normalisation keeps depth reusable in looped language models]]
- 理由：两文都研究循环语言模型在推理时复用循环深度的问题，但 SanSi 关注类型化决策准确率与预算，2610.31943 关注循环边界归一化与训练-推理拓扑一致性，问题不完全一致。

## 2611.05150 → 2611.05304 · `addresses_same_problem` · 0.72

- 来源：[[Papers/2611.05150|What Sets the Serving Speed of Looped Language Models? Measurements and Optimizations Graded by Exactness]]
- 目标：[[Papers/2611.05304|LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers]]
- 理由：两文都针对循环语言模型服务中 KV cache 随循环深度线性增长带来的内存/吞吐瓶颈：前者通过平面打包、内核融合与位置键噪声优化引擎，后者通过沿循环轴的向量量化压缩 KV。问题一致但方法路径不同，证据未达 0.82。

## 2611.28227 → 2611.31154 · `addresses_same_problem` · 0.72

- 来源：[[Papers/2611.28227|Feedback Shortcut: Speculative Decoding for Latent Feedback Transformers]]
- 目标：[[Papers/2611.31154|Attention Latent Feedback]]
- 理由：两文都针对跨位置潜在反馈 Transformer 的顺序依赖问题：前者用状态对齐替身与流水线修正恢复投机解码，后者用注意力读取前一位置更深层输出并两遍并行训练，问题高度相关但方法路径不同。

## 2107.05407 → 2610.20951 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2107.05407|PonderNet: Learning to Ponder]]
- 目标：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 理由：两者都研究“按问题难度自适应决定计算深度/步数”，但 PonderNet 用可微几何停机分布，LEV 用循环语言模型+一致性停止器，机制与任务差异明显，仅属同一问题域下的弱相关。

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

## 2605.03999 → 2609.19818 · `uses_same_mechanism` · 0.70

- 来源：[[Papers/2605.03999|RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction]]
- 目标：[[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]]
- 理由：两篇论文都在冻结/共享主干上通过循环精炼与 LoRA 实现参数高效的自适应计算：RD-ViT 用共享块循环 + 深度 LoRA + ACT；CoReLoop 用循环专用 LoRA + 可选停止头。共享机制具体（循环精炼 + LoRA + 自适应停止），但领域（医学分割 vs 音频深度伪造检测）和具体设计差异较大，且双方未互相引用或对比，置信度低于 0.82。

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

## 2610.05265 → 2611.05304 · `addresses_same_problem` · 0.70

- 来源：[[Papers/2610.05265|Loopy: Low-Bit Quantization Framework for Looped Language Models]]
- 目标：[[Papers/2611.05304|LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers]]
- 理由：LOOPY 与 LoopVQ 都针对循环语言模型（Ouro 等）的量化部署问题，但前者是共享核心权重的后训练量化配置选择，后者是 KV cache 沿循环轴的向量量化；同属循环模型量化主题但具体问题不同，置信度中等。

## 2107.05407 → 2610.09013 · `addresses_same_problem` · 0.68

- 来源：[[Papers/2107.05407|PonderNet: Learning to Ponder]]
- 目标：[[Papers/2610.09013|Enabling Dynamic Computation in Looped LMs]]
- 理由：两者都涉及“按 token/输入难度早退以节省计算”，但 PonderNet 是通用可微停机模型，2610.09013 聚焦循环语言模型的 KV 缓存与全局先验约束，问题与机制差异较大，仅弱相关。

## 2611.19827 → 2611.31094 · `addresses_same_problem` · 0.68

- 来源：[[Papers/2611.19827|When Does Reusing Layers Help Multimodal Embeddings?]]
- 目标：[[Papers/2611.31094|Unlocking the Power of Loops in Pretrained LLMs with Loop Residuals]]
- 理由：两文都追问循环 Transformer 的额外循环是否真正带来收益：前者在视觉-语言嵌入模型中区分查询敏感性与有用性，后者指出既有循环设计把早期循环输出压缩进狭窄通路导致增益边际化，问题相近但任务与结论方向不同。

## 2511.07384 → 2605.26106 · `addresses_same_problem` · 0.65

- 来源：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 目标：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 理由：两篇论文都研究循环Transformer的训练效率，但应用场景不同。2511.07384关注将预训练模型转换为深度循环模型以提升数学推理，而2605.26106关注在掩码扩散语言模型中应用循环以提升训练效率。它们都涉及循环架构的训练计算效率，但具体问题和方法差异较大。

## 2607.12945 → 2607.20519 · `uses_same_mechanism` · 0.65

- 来源：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两篇论文都涉及循环/递归模型中的深度监督和自适应深度，2607.12945提出双状态递归推理和深度监督，2607.20519诊断循环Transformer中的自适应深度。共享的机制是深度监督和循环深度，但具体实现和目的不同，缺乏有辨识度的具体机制证据，因此置信度中等。

## 2609.33270 → 2610.09876 · `uses_same_mechanism` · 0.62

- 来源：[[Papers/2609.33270|Structured Sparse Memory for Recurrent Reasoning]]
- 目标：[[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 理由：两文都使用 TRM 式权重共享递归推理器（深度监督、隐状态反复精炼），但 CHARM 将其用于 ARC 任务条件记忆求解，PaTh 将其嵌入扩散去噪步并通过 ControlNet 驱动冻结扩散模型。共享的递归推理器机制较具体，但应用与耦合方式差异大，且无直接引用/对比证据，置信度低于 0.82。

## 1803.06396 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.60

- 来源：[[Papers/1803.06396|Reviving and Improving Recurrent Back-Propagation]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两文都研究用隐式/不动点方程定义循环网络状态并借助隐函数定理求梯度，以规避逐步展开的代价；但前者聚焦收敛RNN的梯度近似与内存，后者聚焦序列标注的非因果耦合，问题不完全一致，故置信度中等。

## 2103.12803 → 2106.14342 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]]
- 目标：[[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]]
- 理由：两文都研究隐式/不动点网络训练中的稳定性与计算开销问题，但JFB聚焦避免Jacobian线性求解，后者聚焦Jacobian谱半径正则化以稳定不动点求解，问题相关但不完全一致。

## 2106.04537 → 2610.17877 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2106.04537|Can You Learn an Algorithm? Generalizing from Easy to Hard Problems with Recurrent Networks]]
- 目标：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 理由：两文都研究循环/共享块在测试时增加迭代能否带来收益，但任务域（算法外推 vs 扩散生成）与核心问题（逻辑外推 vs 表示监督位置决定循环是否有用）差异较大，属主题相近而非同一研究问题。

## 2106.14342 → 2609.30277 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：两文都关注隐式模型不动点良定性与收敛稳定性，但前者用 Jacobian 正则化稳定 DEQ 训练，后者用 sheaf 正性/次齐次性构造唯一全局吸引均衡，方法路线不同，属同一大主题下的不同问题。

## 2107.05407 → 2611.02333 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2107.05407|PonderNet: Learning to Ponder]]
- 目标：[[Papers/2611.02333|When Does Adaptive Halting Win? Selection Rules Matter in Looped Language Models]]
- 理由：两文都研究循环/递归模型的自适应停止（halting）问题，但 PonderNet 提出可微停止分布的训练方法，而 2611.02333 在冻结循环语言模型上比较停止信号与操作点选择规则，问题侧重不同，属同一主题的弱相关。

## 2110.07732 → 2610.14456 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2110.07732|The Neural Data Router: Adaptive Control Flow in Transformers Improves Systematic Generalization]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究循环/权重共享 Transformer 在训练深度之外展开时的行为（NDR 测试时增加层数，目标文刻画训练深度 K 后外推到 T>K 的窗口），问题有实质重叠，但 NDR 面向系统性泛化任务，目标文是图连通性理论分析，证据不足以给高置信度。

## 2202.05826 → 2610.14998 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2202.05826|End-to-end Algorithm Synthesis with Recurrent Networks: Extrapolation without Overthinking]]
- 目标：[[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 理由：两文都采用“循环共享权重块 + 输入再注入”的具体机制：源论文的 recall 架构在每次迭代拼接原始输入，目标论文的 Tab-Loop 在每次块应用前加回编码输入 X0。但目标论文未引用源论文，且任务域不同，证据为间接相似。

## 2211.09961 → 2609.35274 · `contradicts` · 0.60

- 来源：[[Papers/2211.09961|Path Independent Equilibrium Models Can Better Exploit Test-Time Computation]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：来源论文主张路径无关（收敛到与初始化无关的同一不动点）是利用额外测试时计算提升困难样本准确率的关键；目标论文则把多平衡点/依赖初始化的多吸引子视为资源，并证明唯一平衡点约束会阻碍表示集合值映射。两者在“唯一不动点是否必要/有益”上立场相反，但目标论文未明确引用来源论文，故置信度低于0.82。

## 2301.13196 → 2606.29983 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：两篇论文都涉及循环Transformer的深度外推和计算，但前者是理论构造，后者是训练稳定性，问题差异较大，证据不足。

## 2311.12424 → 2607.27656 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两文都研究循环Transformer中共享块在重复迭代下的行为与训练稳定性，但2311.12424聚焦上下文学习中的不动点迭代与输入注入，2607.27656聚焦语言建模中源驱动自由度与锚点不变性，问题高度相关但不完全一致，且无直接引用证据。

## 2410.11268 → 2610.14456 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2410.11268|Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究循环 Transformer 在训练深度之外继续展开时的行为：前者分析多步梯度下降的收敛与样本复杂度，后者分析冻结块在更深测试深度上的外推窗口。问题有交集但任务与理论框架不同，置信度低于 0.82。

## 2410.15059 → 2609.30277 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：两文都把 GNN 表示定义为不动点并用隐式求解，但 DEAR 用 DEQ 式根求解器与 Anderson 加速，SheafDEQ 用正次齐次更新与 Thompson 度量收缩保证唯一均衡；共享“不动点/隐式求解”框架，但具体机制不同，不足以构成有辨识度的同一机制。

## 2410.20672 → 2610.24135 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 目标：[[Papers/2610.24135|Inside the Loop: A Mechanistic Study of Weight-Tied Transformers on Depth-Bound Algorithmic Tasks]]
- 理由：两文都研究循环/权重共享Transformer的迭代计算，但前者关注预训练LLM的参数共享与部署效率，后者关注循环迭代是否形成可解码的迭代算法，研究问题并不高度一致，证据不足以达到高置信度。

## 2507.02199 → 2511.07384 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 目标：[[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 理由：两篇论文都研究深度循环Transformer的推理能力，但2507.02199关注潜在CoT的存在性探测，2511.07384关注如何高效训练循环模型，研究问题不同，仅共享主题。

## 2507.07996 → 2603.08391 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 目标：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 理由：两篇论文都研究测试时/推理时动态调整Transformer深度（跳过或重复层）以提升效率与性能，但CoLa是纯测试时MCTS搜索，Frey等是训练时自适应循环+记忆库，方法路径不同，且无直接引用证据，故置信度低于0.82。

## 2602.07845 → 2607.12945 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 理由：两篇论文都采用权重共享的循环块在潜在空间进行迭代精炼，并支持测试时计算扩展。但 RD-VLA 面向机器人动作头，RecRec 面向序列推荐的双状态推理，具体机制（动作头分解 vs 双状态解耦）差异较大，共享机制不够有辨识度，置信度低于 0.82。

## 2602.07845 → 2609.21108 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]]
- 理由：两文都用权重共享的残差网络对动作提案做有限步迭代精化，但 RD-VLA 在潜在空间用 TBPTT 与自适应停止，REFINEPPO 在策略前向内以终态提案作高斯均值并固定 K 步，具体机制与训练方式不同，仅属宽泛的迭代动作精化相似。

## 2602.09080 → 2605.26733 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 理由：两篇论文都研究递归/循环 Transformer 在推理时增加循环步数时的性能稳定性与逐步可预测性：RecursiveVLM 用单调递归损失保证每步质量，STARS 用谱半径正则化防止深度扩展崩溃。但二者模态（多模态 LMM vs 语言模型）和具体问题表述不同，证据未显示直接引用或同一问题定义，置信度低于 0.82。

## 2602.09080 → 2609.19107 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2609.19107|How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents]]
- 理由：两文都研究循环/递归 Transformer 的深度复用与计算效率，但 RecursiveVLM 聚焦多模态 LMM 的跨步特征错位与逐步可预测性，2609.19107 聚焦预训练缩放指数与 compute-optimal 配方，研究问题并不高度一致，仅属同一主题，故置信度低于 0.82。

## 2602.11451 → 2604.09168 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 目标：[[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 理由：两篇论文都采用“循环内自蒸馏/一致性训练”这一具体机制：LoopFormer 用捷径一致性损失对齐不同长度轨迹的 logits，ELT 用循环内自蒸馏（ILSD）让中间循环输出与教师路径一致。机制有辨识度且相似，但应用领域不同（语言 vs 视觉生成），且双方未互相引用，置信度低于 0.82。

## 2603.04971 → 2608.04879 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两文都涉及跨深度复用/循环共享参数以解耦参数与计算，但MOUE是MoE专家池跨层复用，bViT是单块循环ViT，具体机制不同，仅共享“深度复用”这一较宽泛概念，未达到有辨识度的具体机制共享，置信度低于0.82。

## 2603.08082 → 2605.20613 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 目标：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 理由：两篇都研究循环/递归架构中迭代计算如何分配以提升语言建模效率，但2603.08082聚焦固定自回归解码器下计算放置的受控比较，2605.20613聚焦极小预算下的高效预训练与任务完成目标。问题有重叠但不完全一致，置信度低于0.82。

## 2603.08391 → 2604.21999 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 目标：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 理由：两文都研究循环Transformer中记忆机制对推理/知识存储的作用，但Frey等聚焦语言建模规模下的自适应循环+门控记忆库，UTM聚焦单块UT+记忆token在Sudoku上的必要性，问题相近但不完全一致，置信度低于0.82。

## 2604.09870 → 2610.34639 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2604.09870|Relational Preference Encoding in Looped Transformer Internal States]]
- 目标：[[Papers/2610.34639|Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models]]
- 理由：两篇都分析 Ouro 循环语言模型的内部循环状态，但前者研究偏好信息的关系性编码，后者研究跨循环查询移植对两跳检索的修复，研究问题不同，仅共享模型与主题。

## 2604.09870 → 2611.28808 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2604.09870|Relational Preference Encoding in Looped Transformer Internal States]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两文都用探针分析冻结循环 Transformer 的逐循环内部状态，但前者研究偏好信息的关系性编码，后者研究事实可读性与多跳推理的因果作用，问题不完全一致。

## 2604.11791 → 2604.21106 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 目标：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 理由：两篇论文都研究循环Transformer的深度循环行为，但一篇是机制分析（不动点、推理阶段），另一篇是缩放定律（量化循环等价参数），研究问题并不高度一致，属于同一主题下的不同问题。

## 2604.11791 → 2605.06510 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 目标：[[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 理由：两文都使用逐层机制分析工具（logit lens/探针、层消融、注意力混合指标）研究Transformer的迭代推理动态，但分析对象不同（循环语言模型 vs 表格基础模型），且无相互引用，机制共享是方法论层面的而非具体可辨识机制，置信度较低。

## 2604.14442 → 2605.20784 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 目标：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 理由：两文都研究HRM/TRM等紧凑递归架构的内部机制，但2604.14442关注共享权重循环中层级结构对语言建模质量的影响，2605.20784关注交互局部性作为机制测量框架，问题相关但不等同，且无直接引用证据。

## 2604.14442 → 2610.33288 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 目标：[[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 理由：两者都采用共享权重Transformer块的递归迭代与截断梯度训练，但前者是语言建模中的快慢双速层级循环，后者是机器人控制中的持久潜状态递归精炼，机制共享但任务与结构不同。

## 2604.21254 → 2610.41720 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 理由：两篇都研究循环 Transformer 在参数/计算效率上的改进，但 Hyperloop 关注参数效率与超连接，UpLoop 关注训练 FLOPs 匹配下的深度增长与循环，问题不完全一致，证据不足以达到高置信度。

## 2604.21254 → 2402.13572 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 理由：两篇论文都采用 begin-middle-end 分块并仅循环中间块的循环 Transformer 机制，但 2604.21254 未明确引用 2402.13572 的 AlgoFormer，且机制描述来源不同，证据不足以达到高置信度。

## 2604.21999 → 2606.29983 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：两文都研究循环Transformer中训练时停止/深度调度对稳定性和外推的影响，但前者聚焦单块UT+ACT的记忆token与初始化陷阱，后者聚焦随机停止调度与RL-Halting。问题有交集但不完全一致，置信度低于0.82。

## 2604.21999 → 2609.15160 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 目标：[[Papers/2609.15160|T-LoopFormer: Token-Level Elastic-Depth Looped Transformers for Latent Reasoning With Dynamic Routing]]
- 理由：两文都关注循环 Transformer 中自适应/弹性计算深度，但前者研究单块 UT+ACT 的记忆 token 与路由器初始化陷阱，后者研究 token 级弹性深度与递归 KV cache 加速，问题相关但并非高度一致。

## 2604.25551 → 2606.22462 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 目标：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 理由：两篇论文都研究循环图模型的表达能力与收敛性，但前者关注理论表达力等价，后者关注实际自适应推理，问题不完全一致。

## 2605.01220 → 2609.30277 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2605.01220|Visual Implicit Autoregressive Modeling]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：两篇论文都采用深度均衡/隐式不动点层作为核心架构，并依赖不动点迭代求解均衡；但 VIAR 面向视觉自回归生成，SheafDEQ 面向图上的 sheaf 传播，具体收缩机制与训练方式不同，且双方未互相引用或对比。共享机制较宽泛，置信度低于 0.82。

## 2605.09165 → 2607.10110 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 理由：两篇论文都研究循环语言模型的早退/自适应计算效率：前者发现循环边界是天然早退点并评估计算-质量权衡，后者提出 CHASE 使循环 Mamba 可执行跳过退出。但前者关注 MoE 稀疏层与循环扩展性，后者关注状态空间骨干的缓存孔问题，研究问题并不高度一致，因此置信度低于 0.82。

## 2605.09226 → 2609.02982 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 目标：[[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]
- 理由：两文都使用不动点迭代求解隐式算子，但具体机制不同：前者是图DEQ中量子模块注入不动点算子并做收缩性分析，后者是PDE算子重铸后用学习到的规范逆算子做不动点迭代。共享“不动点迭代”这一较宽泛机制，缺乏有辨识度的具体共享机制，置信度低于0.82。

## 2605.11011 → 2607.10110 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 目标：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 理由：两篇论文都关注循环/深度复用语言模型的自适应计算与早退问题：LoopUS 用置信度头实现自适应早停，CHASE 用退出门实现可跳过的自适应退出。但 LoopUS 面向 Transformer 后训练改造，CHASE 面向状态空间骨干的缓存孔问题，研究问题并不高度一致，因此置信度低于 0.82。

## 2605.17811 → 2606.03741 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 目标：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 理由：两篇论文都研究层次化潜在推理中的双状态循环机制，但 AIR 关注共享权重模型中功能特化是否通过输入注入不对称性涌现，而 Subgoal-Augmented HRM 关注子目标持久性如何影响层次化潜在推理的性能。两者研究问题相关但不完全一致，且没有相互引用证据。

## 2605.19376 → 2607.02491 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2605.19376|Generative Recursive Reasoning]]
- 目标：[[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 理由：两篇论文都关注循环推理模型在组合问题上的应用，但 GRAM 关注多解覆盖和概率推理，G-RRM 关注与符号求解器结合的正确性保证，研究问题不同，证据不足。

## 2605.19705 → 2608.20524 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 目标：[[Papers/2608.20524|Frozen CLIP Priors for Robust Self-Supervised Poisson Inverse Problems]]
- 理由：两篇论文都涉及即插即用（PnP）或正则化去噪（RED）框架，但具体机制不同：i-DEQ 使用显式正则化和惯性动量，而目标使用 ADMM 展开和冻结 CLIP 先验。共享的机制过于宽泛，不足以构成高置信度的 uses_same_mechanism。

## 2605.19943 → 2605.20613 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 目标：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 理由：PTRM 直接作用于 TRM 的递归隐状态与 Q 头，而 HRM-Text 使用 HRM 的双时间尺度层级循环；两者共享'递归/循环潜在计算'这一宽泛机制，但具体机制（TRM 单块递归+Q头 vs HRM 快慢层级循环）不同，且 PTRM 是推理时方法、HRM-Text 是预训练架构，辨识度不足。

## 2605.23872 → 2608.15062 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两文都研究循环 Transformer 的深度复用问题，但目标不同：Training-Free Looped Transformers 旨在推理时循环冻结检查点以提升性能，GRT 旨在通过门控与架构设计解耦深度与参数。共享循环 Transformer 主题但研究问题不完全一致，置信度低于 0.82。

## 2605.28919 → 2608.18171 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两文都研究“循环/自适应深度计算能否带来推理收益”这一大问题，但具体研究问题不同：CosmicFish-HRM 关注紧凑语言模型通过自适应暂停在通用语言建模/浅层推理上的表现；后者关注循环语言模型在组合式工具调用上的优势。研究问题并非高度一致，且双方未互相引用，故置信度低于 0.82。

## 2605.28919 → 2607.18618 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 目标：[[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 理由：两文都将HRM式层级循环推理核心嵌入语言模型：CosmicFish-HRM用输入/输出Transformer栈加HRM核心和自适应暂停，LatentMT用Ouro循环语言模型骨干加LoRA。共享'循环语言模型+潜在推理'机制，但具体实现（自适应暂停 vs 固定循环步数）不同，证据中等。

## 2605.31215 → 2609.02982 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 目标：[[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]
- 理由：两文都使用共享权重的固定点迭代求解器替代部分显式层，但应用域与具体机制差异较大（掩码生成去噪器 vs PDE 算子重铸），共享的只是“固定点迭代”这一较宽泛机制，证据不足以达到高置信度。

## 2605.31215 → 2609.16485 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 目标：[[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]]
- 理由：FP-MGM 用共享权重的固定点块替换部分去噪器并以 SJFB 训练，DEQ 证书框架同样以平衡方程/固定点求解器定义隐状态并讨论隐式微分；两者共享“固定点/平衡求解器替代固定深度堆叠”的具体机制，但应用域与训练方式差异较大，置信度中等偏低。

## 2606.01495 → 2609.01343 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的参数效率与预算匹配问题，但 CART 关注冻结 KV 锚点与 LTI 稳定性，SMELT 关注在每 token FLOPs、总参数和 KV cache 匹配下的缩放定律。研究问题相关但不高度一致，故置信度低于 0.82。

## 2606.03741 → 2606.26488 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：两篇论文都涉及层次化推理模型（HRM），但前者研究子目标持久性，后者研究压缩，问题不同。

## 2606.04678 → 2607.18618 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 目标：[[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 理由：两篇论文都使用循环权重共享 Transformer 作为骨干，但 LARM 的具体机制是稀疏 CTC 检查点、监督时钟嵌入、FiLM 深度条件和延迟预测反馈，而 LatentMT 使用冻结的 Ouro-2.6B-Thinking 骨干加 LoRA 适配器并固定循环步数。二者共享的'循环权重共享'过于宽泛，缺乏有辨识度的共同具体机制，证据不足以支持高置信度。

## 2606.09357 → 2609.06746 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2606.09357|Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition]]
- 目标：[[Papers/2609.06746|Reason Through the Latent! Making Latent Visual Reasoning Necessary]]
- 理由：两文都使用共享 Transformer 层/参数在深度方向反复迭代的循环计算，但 2609.06746 的循环用于从原生多模态状态反复重读视觉证据并作为唯一图像条件路径，机制目的与 2606.09357 的编码器参数压缩递归不同，共享机制较宽泛，置信度低于 0.82。

## 2606.18206 → 2608.04879 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两文都研究循环/单块Transformer的深度利用与信号传播问题，但FPRM聚焦固定点停止与pre-norm，bViT聚焦参数-计算权衡与ODE求解器偏差，研究问题不完全一致，故置信度低于0.82。

## 2606.18208 → 2608.09444 · `shares_bottleneck` · 0.60

- 来源：[[Papers/2606.18208|Looped World Models]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：LoopWM 与 CDB 都涉及循环模型的变步数/自适应深度推理，但 LoopWM 关注世界模型中的循环动力学与谱稳定性，CDB 关注循环 LM 的批处理调度与 KV 缓存；两者共享“不同 token/状态需要不同循环次数导致批处理困难”的瓶颈，但证据间接，未达到高置信。

## 2606.18208 → 2608.15062 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2606.18208|Looped World Models]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都使用循环Transformer架构，但具体机制不同：LoopWM强调谱稳定性约束和自适应早停，GRT强调逐元素门控和深度采样。共享的只是宽泛的循环Transformer概念，缺乏有辨识度的具体机制。

## 2606.18524 → 2606.29983 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：两篇论文都关注循环Transformer的训练稳定性问题，但具体问题不同：前者关注残差缩放和学习率迁移，后者关注长度外推的跨运行方差和推理时循环深度敏感性。虽然都涉及稳定性，但研究问题并不高度一致，因此置信度较低。

## 2606.24898 → 2612.04683 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2606.24898|Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两文都研究循环语言模型的循环深度与监督/读出设计，但前者关注读出盲点与隐藏状态尺度控制，后者关注最后一轮分支混合以替代增加循环，问题侧重不同。

## 2606.26488 → 2607.16051 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都涉及递归/循环Transformer架构，但2606.26488研究压缩对递归推理模型的影响，2607.16051提出层循环MoE模型并研究其扩展性。共享的机制是递归/循环深度，但具体实现和关注点不同，缺乏有辨识度的具体机制证据，因此置信度较低。

## 2607.00341 → 2607.13491 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 目标：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的改进，但关注的具体问题不同：DiscoLoop 关注多跳推理中桥接实体表示错位导致的泛化不完美，DeepLoop 关注共享参数循环下的残差缩放与训练稳定性。二者同属循环 Transformer 主题，但研究问题并不高度一致，因此置信度较低。

## 2607.00341 → 2608.18230 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环Transformer的架构改进，但具体问题不同：DiscoLoop关注多跳推理中的表示错位，MixerLoop关注块内算子选择与计算效率。虽然都涉及循环Transformer，但研究问题差异较大，证据不足。

## 2607.00341 → 2606.31779 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 目标：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 理由：两文都采用循环 Transformer 在潜在空间进行多步计算，但 LOTUS 侧重并行潜在块与 CoT 对齐监督，DiscoLoop 侧重离散嵌入通道注入，具体机制差异较大，共享机制不够有辨识度。

## 2607.10541 → 2604.27981 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 目标：[[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]]
- 理由：两篇论文都采用共享参数递归/迭代精炼机制：ITS-Mina 将残差混合器堆栈重复应用 N 次并权重共享，RecRec 通过共享递归模块进行内循环更新。机制相似但应用领域不同（时间序列预测 vs 序列推荐），且未互相引用，证据为间接相似，置信度低于 0.82。

## 2607.11116 → 2608.26556 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两文都研究迭代/隐式推理模块是否真正进行计算以及计算成本由什么决定，但2607.11116聚焦DEQ的惰性恒等坍缩诊断，2608.26556聚焦循环Transformer的动力学相与测试时计算缩放。问题有交集但不完全一致，置信度低于0.82。

## 2607.13491 → 2607.15456 · `shares_bottleneck` · 0.60

- 来源：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 目标：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 理由：两篇都针对循环权重共享 Transformer 的部署/训练瓶颈，但 DeepLoop 关注残差缩放导致的训练不稳定，LLA 关注解码时每循环独立 KV 缓存的内存瓶颈。瓶颈不同，仅共享“循环 Transformer 实际可用性”这一宽泛背景，证据不足以给出高置信关系。

## 2607.16237 → 2610.09876 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2607.16237|Quantizing Recursive Reasoning Models]]
- 目标：[[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 理由：两文都使用TRM式权重共享递归推理器作为核心组件：前者研究其量化行为，后者将其嵌入扩散模型作为Thinker。共享“权重共享递归块反复精化隐状态”这一具体机制，但两文对该机制的使用目的不同，且目标论文明确引用TRM，证据可支持机制共享，但并非同一机制的同一用途，置信度中等。

## 2607.20594 → 2610.14456 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2607.20594|When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究循环Transformer在训练深度之外展开时的行为：前者追问循环实际实现什么机制及训练契约如何定价计算前沿，后者理论刻画训练深度K的循环块在更深测试深度T>K展开时的有限外推窗口。研究问题高度相关（循环深度外推），但前者是机制实证，后者是理论保证，证据可支持同一问题域，置信度中等。

## 2607.22083 → universal-speech-transformer · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2607.22083|Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都采用权重共享的循环/通用 Transformer 架构（复用同一层栈多遍），但具体机制细节不同：前者是固定两遍完整层栈循环，后者是 ACT 驱动的逐时间步动态深度并修改了深度嵌入与部分更新。共享'权重共享循环 Transformer'这一具体机制，但证据未显示直接引用或沿用关系，置信度中等。

## 2607.27656 → 2608.03624 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇都研究循环 Transformer 中共享块在循环深度上的行为与稳定性，但 SCSE 关注输入条件锚点不变性与偏差控制，LOOPMTP 关注用 MTP 软对齐缓解未分化计算。问题有交集但不完全一致，置信度低于 0.82。

## 2608.03263 → 2608.18230 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.03263|The Ignition Is Real, and It Lives at the Readout: Latent composition, difficulty-clocked ignition, and the interface-constituted commit in a recurrent-depth reasoner]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环深度推理器/循环语言模型中的内部计算机制，但具体问题不同：前者关注组合点火信号的真实性，后者关注块内算子选择。研究问题不一致，证据不足。

## 2608.04879 → 2608.29376 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两文都研究单块/共享块循环Transformer并涉及深度监督，但前者是视觉bViT的受控实证，后者是代码生成中TRM-AR的轨迹评估，共享机制较宽泛（循环+深度监督），缺乏足够辨识度的具体机制重合，置信度低于0.82。

## 2608.06727 → 2609.34488 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2608.06727|bioMoR: Biology-Guided Mixture-of-Recursions for Effective Genomic Learning]]
- 目标：[[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]
- 理由：两文都涉及循环架构与自适应计算深度，但 bioMoR 是 MoR 式 token 级递归深度路由，FlexLoop 是循环 RL 策略的相邻深度蒸馏与按状态自适应停止，具体机制差异较大，仅共享宽泛的“循环+自适应深度”概念，不足以高置信度判定 uses_same_mechanism。

## 2608.08888 → 2608.15062 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.08888|Full-bandwidth transformer]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都关注循环/权重共享Transformer中深度与参数解耦的问题，但具体研究问题不同：前者聚焦解码反馈通道狭窄与预训练数据效率，后者聚焦循环架构中表示多样性坍缩与isoFLOPs/isoPARAMS扩展律。同属循环Transformer主题但问题不一致，证据不足以达到高置信度。

## 2608.09444 → 2608.29376 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都关注循环语言模型（looped LMs）的推理效率问题，但2608.09444聚焦于系统级批处理调度，2608.29376聚焦于模型评估方法，问题不同。

## 2608.09888 → openreview-chaingpt · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都把推理计算移入潜在空间并通过循环深度迭代精化隐状态，避免显式生成中间 token。但 BDH-CQ 的核心是演示驱动的循环记忆加潜在工作空间，ChainGPT 的核心是层内多子步状态更新（RWKV-Product）加层间循环深度，具体机制不同，共享的只是“潜在循环推理”这一较宽泛思想，因此置信度低于 0.82。

## 2608.11233 → 2608.26973 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都涉及循环/递归Transformer架构，但研究问题不同：前者研究将预训练稠密模型改造为循环深度系统并安装迭代机制，后者研究在有限数据预训练下通过递归权重共享和分解嵌入解耦参数量与计算量。同属递归Transformer主题，但问题设定和评估场景差异较大，证据不足以支持高置信度关系。

## 2608.13141 → 2611.14947 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2608.13141|MergeOver: Post-Training Token Merging for Recursive Vision Transformers]]
- 目标：[[Papers/2611.14947|One Block Is Enough: LoopMR for Accelerated MRI Reconstruction]]
- 理由：两文都采用“跨迭代/跨深度复用同一 Transformer 块”的权重共享递归机制，但 MergeOver 的共享对象是 SReT 的切片递归块，LoopMR 的共享对象是 MRI 展开网络中的 Restormer 块，且两文未互相引用或对比，机制相似但应用域与具体实现差异较大，证据不足以达到高置信度。

## 2608.17981 → 2609.03379 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.17981|Recirculation]]
- 目标：[[Papers/2609.03379|RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory]]
- 理由：两文都关注在冻结/现成 Transformer 上通过推理期循环增强有效深度，但 RoFB 类再循环针对状态追踪与困惑度，RecurTrace 针对潜空间循环的记忆与自适应停机，研究问题并不高度一致，仅属同一主题，故置信度低于 0.82。

## 2608.18171 → 2608.29376 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两文都研究循环/递归模型相对非循环基线的收益，但任务不同（组合式工具调用 vs 自然语言到代码生成），且后者强调训练轨迹评估。研究问题有共同核心（循环深度是否带来收益），但并非高度一致，置信度低于0.82。

## 2608.18171 → 2610.21323 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 目标：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 理由：两文都追问“在固定参数量下，循环/权重共享的迭代计算能否带来额外收益”，但任务域不同（组合式工具调用 vs 视觉编码器迭代视觉推理），研究问题只是同属循环计算有效性这一主题，未达到高度一致，故置信度低于0.82。

## 2608.18222 → 2611.28808 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两篇论文都关注循环 Transformer 中“中间状态在迭代过程中何时变得可用/可读”这一问题：前者用动力学状态与深度安全条件刻画迭代是否稳定并保持答案，后者用 tuned lens 测量存储事实随循环深度的可读性。但前者聚焦推理任务的深度外推与固定点目标，后者聚焦记忆检索时机与多跳因果，问题重合度中等，故置信度低于 0.82。

## 2609.01343 → 2610.23036 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇都研究循环 Transformer 的设计与效率，但 SMELT 关注预算匹配下的缩放定律与循环次数，2610.23036 关注循环拓扑、输入注入与循环状态设计的受控归因；研究问题相关但不高度一致，且双方未互相引用，证据不足以给出高置信关系。

## 2609.02982 → 2609.03358 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]
- 目标：[[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]]
- 理由：两篇论文都把仿真/求解改写为轨迹或解上的不动点问题，并都讨论迭代映射的收缩性（equation recast 以迭代不收敛作为失效诊断；TWT 以 ρ(J_F)<1 刻画 Picard 收敛边界）。但 TWT 明确用 Newton–Krylov 取代收缩迭代，且问题域（PDE 神经算子 vs 耦合 ODE 子系统轨迹代理）不同，共享机制不够具体，置信度低于 0.82。

## 2609.03358 → 2609.35274 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两文都把求解过程表述为学习算子的不动点问题：TWT 把耦合仿真写成 X=F(X) 并用 Newton–Krylov 求解，2609.35274 把循环 GNN 的吸引子集合作为解集表示。但 TWT 关注物理仿真轨迹与隐式微分，后者关注集合值等变映射与多吸引子表达力，且无互相引用，机制相似性不足以给出高置信关系。

## 2609.03358 → 2611.25607 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]]
- 目标：[[Papers/2611.25607|PSTO: A PDE-structured transport operator with shared implicit updates for multiscale CDR systems]]
- 理由：两文都把耦合系统写成不动点并用迭代求解，但 TWT 用无 Jacobian 的 Newton–Krylov 求解学习轨迹算子，PSTO 用有限次松弛不动点迭代近似隐式输运更新，具体机制并不相同，仅共享不动点迭代这一较宽泛框架。

## 2609.05988 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.05988|DART: Distributional Adversarial Recurrent Training for Algorithm Learning]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都研究循环推理模型在困难输入上的迭代稳定性与训练信号问题，但 DART 聚焦单点监督导致的解空间不平衡与 easy-to-hard 泛化，Looped Models II 聚焦不动点假设下的训练/推理/RL 成本削减与深度先验塑造；问题有交集但不高度一致，置信度低于 0.82。

## 2609.13640 → 2610.14456 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究“在固定深度训练的循环/共享块在测试时展开到更深深度会怎样”，但 FlowTSFM 是时间序列分位数预测且用路径监督塑造中间出口，Looped Transformers 外推论文是图连通性理论分析；研究问题在抽象层面相近，具体问题与证据不高度一致，故置信度低于 0.82。

## 2609.15498 → 2610.11472 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两文都采用权重共享的循环 Transformer 块作为核心架构，但具体机制差异明显：前者是单块复用 12 次的 BVIT 用于 ECG 分类，后者是 64 个潜在工作区槽位并行迭代精炼并带均值反馈。共享“循环 Transformer”这一宽泛机制，缺乏有辨识度的具体机制重合，故置信度低于 0.82。

## 2609.15932 → 2609.35274 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.15932|Recurrent Graph Neural Networks with Set-Based Aggregation]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两文都研究循环消息传递 GNN 的收敛与不动点行为，但问题焦点不同：前者刻画集合聚合循环 GNN 的逻辑表达力，后者研究多平衡点作为集合值等变映射的资源。同属循环 GNN 不动点主题，但研究问题并不高度一致，置信度低于 0.82。

## 2609.19521 → 2610.14456 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.19521|LSTM-UT and Recurrent-Depth Transformers on Cellular Automata]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究循环 Transformer 在训练深度之外展开时的行为（深度外推），但前者是实证/架构提出，后者是理论刻画，且任务不同（元胞自动机 vs 图连通性）。研究问题有实质重叠但未完全一致，置信度低于 0.82。

## 2609.21605 → towards-looped-models-done-right-part-ii · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环语言模型中的循环深度与计算分配，并都采用训练时采样/学习深度分布使同一权重支持不同循环次数；但 2609.21605 聚焦潜在思考 token 与物理深度的权衡，后者聚焦不动点与终端 KV 共享，具体机制重叠有限。

## 2609.26487 → 2610.15106 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.26487|When Recursive Models Finish Computing]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：两文都研究递归/潜状态模型在推理时延长迭代深度是否带来收益，但一篇是数独上的完成动力学诊断，另一篇是 CVRP 路由的架构实证，任务与问题设定不同，证据不足以支持高置信关系。

## 2609.27373 → 2610.21594 · `shares_bottleneck` · 0.60

- 来源：[[Papers/2609.27373|Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两篇论文都针对循环 Transformer 解码/推理中反复访问权重与重复计算带来的高延迟这一瓶颈：WISE 指出每个循环步重算全局注意力路由代价高，LoopAhead 指出每个 token 仍需完成全部循环并反复访问权重。瓶颈描述相近，但二者提出的解决层面不同（注意力路由复用 vs 推测解码），因此置信度低于 0.82。

## 2609.29812 → 2610.23036 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.29812|FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：FlashLoop 与 Huginn/Ouro 式循环语言模型都关注循环 Transformer 的推理效率与设计，但 FlashLoop 是免训练推理加速，目标论文是受控架构归因，研究问题并不高度一致，仅共享循环模型背景。

## 2609.30277 → 2610.18649 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：两篇论文都关注循环/递归计算在推理时的深度与收敛问题，但研究问题并不高度一致：SheafDEQ 关注隐式 GNN 均衡的唯一性与收敛性保证，2610.18649 关注将递归 Transformer 训练机制迁移到消息传递网络以提升参数效率与规模泛化。仅同属循环计算主题，不足以给出高置信度。

## 2609.33270 → 2610.17877 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.33270|Structured Sparse Memory for Recurrent Reasoning]]
- 目标：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 理由：两文都采用权重共享的循环 Transformer 块并在推理时改变循环深度，但 CHARM 的循环骨干用于 ARC 任务条件记忆推理，LoopREG 的循环块用于扩散去噪并受表示监督定位。共享“共享块循环”机制较具体，但两文未互相引用或对比，且循环的角色与监督方式不同，置信度不足以达到 0.82。

## 2609.33306 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇都在视觉 Transformer 中复用共享参数块实现多轮特征细化，但 LoopTrack 的循环单元用于模板-搜索交互并配合目标感知循环与门控记忆，Edge-RecViT 的递归用于 token 级动态深度分配，具体机制差异明显，共享的只是参数共享循环这一较宽泛思路，故置信度低于 0.82。

## 2609.34538 → 2610.23036 · `applies_to` · 0.60

- 来源：[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：DAS 在 Huginn 等循环模型检查点上做自推测解码加速，而另一文系统研究 Huginn 式三明治循环架构的设计归因；DAS 可视为对这类循环模型的应用，但目标文并未引用或讨论 DAS，证据仅为间接的模型家族重叠，故置信度低于 0.82。

## 2609.35274 → 2610.18649 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：两篇论文都采用权重共享的循环消息传递网络，并让推理时迭代更多轮；但一篇关注多吸引子集合值表示，另一篇关注深监督、截断递归与演绎格等训练机制，具体机制重叠有限，仅共享“循环消息传递”这一较宽泛的机制。

## 2609.35751 → 2610.19975 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.35751|How to Loop MoE: Flatten the Experts, Untie the Attention]]
- 目标：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 理由：两篇论文都在匹配参数与计算的预算下研究循环 MoE 的改进；但一篇研究专家在循环块中的布局与注意力解绑，另一篇研究非对称算力分配与序列压缩，研究问题相关但不完全一致，置信度较低。

## 2609.35751 → 2611.27962 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.35751|How to Loop MoE: Flatten the Experts, Untie the Attention]]
- 目标：[[Papers/2611.27962|Model Carving: Training Transformers That Optimize Their Own Topology]]
- 理由：两者都研究循环 Transformer 中重复块的结构设计（专家/子层如何跨循环分布与共享），但前者聚焦稀疏 MoE 布局，后者聚焦训练中自动移除子层，问题仅部分重叠。

## 2609.36653 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.36653|Scheduling Recursive Reasoning in Looped Transformers]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环 Transformer 在推理时如何有效利用额外循环：TAPS 研究每步更新尺度调度以在有限循环预算下提升任务表现，后者研究不动点使端点可替代整条轨迹以削减循环成本。二者共享“循环推理的额外循环是否/如何带来收益”这一核心关切，但切入点（步长调度 vs 不动点捷径）不同，故置信度低于 0.82。

## 2609.37818 → 2610.22075 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.37818|Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇都在预训练大模型上做“剪枝/划分后复用中间层块循环执行”的循环 Transformer 改造，但 LoopSLM 面向语音对话隐式推理、RR-VLM 面向视觉语言 VQA，且循环块划分与适配器设计不同，属机制弱相似。

## 2609.37818 → universal-speech-transformer · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.37818|Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇都在预训练 Transformer 上复用共享层做循环深度精炼（LoopSLM 复用 Qwen2.5-Omni 解码器块，Universal Speech Transformer 复用 UT 块），但一篇面向语音对话隐式推理、一篇面向 ASR 动态深度，且自适应机制不同（固定 R 次 pass vs. ACT 逐时间步停机），属机制弱相似。

## 2609.37905 → 2610.23353 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两篇论文都使用权重共享的递归精化骨干（RECAP 的递归交互骨干与 RTSM 的单状态权重共享精化），但具体机制差异较大：RECAP 面向 CTR 的多估计器与路由适配，RTSM 面向时间序列分类的 tokenizer 与单状态精化；共享的“权重共享递归”过于宽泛，不足以构成有辨识度的同一机制，置信度低于 0.82。

## 2609.39892 → 2610.22796 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇都关注循环 Transformer 中连续轮次之间信息如何传递与组织，但前者追问每个循环是否执行同一计算及路由机制，后者提出因果潜工作区以改善字节级语言建模，研究问题并不高度一致，故低于 0.82。

## 2609.39892 → 2610.11472 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两篇都使用权重共享的循环 Transformer 对潜在状态反复精炼，但前者是冻结骨干上的状态转向与注意力路由分析，后者是固定工作区槽位的并行迭代精炼用于代码推理，具体机制不同，仅共享宽泛的循环精炼框架，故低于 0.82。

## 2609.39967 → 2508.16745 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 目标：[[Papers/2508.16745|Beyond Memorization: Extending Reasoning Depth with Recurrence, Memory and Test-Time Compute Scaling]]
- 理由：两文都研究递归/循环模型的多步推理能力与训练稳定性，但前者聚焦 HRM/TRM/URM 的优化配方，后者聚焦 1dCA 中有效推理深度与监督方式，问题不完全一致。

## 2609.40305 → 1511.04491 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2609.40305|Looped Diffusion Transformer]]
- 目标：[[Papers/1511.04491|Deeply-Recursive Convolutional Network for Image Super-Resolution]]
- 理由：Looped-DiT 的 Deep Supervision 与 DRCN 的递归监督在机制上高度相似（对共享递归块的每个中间深度施加同一目标监督），但 Looped-DiT 未明确引用 DRCN，且两者任务域不同，故置信度中等。

## 2609.40316 → polymorphic-universal-transformer · `addresses_same_problem` · 0.60

- 来源：[[Papers/2609.40316|Scaling Laws for Looped Mixture of Experts]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两者都研究循环 Transformer 的深度扩展与效率，但 2609.40316 关注循环与 MoE 稀疏度的联合缩放律，PUT 关注共享参数递归中的表示秩坍缩与深度稀疏调度；问题层面仅共享“循环 Transformer 扩展”这一宽泛主题，不构成高度一致的研究问题，置信度低于 0.82。

## 2610.00368 → 2610.30128 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 目标：[[Papers/2610.30128|Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation]]
- 理由：两文都在权重共享的循环单元上加入学习到的停止/继续门控，按输入或位置自适应决定递归深度；但 DeepJEPA 的 halting 作用于规划器单次转移内部，LoopRec 的门控作用于序列中每个历史物品，具体机制与任务不同，仅属较宽泛的自适应深度相似。

## 2610.00368 → universal-speech-transformer · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：DeepJEPA 的 continue head 与 Universal Speech Transformer 的 ACT 停机机制都基于学习到的停机概率决定是否继续计算，但两者应用对象（规划转移 vs 语音时间步）与具体参数化不同，且 DeepJEPA 未引用后者；共享机制辨识度中等，置信度低于 0.82。

## 2610.01153 → 2610.14456 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇都研究循环 Transformer 在训练深度之外继续展开（更深循环）时的行为与收益边界：LOOM 问为何循环 MoE 无法扩展、能否显著超过两次循环；2610.14456 问训练后冻结块能安全外推到多深、何时额外循环有害。研究问题高度相关，但对象不同（MoE 语言模型 vs 线性注意力图连通性理论），且无相互引用证据，置信度低于 0.82。

## 2610.01153 → polymorphic-universal-transformer · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两篇论文都研究循环/递归 Transformer 在深层循环下的表示退化与训练不稳定问题，并各自提出稳定深层循环的机制；但 LOOM 聚焦 MoE 大模型的专家选择坍缩与方差增长，PUT 聚焦秩坍缩与计算分布偏斜，问题表述不完全一致，证据不足以达到高置信度。

## 2610.01926 → universal-speech-transformer · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.01926|LAST: Looped Audio Spectrogram Transformer]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都在语音/音频 Transformer 上引入循环共享块以增加有效深度，但 LAST 仅反复更新类 token 并缓存音频 KV，universal-speech-transformer 则逐时间步动态深度并全隐状态更新；共享“循环共享块”这一宽泛机制，具体机制差异明显且无相互引用，置信度低于 0.82。

## 2610.02383 → 2610.11472 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.02383|The Surprising Effectiveness of Shared Memory in Looped Transformers]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两篇都采用权重共享的循环 Transformer 反复精炼潜在状态，但 LPT 的核心机制是第一次递归写唯一全上下文 KV 缓存、后续递归只读共享缓存，LLoCoT 的核心是固定工作区槽位的并行迭代精炼与均值反馈，具体机制不同，共享的只是宽泛的循环复用。

## 2610.05109 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇都采用参数共享的循环/递归 Transformer 加输入相关的动态深度分配；但 LoopMoEVR 用 MoE 与退化条件低秩循环嵌入，Edge-RecViT 用边缘感知排序器与 token 级递归路径，具体机制差异较大，且领域不同（视频复原 vs 图像分类）。共享的是较宽泛的“循环+动态深度”框架。

## 2610.05265 → 2610.21594 · `shares_bottleneck` · 0.60

- 来源：[[Papers/2610.05265|Loopy: Low-Bit Quantization Framework for Looped Language Models]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：LOOPY 指出循环模型共享核心反复执行导致量化误差随循环步传播、部署成本高；LoopAhead 指出循环模型生成每个 token 仍需完成全部循环并反复访问权重，导致解码延迟高。两者都受循环深度带来的重复计算/误差传播这一结构性瓶颈制约，但证据为间接对应，置信度中等。

## 2610.06949 → 2610.00368 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 目标：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 理由：两篇论文都采用权重共享的循环精炼模块，并用学习到的停机/继续单元自适应决定迭代次数；但一篇用于音频语言模型，另一篇用于 JEPA 世界模型规划，且无直接引用证据，机制相似但应用域不同，置信度低于 0.82。

## 2610.07730 → 2610.14456 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.07730|SanSi: A Looped Typed Decision Model for System 1.5 Thinking]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 在训练深度之外继续展开时的行为与收益/失效边界：SanSi 实证测量循环带来的准确率增益与深度扩展，Looped Transformers 外推理论刻画训练后冻结块能安全外推多远、何时额外循环有害。但一篇是类型化决策实证、一篇是全对图连通性理论，问题表述不完全一致，且无互相引用，置信度低于 0.82。

## 2610.07730 → 2610.11472 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.07730|SanSi: A Looped Typed Decision Model for System 1.5 Thinking]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两篇论文都使用循环 Transformer（共享块反复应用）作为核心机制：SanSi 在 Ouro 循环骨干上逐圈读出决策，LLoCoT 用共享 Transformer 对潜在工作区槽位做循环精炼。但两者应用（类型化决策 vs 潜在推理代码生成）与读出方式不同，且无互相引用，机制共享较宽泛，置信度低于 0.82。

## 2610.09013 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.09013|Enabling Dynamic Computation in Looped LMs]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇都研究循环/递归 Transformer 中按 token 难度分配动态深度以节省计算，但领域不同（语言建模 vs 视觉分类），且各自的问题表述与瓶颈（KV 缓存刚性 vs 表征坍塌）差异明显，属于同一主题而非高度一致的研究问题，故置信度低于 0.82。

## 2610.09013 → polymorphic-universal-transformer · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.09013|Enabling Dynamic Computation in Looped LMs]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两文都关注循环/递归 Transformer 的计算效率与深度自适应（早退、稀疏深度），但一篇聚焦 KV 缓存与早退落地，一篇聚焦表示秩坍缩与深度稀疏调度，研究问题并不高度一致，且无互相引用证据。

## 2610.09876 → 2610.11570 · `shares_bottleneck` · 0.60

- 来源：[[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 目标：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 理由：两篇论文都针对循环推理器中“跨循环状态传递方式”这一瓶颈：PaTh 指出连续扩散中每个 x_t 都是完整样本、无法标记待定部分，因此把递归限制在步内并重置 z；InfiLoop 则指出 carry-last 规则让噪声更新覆盖已解状态（latent overthinking）。二者都认为朴素的跨步/跨循环状态传递会破坏中间推理，但提出的解法不同（步内重置 vs 注意力残差聚合），且卡片未显示相互引用，故置信度中等。

## 2610.10996 → 2610.11570 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 目标：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 理由：两篇都针对循环推理器在多次迭代后预测/状态不稳定的问题（ImR 称预测随循环深度不稳定，InfiLoop 称 latent overthinking），但提出的机制不同（不变测度期望 vs 注意力残差），问题层面有重叠但非完全一致。

## 2610.11472 → 2610.35556 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 目标：[[Papers/2610.35556|LoopFold: Parallelizing Recurrent Depth in Looped Transformers]]
- 理由：两文都针对循环 Transformer 的串行循环依赖导致延迟的问题，但前者用并行工作区迭代精炼替代自回归潜在思维，后者用预测器-校正器折叠递归深度，问题表述与目标不同，证据不足以达到高置信度。

## 2610.11472 → universal-speech-transformer · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都使用权重共享的循环 Transformer 对潜状态反复精炼，但 LLoCoT 是固定工作区槽位的并行迭代精炼加均值反馈，Universal Speech Transformer 是 ACT 逐时间步动态深度，具体机制不同，仅共享宽泛的循环 Transformer 思想，置信度低。

## 2610.11570 → 2610.15106 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：两篇都采用循环/递归共享块在潜状态上反复精炼的机制，但 InfiLoop 的核心是带时间衰减的注意力残差聚合历史候选状态，RELAGRAM 的核心是边 token 上的 TRM 式 y/z 双状态递归；共享的只是宽泛的“潜递归”框架，缺少有辨识度的同一具体机制，故置信度低于 0.82。

## 2610.12448 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.12448|One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇都研究视觉 Transformer 中全共享循环块与深度相关计算/参数效率的权衡：reViT 用深度编程专家合并恢复深度特定计算；Edge-RecViT 用 token 级动态递归深度缓解全共享的表征坍塌。问题域高度重叠（ViT 参数共享与递归），但具体切入点（深度条件专家 vs token 自适应深度）不同，证据不足以达到高置信度。

## 2610.12582 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.12582|One Model to Loop Them All: Elastic Latent Recurrence for Language Models]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇都研究循环语言模型的推理/训练成本与深度扩展问题：ELR 关注单循环税与弹性深度；Part II 关注不动点能否削减随深度增长的训练、解码、预填充与 RL 成本。问题域重叠（循环 LM 的深度成本），但具体问题（单循环端点 vs 不动点捷径）不同，证据不足以高置信度。

## 2610.13106 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环/共享深度模型在推理时用额外循环计算换取更好预测的问题，但 Eco-RNA 面向 RNA 序列骨干的可调推理深度，目标论文面向循环语言模型的训练/解码/预填充/RL 成本削减与不动点塑造，研究问题并不高度一致，证据偏弱。

## 2610.13660 → 2610.18649 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.13660|Pretraining and Test-Time Training Budgets Matter for ARC: A Controlled Study of VARC and TRM]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：两文都涉及 TRM 的深监督、截断递归与自适应停机机制，但 2610.13660 是把 TRM 作为 ARC 基线并控制其预算，2610.18649 是把这些机制移植到消息传递网络。共享机制具体，但两文未互相引用或对比，置信度低于 0.82。

## 2610.13660 → 2610.23302 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.13660|Pretraining and Test-Time Training Budgets Matter for ARC: A Controlled Study of VARC and TRM]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：两文都使用 TRM 式权重共享递归精化与深监督，但 2610.13660 是把 TRM 作为被比较的基线之一并控制其预算，2610.23302 是把 TRM 的潜在精化机制移植到冻结视觉特征上的空间预测。共享机制具体，但两文未互相引用或对比，置信度低于 0.82。

## 2610.14252 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇都研究循环语言模型在不同循环深度上的训练与推理行为，但固定优先训练关注训练算力节省与深度特化，目标论文关注不动点塑造与训练/解码/预填充/RL 成本削减，研究问题不完全一致。

## 2610.14252 → 2610.23353 · `transfers_idea_from` · 0.60

- 来源：[[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：RTSM 明确以 TRM 为架构基础并沿用其深度监督与停机训练配方，但候选中的 2610.14252 是固定优先训练（循环深度调度），并非 TRM 本身；RTSM 卡片未引用或沿用固定优先训练，因此不能建立 transfers_idea_from。仅存在共享的循环 Transformer 背景。

## 2610.14594 → 2610.21323 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 目标：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 理由：两篇论文都采用自适应循环计算与基于置信度/稳定性的早退机制，但具体实现不同：前者是脉冲神经网络中的共享连续思考单元与置信度早退，后者是视觉编码器中的 AdaLN 调制循环与答案稳定性停止。共享的“自适应循环+早退”机制有一定辨识度，但领域与实现差异较大，因此置信度低于 0.82。

## 2610.15218 → 2610.19768 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.15218|Running Fewer Loops Removes Refusal Behaviour in Recurrent-Depth Language Models]]
- 目标：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 理由：两篇都研究循环 Transformer 在推理时改变循环数后的行为退化（过度思考/安全退化），但一篇关注拒答与安全训练，另一篇关注答案保持与状态复用，研究问题不完全一致。

## 2610.15218 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.15218|Running Fewer Loops Removes Refusal Behaviour in Recurrent-Depth Language Models]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇都研究循环深度语言模型在推理时改变循环数带来的行为变化与训练侧缓解，但一篇聚焦安全/拒答随循环数的退化，另一篇聚焦不动点假设下的训练与推理成本削减，问题重叠有限。

## 2610.16368 → 2610.21594 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.16368|LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两文都针对循环语言模型推理成本高的问题，但 LoopQuant 从量化角度降低内存与加速解码，LoopAhead 从推测解码角度提升解码吞吐，问题层面相关但不高度一致，置信度低于 0.82。

## 2610.16368 → 2611.05304 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.16368|LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers]]
- 目标：[[Papers/2611.05304|LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers]]
- 理由：两文都针对循环语言模型在低比特量化下的精度退化问题，但前者是权重/激活的循环感知训练后量化，后者是KV cache的循环轴向量量化；问题相近但对象不同，未达到高度一致，置信度低于0.82。

## 2610.18547 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.18547|Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都研究递归/循环推理器的测试时行为与失败模式，但前者聚焦输入条件搜索以跳出错误吸引子，后者聚焦不动点以削减循环成本，研究问题相关但不高度一致。

## 2610.19552 → 2610.23353 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两文都采用权重共享的循环精化块反复处理表示，但具体机制不同：TTF 是线性注意力隐式求解 DMD/EDMD 的更新，RTSM 是自注意力+SwiGLU 的单状态精化。共享“权重共享循环块”这一较宽泛机制，缺乏辨识度更高的共同具体机制，且无互相引用，置信度低于 0.82。

## 2610.19975 → 2610.23036 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两文都在匹配预算下研究循环语言模型的设计与改进，但前者聚焦循环 MoE 的非对称算力分配，后者拆解循环位置、输入注入与状态设计三轴；同属循环模型设计主题但具体问题不同，证据间接，置信度低于 0.82。

## 2610.19975 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都研究循环语言模型在匹配预算下的效率与改进，但前者聚焦循环 MoE 的非对称算力分配，后者聚焦不动点以削减训练/推理成本，研究问题相关但不高度一致。

## 2610.20951 → 2610.23353 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两篇论文都使用权重共享的循环精化模块并配合深度监督/多步读出，但 LEV 面向决策模型的多深度指针读出与一致性停止，RTSM 面向时间序列分类的单状态精化与序列级读出，具体机制差异较大，且双方证据未互相引用，置信度低于 0.82。

## 2610.20951 → universal-speech-transformer · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都采用循环复用同一组Transformer层并按需分配计算深度（LEV用一致性停止器按题分配循环深度，UST用ACT逐时间步动态停机），共享'循环共享层+动态深度分配'这一具体机制，但应用领域与停止机制实现不同，证据为各自方法描述而非直接互引。

## 2610.21323 → 2610.23353 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两篇论文都采用权重共享的递归精化模块反复处理状态（AdaLoop循环视觉编码器层，RTSM循环共享注意力模块），并配合深度监督与自适应停止，共享'权重共享递归精化+深度监督'机制，但应用领域不同，证据为各自方法描述。

## 2610.21323 → universal-speech-transformer · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都采用循环复用共享Transformer层并按需分配计算深度（AdaLoop用答案稳定性停止，UST用ACT逐时间步停机），共享'循环共享层+动态深度'机制，但应用领域与停止机制不同，证据为各自方法描述。

## 2610.22075 → 2610.23036 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇论文都采用 prelude–循环块–coda 的三明治式循环结构，但 RR-VLM 的循环位于语言骨干且带剪枝与线性适配器，Looped Models Done Right 的循环是语言模型架构设计轴分析。共享的 prelude/loop/coda 结构较具体，但两篇论文的机制细节差异较大，且没有直接引用或对比证据，置信度低于 0.82。

## 2610.22075 → universal-speech-transformer · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两者都采用循环/共享块加动态或固定循环次数的深度递归机制，但 RR-VLM 是剪枝后循环 VLM 并用线性适配器注入，Universal Speech Transformer 是 ACT 逐时间步动态停机，具体机制差异较大，共享机制不够有辨识度，置信度低于 0.82。

## 2610.22796 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环 Transformer 中共享深度细化内部的信息组织问题，但具体切入点不同：CAUSAL LATENT WORKSPACES 引入因果潜工作区作为独立前缀摘要通路，Part II 研究不动点性质以削减循环成本。同属循环模型深度细化主题但研究问题不完全一致，置信度低于 0.82。

## 2610.23353 → 2610.00368 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 目标：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 理由：两篇论文都采用权重共享的递归精化模块，并配合学习到的停止/继续机制来分配计算深度；但一篇用于时间序列分类，另一篇用于 JEPA 世界模型规划，且无直接引用证据，机制相似但应用域不同，置信度低于 0.82。

## 2610.23353 → 2610.23302 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：两文都基于 TRM 式权重共享递归精化、深度监督与学习式停机，但 RTSM 明确改造为单状态并面向时间序列分类，Spatial-TRM 保留双状态并面向空间上下文预测；两文均引用 TRM 但未相互引用或对比，共享机制具体但缺乏直接关联证据，置信度低于 0.82。

## 2610.24135 → 2610.37903 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2610.24135|Inside the Loop: A Mechanistic Study of Weight-Tied Transformers on Depth-Bound Algorithmic Tasks]]
- 目标：[[Papers/2610.37903|Think Twice: The Metis-1.6 Technical Report]]
- 理由：两者都采用权重共享的循环/重复栈架构，但前者是受控合成任务上的循环Transformer机制研究，后者是Mamba-2/注意力混合MoE的大规模预训练模型，共享机制过于宽泛（“权重共享循环”），缺乏有辨识度的具体机制重合，故置信度低。

## 2610.24998 → 2611.34276 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.24998|Block Recursive Transformers for Structured Parameter Sharing]]
- 目标：[[Papers/2611.34276|Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation]]
- 理由：两文都在等参数/等计算预算下研究循环 Transformer 的共享结构配置，但 BRT 关注块级复用拓扑（Sequence/Cycle 之间），2611.34276 关注内循环状态更新、跨阶段残差与 MoE 参数再分配，问题侧重不同，未达高度一致。

## 2610.28489 → 2611.07211 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.28489|Asymmetric Looped Transformers: Fixed Global Representations for an Iterative Decoder]]
- 目标：[[Papers/2611.07211|Not All Loops Cost the Same: Phase-Dependent Depth for Serving Looped Transformers]]
- 理由：两文都研究循环Transformer中循环深度/循环预算的分配问题，但前者是训练架构层面的非对称编码器-解码器与Global/Local KV设计，后者是免训练的服务阶段（预填充/解码）深度分配，问题层面相关但不等同。

## 2610.31421 → 2610.23036 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.31421|How Depth Growth and Looping Shape In-Context Learning in Language Models]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两文都研究循环 Transformer 语言模型，但 2610.31421 关注 ICL 的获得、保持与归纳头机制，2610.23036 关注包络/注入/状态设计的受控归因，研究问题并不高度一致，仅属同一主题，故置信度低于阈值。

## 2610.31943 → 2610.14456 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.31943|Agreement rather than normalisation keeps depth reusable in looped language models]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都追问循环模型在训练循环预算之外继续展开是否仍有效，但前者是语言模型上的归一化/拓扑一致性实证，后者是线性注意力图连通性的理论外推窗口，问题相近但对象与结论不同，证据不足以高置信。

## 2610.31943 → 2612.04683 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.31943|Agreement rather than normalisation keeps depth reusable in looped language models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两文都研究循环语言模型在训练循环预算之外复用深度的行为，但前者关注循环边界归一化与训练/推理拓扑一致性，后者关注额外计算应继续循环还是分支加宽，问题焦点不同，仅属同一主题。

## 2610.32246 → 2611.10822 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2610.32246|Do Halting Heads Really Save Compute in Looped Language Models?]]
- 目标：[[Papers/2611.10822|Learning When to Think: Adaptive Internal Computation for Reinforcement Learning]]
- 理由：两文都关注迭代计算中何时停止/分配深度的问题，但前者是循环语言模型停止头的算力节省测量，后者是强化学习策略中由环境回报学习停止深度；问题设定与机制不同，仅主题相近，置信度低于0.82。

## 2611.03526 → 2612.10513 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2611.03526|Library of Layers (LoL): Adaptively Ordering Transformer Layers at Runtime]]
- 目标：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 理由：两者都涉及循环/共享块架构的效率问题，但前者关注动态层选择与参数复用，后者关注循环 MoE 的投机解码加速，研究问题并不高度一致，证据不足以给出高置信关系。

## 2611.07736 → 2611.40542 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2611.07736|Extending Reasoning in Typed Decision Models via Looping]]
- 目标：[[Papers/2611.40542|Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video]]
- 理由：两文都在预训练模型中间块上做权重共享的循环迭代以增加推理深度，但 RELOAD 用阻尼欧拉更新并配请求级控制器，VLoop 只循环问题 token 与潜槽并用 ALDER 学习停止，具体机制与任务不同，仅属宽泛的循环推理相似。

## 2611.19896 → 2612.04683 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2611.19896|LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两文都针对循环语言模型（Ouro/Raven等）的推理效率与循环计算利用问题，但前者解决自回归解码延迟（多深度投机解码），后者解决额外循环收益递减（末轮分支混合）。同属循环语言模型推理主题，但研究问题并不高度一致，置信度低于0.82。

## 2611.27962 → 2612.12107 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2611.27962|Model Carving: Training Transformers That Optimize Their Own Topology]]
- 目标：[[Papers/2612.12107|RecScale: Stack Less, Loop More for Parameter-Efficient Scaling in Sequential Recommendation]]
- 理由：两者都关注 Transformer 中计算深度与参数/计算量的解耦，但前者研究训练中自动移除子层以得到更小静态模型，后者研究固定有效深度下递归参数共享的参数–性能权衡，问题相近但目标不同，证据不足以达到高置信。

## 2611.28227 → 2611.29843 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2611.28227|Feedback Shortcut: Speculative Decoding for Latent Feedback Transformers]]
- 目标：[[Papers/2611.29843|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]]
- 理由：两文都研究潜在反馈 Transformer 中跨 token 反馈隐藏状态的设计，但前者关注投机解码下的反馈替身与流水线修正，后者关注把跨 token 第二残差流改装进预训练模型，问题侧重不同。

## 2611.28774 → 2610.00541 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2611.28774|R2WM: Recursive Reasoning Wireless Model for Long-Horizon mmWave Beam Prediction]]
- 目标：[[Papers/2610.00541|Random Recursive Models]]
- 理由：R2WM 使用共享两层因果注意力骨干反复更新隐状态，与 RRM 的随机层复用递归有相似参数共享递归机制，但 R2WM 未引用 RRM，且机制细节不同，证据不足以达到高置信。

## 2611.30205 → 2610.41825 · `shares_bottleneck` · 0.60

- 来源：[[Papers/2611.30205|PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency]]
- 目标：[[Papers/2610.41825|Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn]]
- 理由：两文都针对循环语言模型每循环保留KV平面带来的缓存/读取开销，但前者是并发解码调度（行共享），后者是KV量化比特分配，瓶颈相关但机制不同，证据不足以高置信。

## 2611.31094 → 2611.36567 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2611.31094|Unlocking the Power of Loops in Pretrained LLMs with Loop Residuals]]
- 目标：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 理由：两文都研究循环 Transformer 在匹配计算下的有效训练与扩展，但 LoopRes 聚焦把预训练 LLM 微调为循环模型时的残差通路瓶颈，Loo-P 聚焦循环次数与唯一深度变化下的超参数迁移与残差缩放，问题侧重不同，证据不足以达到高置信。

## 2611.31513 → 2611.34276 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2611.31513|How to build and train your recurrent-depth model: A fixed-point perspective]]
- 目标：[[Papers/2611.34276|Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation]]
- 理由：两文都研究循环深度/循环 MoE 模型在固定预算下的训练与设计，但前者聚焦 Halpern 迭代与截断反向传播的理论收敛及 Sparrow 优化器，后者聚焦等参数等 FLOP 下的循环结构配置与参数再分配，问题交集有限。

## 2611.31977 → 2612.06316 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2611.31977|Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth]]
- 目标：[[Papers/2612.06316|LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers]]
- 理由：两文都把预训练非循环Transformer蒸馏为循环学生并采用共享块循环，但Dooop的固定点蒸馏与深度ODE机制和LoopDrive的区间条件循环加LoRA两阶段训练并不共享有辨识度的具体机制，证据不足以给出高置信关系。

## 2611.36219 → 2611.40542 · `uses_same_mechanism` · 0.60

- 来源：[[Papers/2611.36219|Looped-WAM: Efficient Robotic Manipulation via Looped World Action Modeling]]
- 目标：[[Papers/2611.40542|Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video]]
- 理由：两文都采用循环共享 Transformer 块并配合自适应停止/退出机制，但前者是视频-动作世界模型中的权重共享循环与退出门，后者是视频语言模型中只循环问题 token 与潜槽的循环潜推理，具体机制差异较大，不足以达到高置信度。

## 2612.13385 → 2612.17080 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2612.13385|Scaling Looped Language Models: Regularization and Efficiency in Depth]]
- 目标：[[Papers/2612.17080|LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers]]
- 理由：两文都研究循环Transformer在推理时的计算/状态开销问题，但前者关注大模型上循环结构选择与agentic任务收益，后者关注prefill早退与KV缓存削减，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2612.15005 → 2612.10513 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2612.15005|LoopDAS: Delta-Guided Activation Sparsity for Efficient Inference in Looped Language Models]]
- 目标：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 理由：两篇都针对循环语言模型推理延迟问题，但 LoopSeer 用无损投机解码加速循环 MoE，LoopDAS 用免训练激活稀疏减少重复投影计算，机制与问题侧重不同，仅属同一部署效率主题，证据不足以给出高置信度。

## 2612.16395 → 2611.35712 · `addresses_same_problem` · 0.60

- 来源：[[Papers/2612.16395|Thinking is Talking: Looped Transformers Natively Support Latent Communication]]
- 目标：[[Papers/2611.35712|Looped Transformers: When Does Recurrence Pay Off?]]
- 理由：两文都研究循环 Transformer 的循环计算接口，但问题不同：前者关注实例间潜空间通信，后者关注循环计算何时提升质量或效率，仅属同一主题，不构成高度一致的研究问题。

## edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion → polymorphic-universal-transformer · `addresses_same_problem` · 0.60

- 来源：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两文都针对共享参数递归 Transformer 中刚性权重共享导致的表示同质化/表征坍塌问题，并分别用 token 级异质路径与条件稀疏子空间来缓解。但领域（视觉 vs 语言）与具体问题表述不同，且无相互引用，置信度低于 0.82。

## edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion → openreview-chaingpt · `uses_same_mechanism` · 0.60

- 来源：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都采用共享隐藏层递归 Transformer 加 token/位置级动态深度分配的具体机制，但一篇用于视觉分类、一篇用于语言推理，且未互相引用，机制相似但应用领域不同，证据不足以给出高置信度。

## implicitly-defined-neural-networks-for-sequence-labeling → 2006.08591 · `addresses_same_problem` · 0.60

- 来源：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 目标：[[Papers/2006.08591|Monotone operator equilibrium networks]]
- 理由：两文都针对隐式定义/平衡点网络的前向求解与隐式反传问题：INN 用 Newton-Krylov 解耦合非线性方程组，monDEQ 用单调算子分裂保证唯一平衡点并稳定求解；但 INN 面向序列标注的边值问题，monDEQ 面向一般隐深度网络的收敛保证，问题侧重不同，且无相互引用。

## openreview-chaingpt → polymorphic-universal-transformer · `addresses_same_problem` · 0.60

- 来源：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两文都关注固定深度/共享参数递归 Transformer 的表达力瓶颈与计算成本，但 ChainGPT 聚焦潜在推理与图灵完备，PUT 聚焦 UT 的秩坍缩与计算分布偏斜，问题表述不完全一致，仅属同一主题下的相近问题。

## polymorphic-universal-transformer → universal-speech-transformer · `addresses_same_problem` · 0.60

- 来源：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都研究 Universal Transformer 式共享参数递归的深度扩展问题：UST 指出 UT 直接用于 ASR 时深度嵌入稀释信息与部分更新低效，PUT 指出 UT 的刚性共享导致秩坍缩与计算分布偏斜。问题高度相关但领域不同，且 PUT 未引用 UST，证据不足以高置信。

## 2609.33270 → 2609.40305 · `uses_same_mechanism` · 0.58

- 来源：[[Papers/2609.33270|Structured Sparse Memory for Recurrent Reasoning]]
- 目标：[[Papers/2609.40305|Looped Diffusion Transformer]]
- 理由：两文都使用权重共享的循环 Transformer 块以固定参数增加有效深度，但 CHARM 面向 ARC 递归推理与任务记忆，Looped-DiT 面向文生图扩散并加入深监督与自调制注意力。共享的循环块机制较宽泛，且无直接引用/对比证据，置信度低于 0.82。

## 1511.04491 → 2610.17877 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/1511.04491|Deeply-Recursive Convolutional Network for Image Super-Resolution]]
- 目标：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 理由：两篇论文都采用共享权重的循环块来增加有效深度，并都依赖对循环中间状态的监督来使深层循环可训练：DRCN 用递归监督监督每次递归后的特征图，LoopREG 把表示监督放在共享循环块处并读取最后一次循环的端点。但任务领域（超分辨率 vs 扩散生成）和具体监督形式差异很大，共享的是“循环共享权重 + 中间状态监督”这一较宽泛机制，缺乏有辨识度的同一具体机制，因此置信度低于 0.82。

## 1803.06396 → 2609.35274 · `addresses_same_problem` · 0.55

- 来源：[[Papers/1803.06396|Reviving and Improving Recurrent Back-Propagation]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两文都涉及循环/隐式模型的不动点与收敛性分析，但前者关注梯度近似与内存，后者关注多吸引子集合值表达力，研究问题差异较大，仅弱相关。

## 1807.05353 → 2612.04683 · `addresses_same_problem` · 0.55

- 来源：[[Papers/1807.05353|Recurrent Stacking of Layers for Compact Neural Machine Translation Models]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两文都研究循环堆叠/重复同一块以扩展有效深度，但前者关注跨层参数共享压缩 NMT 模型规模，后者关注循环语言模型中额外计算应继续循环还是分支，研究问题并不高度一致，证据不足以给出高置信关系。

## 1810.06682 → 2610.22796 · `shares_bottleneck` · 0.55

- 来源：[[Papers/1810.06682|Trellis Networks for Sequence Modeling]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都涉及跨深度共享权重/参数共享的循环式深度细化，但 TrellisNet 是时序卷积网络，目标论文是循环 Transformer 加因果潜工作区，机制与问题差异较大，仅共享“跨深度共享参数”这一宽泛瓶颈，证据不足以给出高置信关系。

## 2101.00234 → 2610.23036 · `predecessor_of` · 0.55

- 来源：[[Papers/2101.00234|Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：Subformer 的三明治式参数共享（首尾层独立、中间层共享）与后文对 prelude–loop–coda 包络的受控分析在结构思想上相近，但后文卡片未明确引用或沿用 Subformer，仅凭结构相似不足以构成高置信度的前驱关系。

## 2103.12803 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.55

- 来源：[[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两篇论文都研究隐式定义网络（通过不动点/方程组定义隐藏状态）的训练与求解，但具体问题不同：JFB 聚焦于避免隐函数定理导出的 Jacobian 线性求解以降低反向传播成本，而 INN 聚焦于用耦合非线性方程组实现非因果双向序列建模。二者共享隐式网络这一主题，但研究问题并不高度一致，因此置信度低于 0.82。

## 2104.06022 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2104.06022|Lessons on Parameter Sharing across Layers in Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究跨层参数共享/循环复用 Transformer 块以在不复制参数的情况下增加深度或计算，但具体问题不同：前者研究 M 层参数构造 N 层的共享策略，后者研究在共享深度细化中加入因果潜工作区。二者共享参数共享循环 Transformer 这一主题，但研究问题并不高度一致，证据间接，置信度低于 0.82。

## 2106.04537 → 2610.19220 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2106.04537|Can You Learn an Algorithm? Generalizing from Easy to Hard Problems with Recurrent Networks]]
- 目标：[[Papers/2610.19220|Riding the Fixed-Point Curve: Image Classification in the Continuous Thought Machine]]
- 理由：两文都关注循环网络在推理时增加迭代/tick 能否带来有用计算，但研究对象与问题层次不同：前者研究简单训练后外推到更难问题（逻辑外推），后者分析已训练 CTM 的 tick 轨迹动力学。仅属同一主题下的弱相关，证据不足以达到高置信。

## 2106.04537 → 2610.31421 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2106.04537|Can You Learn an Algorithm? Generalizing from Easy to Hard Problems with Recurrent Networks]]
- 目标：[[Papers/2610.31421|How Depth Growth and Looping Shape In-Context Learning in Language Models]]
- 理由：两文都涉及循环网络在测试时增加迭代以扩展计算，但前者研究从简单到困难问题的逻辑外推，后者研究预训练语言模型中上下文学习的获得、保持与机制，研究问题并不高度一致，证据不足以给出高置信关系。

## 2106.14342 → 2609.35274 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两文都研究隐式/循环模型的不动点收敛与稳定性，但前者关注 Jacobian 正则化加速唯一不动点收敛，后者关注多吸引子集合值表示并论证唯一平衡点的阻碍，问题方向相反，不构成同一研究问题。

## 2110.07732 → 2610.22796 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2110.07732|The Neural Data Router: Adaptive Control Flow in Transformers Improves Systematic Generalization]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都采用跨深度权重共享的 Transformer 作为核心结构，但 NDR 的辨识性机制是 copy gate 与 geometric attention，而目标文是因果潜工作区（门控前缀写入与内容寻址读取）；共享的“权重共享 Transformer”过于宽泛，不足以构成高置信度的同机制关系。

## 2202.05826 → 2610.19552 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2202.05826|End-to-end Algorithm Synthesis with Recurrent Networks: Extrapolation without Overthinking]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两文都关注“测试时增加循环迭代次数以扩展有效计算”这一循环深度模型的核心问题，但具体任务域（算法外推 vs 动力系统预测）差异较大，且目标论文未引用或对比源论文，只能算弱相关。

## 2207.00787 → 2604.11279 · `transfers_idea_from` · 0.55

- 来源：[[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]
- 目标：[[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 理由：两篇论文都把迭代求解器视为不动点并用隐式微分替代展开反向传播，机制高度相似；但目标论文卡片未提供任何引用或沿用来源论文的原文证据，仅凭机制相似不足以确认方向性转移，故置信度低于0.82。

## 2211.09961 → 2608.23725 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2211.09961|Path Independent Equilibrium Models Can Better Exploit Test-Time Computation]]
- 目标：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 理由：两文都研究深度平衡模型（DEQ）的隐式微分/不动点求解行为，但问题焦点不同：前者关注路径无关性与向上泛化，后者关注近奇异Jacobian导致的伴随放大与梯度控制，仅属同一主题下的不同问题，证据不足以达到高置信。

## 2310.07096 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2310.07096|Sparse Universal Transformer]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都采用“共享参数块 + 按 token/时间步动态分配计算深度”的机制：SUT 用共享参数的 Universal Transformer 块配合 stick-breaking 动态停机，Edge-RecViT 用共享 hidden 层的递归 Transformer 配合 EARR 为每个 token 预测递归深度。但两者分属 NLP 与视觉领域，且动态深度分配的具体实现（stick-breaking 概率停机 vs. MLP 深度分类器）差异较大，属于宽泛的机制相似而非共享有辨识度的具体机制，因此置信度低于 0.82。

## 2310.10845 → 2608.31067 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2310.10845|CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两文都研究循环/通用Transformer的深度泛化与自适应计算，但前者通过CoT式中间表示和Mixture of Repeats提升语言建模，后者通过构造性电路归约实现符号任务的完美长度泛化。问题有交集但不高度一致，置信度低于0.82。

## 2402.13572 → 2608.15062 · `predecessor_of` · 0.55

- 来源：[[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 目标：[[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 理由：两篇论文都采用前奏-循环核心-尾声的循环Transformer架构，AlgoFormer（2024）明确将Transformer分为pre/looped/post三部分，GRT（2026）采用prelude-shared-coda架构。但目标论文的related_work中未明确引用AlgoFormer，仅凭架构相似性和发表时间无法确认后作对前作的引用或沿用，因此置信度低于0.82。

## 2405.16039 → 2606.04438 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 目标：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 理由：两篇都试图解决循环/共享层 Transformer 在参数-计算比上的劣势，但 MoEUT 用 MoE 加宽共享层以在语言建模上追平标准 Transformer，LoopMoE 则在严格匹配参数与 FLOPs 下比较循环 MoE 与 Vanilla MoE。问题相关但目标与实验设置不同，未达到高度一致，置信度低于 0.82。

## 2410.08292 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2410.08292|Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究循环/共享块 Transformer 的深度复用，但 2410.08292 关注上下文线性回归的可学习性与收敛理论，2610.22796 关注字节级语言建模中因果前缀摘要通路，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2410.11268 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2410.11268|Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究循环/共享块 Transformer 的深度复用，但问题焦点不同：前者是 ICL 中多步梯度下降的样本复杂度理论，后者是字节级语言建模中引入因果前缀工作区。仅共享“循环 Transformer”这一宽泛主题，不构成高度一致的研究问题，故置信度低于 0.82。

## 2410.11268 → 2610.11472 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2410.11268|Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两文都使用权重共享的循环 Transformer 对隐藏状态反复精炼，但具体机制不同：前者用线性注意力模拟多步梯度下降，后者用 64 个潜在槽位并行迭代精炼并配合均值反馈。共享“循环精炼”这一较宽泛机制，辨识度不足，置信度低于 0.82。

## 2410.15059 → 2609.35274 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两文都研究循环/平衡 GNN 的不动点求解，但问题焦点不同：DEAR 关注用平衡求解替代算法步数监督，多吸引子 GNN 关注用多平衡点表示集合值映射。共享“平衡 GNN 的不动点”这一主题，但研究问题并不高度一致，故置信度低于 0.82。

## 2410.15059 → 2609.03358 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]
- 目标：[[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]]
- 理由：两文都把问题写成不动点并用隐式微分，但 DEAR 的不动点是 GNN 节点嵌入，TWT 的不动点是整条子系统轨迹；共享“不动点+隐式微分”抽象框架，但具体机制与对象差异大，不足以构成有辨识度的同一机制。

## 2502.07827 → implicitly-defined-neural-networks-for-sequence-labeling · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两文都用不动点方程隐式定义序列隐藏状态并用迭代求解，但前者是隐式 SSM 的固定点迭代与并行训练，后者是整条序列的耦合非线性方程组加 Newton–Krylov/BiCG-STAB，具体机制不同，仅共享隐式不动点框架。

## 2509.23314 → 2606.29983 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：两文都研究循环深度Transformer的循环深度/早停问题，但关注点不同：前者研究循环迭代几何与推理时早停准则，后者研究训练时停止调度对长度外推稳定性的影响。研究问题同属循环深度控制但并非高度一致，证据间接，故置信度低于0.82。

## 2510.10089 → 2610.14456 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2510.10089|What Makes Looped Transformers Perform Better Than Non-Recursive Ones]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的机制，但问题焦点不同：前者解释循环结构为何在推理任务上优于非递归结构（损失景观归纳偏置），后者刻画训练后冻结块在超过训练深度展开时的外推窗口与有害迭代。二者同属循环 Transformer 机制研究主题，但研究问题并不高度一致，且双方卡片未互相引用，故仅给低置信度。

## 2512.14693 → 2603.19714 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2512.14693|Universal Reasoning Model]]
- 目标：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 理由：两篇论文都关注循环/通用 Transformer 的迭代计算，但研究问题并不高度一致：URM 关注增强通用 Transformer 的非线性与优化稳定性以提升 ARC-AGI 推理，LoopRPT 关注为循环语言模型设计强化预训练以解决潜在推理与 token 级奖励的信用分配不匹配。仅同属循环架构主题，不足以构成高度一致的研究问题，故置信度低于 0.82。

## 2512.14693 → 2606.18206 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2512.14693|Universal Reasoning Model]]
- 目标：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 理由：两篇论文都研究循环Transformer在推理任务上的性能，但 URM 关注非线性增强和优化稳定性，FPRM 关注信号传播和自适应停止，具体问题不同，证据不足。

## 2601.21582 → 2603.04971 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]]
- 目标：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 理由：两文都关注深度循环/MoE架构中参数与计算效率的扩展问题，但具体研究问题不同：Dreamer聚焦深度循环的隐藏尺寸瓶颈与注意力混合，MOUE聚焦跨层复用专家池引入虚拟宽度。仅属同一主题，未达到高度一致的研究问题，故置信度低于0.82。

## 2602.07845 → 2607.15456 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 目标：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 理由：两篇论文都涉及循环Transformer的推理效率，但RD-VLA关注潜在空间迭代精炼和自适应停止，LLA关注KV缓存压缩。共享的只是循环Transformer背景，具体机制不同。

## 2602.09080 → 2608.26973 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都研究递归/循环 Transformer 架构，但研究问题并不高度一致：RecursiveVLM 关注多模态 LMM 中跨步特征错位与部署自适应推理，RecursiveGPT 关注有限数据预训练下解耦参数量与每 token 计算量。二者同属递归 Transformer 主题，但目标场景和核心问题不同，证据不足以支撑高置信度的同一问题关系。

## 2602.09080 → 2608.29376 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇都研究递归/循环 Transformer 在特定任务上的有效性，但任务域不同（多模态 LMM vs 代码生成），且核心问题分别是跨步特征错位与逐步可预测性 vs 教师强制拟合能否延续到自由生成及训练轨迹。仅同属递归 Transformer 主题，研究问题并不高度一致，故置信度低于 0.82。

## 2602.09080 → 2610.34563 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 目标：[[Papers/2610.34563|Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks]]
- 理由：两文都采用共享 Transformer 块跨递归步复用的循环机制，但 RecursiveVLM 的核心是模态独立递归连接器与单调递归损失，2610.34563 的核心是 CLIP 块复用与蒸馏，具体机制差异较大，仅共享宽泛的循环 Transformer 思路，不足以达到 0.82。

## 2602.10520 → 2606.18206 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2602.10520|Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models]]
- 目标：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 理由：两篇论文都涉及循环/循环Transformer的推理，但研究问题不同：RLTT关注如何为循环语言模型的潜在轨迹分配强化学习信用，FPRM关注固定点收敛作为停止机制与信号传播。二者共享'循环架构中的潜在推理'这一宽泛主题，但并非高度一致的研究问题，因此置信度低于0.82。

## 2602.11698 → 2604.18839 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2602.11698|SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion]]
- 目标：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 理由：两篇论文都关注循环Transformer的递归计算效率与训练稳定性，但具体研究问题差异较大：SpiralFormer聚焦多分辨率递归以学习层级依赖，DRM聚焦扩散式去噪训练以解决稀疏监督。二者同属循环Transformer改进主题，但并非高度一致的研究问题，证据间接，置信度低于0.82。

## 2603.01914 → 2608.09444 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两文都处理循环语言模型中 token 级自适应深度导致的计算分配/批处理效率问题，但 AdaPonderLM 关注训练时的门控剪枝，CDB 关注推理系统的调度与 KV 缓存，机制不同，仅共享“自适应深度使标准批处理失效”这一瓶颈，证据为间接对应，故置信度低于 0.82。

## 2603.08391 → 2608.18171 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两文都研究循环Transformer/循环语言模型能否通过额外潜在迭代计算提升推理能力，但具体任务不同（数学/常识基准 vs 组合式工具调用），且无相互引用证据，只能算同一主题下的相近问题，不足以达到高置信度。

## 2603.08391 → 2611.27823 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 目标：[[Papers/2611.27823|Mixture of Latent Recursions for Low-Rank Adaptation]]
- 理由：两者都使用自适应/条件递归与停止机制，但前者在Transformer块层面循环并加记忆库，后者在LoRA潜在空间内递归精炼，具体机制差异较大，仅属弱相似。

## 2603.19714 → 2606.18208 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 目标：[[Papers/2606.18208|Looped World Models]]
- 理由：两篇论文都关注循环/权重共享架构中的潜在迭代推理与信用分配/计算深度分配问题，但具体任务不同（语言模型强化预训练 vs 世界模型状态转移），研究问题只是主题相近而非高度一致，因此置信度低于0.82。

## 2604.09870 → 2607.27656 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2604.09870|Relational Preference Encoding in Looped Transformer Internal States]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究循环Transformer的内部迭代状态，但研究问题不同：前者研究偏好信息在迭代状态中的编码形式（关系性vs绝对性），后者研究共享循环块在输入条件参考点的响应控制（SCSE）。同属循环Transformer主题，但并非高度一致的研究问题，证据不足以支持高置信度关系。

## 2604.11279 → 2608.23725 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 目标：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 理由：两篇论文都涉及深度平衡模型（DEQ）的隐式微分与反向传播，但关注的具体瓶颈不同：DEQ-Unmix 关注展开方法的高内存与数值精度问题，并用隐式微分实现常数内存；Response Renormalization 关注近奇异 Jacobian 导致的伴随放大与梯度不稳定。二者共享 DEQ 隐式微分这一机制背景，但并非同一具体瓶颈，且双方卡片均未提供相互引用或直接对比证据，因此只能给出较低置信度的弱关系。

## 2604.12946 → 2605.11011 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 理由：两篇论文都关注循环/循环架构训练不稳定（残差爆炸、损失尖峰、隐藏状态漂移）这一核心问题，并分别提出稳定化方案（Parcae 的谱范数约束与 LoopUS 的选择性门控）。但二者的问题设定不同：Parcae 从头训练循环语言模型并研究缩放定律，LoopUS 则是对预训练 LLM 做后训练改造，因此只能算弱相关，置信度低于 0.82。

## 2604.18839 → 2605.20613 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 目标：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 理由：两文都关注循环/层级递归架构在有限参数与计算预算下的高效推理与训练，但具体任务（ARC-AGI符号推理 vs 语言模型预训练）和核心问题（稀疏监督下的长程细化 vs 极小预算预训练）差异较大，仅属同一主题下的弱相关，不足以判定为高度一致的研究问题。

## 2604.18839 → 2603.05234 · `extends` · 0.55

- 来源：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 目标：[[Papers/2603.05234|Recursive Inference Machines for Neural Reasoning]]
- 理由：DRM在TRM基础上引入扩散式损坏与多步递归去噪，而RIM框架将TRM形式化为SimRIM并扩展重加权组件。两者都围绕TRM的递归推理展开，但DRM卡片未明确引用RIM，RIM卡片也未提及DRM，因此只能视为弱扩展关系，证据不足以达到高置信度。

## 2604.21254 → 2605.23872 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2604.21254|Hyperloop Transformers]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：两篇论文都涉及循环 Transformer 的推理/训练效率与性能，但研究问题并不高度一致：2604.21254 关注参数效率与超连接，2605.23872 关注免训练推理时循环冻结检查点。仅属同一主题，证据不足以给出高置信度关系。

## 2604.21999 → 2608.31067 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都研究单块 Universal Transformer 的递归推理能力，但具体问题不同：前者关注记忆 token 与 ACT 初始化陷阱，后者关注通过构造实现精确电路归约与长度泛化。仅属同一主题，不构成高度一致的研究问题，故置信度低于 0.82。

## 2604.21999 → 2607.10110 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2604.21999|Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning]]
- 目标：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 理由：两篇论文都涉及循环/递归架构中的自适应计算（ACT/退出门），但一篇在单块UT+记忆token上研究Sudoku，另一篇在Looped Mamba上研究缓存孔与可执行跳过。二者共享“自适应深度/提前退出”这一宽泛瓶颈，但机制与任务差异大，且无直接引用或对比证据，故置信度低。

## 2604.25551 → 2605.21488 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 目标：[[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 理由：两文都研究循环/迭代模型的收敛与停止语义，但问题层次不同：前者是图神经网络表达能力的逻辑刻画，后者是潜在推理中吸引子景观与测试时扩展。仅共享“收敛/不动点”主题，研究问题并不高度一致，故置信度低于0.82。

## 2605.01220 → 2609.35274 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2605.01220|Visual Implicit Autoregressive Modeling]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两篇论文都使用隐式不动点/平衡层与不动点迭代作为核心机制，但应用领域与具体设计差异很大：VIAR 在视觉自回归的每尺度中插入单个隐式 transformer 块并用 S-JFB 训练；多吸引子 GNN 则研究循环消息传递 GNN 的多个吸引子以表示集合值映射。共享的“不动点迭代”机制较宽泛，且双方未互相引用或对比，因此置信度低于 0.82。

## 2605.07721 → 2608.03624 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都针对循环Transformer的推理效率问题，但具体问题不同：前者关注KV缓存内存随推理深度线性增长，后者关注潜在过度思考和未分化计算。虽然都涉及循环模型的效率，但研究问题并不高度一致。

## 2605.07721 → 2608.09444 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2605.07721|Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都针对循环语言模型推理效率的瓶颈，但侧重点不同：MELT解决KV缓存随推理深度线性增长的内存瓶颈，CDB解决不同token循环次数不同导致标准批处理失效的调度瓶颈。两者共享'循环LM推理效率'这一上位瓶颈，但具体瓶颈机制不同，证据为间接关联，置信度低于0.82。

## 2605.09165 → 2606.18208 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 目标：[[Papers/2606.18208|Looped World Models]]
- 理由：两篇论文都研究循环Transformer架构，但研究问题不同：前者关注循环语言模型的扩展性瓶颈（稠密FFN）及MoE修复，后者关注世界建模中的长时程模拟与参数效率。仅共享'循环架构'这一宽泛主题，不构成高度一致的研究问题，故置信度低于0.82。

## 2605.09226 → 2605.07277 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 目标：[[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 理由：两篇论文都涉及权重共享/隐式不动点动力学，但研究问题不同：2605.07277 研究多解集值映射的吸引子表示，2605.09226 研究量子信号注入图 DEQ 不动点算子的路径比较。二者共享隐式平衡模型背景，但并非高度一致的研究问题，证据间接，置信度低于 0.82。

## 2605.11011 → 2606.18208 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 目标：[[Papers/2606.18208|Looped World Models]]
- 理由：两篇论文都关注将预训练/标准模型改造为循环架构以利用测试时迭代计算，但LoopUS聚焦语言模型推理，LoopWM聚焦世界模型的环境状态模拟，研究问题并不高度一致，仅属同一主题下的弱相关，故置信度低于0.82。

## 2605.12578 → 2605.16048 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 目标：[[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 理由：两篇论文都采用“单一共享块循环复用”的深度循环机制，但一篇用于THz信道估计的Transformer块，另一篇用于时间序列分类的SSM块，领域与具体模块差异较大，属于宽泛的循环复用相似，证据不足以给出高置信度。

## 2605.16048 → 2606.18524 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 目标：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 理由：两篇论文都涉及循环/深度复用的参数共享架构，但 Looped SSMs 研究的是 SSM 中深度循环与输入重塑对时间序列分类的影响，而 2606.18524 研究的是循环 Transformer 的残差缩放与超参数迁移。研究问题并不高度一致，仅共享循环架构这一宽泛主题。

## 2605.16343 → 2610.10625 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.16343|LoopQ: Quantization for Recursive Transformers]]
- 目标：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 理由：两篇论文都研究循环语言模型（LoopLM）在共享块递归复用下的行为，但一篇关注低比特量化退化，另一篇关注跨循环深度的越狱安全，研究问题并不高度一致，仅共享同一模型族背景，因此置信度低于0.82。

## 2605.18464 → 2609.03181 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 目标：[[Papers/2609.03181|Jina-OCR-v1: Efficient Document Parsing with Speculative Decoding and Dense Verifiable Rewards]]
- 理由：两文都采用“单个轻量模块跨迭代/跨深度共享参数”的递归计算机制（PERL 的共享 thought projector 与 Jina-OCR 的共享 FastMTP 草稿块），但任务域（冻结 CLIP 少样本适应 vs 文档解析投机解码）与模块功能差异明显，且无互相引用，仅属机制层面的弱相似。

## 2605.19705 → 2608.23725 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 目标：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 理由：两文都关注深度平衡模型（DEQ）训练/反向传播中的不稳定性，但具体问题不同：i-DEQ 针对不动点求解的计算成本与训练不稳定，Response Renormalization 针对近奇异 Jacobian 导致的伴随放大。同属 DEQ 稳定性主题但研究问题并不高度一致，故置信度低于 0.82。

## 2605.19705 → 2606.14498 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 目标：[[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]
- 理由：两文都将预测建模为不动点求解并使用隐式微分/加速求解器，但i-DEQ聚焦图像复原的惯性加速与重启，HamEvo聚焦SCF单步更新算子与轨迹监督，共享机制（不动点+隐式微分）较宽泛，置信度低。

## 2605.19943 → 2606.03741 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 目标：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 理由：两篇论文都研究递归/层次化潜在推理模型（TRM/HRM）的推理时行为与失效模式，但具体问题不同：PTRM 关注确定性递归陷入次优盆地并引入随机轨迹逃逸，Subgoal-Augmented HRM 关注潜在推理中子目标承诺时长对组合规划的影响。二者共享“潜在递归推理的稳定性/逃逸”主题，但研究问题并不高度一致，证据不足以给出高置信度。

## 2605.19943 → 2606.26488 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：两篇论文都研究TRM的推理能力，但2605.19943关注通过噪声注入提升推理准确率，2606.26488关注压缩对推理的影响，问题不同，仅共享TRM架构。

## 2605.20613 → 2605.20784 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 目标：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 理由：两篇论文都围绕HRM/TRM这类紧凑递归推理架构展开，但研究问题不同：前者关注高效预训练与架构设计，后者关注机制可解释性与交互局部性测量。仅共享研究对象，不构成高度一致的研究问题，故置信度低于0.82。

## 2605.20784 → 2607.28751 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 目标：[[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 理由：两篇论文都关注循环/递归架构中“计算如何在深度方向展开”这一问题，但具体研究问题差异较大：前者是机制可解释性测量（交互局部性），后者是多模态嵌入的检索精度-效率权衡。仅属同一主题下的弱相关，不足以给出高置信度关系。

## 2605.20784 → 2609.38426 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 目标：[[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]
- 理由：两文都关注循环/层级递归架构中H/L状态的实际作用，但前者是机制测量框架，后者是视觉-语言扩展与性能验证，研究问题并不高度一致，证据不足以达到高置信度。

## 2605.23872 → 2608.11233 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两文都关注如何让冻结/预训练的现成Transformer获得循环深度带来的额外计算，但一篇是推理时无训练包装，另一篇是外科手术式改造并训练桥接/适配器，研究问题并不高度一致，证据间接，故置信度低。

## 2605.28919 → 2608.29376 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两文都关注紧凑/小规模模型通过递归深度而非参数堆叠获得推理能力，但具体任务（语言建模 vs 代码生成）和评估焦点（自适应暂停 vs 训练轨迹）差异较大，仅属同一主题下的弱相关，不足以构成高度一致的研究问题。

## 2605.28919 → 2608.09444 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都涉及循环/自适应深度语言模型，但 CosmicFish-HRM 关注紧凑模型中的自适应推理深度，而 CDB 关注循环语言模型的高效批处理推理系统。两者共享的瓶颈是循环深度导致每个 token 的计算量不同，但 CosmicFish-HRM 并未明确讨论批处理或调度问题，CDB 也未引用 CosmicFish-HRM。证据不足以支持强关系。

## 2605.31215 → 2607.28989 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 目标：[[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 理由：两篇论文都使用固定点/隐式层与阻尼求解器作为核心机制，但FP-MGM面向掩码生成，SILVA面向图与视觉任务，且SILVA未引用FP-MGM，机制共享停留在“固定点求解器”这一较宽泛层面，缺乏可辨识的共享具体组件，故置信度低于0.82。

## 2606.01495 → 2607.28751 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 目标：[[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 理由：两篇论文都采用“prelude/前缀 + 共享权重循环核心 + coda/后缀”的深度循环拓扑，并只循环中间一段层。但 CART 的核心机制是冻结 KV 锚点与 LTI 门，ReLoop-UME 的核心是检索寄存器与终端对比训练，二者共享的只是较宽泛的循环拓扑，缺乏可辨识的具体机制共享，因此置信度低于 0.82。

## 2606.03287 → 2611.09458 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 目标：[[Papers/2611.09458|Left-Right-Consistent Iterative Stereo Matching via Cross-Injection]]
- 理由：两文都关注迭代式细化中跨视图/左右视图一致性不足的问题，但任务域不同（两视图三维重建 vs 立体匹配），且无相互引用证据，仅属弱相关。

## 2606.03287 → 2608.11352 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 目标：[[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 理由：两文都采用“共享/可重复的迭代精炼层”这一具体机制：BA-T 用可重复的单层 Transformer 层在隐式 token 空间迭代更新位姿与几何；RK 论文把迭代精炼解码器的每步更新视为 ODE 离散化并用高阶 Runge-Kutta 替换残差更新。但两者应用领域（两视图三维重建 vs 手语翻译）和更新对象不同，且双方卡片均未互相引用或对比，机制相似性偏宽泛，故置信度低于 0.82。

## 2606.03741 → 2606.06245 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 目标：[[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 理由：两文都研究潜在推理（隐藏状态中的多步计算）而非显式token推理，但具体问题不同：前者研究层次化潜在推理中的子目标持久性权衡，后者研究VLA策略的多路径潜在假设与奖励引导聚合。同属潜在推理主题但研究问题不一致，证据不足以支持高置信关系。

## 2606.03741 → 2609.01117 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两文都在 HRM/TRM 式层级循环骨干上引入显式高层到低层的信号（子目标注入 vs 提议器+循环精炼器），但具体机制不同：前者是封建式方向性子目标与余弦对齐损失，后者是任务专用提议器加有界残差修正，共享的仅是'层级循环+高层引导低层'的宽泛框架。

## 2606.04438 → 2607.13491 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 目标：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 理由：两文都研究循环 Transformer 中共享参数反复访问带来的训练稳定性问题，但 LoopMoE 侧重 MoE 主干的对称性与容量平衡，DeepLoop 侧重残差缩放指数，问题重合度不足以达到高置信。

## 2606.06574 → 2607.12945 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.06574|Skip a Layer or Loop It? Learning Program-of-Layers in LLMs]]
- 目标：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 理由：两文都关注“固定深度前向传播对多样输入不够灵活、需在推理时动态调整计算深度”这一宽泛问题，但应用领域（LLM数学推理 vs 序列推荐）和具体机制差异很大，仅属主题相近，未达到高度一致的研究问题，故置信度低于0.82。

## 2606.09357 → 2609.29768 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.09357|Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition]]
- 目标：[[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]
- 理由：两文都研究 Transformer 中跨层权重复用/循环的组织方式（复用多少、放在哪里、顺序如何）对性能的影响，但应用领域分别为 ASR 编码器与流匹配 TTS，研究问题并非高度一致，仅属同一设计主题下的平行研究，故置信度低于 0.82。

## 2606.14498 → 2606.22462 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]
- 目标：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 理由：两篇论文都将循环/迭代更新建模为连续动力系统或不动点求解，并采用隐式微分/收敛分析。但HamEvo的机制是SCF单步更新算子的不动点，AdaR是带步信息的循环图消息传递，具体机制差异较大，仅共享'循环+不动点'的宽泛框架，不足以构成高置信度的机制共享。

## 2606.18023 → 2609.01117 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两文都使用循环/递归精炼来扩展有效计算深度，但2606.18023是并行循环Transformer编码器的循环数选择，2609.01117是冻结LLM前的微型递归精炼器，具体机制与目标差异较大，且无互相引用证据。

## 2606.18206 → 2606.22462 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 理由：两文都关注循环/递归模型在测试时如何自适应分配计算量（halting/迭代预算），但具体问题域不同：FPRM针对Transformer循环推理的停止机制与信号传播，AdaR针对图神经网络的感受野自适应与迭代预算泛化。仅属同一主题下的相近问题，未达到高度一致的研究问题，故置信度低于0.82。

## 2606.18206 → 2608.29376 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都研究循环/递归Transformer在推理任务上的有效深度与信号传播问题，但任务域不同（算法谜题 vs 自然语言到代码生成），且FPRM关注固定点停止机制，TRM-AR关注训练轨迹评估，研究问题仅部分重叠，不足以构成高度一致的研究问题。

## 2606.18524 → 1511.08228 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 目标：[[Papers/1511.08228|Neural GPUs Learn Algorithms]]
- 理由：两篇论文都关注循环/权重共享架构的深度扩展与训练稳定性问题，但具体问题不同：Neural GPU 关注从示例学习算法并泛化到长输入，而循环 Transformer 论文关注残差缩放与超参数迁移。仅属同一主题下的弱相关，未达到高度一致的研究问题，故置信度低于0.82。

## 2606.22462 → 2608.17981 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 目标：[[Papers/2608.17981|Recirculation]]
- 理由：两者都引入循环机制以增强模型能力，但具体机制不同：AdaR在图上循环，recirculation在Transformer层间循环，且应用领域不同。

## 2606.26488 → 2608.04879 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两文都研究递归/循环Transformer在资源受限下的行为，但具体问题不同：前者研究量化压缩对递归推理模型的影响，后者研究循环ViT在FLOPs/参数约束下的精度权衡与ODE求解器偏差。同属递归模型压缩/效率主题，但研究问题并不高度一致，故置信度较低。

## 2606.26488 → 2608.29376 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都研究递归/循环推理模型（TRM 家族）的评估与行为，但具体问题不同：前者研究边缘压缩下递归推理的深度-精度交互与量化损伤，后者研究代码生成中递归模型相对参数/深度匹配 Transformer 的拟合与自由生成优势随训练轨迹的变化。共同点仅是“递归推理模型”这一主题，研究问题并不高度一致，因此置信度低于 0.82。

## 2606.31779 → 2607.13491 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 目标：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 理由：两篇论文都涉及循环/填充 Transformer 的深度复用，但 LOTUS 关注潜在推理监督与延迟，DeepLoop 关注共享参数循环的残差缩放稳定性；卡片证据未显示二者互相引用或针对同一具体瓶颈，仅共享“循环 Transformer 深度复用”这一宽泛背景，不足以给出高置信关系。

## 2606.31796 → 2609.01343 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2606.31796|CHERRY: Compressed Hierarchical Experts with Recurrent Representational Yield]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都采用循环/复用共享 Transformer 块来增加有效深度，但 CHERRY 的循环是压缩后展开并配合选择性监督与 MoEE，SMELT 是预算匹配下循环中间一半层；共享“循环共享块”机制但实现与目标差异较大，证据不足以给出高置信度关系。

## 2607.00774 → 2608.13141 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.00774|Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers]]
- 目标：[[Papers/2608.13141|MergeOver: Post-Training Token Merging for Recursive Vision Transformers]]
- 理由：两文都关注递归/权重共享 ViT 的效率与表示利用问题，但具体研究问题不同：SoftMoR 解决递归中间表示未被充分利用、深度不能可靠扩展的问题；MergeOver 解决递归 ViT 与令牌合并结合的后训练压缩问题。仅属同一主题下的不同问题，证据不足以达到高置信度。

## 2607.06527 → 2607.12945 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 目标：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 理由：两篇论文都使用门控机制控制信息流：RSF-GLLM 用动态门控在结构传播与语义匹配间切换，RecRec 用 GRU 门控控制推理状态更新幅度。但二者应用领域（KGQA vs 序列推荐）和具体机制差异较大，门控只是局部组件，共享机制不够有辨识度，因此置信度较低。

## 2607.10128 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.10128|Energy-guided Recursive Model]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两文都关注递归/隐式状态模型的推理与求解，但 ERM 的核心问题是候选轨迹选择、采样与深度停止，INN 的核心问题是用隐式方程组替代因果 RNN 以获得双向耦合；研究问题并不高度一致，仅共享“递归状态求解”这一宽泛主题，故置信度低于 0.82。

## 2607.10128 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.10128|Energy-guided Recursive Model]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都关注递归/循环模型测试时扩展的深度与停止问题：ERM 用显式能量选择候选并早停，Looped-II 用不动点解释并削减深度成本、学习深度先验。问题相关但方法路线不同，且无相互引用，置信度低于 0.82。

## 2607.10541 → 2605.06510 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 目标：[[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 理由：两文都关注单次前向/固定深度模型缺乏迭代精炼的问题，并采用递归/循环精炼共享状态；但领域分别为序列推荐与表格基础模型，研究问题并非高度一致，证据偏弱。

## 2607.10681 → 2607.27656 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.10681|LayerNorm as Implicit Gain Control in Looped Transformers]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究循环 Transformer 的稳定性/动力学：前者分析 pre-LayerNorm 循环的谱半径与隐式增益控制，后者提出源中心状态演化以保证锚点不变性。但前者是稳定性理论分析，后者是架构设计方法，研究问题只是同属循环 Transformer 稳定性主题，并不高度一致，因此置信度低于 0.82。

## 2607.13491 → 2608.03624 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都研究循环 Transformer 的训练稳定性/有效深度问题，但具体问题不同：DeepLoop 关注共享参数导致的残差缩放与梯度聚合稳定性，LOOPMTP 关注循环间表示缺乏引导导致的潜在过度思考与未分化计算。同属循环 Transformer 主题但研究问题不一致，证据不足以达到高置信度。

## 2607.15456 → 2607.27656 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究循环权重共享 Transformer 的推理/训练问题，但具体问题不同：LLA 关注解码时跨循环 KV 缓存随循环次数增长的内存瓶颈，SCSE 关注共享块在输入条件参考点的响应与深度外推稳定性。二者同属循环 Transformer 主题，但研究问题并不高度一致，因此仅给出较低置信度。

## 2607.15456 → 2608.03624 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 目标：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 理由：两篇论文都研究循环权重共享 Transformer 的推理/训练问题，但具体问题不同：LLA 关注跨循环 KV 缓存的内存瓶颈，LOOPMTP 关注循环间表示缺乏引导导致的潜在过度思考与未分化计算。同属循环 Transformer 主题，但研究问题并不高度一致，因此置信度低于 0.82。

## 2607.15456 → 2609.34218 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 目标：[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]
- 理由：两文都研究循环权重共享 Transformer 的推理/训练效率问题，但具体问题不同：前者压缩跨循环 KV 缓存，后者缓解 LoRA 微调的后期循环偏置，仅属同一主题，不构成高度一致的研究问题。

## 2607.16051 → 2612.10513 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.16051|Loop the Loopies!]]
- 目标：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 理由：两文都研究循环MoE语言模型，但Loopie关注预训练计算匹配与缩放，LoopSeer关注解码阶段的专家带宽瓶颈与投机解码，研究问题并不高度一致，仅属同一主题。

## 2607.16237 → 2610.10996 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.16237|Quantizing Recursive Reasoning Models]]
- 目标：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 理由：两文都关注权重共享递归推理器在反复应用同一转移算子时的稳定性问题，但具体问题不同：前者研究低比特量化下转移算子的忠实性与轨迹漂移，后者研究潜状态不收敛到不动点时预测的不稳定性。二者共享“递归深度下状态/预测稳定性”这一主题，但研究问题并不高度一致，证据间接，故置信度低于0.82。

## 2607.20594 → 2610.11472 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.20594|When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两文都研究权重共享循环 Transformer 的机制与计算分配，但问题焦点不同：前者追问循环实际实现何种算法（串行前沿 vs 并行扫描）及如何测量，后者追问如何用循环精炼共享潜在工作区替代自回归潜在思维生成。同属循环 Transformer 主题但研究问题不一致，证据不足以达到高置信。

## 2607.27656 → 2608.29376 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇都涉及循环Transformer在语言/代码生成上的表现，但2607.27656关注共享块在输入条件锚点处的响应控制与深度外推，2608.29376关注递归模型在代码生成中教师强制与自由生成的评估差异。研究问题并不高度一致，仅同属循环模型评估主题，故置信度低。

## 2607.28751 → 2608.29376 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两文都采用共享块循环复用（recurrent depth）作为核心机制，但应用领域与具体设计差异很大（多模态嵌入检索 vs 代码生成），且双方卡片未互相引用或对比，机制相似性偏宽泛，不足以给出高置信度。

## 2608.03263 → 2608.16085 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.03263|The Ignition Is Real, and It Lives at the Readout: Latent composition, difficulty-clocked ignition, and the interface-constituted commit in a recurrent-depth reasoner]]
- 目标：[[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 理由：两篇论文都研究30M参数循环深度推理器中内部状态与行为/读出之间的关系，但研究问题并不高度一致：前者追问组合点火信号的真实性与构成位置（工作空间/读出伪影/语言数据镜像），后者追问行为获取、内部可访问性与训练时间发展三个可观测变量如何分离。二者共享'循环深度推理器内部测量'这一主题，但核心问题不同，证据不足以支持高置信度的同一问题关系。

## 2608.03263 → 2608.18222 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.03263|The Ignition Is Real, and It Lives at the Readout: Latent composition, difficulty-clocked ignition, and the interface-constituted commit in a recurrent-depth reasoner]]
- 目标：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 理由：两篇论文都研究循环深度推理器在测试时增加迭代的行为，但问题焦点不同：2608.03263 追问组合点火信号的真实性与构成位置（读出界面 vs 隐藏状态），2608.18222 追问训练后算子的有限时间动力学状态如何预测深度外推并如何用固定点目标干预。二者共享“循环深度推理器 + 测试时迭代”这一主题，但研究问题并不高度一致，属于弱相关，故置信度低于 0.82。

## 2608.03263 → 2608.09444 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2608.03263|The Ignition Is Real, and It Lives at the Readout: Latent composition, difficulty-clocked ignition, and the interface-constituted commit in a recurrent-depth reasoner]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇论文都研究循环深度推理器，但关注点不同：前者研究组合点火信号的真实性，后者研究连续深度批处理的推理效率。虽然都涉及循环深度推理器的推理过程，但并未共享一个具体的、有辨识度的瓶颈机制。前者关注的是点火信号是否真实存在，后者关注的是不同token循环次数不同导致的批处理失效问题。两者之间没有明确的引用、沿用或对比证据，关系较弱。

## 2608.03624 → 2608.04879 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇都研究循环/共享块 Transformer 的迭代计算问题，但 LOOPMTP 关注用 MTP 软对齐缓解潜在过度思考并提升推理，bViT 论文关注在 FLOPs/参数受限下循环何时优于独立深度及 ODE 求解器偏差，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2608.03624 → 2608.26973 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都研究循环/递归Transformer在固定参数预算下通过重复应用共享块来扩展计算，但具体问题不同：前者关注循环中的潜在过度思考与未分化计算，用MTP软对齐引导；后者关注有限数据预训练下标准Transformer缩放失效，用递归权重共享与分解嵌入解耦参数与计算。同属循环Transformer主题但研究问题并不高度一致，故置信度低于0.82。

## 2608.03624 → 2608.29376 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都关注循环/递归 Transformer 在参数效率下的推理能力，但 LOOPMTP 聚焦于用多 token 预测软对齐缓解潜在过度思考，而 TRM-AR 研究小规模代码生成中递归模型相对参数/深度匹配基线的训练轨迹与自由生成表现，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2608.03624 → 2611.30581 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 目标：[[Papers/2611.30581|A Pipeline-Parallel System for Depth-Recurrent Models]]
- 理由：两文都围绕深度循环Transformer，但前者解决循环模型的潜在过度思考与未分化计算（算法/训练目标），后者解决循环模型跨阶段反馈下的流水线并行训练系统支持，研究问题并不高度一致，仅同属循环Transformer主题，故置信度低。

## 2608.06727 → universal-speech-transformer · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2608.06727|bioMoR: Biology-Guided Mixture-of-Recursions for Effective Genomic Learning]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都涉及 token 级自适应计算深度：bioMoR 用 MoR 路由决定每个 token 的递归步数，Universal Speech Transformer 用 ACT 决定每个时间步的层数。共享'逐 token 动态计算深度'这一机制，但具体实现（MoR 路由 vs ACT 停机）不同，且未显示直接引用，置信度中等偏低。

## 2608.08113 → 2608.11352 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 目标：[[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 理由：两篇论文都在迭代精炼/递归更新中采用残差式状态更新作为核心机制：ReLIT 明确以残差状态细化替代 TRM 的直接状态替换，而 RK 论文则把标准残差更新作为被改进的基线并保留残差兼容公式。但两者共享的只是“残差更新”这一较宽泛的机制，且 RK 论文并未引用 ReLIT，因此只能给出中等置信度。

## 2608.09444 → 2608.18171 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两篇论文都围绕循环语言模型（Looped LMs）展开，但研究问题不同：2608.09444 解决的是循环LM推理时因token循环次数不同导致标准批处理失效的系统效率问题；2608.18171 研究的是循环LM在组合式工具调用任务上的能力表现。二者同属循环LM主题，但并非高度一致的研究问题，证据不足以支撑高置信度关系。

## 2608.09444 → 1603.08983 · `extends` · 0.55

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 理由：CDB 面向循环语言模型的深度自适应推理，ACT 是循环网络自适应计算步数的奠基方法；但目标卡片未明确引用 ACT，仅共享“自适应深度/计算”问题，证据不足以达到高置信度。

## 2608.09888 → 2608.24136 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：两篇论文都涉及循环潜在推理模型，但2608.09888关注上下文学习与循环潜在推理结合，2608.24136提出测试时干预方法RoFB引导循环推理。共享的机制是循环潜在推理，但具体实现和目的不同，缺乏有辨识度的具体机制证据，因此置信度较低。

## 2608.09888 → 2608.29376 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都使用共享权重的循环/递归块来增加有效深度，但具体机制与任务差异很大：BDH-CQ 是演示驱动的循环记忆加潜在工作空间，TRM-AR 是自回归解码下复用两层块并配合深度监督。共享的只是“循环复用块”这一较宽泛的架构思想，缺乏有辨识度的同一具体机制，因此置信度低于 0.82。

## 2608.11352 → 2608.21207 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 目标：[[Papers/2608.21207|Curriculum-Aware Interpolate-then-Refine: Learned Physiological Time-Series Imputation under Realistic Missingness]]
- 理由：两文都采用迭代精炼/多遍细化机制，但具体机制不同（RK高阶积分 vs 双向GRU+共享权重Transformer细化），且领域不同（手语翻译 vs 生理时间序列插补），共享机制不够有辨识度，故置信度低。

## 2608.13141 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.13141|MergeOver: Post-Training Token Merging for Recursive Vision Transformers]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇都关注递归权重共享 ViT 在边缘部署中的效率问题，但具体问题不同：MergeOver 是后训练令牌合并以降低峰值激活内存，Edge-RecViT 是边缘感知动态深度分配以降低 FLOPs 和参数。同属高效递归 ViT 主题，但研究问题并不高度一致，且双方未互相引用或对比，证据不足以给出高置信关系。

## 2608.17981 → 2608.18171 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.17981|Recirculation]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两篇论文都涉及循环Transformer的应用，但前者关注推理期状态追踪，后者关注工具调用。虽然都利用循环机制，但研究问题不同，证据不足。

## 2608.18171 → 2608.31067 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都研究循环/权重共享Transformer的迭代计算能力，但研究问题并不高度一致：前者关注组合式工具调用中的智能体能力，后者关注符号电路归约与长度泛化。仅共享'循环Transformer'这一宽泛主题，不足以构成高置信度的同问题关系。

## 2608.18222 → 2608.29376 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两文都关注循环/递归深度模型在测试时增加迭代能否可靠转化为更好结果这一核心问题，但任务域（算法推理 vs 代码生成）和评估协议差异较大，属于同一主题下的相近问题而非高度一致的研究问题，故置信度低于0.82。

## 2608.24136 → 2608.29376 · `applies_to` · 0.55

- 来源：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：RoFB 论文在相关工作中将 TRM 列为可被其测试时干预方法作用的循环推理模型之一，并在 Sudoku 上对 TRM 做了实验；但目标论文是 TRM-AR 代码生成研究，并非 RoFB 直接实验对象，证据仅表明 RoFB 的方法族可作用于 TRM 类模型，属于弱应用关系。

## 2608.26973 → 2608.31067 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两文都采用权重共享的递归/循环Transformer块，但RecursiveGPT用于有限数据语言建模，目标论文用于电路归约与长度泛化，具体机制（固定步数 vs 深度感知位置编码+自主停机）差异大，仅共享宽泛的循环Transformer概念，置信度低于0.82。

## 2608.29376 → openreview-chaingpt · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两篇论文都关注固定深度/堆叠层 Transformer 的表达能力受限问题，并探索用递归/循环深度替代堆叠深度。但 2608.29376 聚焦小规模自然语言到 Python 代码生成中的评估方法（教师强制拟合 vs 自由生成、训练轨迹），而 ChainGPT 聚焦通用架构设计（层内多子步 + 层间循环）以提升推理能力与近线性复杂度。研究问题在“递归深度是否有效”这一主题上重叠，但具体问题、任务和评估目标差异较大，属于同主题而非高度一致的研究问题，故置信度低于 0.82。

## 2608.31067 → 2609.39967 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 目标：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 理由：两文都研究权重共享循环 Transformer 在算法/符号任务上的长度泛化与精确计算，但前者给出可证明正确的电路归约构造，后者在统一流水线中隔离 HRM/TRM/URM 的优化与稳定化因素，研究问题侧重不同，证据不足以给出高置信。

## 2609.01343 → 2610.22075 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇都使用循环共享块 Transformer，但 SMELT 是 MoE 语言模型中的预算匹配循环，2610.22075 是视觉语言模型中的剪枝后循环加线性适配器；共享机制宽泛，且双方未互相引用，证据不足以给出高置信关系。

## 2609.01924 → 2610.22796 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.01924|Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都涉及循环 Transformer 中的“工作区”概念，但机制不同：2609.01924 的“工作区”是 Jacobian lens 识别出的可言语化、因果可操控的中层表示带，属于分析对象；2610.22796 的“因果潜工作区”是显式设计的门控前缀写入与内容寻址读取模块，属于架构组件。二者共享“工作区”这一术语但具体机制不同，证据不足以支持高置信度关系。

## 2609.02982 → 2609.30277 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：两篇论文都把求解目标表述为不动点迭代（equation recast 用 u^{k+1}=G_N*[S_eff^k]；SheafDEQ 用 Picard 迭代求均衡），并都依赖迭代映射的收缩性来保证收敛。但两者的问题域（参数化 PDE 神经算子 vs 隐式图神经网络）与具体机制（解析重铸有效源 vs 正次齐次 sheaf 传播）差异很大，'不动点迭代'本身过于宽泛，不足以构成有辨识度的共享机制，故置信度低于 0.82。

## 2609.03181 → 2609.29768 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.03181|Jina-OCR-v1: Efficient Document Parsing with Speculative Decoding and Dense Verifiable Rewards]]
- 目标：[[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]
- 理由：两文都采用“单个共享块被递归/重复应用”的权重复用机制：Jina-OCR-v1 的 FastMTP 草稿块递归应用 K=3 步，LexLattice 之外的 2609.29768 则比较 9 块各用两次等循环布局。但两者应用领域（OCR 投机解码 vs 流匹配 TTS 速度网络）与目的（无损加速 vs 参数效率）差异很大，且双方均未互相引用或对比，机制相似性偏宽泛，不足以给出高置信关系。

## 2609.03358 → 2609.30277 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：两文都以不动点迭代作为核心计算结构：TWT 用 Newton–Krylov 求解轨迹级不动点并做隐式微分，SheafDEQ 用 Picard 迭代求唯一均衡并分析收敛性。但前者面向物理仿真与轨迹代理，后者面向图表示学习与 sheaf 传播，且无互相引用，机制相似性偏宽泛。

## 2609.03807 → 2610.21594 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2609.03807|Free Pause Tokens]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两篇论文都针对循环/多遍前向带来的额外计算开销这一瓶颈：free pause 要消除 SPS 预测流的第二遍前向成本，LoopAhead 要缓解循环 Transformer 每 token 需完成全部循环并反复访问权重的解码延迟。但二者所处任务（预训练损失改进 vs 推测解码加速）与具体机制不同，证据只是各自陈述自身瓶颈，未互相引用或对比，属于弱相关，故置信度低于 0.82。

## 2609.06746 → 2609.29768 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.06746|Reason Through the Latent! Making Latent Visual Reasoning Necessary]]
- 目标：[[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]
- 理由：两文都采用共享参数块的循环/复用计算，但具体机制差异较大：CVRR 是在冻结 VLM 上以 LoRA 适配的持久视觉循环，另一文是流匹配 TTS 中固定 18 次块调用的权重复用布局比较。共享的只是“循环 Transformer/权重复用”这一宽泛框架，缺乏可辨识的具体共享机制，故置信度低于 0.82。

## 2609.11801 → 2610.20951 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.11801|Thinking with Looped Flows]]
- 目标：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 理由：两篇论文都利用循环 Transformer 的额外循环步来增加推理期计算，并都涉及按需分配计算深度（ACT 停机 vs 一致性停止器），但应用领域与具体机制差异较大，且无互相引用证据，只能给出低置信度的机制相似关系。

## 2609.11801 → universal-speech-transformer · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.11801|Thinking with Looped Flows]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都使用自适应计算时间（ACT）作为逐位置/逐时间步的停机机制，但应用领域与具体实现差异很大（推理基准 vs 语音识别），且没有互相引用或对比证据，因此只能给出较低置信度的机制相似关系。

## 2609.13640 → 2610.22796 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都采用权重绑定的共享 Transformer 块在深度上循环应用，但 FlowTSFM 的循环是 ODE 式残差分位数传输，CAUSAL LATENT WORKSPACES 的循环是固定四轮锚定细化并加入因果潜工作区；共享机制仅为“权重绑定循环块”这一较宽泛层面，且两文均未引用对方，证据不足以给出高置信关系。

## 2609.13899 → 2609.30277 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.13899|URCHIN: A Horizontal Spiking Language Model for Data-Constrained Pretraining]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：两文都使用并行前缀扫描/不动点迭代求解循环状态，但URCHIN的循环是token内LIF脉冲不动点，SheafDEQ是图上的sheaf均衡不动点，机制共享点较宽泛（都是隐式/扫描式循环求解），不足以构成高置信度的具体机制共享。

## 2609.15498 → 2610.14456 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究循环/权重共享 Transformer 与堆叠深度的关系，但问题焦点不同：前者刻画循环与堆叠在表示与动力学上的差异（ECG 分类），后者刻画固定深度训练后冻结块向更深测试深度外推的窗口（图连通性）。同属循环 Transformer 深度行为主题，但研究问题并不高度一致，故置信度低于 0.82。

## 2609.16485 → 2609.30277 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：两文都关注 DEQ/隐式网络的平衡求解与收敛性，但问题侧重不同：2609.16485 关注带证书的平衡分支选择与比特复杂度，2609.30277 关注在保留唯一均衡的同时学习状态依赖的边变换。仅共享“DEQ 平衡良定与求解”这一宽泛主题，未达到高度一致的研究问题，故置信度低于 0.82。

## 2609.16665 → 2610.22075 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2609.16665|Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都研究循环/重复执行层块带来的测试时深度扩展问题，且都观察到额外循环并不总是带来收益：前者发现整步循环更新可能因位移过大而损害参考答案效用，后者发现固定循环次数的模型在训练深度之外性能下降、采样循环模型性能饱和而未实现测试时扩展。但两篇论文的模型对象（纯文本循环 Transformer vs 视觉语言模型）和具体机制（步长缩放 vs 剪枝后循环）差异较大，且双方卡片均未引用对方，证据只能支持较弱的共同瓶颈关系。

## 2609.17184 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.17184|LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer（共享块反复应用）这一架构，但研究问题不同：LoopSpec 关注推理加速（内存带宽导致的解码延迟），而因果潜工作区关注在共享深度细化中引入前缀摘要通路以改善字节级语言建模。同属循环 Transformer 主题，但并非高度一致的研究问题，因此置信度低于 0.82。

## 2609.19521 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.19521|LSTM-UT and Recurrent-Depth Transformers on Cellular Automata]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都关注循环深度 Transformer 中“跨轮次信息如何被保留与使用”的问题，但具体任务与切入点不同：前者用 Rule 30/延迟回忆区分“可用历史”与“可用记忆”，后者用字节级语言建模引入因果潜工作区。研究问题只是主题相近，未达到高度一致，故置信度低于 0.82。

## 2609.19818 → 2610.14594 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]]
- 目标：[[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 理由：两文都在冻结/共享主干上以循环精炼增加有效计算，并用低秩适配器（LoRA / 低秩阶段适配器）与按样本早退/停止机制控制计算量。但应用领域（音频深度伪造检测 vs 脉冲语音命令识别）与具体机制（LoopBridge/ExitBridge/UpdateGate vs CTU/固定记忆/置信度早退）差异较大，属于宽泛的循环+低秩+早退相似，未达到有辨识度共享机制的门槛，故置信度低于0.82。

## 2609.19934 → 2610.20951 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.19934|Beyond Depth Truncation: Controlled Evaluation of Depth Utilization in Recursive Language Models]]
- 目标：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 理由：两文都涉及循环 Transformer 的深度/计算分配与评估，但 DCP 审计深度截断指标，LEV 研究按需深度决策与停止器，研究问题不一致，仅弱相关。

## 2609.19934 → universal-speech-transformer · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.19934|Beyond Depth Truncation: Controlled Evaluation of Depth Utilization in Recursive Language Models]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都涉及深度递归/动态深度模型的质量-深度评估，但研究问题并不高度一致：DCP 追问深度截断评估指标本身测量了什么，Universal Speech Transformer 则用动态深度提升 ASR 性能。仅属同一主题下的弱相关，证据不足以达到 0.82。

## 2609.20623 → 2610.06949 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]
- 目标：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 理由：两篇论文都在冻结骨干的输出/接口处插入轻量循环精修模块，以迭代更新潜表示；但应用领域（3DGS 高斯 vs 音频语言模型）和具体机制（逐高斯 MLP 加性更新 vs 问题引导交叉注意力 RLB）差异很大，仅共享“轻量循环精修”这一较宽泛的机制，不足以构成高置信度的同机制关系。

## 2609.21605 → 2610.19768 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 目标：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 理由：两文都关注循环/递归 Transformer 中额外计算（更多循环/思考步）与物理深度的权衡，但具体研究问题不同：前者是语言建模中思考 token 与物理深度的效率对比，后者是 Mealy 机上计算、保持、复用三种性质的机制分离，且两文未互相引用，证据不足以构成高度一致的研究问题。

## 2609.21605 → 2610.21594 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两篇论文都关注循环 Transformer 的推理效率与循环深度利用，但 2609.21605 研究额外计算应花在时间步还是物理深度上，2610.21594 研究如何加速循环模型的解码吞吐，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2609.21870 → 2610.14982 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇论文都研究循环推理器在训练分布之外（更深/更大图或更多发育步）的失败模式：NCA 论文讨论隐藏通道在少样本下的可迁移性与 BPTT 瓶颈，premature flood 论文讨论循环算法推理器在深且稠密图上的隐藏状态漂移失败。二者共享“循环隐藏状态在分布外执行时退化”的瓶颈，但没有直接引用或对比证据，置信度低于 0.82。

## 2609.21870 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `shares_bottleneck` · 0.55

- 来源：[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都涉及循环/迭代计算与参数效率，但机制与任务差异很大：NCA 论文研究隐藏通道动力学与隐藏状态迁移，Edge-RecViT 研究 token 自适应递归深度与中间层权重共享。二者共享的瓶颈是“循环计算在训练/推理中的计算开销与表征坍塌/退化”，但证据是各自独立陈述，没有直接对比或引用，因此置信度低于 0.82。

## 2609.24042 → 2006.08591 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 目标：[[Papers/2006.08591|Monotone operator equilibrium networks]]
- 理由：两者都处理 DEQ 前向定点求解的效率/稳定性问题，但 monDEQ 用单调算子分裂保证唯一解与线性收敛，Q-DEQ 则把 Anderson 求解器的方向系数搜索改写为局部 QUBO 离散优化并叠加 W8A8 量化，目标偏向边缘部署压缩而非收敛性保证；问题层面仅部分重叠，证据不足以给出高置信关系。

## 2609.24042 → 2610.39701 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 目标：[[Papers/2610.39701|DEQ-Stereo: Deep Euilibrium Video Stereo Matching via Adaptive Convergence]]
- 理由：两文都针对 DEQ 前向定点求解的计算/收敛问题，但 Q-DEQ 关注求解器方向系数的离散化与低位部署，DEQ-Stereo 关注立体匹配中固定迭代的精度—时延权衡与收敛稳定性，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2609.25778 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.25778|Statistical Gains from Looped Estimation under Parameter Budgets]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都关注循环/共享块 Transformer 在固定参数预算下能否带来收益，但一篇是统计风险理论分离，另一篇是字节级语言建模的架构实证，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2609.27032 → 2609.29768 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]
- 目标：[[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]
- 理由：两文都使用共享局部更新规则在固定步数内迭代整合信息（LexLattice 的二维 NCA 8 步共享局部更新；TTS 文的循环块复用），但一个是细胞自动机邻域更新、一个是 Transformer 块权重复用，机制相似性偏宽泛，且双方未互相引用或对比，不足以给出高置信关系。

## 2609.27373 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.27373|Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环/共享块 Transformer 在深度细化中的信息组织问题，但具体问题不同：WISE 关注后期循环是否仍需全局注意力路由并据此加速，因果潜工作区关注轮次之间缺少因果前缀摘要通路。二者同属循环深度细化主题，但研究问题并不高度一致，因此置信度低于 0.82。

## 2609.28809 → 2610.18547 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2609.28809|Stream Recursion Model (SRM)]]
- 目标：[[Papers/2610.18547|Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners]]
- 理由：两文都涉及递归推理器在固定更新映射下可能收敛到错误吸引子/流未被充分利用的问题，但 SRM 面向语言建模与可解释性，ICS 面向冻结 TRM 的测试时搜索，问题设定与机制不同，证据不足以构成更强关系。

## 2609.29755 → 2610.22796 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.29755|On Growth and Form, and Function: Reusable Regulatory Handles Control Phenotypic Variation]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都使用低秩/共享参数化的循环式重复计算，但机制细节差异大：前者是 LoRA 低秩适配器调制 NCA 共享更新规则，后者是共享块 Transformer 的循环深度加因果潜工作区。仅共享“低秩/共享参数”这一宽泛思路，缺乏可辨识的具体机制对应，故置信度低于 0.82。

## 2609.29812 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.29812|FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究循环 Transformer 的共享深度细化，但 FlashLoop 解决推理 FLOPs/KV 缓存随循环增长的问题，目标论文研究在循环中加入因果潜工作区以改善字节级语言建模，问题并不高度一致。

## 2609.30277 → 2610.19552 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两篇论文都使用权重共享的循环/不动点迭代作为核心计算机制，但具体机制差异很大：SheafDEQ 是图上的正次齐次深度均衡不动点迭代，TTF 是线性注意力层重复应用以隐式求解 DMD。仅“循环/迭代”这一宽泛相似不足以构成高置信度的同机制关系，故置信度较低。

## 2609.30820 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.30820|Quantizing Looped Transformers: Feedback Exposure and Calibration Blindness]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环语言模型（looped language models）的部署/训练效率问题，但具体问题不同：前者关注训练后量化在循环模型上的失效机制与校准，后者关注不动点假设下削减训练、解码、预填充与 RL 的循环成本。同属循环模型效率这一主题，但研究问题并不高度一致，因此置信度低于 0.82。

## 2609.31360 → 2610.06949 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.31360|Programs-of-Layers in LLMs through the Lens of Cortical Areas]]
- 目标：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 理由：两文都涉及按输入自适应决定计算深度/层路由，但具体机制不同：前者是冻结 LLM 的层块跳过/重复程序搜索与路由器，后者是音频连接器中的循环潜变量块加停机单元。共享的只是“自适应深度/循环”这一宽泛思想，缺乏有辨识度的同一具体机制，故置信度低于 0.82。

## 2609.33144 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.33144|Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇都研究循环 Transformer 中共享块跨轮复用的机制，但一篇关注长度泛化与任务级循环算法，另一篇关注字节级语言建模中引入因果前缀摘要通路，研究问题并不高度一致，仅属同一主题下的弱相关，故置信度低于 0.82。

## 2609.33144 → universal-speech-transformer · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.33144|Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都研究循环 Transformer 的循环深度与计算行为，但核心问题不同：2609.33144 研究长度泛化的机制与极限，universal-speech-transformer 研究语音识别中的动态深度与计算效率。仅同属循环 Transformer 主题，不足以给出高置信度。

## 2609.33306 → 2003.12039 · `transfers_idea_from` · 0.55

- 来源：[[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]]
- 目标：[[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 理由：LoopTrack 采用跨循环共享参数的循环 Transformer 块做迭代特征交互，与 RAFT 的权重共享循环更新算子在“用共享参数单元反复迭代精化”这一机制上相似；但 LoopTrack 卡片未引用 RAFT，且任务与具体机制（跟踪 vs 光流、Transformer 块 vs 卷积 GRU）差异大，证据不足以支撑高置信关系。

## 2609.33540 → 2610.23036 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.33540|Reasoning on the Simplex: Geometric Fixed-Point Models]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两文都研究循环/权重共享推理器的设计，但 GFPR 关注固定点存在性与状态空间（单纯形积），另一文关注循环语言模型的拓扑、输入注入与状态初始化归因，研究问题并不高度一致，仅同属循环推理主题，故置信度低于 0.82。

## 2609.33540 → implicitly-defined-neural-networks-for-sequence-labeling · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.33540|Reasoning on the Simplex: Geometric Fixed-Point Models]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两篇都把序列状态定义为隐式方程/固定点并用迭代求解，但 GFPR 的状态是单纯形积上的类别信念、用阻尼 Picard 迭代并借 Brouwer 定理保证固定点存在，INN 的状态是自由潜变量、用 Newton-Krylov/BiCG-STAB 求解耦合方程组，具体机制差异较大，仅共享隐式固定点求解这一宽泛框架，故置信度低于 0.82。

## 2609.34218 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 中共享块在深度上重复应用时的适配/信息传递问题，但具体问题不同：前者关注共享 LoRA 更新的后期循环偏置，后者关注轮次之间缺少因果前缀摘要通路。仅属同一主题下的不同子问题，证据不足以达到高置信度。

## 2609.34488 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都关注循环/递归架构中固定深度训练导致浅深度不可用、需要按输入动态分配计算深度的问题，但应用领域（深度强化学习 vs 视觉 Transformer 分类）和具体机制差异较大，属于同一类问题而非高度一致的研究问题，因此置信度低于 0.82。

## 2609.35274 → 2610.19552 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两篇论文都使用权重共享的循环/递归结构，并让推理时迭代次数增加以改善输出；但一篇是循环消息传递 GNN 的多吸引子动力学，另一篇是循环线性注意力模拟 DMD 的测试时预测，具体机制差异较大，仅共享“循环深度”这一宽泛特征，不足以构成高置信度的同机制关系。

## 2609.35748 → 2610.09013 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2609.35748|Improving Test-Time Scaling with Adaptive Looped Transformers]]
- 目标：[[Papers/2610.09013|Enabling Dynamic Computation in Looped LMs]]
- 理由：两篇论文都围绕循环 Transformer 的早退/迭代深度决策展开，且都指出 Ouro 式早退在实践中难以兑现（训练-推理不匹配、KV 缓存绑定深度导致无法真正节省计算）。但双方证据各自批评 Ouro，并未直接互相引用或对比，属于共享同一瓶颈问题的弱相关，不足以判定为直接继承或同一问题。

## 2609.35751 → 2610.22796 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.35751|How to Loop MoE: Flatten the Experts, Untie the Attention]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都使用循环 Transformer 共享块以增加有效深度；但一篇是稀疏 MoE 的专家布局与注意力解绑，另一篇是因果潜工作区，具体机制不同，仅共享“循环 Transformer”这一宽泛特征。

## 2609.36653 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.36653|Scheduling Recursive Reasoning in Looped Transformers]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两篇论文都涉及对循环/隐式状态序列进行迭代求解以改善序列级预测，但 TAPS 关注循环 Transformer 推理时的步长调度与测试时计算，INN 关注用隐式方程组替代因果 RNN 以获得双向耦合；研究问题并不高度一致，仅属弱相关，故置信度低于 0.82。

## 2609.37432 → 2609.36108 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.37432|Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning]]
- 目标：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 理由：两文都采用共享Transformer块循环展开并配合自适应停机/早退，但应用域（RL策略 vs 表格ICL）与具体机制（KL稳定停机 vs 学习式退出门）不同，共享机制较宽泛，不足以高置信。

## 2609.37432 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.37432|Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇都采用“共享 transformer 块反复迭代 + 按输入/状态自适应决定迭代深度”的循环计算机制，但一篇用于 RL 策略、一篇用于 ViT 视觉识别，且各自的自适应判据（输出分布 KL 稳定 vs. EARR 预测深度）不同，属于机制层面的弱相似，证据不足以给出高置信度。

## 2609.37905 → 2610.19975 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]
- 目标：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 理由：两篇都使用递归/循环复用共享参数块以在固定参数预算下增加有效计算（RECAP 的递归交互骨干、LatentLoop 的循环 MoE），但一篇用于 CTR 估计器缩放、一篇用于语言模型 MoE 循环，具体机制差异大，属弱相似。

## 2609.39277 → universal-speech-transformer · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.39277|A Tilted Bowl Is Not a Slippery Slope: Compressing Looped Models]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇都涉及循环/递归模型中的自适应停机（halting）与计算深度分配，但研究问题并不高度一致：前者研究量化后循环模型的崩溃机制与恢复，后者研究语音识别中逐时间步动态深度。仅共享 halting 机制，不足以构成高置信关系。

## 2609.39277 → 2610.23302 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.39277|A Tilted Bowl Is Not a Slippery Slope: Compressing Looped Models]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：两者都使用权重共享的递归精化与学习式停机（halting head），但应用领域与具体机制不同：前者是量化循环推理模型的停机+收尾，后者是空间上下文预测的两状态递归精化。共享的递归+停机机制较宽泛。

## 2609.39277 → 2610.23353 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.39277|A Tilted Bowl Is Not a Slippery Slope: Compressing Looped Models]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两者都基于权重共享的递归精化与学习式停机（halting head），但应用领域与具体机制不同：前者是量化循环推理模型的停机+收尾，后者是时间序列分类的单状态递归精化。共享的递归+停机机制较宽泛。

## 2609.39456 → implicitly-defined-neural-networks-for-sequence-labeling · `extends` · 0.55

- 来源：[[Papers/2609.39456|Mutual Equilibrium: Multimodal Representation Learning through Reciprocal Feedback]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：MEQ 与 INN 都采用不动点/隐式方程定义表示并用迭代求解，但 MEQ 卡片未明确引用 INN，仅共享隐式定义与不动点求解的思想谱系；证据不足以确认后作对前作的明确沿用，故置信度低于 0.82。

## 2609.39967 → 2310.10845 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 目标：[[Papers/2310.10845|CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference]]
- 理由：两篇都研究共享块循环 Transformer 的递归计算与优化，但 CoTFormer 关注 token 级 CoT 模拟与自适应计算分配，后者关注递归推理器的梯度视野、批量与稳定化配方，问题不完全一致。

## 2609.39967 → universal-speech-transformer · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都使用 Adaptive Computation Time 作为逐位置/逐时间步动态深度机制，但应用域（算法推理 vs 语音识别）和循环结构差异很大，且双方未互相引用，只能算共享一个具体机制而非同一问题。

## 2609.40316 → openreview-modr · `addresses_same_problem` · 0.55

- 来源：[[Papers/2609.40316|Scaling Laws for Looped Mixture of Experts]]
- 目标：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 理由：两者都涉及循环 Transformer 与 MoE/稀疏路由的结合，但 2609.40316 关注循环与稀疏度的联合缩放律，MoDr 关注在深度循环模型中用 LoRA 多分支路由提升推理适应性；问题层面仅共享“循环+稀疏”这一宽泛主题，不构成高度一致的研究问题，置信度低于 0.82。

## 2610.00541 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.00541|Random Recursive Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环/递归 Transformer 中共享块在连续轮次之间如何传递信息的问题，但 RRM 关注随机层复用与推理期深度扩展，工作区论文关注在固定轮次内引入因果前缀摘要通路，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2610.00673 → universal-speech-transformer · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都采用共享块重复应用（循环/Universal Transformer 构造）作为核心机制，但 2610.00673 面向语言模型且以退出门控与训练配方为主，universal-speech-transformer 面向语音识别并做逐时间步动态深度；共享机制较宽泛，且 2610.00673 仅将 Universal Transformer 作为起源引用，未直接沿用语音版的具体机制，故置信度低于 0.82。

## 2610.01153 → 2610.14982 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇论文都涉及循环/迭代推理器在深度增加时隐藏状态漂移导致性能退化的问题：LOOM 指出深层循环中表示漂移与方差增长，2610.14982 指出循环推理器隐藏状态漂移触发 premature flood。但两者任务、模型与机制差异很大（MoE 语言模型 vs 图算法推理 GRU），且没有相互引用或直接对比证据，只能算弱相关，置信度低于 0.82。

## 2610.02185 → 2610.23036 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.02185|Decoding Looped Transformers Better for (Almost) Free]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇都研究循环语言模型的推理时/架构设计如何影响性能：LoopCD 利用早期迭代状态做对比解码并减少循环次数；2610.23036 拆解循环位置、输入注入与循环状态设计。二者共享“循环模型各迭代状态如何被利用”的问题背景，但具体研究问题不同（解码引导 vs 架构归因），且无相互引用证据，置信度低于 0.82。

## 2610.02383 → 2610.14456 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.02383|The Surprising Effectiveness of Shared Memory in Looped Transformers]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇都研究循环 Transformer 在训练深度之外继续展开/递归时的行为，但一篇关注记忆共享与语言建模质量，另一篇关注图连通性上的深度外推理论窗口，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2610.02383 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.02383|The Surprising Effectiveness of Shared Memory in Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究循环 Transformer 中跨递归轮次的信息传递/状态设计问题，但具体问题不同：LPT 关注每次递归独立 KV 缓存导致上下文内存线性增长，并研究训练期共享记忆；因果潜工作区关注连续轮次间缺少专门状态供位置交换因果前缀摘要。二者同属循环 Transformer 的轮间信息通路主题，但研究问题并不高度一致，故置信度低于 0.82。

## 2610.04198 → 2610.21323 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.04198|ALoDLM: Adaptively Looped Diffusion Language Models]]
- 目标：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 理由：两篇都采用共享循环核心加自适应停止来按难度分配计算，但 ALoDLM 在扩散语言模型中对逐 token 隐状态做循环精炼并用 ExitGate 停机，AdaLoop 在冻结视觉编码器上做问题条件化 AdaLN 循环并用答案稳定性停止，具体机制不同。

## 2610.04198 → universal-speech-transformer · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.04198|ALoDLM: Adaptively Looped Diffusion Language Models]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇都使用逐位置自适应停机/退出机制（ACT 式累积停机概率），但 ALoDLM 明确说明 ACT/UT 的精确求和方式在其设定下不可行，改用条件 NELBO 与 ExitGate，机制并非同一具体实现；且领域不同（DLM 文本 vs 语音 ASR）。证据仅表明共享宽泛的“自适应停机”思想，不足以给出高置信度。

## 2610.05265 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.05265|Loopy: Low-Bit Quantization Framework for Looped Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两者都研究循环 Transformer 的共享块复用，但 LOOPY 关注共享核心的后训练量化与深度感知配置选择，目标论文关注在共享深度细化中引入因果潜工作区以改善字节级语言建模。研究问题并不高度一致，仅同属循环 Transformer 主题，证据不足以给出高置信关系。

## 2610.06949 → 2610.21323 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 目标：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 理由：两篇论文都叫 AdaLoop，都研究“让模型按问题难度自适应地循环复用一段共享模块”，但一篇作用于音频语言模型的编码器-语言模型连接器，另一篇作用于视觉语言模型的视觉编码器；研究问题（按输入难度分配迭代计算）高度一致，但模态与插入位置不同，且两卡片均未引用对方，无法确认是同一工作线，故置信度低于 0.82。

## 2610.07730 → 2610.22796 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.07730|SanSi: A Looped Typed Decision Model for System 1.5 Thinking]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都采用循环 Transformer（共享层反复应用）这一具体机制，但 SanSi 是在预训练循环骨干上做逐圈读出与决策，CAUSAL LATENT WORKSPACES 是在共享块之间加入因果潜工作区通路，机制共享层面较宽泛，且双方卡片未互相引用或对比，因此置信度低于 0.82。

## 2610.07940 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.07940|Hybrid Latent Attention for Looped Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究循环/共享块 Transformer 的深度复用，但具体问题不同：HLA 解决循环模型 KV 缓存随循环数增长的问题，因果潜工作区解决连续轮次间缺少因果前缀摘要通路的问题。仅共享“循环 Transformer”这一宽泛主题，不构成高度一致的研究问题，故置信度低于 0.82。

## 2610.08518 → 2610.14982 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2610.08518|2D Spatial Reasoning with Adaptive Neural Cellular Automata]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两文都涉及循环/迭代式推理器在训练分布之外（更深/更大图或更长展开）的可靠性问题：aNCA 用样本池与随机展开步数维持长 rollout 的时间稳定性，而 premature flood 论文则揭示循环推理器在深图上过早宣布可达。但两文任务（2D 网格空间推理 vs 图 BFS 算法推理）、机制（可变形卷积 NCA vs GRU 消息传递）与失败模式均不同，且双方卡片未互相引用或对比，只能算弱相关，不足以给出高置信关系。

## 2610.08830 → 2610.00368 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 目标：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 理由：两篇论文都使用权重共享的循环块与逐 token/逐候选的自适应计算分配（路由或停机），但一篇是多模态大模型的 MoR 路由，另一篇是 JEPA 规划器的转移级停机，机制相似但无直接引用证据，置信度低。

## 2610.08830 → 2610.23353 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两文都采用权重共享的递归精化（共享模块反复应用、按 token 自适应深度/停止），但一篇面向多模态大模型、一篇面向时间序列分类，机制相似但应用域与具体实现差异大，且双方未互相引用，证据不足以给出高置信度。

## 2610.08830 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都把参数共享的递归/循环 Transformer 与 token 级自适应深度分配结合：MoR-MLLM 用专家选择路由决定每个 token 的递归步数，Edge-RecViT 用 EARR 为每个 token 预测递归深度。机制高度相似，但一篇面向多模态 LLM、一篇面向视觉 Transformer，且双方卡片未互相引用或对比，置信度低于 0.82。

## 2610.09013 → universal-speech-transformer · `transfers_idea_from` · 0.55

- 来源：[[Papers/2610.09013|Enabling Dynamic Computation in Looped LMs]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：2610.09013 在相关工作里明确把 Universal Transformer 视为循环 Transformer 的思想源头，但并未沿用其具体机制（ACT 停机、深度嵌入等），只是承认思想谱系；universal-speech-transformer 卡片也未提及 2610.09013。证据仅为单向谱系陈述，不足以构成强 transfers_idea_from，故置信度低于 0.82。

## 2610.09876 → 2610.15106 · `transfers_idea_from` · 0.55

- 来源：[[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：两篇论文都明确以 TRM 式递归推理器（共享权重深度、答案状态 y 与潜状态 z 交替精炼、深度监督）为核心机制，但方向相反：PaTh 把 TRM 迁移到像素扩散，RELAGRAM 把 TRM 迁移到图组合优化。二者共享同一来源机制，但卡片中没有证据表明一方引用或沿用另一方，因此只能给出较弱的机制共享判断，不足以构成 transfers_idea_from 的高置信度。

## 2610.10381 → 2610.40325 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.10381|ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals]]
- 目标：[[Papers/2610.40325|How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference]]
- 理由：两文都研究循环 Transformer 的循环深度问题，但前者聚焦 KV cache 随循环深度增长的内存瓶颈，后者聚焦循环设计在参数/算力/推理约束下的收益与饱和，研究问题并不高度一致，仅属同一主题。

## 2610.10623 → 2610.11472 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.10623|Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两篇都基于权重共享的循环 Transformer（LoopLM/Looped Transformer）并利用中间循环与终端循环的差异，但 LoopOPD 把终端循环当教师做蒸馏，LLoCoT 把循环用于并行精炼潜在工作区，具体机制不同，仅共享宽泛的循环架构，不足以构成高置信度的同机制关系。

## 2610.10996 → 2610.23302 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：两文都涉及循环/递归潜状态精化，但 ImR 的核心机制是不变测度下的预测头期望，Spatial-TRM 的核心是 TRM 式两状态递归精化加凸区域解码；共享的只是宽泛的“循环潜推理”，缺乏有辨识度的同一具体机制，故置信度低。

## 2610.11472 → 2610.14456 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇都研究循环 Transformer 在测试时增加循环深度/迭代的行为，但 LLoCoT 关注用循环精炼潜在工作区替代自回归潜在思维以加速代码推理，而 2610.14456 关注训练深度 K 后冻结块向更深深度外推的理论窗口与图连通性任务；研究问题只是同属循环深度主题，并非高度一致的具体问题，故置信度低于 0.82。

## 2610.11570 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇都研究循环 Transformer 中跨循环状态如何传递/组合的问题，但具体问题不同：InfiLoop 针对 carry-last 导致 latent overthinking，主张用注意力残差聚合历史候选；CAUSAL LATENT WORKSPACES 针对轮次间缺少因果前缀摘要通路，主张加入门控前缀写入与内容寻址读取。二者同属循环状态设计主题，但研究问题并不高度一致，证据不足以给出高置信度。

## 2610.11570 → 2610.23302 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：InfiLoop 与 Spatial-TRM 都基于 TRM 式循环潜推理器，但 InfiLoop 的核心是用带时间衰减的注意力残差替代 carry-last，Spatial-TRM 沿用 TRM 的两状态递归精化并加凸区域解码；共享的只是 TRM 循环框架，具体机制不同，置信度低。

## 2610.12582 → 2610.19975 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.12582|One Model to Loop Them All: Elastic Latent Recurrence for Language Models]]
- 目标：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 理由：两文都研究循环/重复共享层模型在匹配预算下的效率与收益，但具体问题不同：ELR 关注消除单循环税并让同一检查点随循环数提升准确率，LatentLoop 关注在 SMELT 循环 MoE 内重新分配两次访问的算力。仅属同一主题，未达到高度一致的研究问题，故置信度低于 0.82。

## 2610.12582 → 2610.14998 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.12582|One Model to Loop Them All: Elastic Latent Recurrence for Language Models]]
- 目标：[[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 理由：两文都采用循环共享 Transformer 块并在每次循环前重新注入输入，但 ELR 的输入注入与自适应 delta、混合深度、循环条件化绑定，Tab-Loop 的输入再注入是无参数地把缓存编码输入加回状态。共享机制较具体但两文未互相引用或对比，且应用域不同，置信度低于 0.82。

## 2610.13041 → 2610.17877 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.13041|RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models]]
- 目标：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 理由：两篇论文都围绕“循环深度/共享块重复执行”这一机制展开，但 RAMP 研究的是循环深度语言模型 prefill 的精度调度，LoopREG 研究的是扩散 Transformer 中表示监督位置与循环外推，具体机制（FP8/BF16 精度调度 vs 表示监督共置）并不相同，仅共享宽泛的循环结构，证据不足以给出高置信度。

## 2610.13106 → 2610.14252 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]]
- 目标：[[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 理由：两篇都涉及循环深度模型在不同推理深度上的训练与性能保持，但 Eco-RNA 关注 RNA 基础模型的可调推理深度与跨深度训练目标，固定优先训练关注语言模型训练算力节省与深度特化，问题一致性不足。

## 2610.13660 → 2610.18547 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.13660|Pretraining and Test-Time Training Budgets Matter for ARC: A Controlled Study of VARC and TRM]]
- 目标：[[Papers/2610.18547|Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners]]
- 理由：两文都关注 TRM 在 ARC 类推理任务上的失败与测试时算力分配，但研究问题并不高度一致：前者是受控预算网格下 VARC 与 TRM 的协议比较，后者是在冻结递归器上通过输入条件搜索跳出错误吸引子。仅共享 TRM 与测试时计算主题，不足以构成同一研究问题。

## 2610.14252 → 2610.30066 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 目标：[[Papers/2610.30066|Looped Uniform Diffusion Language Models]]
- 理由：两文都研究循环Transformer训练时如何采样循环深度以降低训练算力，但前者关注固定优先+末段均匀收尾的训练调度，后者关注均匀扩散语言模型中循环次数分布与推理自适应循环，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2610.14252 → 2610.14998 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 目标：[[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 理由：两篇论文都采用循环/共享块 Transformer 架构，但具体机制不同：前者研究固定优先训练调度（训练时深度调度），后者研究表格 ICL 中的权重共享与输入再注入。共享的“循环 Transformer”概念过于宽泛，不足以构成有辨识度的具体机制共享，因此置信度低于 0.82。

## 2610.14456 → 1909.11942 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 目标：[[Papers/1909.11942|ALBERT: A Lite BERT for Self-supervised Learning of Language Representations]]
- 理由：两文都关注参数共享/循环深度模型，但研究问题不同：ALBERT 关注预训练语言表示的参数效率，2610.14456 关注训练后循环块在更深测试深度上的外推理论。仅共享“跨层参数共享”这一宽泛主题，不构成高度一致的研究问题，故置信度低。

## 2610.14456 → 2508.16745 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 目标：[[Papers/2508.16745|Beyond Memorization: Extending Reasoning Depth with Recurrence, Memory and Test-Time Compute Scaling]]
- 理由：两文都关注循环 Transformer 在训练深度之外继续展开时的行为，但前者是图连通性上的理论外推窗口，后者是 1dCA 上的有效推理深度与监督策略，问题仅部分重叠。

## 2610.14456 → 2610.14982 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇论文都研究循环/迭代推理器在训练深度之外运行时的失败模式：前者给出理论上的有限外推窗口，后者实证发现 premature flood 失败。但前者是图连通性上的理论分析，后者是 BFS 上的实证审计，研究问题相关但不完全一致，因此置信度低于 0.82。

## 2610.16368 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.16368|LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究循环/共享块 Transformer 的推理效率与表示问题，但 LoopQuant 聚焦低比特训练后量化，CAUSAL LATENT WORKSPACES 聚焦在循环深度中引入因果前缀摘要通路以改善字节级语言建模，研究问题并不高度一致，仅同属循环 Transformer 主题，故置信度低于 0.82。

## 2610.16368 → 2610.23036 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.16368|LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇都研究循环语言模型（LoopLM）的部署与设计，但一篇是循环感知的训练后量化，另一篇是循环架构拓扑/输入注入/状态设计的受控归因，研究问题不同，仅共享 LoopLM 对象。

## 2610.17877 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环/共享块模型在训练深度之外增加循环次数是否有用、以及什么条件使额外循环计算有效。但一篇是扩散 Transformer 图像生成，另一篇是循环语言模型的不动点与成本削减，研究问题只在“循环深度外推是否有用”这一层面一致，具体问题与设定差异较大，证据不足以给出高置信度。

## 2610.17877 → 2610.22075 · `shares_bottleneck` · 0.55

- 来源：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都研究循环/共享深度在训练视界之外的可用性：LoopREG 发现朴素循环超出训练深度会退化，需靠表示监督位置来维持外推收益；RR-VLM 发现固定循环次数模型只在训练深度有效、采样循环模型在训练深度后饱和，未实现测试时扩展。二者共享“循环深度外推/测试时深度稳定性”这一瓶颈，但任务域（扩散生成 vs 视觉语言模型）与机制不同，且双方卡片未互相引用，证据为各自局限陈述的间接对应，故置信度低于 0.82。

## 2610.18127 → 2610.31943 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.18127|Monitoring latent reasoning in looped language models]]
- 目标：[[Papers/2610.31943|Agreement rather than normalisation keeps depth reusable in looped language models]]
- 理由：两文都研究循环语言模型在训练循环预算之外的迭代行为，但前者是机制可解释性审计（收敛、承诺、注意力头角色、噪声稳健性），后者聚焦循环边界归一化与训练-推理拓扑一致性，问题不完全一致，仅弱相关。

## 2610.18127 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.18127|Monitoring latent reasoning in looped language models]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两文都关注序列模型中的迭代/隐式状态计算，但前者分析循环语言模型的迭代动态与鲁棒性，后者提出用隐式方程组替代因果 RNN 以建模双向依赖，研究问题并不高度一致，仅属弱相关。

## 2610.18649 → 2611.28971 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 目标：[[Papers/2611.28971|When Wrong Answers Remain Unsettled: Failure Dynamics in Recurrent Reasoners]]
- 理由：两文都研究递归推理模型在 Sudoku-Extreme 上的失败/计算终止问题，但前者关注如何用截断递归与自适应停机提升准确率，后者关注 HRM 错误终态是否“未结算”，研究问题并不高度一致，证据不足以给出高置信关系。

## 2610.19220 → towards-looped-models-done-right-part-ii · `shares_bottleneck` · 0.55

- 来源：[[Papers/2610.19220|Riding the Fixed-Point Curve: Image Classification in the Continuous Thought Machine]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都研究循环/迭代模型的固定点行为，但对象与目标不同：前者分析冻结 CTM 的移动固定点曲线，后者利用固定点削减循环语言模型的训练与推理成本。共享“固定点是否形成/如何塑造”这一瓶颈，但双方卡片未互相引用或对比，证据间接，故置信度低于 0.82。

## 2610.19552 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环深度模型（looped/recurrent-depth transformer）的循环次数与计算成本问题，但一篇聚焦动力系统预测中的上下文学习与DMD等价，另一篇聚焦循环语言模型的不动点与推理/训练成本削减，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2610.19552 → 2612.06822 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 目标：[[Papers/2612.06822|LoopMOF: Looped Diffusion for All-Atom Generation of Metal-Organic Frameworks]]
- 理由：两文都采用权重共享的循环 transformer 块作为核心计算机制，但任务域（动力系统预测 vs MOF 扩散生成）与循环目的差异很大，仅共享宽泛的循环深度机制，不足以构成高置信度的具体机制共享。

## 2610.19768 → universal-speech-transformer · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都涉及循环/共享块 Transformer 的逐位置动态深度与停机，但研究问题不同：前者关注过度思考下计算、保持与复用的区分，后者关注 ASR 中动态编码器/解码器深度。仅共享“逐位置停机”这一宽泛主题，不足以构成高度一致的研究问题，故置信度低于 0.82。

## 2610.19975 → 2610.22075 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都采用“循环复用中间层块”的循环 Transformer 机制，但具体实现差异很大：LatentLoop 是循环 MoE 加非对称序列压缩，RR-VLM 是剪枝后循环加线性适配器注入。共享的“循环中间层”机制辨识度有限，且双方证据未互相引用或对比，因此置信度低于 0.82。

## 2610.19975 → 2610.23353 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两篇论文都采用权重共享的循环/递归精化机制，但具体实现差异较大：LatentLoop 是循环 MoE 的两次访问非对称算力分配，RTSM 是单状态权重共享精化加卷积 tokenizer。共享的只是“权重共享递归精化”这一较宽泛的机制，缺乏有辨识度的具体机制重合，因此置信度低于 0.82。

## 2610.20951 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都采用'共享层递归+按token/问题动态分配深度'的机制，但LEV面向语言决策模型、Edge-RecViT面向视觉token，且停止/排序机制不同，属机制层面的弱相似，证据为各自方法描述。

## 2610.21594 → 2610.02741 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 目标：[[Papers/2610.02741|On the Chain-of-Thought Monitorability of Looped Language Models]]
- 理由：两篇论文都研究循环 Transformer 的推理时行为，但问题不同：LoopAhead 关注解码延迟与吞吐，可监控性论文关注 CoT 可监控性。二者共享“循环深度/早期循环状态”这一对象，但研究问题并不高度一致，因此只给弱关系。

## 2610.21594 → 2610.22796 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的共享深度细化，但 LoopAhead 关注解码吞吐/推测解码，而因果潜工作区关注字节级语言建模的困惑度，研究问题并不高度一致，仅同属循环 Transformer 主题，因此置信度低于 0.82。

## 2610.22075 → 2610.21323 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 目标：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 理由：两篇论文都关注在预训练视觉语言模型上引入循环/迭代计算以提升推理能力，但具体问题不同：AdaLoop 研究冻结视觉编码器的问题条件化循环复用，RR-VLM 研究剪枝语言骨干后的深度循环改造。二者同属循环 VLM 主题，但研究问题并不高度一致，证据仅能支持弱相关。

## 2610.22075 → 2609.40305 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 目标：[[Papers/2609.40305|Looped Diffusion Transformer]]
- 理由：两篇论文都采用“共享块循环 + 深监督/中间监督”的循环精炼机制，但一篇用于文生图扩散 Transformer，另一篇用于 VLM 剪枝后循环，且两篇卡片之间没有直接引用或对比证据，机制相似性偏宽泛，因此置信度低于 0.82。

## 2610.22075 → 2610.23353 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两者都使用权重共享的递归精化模块，但 RR-VLM 是剪枝后循环 VLM 并用线性适配器，RTSM 是单状态权重共享精化用于时间序列分类，具体机制和领域差异较大，共享机制不够有辨识度，置信度低于 0.82。

## 2610.22796 → universal-speech-transformer · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都研究在 Transformer 中复用共享块/循环深度以增加计算而不复制参数，但任务域（字节级语言建模 vs 语音识别）和具体问题（轮次间前缀摘要通路 vs 逐时间步动态深度）差异较大，仅属同一主题下的弱相关，不足以构成高度一致的研究问题。

## 2610.23036 → 1511.04491 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 目标：[[Papers/1511.04491|Deeply-Recursive Convolutional Network for Image Super-Resolution]]
- 理由：两文都采用“共享权重递归/循环 + 输入注入/跳连”的具体机制，但DRCN是图像超分辨率的卷积递归，后者是语言模型的prelude-loop-coda循环，机制相似但领域与实现差异大，且后者未引用DRCN，故仅给中等置信度。

## 2610.23036 → 2106.04537 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 目标：[[Papers/2106.04537|Can You Learn an Algorithm? Generalizing from Easy to Hard Problems with Recurrent Networks]]
- 理由：两文都采用权重共享的循环块反复应用以增加有效深度，但 2610.23036 是语言模型 prelude–loop–coda 三明治结构，2106.04537 是卷积残差循环网络；共享机制停留在“循环共享块”层面，不够具体，置信度低于 0.82。

## 2610.23302 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都使用权重共享的递归精化机制，但 Spatial-TRM 沿用 TRM 的两状态潜在精化，Edge-RecViT 使用 token 级动态深度分配的递归 Transformer。共享的“权重共享递归”概念较宽泛，具体机制不同，且没有直接引用或对比证据，置信度低于 0.82。

## 2610.23302 → universal-speech-transformer · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都采用权重共享的循环精化与自适应停机（ACT 思想），但 Spatial-TRM 的停机头来自 TRM 而非直接沿用 Universal Speech Transformer，且任务与架构差异大；共享机制虽具体（权重共享递归+学习式停机），但缺乏直接引用或对比证据，故置信度低于 0.82。

## 2610.23353 → polymorphic-universal-transformer · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两篇论文都关注共享参数递归/循环 Transformer 中重复应用同一算子导致的表示同质化与深度收益饱和问题，但分别面向时间序列分类与语言建模，研究问题并不高度一致，且双方未互相引用，证据只能算弱相关。

## 2610.23353 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都采用权重共享的递归精化（同一模块反复应用以增加计算深度而不增加参数），但 RTSM 是单状态、固定预算、面向时间序列；Edge-RecViT 是 token 级动态深度、面向视觉。共享机制较宽泛（权重共享递归），且双方均未引用对方，证据不足以给出高置信度。

## 2610.24998 → 2610.26030 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.24998|Block Recursive Transformers for Structured Parameter Sharing]]
- 目标：[[Papers/2610.26030|Truncate or Not? A Scaling Study of Looped Transformers with Truncated Backpropagation]]
- 理由：两文都研究循环Transformer的参数共享与循环次数设计，但前者关注共享粒度/复用拓扑，后者关注前向与反向循环数的缩放律与算力分配，研究问题并不高度一致，证据不足以达到高置信度。

## 2610.28489 → 2612.10513 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.28489|Asymmetric Looped Transformers: Fixed Global Representations for an Iterative Decoder]]
- 目标：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 理由：两文都研究循环 Transformer 的循环计算组织与效率，但 AsymLoop 关注按角色分离上下文构建与状态精炼以提升质量，LoopSeer 关注循环 MoE 的投机解码加速，研究问题并不高度一致，证据不足以给出高置信关系。

## 2610.32246 → 2611.07736 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.32246|Do Halting Heads Really Save Compute in Looped Language Models?]]
- 目标：[[Papers/2611.07736|Extending Reasoning in Typed Decision Models via Looping]]
- 理由：两文都研究循环/权重共享模型中的自适应计算分配，但问题设定不同：前者测量循环语言模型停止头在批处理下的实际算力节省，后者为决策模型设计请求级循环次数控制器；仅属同一主题，未达到高度一致的研究问题，故置信度低于0.82。

## 2610.33517 → 2611.07211 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.33517|One Model, Two Paths: Balancing Single-Pass and Looped Performance in Language Models]]
- 目标：[[Papers/2611.07211|Not All Loops Cost the Same: Phase-Dependent Depth for Serving Looped Transformers]]
- 理由：两文都研究循环 Transformer 中共享权重/循环深度带来的质量与计算权衡，但前者关注训练时保持单次前向质量，后者关注推理服务阶段分配预填充与解码深度，问题并不高度一致，证据不足以达到高置信度。

## 2610.34427 → 2611.19649 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.34427|ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers]]
- 目标：[[Papers/2611.19649|LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers]]
- 理由：两文都针对循环 Transformer（Ouro 类）的推理/训练效率问题，但前者解决 RL 训练中 rollout 与学习器 log-probability 的浮点不一致，后者解决自回归解码延迟的免训练投机解码，问题不同，仅共享循环 Transformer 模型族。

## 2610.42030 → 2611.34923 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2610.42030|There Is No Free Loop: When Does Looping a Trained Model Pay for Its Inference Compute?]]
- 目标：[[Papers/2611.34923|Mixture-of-Loops Transformer]]
- 理由：两文都研究循环Transformer的推理代价与收益，但问题焦点不同：前者检验事后加循环在等参数/等FLOPs下是否划算，后者设计MoLA/loop KV以降低循环解码延迟。仅同属循环模型效率主题，证据不足以达到高置信度。

## 2611.06206 → 2611.19446 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2611.06206|Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining]]
- 目标：[[Papers/2611.19446|Architectures and KV Replay for Depth-Recurrent Language Models]]
- 理由：两文都研究循环/深度循环Transformer，但问题焦点不同：前者关注固定词预算下循环深度能否缩小多模态与纯文本的语言表现差距，后者关注循环迭代间KV状态不共享导致的推理内存增长。仅共享“循环Transformer”这一宽泛主题，不构成高度一致的研究问题，故置信度低于0.82。

## 2611.07226 → 2611.22757 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2611.07226|Loopback Transformer: Towards a Unified View of Residual Looped Transformers]]
- 目标：[[Papers/2611.22757|LoopPrune: Recurrent Pruning for Looped Diffusion Transformers]]
- 理由：两文都研究循环 Transformer 的共享块复用，但问题不同：Loopback 关注残差聚合/深度记忆接口以提升参数效率，LoopPrune 关注循环扩散 Transformer 的剪枝与推理开销。仅同属循环 Transformer 主题，证据不足以给出高置信关系。

## 2611.23446 → 2612.09015 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2611.23446|Where Global Context and Weight Sharing Work in Compact Vision Backbones]]
- 目标：[[Papers/2612.09015|JELLO: Learning to Loop Diffusion Transformers for Reward Alignment]]
- 理由：两者都涉及重复块/循环结构的权重共享与参数效率，但前者是 EfficientNet 卷积骨干的权重绑定，后者是扩散 Transformer 的循环调度与奖励对齐，研究问题并不高度一致，仅弱相关。

## 2611.23677 → 2611.28808 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2611.23677|Simpler Tiny Recursive Models]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两者都涉及循环/递归Transformer的中间状态与训练稳定性，但前者聚焦谜题任务上的单状态多时间尺度递归架构，后者聚焦循环Transformer中存储事实的可读性与多跳推理因果性，研究问题并不高度一致，证据不足以达到高置信度。

## 2611.30581 → 2611.19649 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2611.30581|A Pipeline-Parallel System for Depth-Recurrent Models]]
- 目标：[[Papers/2611.19649|LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers]]
- 理由：两篇都针对循环 Transformer 的共享块重复执行带来的系统/效率瓶颈，但一篇是训练期流水线并行调度，另一篇是推理期投机解码，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2611.31094 → 2611.32175 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2611.31094|Unlocking the Power of Loops in Pretrained LLMs with Loop Residuals]]
- 目标：[[Papers/2611.32175|LoopFit: Retrofitting Pretrained Diffusion Transformers with Recurrent Refinement]]
- 理由：两文都采用 prelude–core–coda 的循环共享块架构并对中间循环做深监督，但 LoopRes 的循环感知键/残差窗口与 LoopFit 的按 patch 残差注意力调制、残差接力损失并非同一具体机制，证据不足以给出高置信度。

## 2611.32067 → 2611.35978 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2611.32067|LoopDVR: Looped Transformer for Efficient Dense Visual Recognition]]
- 目标：[[Papers/2611.35978|NibbleFlow: Sign-Exponent-Mantissa Refinement for 4-Bit Optical Flow]]
- 理由：两文都关注边缘设备上参数/显存受限时的模型压缩与部署，但具体问题不同：前者是稠密视觉识别的循环参数共享，后者是4-bit量化下迭代光流的步长表示误差，仅属同一大主题，不足以构成高度一致的研究问题。

## 2611.34199 → 2611.28774 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2611.34199|Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers]]
- 目标：[[Papers/2611.28774|R2WM: Recursive Reasoning Wireless Model for Long-Horizon mmWave Beam Prediction]]
- 理由：两篇都在固定参数下用共享权重循环骨干反复精炼隐状态以提升预测，但应用领域（具身 4D 生成 vs 毫米波波束预测）与具体机制（双流循环扩散 vs 因果注意力递归）差异较大，仅共享宽泛的循环精炼思想，不足以达到高置信度。

## 2611.34821 → 2612.02451 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2611.34821|LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?]]
- 目标：[[Papers/2612.02451|Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers]]
- 理由：两文都研究循环/共享块架构的额外计算是否真正带来收益，但前者关注循环 MoE 的参数重访与预算匹配，后者关注 Looped-DiT 的免训练缓存加速，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2611.34923 → 2611.33952 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2611.34923|Mixture-of-Loops Transformer]]
- 目标：[[Papers/2611.33952|DuoMI: Dual Mutual Information Regularization for Expert Reuse in Looped Transformers]]
- 理由：两篇都研究循环 Transformer 中跨循环信息传递/复用的设计，但具体问题不同：MoLT 关注相邻循环应传递什么（残差 vs KV 记忆）以提升表达力与解码效率，DuoMI 关注共享专家池的跨轮路由正则。仅同属循环 Transformer 主题，证据不足以达到高置信度。

## 2611.39477 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.55

- 来源：[[Papers/2611.39477|MoTA: Moment-Tilted Attention for Looped Transformers]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇都研究循环 Transformer 的循环状态如何引导后续计算，但 MoTA 关注注意力读取目标的显式化，后者关注不动点与成本削减，问题并不高度一致，证据不足以给出高置信关系。

## 2612.03418 → 2612.12385 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.03418|LoopD: Diffusion Drafting for Looped Language Models]]
- 目标：[[Papers/2612.12385|LoopDistill: Student-Aware Knowledge Distillation for Looped Language Models]]
- 理由：两文都研究循环语言模型（LoopLM）的推理/解码效率与能力，但LoopD聚焦无损解码加速，LoopDistill聚焦蒸馏监督，研究问题并不高度一致，仅同属循环模型主题，故置信度低。

## 2612.03907 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.03907|Recurloop Transformer: Superposition Across Depth and Tokens]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都研究循环语言模型在固定参数/计算下的效率与训练-推理对齐问题，但Recurloop聚焦统一垂直与水平循环的架构设计，后者聚焦不动点性质带来的截断反传、终端KV共享与RL复用，研究问题并不高度一致，证据不足以给出高置信关系。

## 2612.03907 → 2612.06822 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2612.03907|Recurloop Transformer: Superposition Across Depth and Tokens]]
- 目标：[[Papers/2612.06822|LoopMOF: Looped Diffusion for All-Atom Generation of Metal-Organic Frameworks]]
- 理由：两文都采用权重共享的循环 Transformer 块并在每次循环后把中间状态反馈给下一次循环，但 Recurloop 的循环用于跨 token 与深度统一，LoopMOF 的循环用于扩散采样步内协调键图，具体机制与任务差异较大，仅属宽泛的循环深度相似，不足以给出高置信关系。

## 2612.04683 → 2612.05572 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 目标：[[Papers/2612.05572|LOON: Efficient Self-Speculative Decoding for Looped Language Models on Mobile NPUs]]
- 理由：两文都针对循环语言模型每token需多轮串行计算带来的解码开销，但前者提出训练时的分支混合架构改进，后者提出免训练的移动NPU推理系统优化，问题层面相关但方法层面不同，证据不足以判定为高度一致的研究问题。

## 2612.04683 → 2612.12385 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 目标：[[Papers/2612.12385|LoopDistill: Student-Aware Knowledge Distillation for Looped Language Models]]
- 理由：两文都研究循环语言模型在固定计算预算下如何分配额外计算/监督以提升推理表现，但前者关注最后一轮分支混合的架构设计，后者关注深度特定蒸馏监督，研究问题并不高度一致，证据不足以给出高置信关系。

## 2612.06822 → towards-looped-models-done-right-part-ii · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2612.06822|LoopMOF: Looped Diffusion for All-Atom Generation of Metal-Organic Frameworks]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都采用权重共享的循环 transformer 块在单次前向/采样步内多次迭代，但 LoopMOF 的循环用于扩散去噪中原子与键图的相互修正，后者用于语言模型不动点与终端 KV 共享，具体机制与目标不同，仅属宽泛的循环深度相似，证据不足以给出高置信关系。

## 2612.07682 → 2612.08874 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.07682|Loop2Vec: Depth-Recurrent LLMs as Reasoning Retrievers]]
- 目标：[[Papers/2612.08874|LoopTransX: Lossless Acceleration of Looped Transformer Decoding on Mobile NPUs]]
- 理由：两文都研究深度循环/循环 Transformer 的推理计算，但问题不同：前者把循环用于稠密检索嵌入，后者用于移动 NPU 上的无损解码加速，仅共享“循环模型”这一宽泛主题，不足以判定为同一研究问题。

## 2612.07682 → 2612.10513 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.07682|Loop2Vec: Depth-Recurrent LLMs as Reasoning Retrievers]]
- 目标：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 理由：两文都研究循环（looped）LLM 的推理/服务效率，但问题不同：前者关注循环能否作为检索嵌入的推理计算，后者关注循环 MoE 的解码内存带宽瓶颈与投机解码；仅共享“循环 LLM”这一宽泛主题，不足以构成同一研究问题。

## 2612.09015 → 2610.30007 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.09015|JELLO: Learning to Loop Diffusion Transformers for Reward Alignment]]
- 目标：[[Papers/2610.30007|Multiclass Boundary Refinement with Neural Cellular Automata for Remote Sensing Land Cover Segmentation]]
- 理由：两文都涉及循环/迭代式计算，但任务域分别为扩散 Transformer 奖励对齐与遥感边界细化，研究问题并不高度一致，证据不足以支持高置信关系。

## 2612.09152 → 2612.17080 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2612.09152|LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation]]
- 目标：[[Papers/2612.17080|LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers]]
- 理由：两文都利用循环/共享权重 Transformer 的中间循环状态做按内容或按位置的提前退出，但 LoopHR 是图像生成中的窗口级循环深度分配，LoopExit 是语言模型 prefill 的 token 级早退与 KV 共享，具体机制与任务差异较大，仅属弱相似。

## 2612.10105 → 2612.12434 · `uses_same_mechanism` · 0.55

- 来源：[[Papers/2612.10105|GALA: Global Amortized Latent Attention for KV Cache Compression]]
- 目标：[[Papers/2612.12434|RiboLoop: A parameter-efficient and interpretable RNA foundation Model]]
- 理由：两文都基于循环 Transformer 的共享块重复执行，但 GALA 的具体机制是跨访问全局潜在基加 FP8 残差因子分解，RiboLoop 是单块循环加循环位置门控与 SAE 追踪；共享的只是“循环/权重共享”这一宽泛框架，未达到有辨识度的具体机制共享，故低置信度。

## 2612.12433 → 2612.16395 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.12433|Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers]]
- 目标：[[Papers/2612.16395|Thinking is Talking: Looped Transformers Natively Support Latent Communication]]
- 理由：两者都研究循环 Transformer 的循环机制，但前者关注冻结 KV 的表达能力与通信复杂度下界，后者关注循环接口用于实例间潜空间通信，问题并不高度一致。

## 2612.13385 → 2612.15467 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.13385|Scaling Looped Language Models: Regularization and Efficiency in Depth]]
- 目标：[[Papers/2612.15467|MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design]]
- 理由：两文都涉及循环语言模型的循环深度与部署效率，但前者研究大规模 MoE 上应循环什么以及 agentic 任务收益，后者研究混合深度服务系统与深度特定 LoRA，问题侧重不同。

## 2612.15467 → 2612.16395 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.15467|MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design]]
- 目标：[[Papers/2612.16395|Thinking is Talking: Looped Transformers Natively Support Latent Communication]]
- 理由：两篇都研究循环 Transformer 的循环深度/循环接口，但问题不同：MixLoop 关注多深度请求的服务调度与深度特定适配，NLC 关注无需训练的实例间隐状态通信；仅共享循环模型这一主题，不足以构成高度一致的研究问题。

## 2612.15928 → 2612.17080 · `addresses_same_problem` · 0.55

- 来源：[[Papers/2612.15928|LoopBit: Low-Bit Looped LLMs Whose Loops Learn to Refine]]
- 目标：[[Papers/2612.17080|LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers]]
- 理由：两文都涉及循环 Transformer 的部署效率，但前者关注低比特循环模型的蒸馏与 RL 后训练，后者关注 prefill 早退与 KV 共享，问题并不一致。

## implicitly-defined-neural-networks-for-sequence-labeling → recycler-hidden-state-recycling · `uses_same_mechanism` · 0.55

- 来源：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 目标：[[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]
- 理由：两者都让隐藏状态跨计算步/位置复用并反馈到后续计算，但INN通过求解整条序列的耦合不动点方程实现非因果双向耦合，Recycler则把上一token顶层隐藏状态经轻量适配器加到当前token嵌入上，具体机制差异较大，仅属弱相似，不足以给出高置信度。

## implicitly-defined-neural-networks-for-sequence-labeling → towards-looped-models-done-right-part-ii · `uses_same_mechanism` · 0.55

- 来源：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都围绕隐式/不动点方程与迭代求解展开，但 INN 用 Newton-Krylov 求解整条序列的耦合方程组，而后者用截断反传与终端 KV 共享利用循环语言模型的不动点，具体机制与任务差异明显，且无互相引用，证据不足以给出高置信度。

## openreview-chaingpt → universal-speech-transformer · `addresses_same_problem` · 0.55

- 来源：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都针对固定深度 Transformer 表达力受限、需动态/递归深度的问题，但 ChainGPT 面向语言推理与图灵完备性，Universal Speech Transformer 面向语音识别中逐时间步动态层数，研究问题仅主题相近而非高度一致，证据不足以给高置信。

## 1803.06396 → 2609.30277 · `addresses_same_problem` · 0.50

- 来源：[[Papers/1803.06396|Reviving and Improving Recurrent Back-Propagation]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：两文都讨论隐式/均衡模型的良定性与不动点迭代收敛，但前者是RNN梯度方法，后者是图均衡GNN的sheaf构造，问题层面仅弱相关。

## 1810.06682 → 2610.11472 · `shares_bottleneck` · 0.50

- 来源：[[Papers/1810.06682|Trellis Networks for Sequence Modeling]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：TrellisNet 通过跨深度权重绑定与输入注入实现深度维度的重复计算，LLoCoT 用权重共享的循环 Transformer 迭代精炼潜在工作区；两者共享“共享参数块反复应用”的循环深度思想，但应用领域与具体机制差异明显，证据仅支持弱相关。

## 1810.06682 → 2610.14456 · `shares_bottleneck` · 0.50

- 来源：[[Papers/1810.06682|Trellis Networks for Sequence Modeling]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：TrellisNet 跨深度绑定权重并在深度上重复同一过程，目标论文研究循环 Transformer 在训练深度之外展开的外推行为；两者都涉及“共享块重复应用”的循环深度结构，但任务、机制与理论目标不同，仅属弱相关。

## 2101.00234 → 2610.22075 · `predecessor_of` · 0.50

- 来源：[[Papers/2101.00234|Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：Subformer 的三明治式共享与 RR-VLM 的 prelude/循环块/coda 剪枝循环结构相似，但 RR-VLM 卡片未引用 Subformer，其明确灵感来源是 McLeish et al. (2025) 的文本循环改造，因此只能给出低置信度的结构关联。

## 2103.12803 → 2609.24042 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]]
- 目标：[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 理由：两篇论文都涉及 DEQ 类隐式网络的前向不动点求解：JFB 关注训练时避免 Jacobian 线性求解，Q-DEQ 关注把前向求解中的方向系数搜索改写为离散 QUBO 优化。二者共享 DEQ 求解这一主题，但研究问题不同（训练反向传播 vs 前向求解器离散化），证据间接，置信度低于 0.82。

## 2103.12803 → 2609.30277 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：JFB 讨论隐式网络训练中 Jacobian 线性求解的昂贵与不稳定，并依赖压缩性假设；SheafDEQ 讨论隐式 GNN 为获得唯一均衡而施加的范数/谱半径/单调性约束限制了可学习动力学。二者都涉及隐式网络均衡求解与收敛性约束这一瓶颈，但具体问题不同，证据间接，置信度低于 0.82。

## 2103.12803 → 2609.35274 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：JFB 指出隐式网络训练中 Jacobian 线性求解昂贵且易不稳定，并依赖压缩性假设；多吸引子 GNN 论文则指出唯一平衡点/压缩性要求会排除多解表示，二者都触及隐式网络平衡点求解与收敛性这一瓶颈，但关注点不同（训练反向传播 vs 表示多解），证据间接，置信度低于 0.82。

## 2106.14342 → implicitly-defined-neural-networks-for-sequence-labeling · `predecessor_of` · 0.50

- 来源：[[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两文都使用不动点方程与隐式微分求解序列/隐状态，但目标论文卡片未提供对 2106.14342 的引用或沿用证据，无法确认后作对前作的明确引用关系；仅凭主题相近不足以给出 predecessor_of。

## 2110.07732 → 2610.14982 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2110.07732|The Neural Data Router: Adaptive Control Flow in Transformers Improves Systematic Generalization]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两文都关心神经模型在算法任务上训练分布之外的泛化（NDR 是长度/深度泛化，目标文是深度外推下的 premature flood），但具体任务、失败模式与研究对象差异很大，仅属同一大主题，未达到高度一致的研究问题。

## 2110.07732 → 2610.11472 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2110.07732|The Neural Data Router: Adaptive Control Flow in Transformers Improves Systematic Generalization]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两文都以权重共享的循环 Transformer 反复精炼隐藏状态为核心，但 NDR 的关键机制是 copy gate 与 geometric attention，目标文是潜工作区槽位与均值反馈；共享的“循环共享块”较宽泛，置信度低于 0.82。

## 2202.05826 → 2610.14252 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2202.05826|End-to-end Algorithm Synthesis with Recurrent Networks: Extrapolation without Overthinking]]
- 目标：[[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 理由：两文都研究循环深度模型在测试时改变循环次数时的行为稳定性（源论文的 overthinking/固定点收敛，目标论文的深度特化与固定优先训练），但目标论文未引用源论文，且关注训练配方而非架构，属弱相关。

## 2211.09961 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.50

- 来源：[[Papers/2211.09961|Path Independent Equilibrium Models Can Better Exploit Test-Time Computation]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两篇论文都研究隐式定义/平衡模型的不动点求解与隐式微分训练，但研究问题不同：来源关注路径无关性与测试时计算带来的向上泛化，目标关注用耦合非线性方程组实现序列的非因果双向交互。仅同属隐式模型主题，不构成高度一致的研究问题，置信度低于0.82。

## 2211.09961 → 2609.24042 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2211.09961|Path Independent Equilibrium Models Can Better Exploit Test-Time Computation]]
- 目标：[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 理由：两篇论文都使用深度平衡模型的不动点求解与隐式微分训练，但来源论文未涉及离散 QUBO 求解器或 W8A8 量化，目标论文也未讨论路径无关性。共享的“DEQ+隐式微分”机制较宽泛，缺乏有辨识度的具体共享机制，置信度低于0.82。

## 2301.13196 → 2607.27656 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究循环 Transformer 的迭代计算行为，但前者关注可编程通用计算构造，后者关注共享块在输入条件锚点处的一致性/稳定性，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2301.13196 → 2605.17811 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2301.13196|Looped Transformers as Programmable Computers]]
- 目标：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 理由：两篇论文都使用循环Transformer，但前者是理论构造，后者是训练动力学研究。共享的机制是循环Transformer，但具体实现和目的不同，证据不足。

## 2311.12424 → 2602.09080 · `extends` · 0.50

- 来源：[[Papers/2311.12424|Looped Transformers are Better at Learning Learning Algorithms]]
- 目标：[[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 理由：RecursiveVLM将递归Transformer扩展到多模态LMM，并引用/讨论递归Transformer相关工作，但卡片中未明确引用2311.12424（输入注入循环Transformer）。二者同属循环Transformer谱系，但缺乏后作对前作的明确引用或沿用证据，故置信度低。

## 2402.01107 → 2610.20951 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2402.01107|Simulation of Graph Algorithms with Looped Transformers]]
- 目标：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 理由：两篇论文都以循环 Transformer（looped Transformer）为核心架构，将同一组层反复应用。但 2402.01107 的循环用于图算法模拟并引入图注意力头，2610.20951 的循环用于决策模型并引入指针头与停止器，两者共享的“循环 Transformer”机制过于宽泛，缺乏有辨识度的具体机制重合，置信度低于 0.82。

## 2402.01107 → 2610.22796 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2402.01107|Simulation of Graph Algorithms with Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都以循环 Transformer（looped Transformer）为核心架构，将同一组层反复应用。但 2402.01107 的循环用于图算法模拟并引入图注意力头，2610.22796 的循环用于字节级语言建模并引入因果潜工作区，两者共享的“循环 Transformer”机制过于宽泛，缺乏有辨识度的具体机制重合，置信度低于 0.82。

## 2402.01107 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2402.01107|Simulation of Graph Algorithms with Looped Transformers]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都使用循环/递归 Transformer（looped/recursive Transformer）作为核心架构：2402.01107 将多层堆叠后反复前向传播形成循环，Edge-RecViT 在共享 hidden 层中迭代。但 2402.01107 的循环用于图算法模拟并额外引入图注意力头，Edge-RecViT 的递归用于视觉 token 的动态深度分配，两者共享的“循环 Transformer”机制过于宽泛，缺乏有辨识度的具体机制重合，置信度低于 0.82。

## 2405.16039 → 2611.33952 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 目标：[[Papers/2611.33952|DuoMI: Dual Mutual Information Regularization for Expert Reuse in Looped Transformers]]
- 理由：两文都涉及共享层/循环 Transformer 的参数效率与专家使用，但前者关注 MoEUT 架构设计以解决参数-计算比，后者关注循环 MoE 中跨轮路由正则，问题不一致。

## 2410.01405 → 2410.20672 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2410.01405|On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding]]
- 目标：[[Papers/2410.20672|Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA]]
- 理由：两篇论文都研究循环Transformer的表达能力和参数效率。TMLT建立循环Transformer的逼近率并提出时间步调制以克服架构局限；Recursive Transformer通过层间参数共享将预训练LLM转换为递归Transformer。两者都关注循环架构的表达能力与参数效率的权衡，但具体研究问题不同（逼近理论 vs 预训练模型转换），不构成高度一致的研究问题。

## 2410.08292 → 2610.14982 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2410.08292|Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两文都涉及循环/迭代推理器在训练深度之外继续运行时的行为，但 2410.08292 是线性循环 Transformer 在上下文线性回归上的理论收敛分析，2610.14982 是 SALSA-CLRS BFS 上神经算法推理器的 premature flood 实证诊断，研究问题与设定差异较大，仅弱相关。

## 2410.11268 → 2610.14982 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2410.11268|Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两文都涉及循环/迭代推理器在深度增加时的行为退化：前者指出已有循环 Transformer 理论误差随循环次数指数增长，后者发现循环算法推理器在深图上过早宣布可达。但机制与任务差异大，仅共享“迭代过深导致失败”的宽泛瓶颈，证据间接，置信度低于 0.82。

## 2410.15059 → 2609.02982 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]
- 目标：[[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]
- 理由：两文都用不动点迭代求解，但 DEAR 的不动点是 GNN 处理器输出，equation recast 的不动点是 PDE 解；共享“不动点迭代”抽象，但具体机制不同，不足以构成有辨识度的同一机制。

## 2410.21698 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2410.21698|On the Role of Depth and Looping for In-Context Learning with Task Diversity]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究循环/权重共享 Transformer 相对多层堆叠的表达力与鲁棒性，但前者聚焦 ICL 线性回归的深度下界与分布外鲁棒性，后者聚焦字节级语言建模的因果工作区设计。仅共享“循环 Transformer 优于/补充多层”的宽泛主题，置信度低于 0.82。

## 2507.02199 → 2605.23872 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 目标：[[Papers/2605.23872|Training-Free Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 的推理行为，但问题不同：2507.02199 探测 Huginn 是否存在潜在思维链，2605.23872 提出无需训练的推理时循环方法以提升 QA 性能。二者仅在“循环 Transformer 的推理时行为”这一宽泛主题上相关，不构成高度一致的研究问题，置信度低于 0.82。

## 2510.10089 → 2610.11472 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2510.10089|What Makes Looped Transformers Perform Better Than Non-Recursive Ones]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两篇论文都使用权重共享的循环 Transformer 块反复更新潜在状态这一具体机制，但前者用于解释损失景观归纳偏置并提出分阶段训练，后者用于潜在推理工作区的并行迭代精炼。共享机制较具体（同一共享块重复应用），但双方卡片未互相引用或对比，故置信度低于 0.82。

## 2510.14961 → 2610.30066 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2510.14961|Efficient Parallel Samplers for Recurrent-Depth Models]]
- 目标：[[Papers/2610.30066|Looped Uniform Diffusion Language Models]]
- 理由：两文都涉及循环/共享权重 transformer 的迭代计算，但前者是循环深度语言模型的扩散式并行采样，后者是均匀扩散语言模型中循环去噪器并采样循环次数，具体机制不同，仅属宽泛的循环与扩散结合，证据不足。

## 2601.10679 → 2610.18649 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2601.10679|Are Your Reasoning Models Reasoning or Guessing? A Mechanistic Analysis of Hierarchical Reasoning Models]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：两篇论文都关注递归推理模型（HRM/TRM 类）在结构化谜题上的机制与改进：前者分析 HRM 的固定点违反与错误固定点并提出扰动策略，后者把 TRM 的深监督、截断递归、自适应停机与演绎格移植到消息传递网络。研究问题有重叠（递归推理的失败模式与改进），但对象与任务不同，且双方卡片未互相引用，故置信度低于 0.82。

## 2602.11698 → 2609.38426 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2602.11698|SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion]]
- 目标：[[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]
- 理由：两文都研究循环Transformer如何通过循环调度提升效率与层级依赖，但SpiralFormer聚焦多分辨率递归，LoopVL聚焦视觉-语言扩展，问题不完全一致。

## 2603.04971 → 2605.06510 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 目标：[[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 理由：两篇论文都涉及“深度冗余/跨层复用”这一主题：MOUE 通过跨层复用专家池将深度转化为虚拟宽度，2605.06510 发现表格基础模型存在深度冗余并用单层循环模型验证。但前者是 MoE 架构设计，后者是表格模型的机制可解释性研究，研究问题并不高度一致，仅属弱相关。

## 2603.04971 → 2607.16051 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都涉及MoE和循环/复用，但2603.04971提出跨层复用专家池的MOUE架构，2607.16051提出层循环的Loopie模型，研究问题不同，仅共享MoE和深度复用主题。

## 2603.19714 → 2606.29983 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 目标：[[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 理由：两篇论文都涉及循环Transformer的循环深度/停止策略问题：前者用强化预训练为潜在迭代步骤分配信用并优化退出策略，后者研究训练时停止调度对长度外推稳定性的影响。但前者聚焦RL预训练与信用分配，后者聚焦停止调度与外推稳定性，研究问题仅部分重叠，置信度低于0.82。

## 2603.19714 → 2607.10110 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 目标：[[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 理由：LoopRPT 与 CHASE 都研究循环语言模型的自适应计算/早退问题，但 LoopRPT 聚焦强化预训练与信用分配，CHASE 聚焦状态空间骨干上的缓存孔适配与可执行跳过，问题侧重点不同，仅属同一主题下的弱相关。

## 2603.21676 → 2608.18171 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2603.21676|Thinking Deeper, Not Longer: Depth-Recurrent Transformers for Compositional Generalization]]
- 目标：[[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 理由：两篇论文都使用循环Transformer，但前者聚焦于垂直思维链和组合泛化，后者聚焦于工具调用，具体机制不同，证据不足。

## 2604.09870 → 2606.18206 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2604.09870|Relational Preference Encoding in Looped Transformer Internal States]]
- 目标：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 理由：两篇论文都使用循环Transformer（looped transformer）作为基础架构，但2604.09870用其做偏好探针分析，2606.18206用其做固定点推理与停止。'循环Transformer'过于宽泛，不构成有辨识度的具体共享机制，因此置信度低于0.82。

## 2604.11791 → 2607.13491 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2604.11791|A Mechanistic Analysis of Looped Reasoning Language Models]]
- 目标：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 理由：两文都关注循环 Transformer 的循环动态，但 2604.11791 是机制分析（不动点、推理阶段），2607.13491 是残差缩放稳定性规则，研究问题并不高度一致，仅属同一主题下的弱相关。

## 2604.12946 → 2610.19552 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两文都研究循环深度 Transformer 的测试时计算扩展，但 Parcae 关注训练稳定性与缩放定律，TTF 关注动力系统上下文预测的理论等价，研究问题并不高度一致。

## 2604.17224 → 2604.18839 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2604.17224|LASER: Low-Rank Activation SVD for Efficient Recursion]]
- 目标：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 理由：LASER 解决 TRM 递归展开的激活内存瓶颈，DRM 解决 TRM 长程递归训练的监督稀疏与不稳定问题；两者都以 TRM 为对象但针对不同瓶颈（内存 vs 训练目标），不构成同一研究问题。

## 2604.21106 → 2608.11233 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 目标：[[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 理由：两文都研究循环深度/权重共享架构的参数效率与深度解耦，但前者是等深度缩放定律测量循环等价指数，后者是将预训练稠密模型改造为循环深度系统，研究问题与目标不同，仅属同一主题，不足以判定为高度一致。

## 2604.27981 → 2608.21207 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]]
- 目标：[[Papers/2608.21207|Curriculum-Aware Interpolate-then-Refine: Learned Physiological Time-Series Imputation under Realistic Missingness]]
- 理由：两文都采用共享权重迭代细化（前者重复应用残差混合器堆栈，后者用共享权重Transformer细化器多遍细化），但应用领域与具体机制差异较大，且无相互引用证据，仅属弱相似。

## 2605.01220 → 2608.23725 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2605.01220|Visual Implicit Autoregressive Modeling]]
- 目标：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 理由：两文都涉及深度平衡模型（DEQ）的隐式不动点层与隐式微分训练，但 VIAR 用 Jacobian-free 反传把 DEQ 引入视觉自回归，Response Renormalization 则针对 DEQ 伴随系统的近奇异放大做选择性重整化，机制层面仅共享 DEQ 框架，具体技术不同。

## 2605.06609 → 2605.20670 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2605.06609|Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两文都研究循环 Transformer 的表达/计算机制，但一篇关注 softmax 注意力下的上下文逻辑回归与训练理论，另一篇关注用线性/稀疏注意力降低循环计算成本，研究问题并不高度一致。

## 2605.06609 → 2608.29376 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2605.06609|Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文都使用循环 Transformer（looped transformer）作为核心机制，但一篇是理论分析 softmax 注意力实现归一化梯度下降，另一篇是代码生成任务上的递归模型实证比较；共享机制过于宽泛，缺乏有辨识度的具体机制重合，置信度低。

## 2605.16048 → 2607.27656 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两篇论文都研究循环/共享块架构中共享转换的行为，但 2605.16048 关注 SSM 的深度循环与输入重塑对时间序列分类的影响，2607.27656 关注循环 Transformer 中共享块在输入条件参考点的响应控制。研究问题与模型族均不同，仅共享宽泛的循环主题，证据不足以支持高置信关系。

## 2605.16343 → 2609.35751 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2605.16343|LoopQ: Quantization for Recursive Transformers]]
- 目标：[[Papers/2609.35751|How to Loop MoE: Flatten the Experts, Untie the Attention]]
- 理由：两篇论文都涉及循环Transformer/MoE的共享块复用，但LoopQ研究量化退化，Foil研究固定专家参数与计算下专家在循环块中的布局，研究问题不同，仅共享循环架构背景。

## 2605.17811 → 2606.26488 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：AIR 研究共享权重循环 Transformer 中两个潜在状态能否涌现功能特化，压缩研究则研究递归推理模型在量化/剪枝下的局部-全局推理退化。二者都涉及递归潜在状态的计算角色与鲁棒性，但研究问题差异较大，仅属弱相关。

## 2605.18797 → 2610.02383 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 目标：[[Papers/2610.02383|The Surprising Effectiveness of Shared Memory in Looped Transformers]]
- 理由：两文都关注循环 Transformer 在高循环次数下的训练/推理问题，但前者诊断梯度振荡与残差爆炸并提出无参数架构修改，后者研究共享 KV 记忆作为归纳偏置，问题并不高度一致。

## 2605.19376 → 2605.20613 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2605.19376|Generative Recursive Reasoning]]
- 目标：[[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 理由：两文都基于HRM式双时间尺度层级循环架构，但研究问题不同：GRAM研究递归潜在推理的随机化与多假设生成，HRM-Text研究极小预算下的高效语言模型预训练。同属递归推理架构主题但问题不一致，证据不足以支持高置信关系。

## 2605.20389 → 2608.23725 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]]
- 目标：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 理由：两篇论文都涉及隐式/不动点方程与算子求解，但一篇是fMRI的非局部积分算子编码解码，另一篇是DEQ的伴随响应重整化，具体机制和领域差异明显，仅存在宽泛的隐式方程相似性。

## 2605.26106 → 2609.01117 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2605.26106|Looped Diffusion Language Models]]
- 目标：[[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 理由：两篇论文都使用循环/递归精炼机制，但具体机制差异明显：LoopMDM 在掩码扩散模型中循环少量中早期层，LRT 则用任务专用提议器加 TRM 式递归精炼器。共享的只是宽泛的“循环”概念，缺乏有辨识度的具体机制，故置信度低于 0.82。

## 2606.00114 → 2607.20519 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 目标：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 理由：两文都涉及循环Transformer的动态深度/自适应计算，但前者目标是语义通信中的计算效率与重建质量，后者是诊断自适应深度的轨迹-读出耦合。问题域不同，仅共享“动态深度”主题，置信度低。

## 2606.00605 → 2608.04879 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇都涉及循环 Transformer 的深度/循环行为，但一篇是带 LN 的线性循环 Transformer 学习幂法的理论分析，另一篇是单块循环视觉 Transformer 的受控实证表征（FLOPs/参数权衡、ODE 求解器、深度监督）。研究问题差异较大，仅共享循环 Transformer 这一宽泛主题，置信度低于 0.82。

## 2606.00605 → 2607.13491 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 目标：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 理由：两文都研究循环Transformer中参数共享/层归一化带来的训练动态问题，但一篇是理论隐式偏置分析，另一篇是残差缩放规则，未明确共享同一瓶颈，证据较弱。

## 2606.03287 → 2608.04879 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两者都使用循环Transformer结构，但BA-T用于3D重建，bViT用于图像分类，且具体循环方式不同。

## 2606.04678 → 2606.18206 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 目标：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 理由：两文都研究循环Transformer如何利用测试时额外迭代/计算，但LARM聚焦ASR编码器的计算缩放，FPRM聚焦推理任务的固定点停止与信号传播，问题一致性不足，置信度低。

## 2606.04678 → 2607.15456 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 目标：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 理由：LARM 与 LLA 都基于循环权重共享 Transformer，但 LARM 关注用循环深度换取 ASR 测试时计算收益，LLA 关注循环解码时每步独立 K/V 缓存带来的内存瓶颈。LLA 的瓶颈（循环索引 KV 缓存随循环数增长）并非 LARM 所讨论或承认的瓶颈，LARM 也未涉及缓存压缩。二者只是共享'循环权重共享'架构背景，不构成同一具体瓶颈，证据不足。

## 2606.04678 → 2607.16051 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 目标：[[Papers/2607.16051|Loop the Loopies!]]
- 理由：两篇论文都使用循环Transformer架构，但2606.04678用于ASR，2607.16051用于语言模型，且具体机制（如深度条件、层循环）不同，共享的只是宽泛的循环概念。

## 2606.06245 → 2608.08888 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 目标：[[Papers/2608.08888|Full-bandwidth transformer]]
- 理由：两篇论文都采用权重共享的多步潜在细化/反馈来增加推理时计算：MPCoT用共享细化算子F_theta对多个潜在假设做K步残差更新，全带宽Transformer用上一解码步顶层隐藏状态反馈回输入。但前者是多路径潜在假设聚合，后者是单路径自回归反馈融合，具体机制不同，仅共享'潜在状态循环细化'的宽泛思路。

## 2606.06574 → 2607.10541 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.06574|Skip a Layer or Loop It? Learning Program-of-Layers in LLMs]]
- 目标：[[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 理由：两文都涉及“单次前向编码不足、需迭代精炼/动态计算”的动机，但POLAR面向LLM层执行程序生成，RecRec面向序列推荐的递归偏好精炼，研究问题并不高度一致，仅弱相关。

## 2606.09357 → 2609.27032 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2606.09357|Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition]]
- 目标：[[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]
- 理由：两文都采用“共享局部更新单元反复迭代若干步”的循环计算机制，但一方是 Transformer 编码器层的权重共享递归，另一方是二维神经细胞自动机的局部卷积更新，具体机制差异明显，仅属宽泛的循环计算相似，不足以构成有辨识度的共享机制。

## 2606.18023 → 2608.11352 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 目标：[[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 理由：两文都涉及迭代精炼/循环更新机制，但2606.18023是并行循环Transformer的循环数选择，2608.11352是用Runge-Kutta高阶积分替代残差更新，具体机制不同，仅共享宽泛的迭代精炼概念，证据不足以支持高置信度关系。

## 2606.18206 → 2604.25551 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 理由：两篇论文都涉及循环/递归模型的停止（halting）语义，但 2604.25551 是图神经网络表达能力的理论等价性研究，2606.18206 是循环 Transformer 推理模型以固定点收敛作为端到端停止机制的实证方法，问题层次与对象差异较大，仅共享“停止机制”这一宽泛主题。

## 2606.18208 → 2608.31067 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.18208|Looped World Models]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都使用循环/权重共享 Transformer 并关注迭代计算深度，但研究问题不同：LoopWM 关注世界建模中的潜在状态迭代细化与自适应计算，而目标论文关注通过构造实现电路归约与完美长度泛化。仅共享循环架构主题，不构成高度一致的研究问题，置信度低于0.82。

## 2606.18524 → 2607.15456 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 目标：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 理由：两篇论文都研究循环权重共享 Transformer，但 2606.18524 关注训练稳定性与残差缩放，2607.15456 关注推理时跨循环 KV 缓存压缩。二者共享循环 Transformer 这一架构背景，但研究问题不同，不构成高度一致的研究问题。

## 2606.18524 → 2608.04879 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇都研究循环/权重共享 Transformer 的残差缩放与稳定性，但 2606.18524 侧重理论推导 1/N 缩放与超参数迁移，2608.04879 侧重固定 bViT 的受控实证（FLOPs/参数权衡、ODE 对应、深度监督）。问题有交集但研究目标不同，证据不足以给出高置信关系。

## 2606.24898 → 2610.14456 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.24898|Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都研究循环Transformer在训练深度之外展开时的行为，但一篇关注逐循环交叉熵对隐藏状态尺度的可见性，另一篇关注深度外推的理论窗口，研究问题不同。

## 2606.24898 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2606.24898|Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环Transformer的共享深度细化，但一篇关注逐循环交叉熵对隐藏状态尺度的可见性，另一篇关注在循环中引入因果潜工作区以改善字节级语言建模，研究问题不同。

## 2607.00341 → 2607.27656 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2607.00341|DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两文都试图改进循环Transformer中共享块在多次循环下的表示/状态管理，但一篇针对多跳推理的桥接实体表示错位，另一篇针对输入条件锚点不变性，问题并不高度一致。

## 2607.00774 → 2609.21870 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2607.00774|Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers]]
- 目标：[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 理由：两文都研究参数极少的循环/迭代计算系统（递归 ViT 与神经细胞自动机）的内部表示动力学，但具体机制（Transformer 块递归与软混合 vs 局部卷积细胞自动机隐藏通道）不同，仅属宽泛的循环计算与表示分析相似。

## 2607.10128 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2607.10128|Energy-guided Recursive Model]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都使用“递归/循环共享块 + 动态深度分配”的机制，但 ERM 的动态深度由 Hopfield 任务能量驱动用于候选选择与停止，Edge-RecViT 的动态深度由 EARR 预测 token 级递归深度用于视觉 token 计算分配；具体机制差异大，共享的只是宽泛的递归+动态深度框架，不足以构成有辨识度的同一机制。

## 2607.10128 → universal-speech-transformer · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2607.10128|Energy-guided Recursive Model]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都用 Adaptive Computation Time 式机制决定递归深度/停止：ERM 用能量提供批次级早停信号，UST 用 ACT 逐时间步停机。但 ERM 明确以能量替代训练 halting 策略，机制并不完全相同，且无相互引用，置信度低。

## 2607.12945 → 2608.08113 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 目标：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 理由：两篇论文都涉及递归推理和潜在状态，但2607.12945应用于序列推荐，2608.08113应用于逻辑推理，领域不同，仅共享递归推理机制。

## 2607.13491 → 2608.04879 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两篇论文都研究单块/共享块循环架构的稳定性与深度外推问题，但 DeepLoop 针对语言模型循环 Transformer 的残差缩放指数，2608.04879 针对视觉 bViT 的 FLOPs/参数权衡、ODE 求解器与深度监督。研究问题与任务域不同，证据不足以支持高置信关系。

## 2607.15456 → 2606.31779 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 目标：[[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 理由：两文都涉及循环 Transformer 的推理效率问题，但 LLA 聚焦跨循环 KV 缓存压缩，LOTUS 聚焦潜在推理与 CoT 对齐及延迟，研究问题并不高度一致。

## 2607.16237 → 2611.22737 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2607.16237|Quantizing Recursive Reasoning Models]]
- 目标：[[Papers/2611.22737|Proximal Targets: Training Looped Refiners on Problems with Many Correct Answers]]
- 理由：两文都研究权重共享循环推理器（HRM/TRM 类）的失效机制，但前者关注低比特量化导致的轨迹漂移，后者关注多答案问题下深度监督目标导致的混合损失下界，问题不同，仅共享模型族。

## 2607.20519 → 2608.04879 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 目标：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 理由：两文都涉及循环Transformer中深度监督/停止机制的设计，但前者聚焦自适应深度中轨迹形成与退出读出的解耦诊断，后者聚焦单块循环ViT在FLOPs/参数约束下的受控表征及深度监督对外推的影响。问题相关但不等同，证据间接，置信度低于0.82。

## 2607.20594 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2607.20594|When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究权重共享循环Transformer的机制与行为，但具体问题不同：前者追问循环实际实现什么算法机制及仪器能否分辨，后者研究在循环细化中引入因果潜工作区以改善字节级语言建模。同属循环Transformer主题但研究问题不一致，证据间接，置信度低。

## 2608.03624 → 2608.18230 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环Transformer的架构改进，但具体问题不同：前者关注通过MTP引导缓解潜在过度思考和未分化计算，后者关注块内算子选择（循环混合器而非FFN）。虽然都涉及循环模型的设计，但研究问题并不高度一致。

## 2608.03624 → 2611.19649 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2608.03624|LoopMTP: A looped transformer guided by latent multi-token prediction]]
- 目标：[[Papers/2611.19649|LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers]]
- 理由：两文都针对循环Transformer的循环计算问题，但LOOPMTP关注训练时的潜在过度思考与未分化计算，LoopFill关注解码延迟与投机解码，问题不一致，仅主题相关。

## 2608.04879 → 2608.26556 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两篇论文都研究循环Transformer的推理动力学与计算行为，但前者关注视觉bViT在FLOPs/参数约束下的精度权衡及ODE求解器偏差，后者关注语言循环Transformer的动力学相与测试时计算缩放，研究问题并不高度一致，仅属同一主题下的弱相关，故置信度低于0.82。

## 2608.08113 → 2608.18230 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 目标：[[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 理由：两篇论文都研究循环 Transformer 中循环深度与计算分配的问题，但 ReLIT 关注潜在推理与语义连贯性，MixerLoop 关注块内哪个算子值得循环。研究问题同属循环架构设计，但核心问题不同，证据不足以支撑高置信度。

## 2608.09444 → 2608.31067 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]
- 理由：两篇论文都涉及循环/通用Transformer的推理效率与深度自适应，但CDB聚焦于服务系统的批处理调度与KV缓存，而目标论文聚焦于电路归约与长度泛化的精确构造。二者仅在循环Transformer这一宽泛主题上相关，研究问题并不高度一致，证据间接，置信度低于0.82。

## 2608.09444 → 2608.18222 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 目标：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 理由：两篇论文都关注循环语言模型在测试时深度上的行为，但角度不同：前者研究深度自适应推理的批处理效率问题（不同token循环次数不同导致标准批处理失效），后者研究循环算子的有限时间动力学状态如何预测测试时深度外推的可靠性。两者共享'循环深度在测试时可变'这一背景，但瓶颈不同（调度效率vs动力学稳定性），证据不足以支持高置信度关系。

## 2608.13141 → 2610.17877 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2608.13141|MergeOver: Post-Training Token Merging for Recursive Vision Transformers]]
- 目标：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 理由：两篇都使用共享块递归 Transformer，但 MergeOver 是视觉分类中的 SReT 层级递归加令牌合并，2610.17877 是扩散 Transformer 中的共享循环块加表示监督；共享机制宽泛，且双方未互相引用，证据不足以给出高置信关系。

## 2608.13141 → 2610.22796 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2608.13141|MergeOver: Post-Training Token Merging for Recursive Vision Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇都使用共享块递归 Transformer（权重共享的循环块），但 MergeOver 的递归来自 SReT 的层级递归，2610.22796 是四轮锚定共享块加因果潜工作区；共享机制较宽泛，且双方未互相引用，证据不足以给出高置信关系。

## 2608.14856 → 2608.26973 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2608.14856|BRAID: Learning Equilibrium Maps in Interdependent Security Games via Weight-Tied Iterative Graph Neural Networks]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都采用权重共享的迭代/递归结构：BRAID 用权重共享 GRU 迭代图神经网络求解均衡，RecursiveGPT 用共享 Transformer 块递归应用。但二者共享的只是“权重共享迭代”这一宽泛机制，具体算子、任务和训练方式完全不同，缺乏可辨识的具体机制共享，因此置信度低于 0.82。

## 2608.17981 → 2611.22426 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2608.17981|Recirculation]]
- 目标：[[Papers/2611.22426|InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers]]
- 理由：两文都涉及在 Transformer 中引入跨层/跨循环的激活复用，但再循环是免训练推理期跨深度泄漏，InfuseLoop 是训练期跨轨迹聚合以稳定并行循环，研究问题不同，仅主题相近。

## 2608.23725 → 2612.14418 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 目标：[[Papers/2612.14418|RAM-i-DEQ: Physics-Informed Warm-Starting of Deep Equilibrium Models for Accelerated MRI Reconstruction]]
- 理由：两文都涉及 DEQ 的隐式微分/不动点求解，但前者关注近奇异 Jacobian 导致的伴随放大与梯度控制，后者关注用预训练 RAM 热启动加速 MRI 重建的不动点求解，问题不同，仅共享 DEQ 框架。

## 2609.01924 → 2610.22075 · `applies_to` · 0.50

- 来源：[[Papers/2609.01924|Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：2609.01924 的 Jacobian lens 分析对象是 Ouro 与 Huginn 等循环语言模型，而 2610.22075 将循环架构改造应用于视觉语言模型（TinyLLaVA-1.4B 剪枝后循环）。前者提供的是对循环模型内部工作区的分析工具与发现，后者是循环架构在 VLM 上的应用。但 2610.22075 并未引用或使用 2609.01924 的 lens 方法，二者仅共享“循环 Transformer”这一宽泛背景，证据不足以支持高置信度的 applies_to 关系。

## 2609.03181 → 2609.06746 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.03181|Jina-OCR-v1: Efficient Document Parsing with Speculative Decoding and Dense Verifiable Rewards]]
- 目标：[[Papers/2609.06746|Reason Through the Latent! Making Latent Visual Reasoning Necessary]]
- 理由：两文都采用“共享参数循环层反复重读固定输入”的循环深度机制：Jina-OCR-v1 的 FastMTP 草稿块递归应用，CVRR 用共享解码层反复重读持久视觉证据。但前者是投机解码草稿头，后者是潜在视觉推理的因果路径设计，任务与目的不同，且无互相引用，机制相似性偏宽泛。

## 2609.03181 → 2609.27032 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.03181|Jina-OCR-v1: Efficient Document Parsing with Speculative Decoding and Dense Verifiable Rewards]]
- 目标：[[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]
- 理由：两文都使用“共享局部更新反复迭代”的循环计算结构：Jina-OCR-v1 的 FastMTP 草稿块递归应用，LexLattice 的二维 NCA 用同一局部更新执行 T=8 步。但一个是投机解码草稿头，一个是文档摘要证据整合器，任务、目标与机制细节差异显著，且无互相引用，只能算弱机制相似。

## 2609.03807 → 2611.22426 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.03807|Free Pause Tokens]]
- 目标：[[Papers/2611.22426|InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers]]
- 理由：两文都涉及在共享权重下增加每位置额外计算以提升预测质量，但前者是并行预测流/免费暂停token，后者是并行循环Transformer的跨轨迹状态聚合，问题与机制均不同，仅弱相关。

## 2609.03807 → 2609.23033 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.03807|Free Pause Tokens]]
- 目标：[[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]
- 理由：两篇都围绕“额外前向/循环计算成本”这一瓶颈：free pause 压缩 SPS 的第二遍前向开销，WFD 则通过波前批量执行减少循环模型每 token 的串行递归调用。但任务目标（预训练质量 vs 解码加速）和机制不同，且无互相引用证据，属弱相关。

## 2609.03807 → 2609.34538 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.03807|Free Pause Tokens]]
- 目标：[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 理由：free pause 关注多遍前向/额外计算带来的训练与推理开销，DAS 关注循环 Transformer 每 token 需多次串行循环导致的解码延迟；两者都试图在不增加额外深度的前提下复用已有表示。但研究问题与机制差异明显，且无互相引用或直接对比证据，只能算弱相关。

## 2609.06746 → 2610.08830 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.06746|Reason Through the Latent! Making Latent Visual Reasoning Necessary]]
- 目标：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 理由：两篇都在多模态大模型上使用循环/递归结构，并都关注循环计算带来的效率与表示利用问题：CVRR 强调潜在状态必须成为唯一图像条件路径，MoR-MLLM 强调按 token 自适应分配递归深度以降低计算。但研究问题（因果路径必要性 vs 计算稀疏路由）与机制不同，无互相引用证据，属弱相关。

## 2609.06746 → 2610.22075 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.06746|Reason Through the Latent! Making Latent Visual Reasoning Necessary]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：CVRR 与 RR-VLM 都在预训练 VLM 上引入循环/递归计算以提升推理能力，并都面临循环带来的额外计算与 KV 缓存开销问题（CVRR 通过移除视觉行与多模态 KV 缓存控制成本，RR-VLM 指出每循环步保留独立 KV 缓存导致 2.55× 缓存）。但二者方法路线（因果路径设计 vs 剪枝再循环）与目标不同，无互相引用或直接对比证据，属弱相关。

## 2609.06746 → 2609.27032 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.06746|Reason Through the Latent! Making Latent Visual Reasoning Necessary]]
- 目标：[[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]
- 理由：两文都使用共享局部更新规则反复迭代（CVRR 的共享解码层循环 vs LexLattice 的二维 NCA 8 步共享局部更新），但一个是 VLM 潜在视觉推理，一个是法律摘要的格状细胞自动机，机制细节与目的差异显著，仅属宽泛的“循环局部更新”相似，不足以给出高置信关系。

## 2609.11801 → 2610.22796 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.11801|Thinking with Looped Flows]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都使用共享参数循环 Transformer 块来增加计算而不复制参数，但一篇聚焦流匹配去噪与推理期计算扩展，另一篇聚焦字节级语言建模中的因果潜工作区，机制细节差异大且无互相引用证据，只能给出低置信度的机制相似关系。

## 2609.11801 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.11801|Thinking with Looped Flows]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇论文都采用共享参数循环/递归块来增加有效深度，但一篇用于推理任务的流匹配去噪器，另一篇用于视觉 Transformer 的 token 级动态递归，机制细节与目标差异较大，且无互相引用证据，只能给出低置信度的机制相似关系。

## 2609.13640 → 2610.14982 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：FlowTSFM 关注循环深度中中间状态缺乏显式监督与结构化角色，premature flood 论文关注循环推理器在训练深度之外隐藏状态漂移导致过早宣布可达；两者都指向“循环/共享深度中隐藏状态在训练范围外行为不可控”这一瓶颈，但任务、领域与机制证据差异很大，只能算弱相关。

## 2609.13899 → 2609.24042 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.13899|URCHIN: A Horizontal Spiking Language Model for Data-Constrained Pretraining]]
- 目标：[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 理由：URCHIN的token内循环收敛到不动点，Q-DEQ用DEQ定点求解，二者都涉及定点迭代，但URCHIN是脉冲LIF动力学、Q-DEQ是iTransformer共享层加QUBO求解器，具体机制差异大，共享点偏宽泛。

## 2609.15932 → 2610.18174 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.15932|Recurrent Graph Neural Networks with Set-Based Aggregation]]
- 目标：[[Papers/2610.18174|Looped Reasoning Finishes Earlier Than You Think]]
- 理由：两文都关注循环/迭代动力学的收敛行为，但对象不同：前者研究循环 GNN 的固定点逻辑表达力，后者研究循环推理模型中慢振荡模式导致的收敛瓶颈。共享“迭代至收敛”这一宽泛关切，但具体瓶颈机制不同，证据间接，置信度低于 0.82。

## 2609.16485 → 2609.35274 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两文都讨论 DEQ/循环 GNN 的平衡存在性与求解器选择，但 2609.16485 追求证书化分支跟踪与多项式比特复杂度，2609.35274 则把多平衡点视为资源以表示集合值映射。问题方向相反（唯一/选定分支 vs. 多吸引子），不构成高度一致的研究问题。

## 2609.16665 → 2610.21594 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.16665|Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两篇论文都针对循环 Transformer 的推理效率/效用问题：前者分析额外循环更新为何可能降低参考答案支持，后者指出循环模型生成每个 token 仍需完成全部循环并反复访问权重导致解码延迟高。二者共享“循环深度带来额外计算但收益不确定”这一瓶颈，但前者关注效用诊断与步长缩放，后者关注推测解码加速，机制不同且无相互引用证据。

## 2609.19521 → 2611.19446 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.19521|LSTM-UT and Recurrent-Depth Transformers on Cellular Automata]]
- 目标：[[Papers/2611.19446|Architectures and KV Replay for Depth-Recurrent Language Models]]
- 理由：两文都涉及循环深度 Transformer 的状态/缓存管理，但前者关注历史可用性与记忆使用、深度外推，后者关注跨循环迭代的 KV 缓存共享与推理内存，研究问题不同。

## 2609.19521 → 2610.14982 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.19521|LSTM-UT and Recurrent-Depth Transformers on Cellular Automata]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两文都指出循环推理器在训练深度之外会失效：前者说固定状态被覆盖导致深度外推崩溃，后者说隐藏状态漂移导致过早宣布可达。但一个是元胞自动机深度外推，一个是 BFS 算法推理，机制与任务差异大，仅共享“循环状态在深步上不可靠”这一宽泛瓶颈，证据不足以给高置信度。

## 2609.19818 → universal-speech-transformer · `extends` · 0.50

- 来源：[[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：CoReLoop 在冻结的 SSL 语音编码器上做循环精炼，Universal Speech Transformer 把 UT 引入语音识别；两者都涉及语音 Transformer 的循环深度，但 CoReLoop 卡片未明确引用或沿用 Universal Speech Transformer，方向性引用证据不足，不能给高置信度。

## 2609.19934 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.19934|Beyond Depth Truncation: Controlled Evaluation of Depth Utilization in Recursive Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究循环/共享块 Transformer 的深度细化，但 DCP 审计深度截断评估指标，CAUSAL LATENT WORKSPACES 提出新的因果前缀摘要通路，研究问题不同，仅弱相关。

## 2609.19934 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.19934|Beyond Depth Truncation: Controlled Evaluation of Depth Utilization in Recursive Language Models]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都涉及递归/共享权重 Transformer 的深度利用，但 DCP 是评估协议审计，Edge-RecViT 是视觉高效架构设计，研究问题不一致，仅弱相关。

## 2609.20623 → 2609.37818 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]
- 目标：[[Papers/2609.37818|Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue]]
- 理由：两篇论文都在冻结骨干的接口处插入权重共享的循环模块做潜表示迭代精炼；但 PhGS 面向 3DGS 高斯参数、用逐高斯 MLP 加性更新，LoopSLM 面向语音语言模型、用复用解码器块加声学重锚定，具体机制与领域差异大，仅共享宽泛的循环精修思路。

## 2609.20623 → 2610.00368 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]
- 目标：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 理由：两篇论文都采用权重共享的循环单元对潜状态做迭代精炼，并引入学习到的停机/深度分配机制；但 PhGS 的循环精修是固定步数、面向高斯参数更新，DeepJEPA 的循环转移是带 continue head 的自适应深度，领域与具体机制差异显著，仅属宽泛相似。

## 2609.21108 → 2609.33306 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]]
- 目标：[[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]]
- 理由：两文都以权重共享的循环/迭代单元替代逐层独立参数来增加有效计算（IAR 共享残差网络 K 步修正 vs LoopTrack 共享 Transformer 块循环 K 次），但任务与具体设计差异大，属于宽泛的权重共享循环相似，置信度低于0.82。

## 2609.21108 → 2609.37905 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]]
- 目标：[[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]
- 理由：两文都采用权重共享的迭代/递归计算来精化输出（IAR 的共享残差网络 K 步修正 vs RECAP 的递归交互骨干），但目标与机制细节不同（动作提案精化 vs 多估计器方差缩减），共享机制不够有辨识度，置信度低于0.82。

## 2609.21605 → 2610.19552 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两文都使用权重共享的循环 Transformer 块作为核心机制，但具体机制差异明显：前者是跨 token 的潜在思考 token 与 KV 反馈，后者是线性注意力层隐式求解 DMD/EDMD 的测试时预测更新，共享的“循环 Transformer”过于宽泛，不足以构成有辨识度的同一机制。

## 2609.21870 → 2610.17877 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 目标：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 理由：两篇论文都涉及循环计算在超出训练深度后的行为：NCA 论文讨论 BPTT 多步训练的计算瓶颈与隐藏状态迁移，LoopREG 论文讨论循环块在训练深度之外的外推退化。二者共享“循环深度外推与训练视界”的瓶颈，但任务与机制不同，且无直接引用或对比证据，置信度低于 0.82。

## 2609.21870 → 2610.22796 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环/迭代计算中的隐藏状态组织与信息交换，但 NCA 论文关注细胞自动机的隐藏通道动力学与隐藏状态迁移，因果潜工作区论文关注循环 Transformer 中跨轮次的前缀摘要交换。二者共享“循环计算中隐藏状态如何承载与传递信息”的瓶颈，但没有直接引用或对比证据，置信度低于 0.82。

## 2609.22197 → 2610.18649 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.22197|Dissecting Hierarchical Reasoning Models: A Mechanistic Study]]
- 目标：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 理由：两文都研究递归推理模型在结构化推理任务（Sudoku 等）上的机制与训练，但前者是机制可解释性分析（探针/SAE 的因果地位），后者是训练机制移植（深监督、截断递归、演绎格）以提升参数效率，研究问题并不高度一致。

## 2609.25778 → 2610.11472 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.25778|Statistical Gains from Looped Estimation under Parameter Budgets]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两文都涉及循环/共享块 Transformer 的潜在迭代精炼，但一篇是统计风险理论，另一篇是代码推理的架构与效率实证，研究问题不一致，仅弱相关。

## 2609.25778 → 2610.14456 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.25778|Statistical Gains from Looped Estimation under Parameter Budgets]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究循环 Transformer 在训练深度之外继续展开的行为，但一篇是统计估计风险理论，另一篇是图连通性任务上的训练动力学与深度外推窗口，问题设定差异大，证据不足以给出高置信关系。

## 2609.27373 → 2610.22075 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.27373|Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇论文都涉及循环深度 Transformer 的推理效率，但 WISE 研究循环语言模型后期注意力路由复用，RR-VLM 研究视觉语言模型的剪枝后循环改造与恢复训练。二者共享循环深度这一背景，但研究问题、任务与目标均不同，不构成高度一致的问题。

## 2609.28809 → 2610.16427 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.28809|Stream Recursion Model (SRM)]]
- 目标：[[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]
- 理由：SRM 指出 HRM/TRM 增加流数量无法提升性能，GAR 则研究 TRM 失败轨迹中答案状态携带失败并重采样 y；两者都触及 TRM 类递归模型的失败/扩展瓶颈，但方法层面无直接沿用或对比证据。

## 2609.29755 → 2610.07559 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.29755|On Growth and Form, and Function: Reusable Regulatory Handles Control Phenotypic Variation]]
- 目标：[[Papers/2610.07559|TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity]]
- 理由：两文都采用低秩适配（LoRA）调制共享骨架，但应用对象与目的不同：前者用 LoRA 调制 NCA 的局部更新规则以控制表型，后者用任务门控调节循环 Transformer 的最终更新；共享机制是 LoRA 这一通用技术，缺乏辨识度且无互相引用，置信度低。

## 2609.29755 → 2610.15106 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.29755|On Growth and Form, and Function: Reusable Regulatory Handles Control Phenotypic Variation]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：两文都涉及低秩/参数高效适配与循环潜状态，但应用领域与具体机制不同：前者是 LoRA 调制 NCA 权重空间，后者是边 token 递归潜变量 Transformer 求解 CVRP。共享的只是“低秩/潜递归”宽泛概念，不足以构成有辨识度的同一机制。

## 2609.29768 → 2003.12039 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]
- 目标：[[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 理由：两文都研究“权重共享的循环单元在推理时被反复执行”这一机制：RAFT 的更新算子跨迭代共享权重并可应用 100+ 次，LoopTrack 的循环 Transformer 块跨循环共享参数；但领域（光流 vs TTS）与单元类型不同，且无相互引用，只能算弱机制相似。

## 2609.29812 → 2610.22075 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.29812|FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：FlashLoop 指出循环 Transformer 每次循环需缓存一套新 KV 状态导致缓存随深度增长；RR-VLM 也承认每个循环步保留独立 KV 缓存使其为基线 2.55×。两者共享循环深度带来的 KV 缓存瓶颈，但应用领域与解决方案不同。

## 2609.31360 → universal-speech-transformer · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.31360|Programs-of-Layers in LLMs through the Lens of Cortical Areas]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都涉及 Transformer 层/深度的动态路由或动态深度，但应用领域与核心问题差异很大：2609.31360 复现冻结 LLM 上的层程序搜索与路由器，universal-speech-transformer 在语音识别中引入逐时间步动态深度。仅“动态层/深度”这一宽泛相似不足以构成高置信度关系。

## 2609.31360 → 2610.00368 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.31360|Programs-of-Layers in LLMs through the Lens of Cortical Areas]]
- 目标：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 理由：两文都使用学习到的停机/继续头来按输入分配额外循环计算，但应用对象与形式差异大（LLM 层程序路由 vs JEPA 规划器转移内部深度），共享的 halting 思想较宽泛，不足以构成高置信度的同一机制关系。

## 2609.33144 → 2610.20951 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.33144|Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers]]
- 目标：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 理由：两篇都涉及循环 Transformer 的循环深度使用，但一篇是机制分析长度泛化，另一篇是把循环语言模型微调为按需深度的决策模型，研究问题差异较大，仅共享循环深度这一宽泛主题，不足以构成高度一致的研究问题。

## 2609.34218 → 2610.14456 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇都涉及循环 Transformer 在训练深度之外展开时的行为，但前者是 LoRA 适配训练规则，后者是理论刻画深度外推窗口，研究问题与证据层面差异较大，仅弱相关。

## 2609.34488 → universal-speech-transformer · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇都研究循环/共享深度架构中固定深度训练导致的深度特化与弹性深度问题，但领域不同（RL 策略 vs 语音识别），且无直接引用或对比证据，仅问题结构相似。

## 2609.34538 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都涉及循环 Transformer 的共享深度细化，但一篇研究解码加速（前缀读取深度），另一篇研究轮次间因果前缀摘要工作区以改善语言建模，研究问题不同，仅共享循环 Transformer 背景，置信度低于 0.82。

## 2609.35274 → 2610.18174 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 目标：[[Papers/2610.18174|Looped Reasoning Finishes Earlier Than You Think]]
- 理由：两篇论文都研究循环推理模型的收敛动力学：一篇关注多吸引子与集合值解，另一篇关注慢振荡模式与商空间收敛；但研究问题并不高度一致，前者是表示力与多解，后者是振荡瓶颈与停止准则，因此置信度较低。

## 2609.36108 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两篇都采用“单个共享 Transformer 块循环 + 学习式早退/深度分配”的机制，但 LoopICL 的退出门作用于行级表格表示，Edge-RecViT 的 EARR 作用于 token 级视觉表示，具体机制实现差异较大，且双方未互相引用，只能算宽泛的机制相似。

## 2609.36653 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.50

- 来源：[[Papers/2609.36653|Scheduling Recursive Reasoning in Looped Transformers]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两者都研究循环/递归 Transformer 中如何分配每步计算以提升效率，但 TAPS 关注推理时更新尺度调度，Edge-RecViT 关注 token 级动态递归深度与参数共享；问题层面仅共享“递归计算效率”这一宽泛主题，不构成高度一致的研究问题，置信度低于 0.82。

## 2609.37905 → 2610.10625 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]
- 目标：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 理由：两篇都涉及循环/递归深度计算（RECAP 的递归路由、SafeBridge 的循环深度安全对齐），但研究问题与机制细节差异很大，仅共享“循环深度”这一宽泛概念，证据不足以支持高置信度关系。

## 2609.39277 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.39277|A Tilted Bowl Is Not a Slippery Slope: Compressing Looped Models]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两者都使用权重共享的递归/循环 Transformer 与动态深度分配，但具体机制不同：前者是量化循环模型的停机+收尾，后者是 token 级边缘感知排序器分配递归深度。共享的“递归+动态深度”较宽泛，未达到高置信。

## 2609.39892 → 2610.14982 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇都涉及循环推理器在训练深度之外继续迭代时的失败/退化问题，但前者是循环 Transformer 的机制分析，后者是神经算法推理器在深图上的 premature flood，任务与模型差异大，仅共享“循环外推退化”这一宽泛瓶颈，故低于 0.82。

## 2609.39967 → 2610.09013 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 目标：[[Papers/2610.09013|Enabling Dynamic Computation in Looped LMs]]
- 理由：两文都涉及循环 Transformer 的早退/动态深度，但 2609 用 ACT 且主评测关闭自适应停机，2610 用 Ragged KV 与全局先验实现真正早退，机制不同且无互相引用。

## 2609.39967 → 2610.20951 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 目标：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 理由：两文都基于循环 Transformer 加自适应停机/深度分配，但 2609 用 ACT 与嵌套循环，2610 用一致性停止器与指针头，机制细节不同且无互相引用，只能算主题相近。

## 2609.39967 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都采用共享参数递归 Transformer 块加动态深度分配，但具体机制不同（ACT 嵌套循环 vs EARR token 级深度排序），且无互相引用，属于宽泛相似而非可辨识的同一机制。

## 2609.40305 → 2610.23036 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2609.40305|Looped Diffusion Transformer]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两文都研究循环 Transformer 的深监督/中间循环监督与循环位置设计，但 2609 面向文生图 MMDiT，2610 面向语言模型并系统拆解 prelude–loop–coda 拓扑，具体机制与目标不同且无互相引用。

## 2610.00541 → 2610.21594 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.00541|Random Recursive Models]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两者都关注循环 Transformer 的推理效率与深度复用，但 RRM 关注随机层采样与测试时深度扩展，LoopAhead 关注循环模型解码加速与推测解码，研究问题不同，仅属宽泛主题相关。

## 2610.00541 → 2610.22075 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.00541|Random Recursive Models]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两者都涉及循环/递归 Transformer 的参数共享与深度复用，但 RRM 研究随机层采样与推理期深度扩展，RR-VLM 研究对预训练 VLM 剪枝后循环改造，问题设定差异较大，仅属宽泛主题相关。

## 2610.00673 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都使用共享隐藏层递归 Transformer 与 token 级动态深度分配，但 2610.00673 的转换配方默认全共享且逐步骤 LoRA 可选，Edge-RecViT 则依赖 EARR 与 DU-loss 做 token 级深度并只共享中间层；机制相似但具体实现与正则化差异大，且无相互引用，置信度低于 0.82。

## 2610.01153 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两者都研究循环 Transformer 中共享块跨轮次的信息传递与稳定化，但 LOOM 关注 MoE 循环的方差与路由坍缩，工作区论文关注因果前缀摘要通路，研究问题差异较大，仅属宽泛主题相关。

## 2610.02185 → 2610.22075 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.02185|Decoding Looped Transformers Better for (Almost) Free]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇都研究循环 Transformer 的推理效率与循环次数利用：LoopCD 通过对比解码允许减半循环次数并节省 FLOPs；2610.22075 通过剪枝再循环改造 VLM 以降低参数。二者都涉及“用更少循环/参数达到或超过基线”，但任务（语言解码 vs 视觉语言模型改造）与方法差异大，且无相互引用证据，置信度低于 0.82。

## 2610.02185 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.02185|Decoding Looped Transformers Better for (Almost) Free]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇都关注循环 Transformer 中跨迭代状态的组织与利用：LoopCD 把早期迭代状态作为弱参考引导最终预测；2610.22796 引入因果潜工作区在共享深度细化中传递前缀摘要。二者都涉及“迭代间状态如何被读取/利用”，但一个用于解码引导、一个用于架构内信息通路，问题并不高度一致，且无相互引用证据，置信度低于 0.82。

## 2610.02383 → 2611.28808 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.02383|The Surprising Effectiveness of Shared Memory in Looped Transformers]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两文都研究循环 Transformer 的记忆/检索行为，但前者关注 KV 缓存共享与内存效率，后者关注存储事实在循环深度上的可读性与因果作用，问题并不高度一致。

## 2610.04198 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.04198|ALoDLM: Adaptively Looped Diffusion Language Models]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇都关注循环/递归深度带来的训练与推理成本，并试图用自适应深度或端点近似削减成本；但一篇针对扩散语言模型的 token 级退出，另一篇针对循环语言模型的不动点与 KV/预填充/RL 成本，问题并不高度一致，证据间接。

## 2610.04198 → 2610.23353 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.04198|ALoDLM: Adaptively Looped Diffusion Language Models]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两篇都在 Transformer 中引入共享循环核心并配合自适应停止/退出，但 ALoDLM 是扩散语言模型中逐 token 的隐状态精炼与 ExitGate 停机，RTSM 是时间序列分类中单状态权重共享精化与正确性停止头，具体机制与任务差异较大。

## 2610.05109 → 2610.14594 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 目标：[[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 理由：两篇都用参数共享的循环模块加自适应深度/早退来按输入难度分配计算，但 LoopMoEVR 是视频复原中的循环 MoE 与退化条件低秩嵌入，SpikCTU 是脉冲网络中的共享连续思考单元与置信度早退，具体机制差异明显。

## 2610.05109 → 2610.23302 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：两篇都采用权重共享的递归精化与训练期自适应停机（ACT 思想），但 LoopMoEVR 是视频复原的循环 MoE，Spatial-TRM 是冻结视觉语言特征上的两状态 TRM 精化，具体机制与任务差异大，仅共享宽泛的递归精化框架。

## 2610.05265 → 2610.22075 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.05265|Loopy: Low-Bit Quantization Framework for Looped Language Models]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：LOOPY 研究循环语言模型的低比特量化部署，目标论文研究视觉语言模型的剪枝后循环改造；两者都涉及循环/共享层的高效部署，但问题设定（量化 vs 剪枝改造）与模态不同，不构成高度一致的研究问题。

## 2610.07559 → 2610.14456 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.07559|TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究共享块循环 Transformer 在固定深度训练后于测试时改变循环次数的行为，但 TAFFY 用任务门控调节最终更新且不改变步数，2610.14456 分析线性注意力循环块在更深测试深度展开的外推窗口，具体机制与理论设定不同，仅共享宽泛循环框架。

## 2610.07559 → 2610.22796 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.07559|TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都采用“共享 Transformer 块跨轮重复应用”的循环机制，但 TAFFY 用支持集统计量门控最终更新、CAUSAL LATENT WORKSPACES 用门控前缀写入与内容寻址槽读取，具体机制不同；仅共享宽泛的循环 Transformer 框架，不足以构成有辨识度的同一机制，故置信度低。

## 2610.07730 → 2610.14982 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2610.07730|SanSi: A Looped Typed Decision Model for System 1.5 Thinking]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇论文都关注循环/迭代推理器在训练深度之外继续运行时的失效问题：SanSi 指出后层会把正确预测变成错误并测试停止规则，premature flood 论文指出循环推理器在深图上过早宣布可达。但两者任务（类型化决策 vs BFS 算法推理）与机制（Transformer 循环 vs GRU 消息传递）差异大，且无互相引用，证据间接，置信度低于 0.82。

## 2610.08518 → 2610.11472 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2610.08518|2D Spatial Reasoning with Adaptive Neural Cellular Automata]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两文都采用循环/迭代精炼的共享计算结构：aNCA 在多次迭代中复用同一更新规则并自适应感受野，LLoCoT 用权重共享的循环 Transformer 对固定潜在工作区做并行迭代精炼。但任务（2D 网格空间推理 vs 代码生成潜在推理）、机制（可变形卷积 NCA vs 潜在槽位循环精炼）与目标（可解释空间推理 vs 降低串行延迟）均不同，双方卡片无互相引用，只能算弱相关。

## 2610.08518 → 2610.14456 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2610.08518|2D Spatial Reasoning with Adaptive Neural Cellular Automata]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都研究循环/迭代结构在训练深度之外继续展开时的行为：aNCA 通过随机采样展开步数与样本池增强长 rollout 稳定性，而该理论论文刻画循环 Transformer 在固定深度 K 训练后向更深 T 外推的有限窗口。但任务（2D 网格空间推理 vs 全对图连通性）、模型（可变形卷积 NCA vs 线性注意力循环块）与结论层次（经验训练技巧 vs 理论保证）差异很大，双方卡片无互相引用，只能视为弱相关。

## 2610.08830 → 2610.21323 · `shares_bottleneck` · 0.50

- 来源：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 目标：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 理由：两文都把循环/递归结构引入预训练模型以按输入复杂度分配计算：MoR-MLLM 用逐 token 自适应递归深度替代静态深度，AdaLoop 在冻结视觉编码器上循环复用层并配合答案稳定性停止。但模态（多模态 LLM vs 视觉编码器）、路由机制（专家选择路由 vs 问题条件化 AdaLN）与任务（视觉语言基准 vs 程序化视觉推理）不同，双方卡片无互相引用，只能算弱相关。

## 2610.10381 → 2610.22075 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.10381|ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两文都涉及循环 Transformer 的推理成本，但一篇解决 KV 缓存内存/量化，一篇做 VLM 剪枝后循环改造，研究问题不同；且 2610.22075 指出循环步保留独立 KV 缓存，与 2610.10381 的压缩目标相关但非同一问题，证据不足以高置信。

## 2610.10381 → 2610.23036 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.10381|ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两文都研究循环语言模型，但一篇解决 KV 缓存内存瓶颈，一篇做架构设计轴归因，研究问题不同；仅共享循环 LM 这一宽泛主题，不足以构成高置信关系。

## 2610.10623 → 2610.14456 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.10623|Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 在训练深度之外继续循环时的行为：LoopOPD 关注中间循环的监督与跨循环增益；深度外推理论论文关注训练深度 K 的块在测试深度 T>K 展开时的有限成功窗口。二者共享“循环深度扩展是否/何时有益”的问题，但一个偏后训练方法、一个偏理论刻画，且卡片无相互引用，故置信度低于 0.82。

## 2610.10623 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.10623|Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都研究循环 Transformer 中“跨循环/跨轮次如何组织与传递状态”的问题：LoopOPD 关注中间循环缺少稠密监督、终端循环独占奖励信用；因果潜工作区关注连续轮次之间缺少专门状态供位置交换因果前缀摘要。二者同属循环 Transformer 的状态传递与利用主题，但具体研究问题（后训练监督 vs 架构内信息通路）并不高度一致，且卡片无相互引用，故置信度低于 0.82。

## 2610.10996 → 2610.15106 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：两篇都关注循环/潜递归推理器在深度增加时的稳定性与信息保留，但 ImR 针对潜状态不收敛导致预测不稳定，RELAGRAM 针对路由中只传递解导致潜信息丢失，研究问题并不高度一致，仅弱相关。

## 2610.10996 → 2610.23036 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两文都研究循环/循环语言模型在增加循环深度时的稳定性与设计问题，但 ImR 聚焦预测在非不动点潜动力学下的稳定性，2610.23036 聚焦循环架构三轴（包络、输入注入、状态组织）的受控归因，研究问题并不高度一致，故置信度低。

## 2610.11472 → 1909.11942 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 目标：[[Papers/1909.11942|ALBERT: A Lite BERT for Self-supervised Learning of Language Representations]]
- 理由：LLoCoT 使用权重共享的循环 Transformer 块，ALBERT 使用跨层参数共享，二者共享“共享 Transformer 参数”这一机制，但具体实现与目的差异大（潜在推理工作区 vs 预训练参数压缩），且 LLoCoT 未引用 ALBERT，证据不足以给出高置信度。

## 2610.11472 → 2610.22796 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇都用权重共享的循环 Transformer 对一组潜在槽/工作区做迭代精炼，但 LLoCoT 用均值反馈精炼固定潜在工作区，CAUSAL LATENT WORKSPACES 用门控前缀写入与内容寻址读取，具体机制差异较大，仅共享宽泛的循环工作区思想。

## 2610.11570 → 2610.23036 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两文都研究循环 Transformer 的跨循环状态组织与深层循环退化问题，但 InfiLoop 聚焦 carry-last 导致的 latent overthinking 与状态聚合，2610.23036 聚焦循环架构三轴的受控归因，研究问题不完全一致，置信度低。

## 2610.12448 → polymorphic-universal-transformer · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.12448|One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两篇都关注循环/共享参数 Transformer 中深度相关计算与表示退化问题：reViT 追问单循环块能否替代深度堆叠并保留深度相关计算；PUT 关注 UT 的表示秩坍缩与计算分布偏斜。但二者任务域（视觉 vs 语言）与具体问题表述差异较大，仅属同一主题下的弱相关。

## 2610.12582 → 2610.19552 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.12582|One Model to Loop Them All: Elastic Latent Recurrence for Language Models]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两文都使用循环/重复应用共享 Transformer 块这一宽泛机制，但 ELR 的具体机制是自适应 delta 更新、混合深度训练与循环条件化，TTF 的具体机制是线性注意力隐式求解 DMD/EDMD 与显式快速权重内循环。共享机制不够有辨识度，故置信度低于 0.82。

## 2610.13041 → 2610.41720 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.13041|RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models]]
- 目标：[[Papers/2610.41720|UpLoop: Training Looped Transformers via Upcycling at No Extra Pretraining Compute]]
- 理由：两文都涉及循环深度语言模型，但 RAMP 关注循环深度 prefill 的量化精度分配与推理加速，UpLoop 关注等 FLOP 预算下训练循环 Transformer。研究问题并不高度一致，仅共享循环模型背景。

## 2610.13041 → 2610.23036 · `applies_to` · 0.50

- 来源：[[Papers/2610.13041|RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：RAMP 的量化精度调度实验直接以 Huginn-0125 这一循环深度语言模型为对象，而 2610.23036 系统研究 Huginn 式 prelude–loop–coda 循环架构的设计轴；RAMP 可视为把推理加速方法应用于该架构族，但两篇卡片均未明确引用对方或建立直接方法依赖，证据间接，故置信度低于 0.82。

## 2610.13660 → 2610.16427 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.13660|Pretraining and Test-Time Training Budgets Matter for ARC: A Controlled Study of VARC and TRM]]
- 目标：[[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]
- 理由：两文都以 TRM 的测试时行为为对象，但问题不同：前者比较预训练与 TTT 预算对 VARC/TRM 的影响，后者研究失败状态在 y 还是 z 中、以及重试应加深还是重启。共享 TRM 与测试时算力主题，但研究问题不一致。

## 2610.14252 → 2610.19552 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两篇都采用 prelude–循环块–coda 的循环深度架构，但固定优先训练研究训练深度调度，TTF 研究循环线性注意力与 DMD 的等价及测试时预测，具体机制差异大，仅共享宽泛架构。

## 2610.14456 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都涉及循环 Transformer 在训练深度之外展开时的行为，但研究问题不同：前者从理论上刻画冻结块在更深测试深度上的外推窗口，后者提出因果潜工作区以改善字节级语言建模。同属循环 Transformer 主题，但研究问题并不高度一致，因此置信度低于 0.82。

## 2610.15218 → 2610.19552 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.15218|Running Fewer Loops Removes Refusal Behaviour in Recurrent-Depth Language Models]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两篇都涉及循环深度模型随循环数增加的行为变化，但一篇是安全对齐实证，另一篇是动力系统预测的理论框架，研究问题差异大，仅属宽泛主题相关。

## 2610.16368 → 2610.22075 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.16368|LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两文都涉及循环 Transformer 的高效部署，但 LoopQuant 解决低比特量化下的跨循环分布与误差传播，RR-VLM 解决视觉语言模型剪枝后循环改造与恢复训练，研究问题差异大，仅共享循环架构背景，置信度低于 0.82。

## 2610.16427 → openreview-chaingpt · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两文都关注递归/循环推理模型在测试时或推理时的计算分配，但 GAR 研究 TRM 失败轨迹中答案状态重采样与重试预算，ChainGPT 研究层内多子步与层间循环深度的架构设计，研究问题不一致，置信度低于 0.82。

## 2610.18127 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.18127|Monitoring latent reasoning in looped language models]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都涉及循环复用同一 Transformer 块，但前者是分析循环 LM 的机制可解释性，后者是视觉 Transformer 的 token 级动态递归深度分配，具体机制差异大，共享的只是宽泛的循环复用概念，不足以构成有辨识度的共享机制。

## 2610.18649 → 2610.26666 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.18649|Tiny Recursive Message Passing]]
- 目标：[[Papers/2610.26666|Nested Shared-Operator Recursion on ARC-AGI-1: An Empirical Study of HRM, TRM and URM]]
- 理由：两文都研究权重共享递归模型的训练与推理组织（截断递归、深监督、自适应停机等），但前者聚焦消息传递网络在结构化推理上的参数效率与长度泛化，后者聚焦 HRM/TRM/URM 中嵌套共享算子是否带来预测优势，研究问题并不高度一致，证据不足以达到高置信。

## 2610.19220 → 2609.40305 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.19220|Riding the Fixed-Point Curve: Image Classification in the Continuous Thought Machine]]
- 目标：[[Papers/2609.40305|Looped Diffusion Transformer]]
- 理由：两篇论文都研究循环/迭代计算中的固定点或迭代精炼行为，但一篇是 CTM 的动力学分析，另一篇是扩散 Transformer 的循环深度设计，机制层面并不共享可辨识的具体模块，且无直接引用证据，置信度低。

## 2610.19552 → 2610.23036 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两文都研究循环深度/权重共享循环 Transformer 的设计与行为，但研究问题不同：TTF 关注动力系统上下文预测与 DMD 等价，Part I 关注循环语言模型三轴设计的受控归因。仅同属循环模型主题，不构成高度一致的研究问题，置信度低于 0.82。

## 2610.19768 → 2610.22796 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都研究循环 Transformer 中跨轮次的信息保持与交换，但前者关注过度思考下计算/保持/复用的区分，后者提出因果潜工作区改善字节级语言建模；研究问题不完全一致，证据间接，置信度低于 0.82。

## 2610.19768 → towards-looped-models-done-right-part-ii · `shares_bottleneck` · 0.50

- 来源：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都处理循环模型在额外循环下的状态稳定性/不动点问题，但前者用冻结干预诊断保持与复用，后者用不动点塑造与截断反传削减成本；目标与机制不同，仅共享“循环状态是否可复用”这一瓶颈，证据间接，置信度低于 0.82。

## 2610.19975 → 2609.11516 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 目标：[[Papers/2609.11516|LoopVAE: Recurrent Depth Across Scales for Visual Tokenization]]
- 理由：两文都采用权重共享的循环核心，但 LatentLoop 的机制是循环 MoE 中第一次访问在压缩序列上计算、第二次全分辨率并转投宽度，LoopVAE 是跨空间尺度与循环步共享四块核心，具体机制差异大，仅共享宽泛的循环复用概念。

## 2610.20951 → polymorphic-universal-transformer · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：两篇论文都关注循环/递归 Transformer 的深度扩展与计算分配问题，但 LEV 聚焦决策模型的多深度读出与按需停止，PUT 聚焦表示秩坍缩与深度稀疏调度，研究问题并不高度一致，且双方证据未互相引用，置信度低于 0.82。

## 2610.21594 → 2610.23036 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 目标：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 理由：两篇论文都研究循环语言模型的效率与设计，但 LoopAhead 聚焦解码吞吐加速（前瞻草稿与反馈调度），目标论文聚焦循环拓扑、输入注入与循环状态设计的受控归因，研究问题并不高度一致，且双方证据未互相引用，置信度低于 0.82。

## 2610.21594 → universal-speech-transformer · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都关注循环 Transformer 的推理效率问题，但具体问题不同：LoopAhead 解决循环语言模型解码延迟高的问题，Universal Speech Transformer 解决语音识别中固定深度缺乏循环归纳偏置与深度调参的问题。同属循环 Transformer 效率主题但研究问题不一致，置信度低于 0.82。

## 2610.22075 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两者都涉及循环语言/视觉语言模型的深度循环，但 RR-VLM 关注 VLM 剪枝后循环改造与 VQA 性能，后者关注循环语言模型的不动点与训练/推理成本削减，研究问题不一致，仅主题相关，置信度低于 0.82。

## 2610.22075 → 1511.04491 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 目标：[[Papers/1511.04491|Deeply-Recursive Convolutional Network for Image Super-Resolution]]
- 理由：两者都用共享权重的循环块加输入注入/适配器来加深有效深度而不增加存储参数，但一个是VLM剪枝后循环，一个是超分辨率卷积递归，且无引用关系，机制相似但证据间接。

## 2610.22075 → 2106.04537 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 目标：[[Papers/2106.04537|Can You Learn an Algorithm? Generalizing from Easy to Hard Problems with Recurrent Networks]]
- 理由：两文都通过循环执行共享层块来增加有效深度，但 2610.22075 是剪枝后循环 VLM 并带线性适配器注入，2106.04537 是卷积残差循环网络；机制相似性较宽泛，置信度低于 0.82。

## 2610.22796 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都采用共享/递归 Transformer 块作为核心机制，但 2610.22796 的辨识性机制是因果潜工作区（门控前缀写入与内容寻址读取），Edge-RecViT 是边缘感知动态深度分配，二者共享的仅是宽泛的“共享块递归”，不满足有辨识度具体机制的要求。

## 2610.23302 → openreview-chaingpt · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 目标：[[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]
- 理由：两文都采用权重共享的循环/递归深度与自适应停机来在潜在空间反复精化表示，但 Spatial-TRM 的递归来自 TRM 双状态精化，ChainGPT 的递归深度与 RWKV-Product 子步更新是独立设计，且无相互引用或对比证据；共享机制较宽泛，置信度低于 0.82。

## 2610.23353 → towards-looped-models-done-right-part-ii · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两文都研究循环/递归模型的深度与推理预算，并涉及学习式停机或深度先验，但 RTSM 的停机来自 TRM 配方，Looped Models 的学习深度先验与不动点塑造是独立设计；无相互引用或对比证据，共享机制较宽泛，置信度低于 0.82。

## 2610.35544 → 2612.03418 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.35544|StateLoop: Persistent State for Looped Transformers]]
- 目标：[[Papers/2612.03418|LoopD: Diffusion Drafting for Looped Language Models]]
- 理由：两文都涉及循环 Transformer 的迭代状态与循环深度利用，但 StateLoop 关注跨迭代持久状态以提升困惑度，LoopD 关注循环模型解码延迟与无损自推测解码，研究问题不同，仅属同一主题。

## 2610.41825 → 2612.04683 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2610.41825|Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn]]
- 目标：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 理由：两文都研究循环语言模型（Ouro/Huginn）的循环深度与KV缓存问题，但前者关注KV量化误差与比特分配，后者关注最后一轮循环分支以替代增加循环，研究问题不同，仅同属循环语言模型主题。

## 2611.05234 → 2609.11801 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2611.05234|ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals]]
- 目标：[[Papers/2609.11801|Thinking with Looped Flows]]
- 理由：两篇都研究循环 Transformer 的循环深度利用与推理期计算扩展，但 ARLoop 关注残差聚合设计，looped flows 关注局部去噪训练与概率流耦合，问题并不高度一致，证据不足以支持高置信度关系。

## 2611.16265 → 2605.16343 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2611.16265|Rectified Looped Transformer]]
- 目标：[[Papers/2605.16343|LoopQ: Quantization for Recursive Transformers]]
- 理由：两文都研究循环语言模型的循环深度行为，但RLT关注状态反馈稳定性，LoopQ关注后训练量化，问题不一致。

## 2611.25369 → 2612.07682 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2611.25369|Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models]]
- 目标：[[Papers/2612.07682|Loop2Vec: Depth-Recurrent LLMs as Reasoning Retrievers]]
- 理由：两文都涉及深度循环LLM，但前者研究循环视觉语言模型的KV缓存压缩，后者研究将循环LLM转换为稠密检索器，研究问题不同，仅共享“循环LLM”这一宽泛主题，不足以构成同一问题。

## 2611.28774 → 2610.10996 · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2611.28774|R2WM: Recursive Reasoning Wireless Model for Long-Horizon mmWave Beam Prediction]]
- 目标：[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 理由：两文都使用共享循环块反复更新隐状态，但R2WM是因果注意力骨干的波束预测，ImR是不变测度下的预测头期望，具体机制不同，不足以判定共享有辨识度的机制。

## 2611.31154 → 2611.34923 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2611.31154|Attention Latent Feedback]]
- 目标：[[Papers/2611.34923|Mixture-of-Loops Transformer]]
- 理由：ALF 关注跨位置读取前一 token 更深层表示以改善自回归解码，MoLT 关注循环 Transformer 中相邻循环间传递什么（残差 vs KV）并实现单次遍历解码；两者都涉及跨深度/跨位置信息复用，但研究问题并不高度一致，故低置信度。

## 2611.34276 → 2612.10105 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2611.34276|Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation]]
- 目标：[[Papers/2612.10105|GALA: Global Amortized Latent Attention for KV Cache Compression]]
- 理由：两文都研究循环 MoE 语言模型，但前者关注等参数等 FLOP 下循环结构配置与专家池再分配，后者关注循环 MoE 的 KV 缓存压缩与冻结专家改造。研究问题不同，仅共享循环 MoE 骨干背景。

## 2611.34923 → 2612.09015 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2611.34923|Mixture-of-Loops Transformer]]
- 目标：[[Papers/2612.09015|JELLO: Learning to Loop Diffusion Transformers for Reward Alignment]]
- 理由：两文都涉及循环Transformer/循环块的计算分配与效率，但前者研究跨循环KV记忆与单次遍历解码，后者研究预训练扩散Transformer的循环调度与奖励对齐，问题并不高度一致。

## 2611.36567 → 2106.04537 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 目标：[[Papers/2106.04537|Can You Learn an Algorithm? Generalizing from Easy to Hard Problems with Recurrent Networks]]
- 理由：两文都涉及循环网络在测试时改变迭代次数以换取计算，但前者关注循环Transformer的超参数迁移与残差缩放，后者关注简单到困难问题的逻辑外推，问题并不高度一致。

## 2611.37142 → 1909.11942 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2611.37142|Towards One-Loop Inference for Looped Language Models]]
- 目标：[[Papers/1909.11942|ALBERT: A Lite BERT for Self-supervised Learning of Language Representations]]
- 理由：两篇都涉及循环/共享参数 Transformer 的深度与计算效率，但 ALBERT 关注预训练参数压缩与通信开销，后者关注循环语言模型晚状态预测与串行循环加速，研究问题并不高度一致，证据不足。

## 2611.39471 → 2612.15632 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2611.39471|Intelligence per Iteration: Auditing the Cost of Looped Models on Edge Devices]]
- 目标：[[Papers/2612.15632|When Do Two Hops Suffice? Learning Reusable Composition in Looped Transformers]]
- 理由：两文都涉及循环模型，但前者审计边缘设备上的迭代能量与静默故障，后者研究浅层监督下循环Transformer的深度组合泛化，问题不一致。

## 2612.04683 → 2612.15632 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2612.04683|Loop Deeper or Branch Wider? Final-Loop Mixtures for Looped Language Models]]
- 目标：[[Papers/2612.15632|When Do Two Hops Suffice? Learning Reusable Composition in Looped Transformers]]
- 理由：两文都研究循环 Transformer 的额外计算分配问题，但前者在语言建模中比较“最后一轮分支”与“多加一轮循环”，后者研究浅层监督下等待状态漂移导致的长程组合泛化崩溃，问题并不高度一致。

## 2612.10865 → 2612.12889 · `addresses_same_problem` · 0.50

- 来源：[[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]
- 目标：[[Papers/2612.12889|Depth Is Not Enough: Compositional Generalization in Looped Transformers]]
- 理由：两篇都研究循环 Transformer 的迭代深度与泛化/外推，但前者是 3D 重建中的测试时迭代精化，后者是组合泛化中的语法推断，研究问题并不高度一致。

## 2612.12494 → recycler-hidden-state-recycling · `uses_same_mechanism` · 0.50

- 来源：[[Papers/2612.12494|Looped Foundation Transformer for Video Geometry]]
- 目标：[[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]
- 理由：两者都使用权重共享的循环 Transformer 块，但 LoFT 是在视频几何重建中迭代精化特征与相机状态，Recycler 是把上一 token 顶层隐藏状态经轻量适配器回收到下一 token 嵌入；具体机制与用途差异较大，仅“循环/权重共享”不足以构成有辨识度的共享机制。

## edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion → towards-looped-models-done-right-part-ii · `shares_bottleneck` · 0.50

- 来源：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都面对循环/递归模型随深度增加带来的成本问题，并都试图通过利用收敛/端点行为来削减成本；但一篇是视觉 token 级动态深度，另一篇是语言模型不动点与 KV 共享，机制与任务差异大，且无互相引用，只能算共享宽泛瓶颈。

## edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion → universal-speech-transformer · `uses_same_mechanism` · 0.50

- 来源：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都使用权重共享的递归 Transformer 与动态深度分配，但 Edge-RecViT 是 token 级边缘感知深度分配，Universal Speech Transformer 是逐时间步 ACT 停机。共享的“权重共享递归 + 动态深度”机制较宽泛，具体实现不同，且没有直接引用或对比证据，置信度低于 0.82。

## openreview-modr → polymorphic-universal-transformer · `uses_same_mechanism` · 0.50

- 来源：[[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 目标：[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]
- 理由：MoDr 与 PUT 都在递归/循环 Transformer 中引入条件稀疏路由与负载均衡，但 MoDr 用 LoRA 多分支硬门控，PUT 用条件稀疏子空间与深度稀疏调度，具体机制不同，仅共享宽泛的稀疏路由思想，不足以给高置信。

## 2101.00234 → 2610.17877 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2101.00234|Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers]]
- 目标：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 理由：两者都通过共享 Transformer 块参数来增加有效深度/减少参数，但 Subformer 是跨层共享的编码器-解码器生成模型，LoopREG 是扩散 Transformer 中的循环块，具体机制与任务差异较大，仅属宽泛的权重共享相似。

## 2204.08442 → 2609.35274 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：两文都涉及隐式/循环模型的定点行为，但源论文关注用 DEQ 替代有限步循环以提升光流效率与精度，目标论文关注多吸引子集合值表达力，研究问题差异较大，且目标论文未引用源论文，属弱相关。

## 2211.09961 → 2609.30277 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2211.09961|Path Independent Equilibrium Models Can Better Exploit Test-Time Computation]]
- 目标：[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 理由：两篇论文都涉及平衡模型/隐式 GNN 的不动点存在性、唯一性与收敛性，但来源关注路径无关性与向上泛化，目标关注在保留收敛保证下学习状态依赖的边变换。研究问题并不高度一致，仅共享隐式均衡这一主题，置信度低于0.82。

## 2409.15647 → 2608.09444 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：两篇都涉及循环 Transformer 的自适应步数推理，但前者研究长度泛化与步数依赖训练，后者研究循环 LM 的连续深度批处理调度，研究问题差异较大，仅共享“自适应计算步数”这一宽泛主题，证据不足以给出高置信关系。

## 2507.02199 → 2609.01343 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 目标：[[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 理由：两篇论文都涉及循环 Transformer 的有效深度与推理能力，但研究问题差异很大：2507.02199 探测潜在思维链是否存在，2609.01343 研究预算匹配下循环 MoE 的缩放定律。仅共享“循环 Transformer”这一宽泛主题，不构成高度一致的研究问题，置信度低于 0.82。

## 2601.10679 → 2610.23302 · `transfers_idea_from` · 0.45

- 来源：[[Papers/2601.10679|Are Your Reasoning Models Reasoning or Guessing? A Mechanistic Analysis of Hierarchical Reasoning Models]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：候选方向为 2601.10679 对 HRM 的机制分析（固定点违反、错误固定点、扰动扩展猜测）与 2610.23302 将 TRM 递归精化移植到空间预测。二者共享递归潜在状态精化与固定点/停机概念，但 2610.23302 明确引用的是 TRM 与 ACT，而非 2601.10679；2601.10679 也未引用 2610.23302。因此不存在明确的沿用或对比证据，仅概念层面弱相关，置信度低。

## 2602.10520 → 2605.20670 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2602.10520|Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models]]
- 目标：[[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 理由：两文都研究循环语言模型（LoopLM）的改进，但前者是强化学习信用分配目标（RLTT），后者是注意力机制替换以降低循环计算成本。研究问题差异较大，仅共享循环语言模型这一主题，证据不足以支持高置信关系。

## 2603.01914 → 2606.18208 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2603.01914|AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth]]
- 目标：[[Papers/2606.18208|Looped World Models]]
- 理由：两篇论文都采用循环 Transformer 加自适应早停/门控机制，但 AdaPonderLM 是 token 级 MLP 门控与持久掩码，LoopWM 是隐藏状态级退出门与谱稳定循环动力学。共享的只是宽泛的“循环+早停”框架，缺乏有辨识度的具体机制，故置信度低于 0.82。

## 2603.05234 → 2606.26488 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2603.05234|Recursive Inference Machines for Neural Reasoning]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：两篇论文都涉及递归推理模型（TRM/HRM），但研究问题不同：前者提出RIM框架统一形式化隐状态更新并引入重加权组件，后者研究递归推理模型在边缘设备压缩下的行为（量化误差在递归循环中累积）。同属递归推理模型主题，但问题设定差异较大，证据不足以支持高置信度关系。

## 2603.19714 → 2409.15647 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2603.19714|LoopRPT: Reinforcement Pre-Training for Looped Language Models]]
- 目标：[[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 理由：两文都涉及循环 Transformer 的自适应计算/步数分配，但 LoopRPT 关注强化预训练与潜在迭代信用分配，Looped Transformer 论文关注长度泛化与步数依赖训练，问题不完全一致。

## 2604.18839 → 2606.26488 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 目标：[[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 理由：DRM研究如何通过去噪递归训练提升循环Transformer在ARC-AGI上的推理性能，CDB研究递归推理模型在边缘设备压缩下的行为。两者都涉及递归推理模型（TRM家族），但前者关注训练方法和推理性能提升，后者关注压缩部署和量化误差累积。研究问题不同，不构成高度一致的研究问题。

## 2605.06609 → 2611.06206 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2605.06609|Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent]]
- 目标：[[Papers/2611.06206|Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining]]
- 理由：两文都研究循环Transformer，但前者是上下文逻辑回归的理论构造与训练保证，后者是BabyLM多模态预训练下循环深度对语法泛化的实证检验，研究问题差异较大。

## 2606.09357 → 2609.03181 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2606.09357|Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition]]
- 目标：[[Papers/2609.03181|Jina-OCR-v1: Efficient Document Parsing with Speculative Decoding and Dense Verifiable Rewards]]
- 理由：两文都涉及共享参数块的递归/重复应用，但 2609.03181 的 FastMTP 是投机解码草稿块的递归应用，与 2606.09357 的编码器层递归在机制目的与结构上差异较大，仅属宽泛的共享块递归相似。

## 2606.18023 → 2608.29376 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两文都研究循环/递归 Transformer 的循环次数或深度选择及其收益，但 2606.18023 是 7B 并行循环 Transformer 的循环数选择与可解释性诊断，2608.29376 是约 28M 递归模型在代码生成上的训练轨迹评估，任务、规模和评估框架差异大，仅共享“循环深度收益递减”这一宽泛主题，故置信度低。

## 2606.18206 → 2608.26556 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两文都关心循环Transformer的迭代停止/计算时间，但一篇提出固定点收敛停止机制，另一篇研究动力学相如何决定测试时计算缩放，研究问题不同，证据间接。

## 2606.24898 → 2610.14982 · `shares_bottleneck` · 0.45

- 来源：[[Papers/2606.24898|Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇论文都揭示循环推理器在训练分布外（更深/更大图）出现隐藏状态漂移或尺度失控的失效模式，但一篇是语言模型中的读出盲点，另一篇是图算法推理中的premature flood，机制与任务差异较大，仅共享“循环状态在分布外漂移”这一宽泛瓶颈。

## 2607.15456 → 2608.26973 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2607.15456|Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两文都处理循环权重共享Transformer，但前者解决解码时跨循环KV缓存压缩，后者解决有限数据预训练下解耦参数与计算。问题不同，仅共享循环架构背景，置信度低。

## 2607.20594 → 2610.14982 · `shares_bottleneck` · 0.45

- 来源：[[Papers/2607.20594|When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两文都涉及循环推理器在训练分布之外（更深/更大图）的失败或机制偏移：前者发现循环Transformer的机制由训练契约决定且尾部仪器无法预测泛化，后者发现神经算法推理器在深且稠密图上过早宣布可达。共享“训练分布外循环深度行为不可靠”这一瓶颈，但任务与模型族不同，证据间接，置信度低。

## 2608.09888 → 2611.29180 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 目标：[[Papers/2611.29180|loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning]]
- 理由：两者都采用权重共享的循环潜在迭代计算，但 BDH-CQ 是演示驱动的循环记忆与潜在工作空间推理，loopxDINO 是冻结 DINOv2 特征上的循环交叉注意力解码器；共享机制过于宽泛，不足以给出高置信关系。

## 2608.17981 → 2608.24136 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2608.17981|Recirculation]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：两者都是免训练的推理时干预，但机制不同：再循环是把深层激活泄漏回浅层，RoFB是把读出概率耦合注入潜在动力学。仅共享“推理时干预”这一宽泛框架，不构成有辨识度的具体机制共享，置信度低。

## 2608.18222 → 2608.26973 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 目标：[[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 理由：两篇论文都涉及循环/递归架构，但研究问题不同：前者研究循环深度推理器的有限时间动力学状态与深度安全条件，后者研究有限数据预训练下递归Transformer的架构设计。虽然都涉及递归架构，但前者关注推理时的动力学行为，后者关注预训练时的参数效率，研究问题并不高度一致。

## 2609.01924 → 2610.21594 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2609.01924|Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?]]
- 目标：[[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 理由：两篇论文都研究循环 Transformer 的推理特性，但问题不同：2609.01924 研究循环模型中工作区功能是否出现及其读写接口，2610.21594 研究循环模型解码延迟高的问题并提出推测解码加速方案。二者仅共享“循环 Transformer”这一宽泛主题，研究问题不高度一致，证据不足以支持高置信度关系。

## 2609.05988 → universal-speech-transformer · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.05988|DART: Distributional Adversarial Recurrent Training for Algorithm Learning]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都涉及循环推理/动态计算，但 DART 的机制是软目标分布加 WGAN critic 的对抗训练，Universal Speech Transformer 的机制是 ACT 逐时间步停机与共享层递归；二者没有共享有辨识度的具体机制，仅同属“循环/动态深度”宽泛主题。

## 2609.13688 → 2610.17877 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.13688|SONAR: A Structure-Consistent Neural Operator for Null-Space-Aware Sparse View CT Reconstruction]]
- 目标：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 理由：两篇论文都使用展开优化/共享循环结构来迭代精化表示，但一篇是稀疏视角 CT 重建中的零空间感知展开网络，另一篇是扩散 Transformer 中的共享循环块，机制细节与目标差异很大，且无互相引用证据，只能给出低置信度的机制相似关系。

## 2609.13899 → implicitly-defined-neural-networks-for-sequence-labeling · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.13899|URCHIN: A Horizontal Spiking Language Model for Data-Constrained Pretraining]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：URCHIN 的 token 内循环收敛到不动点，INN 也通过求解不动点方程获得序列隐藏状态；两者共享“以不动点/隐式方程定义状态”的机制，但 URCHIN 是脉冲 LIF 横向连接组，INN 是 GRU 变体的 Newton-Krylov 求解，具体机制差异大且无相互引用，证据偏弱。

## 2609.13920 → 2610.07559 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.13920|Finite-Time Node Separation in Recurrent Graph Neural Networks with Persistent Gaussian Perturbations]]
- 目标：[[Papers/2610.07559|TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity]]
- 理由：两文都涉及循环/迭代计算，但 2609.13920 研究的是带持续高斯扰动的循环 GNN 的有限时间表示分离理论，2610.07559 是表格基础模型中共享十二块 Transformer 的任务门控循环。共享的只是“循环”这一宽泛概念，缺乏可辨识的具体共享机制，置信度低。

## 2609.13920 → 2610.22796 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.13920|Finite-Time Node Separation in Recurrent Graph Neural Networks with Persistent Gaussian Perturbations]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都涉及循环/重复应用共享更新，但2609.13920是带持续高斯噪声的循环GNN过平滑分析，2610.22796是循环Transformer的因果潜工作区，具体机制不共享，仅主题上同属循环架构。

## 2609.15932 → 2610.07559 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.15932|Recurrent Graph Neural Networks with Set-Based Aggregation]]
- 目标：[[Papers/2610.07559|TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity]]
- 理由：两文都涉及循环/共享参数的消息传递或 Transformer 结构，但前者是集合聚合循环 GNN 的逻辑刻画，后者是表格基础模型中的任务门控循环 Transformer。共享“循环/共享参数”这一宽泛机制，缺乏有辨识度的具体机制重合，置信度低于 0.82。

## 2609.16485 → 2609.24042 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]]
- 目标：[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 理由：两文都涉及 DEQ 前向定点求解，但 2609.16485 研究证书化延拓与比特复杂度，2609.24042 研究把 Anderson 系数搜索改写为 QUBO 并做 W8A8 量化。共享“DEQ 求解器”这一宽泛背景，研究问题并不高度一致。

## 2609.17251 → 2610.08830 · `shares_bottleneck` · 0.45

- 来源：[[Papers/2609.17251|Persistent Recurrent Memory Between Transformer Layers - Improves Language Model Generalization]]
- 目标：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 理由：两篇论文都关注 Transformer 中跨深度信息传递与计算分配：前者指出标准 Transformer 缺少跨深度持久保存中间计算摘要的显式机制，后者指出固定递归深度无法按 token 语义复杂度分配计算。二者共享“深度方向的计算/信息通路需要更灵活机制”这一宽泛瓶颈，但前者是单向量持久记忆拓扑，后者是 MoR 逐 token 专家选择路由，机制差异大且无相互引用。

## 2609.19107 → 2610.19768 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2609.19107|How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents]]
- 目标：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 理由：两篇都研究循环 Transformer 的循环深度行为，但 2609.19107 关注缩放指数与计算最优训练，2610.19768 关注过度思考中计算、保持与复用的区分，研究问题不同，证据不足以支持强关系。

## 2609.19521 → 2610.11472 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.19521|LSTM-UT and Recurrent-Depth Transformers on Cellular Automata]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两文都使用循环/共享块 Transformer 并引入额外状态或工作区来承载跨轮信息，但具体机制不同：前者是 LSTM 门控单元状态，后者是固定槽位潜工作区加均值反馈。共享的只是“循环共享块”这一宽泛框架，不构成有辨识度的具体机制共享，置信度低。

## 2609.20623 → 2610.08830 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]
- 目标：[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 理由：两文都使用循环精修/递归模块，但具体机制不同：PhGS 是冻结骨干后的后处理循环精修高斯，MoR-MLLM 是共享递归块加逐 token 专家选择路由。仅宽泛相似，不满足有辨识度的具体机制共享，证据不足。

## 2609.22197 → 2610.18547 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2609.22197|Dissecting Hierarchical Reasoning Models: A Mechanistic Study]]
- 目标：[[Papers/2610.18547|Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners]]
- 理由：两文都涉及递归推理器（HRM/TRM）在推理任务上的行为，但前者是机制可解释性分析，后者是测试时输入条件搜索以跳出错误吸引子，研究问题不同，且无互相引用证据。

## 2609.22197 → 2610.23302 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.22197|Dissecting Hierarchical Reasoning Models: A Mechanistic Study]]
- 目标：[[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 理由：两文都涉及递归精化机制（HRM 的迭代精炼与 Spatial-TRM 的 TRM 潜在精化），但前者是对 HRM 的机制分析，后者是将 TRM 精化移植到空间预测，具体机制与任务差异大，共享的“迭代精炼”过于宽泛。

## 2609.27032 → 2003.12039 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]
- 目标：[[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 理由：LexLattice 的二维神经细胞自动机在 8 步中重复应用同一局部更新（共享参数），与 RAFT 的权重共享循环更新算子同属“共享参数反复迭代”的机制；但一个是格上局部消息传递、一个是光流 GRU 更新，具体机制差异明显，且无引用证据。

## 2609.29755 → 2610.14982 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.29755|On Growth and Form, and Function: Reusable Regulatory Handles Control Phenotypic Variation]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两文都涉及循环/迭代更新与隐藏状态，但前者是 NCA 权重空间的 LoRA 适配，后者是 BFS 神经算法推理器的隐藏状态漂移分析。共享的“循环状态”过于宽泛，缺乏具体机制对应。

## 2609.34218 → 2610.11472 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两篇都涉及循环 Transformer 的推理/适配，但前者是 LoRA 训练规则，后者是潜在工作区推理架构，问题不一致，仅共享循环 Transformer 背景。

## 2609.34538 → 2610.22075 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两文都涉及循环/深度循环模型，但一篇是循环 Transformer 的自推测解码加速，另一篇是视觉语言模型的剪枝后循环改造，问题与模态均不同，仅弱相关，置信度低于 0.82。

## 2609.36108 → 2610.23353 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两篇都采用权重共享的递归精化（共享模块反复应用、深度监督、学习式停止），但 LoopICL 面向表格 ICL 且用 cell/row 双流与退出门，RTSM 面向时间序列分类且用单状态精化与卷积 tokenizer，具体机制共享有限，且无互相引用证据。

## 2610.05109 → 2610.23353 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 目标：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 理由：两篇都使用权重共享的递归精化与动态/自适应深度，但 LoopMoEVR 是视频复原的循环 MoE，RTSM 是时间序列分类的单状态 TRM 式精化，具体机制与任务差异明显，仅共享宽泛的“权重共享递归”思想。

## 2610.07559 → 2610.15106 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2610.07559|TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：TAFFY 与 RELAGRAM 都使用共享块循环 Transformer 并在轮次间传递潜状态，但 TAFFY 是表格 ICL 的任务门控循环，RELAGRAM 是边 token 上的递归潜变量路由，具体机制与任务差异大，仅共享宽泛的循环框架，置信度低。

## 2610.10381 → 2610.22796 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.10381|ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两文都基于循环 Transformer，但一篇做 KV 量化压缩，一篇引入因果潜工作区改善字节级语言建模，研究问题不同，仅共享循环 Transformer 主题，证据不足以构成高置信关系。

## 2610.10623 → 2610.14982 · `shares_bottleneck` · 0.45

- 来源：[[Papers/2610.10623|Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇论文都涉及循环/迭代推理器在训练深度之外继续运行时的退化：LoopOPD 讨论中间循环缺少直接监督、终端循环独占信用；premature flood 论文讨论 BPTT 携带的隐藏状态在深图上漂移导致过早宣布可达。二者共享“循环状态在超出训练步数后不可靠”这一瓶颈，但任务、模型与失败机制差异很大，且卡片无相互引用，故置信度较低。

## 2610.10625 → 2410.01405 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 目标：[[Papers/2410.01405|On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding]]
- 理由：两文都研究循环Transformer/循环语言模型，但前者关注跨循环深度的越狱安全，后者关注函数逼近率，问题不一致，仅属同一主题。

## 2610.12448 → 2610.19768 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.12448|One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts]]
- 目标：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 理由：两篇都涉及循环 Transformer 的深度相关行为，但 reViT 关注视觉中单块替代深度堆叠并保留深度特定计算，2610.19768 关注循环模型中计算/保持/复用三种性质的分离与过度思考。研究问题差异明显，仅属宽泛主题相关。

## 2610.13041 → 2610.22075 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.13041|RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两篇都涉及循环深度模型的推理效率/成本问题，但 RAMP 针对循环深度语言模型长上下文 prefill 的量化加速，RR-VLM 针对视觉语言模型剪枝后循环改造以降低参数足迹；研究问题与任务场景差异较大，仅同属循环模型效率主题，证据不足以给出高置信关系。

## 2610.14456 → universal-speech-transformer · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都涉及循环/共享块在训练深度之外展开的行为，但任务与问题不同：前者是图连通性上的理论外推窗口，后者是语音识别中逐时间步动态深度。共享循环 Transformer 主题，但研究问题不一致。

## 2610.14982 → 2610.22796 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：两篇论文都涉及循环/迭代推理器在训练分布之外运行时的失败，但研究问题不同：前者研究 BFS 算法推理中的 premature flood 失败，后者研究字节级语言建模中的因果前缀摘要通路。同属循环 Transformer 主题，但研究问题并不高度一致，因此置信度低于 0.82。

## 2610.16427 → universal-speech-transformer · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都使用 halting/停机机制控制递归计算深度，但 GAR 的 halting head 用于门控重试与答案状态重采样，Universal Speech Transformer 的 ACT 停机用于逐时间步动态层数，具体机制与目的不同，仅共享停机概念，置信度低于 0.82。

## 2610.17877 → 2609.11516 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 目标：[[Papers/2609.11516|LoopVAE: Recurrent Depth Across Scales for Visual Tokenization]]
- 理由：两文都在视觉生成/自编码器中复用共享 Transformer 块以增加有效深度，但 LoopREG 的关键机制是表示监督与循环块共置，LoopVAE 是跨尺度条件化共享核心，具体机制不同，仅属宽泛相似。

## 2610.18547 → universal-speech-transformer · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2610.18547|Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都涉及递归/循环推理与动态计算，但前者是冻结递归推理器上的输入条件搜索，后者是语音 Transformer 的逐时间步动态深度，具体机制不同，仅属宽泛相似。

## 2610.19552 → 2610.22075 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 目标：[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 理由：两文都使用权重共享循环块与输入注入，但 TTF 的注入是拼接式输入注入+短卷积+线性注意力，RR-VLM 是线性适配器拼接 prelude 上下文。共享机制较宽泛，且任务域（动力系统预测 vs 视觉语言）差异大，无互相引用，置信度低于 0.82。

## 2610.19768 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都使用共享块递归与逐 token 动态深度分配，但前者是诊断性 FSM 执行研究，后者是视觉 token 自适应递归；共享机制较宽泛（共享块+动态深度），缺乏有辨识度的具体机制对应，置信度低于 0.82。

## 2610.21323 → towards-looped-models-done-right-part-ii · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 目标：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 理由：两篇论文都研究循环 Transformer 的迭代计算与停止/深度分配，但 AdaLoop 聚焦视觉编码器的问题条件化循环与答案稳定性停止，目标论文聚焦循环语言模型的不动点与终端 KV 共享，研究问题并不高度一致，且双方证据未互相引用，置信度低于 0.82。

## 2610.23036 → universal-speech-transformer · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都研究循环/共享深度 Transformer 的架构设计，但应用领域与具体问题差异很大：前者是循环语言模型的拓扑、输入注入与循环状态设计归因，后者是语音识别中 Universal Transformer 的动态深度改造。同属循环 Transformer 架构主题但研究问题不一致，置信度低于 0.82。

## 2610.23353 → 1910.10593 · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 目标：[[Papers/1910.10593|Neural Execution of Graph Algorithms]]
- 理由：RTSM 的权重共享递归精化与 1910.10593 的共享处理器逐步执行算法在“共享参数反复应用”上有相似性，但任务域（时间序列分类 vs 图算法执行）与具体机制差异大，且 RTSM 未引用该文，证据弱。

## 2610.23353 → universal-speech-transformer · `uses_same_mechanism` · 0.45

- 来源：[[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都使用权重共享的循环精化与学习式停机，但 RTSM 的停机来自 TRM 配方，Universal Speech Transformer 的停机来自 ACT 逐时间步动态深度；机制相似但具体实现与任务差异大，且无相互引用或对比证据，置信度低于 0.82。

## 2610.28498 → 2611.30205 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.28498|Present but Hard to Read: Probing Latent Reasoning with Minimal Pairs]]
- 目标：[[Papers/2611.30205|PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency]]
- 理由：两文都研究循环语言模型（Ouro 系列），但前者追问中间值是否被计算/使用，后者追问并发解码下投机工作的成本布局；同属循环模型主题但研究问题不同，低置信度。

## 2610.41825 → 2611.28808 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2610.41825|Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn]]
- 目标：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 理由：两文都研究循环语言模型，但前者关注多平面KV缓存的量化误差与比特分配，后者关注存储事实在循环深度上的可读性与多跳推理因果作用，研究问题不同，仅共享循环模型背景。

## 2611.28808 → 2611.30205 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 目标：[[Papers/2611.30205|PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency]]
- 理由：两文都研究循环语言模型，但前者研究存储事实在循环深度中的可读性与多跳推理因果作用，后者研究并发解码下循环模型的 KV 读取行成本与投机调度。问题差异大，仅主题相关。

## 2611.28808 → 2612.12433 · `addresses_same_problem` · 0.45

- 来源：[[Papers/2611.28808|When do stored facts become available in looped transformers?]]
- 目标：[[Papers/2612.12433|Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers]]
- 理由：两文都研究循环 Transformer 中信息随循环深度的可读性/表达能力，但前者用探针测量存储事实何时可读，后者用通信复杂度刻画冻结 KV 的表达瓶颈，问题表述不同，证据不足以判定高度一致。

## edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion → recycler-hidden-state-recycling · `uses_same_mechanism` · 0.45

- 来源：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 目标：[[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]
- 理由：两者都涉及参数共享/递归复用，但Edge-RecViT是token内递归深度分配，Recycler是跨解码步回收上一token隐藏状态，具体机制不同，不构成有辨识度的共享机制。

## implicitly-defined-neural-networks-for-sequence-labeling → universal-speech-transformer · `addresses_same_problem` · 0.45

- 来源：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都试图突破固定深度/因果展开的序列模型限制，但一篇用隐式方程组求整条序列的耦合解，另一篇用 Universal Transformer 的动态深度，问题与方法差异较大，且无互相引用，只能算弱相关。

## towards-looped-models-done-right-part-ii → universal-speech-transformer · `addresses_same_problem` · 0.45

- 来源：[[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两文都涉及循环/递归 Transformer 的深度与计算成本问题，但前者研究循环语言模型的不动点与 KV 缓存/RL 成本，后者研究语音识别中逐时间步动态深度，研究问题差异较大，仅弱相关。

## 2507.02199 → 2610.19552 · `addresses_same_problem` · 0.40

- 来源：[[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 目标：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 理由：两文都研究循环深度Transformer的内部计算，但前者探测语言模型是否存在潜在思维链，后者为动力系统预测建立循环线性注意力与DMD的等价；问题域不同，仅共享循环架构主题，不构成有效关系。

## 2606.00605 → 2607.27656 · `addresses_same_problem` · 0.40

- 来源：[[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 目标：[[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 理由：两文都研究循环 Transformer 的共享块动态，但 2606.00605 是带 LN 的线性循环 Transformer 学习幂法的理论分析，2607.27656 是 SCSE 架构设计以改善深度外推下的语言建模，研究问题并不高度一致，仅同属循环 Transformer 主题，故置信度低。

## 2607.02491 → 2607.10541 · `uses_same_mechanism` · 0.40

- 来源：[[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 目标：[[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 理由：两文都涉及递归/迭代精炼潜在状态，但机制细节差异大：G-RRM用SE-RRM预测指导符号求解器搜索顺序，RecRec用共享递归模块精炼推荐偏好状态并加校正门控。仅共享宽泛的'递归精炼'概念，缺乏有辨识度的具体共享机制，证据不足。

## 2608.17981 → 2608.26556 · `addresses_same_problem` · 0.40

- 来源：[[Papers/2608.17981|Recirculation]]
- 目标：[[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 理由：两文都涉及循环/递归Transformer的动力学行为，但再循环关注免训练状态追踪增强，后者关注初始化决定的动力学相与计算成本缩放，研究问题差异明显，置信度低。

## 2609.03216 → universal-speech-transformer · `uses_same_mechanism` · 0.40

- 来源：[[Papers/2609.03216|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：两篇论文都涉及“渐进/动态计算”思想，但机制不同：ProgResViT 通过置信度路由在低分辨率窄子网与高分辨率宽子网之间渐进，Universal Speech Transformer 通过 ACT 为每个时间步动态决定编码器/解码器层数。二者共享“按输入难度动态分配计算”的宽泛理念，但具体机制（分辨率–宽度渐进 vs. 逐时间步深度停机）不同，证据不足以支持高置信度关系。

## 2609.05988 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.40

- 来源：[[Papers/2609.05988|DART: Distributional Adversarial Recurrent Training for Algorithm Learning]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两文都涉及递归/隐式状态模型的训练与稳定性，但 DART 的问题是循环推理模型的监督信号与 easy-to-hard 泛化，INN 的问题是用隐式方程组实现双向耦合序列标注；研究问题差异显著，仅共享宽泛的“递归模型训练”主题。

## 2609.13899 → 2609.35274 · `uses_same_mechanism` · 0.40

- 来源：[[Papers/2609.13899|URCHIN: A Horizontal Spiking Language Model for Data-Constrained Pretraining]]
- 目标：[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 理由：URCHIN 与多吸引子 GNN 都依赖循环动力学收敛到不动点/吸引子，但 URCHIN 是单层脉冲横向连接组且每 token 重置状态，多吸引子 GNN 是消息传递 GNN 且利用多平衡点表示集合值映射；共享的“循环不动点”机制过于宽泛，且无相互引用。

## 2609.13920 → 2609.29755 · `uses_same_mechanism` · 0.40

- 来源：[[Papers/2609.13920|Finite-Time Node Separation in Recurrent Graph Neural Networks with Persistent Gaussian Perturbations]]
- 目标：[[Papers/2609.29755|On Growth and Form, and Function: Reusable Regulatory Handles Control Phenotypic Variation]]
- 理由：两文都涉及迭代局部更新系统（循环 GNN 的持续噪声更新 vs NCA 的共享局部更新规则），但研究对象、噪声/适配机制与目标完全不同，仅属宽泛的“迭代局部动力学”相似，不足以构成高置信关系。

## 2609.13920 → 2610.15106 · `uses_same_mechanism` · 0.40

- 来源：[[Papers/2609.13920|Finite-Time Node Separation in Recurrent Graph Neural Networks with Persistent Gaussian Perturbations]]
- 目标：[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 理由：两文都涉及循环/递归潜状态更新，但2609.13920是GNN过平滑的噪声分析，2610.15106是CVRP的边token潜递归，具体机制不共享，仅宽泛同属循环潜状态。

## 2609.17184 → 2610.11472 · `addresses_same_problem` · 0.40

- 来源：[[Papers/2609.17184|LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两篇都使用循环 Transformer 并关注推理效率，但 LoopSpec 研究自推测解码加速，LLoCoT 研究用循环工作区替代自回归潜在思维生成以降低首 token 延迟，问题侧重点不同，证据不足以支持强关系。

## 2609.17251 → 2610.00368 · `shares_bottleneck` · 0.40

- 来源：[[Papers/2609.17251|Persistent Recurrent Memory Between Transformer Layers - Improves Language Model Generalization]]
- 目标：[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 理由：两篇论文都研究在固定位置插入循环/递归计算单元并控制其执行深度：前者在 Transformer 中点插入 GRU 持久状态并递归执行 L 次，后者把 JEPA 规划器每次想象转移变为权重共享循环单元并用 continue head 决定深度。二者共享“循环单元深度需要控制”的宽泛瓶颈，但应用领域（语言建模 vs 视觉控制规划）和深度决策机制（固定 L vs 学习停机）差异大且无相互引用。

## 2609.17251 → 2610.06949 · `shares_bottleneck` · 0.40

- 来源：[[Papers/2609.17251|Persistent Recurrent Memory Between Transformer Layers - Improves Language Model Generalization]]
- 目标：[[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 理由：两篇论文都在 Transformer 层间插入循环/持久模块以增强表示：前者在上下半之间插入 GRU 更新的持久隐状态，后者在音频编码器与语言模型之间插入权重共享的循环潜变量精炼模块。二者共享“用循环模块桥接/精炼表示”的宽泛思路，但前者是单向量持久记忆且无自适应停机，后者是问题条件化交叉注意力加自适应停机，机制不同且无相互引用。

## 2609.36108 → universal-speech-transformer · `transfers_idea_from` · 0.40

- 来源：[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 目标：[[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 理由：LoopICL 在相关工作中把 Universal Transformer 列为循环/权重共享 Transformer 的代表，并沿用“重复共享块增加有效计算”的思想，但并未明确声称沿用或改造该语音模型的具体机制（如 ACT 停机），证据仅为宽泛的思想来源，不足以给出高置信度的 transfers_idea_from。

## 2610.07559 → 2610.14982 · `uses_same_mechanism` · 0.40

- 来源：[[Papers/2610.07559|TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两文都涉及循环/递归推理器在深度上的状态传递，但 TAFFY 是表格 ICL 的共享块循环加任务门控，2610.14982 是 SALSA-CLRS 上的 GRU 消息传递处理器与截断反传分析，机制与问题均不同，仅弱相关。

## 2610.07940 → 2610.11472 · `uses_same_mechanism` · 0.40

- 来源：[[Papers/2610.07940|Hybrid Latent Attention for Looped Language Models]]
- 目标：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 理由：两文都使用循环/共享 Transformer 块，但 HLA 的机制核心是跨循环低秩潜在 KV 表示与滑动窗口精确缓存，LLoCoT 的机制核心是固定潜在工作区槽位的并行迭代精炼与均值反馈。共享的“循环 Transformer”过于宽泛，不构成有辨识度的具体机制共享。

## 2610.14456 → edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion · `addresses_same_problem` · 0.40

- 来源：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 目标：[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]
- 理由：两文都研究循环 Transformer 的深度分配，但前者是理论外推窗口，后者是视觉 token 级动态递归与参数共享。共享循环深度主题，但研究问题不一致。

## 2610.19552 → 1910.10593 · `uses_same_mechanism` · 0.40

- 来源：[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 目标：[[Papers/1910.10593|Neural Execution of Graph Algorithms]]
- 理由：TTF 的循环线性注意力层反复应用与 1910.10593 的共享处理器迭代在“共享参数重复计算”上相似，但前者面向动力系统预测、后者面向图算法执行，机制细节不同且无引用关系，证据弱。

## 2610.21323 → 1910.10593 · `uses_same_mechanism` · 0.40

- 来源：[[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 目标：[[Papers/1910.10593|Neural Execution of Graph Algorithms]]
- 理由：AdaLoop 循环复用编码器层与 1910.10593 共享处理器反复执行算法在“共享参数迭代”上相似，但模态、任务与具体机制差异显著，且 AdaLoop 未引用该文，证据不足。

## 2610.23036 → implicitly-defined-neural-networks-for-sequence-labeling · `addresses_same_problem` · 0.40

- 来源：[[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 目标：[[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 理由：两篇论文都涉及循环/隐式状态在序列建模中的组织方式，但具体问题差异很大：前者研究循环语言模型的架构设计轴归因，后者研究用隐式方程组替代因果 RNN 以建模双向依赖。同属序列建模中循环状态设计主题但研究问题不一致，置信度低于 0.82。

## 2612.14418 → 2612.15005 · `addresses_same_problem` · 0.40

- 来源：[[Papers/2612.14418|RAM-i-DEQ: Physics-Informed Warm-Starting of Deep Equilibrium Models for Accelerated MRI Reconstruction]]
- 目标：[[Papers/2612.15005|LoopDAS: Delta-Guided Activation Sparsity for Efficient Inference in Looped Language Models]]
- 理由：两篇论文都涉及迭代/循环计算的高成本问题，但一篇是MRI重建中的深度平衡模型求解加速，另一篇是循环语言模型的激活稀疏推理加速，研究问题与领域差异较大，仅属弱相关，不构成高度一致的研究问题。

## 2512.14693 → 2608.09444 · `addresses_same_problem` · 0.35

- 来源：[[Papers/2512.14693|Universal Reasoning Model]]
- 目标：[[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 理由：URM研究通用Transformer在ARC-AGI等推理任务上的性能提升来源，CDB研究循环语言模型的自适应深度推理的高效批处理调度。两者都涉及循环/通用Transformer，但研究问题不同：前者关注模型表达能力和推理性能，后者关注推理系统的调度效率。不构成高度一致的研究问题。

## 2609.17184 → 2610.14456 · `addresses_same_problem` · 0.35

- 来源：[[Papers/2609.17184|LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两篇都涉及循环 Transformer 的测试时循环深度，但 LoopSpec 关注解码加速与无损推测解码，而深度外推论文关注训练后冻结块在更深深度展开时的理论行为与图连通性任务，研究问题不同，证据不足以支持强关系。

## 2610.07940 → 2610.14456 · `addresses_same_problem` · 0.35

- 来源：[[Papers/2610.07940|Hybrid Latent Attention for Looped Language Models]]
- 目标：[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]
- 理由：两文都涉及循环 Transformer，但 HLA 研究 KV 缓存压缩与解码效率，深度外推论文研究训练后冻结块在更深测试深度展开的理论窗口。研究问题不同，仅共享循环 Transformer 这一宽泛背景，不足以构成高度一致的问题。

## 2610.10625 → 2610.24135 · `addresses_same_problem` · 0.35

- 来源：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 目标：[[Papers/2610.24135|Inside the Loop: A Mechanistic Study of Weight-Tied Transformers on Depth-Bound Algorithmic Tasks]]
- 理由：两文都涉及循环语言模型/循环Transformer，但前者研究跨循环深度的越狱安全与对齐，后者研究循环Transformer在置换遍历任务上的迭代算法与中间状态；研究问题不同，仅共享架构主题，不构成有效关系。

## 2610.10625 → 2611.16265 · `addresses_same_problem` · 0.35

- 来源：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 目标：[[Papers/2611.16265|Rectified Looped Transformer]]
- 理由：两文都研究循环 Transformer 的循环深度行为，但前者关注跨深度越狱安全与对齐，后者关注状态反馈的稳定性与推理深度外推；仅共享“循环深度”主题，研究问题不同。

## 2610.11472 → 2610.14982 · `addresses_same_problem` · 0.35

- 来源：[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：两篇都涉及循环推理器在深度/步数增加时的失败模式，但 LLoCoT 研究潜在工作区精炼替代自回归潜在思维，SALSA-CLRS 研究 BFS 上的 premature flood，问题领域与任务差异很大，仅弱相关。

## 2611.36567 → 2612.10513 · `addresses_same_problem` · 0.35

- 来源：[[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 目标：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 理由：两文都涉及循环 Transformer，但前者研究残差结构与超参数迁移以改善训练/缩放，后者研究循环 MoE 的投机解码加速，研究问题差异明显，仅属宽泛主题相关。

## 2612.09152 → 2612.10513 · `addresses_same_problem` · 0.35

- 来源：[[Papers/2612.09152|LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation]]
- 目标：[[Papers/2612.10513|LoopSeer: Budgeted Forest Verification for Looped Mixture-of-Experts Language Models]]
- 理由：两文都使用循环模型（Looped-DiT 与 Looped MoE），但前者是免训练高分辨率图像生成，后者是循环 MoE 语言模型的投机解码加速，研究问题不同，仅共享循环架构背景。

## 1603.08983 → 2606.22462 · `transfers_idea_from` · 0.30

- 来源：[[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 目标：[[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 理由：两篇论文都涉及自适应计算时间，但目标论文未明确引用源论文，且具体机制不同：源论文在RNN上使用sigmoid终止单元，目标论文在循环图模型中使用步信息。没有明确引用或沿用证据，不能仅凭概念相似推断。

## 2209.11142 → 2610.26747 · `uses_same_mechanism` · 0.30

- 来源：[[Papers/2209.11142|A Generalist Neural Algorithmic Learner]]
- 目标：[[Papers/2610.26747|recAMPLIFY: Large-Scale Pretraining of Recursive Protein Language Models]]
- 理由：前者是图神经网络多任务算法推理，后者是权重共享递归 Transformer 蛋白语言模型；两者都涉及共享参数迭代计算，但具体机制（MPNN 消息传递 vs 递归 Transformer 核心）不同，不构成有辨识度的共享机制。

## 2605.11011 → 2612.09152 · `addresses_same_problem` · 0.30

- 来源：[[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 目标：[[Papers/2612.09152|LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation]]
- 理由：LoopUS研究将预训练LLM改造为循环架构以提升推理，LoopHR研究循环DiT的高分辨率图像生成，二者仅共享循环架构主题，研究问题不同。

## 2606.31796 → 2608.08888 · `uses_same_mechanism` · 0.30

- 来源：[[Papers/2606.31796|CHERRY: Compressed Hierarchical Experts with Recurrent Representational Yield]]
- 目标：[[Papers/2608.08888|Full-bandwidth transformer]]
- 理由：CHERRY 的深度压缩与全带宽 Transformer 的潜在反馈都涉及循环/复用 Transformer 栈，但具体机制不同：前者是相邻层平均压缩后循环展开，后者是顶层隐藏状态门控融合回输入；共享机制过于宽泛，不满足有辨识度的具体机制要求。

## 2607.02491 → 2608.16085 · `uses_same_mechanism` · 0.30

- 来源：[[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 目标：[[Papers/2608.16085|Behaviour Is an Incomplete Measure of Reasoning Development: Cross-surface pre-arrival accessibility and the limits of developmental inference in a recurrent-depth reasoner]]
- 理由：两篇论文都涉及循环Transformer，但具体机制不同：前者使用符号等变循环推理模型指导符号求解器，后者使用循环深度Transformer研究内部可访问性。没有共享有辨识度的具体机制，且研究问题不同。

## 2607.12945 → 2608.11352 · `uses_same_mechanism` · 0.30

- 来源：[[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 目标：[[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 理由：两篇论文都涉及迭代精炼/递归推理，但 RecRec 使用双状态递归推理和深度监督，而 RK-SLT 使用高阶 Runge-Kutta 数值积分替代残差更新。两者共享的机制非常宽泛（迭代更新），缺乏有辨识度的具体共享机制，且没有相互引用或对比证据。

## 2608.23725 → 2608.24136 · `addresses_same_problem` · 0.30

- 来源：[[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 目标：[[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 理由：两篇论文都涉及循环/深度平衡模型的训练或推理问题，但具体问题不同：前者关注DEQ隐式微分的梯度稳定性，后者关注循环推理模型的测试时干预。没有证据表明它们解决相同的研究问题。

## 2609.17184 → 2610.14982 · `addresses_same_problem` · 0.30

- 来源：[[Papers/2609.17184|LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：LoopSpec 研究循环 Transformer 的推理加速，而 premature flood 论文研究神经算法推理器在深图上的时序失败，二者仅共享“循环/迭代推理”这一宽泛背景，研究问题并不一致，证据不足以支持强关系。

## 2609.35751 → 2610.10625 · `addresses_same_problem` · 0.30

- 来源：[[Papers/2609.35751|How to Loop MoE: Flatten the Experts, Untie the Attention]]
- 目标：[[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 理由：两篇都研究循环 Transformer，但一篇关注 MoE 专家在循环块中的布局与路由健康度，另一篇关注跨循环深度的越狱安全对齐，研究问题并不一致，仅同属循环模型主题，不构成同一问题。

## 2610.07940 → 2610.14982 · `shares_bottleneck` · 0.30

- 来源：[[Papers/2610.07940|Hybrid Latent Attention for Looped Language Models]]
- 目标：[[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]
- 理由：HLA 关注循环语言模型的 KV 缓存瓶颈，premature flood 论文关注循环算法推理器在深图上的隐藏状态漂移失败。两者都涉及循环/迭代模型的隐藏状态或缓存，但瓶颈性质完全不同（内存/解码吞吐 vs. 推理时序正确性），证据不足以支持有信息量的关系。

## 2610.08518 → 2610.22796 · `uses_same_mechanism` · 0.30

- 来源：[[Papers/2610.08518|2D Spatial Reasoning with Adaptive Neural Cellular Automata]]
- 目标：[[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]
- 理由：aNCA 使用可变形卷积的神经细胞自动机进行 2D 网格空间推理，因果潜工作区使用共享 Transformer 块加门控前缀写入与内容寻址读取进行字节级语言建模。两者都涉及迭代更新，但具体机制（可变形卷积 vs. 门控槽写入/读取）差异显著，不构成有辨识度的机制共享。

## 2610.13041 → 2610.19220 · `addresses_same_problem` · 0.30

- 来源：[[Papers/2610.13041|RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models]]
- 目标：[[Papers/2610.19220|Riding the Fixed-Point Curve: Image Classification in the Continuous Thought Machine]]
- 理由：两篇都研究循环/迭代计算模型的内部行为，但 RAMP 关注循环深度语言模型 prefill 的量化精度调度与加速，CTM 分析关注 ImageNet 连续思维机器的固定点动力学与注意力调度；研究问题、任务与目标均不同，仅共享“循环计算”这一宽泛背景，证据不足以构成有用关系。

## 2611.09458 → 2611.33948 · `addresses_same_problem` · 0.30

- 来源：[[Papers/2611.09458|Left-Right-Consistent Iterative Stereo Matching via Cross-Injection]]
- 目标：[[Papers/2611.33948|Where to Approximate: Understanding and Accelerating Looped Multi-View Reconstruction]]
- 理由：前者研究立体匹配中左右视差一致性，后者研究循环多视图重建中的误差传播与加速，二者仅同属视觉几何任务，研究问题不同，证据不足以支持关系。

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

## 2608.08113 → 2609.03181 · `addresses_same_problem` · 0.20

- 来源：[[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 目标：[[Papers/2609.03181|Jina-OCR-v1: Efficient Document Parsing with Speculative Decoding and Dense Verifiable Rewards]]
- 理由：前者是潜在递归推理框架，后者是文档解析 VLM 的投机解码与后训练，研究问题几乎无关，不构成有用关系。

## 2608.20083 → 2608.29376 · `addresses_same_problem` · 0.20

- 来源：[[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]
- 目标：[[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 理由：两篇论文分别研究时间知识图谱问答与自然语言到代码生成，研究问题高度不一致，仅共享“迭代/递归推理”这一宽泛主题，不构成同一研究问题，故不返回该关系。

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


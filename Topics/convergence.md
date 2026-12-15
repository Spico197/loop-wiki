---
type: topic
topic: convergence
---

# convergence

## 论文时间线

- 2017 · [[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]
- 2018 · [[Papers/1803.06396|Reviving and Improving Recurrent Back-Propagation]]
- 2019 · [[Papers/1909.01377|Deep Equilibrium Models]]
- 2020 · [[Papers/2006.08591|Monotone operator equilibrium networks]]
- 2020 · [[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 2020 · [[Papers/2009.06211|Implicit Graph Neural Networks]]
- 2021 · [[Papers/1908.06315|Implicit Deep Learning]]
- 2021 · [[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]]
- 2021 · [[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]]
- 2021 · [[Papers/2111.05177|On Training Implicit Models]]
- 2022 · [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 2022 · [[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]
- 2022 · [[Papers/2211.09961|Path Independent Equilibrium Models Can Better Exploit Test-Time Computation]]
- 2024 · [[Papers/2402.04029|Positive concave deep equilibrium models]]
- 2024 · [[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]
- 2025 · [[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 2026 · [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 2026 · [[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 2026 · [[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 2026 · [[Papers/2605.01220|Visual Implicit Autoregressive Modeling]]
- 2026 · [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 2026 · [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 2026 · [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 2026 · [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 2026 · [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]]
- 2026 · [[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 2026 · [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 2026 · [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]
- 2026 · [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 2026 · [[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 2026 · [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 2026 · [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 2026 · [[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 2026 · [[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 2026 · [[Papers/2609.01449|Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning]]
- 2026 · [[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]
- 2026 · [[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]]
- 2026 · [[Papers/2609.13899|URCHIN: A Horizontal Spiking Language Model for Data-Constrained Pretraining]]
- 2026 · [[Papers/2609.15932|Recurrent Graph Neural Networks with Set-Based Aggregation]]
- 2026 · [[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]]
- 2026 · [[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]
- 2026 · [[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 2026 · [[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 2026 · [[Papers/2610.18174|Looped Reasoning Finishes Earlier Than You Think]]
- 2026 · [[Papers/2610.25646|Spherical Fixed-Point Reasoners: Adaptive Loop Halting on the Hypersphere]]
- 2026 · [[Papers/2610.38479|Recurrent Bipartite Graph Neural Networks for QC-MDPC Error Decoding in McEliece Cryptosystems]]
- 2026 · [[Papers/2610.39701|DEQ-Stereo: Deep Euilibrium Video Stereo Matching via Adaptive Convergence]]
- 2026 · [[Papers/2611.02857|Solv3R: 3D Looped Transformer as a Multi-view Solver]]
- 2026 · [[Papers/2611.08977|Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model]]
- 2026 · [[Papers/2611.27610|Circular Predictive Coding Unlocks Effective Depth]]
- 2026 · [[Papers/2611.34492|FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models]]
- 2026 · [[Papers/2612.00301|Recurrence Strikes Back: Efficient Neural Decoding Beyond Transformers]]
- 2026 · [[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]
- 2026 · [[Papers/2612.12889|Depth Is Not Enough: Compositional Generalization in Looped Transformers]]
- 2026 · [[Papers/2612.14418|RAM-i-DEQ: Physics-Informed Warm-Starting of Deep Equilibrium Models for Accelerated MRI Reconstruction]]

## 已验证的论文关系

- [[Papers/1803.06396|Reviving and Improving Recurrent Back-Propagation]] — `uses_same_mechanism` → [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]：两文都用隐函数定理在稳态/不动点处求梯度，并以 Neumann 级数一阶截断（等价于在不动点上再应用一次更新并反传）近似逆 Jacobian，从而避免展开反向传播、获得常数内存。
- [[Papers/1909.01377|Deep Equilibrium Models]] — `predecessor_of` → [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]：DEQ（1909.01377）是隐式模型的开创性工作，通过求解平衡点实现常数内存训练；Attractor Models（2605.12466）明确引用DEQ，并扩展其思想到输出嵌入空间，解决循环语言模型的稳定性问题。后者对前者有明确引用和沿用。
- [[Papers/2009.06211|Implicit Graph Neural Networks]] — `addresses_same_problem` → [[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]：两篇论文都研究隐式 GNN 的均衡良定性与收敛保证问题。SheafDEQ 在 related_work 中直接引用 IGNN 作为通过算子范数/谱半径约束保证良定性的代表，并指出这类约束收窄了可学习的循环动力学，从而提出用正性、尺度不变与次齐次性替代谱约束。
- [[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]] — `addresses_same_problem` → [[Papers/2111.05177|On Training Implicit Models]]：两篇论文都针对隐式模型反向传播中求解 Jacobian 逆线性系统代价高且不稳定的问题，并都提出用 Neumann 级数截断/省略 Jacobian 逆的近似梯度来训练隐式网络。
- [[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]] — `addresses_same_problem` → [[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]：两篇论文都聚焦DEQ隐式微分中残差Jacobian近奇异/谱半径过大导致伴随求解不稳定、梯度敏感的问题；前者用Frobenius范数正则化约束谱半径，后者用响应重整化选择性提升临界奇异值分母，问题一致。
- [[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]] — `alternative_to` → [[Papers/2006.08591|Monotone operator equilibrium networks]]：两文都针对DEQ不动点求解不稳定问题，但路线不同：monDEQ用单调算子参数化从结构上保证唯一平衡点，而2106.14342明确批评这类结构性方案依赖特定层参数化、难以扩展，转而提出Jacobian Frobenius范数正则化这一非结构性替代方案。
- [[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]] — `extends` → [[Papers/1909.01377|Deep Equilibrium Models]]：2106.14342 明确以 DEQ 为前作，针对其不动点求解不稳定、训练慢、对结构敏感等局限，提出 Jacobian Frobenius 范数正则化来稳定前向与反向不动点求解，属于对 DEQ 的直接扩展。
- [[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]] — `predecessor_of` → [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]：2204.08442 明确引用 2106.14342 的 Jacobian 正则化作为稳定 DEQ 的既有方法，并在光流任务上将其与本文的稀疏定点校正对比，说明后者是前者的后续工作。
- [[Papers/2111.05177|On Training Implicit Models]] — `addresses_same_problem` → [[Papers/2605.01220|Visual Implicit Autoregressive Modeling]]：两篇论文都针对隐式不动点模型反向传播中精确 Jacobian 逆求解代价高的问题，分别提出阻尼展开/Neumann 级数近似与随机 Jacobian-free 反传，以低成本近似梯度训练隐式层。
- [[Papers/2111.05177|On Training Implicit Models]] — `addresses_same_problem` → [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]：两篇论文都针对隐式模型（DEQ）训练中反向传播计算昂贵且不稳定的问题。幻影梯度提出近似梯度估计器来加速训练，而 i-DEQ 通过惯性动量与重启机制提高训练稳定性并加速推理。两者都旨在使 DEQ 训练更高效稳定。
- [[Papers/2111.05177|On Training Implicit Models]] — `predecessor_of` → [[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]：目标论文在相关工作/引言中明确将幻影梯度（Geng et al., 2021）列为改善DEQ训练与反向传播的既有路线，并指出其未直接控制逆响应，构成后作对前作的明确引用与对比，方向为source predecessor_of target。
- [[Papers/2111.05177|On Training Implicit Models]] — `uses_same_mechanism` → [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]：两篇论文都使用隐式微分和 Jacobian-free 反向传播来训练基于固定点的模型。幻影梯度提出近似梯度估计器，而 FP-MGM 使用随机无雅可比反向传播（SJFB），两者都避免通过求解轨迹反向传播，以降低训练成本。
- [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]] — `uses_same_mechanism` → [[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]：两文都采用隐式定点方程 + 隐函数定理解析求导 + Krylov/黑盒求解器这一具体机制来替代有限步循环展开。源论文用 DEQ 求解光流定点并用 IFT 求导；目标论文用 Newton-Krylov/BiCG-STAB 求解序列隐藏状态定点并用隐式微分求梯度。机制高度一致。
- [[Papers/2402.04029|Positive concave deep equilibrium models]] — `addresses_same_problem` → [[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]]：两篇论文都针对深度平衡模型（DEQ）不动点求解的稳定性与收敛性问题：2106.14342 通过 Jacobian Frobenius 范数正则化稳定前向/反向不动点收敛；2402.04029 通过正凹映射构造保证不动点存在唯一性与标准不动点迭代的几何收敛。二者共享“DEQ 不动点求解的收敛保证”这一核心问题，且双方卡片均明确陈述该问题。
- [[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]] — `uses_same_mechanism` → [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]：两篇论文都以权重共享迭代映射的固定点/吸引子作为核心表示机制：隐式 SSM 通过固定点迭代定义非线性状态转移；分岔模型将权重共享动力学视为可表示多稳定平衡点吸引子集合的集值映射。二者共享“权重共享迭代动力学 + 不动点/吸引子”这一具体机制。
- [[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]] — `uses_same_mechanism` → [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]：两篇论文都使用输入条件固定点迭代作为核心机制：隐式SSM在SSM递归中引入迭代变量，通过固定点迭代实现非线性状态转移，并采用同时模式并行求解所有时间步的固定点；FP-MGM将去噪器分解为显式预处理栈、输入条件投影、隐式固定点块和显式后处理栈，通过迭代次数控制有效深度。两者共享有辨识度的具体机制：用共享权重的固定点块替换部分网络，通过迭代求解输入条件固定点来获得自适应深度，而非固定深度前馈。
- [[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]] — `uses_same_mechanism` → [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]：两篇论文均将问题重构为不动点求解，并采用 Anderson 加速求不动点、隐式微分实现常数内存反向传播；这是有辨识度的具体机制组合，而非宽泛的“隐式模型”相似。
- [[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]] — `uses_same_mechanism` → [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]：两篇论文都使用深度平衡模型（DEQ）和Anderson加速求解不动点，并通过隐式微分进行训练，共享相同的核心机制。
- [[Papers/2605.01220|Visual Implicit Autoregressive Modeling]] — `extends` → [[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]]：2605.01220 明确采用 Jacobian-Free 反传训练隐式平衡层，并引用 JFB 作为其训练方法基础，进一步提出随机多步 JFB 以改善稳定性—偏差折中；这是对 2103.12803 所提 JFB 的后作沿用与扩展。
- [[Papers/2605.01220|Visual Implicit Autoregressive Modeling]] — `uses_same_mechanism` → [[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]：VIAR 与 implicit slot attention 都采用 Jacobian-Free / 一阶 Neumann 近似来训练不动点层：VIAR 使用随机多步 JFB，而 implicit slot attention 的一阶 Neumann 截断等价于在不动点上再应用一次更新并反传，二者共享同一隐式微分梯度机制。
- [[Papers/2605.01220|Visual Implicit Autoregressive Modeling]] — `uses_same_mechanism` → [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]：VIAR 与 i-DEQ 都以深度平衡模型（DEQ）的不动点层替代深层显式堆叠，并用 Jacobian-Free 反传训练；共享机制具体且可辨识（隐式不动点求解 + JFB），故判为 uses_same_mechanism。
- [[Papers/2605.01220|Visual Implicit Autoregressive Modeling]] — `uses_same_mechanism` → [[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]：两篇论文都使用隐式定义的不动点方程与隐式微分来替代显式深度堆叠：VIAR 用隐式平衡层求解 z=f(z,x) 并以 Jacobian-free 反传训练；INN 用整条隐藏状态序列的隐式非线性方程组 H=F(H) 并以 Newton-Krylov 与隐式微分求解梯度。二者共享“以不动点方程定义表示、通过隐式微分训练”这一有辨识度的具体机制。
- [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]] — `uses_same_mechanism` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：两篇论文都利用权重共享的循环动力学，将迭代过程视为动力系统，并关注不动点或吸引子作为解。它们都使用权重共享的迭代映射，并研究其收敛性质。
- [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]] — `uses_same_mechanism` → [[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]：两文都以不动点方程定义隐式图模型输出并用根求解器求解：DEAR 将 GNN 处理器输出定义为不动点，量子注入工作把量子模块耦合进图 DEQ 的不动点算子，共享“隐式不动点求解”这一具体机制。
- [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都研究隐式图神经网络（DEQ），通过固定点迭代求解节点表示，并都关注将不同信号（量子或局部/全局交互）注入固定点算子，但具体注入方式和研究目标不同。
- [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]] — `addresses_same_problem` → [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]：两文都研究隐式/不动点模型（DEQ 类）的求解器是否真正执行了有意义的迭代计算：Attractor Models 通过持久注入初始猜测避免收敛到与输入无关的不动点，并报告平衡内化；后作则系统诊断出均衡等于初始化的惰性恒等坍缩。二者针对同一核心问题——不动点求解是否退化为复制初始化。
- [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]] — `uses_same_mechanism` → [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]：两篇论文都明确采用不动点求解与隐式微分作为核心训练机制：Attractor Models 将循环细化转化为输出嵌入空间的不动点并用隐式微分训练；量子注入论文将量子模块耦合到图 DEQ 的不动点算子并分析收缩性。共享有辨识度的具体机制（不动点方程+隐式微分），且双方证据均明确支持。
- [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]] — `uses_same_mechanism` → [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]：两篇论文都采用深度平衡模型的核心机制：将前向传播定义为不动点求解，并用隐式微分（含一步近似/JFB）训练，使训练内存与迭代步数无关。这是有辨识度的具体共享机制，而非宽泛相似。
- [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都采用隐式不动点求解作为核心机制：Attractor Models 用 Anderson 加速求输出嵌入空间的不动点并用隐式微分训练；SILVA 用阻尼 Picard 迭代求向量吸引子并讨论隐式伴随反向。二者共享“不动点求解 + 隐式微分”这一有辨识度的具体机制。
- [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]] — `uses_same_mechanism` → [[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]：两篇论文都把迭代精炼/优化过程视为不动点并用隐式微分训练，且都采用 Jacobian-Free / 一阶 Neumann 近似（在不动点上再应用一次更新并反传）作为核心梯度机制；i-DEQ 明确使用 JFB，而 implicit slot attention 的一阶 Neumann 截断正是同一机制。
- [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]] — `uses_same_mechanism` → [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]：两篇论文都使用深度平衡模型（DEQ）和固定点迭代机制，并采用无雅可比反向传播（JFB）进行训练。2605.19705 提出 i-DEQ 用于图像复原，2605.31215 提出 FP-MGM 用于掩码生成。两者共享 DEQ 的核心机制和训练技术，但应用领域不同。
- [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]] — `uses_same_mechanism` → [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]：两篇论文都使用固定点方程作为核心机制：ANIE 将 fMRI 信号建模为固定点方程 T(u)+u_lat=u，HamEvo 将哈密顿量预测建模为学习 SCF 单步更新的不动点。两者都通过迭代求解固定点来获得最终结果，且都使用神经网络参数化的算子。
- [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]] — `uses_same_mechanism` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：两篇论文都使用固定点方程作为核心机制：ANIE 将 fMRI 信号建模为固定点方程 T(u)+u_lat=u，FPRM 将循环推理建模为固定点迭代并利用收敛作为停止信号。两者都通过迭代求解固定点来获得潜在表示或推理结果，且都强调非局部或全局交互。
- [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都使用固定点方程作为核心机制：ANIE 将 fMRI 信号建模为固定点方程 T(u)+u_lat=u，SILVA 网络将隐式层的固定点更新分解为刺激、局部交互、全局交互等组件。两者都通过迭代求解固定点来获得最终表示，且都强调非局部或全局交互。
- [[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]] — `compares_with` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：FPRM 在相关工作部分明确将 EqR 列为并发工作并对比其固定点视角与多初始猜测的测试时扩展方式，同时说明自身贡献与之正交。双方均有明确对比证据。
- [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]] — `uses_same_mechanism` → [[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]：两篇论文都使用固定点/隐式深度层与隐式微分或近似隐式反向传播来训练生成/平衡模型：FP-MGM 用固定点块替换部分去噪器并以 SJFB 训练，Response Renormalization 直接控制 DEQ 的隐式伴随响应；共享有辨识度的固定点+隐式微分机制。
- [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]] — `uses_same_mechanism` → [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]：两篇论文均将预测建模为权重共享迭代动力学的不动点/吸引子求解：源论文HamEvo学习SCF单步更新算子并求其不动点，目标论文bifurcation models用权重共享动力学表示多稳定平衡点构成的吸引子集。共享“权重共享迭代映射+不动点/平衡点”这一有辨识度的具体机制。
- [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]] — `uses_same_mechanism` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：两篇论文都使用固定点迭代作为核心机制：HamEvo 将哈密顿量预测建模为学习 SCF 单步更新的不动点，FPRM 将循环推理建模为固定点迭代并利用收敛作为停止信号。两者都通过迭代求解固定点来获得最终结果，且都使用 Anderson 加速或类似技术。
- [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]] — `uses_same_mechanism` → [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]：两篇论文都使用深度平衡模型（DEQ）框架，通过迭代求解不动点，并采用Anderson加速和隐式微分。HamEvo明确将哈密顿量预测建模为学习SCF单步更新算子的不动点求解，而2607.11116研究带学习初始化的端口-哈密顿DEQ，两者共享DEQ的核心机制。
- [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]] — `uses_same_mechanism` → [[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]：两篇论文都使用深度平衡模型（DEQ）框架，通过隐式微分训练，并采用Anderson加速求解不动点。HamEvo将哈密顿量预测建模为不动点求解，2608.23725研究DEQ的隐式微分中的响应重整化，两者共享DEQ的核心机制。
- [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]] — `addresses_same_problem` → [[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]]：两文都研究深度均衡模型（DEQ）的隐式求解与平衡选择问题：2607.11116揭示DEQ求解退化为复制初始化的惰性恒等坍缩，2609.16485提出带证书的延拓框架以保证平衡存在、分支选择与精度成本，研究问题高度一致。
- [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]] — `compares_with` → [[Papers/2211.09961|Path Independent Equilibrium Models Can Better Exploit Test-Time Computation]]：2607.11116明确引用并对比Anil et al. (2022)的路径无关平衡模型工作，指出其模型是“因计算而忽略初始化”的理想极端，而本文模型是“因复制初始化而忽略计算”的退化失败，构成明确对比关系。
- [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都研究深度均衡模型（DEQ）的固定点求解机制，并关注其内部动力学。2607.11116诊断端口-哈密顿DEQ的惰性恒等坍缩，2607.28989提出SILVA网络将固定点更新分解为刺激、局部交互、全局交互等组件，两者都深入分析DEQ的固定点更新结构，共享'固定点迭代+隐式微分'的具体机制。
- [[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]] — `addresses_same_problem` → [[Papers/2610.18174|Looped Reasoning Finishes Earlier Than You Think]]：两篇论文都研究循环推理模型中非平稳/振荡动力学如何决定收敛与计算成本：前者证明动力学相（fold、Neimark–Sacker 等）决定测试时计算缩放，后者指出慢衰减振荡模式成为收敛瓶颈并提出商空间收敛。二者共享“循环推理的振荡动力学与收敛/停止”这一核心问题。
- [[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]] — `uses_same_mechanism` → [[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]：两篇论文都以 DEQ 式不动点求解为核心，并用隐式微分（而非展开迭代历史）计算梯度；Q-DEQ 明确引用 DEQ 的定点求解与隐式微分作为其基础。共享的具体机制是“定点求解 + 隐式微分训练”，而非仅同属隐式模型主题。
- [[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]] — `uses_same_mechanism` → [[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]：两篇论文都把整条序列/轨迹的解定义为非线性不动点方程，并用 Newton–Krylov（无 Jacobian 的 Newton 迭代 + Krylov 子空间求解线性子问题）求解前向不动点，再用隐函数定理做隐式微分。这是有辨识度的具体机制共享，而非宽泛的“隐式推理”相似。
- [[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]] — `addresses_same_problem` → [[Papers/2006.08591|Monotone operator equilibrium networks]]：两文都针对深度平衡网络（DEQ）的平衡存在性、求解器选择与收敛/计算成本这一核心问题；目标文明确把 monDEQ 的“保证平衡求值与超越朴素欧氏收缩测试的稳定性”列为既定目标，说明二者研究问题高度一致。
- [[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]] — `addresses_same_problem` → [[Papers/1908.06315|Implicit Deep Learning]]：两篇论文都研究隐式/均衡模型的前向不动点求解问题：1908.06315 用不动点迭代求解平衡方程并分析良定性；2609.24042 则把 DEQ 前向求解中的方向系数搜索改写为局部 QUBO 离散优化。二者共享同一核心问题——如何有效求解隐式模型的不动点方程。
- [[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]] — `uses_same_mechanism` → [[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]：两篇论文都基于深度均衡模型（DEQ）的定点求解与隐式微分机制：Q-DEQ 用 DEQ 定点建模与隐式微分训练，SheafDEQ 用正次齐次深度均衡更新与 Picard 迭代求唯一不动点。共享的具体机制是“将表示定义为定点方程并用隐式微分/迭代求解”，而非仅同属隐式模型主题。
- [[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]] — `uses_same_mechanism` → [[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]：两篇论文都使用隐式定义的定点方程与隐式微分来训练权重共享的循环/均衡模型：Q-DEQ 用 DEQ 定点求解与隐式微分，INN 用整条隐藏状态序列的隐式非线性方程组与隐式微分。共享的具体机制是“定点方程 + 隐式微分求解梯度”，而非宽泛的循环网络相似。
- [[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]] — `addresses_same_problem` → [[Papers/1908.06315|Implicit Deep Learning]]：两篇论文都研究隐式模型不动点方程的良定性（唯一解与收敛性）问题：1908.06315 给出基于 Perron-Frobenius 特征值的良定性充分条件；2609.30277 则在隐式 GNN 中通过正性、尺度不变与次齐次性证明唯一全局吸引均衡。二者共享同一核心问题——如何保证不动点方程有唯一解且迭代收敛。
- [[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]] — `addresses_same_problem` → [[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]：两文都直接研究循环/隐式 GNN 的均衡点性质：SheafDEQ 追求唯一全局吸引均衡并证明收敛，多吸引子 GNN 则论证唯一均衡是限制并主张多均衡作为资源；双方都在同一问题框架（隐式 GNN 的不动点良定性与表达能力）下给出对立立场，且各自卡片均提供了明确的问题陈述证据。
- [[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]] — `extends` → [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]：后作明确表示在 Jore and Liu 的集合值动力学视角基础上，进一步研究置换等变表示与循环 GNN 的消息传递实现，属于对前作理论框架的明确沿用与扩展。
- [[Papers/2610.18174|Looped Reasoning Finishes Earlier Than You Think]] — `addresses_same_problem` → [[Papers/2611.08977|Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model]]：两篇论文都针对循环推理模型缺乏可靠收敛/进展度量、难以判断何时停止循环的问题：QRR 指出慢振荡模式会延迟固定点收敛并据此设计商空间停止准则，EBR 明确指出既有循环模型缺乏显式进展度量、难以决定何时停止，并提出能量梯度下降与收敛停止。研究问题高度一致。
- [[Papers/2610.18174|Looped Reasoning Finishes Earlier Than You Think]] — `extends` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：QRR 明确以 FPRM 的循环 Transformer 块为主干，并针对 FPRM 的固定点停止准则对残余振荡敏感、慢振荡模式延迟收敛的局限，提出规范等变与商空间固定点残差停止机制，属于对 FPRM 的明确沿用与改进。
- [[Papers/2610.39701|DEQ-Stereo: Deep Euilibrium Video Stereo Matching via Adaptive Convergence]] — `extends` → [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]：DEQ-Stereo 明确将 DEQ-Flow 的深度平衡不动点框架与固定点复用思想迁移到视频立体匹配，并针对其复用最终预测导致刚性先验的问题提出 TST 改进，属于对前作的明确沿用与扩展。
- [[Papers/2611.02857|Solv3R: 3D Looped Transformer as a Multi-view Solver]] — `compares_with` → [[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]：两篇同期工作都研究循环Transformer用于多视图重建，并互相明确对比：Solv3R强调在持续迭代下保持精度与纠正扰动状态，LoopMap则指出Solv3R未能把额外计算转化为实质精度提升，且自身在增量/分层/多会话范式上优于Solv3R。
- [[Papers/2611.27610|Circular Predictive Coding Unlocks Effective Depth]] — `uses_same_mechanism` → [[Papers/2612.14418|RAM-i-DEQ: Physics-Informed Warm-Starting of Deep Equilibrium Models for Accelerated MRI Reconstruction]]：两篇论文都以深度平衡模型（DEQ）的隐式不动点方程作为核心机制：CPCN 证明其零能量平衡态等价于等价 DEQ 的固定点并用平衡传播近似隐式梯度；RAM-i-DEQ 则直接以惯性梯度下降求解 DEQ 的不动点并用隐式微分训练。共享“不动点/隐式微分”这一有辨识度的具体机制。
- [[Papers/2611.27610|Circular Predictive Coding Unlocks Effective Depth]] — `uses_same_mechanism` → [[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]：两篇都通过求解隐式固定点/平衡态方程定义网络状态，并用隐式微分求梯度：CPCN 证明零能量平衡态等价于 DEQ 固定点并用平衡传播近似隐式梯度；INN 用 Newton-Krylov 求解 H=F(H) 并通过隐式微分计算参数梯度。共享有辨识度的隐式固定点+隐式微分机制。
- [[Papers/2612.14418|RAM-i-DEQ: Physics-Informed Warm-Starting of Deep Equilibrium Models for Accelerated MRI Reconstruction]] — `extends` → [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]：RAM-i-DEQ 明确以 i-DEQ 为基础，沿用其惯性梯度下降、显式非凸正则与 JFB 训练框架，并新增预训练 RAM 热启动以加速不动点求解；目标论文也明确引用 i-DEQ 作为前作。

## 研究问题

详见 [[Research Questions/convergence|convergence 研究问题]]。

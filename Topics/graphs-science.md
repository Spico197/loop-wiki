---
type: topic
topic: graphs-science
---

# graphs-science

## 论文时间线

- 2020 · [[Papers/1910.10593|Neural Execution of Graph Algorithms]]
- 2020 · [[Papers/2009.06211|Implicit Graph Neural Networks]]
- 2022 · [[Papers/2209.11142|A Generalist Neural Algorithmic Learner]]
- 2024 · [[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]
- 2026 · [[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 2026 · [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 2026 · [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 2026 · [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]
- 2026 · [[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 2026 · [[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 2026 · [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 2026 · [[Papers/2608.14856|BRAID: Learning Equilibrium Maps in Interdependent Security Games via Weight-Tied Iterative Graph Neural Networks]]
- 2026 · [[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]
- 2026 · [[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]
- 2026 · [[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]]
- 2026 · [[Papers/2609.13920|Finite-Time Node Separation in Recurrent Graph Neural Networks with Persistent Gaussian Perturbations]]
- 2026 · [[Papers/2609.15932|Recurrent Graph Neural Networks with Set-Based Aggregation]]
- 2026 · [[Papers/2609.29755|On Growth and Form, and Function: Reusable Regulatory Handles Control Phenotypic Variation]]
- 2026 · [[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]
- 2026 · [[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]
- 2026 · [[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]
- 2026 · [[Papers/2610.07559|TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity]]
- 2026 · [[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]]
- 2026 · [[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 2026 · [[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 2026 · [[Papers/2610.18649|Tiny Recursive Message Passing]]
- 2026 · [[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 2026 · [[Papers/2610.24112|Looped GNNs Beyond Fixed Depth: Graph Size Generalization and Parameter-Efficient Adaptation]]
- 2026 · [[Papers/2610.26747|recAMPLIFY: Large-Scale Pretraining of Recursive Protein Language Models]]
- 2026 · [[Papers/2610.38479|Recurrent Bipartite Graph Neural Networks for QC-MDPC Error Decoding in McEliece Cryptosystems]]
- 2026 · [[Papers/2610.41819|ElTab: Elastically Looped Tabular Transformers]]
- 2026 · [[Papers/2611.25607|PSTO: A PDE-structured transport operator with shared implicit updates for multiscale CDR systems]]
- 2026 · [[Papers/2612.00301|Recurrence Strikes Back: Efficient Neural Decoding Beyond Transformers]]
- 2026 · [[Papers/2612.06822|LoopMOF: Looped Diffusion for All-Atom Generation of Metal-Organic Frameworks]]
- 2026 · [[Papers/2612.12434|RiboLoop: A parameter-efficient and interpretable RNA foundation Model]]

## 已验证的论文关系

- [[Papers/2009.06211|Implicit Graph Neural Networks]] — `addresses_same_problem` → [[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]：两篇论文都研究隐式 GNN 的均衡良定性与收敛保证问题。SheafDEQ 在 related_work 中直接引用 IGNN 作为通过算子范数/谱半径约束保证良定性的代表，并指出这类约束收窄了可学习的循环动力学，从而提出用正性、尺度不变与次齐次性替代谱约束。
- [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]] — `uses_same_mechanism` → [[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]：两文都以不动点方程定义隐式图模型输出并用根求解器求解：DEAR 将 GNN 处理器输出定义为不动点，量子注入工作把量子模块耦合进图 DEQ 的不动点算子，共享“隐式不动点求解”这一具体机制。
- [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都研究隐式图神经网络（DEQ），通过固定点迭代求解节点表示，并都关注将不同信号（量子或局部/全局交互）注入固定点算子，但具体注入方式和研究目标不同。
- [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]] — `uses_same_mechanism` → [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]：两篇论文均将预测建模为权重共享迭代动力学的不动点/吸引子求解：源论文HamEvo学习SCF单步更新算子并求其不动点，目标论文bifurcation models用权重共享动力学表示多稳定平衡点构成的吸引子集。共享“权重共享迭代映射+不动点/平衡点”这一有辨识度的具体机制。
- [[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]] — `addresses_same_problem` → [[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]：两文都直接研究循环/隐式 GNN 的均衡点性质：SheafDEQ 追求唯一全局吸引均衡并证明收敛，多吸引子 GNN 则论证唯一均衡是限制并主张多均衡作为资源；双方都在同一问题框架（隐式 GNN 的不动点良定性与表达能力）下给出对立立场，且各自卡片均提供了明确的问题陈述证据。
- [[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]] — `extends` → [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]：后作明确表示在 Jore and Liu 的集合值动力学视角基础上，进一步研究置换等变表示与循环 GNN 的消息传递实现，属于对前作理论框架的明确沿用与扩展。
- [[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]] — `uses_same_mechanism` → [[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]：两篇论文都把共享 Transformer 核心循环多次作为推理深度预算，并采用无参数输入再注入（Eco-RNA 的输入投影 B 与 δ 注入、Tab-Loop 的 X0 再注入）以及跨深度训练。共享机制具体且有辨识度。
- [[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]] — `uses_same_mechanism` → [[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]：两篇论文都采用 prelude/共享循环核心/coda 的循环深度架构，并在训练时从 Poisson–lognormal 分布采样终端深度、使用截断反向传播；Eco-RNA 明确引用 Geiping et al. 与 Prairie et al. 的深度采样与截断反向传播做法，TTF 也采用同一配方。共享机制具体且有辨识度。
- [[Papers/2610.26747|recAMPLIFY: Large-Scale Pretraining of Recursive Protein Language Models]] — `uses_same_mechanism` → [[Papers/2612.12434|RiboLoop: A parameter-efficient and interpretable RNA foundation Model]]：两篇论文都采用 prelude–权重共享循环 core–coda 的循环 Transformer 结构，在保持唯一参数数不变的前提下通过重复执行共享块增加有效深度。recAMPLIFY 明确拆分为非递归 prelude、r 层共享递归核心与非递归 coda；RiboLoop-Beta 明确为 Prelude + 六块 Core 重复 5 次 + Coda。

## 研究问题

详见 [[Research Questions/graphs-science|graphs-science 研究问题]]。

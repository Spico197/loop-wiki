---
type: topic
topic: implicit-layer
---

# implicit-layer

## 论文时间线

- 2019 · [[Papers/1909.01377|Deep Equilibrium Models]]
- 2020 · [[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 2021 · [[Papers/2111.05177|On Training Implicit Models]]
- 2025 · [[Papers/2502.07827|Implicit Language Models are RNNs: Balancing Parallelization and Expressivity]]
- 2026 · [[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 2026 · [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 2026 · [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 2026 · [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 2026 · [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 2026 · [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]]
- 2026 · [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]
- 2026 · [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]
- 2026 · [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 2026 · [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 2026 · [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 2026 · [[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]

## 已验证的论文关系

- [[Papers/1909.01377|Deep Equilibrium Models]] — `predecessor_of` → [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]：DEQ（1909.01377）是隐式模型的开创性工作，通过求解平衡点实现常数内存训练；Attractor Models（2605.12466）明确引用DEQ，并扩展其思想到输出嵌入空间，解决循环语言模型的稳定性问题。后者对前者有明确引用和沿用。
- [[Papers/2111.05177|On Training Implicit Models]] — `addresses_same_problem` → [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]：两篇论文都针对隐式模型（DEQ）训练中反向传播计算昂贵且不稳定的问题。幻影梯度提出近似梯度估计器来加速训练，而 i-DEQ 通过惯性动量与重启机制提高训练稳定性并加速推理。两者都旨在使 DEQ 训练更高效稳定。
- [[Papers/2111.05177|On Training Implicit Models]] — `uses_same_mechanism` → [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]：两篇论文都使用隐式微分和 Jacobian-free 反向传播来训练基于固定点的模型。幻影梯度提出近似梯度估计器，而 FP-MGM 使用随机无雅可比反向传播（SJFB），两者都避免通过求解轨迹反向传播，以降低训练成本。
- [[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]] — `uses_same_mechanism` → [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]：两篇论文都使用深度平衡模型（DEQ）和Anderson加速求解不动点，并通过隐式微分进行训练，共享相同的核心机制。
- [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]] — `uses_same_mechanism` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：两篇论文都利用权重共享的循环动力学，将迭代过程视为动力系统，并关注不动点或吸引子作为解。它们都使用权重共享的迭代映射，并研究其收敛性质。
- [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都研究隐式图神经网络（DEQ），通过固定点迭代求解节点表示，并都关注将不同信号（量子或局部/全局交互）注入固定点算子，但具体注入方式和研究目标不同。
- [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]] — `uses_same_mechanism` → [[Papers/2605.31215|Fixed-Point Masked Generative Modeling]]：两篇论文都使用深度平衡模型（DEQ）和固定点迭代机制，并采用无雅可比反向传播（JFB）进行训练。2605.19705 提出 i-DEQ 用于图像复原，2605.31215 提出 FP-MGM 用于掩码生成。两者共享 DEQ 的核心机制和训练技术，但应用领域不同。
- [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]] — `uses_same_mechanism` → [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]]：两篇论文都使用固定点方程作为核心机制：ANIE 将 fMRI 信号建模为固定点方程 T(u)+u_lat=u，HamEvo 将哈密顿量预测建模为学习 SCF 单步更新的不动点。两者都通过迭代求解固定点来获得最终结果，且都使用神经网络参数化的算子。
- [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]] — `uses_same_mechanism` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：两篇论文都使用固定点方程作为核心机制：ANIE 将 fMRI 信号建模为固定点方程 T(u)+u_lat=u，FPRM 将循环推理建模为固定点迭代并利用收敛作为停止信号。两者都通过迭代求解固定点来获得潜在表示或推理结果，且都强调非局部或全局交互。
- [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都使用固定点方程作为核心机制：ANIE 将 fMRI 信号建模为固定点方程 T(u)+u_lat=u，SILVA 网络将隐式层的固定点更新分解为刺激、局部交互、全局交互等组件。两者都通过迭代求解固定点来获得最终表示，且都强调非局部或全局交互。
- [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]] — `uses_same_mechanism` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：两篇论文都使用固定点迭代作为核心机制：HamEvo 将哈密顿量预测建模为学习 SCF 单步更新的不动点，FPRM 将循环推理建模为固定点迭代并利用收敛作为停止信号。两者都通过迭代求解固定点来获得最终结果，且都使用 Anderson 加速或类似技术。
- [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]] — `uses_same_mechanism` → [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]：两篇论文都使用深度平衡模型（DEQ）框架，通过迭代求解不动点，并采用Anderson加速和隐式微分。HamEvo明确将哈密顿量预测建模为学习SCF单步更新算子的不动点求解，而2607.11116研究带学习初始化的端口-哈密顿DEQ，两者共享DEQ的核心机制。
- [[Papers/2606.14498|A Fixed-Point Neural Operator for Size- and Functional-Transferable Hamiltonian Prediction]] — `uses_same_mechanism` → [[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]：两篇论文都使用深度平衡模型（DEQ）框架，通过隐式微分训练，并采用Anderson加速求解不动点。HamEvo将哈密顿量预测建模为不动点求解，2608.23725研究DEQ的隐式微分中的响应重整化，两者共享DEQ的核心机制。
- [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都研究深度均衡模型（DEQ）的固定点求解机制，并关注其内部动力学。2607.11116诊断端口-哈密顿DEQ的惰性恒等坍缩，2607.28989提出SILVA网络将固定点更新分解为刺激、局部交互、全局交互等组件，两者都深入分析DEQ的固定点更新结构，共享'固定点迭代+隐式微分'的具体机制。

## 研究问题

详见 [[Research Questions/implicit-layer|implicit-layer 研究问题]]。

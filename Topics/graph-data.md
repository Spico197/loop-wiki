---
type: topic
topic: graph-data
---

# graph-data

## 论文时间线

- 2026 · [[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 2026 · [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 2026 · [[Papers/2606.22462|Adaptive Recurrent Message Passing for Test Time Computing on Graphs]]
- 2026 · [[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 2026 · [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]
- 2026 · [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]
- 2026 · [[Papers/2608.14856|BRAID: Learning Equilibrium Maps in Interdependent Security Games via Weight-Tied Iterative Graph Neural Networks]]
- 2026 · [[Papers/2608.20083|SABET-QA: Temporal Knowledge Graph Question Answering]]

## 已验证的论文关系

- [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都研究隐式图神经网络（DEQ），通过固定点迭代求解节点表示，并都关注将不同信号（量子或局部/全局交互）注入固定点算子，但具体注入方式和研究目标不同。
- [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]] — `uses_same_mechanism` → [[Papers/2607.28989|SILVA Networks as Structured Implicit Layers and Vector Attractors via Dynamic Interaction Fields]]：两篇论文都研究深度均衡模型（DEQ）的固定点求解机制，并关注其内部动力学。2607.11116诊断端口-哈密顿DEQ的惰性恒等坍缩，2607.28989提出SILVA网络将固定点更新分解为刺激、局部交互、全局交互等组件，两者都深入分析DEQ的固定点更新结构，共享'固定点迭代+隐式微分'的具体机制。

## 研究问题

详见 [[Research Questions/graph-data|graph-data 研究问题]]。

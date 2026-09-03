---
type: topic
topic: theory
---

# theory

## 论文时间线

- 2025 · [[Papers/2410.01405|On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding]]
- 2025 · [[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]]
- 2026 · [[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 2026 · [[Papers/2604.15259|Stability and Generalization in Looped Transformers]]
- 2026 · [[Papers/2604.25551|On Halting vs Converging in Recurrent Graph Neural Networks]]
- 2026 · [[Papers/2605.06609|Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent]]
- 2026 · [[Papers/2605.07277|Bifurcation Models: Learning Set-Valued Solution Maps with Weight-Tied Dynamics]]
- 2026 · [[Papers/2605.09226|Quantum Injection Pathways for Implicit Graph Neural Networks]]
- 2026 · [[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 2026 · [[Papers/2605.30757|Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation]]
- 2026 · [[Papers/2606.00605|Looped Transformers with Layer Normalization Provably Learn the Power Method]]
- 2026 · [[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 2026 · [[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 2026 · [[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 2026 · [[Papers/2608.23725|Response Renormalization for Critical Deep Equilibrium Models]]
- 2026 · [[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 2026 · [[Papers/2608.31067|Universal Transformers for Circuit Computations: Perfect Length Generalization in Tiny Transformers]]

## 已验证的论文关系

- [[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]] — `addresses_same_problem` → [[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]：两篇论文都关注循环Transformer在增加循环深度时的训练稳定性问题。2605.26733提出通过Jacobian谱半径正则化稳定循环动力学，2606.18524分析残差缩放规则以保持前向传播稳定。两者都针对循环架构中深度增加导致的训练不稳定和超参数敏感问题，但解决方案不同。
- [[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]] — `addresses_same_problem` → [[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]：两篇论文都研究循环Transformer（权重共享）的残差缩放问题，以稳定训练并实现超参数迁移。2606.18524 提出因子化参数化 ε=λ/(N√L)，而 2607.13491 提出 DeepLoop 规则，将指数从 1/4 提高到 1/2。两者都针对共享权重导致的残差增长问题，但给出的缩放规则不同，属于同一问题的不同解决方案。

## 研究问题

详见 [[Research Questions/theory|theory 研究问题]]。

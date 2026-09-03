---
type: topic
topic: sequence-modeling
---

# sequence-modeling

## 论文时间线

- 2016 · [[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]]
- 2019 · [[Papers/1909.01377|Deep Equilibrium Models]]
- 2026 · [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]]
- 2026 · [[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 2026 · [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]]
- 2026 · [[Papers/2608.21207|Curriculum-Aware Interpolate-then-Refine: Learned Physiological Time-Series Imputation under Realistic Missingness]]

## 已验证的论文关系

- [[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]] — `predecessor_of` → [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]]：2604.27981 在相关工作部分明确讨论了 ACT 模型，指出其局限并作为其迭代精炼机制的对比。ACT 是早期自适应计算时间的工作，ITS-Mina 是后续应用该思想于时间序列预测的工作。
- [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]] — `uses_same_mechanism` → [[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]：两篇论文都采用共享权重的循环迭代细化机制：ITS-Mina 重复应用同一残差混合器堆栈 N 次，而 Looped SSMs 重复应用同一 SSM 块 L 次。两者都强调参数共享带来的参数效率，并都引用了 Universal Transformer 作为相关工作。

## 研究问题

详见 [[Research Questions/sequence-modeling|sequence-modeling 研究问题]]。

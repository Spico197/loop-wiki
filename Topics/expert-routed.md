---
type: topic
topic: expert-routed
---

# expert-routed

## 论文时间线

- 2023 · [[Papers/2310.07096|Sparse Universal Transformer]]
- 2024 · [[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]
- 2026 · [[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]]
- 2026 · [[Papers/2603.04971|Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation]]
- 2026 · [[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 2026 · [[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]]
- 2026 · [[Papers/2609.40316|Scaling Laws for Looped Mixture of Experts]]
- 2026 · [[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]
- 2026 · [[Papers/2610.12448|One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts]]
- 2026 · [[Papers/2611.03526|Library of Layers (LoL): Adaptively Ordering Transformer Layers at Runtime]]
- 2026 · [[Papers/2611.33952|DuoMI: Dual Mutual Information Regularization for Expert Reuse in Looped Transformers]]
- 2026 · [[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 2026 · [[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]

## 已验证的论文关系

- [[Papers/2310.07096|Sparse Universal Transformer]] — `predecessor_of` → [[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]：MoEUT 明确将 SUT 作为前作进行对比，指出 SUT 在标准语言建模任务上表现不佳、ACT 机制导致性能下降，并说明 MoEUT 通过层分组与 peri-layernorm 等方法克服了 SUT 的不足，构成明确的后作引用与对比证据。
- [[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]] — `addresses_same_problem` → [[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]：两篇论文都直接研究深度循环语言模型的可扩展性瓶颈：Dreamer指出隐藏尺寸瓶颈并用深度注意力缓解，Looped-MoE指出稠密FFN表达瓶颈并用稀疏MoE缓解，且双方都强调FLOP/参数匹配的公平比较，研究问题高度一致。
- [[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]] — `addresses_same_problem` → [[Papers/2601.21582|Depth-Recurrent Attention Mixtures: Giving Latent Reasoning the Attention it Deserves]]：两篇论文都聚焦于在严格匹配参数与每 token FLOPs 的条件下，隔离并评估循环/深度循环架构相对非循环 MoE 基线的真实收益；LoopMoE 强调首次在匹配总参数、FLOPs 与激活子层比例下做头对头比较，Dreamer 同样以 FLOP/参数/内存匹配为核心方法论。
- [[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]] — `addresses_same_problem` → [[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]]：两篇论文都聚焦循环MoE在匹配预算下能否带来真实收益这一核心问题：LoopMoE试图在严格匹配参数与FLOPs下隔离迭代计算贡献，LOOM则追问FLOPs匹配下循环MoE的额外迭代收益为何递减并尝试扩展到更深循环。研究问题高度一致。
- [[Papers/2610.01153|Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts]] — `extends` → [[Papers/2405.16039|MoEUT: Mixture-of-Experts Universal Transformers]]：LOOM 在相关工作部分明确引用 MoEUT，指出其只是把 Universal Transformer 扩展为带 MoE 层，并未稳定深层全块循环；LOOM 则针对循环 MoE 的方差增长与专家选择坍缩提出残差缩放、嵌入重注入、逐循环路由器等机制，使循环可扩展到 9–12 次，属于对 MoEUT 的明确延续与改进。

## 研究问题

详见 [[Research Questions/expert-routed|expert-routed 研究问题]]。

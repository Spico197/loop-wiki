---
type: topic
topic: adaptive-compute
---

# adaptive-compute

## 论文时间线

- 2025 · [[Papers/2409.15647|Looped Transformers for Length Generalization]]
- 2025 · [[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 2025 · [[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]]
- 2026 · [[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]]
- 2026 · [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 2026 · [[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]]
- 2026 · [[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 2026 · [[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]
- 2026 · [[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 2026 · [[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 2026 · [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]
- 2026 · [[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 2026 · [[Papers/2607.10110|Looped State-Space Language Models with Adaptive Exit-State Selection]]
- 2026 · [[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 2026 · [[Papers/2607.20519|Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts]]
- 2026 · [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 2026 · [[Papers/2608.09444|Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching]]
- 2026 · [[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]
- 2026 · [[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]
- 2026 · [[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]

## 已验证的论文关系

- [[Papers/2409.15647|Looped Transformers for Length Generalization]] — `uses_same_mechanism` → [[Papers/2606.18206|Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers]]：两篇论文都采用循环Transformer架构，通过重复应用共享模块进行深度推理，并都使用输入注入（input injection）来保持与原始输入的联系。2409.15647明确提到输入注入，2606.18206在方法中也有类似机制。
- [[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]] — `addresses_same_problem` → [[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]：两篇论文都研究循环Transformer（或深度循环）在推理时如何动态调整计算深度以适应不同输入或预算。CoLa通过MCTS在测试时跳过或重复层，而LoopFormer通过时间/步长条件化训练使模型在可变预算下工作。两者都关注固定深度架构的局限性和自适应深度的必要性。
- [[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]] — `addresses_same_problem` → [[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]：两篇论文都研究循环Transformer在可变计算预算下的自适应深度，前者通过自适应退出门控，后者通过预算条件化实现弹性深度。
- [[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]] — `uses_same_mechanism` → [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]：两篇论文都采用权重共享的循环Transformer块在潜在空间进行迭代推理，以实现自适应计算和测试时计算扩展。Ouro将同一层堆栈递归应用t次，RD-VLA使用权重共享的循环块进行迭代精炼，两者共享'循环深度'这一具体机制，且都通过门控或停止准则实现自适应计算。
- [[Papers/2511.08577|Think-at-Hard: Selective Latent Iterations to Improve Reasoning Language Models]] — `alternative_to` → [[Papers/2602.11451|LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation]]：两篇论文都针对循环Transformer中动态深度控制的问题，但采用不同方法：TaH通过神经决策器选择性跳过潜在迭代，而LoopFormer通过时间与步长条件化使模型适应不同预算。它们互为替代方案。
- [[Papers/2602.08864|Understanding Dynamic Compute Allocation in Recurrent Transformers]] — `uses_same_mechanism` → [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]：两篇论文都使用自适应计算时间（ACT）机制来决定递归步骤的停止。ANIRA-O使用在线停止机制，在每个循环步后预测停止概率；ReLIT也采用ACT机制，通过Halt Head预测基于置信度的停止概率。两者都在循环架构中动态决定计算深度，以实现高效推理。
- [[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]] — `predecessor_of` → [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]：2605.28919 提出分层循环推理模块（HRM）用于紧凑语言模型，2608.08113 明确引用HRM作为相关工作，指出其缺乏自然语言理解能力，并借鉴其递归推理思想，结合冻结LLM骨干解决语义鸿沟。
- [[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]] — `addresses_same_problem` → [[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]]：两篇论文都研究循环深度推理器在测试时增加迭代步数的影响。RecRec 关注推理深度可自由扩展，而 2608.18222 研究额外迭代可能改善、保持或降低答案质量，并探索如何通过训练目标控制动力学状态。两者都旨在让模型在测试时可靠地利用额外迭代。
- [[Papers/2608.18222|Think Shallow, Solve Deep: Controlling Recurrent Dynamics for Reliable Test-Time Depth]] — `addresses_same_problem` → [[Papers/2608.24136|Steering Recurrent Reasoners at Inference Time with Readout Feedback]]：两篇论文都研究循环推理模型在测试时利用额外迭代（深度）的行为，并都关注如何使额外迭代可靠地提升性能。2608.18222 通过测量动力学状态（settling/marginal/drifting）提出深度安全条件，2608.24136 则通过主动引导潜在轨迹（RoFB）来改进冻结的循环推理模型，两者都针对测试时深度扩展的可靠性问题。

## 研究问题

详见 [[Research Questions/adaptive-compute|adaptive-compute 研究问题]]。

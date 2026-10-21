---
type: topic
topic: partial
---

# partial

## 论文时间线

- 2020 · [[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 2022 · [[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]
- 2025 · [[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]
- 2026 · [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 2026 · [[Papers/2603.08391|Adaptive Loops and Memory in Transformers: Think Harder or Know More?]]
- 2026 · [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]]
- 2026 · [[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 2026 · [[Papers/2605.26106|Looped Diffusion Language Models]]
- 2026 · [[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 2026 · [[Papers/2606.06574|Skip a Layer or Loop It? Learning Program-of-Layers in LLMs]]
- 2026 · [[Papers/2606.09357|Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition]]
- 2026 · [[Papers/2607.06527|RSF-GLLM: Bridging the Semantic Gap in Multi-Hop Knowledge Graph QA via Recurrent Soft-Flow and Decoupled LLM Generation]]
- 2026 · [[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 2026 · [[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 2026 · [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 2026 · [[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 2026 · [[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]]
- 2026 · [[Papers/2608.21207|Curriculum-Aware Interpolate-then-Refine: Learned Physiological Time-Series Imputation under Realistic Missingness]]
- 2026 · [[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 2026 · [[Papers/2609.03181|Jina-OCR-v1: Efficient Document Parsing with Speculative Decoding and Dense Verifiable Rewards]]
- 2026 · [[Papers/2609.06746|Reason Through the Latent! Making Latent Visual Reasoning Necessary]]
- 2026 · [[Papers/2609.17251|Persistent Recurrent Memory Between Transformer Layers - Improves Language Model Generalization]]
- 2026 · [[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]
- 2026 · [[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]]
- 2026 · [[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]
- 2026 · [[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]
- 2026 · [[Papers/2609.31360|Programs-of-Layers in LLMs through the Lens of Cortical Areas]]
- 2026 · [[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]]
- 2026 · [[Papers/2609.37818|Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue]]
- 2026 · [[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]
- 2026 · [[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 2026 · [[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 2026 · [[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]

## 已验证的论文关系

- [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]] — `uses_same_mechanism` → [[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]：两篇论文都采用权重共享的递归模块在潜在空间进行迭代精炼，并配合截断时间反向传播（TBPTT）训练，使模型从任意初始化逐步精炼到稳定状态。这是有辨识度的具体机制共享，而非宽泛相似。
- [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]] — `uses_same_mechanism` → [[Papers/2605.26106|Looped Diffusion Language Models]]：两篇论文都采用共享参数迭代细化这一具体机制：将同一组权重（残差混合器堆栈 / 去噪 transformer 的 mid-block）重复应用多次以加深有效计算而不增加参数。ITS-Mina 明确将 Universal Transformers 和 Loop-Residual Networks 作为其迭代细化的来源，LoopMDM 同样基于循环 transformer 的权重共享。机制具有辨识度且双方均有原文证据。
- [[Papers/2606.06574|Skip a Layer or Loop It? Learning Program-of-Layers in LLMs]] — `alternative_to` → [[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]：两文都旨在冻结LLM、通过小型辅助网络在推理时增加计算/精炼，但路径不同：POLAR用预测网络生成层段跳过/重复程序，LRT用任务专用提议器加微型递归精炼器迭代修正连续潜在。二者构成同一问题下的替代方案。
- [[Papers/2606.06574|Skip a Layer or Loop It? Learning Program-of-Layers in LLMs]] — `extends` → [[Papers/2507.07996|Skip a Layer or Loop it? Test-Time Depth Adaptation of Pretrained LLMs]]：POLAR 明确将 Li et al. (2025)（即 CoLa）列为相关方法，指出其基于搜索、需要昂贵的逐输入程序发现，并在此基础上提出轻量预测网络直接生成执行程序，属于对 CoLa 的明确沿用与改进。
- [[Papers/2608.18230|Allocating Recurrent Compute in Looped Language Models]] — `addresses_same_problem` → [[Papers/2605.26106|Looped Diffusion Language Models]]：两篇论文都研究循环（looped）语言模型中“在块内循环哪个算子/子层”这一核心问题：LoopMDM 研究在掩码扩散 transformer 中应选择性循环哪些层（发现循环少量早期-中层最有效），MixerLoop 研究在循环语言模型块内应循环混合器还是 FFN（发现只循环 GDN 混合器即可保留大部分收益）。二者共享高度一致的研究问题——循环计算在块内的分配与选择性，而非仅泛泛同属循环主题。
- [[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]] — `uses_same_mechanism` → [[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]：两篇论文都使用权重共享的循环块来增加有效计算深度：2609.29768 在流匹配 TTS 中复用共享块段（如 CYCLE 9×2、SEQUENCE 9×2），2610.06949 在音频语言模型中用权重共享的循环潜变量块（RLB）迭代精炼表示。共享“权重跨迭代共享的循环块”这一具体机制。

## 研究问题

详见 [[Research Questions/partial|partial 研究问题]]。

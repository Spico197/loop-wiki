---
type: topic
topic: language-speech-multimodal
---

# language-speech-multimodal

## 论文时间线

- 2020 · [[Papers/universal-speech-transformer|Universal Speech Transformer]]
- 2021 · [[Papers/2012.04124|Parameter Efficient Multimodal Transformers for Video Representation Learning]]
- 2025 · [[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 2026 · [[Papers/2602.09080|Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models]]
- 2026 · [[Papers/2603.29057|LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition]]
- 2026 · [[Papers/2605.18464|PERL: Parameter Efficient Reasoning in CLIP Latent Space]]
- 2026 · [[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 2026 · [[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 2026 · [[Papers/2606.09357|Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition]]
- 2026 · [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 2026 · [[Papers/2607.18618|LatentMT: Machine Translation with Latent Reasoning]]
- 2026 · [[Papers/2607.22083|Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model]]
- 2026 · [[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 2026 · [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]
- 2026 · [[Papers/2608.11352|ODE-Based Transformer Decoders for Iterative Sign Language Translation]]
- 2026 · [[Papers/2608.18171|Looped Language Models Improve Compositional Tool Calling]]
- 2026 · [[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]
- 2026 · [[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]
- 2026 · [[Papers/2609.03181|Jina-OCR-v1: Efficient Document Parsing with Speculative Decoding and Dense Verifiable Rewards]]
- 2026 · [[Papers/2609.06746|Reason Through the Latent! Making Latent Visual Reasoning Necessary]]
- 2026 · [[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]]
- 2026 · [[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]
- 2026 · [[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]
- 2026 · [[Papers/2609.37818|Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue]]
- 2026 · [[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]
- 2026 · [[Papers/2609.39456|Mutual Equilibrium: Multimodal Representation Learning through Reciprocal Feedback]]
- 2026 · [[Papers/2610.01926|LAST: Looped Audio Spectrogram Transformer]]
- 2026 · [[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]
- 2026 · [[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]
- 2026 · [[Papers/2610.10625|Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models]]
- 2026 · [[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 2026 · [[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 2026 · [[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 2026 · [[Papers/2610.27559|Exploring Recurrent-Depth Language Models for Multitask Clinical Text Processing]]
- 2026 · [[Papers/2610.30824|Loop to Look Better: Learning Adaptive Depth for Question-Guided Perception in Vision-Language Models]]
- 2026 · [[Papers/2610.34563|Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks]]
- 2026 · [[Papers/2610.37833|Depth through Recurrence: Towards Ultra-Efficient On-Device ASR]]
- 2026 · [[Papers/2611.19827|When Does Reusing Layers Help Multimodal Embeddings?]]
- 2026 · [[Papers/2611.22728|LoopZip: Visual Token Compression for Efficient Looped Vision-Language Models]]
- 2026 · [[Papers/2611.25210|Recurrent Vision Language Models Solve the Shell Game]]
- 2026 · [[Papers/2611.25369|Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models]]
- 2026 · [[Papers/2611.40542|Thinking Deeper, Not Longer: Adaptive Looped Latent Reasoning for Video]]
- 2026 · [[Papers/2612.07682|Loop2Vec: Depth-Recurrent LLMs as Reasoning Retrievers]]
- 2026 · [[Papers/2612.16395|Thinking is Talking: Looped Transformers Natively Support Latent Communication]]

## 已验证的论文关系

- [[Papers/2603.29057|LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition]] — `uses_same_mechanism` → [[Papers/2610.01926|LAST: Looped Audio Spectrogram Transformer]]：两篇论文都以共享参数的循环 Transformer 块作为核心机制，用循环深度替代层堆叠；LA-Sign 在编码器-解码器上做循环精炼，LAST 在完整一遍后仅对类 token 做循环更新，机制具体且可辨识（共享块复用、状态反馈、循环次数作为计算旋钮），因此判为 uses_same_mechanism。
- [[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]] — `predecessor_of` → [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]]：2605.28919 提出分层循环推理模块（HRM）用于紧凑语言模型，2608.08113 明确引用HRM作为相关工作，指出其缺乏自然语言理解能力，并借鉴其递归推理思想，结合冻结LLM骨干解决语义鸿沟。
- [[Papers/2607.22083|Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model]] — `uses_same_mechanism` → [[Papers/2608.29376|Evaluating Tiny Recursive Models Across Training for Code Generation]]：两文都使用循环/权重共享 Transformer 块来在不增加参数的情况下增加有效深度：Nanbeige4.2-3B 的 Looped Transformer 与 TRM-AR 的递归共享两层块（有效深度20）。机制具体且双方均有原文证据。
- [[Papers/2607.22083|Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model]] — `uses_same_mechanism` → [[Papers/2610.01926|LAST: Looped Audio Spectrogram Transformer]]：两文都采用循环/权重共享 Transformer 架构：Nanbeige4.2-3B 使用 Looped Transformer 将隐藏状态再次通过同一层栈；LAST 复用同一组 Transformer 块做多遍循环。共享“复用同一层栈以固定参数增加有效深度”这一具体机制，且双方均有明确原文证据。
- [[Papers/2608.08113|Think Deep, Speak Once: ReLIT, A Recursive Latent Implicit Transformer Framework]] — `addresses_same_problem` → [[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]]：两篇论文都研究在冻结 LLM 骨干之外用轻量递归块在连续潜在空间迭代精炼推理状态，以替代显式 CoT 并解耦计算深度与模型规模，研究问题高度一致。
- [[Papers/2609.01117|Latent Recurrent Thoughts: Recurrent Refinement of Proposed Latents for Reasoning with Frozen LLMs]] — `uses_same_mechanism` → [[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]：两篇论文都采用“冻结大模型 + 小型循环局部更新模块迭代精炼潜在状态”的具体机制：LRT 用 TRM 式递归精炼器在冻结 LLM 前迭代修正潜在思维，LexLattice 用 8 步共享局部更新的二维神经细胞自动机在冻结 mT5 段向量上迭代整合证据，均以少量可训练参数通过循环局部更新实现全局计算。
- [[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]] — `addresses_same_problem` → [[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]：两篇论文都研究在冻结或固定参数化模型上通过额外循环深度换取推理时计算与性能提升：LARM 将循环深度作为 ASR 编码器的测试时计算轴，CoReLoop 则在冻结 SSL 检测器上通过受控循环精炼提升泛化，问题高度一致。
- [[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]] — `uses_same_mechanism` → [[Papers/2610.01926|LAST: Looped Audio Spectrogram Transformer]]：两篇论文都采用循环 Transformer 块（权重复用）来增加有效深度：2609.29768 在流匹配 TTS 中比较多种权重复用布局，2610.01926 在音频识别中复用共享块并仅更新类 token。共享“复用同一组 Transformer 块多次”的具体机制。
- [[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]] — `uses_same_mechanism` → [[Papers/2610.06949|AdaLoop: Adaptive-Depth Latent Reasoning for Audio Language Models]]：两篇论文都使用权重共享的循环块来增加有效计算深度：2609.29768 在流匹配 TTS 中复用共享块段（如 CYCLE 9×2、SEQUENCE 9×2），2610.06949 在音频语言模型中用权重共享的循环潜变量块（RLB）迭代精炼表示。共享“权重跨迭代共享的循环块”这一具体机制。
- [[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]] — `uses_same_mechanism` → [[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]：两文都研究在预训练/已有网络中通过跨层权重复用（循环深度）来减少参数并增加有效深度：前者在流匹配 TTS 中比较七种权重复用布局，后者在 VLM 中删除中间层后循环剩余层。共享“跨层权重复用/循环深度”这一具体机制，且都关注复用布局与参数效率。
- [[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]] — `addresses_same_problem` → [[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]：两篇论文都研究如何把循环/深度复用计算扩展到视觉-语言模型，并都在多模态理解基准上评估循环 VLM 的收益；LoopVL 提出循环 VLM 架构，RR-VLM 则明确把“不剪枝直接循环预训练 VLM”作为其对比路线之一，问题设定高度一致。
- [[Papers/2610.01926|LAST: Looped Audio Spectrogram Transformer]] — `uses_same_mechanism` → [[Papers/2012.04124|Parameter Efficient Multimodal Transformers for Video Representation Learning]]：LAST 与多模态 Transformer 论文都采用跨层/跨遍共享 Transformer 块参数以在不增加参数的前提下增加有效深度：前者复用同一组 K 个块做 R 遍并只更新类 token，后者让每个 Transformer 内部各层共享参数；共享的具体机制（权重跨层复用）一致且有辨识度。
- [[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]] — `addresses_same_problem` → [[Papers/2610.30824|Loop to Look Better: Learning Adaptive Depth for Question-Guided Perception in Vision-Language Models]]：两篇论文都指出 VLM 的视觉编码器通常只做一次任务无关的前向编码，视觉 token 在语言生成阶段固定不变，并都提出在预训练视觉编码器内部做问题条件化的共享权重循环，以按问题需求迭代精炼视觉表示。
- [[Papers/2611.22728|LoopZip: Visual Token Compression for Efficient Looped Vision-Language Models]] — `addresses_same_problem` → [[Papers/2611.25369|Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models]]：两篇论文都针对循环视觉语言模型在多次循环调用中视觉序列/视觉 KV 状态重复带来的显存与计算开销，分别从 token 压缩和循环轴 KV 折叠两个角度压缩视觉状态。
- [[Papers/2611.22728|LoopZip: Visual Token Compression for Efficient Looped Vision-Language Models]] — `applies_to` → [[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]：LoopZip 明确以 LoopVL-1B 为实验对象，在其循环视觉语言模型上做免训练视觉 token 压缩并报告性能与加速，属于将方法应用于该模型。
- [[Papers/2611.25369|Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models]] — `applies_to` → [[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]：FoldCache 明确以 LoopVL 为应用对象，在其权重共享循环模块上压缩视觉 KV 缓存，并报告在 LoopVL 上约一半前缀 KV 内存下匹配 FullKV 精度。
- [[Papers/2612.07682|Loop2Vec: Depth-Recurrent LLMs as Reasoning Retrievers]] — `extends` → [[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]：Loop2Vec 明确将 ReLoop-UME 列为最接近的检索系统，并指出其循环加在常规多模态骨干上、未测试预训练循环能否在 LLM2Embed 转换后存活；Loop2Vec 则把预训练为循环的 LLM 循环通道作为嵌入推理计算，属于对 ReLoop-UME 循环嵌入思路的明确沿用与推进。

## 研究问题

详见 [[Research Questions/language-speech-multimodal|language-speech-multimodal 研究问题]]。

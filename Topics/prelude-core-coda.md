---
type: topic
topic: prelude-core-coda
---

# prelude-core-coda

## 论文时间线

- 2016 · [[Papers/1511.04491|Deeply-Recursive Convolutional Network for Image Super-Resolution]]
- 2020 · [[Papers/1910.10593|Neural Execution of Graph Algorithms]]
- 2021 · [[Papers/2101.00234|Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers]]
- 2021 · [[Papers/2106.04537|Can You Learn an Algorithm? Generalizing from Easy to Hard Problems with Recurrent Networks]]
- 2022 · [[Papers/2202.05826|End-to-end Algorithm Synthesis with Recurrent Networks: Extrapolation without Overthinking]]
- 2022 · [[Papers/2209.11142|A Generalist Neural Algorithmic Learner]]
- 2025 · [[Papers/2402.13572|AlgoFormer: An Efficient Transformer Framework with Algorithmic Structures]]
- 2025 · [[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]
- 2025 · [[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]]
- 2025 · [[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]]
- 2025 · [[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]
- 2026 · [[Papers/2510.14961|Efficient Parallel Samplers for Recurrent-Depth Models]]
- 2026 · [[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]]
- 2026 · [[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 2026 · [[Papers/2604.21254|Hyperloop Transformers]]
- 2026 · [[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 2026 · [[Papers/2605.23872|Training-Free Looped Transformers]]
- 2026 · [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 2026 · [[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]]
- 2026 · [[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]]
- 2026 · [[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]
- 2026 · [[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 2026 · [[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]
- 2026 · [[Papers/2609.03379|RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory]]
- 2026 · [[Papers/2609.36636|What Makes Recurrence Effective in Looped Language Models?]]
- 2026 · [[Papers/2609.40305|Looped Diffusion Transformer]]
- 2026 · [[Papers/2610.04198|ALoDLM: Adaptively Looped Diffusion Language Models]]
- 2026 · [[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 2026 · [[Papers/2610.05538|LiFT: Loop Flow Transformers]]
- 2026 · [[Papers/2610.12582|One Model to Loop Them All: Elastic Latent Recurrence for Language Models]]
- 2026 · [[Papers/2610.13041|RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models]]
- 2026 · [[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]]
- 2026 · [[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]
- 2026 · [[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]
- 2026 · [[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]
- 2026 · [[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 2026 · [[Papers/2610.19220|Riding the Fixed-Point Curve: Image Classification in the Continuous Thought Machine]]
- 2026 · [[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]
- 2026 · [[Papers/2610.19975|LatentLoop: Scaling Looped MoE Models with Asymmetric Compute Allocation]]
- 2026 · [[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]
- 2026 · [[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]
- 2026 · [[Papers/2610.23036|Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design]]
- 2026 · [[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 2026 · [[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]

## 已验证的论文关系

- [[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]] — `uses_same_mechanism` → [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]：两篇论文都采用深度循环Transformer这一具体机制：2507.02199探测Huginn的深度循环架构（复用层增加每token计算深度），2605.30215将多视图重建显式化为单个共享循环Transformer块的K次递归应用。二者共享有辨识度的具体机制——在深度上重复应用共享Transformer块。
- [[Papers/2509.23314|Two-Scale Latent Dynamics for Recurrent-Depth Transformers]] — `addresses_same_problem` → [[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]：两篇论文都研究循环深度Transformer/循环LLM中如何决定何时停止潜在迭代（早停/自适应计算），以在延迟与质量之间取得权衡：前者提出基于二阶差分的早停准则，后者训练置信度头实现自适应早停。研究问题高度一致。
- [[Papers/2510.14961|Efficient Parallel Samplers for Recurrent-Depth Models]] — `addresses_same_problem` → [[Papers/towards-looped-models-done-right-part-ii|Towards Looped Models Done Right Part II: Rethinking at Fixed Points]]：两篇论文都聚焦循环/循环深度语言模型因重复循环带来的推理与训练成本问题：前者研究自回归生成时逐 token 串行执行全部循环导致推理慢，后者研究每次循环在训练、解码、预填充和 RL 中增加成本。研究问题高度一致，均试图削减循环深度带来的额外开销。
- [[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]] — `extends` → [[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]]：2511.07384 明确以 2502.05171（Geiping et al. 2025）的深度循环 Transformer 为前作，指出其从零预训练且训练时使用大量循环迭代导致训练慢，并在此基础上提出将已有预训练非循环模型改造为深度循环模型，属于对前作方法的明确沿用与改进。
- [[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]] — `alternative_to` → [[Papers/2605.23872|Training-Free Looped Transformers]]：两篇论文都研究循环Transformer以提升推理性能，但LoopUS需要后训练，而2605.23872无需训练，是两种不同的方法。
- [[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]] — `extends` → [[Papers/2511.07384|Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence]]：LoopUS 明确将 McLeish et al. (2025)（即 2511.07384）列为改造循环的前作，指出其依赖启发式层选择、缺乏基于表示动力学的原则性方法，并在此基础上提出块分解、选择性门控与随机深度监督来改进；属于对前作的明确沿用与改进。
- [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]] — `addresses_same_problem` → [[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]：两篇论文都研究循环/共享权重 Transformer 在预算匹配下是否真正带来架构优势，而非仅靠额外计算或参数。DéjàView 在三维重建中比较共享循环块与独立逐步骤参数变体，SMELT 在语言建模中匹配每 token FLOPs、总参数和 KV cache 后比较循环与未循环基线，研究问题高度一致。
- [[Papers/2606.01495|CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability]] — `addresses_same_problem` → [[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]：两篇论文都直接针对同一核心问题：标准 Transformer 深度与参数刚性耦合导致内存瓶颈，而朴素权重共享循环会损害性能，需要设计有效的循环深度架构。CART 与 GRT 都采用 prelude-core-coda 式共享循环结构并讨论参数效率，研究问题高度一致。
- [[Papers/2607.28751|ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding]] — `uses_same_mechanism` → [[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]：两篇论文都采用“将预训练Transformer切分为前缀/循环块/后缀，并对中间循环块做权重共享的深度循环”这一具体机制；ReLoop-UME明确把检索形成层作为参数共享循环块，2608.11233明确把模型切分为Prelude/Recurrent Block/Coda并做权重共享循环。机制具有辨识度，非宽泛相似。
- [[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]] — `alternative_to` → [[Papers/2608.11233|Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets]]：两篇论文都研究循环深度架构（前奏-共享核心-尾声 + 权重共享），但采取不同路线：2608.11233 通过外科手术式改造预训练稠密模型并施加精确中间状态监督来安装迭代机制；2608.15062 则从头设计带逐元素门控的循环 Transformer，以门控维持表示多样性并支持自然早期退出。二者构成同一设计空间中的替代方案，且 2608.15062 在相关工作比较中明确讨论了与改造/适配器路线的差异。
- [[Papers/2609.03379|RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory]] — `addresses_same_problem` → [[Papers/2610.04198|ALoDLM: Adaptively Looped Diffusion Language Models]]：两篇论文都针对“固定计算深度造成计算—难度失配”这一问题，提出在共享循环核心内按 token/样本难度自适应分配计算并学习退出策略。RecurTrace 用 oracle 蒸馏的序列级停机头；ALoDLM 用 ExitGate 与条件 NELBO 学习逐 token 退出深度。
- [[Papers/2610.05538|LiFT: Loop Flow Transformers]] — `addresses_same_problem` → [[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]：两篇论文都针对同一个具体问题：循环扩散 Transformer 在超出训练深度后性能退化，并研究如何通过监督设计使额外循环在推理时继续带来收益。LiFT 明确指出中间监督方法在超过训练深度后 FID 变差，LoopREG 也以“naive recurrence can degrade generation beyond its training depth”为出发点，二者研究问题高度一致。
- [[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]] — `uses_same_mechanism` → [[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]：两篇论文都把共享 Transformer 核心循环多次作为推理深度预算，并采用无参数输入再注入（Eco-RNA 的输入投影 B 与 δ 注入、Tab-Loop 的 X0 再注入）以及跨深度训练。共享机制具体且有辨识度。
- [[Papers/2610.13106|Scaling RNA Foundation Models through Iterative Refinement]] — `uses_same_mechanism` → [[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]：两篇论文都采用 prelude/共享循环核心/coda 的循环深度架构，并在训练时从 Poisson–lognormal 分布采样终端深度、使用截断反向传播；Eco-RNA 明确引用 Geiping et al. 与 Prairie et al. 的深度采样与截断反向传播做法，TTF 也采用同一配方。共享机制具体且有辨识度。

## 研究问题

详见 [[Research Questions/prelude-core-coda|prelude-core-coda 研究问题]]。

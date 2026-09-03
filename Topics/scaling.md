---
type: topic
topic: scaling
---

# scaling

## 论文时间线

- 2026 · [[Papers/2604.21106|How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models]]
- 2026 · [[Papers/2605.09165|Sparse Layers are Critical to Scaling Looped Language Models]]
- 2026 · [[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]]
- 2026 · [[Papers/2605.12466|Solve the Loop: Attractor Models for Language and Reasoning]]
- 2026 · [[Papers/2605.18797|Simply Stabilizing the Loop via Fully Looped Transformer]]
- 2026 · [[Papers/2605.20670|LT2: Linear-Time Looped Transformers]]
- 2026 · [[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]]
- 2026 · [[Papers/2605.23872|Training-Free Looped Transformers]]
- 2026 · [[Papers/2605.26106|Looped Diffusion Language Models]]
- 2026 · [[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]]
- 2026 · [[Papers/2606.04678|Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers]]
- 2026 · [[Papers/2606.18208|Looped World Models]]
- 2026 · [[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]
- 2026 · [[Papers/2606.29983|Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping]]
- 2026 · [[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]
- 2026 · [[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]
- 2026 · [[Papers/2607.16051|Loop the Loopies!]]
- 2026 · [[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]
- 2026 · [[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]]
- 2026 · [[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]
- 2026 · [[Papers/2608.26556|Dynamical phase selection controls compute scaling in looped transformers]]
- 2026 · [[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]
- 2026 · [[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]

## 已验证的论文关系

- [[Papers/2605.11011|LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models]] — `alternative_to` → [[Papers/2605.23872|Training-Free Looped Transformers]]：两篇论文都研究循环Transformer以提升推理性能，但LoopUS需要后训练，而2605.23872无需训练，是两种不同的方法。
- [[Papers/2605.20670|LT2: Linear-Time Looped Transformers]] — `uses_same_mechanism` → [[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]：两篇论文都使用循环Transformer架构，并共享'循环块迭代'机制：LT2循环共享块以增加有效深度，LOTUS循环处理潜在块R次以细化潜在表示。两者都强调循环次数对性能的影响，且都涉及推理时计算扩展。
- [[Papers/2605.26106|Looped Diffusion Language Models]] — `uses_same_mechanism` → [[Papers/2606.31779|Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers]]：两篇论文都使用循环Transformer机制，在推理时迭代共享层块，但分别应用于掩码扩散模型和潜在推理，且监督方式不同。
- [[Papers/2605.26106|Looped Diffusion Language Models]] — `uses_same_mechanism` → [[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]：两篇论文都研究循环Transformer架构，具体共享了'中间块循环'机制：LoopMDM将去噪Transformer分为head、mid-block、tail，mid-block为共享权重的循环块；SMELT采用prelude-recur-coda布局，循环中间一半层。两者都强调选择性循环中间层而非全栈，且都涉及循环次数对性能的影响。
- [[Papers/2605.26733|Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models]] — `addresses_same_problem` → [[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]]：两篇论文都关注循环Transformer在增加循环深度时的训练稳定性问题。2605.26733提出通过Jacobian谱半径正则化稳定循环动力学，2606.18524分析残差缩放规则以保持前向传播稳定。两者都针对循环架构中深度增加导致的训练不稳定和超参数敏感问题，但解决方案不同。
- [[Papers/2606.18524|On the Residual Scaling of Looped Transformers: Stability and Transferability]] — `addresses_same_problem` → [[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]]：两篇论文都研究循环Transformer（权重共享）的残差缩放问题，以稳定训练并实现超参数迁移。2606.18524 提出因子化参数化 ε=λ/(N√L)，而 2607.13491 提出 DeepLoop 规则，将指数从 1/4 提高到 1/2。两者都针对共享权重导致的残差增长问题，但给出的缩放规则不同，属于同一问题的不同解决方案。
- [[Papers/2607.13491|DeepLoop: Depth Scaling for Looped Transformers]] — `addresses_same_problem` → [[Papers/2607.27656|Looped Transformers with Source-Centered State Evolution]]：两篇论文都关注循环Transformer在深度外推或多次循环时的稳定性问题。DeepLoop 提出残差缩放规则以稳定训练，SCSE 通过源中心状态演化控制共享转换在输入条件参考点的响应。它们都试图解决循环共享块在多次应用时的不稳定或退化问题，但具体机制不同。
- [[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]] — `addresses_same_problem` → [[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]：两篇论文都研究循环Transformer在计算匹配下的性能。前者在视觉任务上比较循环与独立参数化深度，后者在语言建模上研究计算匹配的循环MoE。两者都关注循环架构的效率和扩展性，但领域不同。后者引用前者作为相关工作，指出其未控制额外FLOPs。
- [[Papers/2608.04879|Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision]] — `uses_same_mechanism` → [[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]]：两篇论文都研究循环Transformer，并采用前奏-共享-尾声架构或类似的分阶段循环设计，以解耦深度与参数。2608.04879使用单块循环ViT，2608.15062使用前奏-共享-尾声架构，两者共享'共享块循环'这一具体机制。
- [[Papers/2608.15062|RecurrentGPT: Expressive Depth through Recurrent Modulation in Transformers]] — `uses_same_mechanism` → [[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]]：两篇论文都采用递归权重共享的 Transformer 架构，通过共享层在深度上重复应用来解耦参数与计算量。2608.15062 提出门控循环 Transformer，使用前奏-共享-尾声架构和逐元素门控；2608.26973 提出 RecursiveGPT，使用递归共享块和分解嵌入。两者共享了递归权重共享这一核心机制。
- [[Papers/2608.26973|Squeezing More from Limited Data with Recursive Transformers]] — `uses_same_mechanism` → [[Papers/2609.01343|SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers]]：两篇论文都使用递归共享 Transformer 块（循环 Transformer）作为核心机制，通过重复应用共享块来增加有效深度。RecursiveGPT 在有限数据预训练中应用递归权重共享，SMELT 则在 MoE 架构中循环中间一半层。两者都涉及循环 Transformer 的设计和优化。

## 研究问题

详见 [[Research Questions/scaling|scaling 研究问题]]。

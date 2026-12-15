---
type: topic
topic: hierarchical
---

# hierarchical

## 论文时间线

- 2025 · [[Papers/2506.21734|Hierarchical Reasoning Model]]
- 2025 · [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]
- 2026 · [[Papers/2601.10679|Are Your Reasoning Models Reasoning or Guessing? A Mechanistic Analysis of Hierarchical Reasoning Models]]
- 2026 · [[Papers/2602.11698|SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion]]
- 2026 · [[Papers/2603.02193|Symbol-Equivariant Recurrent Reasoning Models]]
- 2026 · [[Papers/2603.05234|Recursive Inference Machines for Neural Reasoning]]
- 2026 · [[Papers/2603.08082|Tiny Autoregressive Recursive Models]]
- 2026 · [[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]
- 2026 · [[Papers/2604.17224|LASER: Low-Rank Activation SVD for Efficient Recursion]]
- 2026 · [[Papers/2604.18839|One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models]]
- 2026 · [[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]]
- 2026 · [[Papers/2605.19376|Generative Recursive Reasoning]]
- 2026 · [[Papers/2605.19943|Probabilistic Tiny Recursive Model]]
- 2026 · [[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]
- 2026 · [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]
- 2026 · [[Papers/2605.28919|CosmicFish-HRM: Adaptive Reasoning via Hierarchical Recurrent Mechanisms in Compact Language Models]]
- 2026 · [[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]]
- 2026 · [[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]]
- 2026 · [[Papers/2607.16237|Quantizing Recursive Reasoning Models]]
- 2026 · [[Papers/2609.01449|Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning]]
- 2026 · [[Papers/2609.11516|LoopVAE: Recurrent Depth Across Scales for Visual Tokenization]]
- 2026 · [[Papers/2609.22197|Dissecting Hierarchical Reasoning Models: A Mechanistic Study]]
- 2026 · [[Papers/2609.26487|When Recursive Models Finish Computing]]
- 2026 · [[Papers/2609.28809|Stream Recursion Model (SRM)]]
- 2026 · [[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]
- 2026 · [[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]
- 2026 · [[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 2026 · [[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]
- 2026 · [[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]
- 2026 · [[Papers/2610.13660|Pretraining and Test-Time Training Budgets Matter for ARC: A Controlled Study of VARC and TRM]]
- 2026 · [[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]
- 2026 · [[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]
- 2026 · [[Papers/2610.18547|Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners]]
- 2026 · [[Papers/2610.18649|Tiny Recursive Message Passing]]
- 2026 · [[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 2026 · [[Papers/2610.26666|Nested Shared-Operator Recursion on ARC-AGI-1: An Empirical Study of HRM, TRM and URM]]
- 2026 · [[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 2026 · [[Papers/2610.34157|LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth]]
- 2026 · [[Papers/2611.22737|Proximal Targets: Training Looped Refiners on Problems with Many Correct Answers]]
- 2026 · [[Papers/2611.25369|Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models]]
- 2026 · [[Papers/2611.28774|R2WM: Recursive Reasoning Wireless Model for Long-Horizon mmWave Beam Prediction]]
- 2026 · [[Papers/2611.28971|When Wrong Answers Remain Unsettled: Failure Dynamics in Recurrent Reasoners]]
- 2026 · [[Papers/openreview-chaingpt|ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates]]

## 已验证的论文关系

- [[Papers/2506.21734|Hierarchical Reasoning Model]] — `predecessor_of` → [[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]：目标论文明确基于源论文的HRM架构，将其扩展到语言建模预训练，并针对语言建模进行了改进（如MagicNorm、任务完成目标等）。源论文提出HRM用于复杂推理任务，目标论文则将其应用于高效预训练，是直接的架构沿用和扩展。
- [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]] — `predecessor_of` → [[Papers/2605.19943|Probabilistic Tiny Recursive Model]]：PTRM 论文明确以 TRM 为基础，针对其确定性递归陷入次优解的问题提出推理时注入噪声的改进方法，且无需重新训练即可应用于任何预训练 TRM。TRM 论文虽未提及 PTRM（因后者为后续工作），但 PTRM 对 TRM 的依赖和扩展关系明确。
- [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]] — `predecessor_of` → [[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]：HRM-Text 在相关工作部分明确引用并讨论 TRM，指出 TRM 探索更小的递归模型、层级与时间分离可带来有用的串行计算，但将其应用于语言仍具挑战；这是后作对前作的明确引用与对比，构成 predecessor_of 关系。
- [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]] — `uses_same_mechanism` → [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]：两篇论文都研究HRM和TRM这两种紧凑递归推理模型，并都关注其内部机制。TRM 提出简化HRM的递归推理模型；2605.20784 则对HRM和TRM进行机制分析，提出交互局部性框架。两者共享'HRM/TRM递归推理'这一具体模型机制。
- [[Papers/2601.10679|Are Your Reasoning Models Reasoning or Guessing? A Mechanistic Analysis of Hierarchical Reasoning Models]] — `extends` → [[Papers/2506.21734|Hierarchical Reasoning Model]]：2601.10679 明确以 HRM 为研究对象，分析其固定点假设被违反并提出数据增强、输入扰动、模型自举等扩展策略，将 Sudoku-Extreme 准确率从 55.0% 提升到 96.9%，属于对 HRM 的明确后续扩展。
- [[Papers/2601.10679|Are Your Reasoning Models Reasoning or Guessing? A Mechanistic Analysis of Hierarchical Reasoning Models]] — `predecessor_of` → [[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]：2610.16427 在引言中明确引用 Ren & Liu (2026)（即 2601.10679），将其对 HRM 虚假不动点的分析与自身对 TRM 坏盆地失败的分析并列，并指出前者未回答测试时重试应扰动答案状态还是推理状态，从而定位自身贡献。这是后作对前作的明确引用与对比证据，方向为 2601.10679 → 2610.16427。
- [[Papers/2602.11698|SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion]] — `addresses_same_problem` → [[Papers/2603.08082|Tiny Autoregressive Recursive Models]]：两篇论文都研究循环/递归 transformer 中迭代计算应如何组织以在固定计算预算下最大化性能：SpiralFormer 提出多分辨率递归调度以改善循环 transformer 的计算效率与层级依赖学习；2603.08082 则在匹配块传递预算下系统比较不同迭代计算放置（绑定/非绑定、单流/双流、平坦/层级）对泛化的影响。二者共享同一核心问题——循环架构中迭代计算的有效分配。
- [[Papers/2603.05234|Recursive Inference Machines for Neural Reasoning]] — `extends` → [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]：RIM 明确将 TRM 形式化为其框架中 Reweighter 为恒等函数的特例（SimRIM），并在此基础上引入非平凡重加权组件进行扩展，属于后作对前作的沿用与扩展。
- [[Papers/2603.08082|Tiny Autoregressive Recursive Models]] — `addresses_same_problem` → [[Papers/2604.14442|Hierarchical vs. Flat Iteration in Shared-Weight Transformers]]：两篇论文都在受控条件下研究共享权重循环/迭代精炼在自回归语言建模中是否有效，并比较平坦迭代与层级双速结构；问题高度一致，但实验设置与结论不同。
- [[Papers/2605.17811|One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer]] — `addresses_same_problem` → [[Papers/2605.20784|Interaction Locality in Hierarchical Recursive Reasoning]]：两篇论文都研究HRM和TRM等循环推理模型中高层(H)和低层(L)状态的功能角色，并质疑将H视为全局、L视为局部的假设。2605.17811通过不对称输入注入研究共享权重模型中是否涌现不同角色，2605.20784通过交互局部性测量框架检验H和L更新的空间范围。两者都关注H/L状态的实际计算角色，而非仅凭标签假设。
- [[Papers/2605.19376|Generative Recursive Reasoning]] — `addresses_same_problem` → [[Papers/2605.19943|Probabilistic Tiny Recursive Model]]：两篇论文都针对确定性递归模型（TRM/HRM 类）在推理时陷入单一吸引子/坏盆地、无法探索多解的问题，并都提出在推理时向隐状态注入随机性、并行采样多条轨迹来提升准确率。研究问题高度一致：如何用随机潜在轨迹突破确定性递归的收敛瓶颈。
- [[Papers/2605.19376|Generative Recursive Reasoning]] — `uses_same_mechanism` → [[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]：两文都基于Tiny Recursive Model式共享权重递归骨干，并采用深度监督与截断递归（仅最后循环带梯度）训练；目标文明确以TRM为骨干并沿用该机制，GRAM也明确使用深度监督与截断梯度。
- [[Papers/2605.19376|Generative Recursive Reasoning]] — `uses_same_mechanism` → [[Papers/2610.18649|Tiny Recursive Message Passing]]：两文都采用递归/循环共享权重骨干配合深度监督与截断梯度传播来训练极深迭代计算；GRAM明确使用深度监督与截断梯度，目标文也明确移植深监督与截断递归机制，机制具体且可辨识。
- [[Papers/2605.19943|Probabilistic Tiny Recursive Model]] — `transfers_idea_from` → [[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]：TRM4CO 明确沿用 PTRM 的宽度轴测试时计算机制：在每一步对潜状态注入高斯噪声并批量并行 K 份副本，并直接引用 Sghaier et al. (2026)（即 PTRM）。
- [[Papers/2606.03741|When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning]] — `extends` → [[Papers/2605.20613|HRM-Text: Efficient Pretraining Beyond Scaling]]：2606.03741 明确以 HRM 骨干为基础，指出 HRM 两层协调是隐式的、缺乏中期意图信号，并在此基础上增加封建式管理器-工人子目标接口，属于对 HRM 架构的明确扩展。
- [[Papers/2606.26488|What Survives When You Compress a Recursive Reasoner for the Edge?]] — `addresses_same_problem` → [[Papers/2607.16237|Quantizing Recursive Reasoning Models]]：两篇论文都研究权重共享递归推理模型（TRM/HRM）在低比特量化下的行为，核心问题都是量化误差在递归循环中累积导致推理崩溃，并寻找无需重训的恢复方案。
- [[Papers/2609.11516|LoopVAE: Recurrent Depth Across Scales for Visual Tokenization]] — `uses_same_mechanism` → [[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]：两篇论文都把 TRM 式权重共享递归推理器作为核心组件：LoopVAE 在视觉 tokenizer 中复用共享核心块，PaTh 则把 TRM 式递归推理器嵌入去噪步，二者共享同一递归精炼机制。
- [[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]] — `extends` → [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]]：TRM4CO 明确以 TRM 为骨干（两个权重共享 Transformer 块、潜状态 z 与答案状态 y 的递归、深度监督），并将其扩展到图感知注意力与组合优化任务，属于对 TRM 的直接沿用与扩展。
- [[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]] — `uses_same_mechanism` → [[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]：两篇论文都明确以 Tiny Recursive Model (TRM) 的权重共享两状态（潜状态 z 与答案状态 y）递归精化作为核心机制，并沿用深度监督与自适应停机，机制具体且有辨识度。
- [[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]] — `uses_same_mechanism` → [[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]：两篇都明确采用 TRM 的权重共享递归精化机制：维护推理状态与答案状态、在深度监督步内多次更新隐状态再读出答案，并沿用 TRM 的自适应停机头。这是有辨识度的具体机制共享，而非宽泛的“循环”相似。
- [[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]] — `uses_same_mechanism` → [[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]：两文都采用“共享 Transformer 块递归精炼潜状态、并在递归间 detach 潜状态以截断梯度”的具体机制；RELAGRAM 明确以 TRM 式递归为背景，TRP 也明确沿用 TRM 的截断梯度方案，机制辨识度足够。
- [[Papers/2611.25369|Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models]] — `applies_to` → [[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]：FoldCache 明确以 LoopVL 为应用对象，在其权重共享循环模块上压缩视觉 KV 缓存，并报告在 LoopVL 上约一半前缀 KV 内存下匹配 FullKV 精度。
- [[Papers/2611.28971|When Wrong Answers Remain Unsettled: Failure Dynamics in Recurrent Reasoners]] — `compares_with` → [[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]：2611.28971 在相关工作中直接讨论 Illouz 的答案状态重采样（即 2610.16427 的 GAR），并明确说明其注入位点比较是独立的 HRM 测试、未复现该设置，构成明确的对比关系。

## 研究问题

详见 [[Research Questions/hierarchical|hierarchical 研究问题]]。

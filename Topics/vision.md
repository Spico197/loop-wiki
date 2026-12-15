---
type: topic
topic: vision
---

# vision

## 论文时间线

- 2016 · [[Papers/1511.04491|Deeply-Recursive Convolutional Network for Image Super-Resolution]]
- 2020 · [[Papers/2006.08656|Multiscale Deep Equilibrium Models]]
- 2022 · [[Papers/2111.05297|Sliced Recursive Transformer]]
- 2022 · [[Papers/2111.14576|Recurrent Vision Transformer for Solving Visual Reasoning Problems]]
- 2022 · [[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]
- 2026 · [[Papers/2602.02156|LoopViT: Scaling Visual ARC with Looped Transformers]]
- 2026 · [[Papers/2604.09168|ELT: Elastic Looped Transformers for Visual Generation]]
- 2026 · [[Papers/2604.11279|A Deep Equilibrium Network for Hyperspectral Unmixing]]
- 2026 · [[Papers/2605.01220|Visual Implicit Autoregressive Modeling]]
- 2026 · [[Papers/2605.03999|RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction]]
- 2026 · [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]
- 2026 · [[Papers/2607.00774|Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers]]
- 2026 · [[Papers/2608.09888|BDH-CQ: In-Context Learning with Recurrent Latent Reasoning]]
- 2026 · [[Papers/2608.13141|MergeOver: Post-Training Token Merging for Recursive Vision Transformers]]
- 2026 · [[Papers/2608.20524|Frozen CLIP Priors for Robust Self-Supervised Poisson Inverse Problems]]
- 2026 · [[Papers/2609.03216|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]]
- 2026 · [[Papers/2609.11516|LoopVAE: Recurrent Depth Across Scales for Visual Tokenization]]
- 2026 · [[Papers/2609.13688|SONAR: A Structure-Consistent Neural Operator for Null-Space-Aware Sparse View CT Reconstruction]]
- 2026 · [[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]
- 2026 · [[Papers/2609.33270|Structured Sparse Memory for Recurrent Reasoning]]
- 2026 · [[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]]
- 2026 · [[Papers/2609.40305|Looped Diffusion Transformer]]
- 2026 · [[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]
- 2026 · [[Papers/2610.05538|LiFT: Loop Flow Transformers]]
- 2026 · [[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]
- 2026 · [[Papers/2610.12448|One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts]]
- 2026 · [[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]
- 2026 · [[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]
- 2026 · [[Papers/2610.28339|HistoLoop: Iterative Contextual Inference with a Looped Transformer for Histology-Based Spatial Gene Expression Prediction]]
- 2026 · [[Papers/2610.30007|Multiclass Boundary Refinement with Neural Cellular Automata for Remote Sensing Land Cover Segmentation]]
- 2026 · [[Papers/2611.08236|Beyond Quadratic Attention: Separable Gaussian Operators for ODE Vision Transformers]]
- 2026 · [[Papers/2611.14947|One Block Is Enough: LoopMR for Accelerated MRI Reconstruction]]
- 2026 · [[Papers/2611.22757|LoopPrune: Recurrent Pruning for Looped Diffusion Transformers]]
- 2026 · [[Papers/2611.23446|Where Global Context and Weight Sharing Work in Compact Vision Backbones]]
- 2026 · [[Papers/2611.28575|LoopSight: Looped Vision Transformers with Gated Prediction Memory]]
- 2026 · [[Papers/2611.29180|loopxDINO: Dense Visual Prediction via Iterative Latent Reasoning]]
- 2026 · [[Papers/2611.30844|DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers]]
- 2026 · [[Papers/2611.31977|Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth]]
- 2026 · [[Papers/2611.32067|LoopDVR: Looped Transformer for Efficient Dense Visual Recognition]]
- 2026 · [[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 2026 · [[Papers/2611.41582|Mixture of Looped Modalities]]
- 2026 · [[Papers/2612.02451|Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers]]
- 2026 · [[Papers/2612.09015|JELLO: Learning to Loop Diffusion Transformers for Reward Alignment]]
- 2026 · [[Papers/2612.09152|LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation]]
- 2026 · [[Papers/2612.10823|TinyLoop: Selective Block Looping Makes Parameter-Efficient DiTs]]
- 2026 · [[Papers/2612.14418|RAM-i-DEQ: Physics-Informed Warm-Starting of Deep Equilibrium Models for Accelerated MRI Reconstruction]]
- 2026 · [[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]

## 已验证的论文关系

- [[Papers/2111.05297|Sliced Recursive Transformer]] — `uses_same_mechanism` → [[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]：两文都在视觉 Transformer 中沿深度方向递归复用共享权重以提升参数利用率，且都引入非共享/异质化组件来避免共享导致的表征退化（SReT 的非线性投影层 NLL，Edge-RecViT 的 token 级动态递归路径），机制高度对应。
- [[Papers/2111.14576|Recurrent Vision Transformer for Solving Visual Reasoning Problems]] — `uses_same_mechanism` → [[Papers/2607.00774|Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers]]：两篇论文都采用“共享 Transformer 块参数并沿深度维重复应用”的递归权重共享机制：RViT 在 T 层间共享编码器权重形成循环编码器；SoftMoR 的 SR-ViT 把中间 Transformer 块组织为递归单元，参数跨递归步复用。二者共享的是有辨识度的具体机制（递归权重共享），而非泛泛的 Transformer 相似。
- [[Papers/2111.14576|Recurrent Vision Transformer for Solving Visual Reasoning Problems]] — `uses_same_mechanism` → [[Papers/2608.13141|MergeOver: Post-Training Token Merging for Recursive Vision Transformers]]：两篇论文都采用递归权重共享的 Transformer 机制：RViT 在深度维共享编码器权重形成循环编码器；MergeOver 作用于权重共享的 Sliced Recursive Transformer（SReT），其核心是把序列递归路由过相同块、跨连续循环冻结参数。二者共享“递归/循环权重共享 Transformer”这一具体机制。
- [[Papers/2111.14576|Recurrent Vision Transformer for Solving Visual Reasoning Problems]] — `uses_same_mechanism` → [[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]：两篇论文都采用“在深度维共享 Transformer 编码器权重、形成循环/递归 Transformer”这一具体机制：RViT 在所有 T 层间共享编码器权重形成循环编码器；Edge-RecViT 的递归 Transformer 由 head、共享 hidden、tail 三组参数构成，token 在共享 hidden 中迭代。共享深度维权重是二者可辨识的共同机制，而非宽泛的“都是 Transformer”。
- [[Papers/2602.02156|LoopViT: Scaling Visual ARC with Looped Transformers]] — `uses_same_mechanism` → [[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]：两者都采用权重共享的循环 Transformer 主干反复精化潜状态，并以动态停机/自适应退出控制计算深度；Loop-ViT 用熵阈值退出，Spatial-TRM 沿用 TRM 的学习停机头（ACT 思想），机制高度可辨识。
- [[Papers/2605.01220|Visual Implicit Autoregressive Modeling]] — `uses_same_mechanism` → [[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]：VIAR 与 implicit slot attention 都采用 Jacobian-Free / 一阶 Neumann 近似来训练不动点层：VIAR 使用随机多步 JFB，而 implicit slot attention 的一阶 Neumann 截断等价于在不动点上再应用一次更新并反传，二者共享同一隐式微分梯度机制。
- [[Papers/2605.01220|Visual Implicit Autoregressive Modeling]] — `uses_same_mechanism` → [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]：VIAR 与 i-DEQ 都以深度平衡模型（DEQ）的不动点层替代深层显式堆叠，并用 Jacobian-Free 反传训练；共享机制具体且可辨识（隐式不动点求解 + JFB），故判为 uses_same_mechanism。
- [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]] — `uses_same_mechanism` → [[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]：两篇论文都把迭代精炼/优化过程视为不动点并用隐式微分训练，且都采用 Jacobian-Free / 一阶 Neumann 近似（在不动点上再应用一次更新并反传）作为核心梯度机制；i-DEQ 明确使用 JFB，而 implicit slot attention 的一阶 Neumann 截断正是同一机制。
- [[Papers/2609.03216|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]] — `addresses_same_problem` → [[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]：两篇论文都针对 ViT 推理成本高、固定计算分配忽略输入差异的问题，提出在单一共享主干内按输入难度动态分配计算的自适应高效 ViT 方案；ProgResViT 沿分辨率与宽度轴渐进，Edge-RecViT 沿 token 级递归深度轴分配，研究问题高度一致。
- [[Papers/2609.11516|LoopVAE: Recurrent Depth Across Scales for Visual Tokenization]] — `uses_same_mechanism` → [[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]：两篇论文都把 TRM 式权重共享递归推理器作为核心组件：LoopVAE 在视觉 tokenizer 中复用共享核心块，PaTh 则把 TRM 式递归推理器嵌入去噪步，二者共享同一递归精炼机制。
- [[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]] — `uses_same_mechanism` → [[Papers/2609.40305|Looped Diffusion Transformer]]：两篇论文都采用“共享 Transformer 块在单次前向内重复执行”的循环计算机制：LoopTrack 保留 M 个块构成共享循环单元循环 K 次，Looped-DiT 把中间 5 个 MMDiT 块以共享参数重复 N 次；共享块循环是具体可辨识的机制而非宽泛相似。
- [[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]] — `uses_same_mechanism` → [[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]：两篇论文都把 Transformer 块设为共享参数的循环单元，在单次前向/单次评估内重复执行同一组权重以增加有效深度而不增加参数副本；LoopTrack 用共享循环单元做模板-搜索交互，LoopREG 用共享循环块做扩散去噪精化，机制具体且可辨识。
- [[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]] — `uses_same_mechanism` → [[Papers/2611.14947|One Block Is Enough: LoopMR for Accelerated MRI Reconstruction]]：两篇论文都采用“共享参数的 Transformer 块循环执行”这一具体机制来替代逐层独立参数堆叠：LoopTrack 保留 M 个 Transformer 块构成共享循环单元并循环 K 次执行模板-搜索交互；LoopMR 在每次迭代复用同一个 Restormer 块。二者共享可辨识的循环权重共享机制，但任务领域不同（视觉跟踪 vs MRI 重建），因此不构成同一问题或前后作关系。
- [[Papers/2610.05538|LiFT: Loop Flow Transformers]] — `addresses_same_problem` → [[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]：两篇论文都针对同一个具体问题：循环扩散 Transformer 在超出训练深度后性能退化，并研究如何通过监督设计使额外循环在推理时继续带来收益。LiFT 明确指出中间监督方法在超过训练深度后 FID 变差，LoopREG 也以“naive recurrence can degrade generation beyond its training depth”为出发点，二者研究问题高度一致。
- [[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]] — `uses_same_mechanism` → [[Papers/2610.17877|LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers]]：两篇都把权重共享的循环块作为推理期增加有效深度的核心机制：同一组参数被反复调用以精化隐状态，且都强调额外循环计算不增加权重副本。虽然应用领域（扩散视觉推理 vs 扩散图像生成）不同，但共享的“共享块重复调用以增加有效深度”机制具体且有辨识度。
- [[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]] — `uses_same_mechanism` → [[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]：两篇都明确采用 TRM 的权重共享递归精化机制：维护推理状态与答案状态、在深度监督步内多次更新隐状态再读出答案，并沿用 TRM 的自适应停机头。这是有辨识度的具体机制共享，而非宽泛的“循环”相似。
- [[Papers/2611.32067|LoopDVR: Looped Transformer for Efficient Dense Visual Recognition]] — `addresses_same_problem` → [[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]：两文都研究循环 Transformer 在匹配计算/参数预算下如何保持有效训练与竞争力，并都通过结构化残差/适配器为共享块提供深度特定行为；2611.32067 用 Loop Adapter 与分组共享，2611.36567 用模块级与访问级残差系数。共同问题是循环共享下的参数—性能权衡与深度特定化。
- [[Papers/2611.41582|Mixture of Looped Modalities]] — `extends` → [[Papers/2610.05538|LiFT: Loop Flow Transformers]]：MoLo 明确沿用 LiFT 的深度依赖监督思想，并将其从单模态扩展到多模态独立深度网格，属于对 LiFT 的扩展。
- [[Papers/2611.41582|Mixture of Looped Modalities]] — `shares_bottleneck` → [[Papers/2612.09152|LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation]]：两篇论文都指出循环 Transformer 的循环次数是全局单一设置、无法按内容/模态分配深度：MoLo 批评 Looped-DiT 中单一循环次数同时支配图像与文本，LoopHR 批评 Looped-DiT 的循环次数是推理时选择的单一设置、未按窗口内容分配深度。二者共享“循环深度不可按内容分配”这一具体瓶颈，但研究问题不同（多模态深度解耦 vs 高分辨率外推），故不判为 addresses_same_problem。
- [[Papers/2612.14418|RAM-i-DEQ: Physics-Informed Warm-Starting of Deep Equilibrium Models for Accelerated MRI Reconstruction]] — `extends` → [[Papers/2605.19705|i-DEQ: A stable inertial deep equilibrium model for image restoration]]：RAM-i-DEQ 明确以 i-DEQ 为基础，沿用其惯性梯度下降、显式非凸正则与 JFB 训练框架，并新增预训练 RAM 热启动以加速不动点求解；目标论文也明确引用 i-DEQ 作为前作。

## 研究问题

详见 [[Research Questions/vision|vision 研究问题]]。

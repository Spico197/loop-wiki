---
type: topic
topic: embodied-other
---

# embodied-other

## 论文时间线

- 2025 · [[Papers/2605.12578|Recurrent Transformer-Based Near- and Far-Field THz Wideband Channel Estimation for UM-MIMO]]
- 2026 · [[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]
- 2026 · [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]]
- 2026 · [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]]
- 2026 · [[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]
- 2026 · [[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]
- 2026 · [[Papers/2605.20389|Nonlocal operator learning for fMRI encoding and decoding tasks]]
- 2026 · [[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]]
- 2026 · [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 2026 · [[Papers/2606.18208|Looped World Models]]
- 2026 · [[Papers/2607.02491|G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models]]
- 2026 · [[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]
- 2026 · [[Papers/2607.12945|RecRec: Latent Interests Recursive Reasoning for Sequential Recommendation]]
- 2026 · [[Papers/2608.06727|bioMoR: Biology-Guided Mixture-of-Recursions for Effective Genomic Learning]]
- 2026 · [[Papers/2608.21207|Curriculum-Aware Interpolate-then-Refine: Learned Physiological Time-Series Imputation under Realistic Missingness]]
- 2026 · [[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]
- 2026 · [[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]
- 2026 · [[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]]
- 2026 · [[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]
- 2026 · [[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]
- 2026 · [[Papers/2609.37432|Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning]]
- 2026 · [[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]
- 2026 · [[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]
- 2026 · [[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]
- 2026 · [[Papers/2610.30128|Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation]]
- 2026 · [[Papers/2610.33288|Tiny Recursive Policy: Recursive Latent Refinement for Visuomotor Control]]
- 2026 · [[Papers/2610.34157|LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth]]
- 2026 · [[Papers/2611.10822|Learning When to Think: Adaptive Internal Computation for Reinforcement Learning]]
- 2026 · [[Papers/2611.11275|WiFo-R: Wireless Foundation Model with Recurrent Channel Representation]]
- 2026 · [[Papers/2611.25595|LoopedWAM: Looped World Action Models for Elastic Inference]]
- 2026 · [[Papers/2611.28774|R2WM: Recursive Reasoning Wireless Model for Long-Horizon mmWave Beam Prediction]]
- 2026 · [[Papers/2611.29462|MoR4Rec: Mixture-of-Recursion for Sequential Recommendation]]
- 2026 · [[Papers/2611.33722|Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models]]
- 2026 · [[Papers/2611.34199|Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers]]
- 2026 · [[Papers/2611.36219|Looped-WAM: Efficient Robotic Manipulation via Looped World Action Modeling]]
- 2026 · [[Papers/2611.41903|LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control]]
- 2026 · [[Papers/2612.06316|LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers]]
- 2026 · [[Papers/2612.12107|RecScale: Stack Less, Loop More for Parameter-Efficient Scaling in Sequential Recommendation]]

## 已验证的论文关系

- [[Papers/2602.07845|Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning]] — `uses_same_mechanism` → [[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]：两篇论文都采用权重共享的递归模块在潜在空间进行迭代精炼，并配合截断时间反向传播（TBPTT）训练，使模型从任意初始化逐步精炼到稳定状态。这是有辨识度的具体机制共享，而非宽泛相似。
- [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]] — `uses_same_mechanism` → [[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]：两篇论文都采用共享权重的循环迭代细化机制：ITS-Mina 重复应用同一残差混合器堆栈 N 次，而 Looped SSMs 重复应用同一 SSM 块 L 次。两者都强调参数共享带来的参数效率，并都引用了 Universal Transformer 作为相关工作。
- [[Papers/2604.27981|ITS-Mina: A Harris Hawks Optimization-Based All-MLP Framework with Iterative Refinement and External Attention for Multivariate Time Series Forecasting]] — `uses_same_mechanism` → [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]：两篇论文都采用“权重共享的迭代细化”这一具体机制：ITS-Mina 将同一残差混合器堆栈重复应用 N 次以加深有效计算而不增加参数；MPCoT 对每个潜在假设用共享细化算子 F_theta 展开 K 步残差更新。两者共享可辨识的权重绑定迭代细化机制，而非仅宽泛的“循环/Transformer”相似。
- [[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]] — `uses_same_mechanism` → [[Papers/2605.16048|Looped SSMs: Depth-Recurrence and Input Reshaping for Time Series Classification]]：两篇论文都探索了循环（looped）或递归（recursive）架构，通过重复使用同一层或块来提升参数效率。前者构建循环单层模型nanoTabPFN_looped，后者提出循环SSM。两者都利用深度循环（depth-recurrence）机制，但应用于不同模型（Transformer vs SSM）。共享的具体机制是深度循环。
- [[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]] — `shares_bottleneck` → [[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]：两篇论文都指出循环/递归架构在固定训练深度下存在深度特化或计算配置固定的问题：RecViT 的轻量化方法参数缩减比例训练后固定、无法在推理时按输入与信道条件调整，因而提出动态深度调整；FlexLoop 发现固定深度训练的循环策略存在严重循环深度特化，可靠决策集中在训练深度附近，因而提出深度弹性后训练与按状态自适应停止。二者共享“循环深度固定导致推理计算不可弹性调整”的瓶颈，但任务领域不同。
- [[Papers/2606.00114|Recursive Vision Transformer with Dynamic Depth and Width Adjustment for Resource-Efficient Image Semantic Communication]] — `uses_same_mechanism` → [[Papers/2610.30128|Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation]]：两文均以共享权重的递归Transformer块为核心，并基于停止分数/门控实现自适应深度早退，机制高度一致。
- [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]] — `uses_same_mechanism` → [[Papers/2607.10541|RecRec: Recursive Refinement for Sequential Recommendation]]：两篇论文都采用“共享递归模块多步精炼潜在状态 + 深度监督”的具体机制：MPCoT 对 M 条路径用共享细化算子 F_theta 做 K 步残差更新；RecRec 用共享递归模块 f_phi 做 n 步内循环更新潜在状态 z_t，并对每步偏好状态施加深度监督。二者共享权重共享递归精炼与逐步监督机制。
- [[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]] — `addresses_same_problem` → [[Papers/2605.06510|Is One Layer Enough? Understanding Inference Dynamics in Tabular Foundation Models]]：两文都研究循环/权重共享 Transformer 与堆叠 Transformer 在表示与推理动力学上的差异，并检验单块复用能否匹配深层独立参数模型；前者在 ECG 上做受控动力学刻画，后者在表格基础模型上做机制研究并构建循环单层模型。
- [[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]] — `uses_same_mechanism` → [[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]：两文都采用“权重共享的残差/循环单元在单次决策内做有限步迭代精化，并以学习到的停机/继续头自适应决定步数”这一具体机制：REFINEPPO 用共享残差网络对动作提案做 K 步修正，DeepJEPA 用权重共享循环转移单元加 continue head 决定每次转移的内部深度。机制可辨识且双方均有明确方法证据。
- [[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]] — `addresses_same_problem` → [[Papers/2611.33722|Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models]]：两篇论文都针对循环模型在浅层循环深度上预测不可靠、需要把深层/最终循环的决策质量迁移到浅层并学习何时退出的问题：FlexLoop 用相邻深度策略蒸馏与按状态自适应停止，FLUENT 用冻结最终循环预测自蒸馏与门控退出，研究问题高度一致。
- [[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]] — `uses_same_mechanism` → [[Papers/2611.33722|Practice Makes Fluent: Learning to Use Earlier Predictions in Looped Models]]：两文都在权重共享的循环/递归计算中引入学习到的停止或退出机制，按输入或候选决定执行深度；DeepJEPA 用 continue head 决定每次想象转移是否再算一次，FLUENT 用 exit gate 学习何时退出浅层循环。机制具体且可辨识，但应用场景不同，故为共享机制而非同一问题。
- [[Papers/2610.30128|Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation]] — `uses_same_mechanism` → [[Papers/2606.18208|Looped World Models]]：两文都采用“单个权重共享 Transformer 块跨递归重复应用 + 轻量门控决定是否提前退出”的具体机制：LoopRec 用共享二元停止门按物品决定继续/停止，LoopWM 用单层 MLP+sigmoid 退出门决定循环是否终止，机制可辨识且一致。
- [[Papers/2610.30128|Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation]] — `uses_same_mechanism` → [[Papers/2611.36219|Looped-WAM: Efficient Robotic Manipulation via Looped World Action Modeling]]：两篇论文都采用“共享权重循环块 + 自适应退出门/深度路由”的具体机制：LoopRec 在每个递归边界用轻量门控决定每个历史物品是否继续递归，Looped-WAM 用双头退出门在推理时动态决定循环深度。机制细节高度对应。
- [[Papers/2611.10822|Learning When to Think: Adaptive Internal Computation for Reinforcement Learning]] — `extends` → [[Papers/2602.05999|On the Role of Computation in Reinforcement Learning]]：AIC 明确引用 Ghugare et al. [2026]（即 2602.05999）关于循环计算改进固定深度策略的工作，并指出其将状态依赖深度列为开放方向；AIC 直接学习该深度决策，属于对前作明确引用基础上的扩展。
- [[Papers/2611.34199|Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers]] — `addresses_same_problem` → [[Papers/2611.41903|LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control]]：两篇论文都针对具身 4D 世界建模中“联合预测 RGB 外观与 3D 几何”的问题，并都指出联合生成带来参数/延迟或容量压力，因此研究问题高度一致。
- [[Papers/2611.34199|Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers]] — `uses_same_mechanism` → [[Papers/2611.36219|Looped-WAM: Efficient Robotic Manipulation via Looped World Action Modeling]]：Loop4D 与 Looped-WAM 都采用 pre-loop / shared-loop / post-loop 的循环 Transformer 结构，在单次去噪调用内重复共享中间块并配合中间深度监督；共享的是具体的前缀-循环中段-后缀权重共享机制。
- [[Papers/2611.36219|Looped-WAM: Efficient Robotic Manipulation via Looped World Action Modeling]] — `uses_same_mechanism` → [[Papers/2610.23353|RTSM: Adapting Recursive Models to Multivariate Time-Series Classification]]：两文都采用权重共享的循环 Transformer 块进行迭代精化，并配合深度监督与自适应退出/停止机制；Looped-WAM 的 Pre-loop/In-loop/Post-loop 与深度监督、退出门，与 RTSM 的共享精化模块、深度监督和停止头在具体机制上高度对应。

## 研究问题

详见 [[Research Questions/embodied-other|embodied-other 研究问题]]。

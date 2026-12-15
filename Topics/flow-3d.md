---
type: topic
topic: flow-3d
---

# flow-3d

## 论文时间线

- 2020 · [[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 2022 · [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 2026 · [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 2026 · [[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 2026 · [[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]
- 2026 · [[Papers/2610.38951|GradSplat: Gradients Inside the Forward Pass for Feed-Forward 3D Gaussian Splatting]]
- 2026 · [[Papers/2610.39701|DEQ-Stereo: Deep Euilibrium Video Stereo Matching via Adaptive Convergence]]
- 2026 · [[Papers/2611.02857|Solv3R: 3D Looped Transformer as a Multi-view Solver]]
- 2026 · [[Papers/2611.03932|CoReMatch: Recurrent Continuous Coordinate Refinement for Real-Time Robotic Feature Matching]]
- 2026 · [[Papers/2611.09458|Left-Right-Consistent Iterative Stereo Matching via Cross-Injection]]
- 2026 · [[Papers/2611.33948|Where to Approximate: Understanding and Accelerating Looped Multi-View Reconstruction]]
- 2026 · [[Papers/2611.35978|NibbleFlow: Sign-Exponent-Mantissa Refinement for 4-Bit Optical Flow]]
- 2026 · [[Papers/2611.36567|Loo-P beyond Language: Scaling Looped Transformers with Structured Residuals]]
- 2026 · [[Papers/2611.38227|LoopVGGT: Training-Free Looped Vision Geometry Transformers]]
- 2026 · [[Papers/2611.41178|IGGLoop: Instance-Grounded Gaussian Looped Transformer for Feed-Forward 4D Driving Scene Reconstruction]]
- 2026 · [[Papers/2612.03196|LoopT^3: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction]]
- 2026 · [[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]
- 2026 · [[Papers/2612.11715|LoopViM: Looped Visual Memory Transformer]]
- 2026 · [[Papers/2612.12494|Looped Foundation Transformer for Video Geometry]]

## 已验证的论文关系

- [[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]] — `predecessor_of` → [[Papers/2611.03932|CoReMatch: Recurrent Continuous Coordinate Refinement for Real-Time Robotic Feature Matching]]：CoReMatch 明确将 RAFT 列为循环光流/稠密对应范式的代表，并说明其通过相关体与循环更新迭代细化稠密流场，而 CoReMatch 正是以“避免显式相关体构建”的循环坐标细化来替代该范式，构成明确的后作引用与对比关系。
- [[Papers/2610.39701|DEQ-Stereo: Deep Euilibrium Video Stereo Matching via Adaptive Convergence]] — `extends` → [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]：DEQ-Stereo 明确将 DEQ-Flow 的深度平衡不动点框架与固定点复用思想迁移到视频立体匹配，并针对其复用最终预测导致刚性先验的问题提出 TST 改进，属于对前作的明确沿用与扩展。
- [[Papers/2611.02857|Solv3R: 3D Looped Transformer as a Multi-view Solver]] — `compares_with` → [[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]：两篇同期工作都研究循环Transformer用于多视图重建，并互相明确对比：Solv3R强调在持续迭代下保持精度与纠正扰动状态，LoopMap则指出Solv3R未能把额外计算转化为实质精度提升，且自身在增量/分层/多会话范式上优于Solv3R。
- [[Papers/2611.02857|Solv3R: 3D Looped Transformer as a Multi-view Solver]] — `extends` → [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]：Solv3R 明确以 DéjàView 为前作，指出其状态与迭代索引绑定、超出训练步数后精度下降，并据此提出与迭代次数无关的平稳求解器，属于对前作的直接改进。
- [[Papers/2611.02857|Solv3R: 3D Looped Transformer as a Multi-view Solver]] — `uses_same_mechanism` → [[Papers/2612.12494|Looped Foundation Transformer for Video Geometry]]：两文都采用跨迭代共享权重的循环Transformer块作为多视图/视频几何重建的迭代精化机制；LoFT明确引用Solv3R作为循环Transformer重建方法，并在此基础上加入相机状态反馈。
- [[Papers/2611.33948|Where to Approximate: Understanding and Accelerating Looped Multi-View Reconstruction]] — `extends` → [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]：Déjà Vite 直接以 Déjà View 的循环共享块多视图重建为对象，分析其单步近似误差传播并设计加速调度，明确引用并改进前作。
- [[Papers/2611.38227|LoopVGGT: Training-Free Looped Vision Geometry Transformers]] — `addresses_same_problem` → [[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]：两篇论文都针对前馈多视图几何模型单次前向、固定深度导致困难视图图精度下降的问题，并都通过在推理时循环重放聚合器来增加有效深度；LoopVGGT 明确以冻结检查点免训练循环提升几何预测，LoopMap 则把同一聚合器循环作用于潜场景状态并重注入图像编码。二者研究问题高度一致，但方法细节不同，故取 addresses_same_problem。
- [[Papers/2612.03196|LoopT^3: Looped Test-Time Training as a Neural Optimizer for Feed-forward 3DGS Reconstruction]] — `addresses_same_problem` → [[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]]：两篇论文都针对前馈多视图3D重建模型单次前向无法迭代精化、在困难/多视角设置下精度下降的问题，并都提出用循环共享网络在测试时增加有效深度来缩小与优化式方法的差距。
- [[Papers/2612.10865|Structure-from-Motion by Looping a Feedforward Transformer]] — `addresses_same_problem` → [[Papers/2612.12494|Looped Foundation Transformer for Video Geometry]]：两篇论文都针对前馈几何基础模型在困难/长序列多视图重建中精度不足的问题，提出用循环 Transformer 在测试时增加有效深度来迭代精化重建；LoopMap 明确以固定深度导致位姿信息传播受限为问题，LoFT 也以循环共享块迭代精化重建为方案，研究问题高度一致。

## 研究问题

详见 [[Research Questions/flow-3d|flow-3d 研究问题]]。

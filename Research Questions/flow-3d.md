---
type: research-questions
topic: flow-3d
---

# flow-3d · 研究问题

- 如何设计一个无需由粗到细级联、在单一高分辨率流场上迭代精化的光流网络？ — [[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 权重共享的循环更新算子能否在光流估计中稳定收敛并支持大量迭代？ — [[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 全对多尺度相关体相比局部相关或 warping 特征能否带来更好的精度与泛化？ — [[Papers/2003.12039|RAFT: Recurrent All-Pairs Field Transforms for Optical Flow]]
- 能否用深度平衡隐式层替代光流估计中的有限步循环展开，从而降低训练内存并加速收敛？ — [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 如何稳定 DEQ 光流模型的训练，同时不损害光流精度？ — [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 固定点收敛质量与光流估计性能之间是否存在强相关？ — [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]
- 能否将多视图三维重建中的隐式深度迭代显式化为共享权重的循环块，从而在保持质量的同时大幅减少参数？ — [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 训练时随机采样步数能否使单一检查点在推理时支持不同计算预算？ — [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 循环块的动态是否收敛到不动点，还是呈现方向细化模式？ — [[Papers/2605.30215|Déjà View: Looping Transformers for Multi-View 3D Reconstruction]]
- 如何将经典光束法平差的迭代信息传播模式融入前馈 Transformer 架构，以实现隐式 token 空间中的结构化几何精化？ — [[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- BA-T 的迭代精化机制能否在显著减少解码器参数的同时，达到或超越深层跨视图注意力解码器的位姿与几何重建精度？ — [[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- BA-T 的结构化更新相比朴素迭代交叉注意力堆叠，在跨视图一致性和收敛行为上有何优势？ — [[Papers/2606.03287|BA-T: An Iterative Transformer for Two-View Bundle Adjustment]]
- 如何在冻结的单视图前馈 3DGS 骨干输出上减少每条射线的 K 个高斯带来的空间冗余？ — [[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]
- 基于边缘与不透明度的重要性采样剪枝，相比随机剪枝和既有后处理剪枝准则是否更能保持渲染质量？ — [[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]
- 轻量循环精修模块能否在多个骨干和多种保留率下恢复剪枝造成的质量损失？ — [[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]

---
type: paper
paper_id: implicitly-defined-neural-networks-for-sequence-labeling
title: Implicitly-Defined Neural Networks for Sequence Labeling
aliases:
- Implicitly-Defined Neural Networks for Sequence Labeling
authors:
- Michaeel Kazi
- Brian Thompson
institutions:
- MIT Lincoln Laboratory
year: 2017
published_date: '2017-07-30'
venue: ACL
category: analysis
foundation: false
must_read: false
catalog_fit: strict
mechanism_tags:
- implicit-fixed-point
- full
- convergence
focus_tags: &id001
- foundations/implicit
domain_tags: []
model_tags: []
survey_sections: *id001
loop_topology: implicit-fixed-point
sharing: full
depth_control: convergence
claims: []
comparison: []
status: verified
source_commit: b7ed896a6e211d7c23eaf5427db2ed44af36e79b
---

# Implicitly-Defined Neural Networks for Sequence Labeling

> [!summary] 一句话结论
> 本文提出隐式定义的神经网络（INN），通过求解耦合非线性方程组使序列隐藏状态获得非因果的双向交互，并在词性标注与人工随机游走任务上取得优于双向基线的结果。

## 作者与单位

| 作者 | 论文署名单位 | 映射状态 |
|---|---|---|
| Michaeel Kazi | MIT Lincoln Laboratory | explicit |
| Brian Thompson | MIT Lincoln Laboratory | explicit |

**论文署名单位：** MIT Lincoln Laboratory

## 研究问题

RNN 按时间步线性展开，类似初值问题，每个状态只依赖当前输入与已计算的历史状态；但自然语言中长距离依赖与语法约束使序列预测更像边值问题，序列中任一位置的输入变化会影响其他所有位置。双向 RNN 只提供两个单向状态的松散耦合，作者希望用整体耦合的隐式方程组替代因果假设。

证据：§1 Introduction, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=1\|p.1]] — “However, in certain applications in natural language processing, especially those with long-distance dependencies or where grammar matters, sequence prediction may be better thought of as a boundary value problem.”

## 前人工作及其不足

| 前人工作 | 研究方式 | 本文指出的不足 | 判断来源 | 证据 |
|---|---|---|---|---|
| Hidden Markov Models / Forward-Backward | 广泛用于序列任务，Forward-Backward 可在求最大似然状态序列时考虑全部观测。 | 依赖马尔可夫假设，底层模型仍是局部的。 | 本文作者评价 | §1.1 Related Work, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=1\|p.1]] — “In finding maximum likelihood state sequences, the Forward-Backward algorithm can take into account the entire set of observables, but the underlying model is still local.” |
| LSTM / GRU | 门控循环网络使 RNN 能处理长序列并缓解梯度消失或爆炸。 | 信息与梯度只能沿前向流动。 | 本文作者评价 | §1.1 Related Work, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=1\|p.1]] — “However, these models only allow for information/gradient information to flow in the forward direction.” |
| Bidirectional LSTM (b-LSTM) | 用两个独立循环网络分别处理过去与未来隐藏状态，使信息双向流动。 | 两个方向之间只是非常松散的耦合。 | 本文作者评价 | §1.1 Related Work, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=2\|p.2]] — “This is a very loose coupling, however.” |
| Finkel et al. (2005) 的 CRF 长距离约束 | 在 CRF 上增加长距离约束，并用 Gibbs 采样求解。 | 本文与其不同：本文扩展 RNN 并使用 Newton-Krylov 而非 Gibbs 采样。 | 本文作者评价 | §1.1 Related Work, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=2\|p.2]] — “However, our work differs in that we extend an RNN and uses Netwon-Krylov (Knoll and Keyes, 2004) instead of Gibbs Sampling.” |

## 本文方法

- 将循环状态转移放宽为 h_t = f(ξ_t, h_{t−1}, h_{t+1})，得到整条隐藏状态序列 H 的隐式非线性方程组 H = F(θ, ξ, H)。（§2.2 Proposed Architecture, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=2\|p.2]] — “This leads to an implicit set of equations for the entire sequence of hidden states, which can be thought of as a single tensor Figure 2: Proposed INN Architecture 1A wider stencil can also be used, e.g.”）
- 前向传播用近似牛顿迭代求解 H = F(H)，每步更新 H_{n+1} = H_n − (I − ∇_H F)^{-1}(H_n − F(H_n))。（§2.3 Computing the forward pass, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=3\|p.3]] — “We computed this via an approximate Newton solve, where we successively refine an approximation \$H _ { n }\$ of H: \$\$ H _ {n + 1} = H _ {n} - (I - \nabla_ {H} F) ^ {- 1} (H _ {n} - F (H _ {n})) \$\$ Let k be the dimension of a single hidden state.”）
- 由于 ∇_H F 稀疏（仅左右邻居对应的块），用非对称系统适用的 BiCG-STAB Krylov 子空间方法求解线性子问题，只需矩阵-向量乘。（§2.3 Computing the forward pass, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=3\|p.3]] — “Because of this sparsity, we can apply Krylov subspace methods (Knoll and Keyes, 2004), specifically the BiCG-STAB method (Van der Vorst, 1992), since the system is non-symmetric.”）
- 训练梯度通过隐式微分得到 ∇_θH = (I − ∇_H F)^{-1}(∇_θF + ∇_ξF∇_θξ)，同样用 Krylov 方法计算逆矩阵作用。（§2.4 Gradients, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=3\|p.3]] — “We take the gradient of the loss function: \$\$ \nabla_ {\theta} L = \nabla_ {\theta} \ell + \nabla_ {H} \ell \nabla_ {\theta} H \$\$ The gradient of the hidden units with respect to the parameters can found via the implicit definition: \$\$ \begin{array}{r c l} \nabla_ {\theta} H & = & \nabla_ {\theta} F + \nabla_ {H} F \nabla_ {\theta} H + \nabla_ {\xi} F \nabla_ {\theta} \xi \\ & = & (I - \nabla_ {H} F) ^ {- 1} (\nabla_ {\theta} F + \nabla_ {\xi} F \nabla_ {\theta} \xi) \end{array} \$\$ where the factorization follows from the noting that \$\$ (I - \nabla_ {H} F) \nabla_ {\theta} H = \nabla_ {\theta}”）
- 把 GRU 中的 ĥ_t = h_{t−1} 替换为 ĥ_t = s·h_{t−1} + (1−s)·h_{t+1}，其中 s 由前向与后向两个 sigmoid 开关 s_p、s_n 竞争决定，使架构同时具备隐式与双向性质。（§2.5 Transition Functions, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=3\|p.3]] — “switch} & s _ {p} = \sigma (W _ {p} x _ {t} + U _ {p} h _ {t - 1} + b _ {p}) \\ \text {next switch} & s _ {n} = \sigma (W _ {n} x _ {t} + U _ {n} h _ {t + 1} + b _ {n}) \end{array}\tag{2} \$\$ This modification makes the architecture both implicit and bidirectional, since \$\hat { h } _ { t }\$ is a linear combination of previous and future hidden states.”）
- 实现细节：Theano 实现，用 Rop 计算 ∇_H F·v、Lop 计算 ∇_Hℓ(I − ∇_HF)^{-1}；批内各序列组成块对角大系统统一求解；每个元素从随机初始化与“一步”GRU 近似初始化两路牛顿求解，任一收敛即停止；牛顿与 BiCG-STAB 迭代各上限 40。（§2.6 Implementation Details, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=3\|p.3]] — “For this reason, we found it helpful to run Newton’s method from two separate initializations for each element in our batch, one selected randomly and the other set to a + ∇θℓ (1) Once again, the inverse of I −∇HF appears, and we can compute it via Krylov subspace methods.”）

## 相较前人的优势

- **作者主张：** 完全耦合整条隐藏状态序列，可获得非局部的、依赖整条序列的结果，并有望因误差不像逐步 RNN 那样累积而更稳定。（§2.2 Proposed Architecture, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=2\|p.2]] — “This setup has the potential to arrive at nonlocal, whole sequence-dependent results.”）
- **实验支持：** 在人工随机游走任务中，偏差 b 较小的更难情形下 INN 误差低于最佳 b-LSTM。（§3.1 Biased random walks, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=4\|p.4]] — “The INN outperforms the best b-LSTM in the more challenging cases where the bias size b is small.”）
- **实验支持：** 在 Penn Treebank WSJ 词性标注上，INN 准确率 97.37，高于 GRU、LSTM、双向 GRU、b-LSTM 以及 Stanford POS Tagger 的 97.33。（§3.2 Part-of-speech tagging, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=5\|p.5]] — “Architecture WSJ Accuracy 5 Conclusion and Future Work GRU 96.43 LSTM 96.47 Bidirectional GRU 97.28 b-LSTM 97.25 INN 97.37 Stanford POS Tagger 97.33 Table 2: Tagging performance relative to recur- rent architectures and Stanford POS Tagger.”）

## 关键实验与结果

- **人工有偏随机游走任务：预测随机游走从零均值变为非零均值的转折点；5 万训练、2500 验证、5000 测试样本；INN 隐藏维 200，b-LSTM 在 100–1500 维扫描（约 300 维时参数量相当）。：** b=2.0 时 INN 误差 0.0226 略高于 b-LSTM 的 0.0210；b=1.0/0.75/0.5/0.25 时 INN 分别为 0.0518/0.0782/0.119/0.189，均低于 b-LSTM 的 0.0589/0.0879/0.132/0.205。（§3.1 Biased random walks, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=4\|p.4]] — “b-LSTM dimension of 300 was the point where the total number of parameters were roughly equal.”）
- **Penn Treebank WSJ 词性标注，blocks 0-18 训练、19-21 验证、22-24 测试；输入为 39,000 词词向量、前后缀特征与 8 个二值特征拼接，隐藏单元 448；基线为 GRU、LSTM、双向 GRU、b-LSTM（隐藏层 628，双向为 1256）与 Stanford POS Tagger。：** INN 达 97.37，优于 GRU 96.43、LSTM 96.47、双向 GRU 97.28、b-LSTM 97.25 与 Stanford POS Tagger 97.33；作者指出超过约 97% 后提升困难。（§3.2 Part-of-speech tagging, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=4\|p.4]] — “As shown in Table 2, the INN outperformed baseline GRU, bidirectional GRU, LSTM, and b-LSTM networks, all with 628-dimensional hidden layers (1256 for the bidirectional architectures), The INN also outperforms the Stanford Part-of-Speech tagger (Toutanova et al., 2003) (model wsj-0-18-bidirectional-distsim.tagger from 10-31-2016).”）
- **运行时间分析：单块 Tesla K40 上隐式实验约 3–5 天，显式实验约 1–3 小时；对批大小 20 的序列长度与总时间做经验拟合。：** 随机游走 b=0.5 时平均运行时间约 0.17n^1.8（r²=0.994），POS 任务约 0.29n^1.3（r²=0.910）；牛顿迭代平均不超过 10 次。（§4 Time Complexity, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=5\|p.5]] — “For the random walk experiment with b = 0.5, we found the the average run time for a given se- quence length to be approximately 0.17n1.8, with r2 = 0.994.”）

## 局限性

### 作者明确说明

- BiCG-STAB 的迭代次数没有已知上界，条件数随问题变化，因此只能经验估计序列长度与运行时间的关系。（§4 Time Complexity, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=5\|p.5]] — “For nb, however, we are not aware of a bound.”）
- 计算代价高：隐式实验需 3–5 天，而显式实验仅 1–3 小时；作者将加速 (I − ∇_H F)^{-1} 的计算列为未来工作。（§4 Time Complexity, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=5\|p.5]] — “<table><tr><td>Architecture</td><td>WSJ Accuracy</td></tr><tr><td>GRU</td><td>96.43</td></tr><tr><td>LSTM</td><td>96.47</td></tr><tr><td>Bidirectional GRU</td><td>97.28</td></tr><tr><td>b-LSTM</td><td>97.25</td></tr><tr><td>INN</td><td>97.37</td></tr><tr><td>Stanford POS Tagger</td><td>97.33</td></tr></table> 4 Time Complexity The implicit experiments in this paper took approximately 3-5 days to run on a single Tesla K40, while the explicit experiments took approximately 1-3 hours.”）
- 实验范围有限：仅一个真实任务（词性标注）与一个人工任务，作者计划未来扩展到其他架构与更困难、数据更丰富的应用。（§5 Conclusion and Future Work, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=5\|p.5]] — “In future work, we intend to consider implicit variations of other architectures, such as the LSTM, as well as additional, more challenging, and/or data-rich applications.”）

### Wiki 保守推断

- Wiki 推断：词性标注上的领先幅度很小（97.37 对 97.33/97.28），且作者自述 97% 以上提升困难，因此该优势的稳健性在原文中未被进一步验证。
- Wiki 推断：随机游走任务中 b=2.0 时 INN 反而略差于 b-LSTM，说明其优势依赖偏差较小、依赖更全局的设定。
- Wiki 推断：原文只报告单次运行的准确率与误差，未给出多次重复的方差或显著性检验。
- Wiki 推断：求解器迭代上限固定为 40，且大 n 时内层迭代常触上限，收敛质量与序列长度的关系未被系统评估。

## 相关概念与主题

[[Topics/implicit-fixed-point\|implicit-fixed-point]] · [[Topics/full\|full]] · [[Topics/convergence\|convergence]] · [[Topics/analysis\|analysis]] · [[Concepts/Implicitly-Defined Neural Network\|Implicitly-Defined Neural Network]] · [[Concepts/fixed-point equation\|fixed-point equation]] · [[Concepts/Newton-Krylov\|Newton-Krylov]] · [[Concepts/BiCG-STAB\|BiCG-STAB]] · [[Concepts/implicit differentiation\|implicit differentiation]] · [[Concepts/bidirectional GRU\|bidirectional GRU]]

## 相关论文

<!-- LLMWIKI:RELATIONS:START -->
| 论文 | 关系 | 说明 | 本端证据 | 对端证据 | 置信度 |
|---|---|---|---|---|---:|
| [[Papers/2204.08442\|Deep Equilibrium Optical Flow Estimation]] | `uses_same_mechanism（反向）` | 两文都采用隐式定点方程 + 隐函数定理解析求导 + Krylov/黑盒求解器这一具体机制来替代有限步循环展开。源论文用 DEQ 求解光流定点并用 IFT 求导；目标论文用 Newton-Krylov/BiCG-STAB 求解序列隐藏状态定点并用隐式微分求梯度。机制高度一致。 | §2.4 Gradients, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=3\|p.3]] — “2.6 Implementation Details ∇θL = ∇θℓ+ ∇Hℓ∇θH The gradient of the hidden units with respect to the parameters can found via the implicit deﬁnition: ∇θH = ∇θF + ∇HF∇θH + ∇ξF∇θξ = ...” | §3.2, [[Sources/PDF/2204.08442.pdf#page=4\|p.4]] — “(Implicit Function Theorem (IFT) [2, 52]) Given the fixed-point flow representation z∗= (h∗, f ∗), the corresponding flow loss L(h∗, f ∗, fgt) and input x = (q, C), the gradient...” | 0.88 |
| [[Papers/2609.03358\|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]] | `uses_same_mechanism（反向）` | 两篇论文都把整条序列/轨迹的解定义为非线性不动点方程，并用 Newton–Krylov（无 Jacobian 的 Newton 迭代 + Krylov 子空间求解线性子问题）求解前向不动点，再用隐函数定理做隐式微分。这是有辨识度的具体机制共享，而非宽泛的“隐式推理”相似。 | §2.3 Computing the forward pass, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=3\|p.3]] — “We computed this via an approximate Newton solve, where we successively refine an approximation \$H _ { n }\$ of H: \$\$ H _ {n + 1} = H _ {n} - (I - \nabla_ {H} F) ^ {- 1} (H _...” | §3.3 Self-Consistency Solve, [[Sources/PDF/2609.03358.pdf#page=5\|p.5]] — “Newton converges wherever I −JF is nonsingular, with no contraction requirement.” | 0.86 |
| [[Papers/2605.01220\|Visual Implicit Autoregressive Modeling]] | `uses_same_mechanism（反向）` | 两篇论文都使用隐式定义的不动点方程与隐式微分来替代显式深度堆叠：VIAR 用隐式平衡层求解 z=f(z,x) 并以 Jacobian-free 反传训练；INN 用整条隐藏状态序列的隐式非线性方程组 H=F(H) 并以 Newton-Krylov 与隐式微分求解梯度。二者共享“以不动点方程定义表示、通过隐式微分训练”这一有辨识度的具体机制。 | §2.2 Proposed Architecture, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=2\|p.2]] — “This leads to an implicit set of equations for the entire sequence of hidden states, which can be thought of as a single tensor Figure 2: Proposed INN Architecture 1A wider sten...” | §3.2. Deep Equilibrium Visual Autoregressive Modeling, [[Sources/PDF/2605.01220.pdf#page=4\|p.4]] — “In practice, we concatenate z∗ k and xk and use a projection to fuse representations before entering the im- plicit transformer block: ˜z = Proj([z∗ k, xk]), z∗ k = fblk(˜z, c; ...” | 0.84 |
| [[Papers/2611.27610\|Circular Predictive Coding Unlocks Effective Depth]] | `uses_same_mechanism（反向）` | 两篇都通过求解隐式固定点/平衡态方程定义网络状态，并用隐式微分求梯度：CPCN 证明零能量平衡态等价于 DEQ 固定点并用平衡传播近似隐式梯度；INN 用 Newton-Krylov 求解 H=F(H) 并通过隐式微分计算参数梯度。共享有辨识度的隐式固定点+隐式微分机制。 | §2.4 Gradients, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=3\|p.3]] — “2.6 Implementation Details ∇θL = ∇θℓ+ ∇Hℓ∇θH The gradient of the hidden units with respect to the parameters can found via the implicit deﬁnition: ∇θH = ∇θF + ∇HF∇θH + ∇ξF∇θξ = ...” | §4 Theoretical Results, [[Sources/PDF/2611.27610.pdf#page=7\|p.7]] — “By Theorem 1, x∗ O is the output of M ′, and hence ∇θL is exactly the implicit gradient of the DEQ: training a circular PC model with EP approximates the training of its equival...” | 0.84 |
| [[Papers/2609.24042\|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]] | `uses_same_mechanism（反向）` | 两篇论文都使用隐式定义的定点方程与隐式微分来训练权重共享的循环/均衡模型：Q-DEQ 用 DEQ 定点求解与隐式微分，INN 用整条隐藏状态序列的隐式非线性方程组与隐式微分。共享的具体机制是“定点方程 + 隐式微分求解梯度”，而非宽泛的循环网络相似。 | §2.4 Gradients, [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf#page=3\|p.3]] — “We take the gradient of the loss function: \$\$ \nabla_ {\theta} L = \nabla_ {\theta} \ell + \nabla_ {H} \ell \nabla_ {\theta} H \$\$ The gradient of the hidden units with respe...” | §3.4 Training Procedure, [[Sources/PDF/2609.24042.pdf#page=5\|p.5]] — “Gradients are computed through the DEQ implicit diferentiation formulation, by solving the local gradient equation rather than unrolling the solver’s iteration history.” | 0.83 |
<!-- LLMWIKI:RELATIONS:END -->

## 可以继续思考

- INN 与标准 RNN、b-LSTM 在状态依赖结构上的区别是什么？
- 为什么前向求解与梯度计算都可以归结为对 (I − ∇_H F) 求逆，稀疏性在这里起什么作用？
- 从随机游走与词性标注两个实验看，INN 的优势在什么条件下出现、代价是什么？

## 原始资料

- [[Sources/PDF/implicitly-defined-neural-networks-for-sequence-labeling.pdf\|本地 PDF]]
- [paper](https://aclanthology.org/P17-2027/)

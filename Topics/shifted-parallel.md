---
type: topic
topic: shifted-parallel
---

# shifted-parallel

## 论文时间线

- 2020 · [[Papers/2002.09402|Addressing Some Limitations of Transformers with Feedback Memory]]
- 2021 · [[Papers/2106.04279|Staircase Attention for Recurrent Processing of Sequences]]
- 2025 · [[Papers/2510.24824|Parallel Loop Transformer for Efficient Test-Time Computation Scaling]]
- 2026 · [[Papers/2602.17993|Turbo Connection: Reasoning as Information Flow from Higher to Lower Layers]]
- 2026 · [[Papers/2605.26797|Latent Recurrent Transformer: Architecture Exploration, Training Strategies, and Scaling Behavior]]
- 2026 · [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 2026 · [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 2026 · [[Papers/2607.15178|T^2MLR: Transformer with Temporal Middle-Layer Recurrence]]
- 2026 · [[Papers/2608.02870|Maglev: Sliding Recurrent Memory]]
- 2026 · [[Papers/2608.08888|Full-bandwidth transformer]]
- 2026 · [[Papers/2609.03807|Free Pause Tokens]]
- 2026 · [[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 2026 · [[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]
- 2026 · [[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 2026 · [[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 2026 · [[Papers/2610.25076|P2N: Reusing Deep Representations for Greater Effective Depth]]
- 2026 · [[Papers/2611.20404|Latent Feedback Is a Compute and Data Amplifier]]
- 2026 · [[Papers/2611.22426|InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers]]
- 2026 · [[Papers/2611.24576|Late Entry in Looped Language Models]]
- 2026 · [[Papers/2611.25210|Recurrent Vision Language Models Solve the Shell Game]]
- 2026 · [[Papers/2611.28227|Feedback Shortcut: Speculative Decoding for Latent Feedback Transformers]]
- 2026 · [[Papers/2611.28603|Bridging Teacher-Student Capability Gaps with Recurrent Computation]]
- 2026 · [[Papers/2611.29843|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]]
- 2026 · [[Papers/2611.31154|Attention Latent Feedback]]
- 2026 · [[Papers/2612.14915|Scaling Latent Width: Dynamic-Width Looped Transformers for Non-Monotonic Constraint Satisfaction]]
- 2026 · [[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 2026 · [[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]

## 已验证的论文关系

- [[Papers/2106.04279|Staircase Attention for Recurrent Processing of Sequences]] — `extends` → [[Papers/2002.09402|Addressing Some Limitations of Transformers with Feedback Memory]]：Staircase/Ladder 论文明确引用 Feedback Transformer 作为前作，指出其以步长为 1 的逐步递归配合固定缓存记忆引入时间递归，但架构未充分利用并行性导致计算成本高、训练慢；Staircase 通过分块并行处理 C 个 forward token 与 backward token 来改进这一设计，属于明确沿用并改进前作。
- [[Papers/2510.24824|Parallel Loop Transformer for Efficient Test-Time Computation Scaling]] — `predecessor_of` → [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]：2606.18023 明确以 PLT（2510.24824）为研究对象，分析其循环数选择问题，并引用 PLT 的 CLP 机制作为核心效率机制。2606.18023 是后续工作，直接建立在 PLT 之上。
- [[Papers/2602.17993|Turbo Connection: Reasoning as Information Flow from Higher to Lower Layers]] — `addresses_same_problem` → [[Papers/2610.25076|P2N: Reusing Deep Representations for Greater Effective Depth]]：两篇论文都针对标准 Transformer 有效计算深度受固定层数限制的问题，并都提出跨 token 复用上一 token 高层隐藏状态来增加有效深度、同时避免重复运行整栈带来的推理开销。
- [[Papers/2605.26797|Latent Recurrent Transformer: Architecture Exploration, Training Strategies, and Scaling Behavior]] — `addresses_same_problem` → [[Papers/2607.15178|T^2MLR: Transformer with Temporal Middle-Layer Recurrence]]：两篇论文都针对自回归 Transformer 每步将高维隐状态压缩回离散 token、导致中间推理状态难以跨时间步延续的问题，并都提出把上一 token 的中间层表示作为循环记忆注入当前 token，以在不增加解码步数的情况下实现跨时间步潜在推理。
- [[Papers/2607.15178|T^2MLR: Transformer with Temporal Middle-Layer Recurrence]] — `compares_with` → [[Papers/2611.29843|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]]：T2MLR与时间残差（TR）都通过跨token携带隐状态实现潜在反馈，且TR论文明确将T2MLR作为对比基线，报告其在相同改装设置下只恢复不到40%的增益，属于直接对比关系。
- [[Papers/2607.15178|T^2MLR: Transformer with Temporal Middle-Layer Recurrence]] — `uses_same_mechanism` → [[Papers/2610.25076|P2N: Reusing Deep Representations for Greater Effective Depth]]：两文都采用跨token的隐状态反馈机制，并用Jacobi不动点迭代实现并行训练：T2MLR将上一token中间层缓存融合进当前token较早层，P2N将上一token输出加到当前token输入，二者训练时均以常数次Jacobi迭代近似串行依赖。
- [[Papers/2607.15178|T^2MLR: Transformer with Temporal Middle-Layer Recurrence]] — `uses_same_mechanism` → [[Papers/2611.31154|Attention Latent Feedback]]：两篇都采用跨时间步的中间层潜在反馈：将前一 token 的中间/深层表示经门控或注意力融合注入当前 token 的较早层，属于有辨识度的具体机制共享。
- [[Papers/2608.02870|Maglev: Sliding Recurrent Memory]] — `uses_same_mechanism` → [[Papers/2611.25210|Recurrent Vision Language Models Solve the Shell Game]]：两篇论文都采用“递归 KV 缓存”这一具体机制：Maglev 让解码器把移位记忆经共享投影映射为循环 K/V 特征注入滑动窗口注意力，RecurrentVLM 让每个注意力层用自身输出重算键值形成递归 KV 缓存。二者共享有辨识度的递归键值状态更新机制，尽管应用场景（语言建模 vs 视频状态追踪）不同。
- [[Papers/2608.08888|Full-bandwidth transformer]] — `predecessor_of` → [[Papers/2611.29843|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]]：2611.29843 明确将 Full-Bandwidth Transformer（2608.08888）列为前作，并在同一改装设置下尝试复现其门控反馈注入，发现无法成功改装；这是后作对前作的明确引用与对比证据。
- [[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]] — `addresses_same_problem` → [[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]：两篇论文都针对循环语言模型解码延迟高的问题，且都采用自推测解码/流水线推测来加速；WFD 明确批评 draft-then-verify 的草稿与验证交替阶段，LoopAhead 则批评 LoopSpec 的流水线自推测仍受前驱深度限制。二者研究问题高度一致：如何在不损失输出的前提下并行化循环模型的推测解码。
- [[Papers/2610.25076|P2N: Reusing Deep Representations for Greater Effective Depth]] — `addresses_same_problem` → [[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]：两篇论文都针对标准自回归解码仅通过离散 token 传递信息、丢弃上一 token 隐藏状态的问题，提出把上一 token 的顶层隐藏状态反馈到当前 token 输入，以零/近零解码开销获得额外有效计算深度。研究问题高度一致。
- [[Papers/2610.25076|P2N: Reusing Deep Representations for Greater Effective Depth]] — `uses_same_mechanism` → [[Papers/2611.20404|Latent Feedback Is a Compute and Data Amplifier]]：两篇论文都采用跨 token 的潜在反馈机制：把上一 token 的深层/顶层隐藏状态加到当前 token 输入上，并用多遍前向的 Jacobi 式迭代进行并行训练，机制具体且一致。
- [[Papers/2610.25076|P2N: Reusing Deep Representations for Greater Effective Depth]] — `uses_same_mechanism` → [[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]：两者共享有辨识度的具体机制：把上一 token 的顶层隐藏状态加到当前 token 嵌入上形成跨 token 递归反馈（P2N 的 h_t=F(x_t+h_{t-1})；Recycler 的 Emb(x)+A(h)），并采用多遍并行近似训练。
- [[Papers/2611.22426|InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers]] — `addresses_same_problem` → [[Papers/2605.26797|Latent Recurrent Transformer: Architecture Exploration, Training Strategies, and Scaling Behavior]]：两篇论文都针对循环/深度复用 Transformer 在推理时增加有效计算但受延迟与内存限制的问题：LRT 通过跨 token 循环记忆在不增加解码步数下复用高层表示，InfuseLoop 通过跨轨迹聚合改善并行循环 Transformer 的深度扩展与训练稳定性。
- [[Papers/2611.28603|Bridging Teacher-Student Capability Gaps with Recurrent Computation]] — `extends` → [[Papers/2610.25076|P2N: Reusing Deep Representations for Greater Effective Depth]]：2611.28603 明确将跨token循环（Huang et al., 2026a）作为其循环学生架构的基础，并指出其并行初始化-精炼训练需要额外计算；2610.25076 正是提出 P2N 跨token递归与 Jacobi 并行训练的工作，二者构成明确的沿用/扩展关系。
- [[Papers/2611.29843|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]] — `addresses_same_problem` → [[Papers/2106.04279|Staircase Attention for Recurrent Processing of Sequences]]：两文都关注Transformer中跨token/跨时间携带隐状态以突破固定深度串行计算的问题：Staircase/Ladder通过时间与深度递归共享权重实现状态跟踪，temporal residual通过跨token第二残差流把潜在反馈改装进预训练模型，问题高度一致。
- [[Papers/2611.29843|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]] — `alternative_to` → [[Papers/recycler-hidden-state-recycling|Recycler: Cost-Free Latent Reasoning via Hidden State Recycling]]：两文都针对“把上一 token 的隐藏状态反馈到下一 token 以形成跨 token 潜在计算”的同一问题，但机制不同：TR 用第二条跨 token 残差流并仅新增 2,752 参数，Recycler 用线性适配器把顶层状态加到下一 token 嵌入。TR 原文明确把 Recycler 作为同类潜在反馈设计进行对比，并报告在相同改装设置下 Recycler 只恢复 TR 验证损失增益的 20%。

## 研究问题

详见 [[Research Questions/shifted-parallel|shifted-parallel 研究问题]]。

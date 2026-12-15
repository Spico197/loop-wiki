---
type: paper
paper_id: recycler-hidden-state-recycling
title: 'Recycler: Cost-Free Latent Reasoning via Hidden State Recycling'
aliases:
- 'Recycler: Cost-Free Latent Reasoning via Hidden State Recycling'
authors:
- ByteDance Seed
institutions:
- ByteDance Seed
year: 2026
published_date: '2026-10-25'
venue: ByteDance Seed
category: analysis
foundation: false
must_read: false
catalog_fit: strict
mechanism_tags:
- shifted-parallel
- full
- fixed
focus_tags: &id001
- open-problems/depth-into-time
- training/post-training
domain_tags: []
model_tags: []
survey_sections: *id001
loop_topology: shifted-parallel
sharing: full
depth_control: fixed
claims:
- param-efficiency
comparison: []
status: verified
source_commit: 98a7b38303acd6703ae01756bf52a27050467280
---

# Recycler: Cost-Free Latent Reasoning via Hidden State Recycling

> [!summary] 一句话结论
> Recycler 通过轻量适配器把上一 token 的顶层隐藏状态与当前 token 嵌入相加，形成连续跨步反馈路径，在预训练、继续预训练、SFT 和 RL 全流程中提升推理与数学能力，并以约 1× 解码成本逼近 2.4× 更大基线。

## 作者与单位

| 作者 | 论文署名单位 | 映射状态 |
|---|---|---|
| ByteDance Seed | ByteDance Seed | explicit |

**论文署名单位：** ByteDance Seed

## 研究问题

标准自回归解码每步只把采样得到的离散 token 传给下一步，丢弃了顶层隐藏状态中丰富的连续语义；作者希望在不增加逐 token 解码成本的前提下，把隐藏状态复用为跨解码步的潜在计算轴。

证据：§Abstract, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=1\|p.1]] — “Recycler: Cost-Free Latent Reasoning via Hidden State Recycling ByteDance Seed Abstract Standard autoregressive decoding links successive steps only through sampled discrete tokens, discarding the continuous semantics encoded in previous hidden states.”

## 前人工作及其不足

| 前人工作 | 研究方式 | 本文指出的不足 | 判断来源 | 证据 |
|---|---|---|---|---|
| COCONUT 等潜在 CoT 方法 | 跳过 unembedding，把输出隐藏状态直接作为下一 token 输入，并用渐进学习使训练可行。 | Recycler 不替换离散 CoT token，而是让离散与连续路径共存，因此无需对输出隐藏状态设显式目标，仅用标准 NTP 训练。 | 本文作者评价 | §4.1 Latent Chain-of-Thought, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=13\|p.13]] — “Recycler does not replace discrete CoT tokens with continuous counterparts; it lets the two coexist.” |
| Recursive Transformers / Looped Transformers | 在单次预测内重复使用同一模块以增加计算而不增加参数，部分方法按 token 路由递归深度。 | 递归模型通常只监督最后一次前向；Recycler 不重用 token 内隐藏状态，只回收上一 token 的状态，解码开销为 1×，并在每一步保留 NTP 监督。 | 本文作者评价 | §4.2 Recursive Transformers, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=13\|p.13]] — “More importantly, whereas recursive models typically supervise only the final forward pass, Recycler retains NTP at every step and benefits from future-token prediction signals.” |
| [[Papers/2605.26797\|Latent Recurrent Transformer]] | 通过 KV 投影与残差注入，把中间源层状态注入当前 token 的各层。 | Recycler 采用更简单的加性适配器与浅层 MTP 式多遍近似，依赖解码时外推。 | 本文作者评价 | §4.2 Recursive Transformers, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=13\|p.13]] — “Recycler is closer to the latter in injection site, but uses a simpler additive adapter with a shallow MTP-style multi-pass approximation that relies on decode-time extrapolation.” |
| [[Papers/2608.08888\|Full-Bandwidth Transformer]] | 通过门控线性单元把上一顶层状态与下一 token 嵌入融合。 | Recycler 注入位置相近，但使用更简单的加性适配器。 | 本文作者评价 | §4.2 Recursive Transformers, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=13\|p.13]] — “For example, Latent Recurrent Transformer [31] injects an intermediate source-layer state into the current token’s layers via KV projection and residual injection, while Full-Bandwidth Transformer [53] fuses the previous top-layer state with the next-token embedding through a gated linear unit.” |

## 本文方法

- 架构：在离散反馈 Φ 之外增加连续路径，A(h)=Linear(RMSNorm(h))，输入为 Emb(x)+A(h)，即 h_{t+1}=T(Φ(h_t)+A(h_t))。（§2.1 Architecture, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=2\|p.2]] — “We define the ⊕operator in Figure 2(b) as A(h) := Linear(RMSNorm(h)) , x ⊕h := Emb(x) + A(h).”）
- 训练：把回收深度截断为固定 k_train，用 k_train 次序列级并行前向近似递归，并对所有深度施加 NTP 损失；线性投影零初始化、嵌入与输出投影权重绑定以稳定训练。（§2.2.2 Training, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=4\|p.4]] — “We use three implementation choices to stabilize this approximation: • We zero-initialize the linear projection in A, making A(·) = 0 at initialization and recovering the standard Transformer computation.”）
- 预填充：提供 k_prefill=2（两次并行前向，预填充计算翻倍）与 k_prefill=1（与标准模型相同的单次预填充）两种工作点，之后均使用随生成长度增长的递归解码。（§2.2.3 Prefill, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=4\|p.4]] — “Prefill kprefill = 1. We perform one standard parallel pass over the prompt and initialize decoding with its final token state.”）
- 全生命周期集成：预训练用 k_train=2；SFT 将 NTP 损失掩码到响应区并对齐预填充策略；RL 在 rollout 中使用递归解码并采用 GSPO。（§2.3.3 Reinforcement Learning, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=6\|p.6]] — “2.3.3 Reinforcement Learning For RL, the main adaptation lies in the rollout process: the prompt follows the selected prefill strategy, whereas the response is generated through recurrent Recycler decoding.”）

## 相较前人的优势

- **作者主张：** 解码开销与标准 Transformer 近似相同，同时保留更丰富的跨步语义。（§1 Introduction, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=1\|p.1]] — “Notably, since the previous hidden state is already available and the adapter is lightweight, Recycler has approximately the same autoregressive decoding cost as a standard Transformer.”）
- **实验支持：** 预训练中 Recycler 在全部 14 个数据集上优于同尺寸基线，下游平均从 42.97 升至 46.21（+3.24）。（§3.1 Pre-Training, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=7\|p.7]] — “The downstream average rises from 42.97 to 46.21, an absolute gain of 3.24.”）
- **实验支持：** 同尺寸 Recycler 下游平均 64.76，接近 2.4× 更大基线的 66.43，差距仅 1.68，且保持较小模型的解码成本与 KV-cache 占用。（§3.1 Pre-Training, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=7\|p.7]] — “More importantly, at the end of the displayed training window, Recycler reaches a downstream average of 64.76, compared with 66.43 for Baseline ×2.4—a gap of only 1.68 despite the 2.4× difference in model size.”）
- **实验支持：** SFT 后 22 个基准平均分从 62.9 升至 66.7（+3.8），在 19/22 个基准上优于基线，指令遵循 +9.3、推理 +7.3。（§3.2.2 Supervised Fine-Tuning Evaluation, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=10\|p.10]] — “Relative to the baseline, its Avg. score increases from 62.9 to 66.7 (+3.8 points).”）
- **实验支持：** RL 后 k=2 路线总分 64.38 对基线 60.06（+4.32），并在全部七个能力组领先。（§3.3.2 Normal RL Results, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=12\|p.12]] — “Trained and evaluated at k = 2, Recycler reaches 64.38 versus 60.06 for the baseline, a gain of 4.32 points, and leads on all seven ability groups.”）

## 关键实验与结果

- **小模型外推验证：MoE 架构、151M 激活参数、1B 总参数，k_train=2 训练 200B token，推理时 k_dec 从 1 到 32。：** k_dec=1 已优于基线；k_dec>1 进一步提升并在后续外推步保持稳定，说明训练-推理不一致可被外推泛化缓解。（§2.3.1 Pretraining, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=5\|p.5]] — “• When kdec > 1, the Recycler model achieves further gains and remains stable across subsequent extrapolation steps.”）
- **modelα 预训练：与同骨干、同数据、同预算的基线对比，评估 14 个数据集。：** Recycler 在全部 14 个数据集上优于基线，DROP +6.31、BBH +5.53、AGI-Eval +5.35、MBPP+ +4.76、MMLU-Pro +4.40。（§3.1 Pre-Training, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=7\|p.7]] — “The largest gains occur on DROP (+6.31 points), BBH (+5.53), AGI-Eval (+5.35), MBPP+ (+4.76), and MMLU-Pro (+4.40), while knowledge-heavy benchmarks show smaller but still positive improvements.”）
- **modelβ 缩放对比：同尺寸基线、2.4× 更大基线与同尺寸 Recycler。：** Recycler 下游平均 64.76，2.4× 基线 66.43，差距 1.68；同尺寸基线轨迹较短，未外推。（§3.1 Pre-Training, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=7\|p.7]] — “The same-size baseline has a shorter available pre-training trajectory, ending near 50% of the shared display range; we therefore show it without extrapolation and do not treat the three endpoints 7”）
- **引入阶段对比：分别在 PT、CT、SFT 阶段启用 Recycler，比较累计训练 FLOPs 与基准分数。：** 三种阶段均带来提升；PT 引入累计开销过高，SFT 引入适应窗口短，CT 引入在成本与质量间最平衡。（§3.2.1 Training Efficiency, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=9\|p.9]] — “Introducing Recycler at CT provides the most favorable compromise.”）
- **SFT：从 CT 检查点出发，在 22 个基准上比较 k=1 与 k=2 预填充配置。：** k=2 平均 66.7（+3.8），k=1 平均 65.3（+2.4）；k=2 训练/k=1 推理参考为 63.9。（§3.2.2 Supervised Fine-Tuning Evaluation, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=11\|p.11]] — “It improves Avg. score from 62.9 to 65.3 (+2.4)”）
- **RL：用 GSPO 在内部数学 RL 语料（长 CoT 格式、规则验证器奖励）上训练基线与 k=1、k=2 两条 Recycler 路线。：** k=2 路线 64.38 对基线 60.06；k=1 路线 61.66（+1.60），k=2 训练/k=1 推理 61.42（+1.36），后两者与基线预填充和解码成本相同。（§3.3.2 Normal RL Results, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=12\|p.12]] — “The advantage does not depend on retaining the second prompt forward: training and evaluating at k = 1 reaches 61.66 (+1.60), and the k = 2-trained route evaluated at k = 1 reaches 61.42 (+1.36).”）

## 局限性

### 作者明确说明

- 训练成本为标准模型的 2×；随模型规模与数据量增长，外推问题可能导致更高评估损失，需对部分步做第三次前向（额外 3.3% 训练成本）来缓解。（§2.3.1 Pretraining, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=5\|p.5]] — “The training cost of Recycler is 2× that of the standard model.”）
- RL 结果来自手动停止前的中间检查点，训练未收敛；且三条路线在代码版本与 rollout 调度上不同，SFT→RL 增量只支持描述性比较而非等算力结论。（§3.3.2 Normal RL Results, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=12\|p.12]] — “Because the SFT/RL points are paired by route and three routes differ in code revision and rollout schedule, these increments support a descriptive comparison of complete training routes rather than an equal-compute claim about RL stage in isolation.”）
- k=1 两种配置的聚合增益并非各能力组一致提升：k=2 训练/k=1 推理在指令遵循（−1.26）与多语言（−2.33）上弱于基线。（§3.3.2 Normal RL Results, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=12\|p.12]] — “The aggregate gains should therefore not be read as uniform improvement across every ability group.”）

### Wiki 保守推断

- Wiki 推断：预训练与缩放对比主要基于两个内部模型版本（modelα、modelβ）及 14 个基准，未给出与外部公开模型的直接对比。
- Wiki 推断：k_prefill=2 使预填充计算翻倍，k_prefill=1 虽与基线同成本但 SFT 平均分低于 k=2（65.3 对 66.7），存在质量-成本权衡。
- Wiki 推断：RL 实验仅使用内部数学语料与规则验证器奖励，结论向其他 RL 任务或奖励形式的迁移性未在原文中验证。

## 相关概念与主题

[[Topics/shifted-parallel\|shifted-parallel]] · [[Topics/full\|full]] · [[Topics/fixed\|fixed]] · [[Topics/analysis\|analysis]] · [[Concepts/hidden state recycling\|hidden state recycling]] · [[Concepts/continuous feedback pathway\|continuous feedback pathway]] · [[Concepts/multi-pass parallel training approximation\|multi-pass parallel training approximation]] · [[Concepts/recycle depth extrapolation\|recycle depth extrapolation]] · [[Concepts/multi-token prediction (MTP)\|multi-token prediction (MTP)]] · [[Concepts/GSPO\|GSPO]]

## 相关论文

<!-- LLMWIKI:RELATIONS:START -->
| 论文 | 关系 | 说明 | 本端证据 | 对端证据 | 置信度 |
|---|---|---|---|---|---:|
| [[Papers/2610.25076\|P2N: Reusing Deep Representations for Greater Effective Depth]] | `addresses_same_problem（反向）` | 两篇论文都针对标准自回归解码仅通过离散 token 传递信息、丢弃上一 token 隐藏状态的问题，提出把上一 token 的顶层隐藏状态反馈到当前 token 输入，以零/近零解码开销获得额外有效计算深度。研究问题高度一致。 | §Abstract, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=1\|p.1]] — “Recycler: Cost-Free Latent Reasoning via Hidden State Recycling ByteDance Seed Abstract Standard autoregressive decoding links successive steps only through sampled discrete tok...” | §1. Introduction, [[Sources/PDF/2610.25076.pdf#page=2\|p.2]] — “These costs motivate a natural question: can language models obtain greater effective depth by reusing computation that has already been performed?” | 0.90 |
| [[Papers/2611.29843\|The Temporal Residual: Fast and Effective Retrofitting of Latent Feedback into Pretrained Language Models]] | `alternative_to（反向）` | 两文都针对“把上一 token 的隐藏状态反馈到下一 token 以形成跨 token 潜在计算”的同一问题，但机制不同：TR 用第二条跨 token 残差流并仅新增 2,752 参数，Recycler 用线性适配器把顶层状态加到下一 token 嵌入。TR 原文明确把 Recycler 作为同类潜在反馈设计进行对比，并报告在相同改装设置下 Recycler 只恢复 TR 验证损失增益的 20%。 | §2.1 Architecture, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=2\|p.2]] — “We define the ⊕operator in Figure 2(b) as A(h) := Linear(RMSNorm(h)) , x ⊕h := Emb(x) + A(h).” | §5.1, [[Sources/PDF/2611.29843.pdf#page=6\|p.6]] — “T2MLR recovers under 40% of TR’s gain and Recycler 20% (Figure 3b).” | 0.90 |
| [[Papers/2610.25076\|P2N: Reusing Deep Representations for Greater Effective Depth]] | `uses_same_mechanism（反向）` | 两者共享有辨识度的具体机制：把上一 token 的顶层隐藏状态加到当前 token 嵌入上形成跨 token 递归反馈（P2N 的 h_t=F(x_t+h_{t-1})；Recycler 的 Emb(x)+A(h)），并采用多遍并行近似训练。 | §2.1 Architecture, [[Sources/PDF/recycler-hidden-state-recycling.pdf#page=2\|p.2]] — “We define the ⊕operator in Figure 2(b) as A(h) := Linear(RMSNorm(h)) , x ⊕h := Emb(x) + A(h).” | §3.1. Cross-token recurrence during autoregressive decoding, [[Sources/PDF/2610.25076.pdf#page=4\|p.4]] — “P2N therefore defines: ℎ𝑡= 𝐹(𝑥𝑡+ ℎ𝑡−1) , ℎ0 = 0.” | 0.86 |
<!-- LLMWIKI:RELATIONS:END -->

## 可以继续思考

- Recycler 的连续反馈路径与标准离散 token 反馈路径在信息流上有何本质区别？
- 为什么 k_train=2 的多遍并行近似能在推理时外推到 k_dec 远大于 2 而不失稳？
- 在 SFT 与 RL 阶段，预填充回收步数 k=1 与 k=2 分别带来怎样的质量-成本权衡？

## 原始资料

- [[Sources/PDF/recycler-hidden-state-recycling.pdf\|本地 PDF]]
- [paper](https://seed.bytedance.com/en/public_papers/recycler-cost-free-latent-reasoning-via-hidden-state-recycling)

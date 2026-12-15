---
type: paper
paper_id: towards-looped-models-done-right-part-ii
title: 'Towards Looped Models Done Right Part II: Rethinking at Fixed Points'
aliases:
- 'Towards Looped Models Done Right Part II: Rethinking at Fixed Points'
authors:
- Benhao Huang
- Chufan Shi
- Junlin Chen
- Shicheng Wen
- Zhengzhong Liu
- Eric Xing
- Xuezhe Ma
institutions:
- Institute of Foundation Models
- USC
- CMU
year: 2026
published_date: '2026-10-02'
venue: IFM Research
category: designs
foundation: false
must_read: false
catalog_fit: strict
mechanism_tags:
- prelude-core-coda
- full
- sampled-train
focus_tags: &id001
- training/supervision-optimization
- systems/kv-memory
- architecture/depth-control
- architecture/residual-init
- training/post-training
domain_tags: []
model_tags: []
survey_sections: *id001
loop_topology: prelude-core-coda
sharing: full
depth_control: sampled-train
claims:
- memory-efficiency
- compute-efficiency
- stability
comparison:
- iso-param
- iso-depth
status: verified
source_commit: b7ed896a6e211d7c23eaf5427db2ed44af36e79b
---

# Towards Looped Models Done Right Part II: Rethinking at Fixed Points

> [!summary] 一句话结论
> 论文主张当循环语言模型的循环状态接近不动点时，端点可替代整条轨迹，从而支持截断反传、终端 KV 共享、蒸馏预填充与复用 rollout 状态的 RL 更新，并通过学习深度先验与正交输入注入塑造这些不动点。

## 作者与单位

| 作者 | 论文署名单位 | 映射状态 |
|---|---|---|
| Benhao Huang | Institute of Foundation Models；CMU | explicit |
| Chufan Shi | Institute of Foundation Models；USC | explicit |
| Junlin Chen | Institute of Foundation Models | explicit |
| Shicheng Wen | Institute of Foundation Models；USC | explicit |
| Zhengzhong Liu | Institute of Foundation Models | explicit |
| Eric Xing | Institute of Foundation Models | explicit |
| Xuezhe Ma | Institute of Foundation Models；USC | explicit |

**论文署名单位：** Institute of Foundation Models；USC；CMU

## 研究问题

循环语言模型每次循环都会在训练、解码、预填充和强化学习中增加成本；论文研究不动点能否解释并削减这些随深度增长的成本，以及如何通过训练塑造不动点使这些捷径成立。

证据：§1 Introduction, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=2\|p.2]] — “In typical implementations, every loop adds cost: activations to store during training, keys and values (KV) to cache during decoding, compute to prefill each prompt, and a replay to score each rollout during reinforcement learning (RL).”

## 前人工作及其不足

| 前人工作 | 研究方式 | 本文指出的不足 | 判断来源 | 证据 |
|---|---|---|---|---|
| [[Papers/2502.05171\|Huginn 的固定宽深度先验]] | 使用固定的 Poisson log-normal 深度分布进行训练，以支持终端 KV 共享。 | 固定宽先验虽支持共享，但在目标深度上稀释监督，超过共享所需。 | 本文作者评价 | §1 Introduction, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=2\|p.2]] — “A model trained at a single depth predicts best there but breaks KV sharing; Huginn’s fixed broad prior [2] supports sharing but dilutes supervision at the target depth more than sharing requires.” |
| 固定深度训练 | 在单一深度 R=5 上训练循环模型。 | 固定深度训练破坏 KV 共享；在 1.6B 上共享使 GSM8K 准确率从 50.6 降到 21.2。 | 本文作者评价 | §1 Introduction, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=2\|p.2]] — “Fixed-depth training with full backpropagation through time does not; at 1.6B, sharing drops its GSM8K accuracy from 50.6 to 21.2.” |
| [[Papers/2510.25741\|Ouro 与 RL-Halting 的熵正则深度分布]] | 从循环状态学习熵正则化的深度分布或退出门。 | 每个训练步都展开到最大深度，且不针对不动点塑造。 | 本文作者评价 | §6 Related Work, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=14\|p.14]] — “Closest to ours, Ouro [5] and RL-Halting [51] learn entropy-regularized depth distributions from the recurrent state, but they unroll every training step to the maximum depth and do not target fixed-point shaping (Appendix E.1).” |
| [[Papers/2604.12946\|Parcae 的输入注入]] | 通过强制收缩性来稳定训练，在循环核心入口注入输入。 | 未约束携带状态沿输入方向的分量，该分量可能放大或抵消注入。 | 本文作者评价 | §6 Related Work, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=14\|p.14]] — “We further observe that the carried-over state can have a component along the injected input; OrthoInj projects it out so every recurrence receives the input intact (Appendix E.2).” |
| 隐式模型的不动点复用 | DEQ-Flow、StreamDEQ 等用前一帧或前一时间步的不动点热启动新输入的前向求解。 | 复用状态仅用于初始化新的前向求解，而非在 RL 的 rollout 与策略更新两遍之间传递状态。 | 本文作者评价 | §E.4 Fixed-Point Reuse, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=47\|p.47]] — “In each case, the reused state initializes a new forward solve. Rollout-state reuse (Section 3.1) instead carries states between the two passes that RL makes over the same tokens, rollout and the policy update.” |

## 本文方法

- 截断反传（TBPTT）：只对最后 b 次循环反传，其梯度在访问状态收敛到不动点时逼近不动点梯度，无需隐式梯度的预热阶段。（§3.1 Training: Endpoint Gradients, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=4\|p.4]] — “TBPTT is therefore as stable as full BPTT early in training and recovers the fixed-point gradient once fixed points form, using a single estimator with no warm-up phase or switch.”）
- 终端 KV 共享：解码时每个前缀 token 只保留其终端 KV，后续所有循环都读取该终端 bank，从而消除 KV 缓存随循环深度的线性增长。（§3.2 Inference: Endpoint Caching and Distillation, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=5\|p.5]] — “Terminal KV sharing removes this growth: each prefix token keeps only its terminal KV, and every recurrence of later tokens attends to it (Figure 3b).2 This requires a model that predicts well from terminal context.”）
- 学习深度先验：从预测反馈学习训练深度分布，并加入熵项保持分布足够宽以支持终端 KV 共享；先验从 PLN-5 初始化，深度上限 64。（§5.2 Learning the Depth Prior, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=9\|p.9]] — “Both learned priors start from PLN-5 and cap depth at Rmax = 64.”）
- 正交输入注入（OrthoInj）：将携带状态投影到与注入输入 q_t 正交的子空间后再加 q_t，使每次循环沿 q_t 的分量恒为 q_t，正交部分自由演化。（§4.2 Input Injection, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=9\|p.9]] — “(8) For qt ̸= 0 and ϵ = 0, the component of ζr t along qt is exactly qt at every recurrence, including at a fixed point, while the orthogonal part evolves freely; the stabilizer ϵ > 0 makes this approximate.”）
- RL rollout 状态复用：保存 rollout 期间的端点状态，更新时只在该端点做一次循环并用截断 Neumann 级数（Neumann-(b−1)）计算梯度，更新成本与循环深度 R 无关。（§3.1 Training: Endpoint Gradients, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=5\|p.5]] — “Reuse applies the recurrent block once at zR and evaluates the right side of equation (2) by looping the backward pass b −1 times over that one recorded recurrence, v ←g + J⊤ R v (Neumann-(b −1), Algorithm 1).”）
- 蒸馏预填充：将学习先验模型蒸馏为两块的、从教师循环核心初始化的非循环学生，学生直接预测不动点以替代预填充循环，解码仍用教师。（§5.5 Distilled Prefill, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=12\|p.12]] — “5.5 Distilled Prefill We distill the S, M, and L learned-prior models of Section 5.2 into two-block students initialized from the teacher’s recurrent core (Section 3.2) and trained on 1/4 of the teacher’s pretraining tokens.”）

## 相较前人的优势

- **实验支持：** 学习深度先验在终端 KV 共享下相对 Huginn 固定 PLN-5 降低验证困惑度 0.7–1.8%，训练 FLOPs 最多增加 1.6%，并在每个规模上提高下游平均。（§5.2 Learning the Depth Prior, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=9\|p.9]] — “With terminal KV sharing, it lowers validation PPL relative to Fixed PLN-5 by 0.7–1.8%, for at most 1.6% more training FLOPs.”）
- **实验支持：** 在 1.6B 参数下，学习先验配合 3× 更小的 KV 缓存可匹配固定深度训练全缓存的 downstream 平均。（§1 Introduction, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=2\|p.2]] — “With tolerant fixed points, sharing cuts the KV cache 3× at five recurrences, keeping the entropy-regularized learned-prior models within 0.4 points of their full-cache downstream average.”）
- **实验支持：** OrthoInj 相对最强注入基线 Parcae，在 100M 到 1.6B 上训练损失更低，验证困惑度降低 0.3–1.4%，下游平均更高。（§1 Introduction, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=3\|p.3]] — “OrthoInj improves on the strongest injection baseline, Parcae’s (Section 5.3). From 100M to 1.6B, it trains to a lower loss, lowers validation perplexity by 0.3–1.4%, and raises the downstream average.”）
- **实验支持：** 复用 rollout 状态使每次 RL 更新的打分与反传时间相对全 BPTT 约减半（GSM8K 1.99×、MBPP+ 2.02×），GSM8K pass@1 与全 BPTT 差距在运行间波动范围内。（§5.4 Reinforcement Learning, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=12\|p.12]] — “Reuse with Neumann-4 cuts scoring and backward time by 1.99× on GSM8K and 2.02× on MBPP+ (Table 4).”）
- **实验支持：** 蒸馏预填充在 8K 提示上最多快 1.79×，下游平均落后教师 1.0–4.5 分；在匹配延迟下比教师提前停止预填充高 0.5–0.9 分。（§5.5 Distilled Prefill, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=12\|p.12]] — “At matched latency, it edges out stopping the teacher early: it is 1–4% faster than teacher prefill at R = 2 and 0.5–0.9 points higher on the downstream average.”）

## 关键实验与结果

- **在 100M（21.5B tokens）、400M（85.9B tokens）、1.6B（343.6B tokens）三个规模上，比较固定深度 R=5、Huginn 固定 PLN-5、学习先验（含/不含熵项），评估终端 KV 共享下的验证困惑度与下游任务。：** 固定深度训练在共享下困惑度最高且 GSM8K 准确率减半；学习先验在共享下优于 PLN-5，熵项在 L 规模关键：去掉后 GSM8K 从 47.92 降到 36.47。（§5.2 Learning the Depth Prior, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=10\|p.10]] — “The entropy term is essential at L: without it, GSM8K drops from 47.92 to 36.47.”）
- **在 1.6B 模型上做 GSM8K 与 MBPP+ 的 RL 后训练，比较全 BPTT、重计算+Neumann-4、复用+Neumann-4、复用+Neumann-3 的准确率与更新时间。：** 四种方法都把 GSM8K pass@1 从 40.6% 提到 60–63%，MBPP+ 从 30.9% 提到 37–41%；复用+Neumann-4 的更新时间为 1.39s（GSM8K）和 0.51s（MBPP+），全 BPTT 为 2.77s 和 1.03s。（§5.4 Reinforcement Learning, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=12\|p.12]] — “All four methods raise GSM8K pass@1 from 40.6% to 60–63% and MBPP+ pass@1 from 30.9% to 37–41%.”）
- **将 S/M/L 学习先验模型蒸馏为两块学生，在教师 1/4 预训练 token 上训练，比较 8K 提示上的预填充延迟与下游平均。：** 蒸馏预填充比教师快 1.5–1.8×，下游平均落后 1.0（S）、2.3（M）、4.5（L）分；预填充收益在 R=3 后饱和。（§5.5 Distilled Prefill, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=12\|p.12]] — “On 8K prompts, it trails the teacher’s downstream average by 1.0 (S), 2.3 (M), and 4.5 (L) points (Table 5).”）
- **在 400M 规模上消融熵系数 λ_H ∈ {0, 0.01, 0.05, 0.1}，观察深度分布与共享惩罚。：** λ_H 升高时平均深度保持约 5，p_φ(5) 从 67.4% 降到 14.0%；共享惩罚从 +0.955% 降到 −0.224%。（§C.1 Depth-Prior Learning and Test-Time Scaling, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=27\|p.27]] — “As λH rises, the mean depth stays near five while pϕ(5) falls from 67.4% to 14.0% (Table 10).”）

## 局限性

### 作者明确说明

- 模型最大 1.6B 参数，每个配置仅一个随机种子，消融未穷尽设计空间；更大规模与其他模型配置未测试，实际应用可行性需进一步研究。（§7 Discussion and Conclusion, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=14\|p.14]] — “We train models of up to 1.6B parameters with one seed per configuration, and our ablations do not exhaust the design space. Larger scales and other model configurations remain untested, and the feasibility of these techniques in real-world applications needs further study.”）
- 蒸馏预填充与教师的下游差距随规模增大，作者将更好的蒸馏目标、学生架构与蒸馏 token 预算分配留作未来工作。（§5.5 Distilled Prefill, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=12\|p.12]] — “Better distillation objectives, student architectures such as mixture-of-experts layers, and the allocation of the distillation token budget could widen this margin and close the growing gap to the full teacher; we leave them to future work.”）
- RL 中复用状态虽加速更新，但 rollout 生成仍占训练时间的大部分，端到端未必更快。（§3.1 Training: Endpoint Gradients, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=5\|p.5]] — “The update cost and memory of reuse are thus independent of R, though rollout generation still takes most of the training time (Section 5.4).”）

### Wiki 保守推断

- Wiki 推断：实验仅覆盖最高 1.6B 参数、单一随机种子，结论向更大规模或不同架构的外推需谨慎。
- Wiki 推断：蒸馏预填充的精度损失随规模增大（S 1.0 分到 L 4.5 分），在大模型上该捷径的收益—代价平衡尚未验证。
- Wiki 推断：终端 KV 共享与 rollout 状态复用的有效性依赖模型确实收敛到不动点，论文未在长形式推理或非收敛模型上系统评估。

## 相关概念与主题

[[Topics/prelude-core-coda\|prelude-core-coda]] · [[Topics/full\|full]] · [[Topics/sampled-train\|sampled-train]] · [[Topics/designs\|designs]] · [[Concepts/looped language models\|looped language models]] · [[Concepts/fixed points\|fixed points]] · [[Concepts/truncated backpropagation through time\|truncated backpropagation through time]] · [[Concepts/terminal KV sharing\|terminal KV sharing]] · [[Concepts/learned depth prior\|learned depth prior]] · [[Concepts/orthogonal input injection\|orthogonal input injection]]

## 相关论文

<!-- LLMWIKI:RELATIONS:START -->
| 论文 | 关系 | 说明 | 本端证据 | 对端证据 | 置信度 |
|---|---|---|---|---|---:|
| [[Papers/2611.13378\|Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders]] | `uses_same_mechanism（反向）` | 两篇论文都采用“终端/最后一轮 KV 共享”这一具体机制：每个前缀 token 只保留最后一轮（终端）KV，后续所有循环读取该缓存，从而消除 KV 随循环深度线性增长；且都依赖循环状态收敛到不动点使该共享近似无损。 | §3.2 Inference: Endpoint Caching and Distillation, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=5\|p.5]] — “Terminal KV sharing removes this growth: each prefix token keeps only its terminal KV, and every recurrence of later tokens attends to it (Figure 3b).2 This requires a model tha...” | §3.2 How to Loop, [[Sources/PDF/2611.13378.pdf#page=3\|p.3]] — “To avoid this overhead, at inference we apply last-round KV (or terminal KV sharing (Huang et al., 2026b; Prairie et al., 2026b)): once a token completes all T rounds, we retain...” | 0.88 |
| [[Papers/2510.14961\|Efficient Parallel Samplers for Recurrent-Depth Models]] | `addresses_same_problem（反向）` | 两篇论文都聚焦循环/循环深度语言模型因重复循环带来的推理与训练成本问题：前者研究自回归生成时逐 token 串行执行全部循环导致推理慢，后者研究每次循环在训练、解码、预填充和 RL 中增加成本。研究问题高度一致，均试图削减循环深度带来的额外开销。 | §1 Introduction, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=2\|p.2]] — “In typical implementations, every loop adds cost: activations to store during training, keys and values (KV) to cache during decoding, compute to prefill each prompt, and a repl...” | §1 INTRODUCTION, [[Sources/PDF/2510.14961.pdf#page=2\|p.2]] — “However, generation with autoregressive recurrent-depth models is typically slow, given that every repetition of the model layers must be executed sequentially before the next t...” | 0.86 |
| [[Papers/2610.28871\|How Much Gradient Does Truncated Backprop Lose in Looped Transformers?]] | `addresses_same_problem（反向）` | 两篇论文都直接研究循环语言模型在截断反向传播（TBPTT）下的训练问题：前者精确测量每个截断深度 k 丢失的梯度并评估其对训练代价的预测力，后者主张在循环状态接近不动点时截断反传可逼近不动点梯度并据此设计训练方案。二者共享同一核心问题（截断反传在循环模型中的有效性与代价），且双方卡片均给出明确原文证据。 | §3.1 Training: Endpoint Gradients, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=4\|p.4]] — “TBPTT is therefore as stable as full BPTT early in training and recovers the fixed-point gradient once fixed points form, using a single estimator with no warm-up phase or switch.” | §1 Introduction, [[Sources/PDF/2610.28871.pdf#page=1\|p.1]] — “For looped models, how much gradient truncation loses at each k has not been measured.” | 0.86 |
| [[Papers/2610.31633\|BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing]] | `addresses_same_problem（反向）` | 两篇论文都研究循环语言模型推理时 KV-cache 随循环深度线性增长的问题，并都提出跨循环共享 KV-cache 的解决方案，研究问题高度一致。 | §1 Introduction, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=2\|p.2]] — “In typical implementations, every loop adds cost: activations to store during training, keys and values (KV) to cache during decoding, compute to prefill each prompt, and a repl...” | §Abstract, [[Sources/PDF/2610.31633.pdf#page=1\|p.1]] — “During inference, each recurrence generates independent KV-caches, causing memory to grow linearly.” | 0.86 |
| [[Papers/2611.34492\|FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models]] | `addresses_same_problem（反向）` | 两篇都研究循环深度语言模型每次循环带来的解码/推理成本，并试图在不改变模型权重的前提下减少每 token 所需循环数：FlyingStart 通过预测迭代起点减少收敛所需层数，Looped Models Done Right II 通过不动点性质支持终端 KV 共享与截断反传等捷径。二者共享“循环深度模型推理成本随深度增长”这一核心问题，但方法路径不同。 | §1 Introduction, [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf#page=2\|p.2]] — “In typical implementations, every loop adds cost: activations to store during training, keys and values (KV) to cache during decoding, compute to prefill each prompt, and a repl...” | §Abstract, [[Sources/PDF/2611.34492.pdf#page=1\|p.1]] — “Inference methods for these models decide when to stop the iteration, yet every token still starts from random noise and pays the full cost of converging.” | 0.86 |
<!-- LLMWIKI:RELATIONS:END -->

## 可以继续思考

- 什么是不动点，为什么循环状态接近不动点后端点可以替代整条轨迹？
- 截断反传、终端 KV 共享、蒸馏预填充和 rollout 状态复用分别利用了不动点的哪个性质？
- 学习深度先验中的熵项为什么对终端 KV 共享至关重要？去掉它会发生什么？

## 原始资料

- [[Sources/PDF/towards-looped-models-done-right-part-ii.pdf\|本地 PDF]]
- [paper](https://www.alphaxiv.org/pdf/2610.looped-models-fixed-points)
- [github](https://github.com/ifm-ai/xllm-loop)

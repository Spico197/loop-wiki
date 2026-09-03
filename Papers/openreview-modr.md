---
type: paper
paper_id: openreview-modr
title: 'MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning'
aliases:
- 'MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning'
- MoDr
- MoE
authors:
- Xiaojing Zhang
- Haifeng Wu
- Gang He
- Jiyang Shen
- Bochen Lyu
- Zhanxing Zhu
institutions:
- DataCanvas
- University of Southampton
- Find AI
year: 2026
published_date: '2026-01-26'
venue: ICLR
category: designs
foundation: false
must_read: false
catalog_fit: strict
mechanism_tags:
- parallel-loop
focus_tags:
- architecture
- inference-algorithm
- training-algorithm
domain_tags:
- language-modeling
- reasoning
- efficiency
model_tags:
- MoDr
- MoE
status: verified
source_commit: 4b4eafafe466737eec359f559b6aff7f0e603ccd
---

# MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning

> [!summary] 一句话结论
> MoDr 通过在深度循环 Transformer Huginn 的循环模块中引入基于 LoRA 的多分支动态路由，将单一链式潜在推理转变为多分支接力探索，从而在不显著增加参数和计算开销的情况下提升测试时推理的适应性与性能。

## 作者与单位

| 作者 | 论文署名单位 | 映射状态 |
|---|---|---|
| Xiaojing Zhang | DataCanvas | explicit |
| Haifeng Wu | Find AI | explicit |
| Gang He | DataCanvas | explicit |
| Jiyang Shen | DataCanvas | explicit |
| Bochen Lyu | University of Southampton；DataCanvas | explicit |
| Zhanxing Zhu | University of Southampton；DataCanvas | explicit |

**论文署名单位：** DataCanvas；University of Southampton；Find AI

## 研究问题

大型语言模型通过显式生成逐步推理（如思维链）来提升推理能力，但代价是高昂的计算和延迟。近期提出的深度循环 Transformer（如 Huginn）在潜在空间复用循环模块以增加每 token 的计算深度，但其单一链式传播机制限制了推理轨迹的探索性和适应性。本文旨在解决如何在不增加额外资源负担的前提下，为深度循环模型构建自适应探索-沉思模块的问题。

证据：§Abstract, [[Sources/PDF/openreview-modr.pdf#page=1\|p.1]] — “Despite its perfor- mance gains with increasing recurrences, this approach is inadequate for tasks de- manding exploration and adaptivity, a limitation arising from its single, chain-like propagation mechanism.”

## 前人工作及其不足

| 前人工作 | 研究方式 | 本文指出的不足 | 判断来源 | 证据 |
|---|---|---|---|---|
| [[Papers/2502.05171\|Huginn (Geiping et al., 2025)]] | 提出 3.5B 深度循环 Transformer，通过 Prelude/Loop/Coda 结构在潜在空间复用循环模块以增加每 token 计算深度。 | 单一循环推理模块限制了推理轨迹的适应性和探索能力。 | 本文作者评价 | §Introduction, [[Sources/PDF/openreview-modr.pdf#page=1\|p.1]] — “While the recurrent layers achieve low memory and latency alongside excellent reasoning performance, its single recurrent reasoning module limits the adaptability of the reasoning trajectory.” |
| [[Papers/1807.03819\|Universal Transformer (Dehghani et al., 2019)]] | 开创了在层上动态循环以迭代细化序列表示的设计范式。 | 采用整体循环设计，未考虑多分支动态路由。 | Wiki 跨文比较 | §Background, [[Sources/PDF/openreview-modr.pdf#page=3\|p.3]] — “Starting from the Universal Transformer (Dehghani et al., 2019), which pioneered dynamic recurrence over layers to iteratively refine sequence representations, this design paradigm has demonstrated that depth-adaptive reasoning is a promising substitute for the tradi- tional fixed-depth transformer architecture.” |
| [[Papers/2402.13572\|AlgoFormer (Gao et al., 2024b)]] | 提出 Prelude/Loop/Coda 结构，将循环层模块化。 | 未涉及多分支路由，推理路径单一。 | Wiki 跨文比较 | §Background, [[Sources/PDF/openreview-modr.pdf#page=3\|p.3]] — “In addition to adopting monolithic recurrent designs, AlgoFormer (Gao et al., 2024b) and Depth-Recurrent Huginn (Geiping et al., 2025) proposed a three-stage Prelude/Loop/Coda structure, which can be formulated as: f “ fhead ˝ fcoda ˝ fR ˝ ¨ ¨ ¨ ˝ fr ˝ ¨ ¨ ¨ ˝ f1 loooooooooooomoooooooooooon ˝fprelude ˝ fembed, (1) T iterations with R hidden layers involved in the Loop for T times.” |
| MoE+LoRA 方法（如 MoELORA、MOLA、MIXLORA） | 在微调阶段将多个 LoRA 适配器作为层内专家集成到 Transformer 子层，以增强多任务泛化。 | 遵循传统逐层范式，未直接应用于深度循环模型的循环模块。 | 本文作者评价 | §Background, [[Sources/PDF/openreview-modr.pdf#page=4\|p.4]] — “MoDr, a novel MoE+LoRA architecture that departs from the conventional layer-wise paradigm. Particularly, MoDr integrates block-wise low-rank adapters directly into Huginn’s recurrent module” |

## 本文方法

- 基于 LoRA 的多分支循环模块：在 Huginn 的循环块中集成多个低秩适配器作为不同分支，共享原始循环块权重，仅训练 LoRA 参数。（§3.1 LoRA-based Multi-Branch Recurrent Module, [[Sources/PDF/openreview-modr.pdf#page=5\|p.5]] — “To mitigate these costs, MoDr integrates multiple low-rank adapters (LoRAs) to create distinct recurrent reasoning branches, with the weights of the original recurrent blocks being shared across all branches, as shown in Figure 2(c).”）
- 硬门控路由策略：利用可学习的 Top-K 硬门控路由器，根据上下文隐藏状态（prelude 输出和循环状态）选择最合适的分支预测下一个 token。（§3.2 Hard-Gate Branch Routing Strategy, [[Sources/PDF/openreview-modr.pdf#page=5\|p.5]] — “3.2 HARD-GATE BRANCH ROUTING STRATEGY Inspired by sparely-gated Mixture-of-Experts (MoE) (Shazeer et al., 2017) and switch Transformer (Fedus et al., 2022), we design a learnable hard-gate routing network to determine which candi- date recurrent branch will predict the next token according to the hidden state information.”）
- 无辅助损失的负载均衡：通过为每个分支添加可调整的偏置项，根据每个 batch 的负载情况更新偏置，以缓解路由崩溃，避免引入辅助损失带来的梯度冲突。（§3.3 Auxiliary-Loss-Free Load Balance, [[Sources/PDF/openreview-modr.pdf#page=6\|p.6]] — “To overcome this challenge, we introduce a loss-free balancing approach to directly adjusts the gate scores of candidate branches based on their individual load conditions.”）

## 相较前人的优势

- **实验支持：** 相比原始 Huginn，MoDr 在数学推理基准上平均准确率提升 +7.2%，在常识推理上提升 +21.21%。（§Contributions, [[Sources/PDF/openreview-modr.pdf#page=2\|p.2]] — “Specifically, compared to the vanilla Huginn model and its fine-tuned variant, MoDr achieves average accuracy improvements of +7.2% and +2.48% on mathematical tasks, and +21.21% and +1.52% on commonsense tasks, respectively.”）
- **实验支持：** MoDr 的可训练参数少于基础模型的 0.2%，部署内存和推理速度与基线相当，实现了性能提升而几乎不增加资源开销。（§4.2.1 Mathematical Reasoning, [[Sources/PDF/openreview-modr.pdf#page=7\|p.7]] — “Its trainable parameters constitute less than 0.2% of the base Huginn model.”）
- **实验支持：** 动态路由机制使 MoDr 在分布外数据集上表现更优，表明其泛化能力更强。（§4.2.1 Mathematical Reasoning, [[Sources/PDF/openreview-modr.pdf#page=7\|p.7]] — “Specifically, MoDr excels even more on out-of-domain datasets (i.e., outper- forming the original Huginn and Huginn-SFT by +6.75% and +1.78% on the ID, and by +7.67% and +3.18% on the OOD, respectively), suggesting strong generalization.”）

## 关键实验与结果

- **数学推理任务：GSM8K、MAWPS、AQuA（域内），MultiArith、AddSub、SingleEq（域外）；基线：Huginn、Huginn-SFT、无路由器多分支模型。：** MoDr 在六个数学数据集上平均准确率 69.22%，比 Huginn 高 +7.2%，比 Huginn-SFT 高 +2.48%。（§4.2.1 Mathematical Reasoning, [[Sources/PDF/openreview-modr.pdf#page=7\|p.7]] — “Notably, across six mathematical reasoning datasets, MoDr achieves average accuracy improvements of +7.2% and +2.48% over the vanilla Huginn model and its fine- tuned variant, respectively.”）
- **常识推理任务：PIQA、HellaSwag、WinoGrande、ARC-E、ARC-C、OBQA；使用 Commonsense170K 训练。：** MoDr 在平均准确率上比 Huginn 高 +21.21%，比 Huginn-SFT 高 +1.52%，但在 HellaSwag 上比 Huginn-SFT 低 0.83%。（§A.2.2 Results and Analysis, [[Sources/PDF/openreview-modr.pdf#page=16\|p.16]] — “In terms of average accuracy, MoDr achieves improvements of +21.21% and +1.52% over vanilla Huginn and Huginn-SFT, respectively.”）
- **消融实验：移除路由器（随机选择分支）与保留路由器对比。：** MoDr 带路由器平均准确率 69.22%，高于无路由器（随机）的 66.41%，验证了动态路由的有效性。（§4.3 Ablation Study, [[Sources/PDF/openreview-modr.pdf#page=8\|p.8]] — “As shown in Table 2, MoDr with dynamic routing demonstrates superior inference performance over both router-free models across all mathematical benchmarks.”）
- **分支数量敏感性分析：分支数从 1 到 12。：** 平均性能随分支数增加而提升，但超过 4 个分支后收益递减，4 分支是性能与计算成本的最佳折衷。（§4.4 Sensitivity Analysis of Recurrent Branch Numbers, [[Sources/PDF/openreview-modr.pdf#page=9\|p.9]] — “The results, as shown in Figure 5, reveal a clear trend: average performance across all benchmarks consistently improves as more branches are added.”）
- **与相似规模标准 Transformer 对比（Pythia-2.8B、OLMo-7B、Qwen2.5-3B、Llama3.2-3B、Llama-3.1-8B、Huginn-3.5B）。：** MoDr 在常识推理平均准确率 78.38%，显著高于所有基线，包括参数量更大的模型。（§A.5 Comparison to Standard Transformer Models of Similar Size, [[Sources/PDF/openreview-modr.pdf#page=19\|p.19]] — “Model Param Tokens PIQA HellaSwag WinoGrande ARC-E ARC-C OBQA Average Pythia-2.8B 2.8B 0.3T 73.29 59.17 57.85 58.00 32.51 35.40 52.70 OLMo-7B 7B 2.75T 80.69 77.76 67.17 74.28 43.43 41.60 64.16 Qwen2.5-3B 3B 18T 78.18 55.02 67.80 77.23 44.54 29.40 58.70 Llama3.2-3B 3B 9T 76.77 55.20 69.22 74.58 42.58 31.00 58.30 Llama-3.1-8B 8B 15T 80.20 59.99 73.72 81.73 51.02 33.00 63.28 Huginn-3.5B 3.5B 0.8T 75.79 64.67 57.77 69.49 37.71 37.60 57.17 MoDr (Ours) 3.5B 0.8T 79.71 80.15 75.93 85.52 70.56 78.40 78.38 A.6 COMPARISON TO COT, MAJORITY VOTING, AND FULL FINE-TUNING For a comprehensive performance eval”）
- **与 CoT、多数投票、全量微调对比。：** MoDr 平均准确率 69.22%，高于 CoT (60.24%)、CoT-MV (63.56%) 和 Full-FT (42.56%)。（§A.6 Comparison to CoT, Majority Voting, and Full Fine-Tuning, [[Sources/PDF/openreview-modr.pdf#page=19\|p.19]] — “As shown in Table 6, the results indicate that MoDr demonstrates signifi- cant performance advantages over all the baselines.”）

## 局限性

### 作者明确说明

- 实际部署需要高效的 KV 缓存策略，这是未来工作的关键挑战。（§5.1 Limitations & Future Work, [[Sources/PDF/openreview-modr.pdf#page=10\|p.10]] — “However, for practical deployment, MoDr necessitates an efficient KV cache strategy, which remains a key challenge and a primary direction for future work.”）
- 在极具挑战性的 Super-GPQA 基准上，MoDr 的绝对性能仍不理想，可能受限于模型规模（3.5B）和预训练语料（0.8T tokens）。（§A.7 Expanded Results of Challenging Reasoning Benchmark, [[Sources/PDF/openreview-modr.pdf#page=19\|p.19]] — “However, we also acknowledge that the absolute performance of both Huginn-SFT and MoDr on this highly challenging dataset is not yet satisfactory.”）

### Wiki 保守推断

- Wiki 推断：实验主要基于 3.5B 规模的 Huginn 模型，未验证在更大规模或不同架构上的可扩展性。
- Wiki 推断：训练数据主要来自数学和常识推理，代码生成实验仅作为补充，未覆盖更广泛的任务类型。
- Wiki 推断：路由机制依赖 Top-1 硬门控，Top-2 虽在多数任务上提升但可能在特定数据集（如 AQuA）上性能下降，表明路由稳定性有待改进。

## 相关概念与主题

[[Topics/parallel-loop\|parallel-loop]] · [[Topics/language-modeling\|language-modeling]] · [[Topics/reasoning\|reasoning]] · [[Topics/efficiency\|efficiency]] · [[Topics/designs\|designs]] · [[Concepts/Mixture-of-Depth-Recurrent (MoDr)\|Mixture-of-Depth-Recurrent (MoDr)]] · [[Concepts/Depth-Recurrent Transformer\|Depth-Recurrent Transformer]] · [[Concepts/LoRA-based Multi-Branch Routing\|LoRA-based Multi-Branch Routing]] · [[Concepts/Hard-Gate Routing\|Hard-Gate Routing]] · [[Concepts/Auxiliary-Loss-Free Load Balancing\|Auxiliary-Loss-Free Load Balancing]] · [[Concepts/Latent Reasoning\|Latent Reasoning]]

## 相关论文

<!-- LLMWIKI:RELATIONS:START -->
| 论文 | 关系 | 说明 | 本端证据 | 对端证据 | 置信度 |
|---|---|---|---|---|---:|
| [[Papers/2608.26973\|Squeezing More from Limited Data with Recursive Transformers]] | `uses_same_mechanism（反向）` | 两篇论文都研究深度递归Transformer，并采用共享循环模块和轻量级深度条件化（如每步独立归一化参数或LoRA分支）来扩展计算深度。RecursiveGPT明确借鉴ALBERT的分解嵌入和跨层参数共享，而MoDr在Huginn的循环模块中集成LoRA分支，两者共享'递归权重共享+轻量级深度适配'的具体机制。 | §3.1 LoRA-based Multi-Branch Recurrent Module, [[Sources/PDF/openreview-modr.pdf#page=5\|p.5]] — “To mitigate these costs, MoDr integrates multiple low-rank adapters (LoRAs) to create distinct recurrent reasoning branches, with the weights of the original recurrent blocks be...” | §4 RecursiveGPT Architecture, [[Sources/PDF/2608.26973.pdf#page=5\|p.5]] — “We use recursive weight sharing as an architectural response to this compute-scaling problem. The architecture is a recursive causal decoder inspired by ALBERT (Lan et al., 2020...” | 0.85 |
<!-- LLMWIKI:RELATIONS:END -->

## 可以继续思考

- MoDr 的核心思想是什么？它如何将 Huginn 的单一循环推理转变为多分支动态接力？
- MoDr 的硬门控路由和无辅助损失负载均衡分别解决了什么问题？它们如何协同工作？
- 根据实验，MoDr 在哪些任务上提升显著？在哪些情况下性能可能下降？作者提出了哪些未来改进方向？

## 原始资料

- [[Sources/PDF/openreview-modr.pdf\|本地 PDF]]
- [openreview](https://openreview.net/forum?id=9Pba4rcQbE)
- [paper](https://openreview.net/pdf?id=9Pba4rcQbE)

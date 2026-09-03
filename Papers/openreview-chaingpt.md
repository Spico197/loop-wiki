---
type: paper
paper_id: openreview-chaingpt
title: 'ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates'
aliases:
- 'ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates'
- ChainGPT
authors:
- Yunao Zheng
- Xiaojie Wang
- Lei Ren
- Chen Wei
institutions:
- Beijing University of Posts and Telecommunications (BUPT), Beijing, China
- Li Auto Inc., Beijing, China
year: 2026
published_date: '2026-01-26'
venue: ICLR
category: designs
foundation: false
must_read: false
catalog_fit: strict
mechanism_tags:
- hierarchical-loop
focus_tags:
- architecture
- training-algorithm
- inference-algorithm
domain_tags:
- language-modeling
- reasoning
model_tags:
- ChainGPT
status: verified
source_commit: 4b4eafafe466737eec359f559b6aff7f0e603ccd
---

# ChainGPT: Dual-Reasoning Model with Recurrent Depth and Multi-Rank State Updates

> [!summary] 一句话结论
> ChainGPT 提出一种双推理架构，通过层内多子步状态更新（RWKV-Product）与层间循环深度结合，将推理移入潜在计算空间，在保持近线性复杂度的同时提升推理能力。

## 作者与单位

| 作者 | 论文署名单位 | 映射状态 |
|---|---|---|
| Yunao Zheng | Beijing University of Posts and Telecommunications (BUPT) | explicit |
| Xiaojie Wang | Beijing University of Posts and Telecommunications (BUPT) | explicit |
| Lei Ren | Li Auto Inc. | explicit |
| Chen Wei | Li Auto Inc. | explicit |

**论文署名单位：** Beijing University of Posts and Telecommunications (BUPT), Beijing, China；Li Auto Inc., Beijing, China

## 研究问题

标准 Transformer 的固定深度限制了其表达能力，使其难以端到端解决需要深度递归的复杂推理任务；现有 CoT 等方法依赖自然语言生成，计算成本随序列长度快速增长。

证据：§1 INTRODUCTION, [[Sources/PDF/openreview-chaingpt.pdf#page=1\|p.1]] — “Large Language Models (LLMs) have demonstrated strong capabilities in natural language interaction, but their architectures remain fundamentally constrained in expressive power. ... the fixed depth of standard Transformers places them within circuit classes such as AC0 or TC0 ... limits their ability to reliably perform reasoning tasks that scale with problem size ...”

## 前人工作及其不足

| 前人工作 | 研究方式 | 本文指出的不足 | 判断来源 | 证据 |
|---|---|---|---|---|
| Chain of Thought (CoT) | 通过中间自然语言步骤引导模型逐步推理。 | 推理受限于语言表达力，难以捕捉非线性或并行推理模式；输出长度随任务复杂度增长，带来显著计算开销。 | 本文作者评价 | §1 INTRODUCTION, [[Sources/PDF/openreview-chaingpt.pdf#page=1\|p.1]] — “However, since reasoning is represented as discrete token sequences, it is inherently restricted by the expres- siveness of language, making it difficult to capture nonlinear or parallel reasoning modes (Yao et al., 2023).” |
| Tree of Thoughts (ToT) | 采用树搜索探索更复杂的推理路径。 | 计算成本随分支或样本数量指数增长。 | 本文作者评价 | §1 INTRODUCTION, [[Sources/PDF/openreview-chaingpt.pdf#page=2\|p.2]] — “On the one hand, improved reasoning strategies can capture richer semantic structures but still rely on natural language, and their compu- tational cost grows exponentially with the number of branches or samples.” |
| RNN 模型（如 Mamba） | 利用循环结构提高效率，但状态矩阵容量有限。 | 有限维状态矩阵无法忠实保留详细上下文，在需要精确记忆的任务上表现不佳。 | 本文作者评价 | §1 INTRODUCTION, [[Sources/PDF/openreview-chaingpt.pdf#page=2\|p.2]] — “On the other hand, RNNs are more efficient but their finite-dimensional state matrices cannot faithfully retain detailed context, which hinders performance on tasks requiring precise memory (Jelassi et al., 2024).” |
| Jamba | 采用 Mamba 与 Transformer 层 1:7 交替堆叠，保留全自注意力。 | 嵌入的 O(N^2) 自注意力模块成为主要可扩展性瓶颈。 | 本文作者评价 | §2.2 DIFFERENT DESIGN PRINCIPLES OF HYBRID ARCHITECTURES, [[Sources/PDF/openreview-chaingpt.pdf#page=3\|p.3]] — “For instance, at a 32k context length, the computation of a single attention layer already exceeds that of seven Mamba layers combined.” |
| Samba | 在 Mamba 与滑动窗口注意力（SWA）之间交替实现混合建模。 | 纯窗口机制仍面临状态瓶颈，长上下文任务（>8k）性能下降。 | 本文作者评价 | §2.2 DIFFERENT DESIGN PRINCIPLES OF HYBRID ARCHITECTURES, [[Sources/PDF/openreview-chaingpt.pdf#page=3\|p.3]] — “pure window-based mechanisms still face state bottlenecks. Our experiments confirm that for long-context tasks (>8k), pure SWA architectures exhibit degraded performance” |
| RWKV-7 | 引入“对角 + 秩1”结构改进，在不大幅增加计算开销下获得适度性能提升。 | 每次更新限制为秩1，表达能力有限。 | 本文作者评价 | §2.1 EXPRESSIVE BOTTLENECKS OF RNN MODELS, [[Sources/PDF/openreview-chaingpt.pdf#page=3\|p.3]] — “To balance efficiency and expressiveness, RWKV-7 introduced a “diagonal + rank-1” structural re- finement, which achieved modest performance gains without substantial computational overhead.” |
| DeltaProduct | 通过多步 Householder 更新解决状态跟踪问题。 | 额外参数开销使其不实用。 | 本文作者评价 | §2.1 EXPRESSIVE BOTTLENECKS OF RNN MODELS, [[Sources/PDF/openreview-chaingpt.pdf#page=3\|p.3]] — “DeltaProd- uct (Siems et al., 2025) attempted to address this issue through multi-step Householder updates, but the additional parameter overhead makes it impractical.” |
| [[Papers/1807.03819\|Universal Transformer]] | 引入深度自适应机制，允许不同位置执行不同数量的计算步骤。 | 原文未明确说明。 | 本文作者评价 | §2.3 REASONING METHODS BEYOND FIXED DEPTH, [[Sources/PDF/openreview-chaingpt.pdf#page=3\|p.3]] — “Universal Transformer (Dehghani et al., 2019) introduced depth-adaptive mechanisms that allow different po- sitions to perform varying numbers of computational steps.” |
| [[Papers/2311.12424\|Looped Transformer]] | 将整个模型置于循环中，通过多次前向传播有效增加深度。 | 原文未明确说明。 | 本文作者评价 | §2.3 REASONING METHODS BEYOND FIXED DEPTH, [[Sources/PDF/openreview-chaingpt.pdf#page=3\|p.3]] — “Looped Transformer (Liu et al., 2023) placed the entire model in a loop, effectively increasing depth via multiple forward passes.” |
| [[Papers/2506.21734\|Hierarchical Reasoning Model (HRM)]] | 在层次级别上执行迭代计算。 | 原文未明确说明。 | 本文作者评价 | §2.3 REASONING METHODS BEYOND FIXED DEPTH, [[Sources/PDF/openreview-chaingpt.pdf#page=3\|p.3]] — “More recent work explores recursion in Transformers, such as the Hierarchical Reasoning Model (HRM) (Wang et al., 2025), which performs iterative computation across hierarchical levels, and the Depth- Recurrent Model, which refines the Looped Transformer by proposing recurrent depth approach.” |
| [[Papers/2502.05171\|Depth-Recurrent Model]] | 通过提出循环深度方法改进 Looped Transformer。 | 原文未明确说明。 | 本文作者评价 | §2.3 REASONING METHODS BEYOND FIXED DEPTH, [[Sources/PDF/openreview-chaingpt.pdf#page=3\|p.3]] — “More recent work explores recursion in Transformers, such as the Hierarchical Reasoning Model (HRM) (Wang et al., 2025), which performs iterative computation across hierarchical levels, and the Depth- Recurrent Model, which refines the Looped Transformer by proposing recurrent depth approach.” |

## 本文方法

- ChainGPT 由多个 Chain-Block 堆叠而成，每个块包含状态层和注意力层。（§3.1 OVERALL DESIGN, [[Sources/PDF/openreview-chaingpt.pdf#page=4\|p.4]] — “Each block consists of two core sub- structures: a state layer and an attention layer, as illustrated in Figure 1.”）
- RWKV-Product 采用多子步状态更新机制，每个子步有独立的键值表示和门控策略，在单次前向中执行多个子步，增加层内推理深度。（§3.2 RWKV-PRODUCT, [[Sources/PDF/openreview-chaingpt.pdf#page=4\|p.4]] — “It employs a “multi-substep reasoning” approach, in which multiple substeps are executed within a single forward pass. Each substep maintains its own key-value representations and gating strategy.”）
- 状态转移矩阵 A(xt) 具有“对角 + 秩-M”结构，注入矩阵 B(xt) 聚合各子步贡献。（§3.2 RWKV-PRODUCT, [[Sources/PDF/openreview-chaingpt.pdf#page=4\|p.4]] — “With independent update vectors, A(xt) exhibits a “diagonal + rank-M” structure.”）
- SGSA 仅关注局部窗口内的 token 和固定间隔采样的锚点 token，实现近线性复杂度的长程依赖建模。（§3.3 STATE-GUIDED SPARSE ATTENTION (SGSA), [[Sources/PDF/openreview-chaingpt.pdf#page=4\|p.4]] — “Attention Layer: Based on the output of the state layer, SGSA attends only to tokens within a local window and anchor tokens sampled at fixed intervals.”）
- 循环深度方法将模型分解为底部特征提取器、递归推理核心和顶部输出模块，递归核心迭代细化潜在状态直至收敛。（§4.1 OVERALL DESIGN, [[Sources/PDF/openreview-chaingpt.pdf#page=5\|p.5]] — “4 RECURRENT DEPTH APPROACH 4.1 OVERALL DESIGN The recurrent depth approach decomposes the model into three modules: a bottom-level feature ex- tractor, a recursive reasoning core, and a top-level output module.”）
- 采用基于熵的早停机制，当输出分布的熵差小于阈值时停止递归。（§4.2 ADAPTIVE REASONING DEPTH, [[Sources/PDF/openreview-chaingpt.pdf#page=6\|p.6]] — “an entropy-based early stopping mechanism monitors output stability. ... If ∆Ht(b) ≤ τ, recursion halts at step t.”）

## 相较前人的优势

- **作者主张：** 与固定深度 Transformer 相比，ChainGPT 在理论上具有图灵完备性，能够模拟任意可计算函数。（§1 INTRODUCTION, [[Sources/PDF/openreview-chaingpt.pdf#page=2\|p.2]] — “Theoretically, ChainGPT is Turing complete and can model any computable function.”）
- **作者主张：** 与 CoT 等生成式推理方法相比，ChainGPT 将推理移入潜在计算空间，避免自然语言表达限制和生成长度带来的计算开销。（§1 INTRODUCTION, [[Sources/PDF/openreview-chaingpt.pdf#page=2\|p.2]] — “By integrating multi-substep computation within layers and iterative refine- ment across layers, ChainGPT achieves both reasoning depth and efficiency, maintaining near-linear complexity.”）
- **实验支持：** 与纯 RNN 相比，SGSA 通过锚点机制解决状态瓶颈，在长序列上保持高召回率。（§5.2 VALIDATION OF ARCHITECTURAL EFFECTIVENESS, [[Sources/PDF/openreview-chaingpt.pdf#page=7\|p.7]] — “This in- dicates that SGSA’s “anchor writing + sparse pointer retrieval” mechanism effectively mitigates the capacity bottleneck caused by finite state dimensionality.”）
- **作者主张：** 与 Jamba 等混合架构相比，ChainGPT 的稀疏注意力将复杂度降至 O(N(W + N/G))，实现近线性扩展。（§2.2 DIFFERENT DESIGN PRINCIPLES OF HYBRID ARCHITECTURES, [[Sources/PDF/openreview-chaingpt.pdf#page=3\|p.3]] — “In contrast, ChainGPT employs a sparse attention design, reducing complexity to O(N(W + N/G)), where W denotes window size and G the global anchor interval, thereby enabling near-linear scala- bility.”）
- **实验支持：** RWKV-Product 通过多子步更新在参数增加很小的情况下提高有效秩，增强表达能力。（§5.2 VALIDATION OF ARCHITECTURAL EFFECTIVENESS, [[Sources/PDF/openreview-chaingpt.pdf#page=7\|p.7]] — “As shown in Table 2, with only a 0.1M increase in parameters, RWKV-Product reaches lower validation loss with fewer training steps, indicating that intra-layer multi-substep updates improve both training efficiency and representational capacity.”）

## 关键实验与结果

- **在 FineWeb 数据集上训练 0.5B 和 1.5B 参数模型，与 Qwen2.5 基线比较，评估六个语言理解与常识推理任务。：** ChainGPT 在相同参数规模下显著优于基线，尤其在 ARC-Challenge 和 HellaSwag 上提升明显。（§5.1 COMPREHENSIVE PERFORMANCE EVALUATION, [[Sources/PDF/openreview-chaingpt.pdf#page=6\|p.6]] — “As shown in Table 1, ChainGPT significantly outperforms baselines with the same parameter counts, with notable gains on ARC-Challenge and HellaSwag—tasks that require more complex reasoning—indicating stronger general-purpose reasoning ability.”）
- **在 MQAR 任务上比较 RWKV-7 与 ChainGPT（含 SGSA），序列长度从 128 到 2048。：** RWKV-7 在长序列上精度下降至 72.93%，而 ChainGPT 始终保持在 99% 以上。（§5.2 VALIDATION OF ARCHITECTURAL EFFECTIVENESS, [[Sources/PDF/openreview-chaingpt.pdf#page=7\|p.7]] — “Hybrid Architecture Resolves Associative Recall Bottlenecks On the MQAR task, with head dimension = 64 and number of heads = 2, the pure State Space Model architecture (RWKV-7) exhibits noticeable accuracy degradation as sequence length grows, whereas ChainGPT with SGSA maintains accuracy above 99% across settings (Table 3).”）
- **在 PG-19 上评估不同全局锚点间隔 G 的困惑度，与全局注意力和纯窗口注意力比较。：** 引入稀疏周期全局锚点后，困惑度轨迹与全局注意力几乎一致，而纯窗口注意力在 8K 上下文后性能下降。（§5.2 VALIDATION OF ARCHITECTURAL EFFECTIVENESS, [[Sources/PDF/openreview-chaingpt.pdf#page=8\|p.8]] — “In contrast, introduc- ing only sparse periodic global anchors yields a perplexity trajectory that closely matches the much more expensive global attention (Jamba approach), with no notable degradation.”）
- **在 GOAT 算术数据集上，从零训练 Qwen3、RWKV-7、其循环变体、HRM 和 ChainGPT，并比较 CoT 增强版本。：** 无 CoT 时 ChainGPT 准确率 57.53%，优于 HRM 的 54.00%；加入 CoT 后 ChainGPT+CoT 达 99.98%，远超 Qwen3+CoT 的 88.43%。（§5.2 VALIDATION OF ARCHITECTURAL EFFECTIVENESS, [[Sources/PDF/openreview-chaingpt.pdf#page=9\|p.9]] — “When combined with explicit CoT guidance, ChainGPT+CoT significantly surpasses Qwen3+CoT, achieving nearly perfect accuracy.”）
- **在 ARC-AGI-1、Sudoku-Extreme 和 Maze-Hard 三个困难任务上，训练 30M 参数 ChainGPT 并与 Direct Pred 基线比较。：** ChainGPT 在 ARC-AGI-1 上达到 38.6%，Sudoku-Extreme 上 54.4%，Maze-Hard 上 77.4%，均超过强基线。（§5.2 VALIDATION OF ARCHITECTURAL EFFECTIVENESS, [[Sources/PDF/openreview-chaingpt.pdf#page=9\|p.9]] — “As shown in Figure 7, ChainGPT achieves 38.6% accuracy on ARC-AGI-1—surpassing strong base- lines such as o3-mini-high and Claude-3.7-8K—54.4% accuracy on Sudoku-Extreme, and 77.4% accuracy on Maze-Hard with valid optimal solutions.”）
- **在单张 NVIDIA A800 GPU 上，序列长度 4K 到 16K，比较标准注意力、RWKV-Product 和混合架构的运行时延。：** 标准注意力呈二次方增长，RWKV-Product 近似线性增长，混合架构通过“状态压缩-稀疏聚合”实现近线性扩展。（§5.3 SPEED BENCHMARKING, [[Sources/PDF/openreview-chaingpt.pdf#page=9\|p.9]] — “Results in Figure 8 show that standard attention suffers from a quadratic scalability bottleneck as sequence length N increases, whereas RWKV-Product achieves approximately linear runtime growth with controllable overhead across sub-step configurations, enabling an efficiency–performance trade-off.”）

## 局限性

### 作者明确说明

- 原文未明确说明。

### Wiki 保守推断

- Wiki 推断：实验主要基于 0.5B 和 1.5B 参数模型，未在更大规模（如 7B 以上）上验证，其可扩展性尚待证实。
- Wiki 推断：理论证明依赖理想化条件（如无限精度、无限工作空间），实际实现中可能受数值精度和资源限制影响。
- Wiki 推断：在困难任务（ARC-AGI-1 等）上的实验仅使用 30M 参数模型和 1000 个训练样本，可能不足以代表大规模实际应用场景。

## 相关概念与主题

[[Topics/hierarchical-loop\|hierarchical-loop]] · [[Topics/language-modeling\|language-modeling]] · [[Topics/reasoning\|reasoning]] · [[Topics/designs\|designs]] · [[Concepts/ChainGPT\|ChainGPT]] · [[Concepts/RWKV-Product\|RWKV-Product]] · [[Concepts/State-Guided Sparse Attention (SGSA)\|State-Guided Sparse Attention (SGSA)]] · [[Concepts/Recurrent Depth\|Recurrent Depth]] · [[Concepts/Multi-Substep State Updates\|Multi-Substep State Updates]] · [[Concepts/Dual-Reasoning\|Dual-Reasoning]]

## 相关论文

<!-- LLMWIKI:RELATIONS:START -->
暂无已接受的论文—论文关系。
<!-- LLMWIKI:RELATIONS:END -->

## 可以继续思考

- ChainGPT 的 RWKV-Product 如何通过多子步更新提高状态更新的有效秩？
- SGSA 的“锚点写入 + 稀疏指针读取”机制如何解决 RNN 的状态瓶颈？
- ChainGPT 的循环深度方法如何与自适应早停结合，平衡推理深度与计算预算？

## 原始资料

- [[Sources/PDF/openreview-chaingpt.pdf\|本地 PDF]]
- [openreview](https://openreview.net/forum?id=kdZbxizwGK)
- [paper](https://openreview.net/pdf?id=kdZbxizwGK)

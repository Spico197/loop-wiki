---
type: paper
paper_id: edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion
title: 'Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion'
aliases:
- 'Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion'
authors:
- YiZhou Li
- Jinyi Xu
- Mingyu Yin
- Xianyi Zhao
institutions:
- School of AI and Advanced Computing, Xi’an Jiaotong-Liverpool University, Suzhou, China
- Bilibili Inc.
year: 2026
published_date: '2026-06-05'
venue: CVPR
category: applications
foundation: false
must_read: false
catalog_fit: strict
mechanism_tags:
- whole-stack
- full
- adaptive-halting
focus_tags: &id001
- applications/vision
- architecture/depth-control
domain_tags:
- vision
model_tags: []
survey_sections: *id001
loop_topology: whole-stack
sharing: full
depth_control: adaptive-halting
claims:
- param-efficiency
- compute-efficiency
comparison: []
status: verified
source_commit: b7ed896a6e211d7c23eaf5427db2ed44af36e79b
---

# Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion

> [!summary] 一句话结论
> Edge-RecViT 将边缘感知的 token 级动态递归深度分配与全共享隐藏层递归 Transformer 结合，在 ImageNet-1K 上以约 73% 更少参数和约 31% 更少 FLOPs 达到与 DeiT 相当或更高的 Top-1 精度。

## 作者与单位

| 作者 | 论文署名单位 | 映射状态 |
|---|---|---|
| YiZhou Li | School of AI and Advanced Computing, Xi’an Jiaotong-Liverpool University, Suzhou, China | explicit |
| Jinyi Xu | School of AI and Advanced Computing, Xi’an Jiaotong-Liverpool University, Suzhou, China | explicit |
| Mingyu Yin | Bilibili Inc. | explicit |
| Xianyi Zhao | School of AI and Advanced Computing, Xi’an Jiaotong-Liverpool University, Suzhou, China | explicit |

**论文署名单位：** School of AI and Advanced Computing, Xi’an Jiaotong-Liverpool University, Suzhou, China；Bilibili Inc.

## 研究问题

ViT 部署成本高；token 自适应方法虽降低 FLOPs，但全局注意力使语义弱的前景 token 获得最深计算、边缘 token 过早退出，且参数规模未减、深层权重利用率低；ViT 中全参数共享又易导致表征坍塌。

证据：§Abstract, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=1\|p.1]] — “Token-adaptive methods reduce FLOPs through dynamic depth computation, but they face two limitations: (1) Global attention overemphasizes highly similar foreground regions, causing token-adaptive modules to assign the deepest computation to semantically weak foreground tokens while prematurely exiting edge tokens rich in structural cues (as shown in Fig.”

## 前人工作及其不足

| 前人工作 | 研究方式 | 本文指出的不足 | 判断来源 | 证据 |
|---|---|---|---|---|
| DynamicViT / A-ViT / ATS / EViT 等 token 自适应方法 | 在层间插入过滤或早退模块，按 token 重要性分配计算或剪枝。 | 缺乏边缘感知，把深层计算分配给整个前景而非边界/轮廓 token；深层参数很少被激活，参数效率低。 | 本文作者评价 | §2.1. Efficient Vision Transformers, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=3\|p.3]] — “Existing dynamic ViTs exhibit two key limitations: (1) They do not sufficiently exploit token-level semantic complexity—lack edge awareness and assign deep computation to the entire foreground region instead of selectively focusing on boundary or contour tokens; (2) Despite adaptive ranking, a large portion of deep-layer parameters are rarely activated, resulting in low parameter efficiency.” |
| EA-ViT / MiniViT 等 ViT 参数共享方法 | 在注意力头、MLP 或嵌入维度等子模块中共享部分权重。 | 只共享少量参数，模型规模缩减有限，对主导计算成本 FLOPs 帮助小，部署效率有限。 | 本文作者评价 | §2.1. Efficient Vision Transformers, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=3\|p.3]] — “These methods only share a small subset of parameters across layers, achieving limited reduction in model size while offering little benefit for the dominant computational cost (FLOPs).” |
| [[Papers/1909.11942\|ALBERT 等 NLP 递归 Transformer]] | 跨层绑定权重，迭代应用一个或多个 Transformer 块，以共享权重实现多层特征细化。 | 原文未明确说明其在视觉任务中的不足；本文仅将其作为递归结构灵感来源。 | 本文作者评价 | §2.2. Recursive Transformers, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=3\|p.3]] — “[18] is the most notable example, tying weights across all layers to drastically reduce memory while preserving accuracy comparable to much larger models.” |
| [[Papers/2507.10524\|Relaxed Recursive Transformer / Mixture-of-Recursions (MoR)]] | 用逐层 LoRA 放松层绑定约束；或用轻量排序网络为 token 分配递归深度并结合递归 KV 缓存。 | 原文未明确说明其不足；本文将其视为更灵活的递归结构。 | 本文作者评价 | §2.2. Recursive Transformers, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=3\|p.3]] — “The Mixture of Recursions (MoR) framework [2] further enhances efficiency by dynamically assigning token-specific recursion depths through lightweight ranking networks and combining them with recursive key-value (KV) caching.” |

## 本文方法

- EARR 是置于 Transformer 前的两层 MLP，将 token 表示映射为 L=12 个深度 logits，经 softmax 取最大概率对应深度；[CLS] 固定为最大深度。（§3.1. Edge-Aware Ranker (EARR), [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=4\|p.4]] — “Edge-Aware Ranker (EARR) EARR is a lightweight two-layer MLP mapping token representations to depth scores: \$\$ \begin{array}{c} \mathbf {H} ^ {(1)} = \operatorname{GELU} (\mathbf {W} _ {1} \mathbf {X} ^ {\prime}) , \\ \mathbf {Z} = \mathbf {W} _ {2} \mathbf {H} ^ {(1)}, \end{array}\tag{2} \$\$ where \$\mathbf { W } _ { 1 } ~ \in ~ \mathbb { R } ^ { 2 C \times C }\$ and \$\mathbf { W } _ { 2 } ~ \in ~ \mathbb { R } ^ { L \times 2 C }\$ are learnable weight matrices (both without bias), and \$\mathbf { Z } \in \mathbb { R } ^ { L \times N }\$ represents the depth logits for all tokens.”）
- 递归 Transformer 仅含三组参数：head、共享 hidden、tail；token 先过 head，再按预测深度在共享 hidden 中迭代最多 10 次，达到 d_i=12 的 token 进入 tail。（§3.2. Recursive Transformer Block, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=4\|p.4]] — “The recursive transformer block consists of three independent parameter layers: a head layer, a shared hidden layer, and a tail layer.”）
- EARR 为每个 token 分配不同递归路径，在共享网络中引入 token 级异质性，从而缓解全参数共享导致的表征坍塌，使递归在 ViT 中可行。（§3. Method, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=4\|p.4]] — “With EARR, however, each token is assigned a distinct recursive path. This introduces token-wise heterogeneity into an otherwise shared network, restoring the functional diversity that fixed layers usually provide.”）
- 训练目标由置信度加权分类损失 CCE、稳定 logits 的 STB-loss 和防止深度分配坍塌的 DU-loss 组成。（§3.3. Regularization Losses for Stable Ranking, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=5\|p.5]] — “The total objective is N X ¯c = 1 N i=1 ci. (12) Ltotal = LCCE + λstb Lstb + λdu Ldu. (6) STB-Loss: Preventing Logit Instability Let Y denote the original CLS logit vector. We obtain the confidence-modulated prediction by applying a scalar discount YC = ¯c · Y . The final classification objective is the cross-entropy loss between the discounted prediction YC and the ground-truth label ˆy: To stabilize the depth ranking”）

## 相较前人的优势

- **实验支持：** 在 ImageNet-1K 上 Tiny/Small/Base 三档均以更少参数和 FLOPs 达到与 DeiT 相当或更高的 Top-1。（§4.2. Comparison to Prior Art, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=6\|p.6]] — “At Base, it achieves 82.0% vs. DeiT-B (81.8%) with the same ≈ 73% parameter reduction (86.0→23.2M) and ≈ 31% fewer FLOPs (35.2→24.39G).”）
- **实验支持：** EARR 将深度集中到语义边缘 token，在精度几乎不变的情况下显著降低 FLOPs。（§4.3. Ablation Study, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=7\|p.7]] — “As shown in Table 3, dynamic ranking substantially reduces FLOPs with nearly unchanged accuracy.”）
- **实验支持：** 仅共享中间层可在参数压缩与精度之间取得最佳折中，避免全共享带来的精度骤降。（§4.3. Ablation Study, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=8\|p.8]] — “Firstly, Recursion (Middle layers Shared) attains the highest accuracy (82.0%), indicating that middle- only recursion alleviates over-smoothing and rising inter- token similarity while keeping parameters low (23M).”）
- **作者主张：** 作者声称 Edge-RecViT 是首个将 token 自适应计算与参数共享统一起来的视觉 Transformer。（§1. Introduction, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=3\|p.3]] — “• Edge-RecViT is the first unified vision transformer that combine token-adaptive computation with parameter sharing.”）

## 关键实验与结果

- **ImageNet-1K，与 DeiT、ViT、DynamicViT、A-ViT、EViT、ATS、ToMe、FastViT、EfficientViT、SHViT、Vim、EfficientVMamba、ResNet、RegNet 等比较。：** Tiny 72.4%（1.6M/1.7G）对 DeiT-Ti 72.2%（5.8M/2.6G）；Small 80.3%（6.0M/6.3G）对 DeiT-S 79.8%（22.2M/9.2G）；Base 82.0%（23.2M/24.39G）对 DeiT-B 81.8%（86.0M/35.2G）。（§4.2. Comparison to Prior Art, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=6\|p.6]] — “At Tiny, it attains 72.4% Top-1 with only 1.6M parameters and 1.7 GFLOPs, essentially matching DeiT-Ti (72.2%) while using ≈ 72% fewer parameters (5.8→1.6M) and ≈ 35% fewer FLOPs (2.6→1.7G).”）
- **CIFAR-10/100，与 DeiT、ViT、EA-ViT、TinyViT 等比较。：** Tiny 99.00±0.3%/90.11±0.4%，Small 99.05±0.2%/90.30±0.2%，Base 99.16±0.2%/90.78±0.2%，均以更少参数和 FLOPs 达到或超过 DeiT 对应档。（§4.2. Comparison to Prior Art, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=6\|p.6]] — “At Tiny (1.6M/1.72G), it reaches 99.00 ± 0.3% (CIFAR-10) and 90.11 ± 0.4% (CIFAR-100), outperform- ing DeiT-Ti (98.19% / 86.61%) with ≈72% fewer pa- rameters and ≈34% fewer FLOPs, and surpassing EA- ViT while using nearly an order-of-magnitude less compute (16.0→1.72G).”）
- **ImageNet-1K 消融：无 ranker 固定深度 vs. 有 ranker 动态排序。：** 固定深度 82.1%/35.2G，动态排序 82.0%/24.4G，FLOPs 大幅下降而精度几乎不变。（§4.3. Ablation Study, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=7\|p.7]] — “No Ranker (Fixed Depth) 23 35.2 82.1 With Ranker (Ours) 23 24.4 82.0 Model Name Efficiency Top-1 Acc.”）
- **ImageNet-1K 消融：参数共享策略（全独立 / 仅中间共享 / 全层共享）。：** 全独立 81.4%/86M，仅中间共享 82.0%/23M，全层共享 68.9%/7M。（§4.3. Ablation Study, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=8\|p.8]] — “Finally, Recursion (Full layers Shared) minimizes parameters (7M) yet exhibits a clear accuracy drop (68.9%), reflecting loss of expressiveness under excessive sharing.”）
- **ImageNet-1K 消融：排序正则化（Full Reg. / w/o STB / w/o DU / w/o All）。：** Full Reg. 82.0%/24.39G；去掉 STB 降至 69.2%；去掉 DU 降至 61.1%/9.5G；全去掉 55.7%。（§4.3. Ablation Study, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=8\|p.8]] — “Table 5 shows that removing either loss degrades stability and accuracy, and removing both is worst.”）

## 局限性

### 作者明确说明

- 全层参数共享会导致明显精度下降（68.9%），因此本文只共享中间层，并非真正全隐藏层共享。（§4.3. Ablation Study, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=8\|p.8]] — “Finally, Recursion (Full layers Shared) minimizes parameters (7M) yet exhibits a clear accuracy drop (68.9%), reflecting loss of expressiveness under excessive sharing.”）
- 去掉 DU-loss 后 token 深度分配坍塌到前 2–3 层，说明动态深度分配对正则化高度敏感。（§4.3. Ablation Study, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=8\|p.8]] — “In contrast, removing the DU-loss leads to a collapse, where tokens are assigned only very shallow depths (as illustrated in Fig.”）

### Wiki 保守推断

- Wiki 推断：实验仅覆盖 ImageNet-1K 与 CIFAR-10/100 的图像分类，未给出检测、分割等密集预测任务的证据。
- Wiki 推断：所有模型均从 DeiT 监督检查点初始化并微调，未报告从零训练的大规模结果（仅 CIFAR-10 150 epoch 从零训练 91.5%）。
- Wiki 推断：FLOPs 按 224×224 统一脚本计算，未报告实际边缘设备上的延迟、内存或能耗。
- Wiki 推断：EARR 与递归深度的收益依赖正则化系数 λ_stb、λ_du，原文未给出其敏感性分析。

## 相关概念与主题

[[Topics/whole-stack\|whole-stack]] · [[Topics/full\|full]] · [[Topics/adaptive-halting\|adaptive-halting]] · [[Topics/vision\|vision]] · [[Topics/applications\|applications]] · [[Concepts/Edge-Aware Ranker (EARR)\|Edge-Aware Ranker (EARR)]] · [[Concepts/Recursive Transformer\|Recursive Transformer]] · [[Concepts/Token-Adaptive Computation\|Token-Adaptive Computation]] · [[Concepts/Parameter Sharing\|Parameter Sharing]] · [[Concepts/Dynamic Depth Allocation\|Dynamic Depth Allocation]] · [[Concepts/Early Exit\|Early Exit]]

## 相关论文

<!-- LLMWIKI:RELATIONS:START -->
| 论文 | 关系 | 说明 | 本端证据 | 对端证据 | 置信度 |
|---|---|---|---|---|---:|
| [[Papers/2111.05297\|Sliced Recursive Transformer]] | `uses_same_mechanism（反向）` | 两文都在视觉 Transformer 中沿深度方向递归复用共享权重以提升参数利用率，且都引入非共享/异质化组件来避免共享导致的表征退化（SReT 的非线性投影层 NLL，Edge-RecViT 的 token 级动态递归路径），机制高度对应。 | §3. Method, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=4\|p.4]] — “With EARR, however, each token is assigned a distinct recursive path. This introduces token-wise heterogeneity into an otherwise shared network, restoring the functional diversi...” | §3 Recursive Transformer, [[Sources/PDF/2111.05297.pdf#page=5\|p.5]] — “NLL is placed between two recursive operations to enable the non-linear transformation between each block’s output and input, to avoid learning trivial status for these recursiv...” | 0.86 |
| [[Papers/2111.14576\|Recurrent Vision Transformer for Solving Visual Reasoning Problems]] | `uses_same_mechanism（反向）` | 两篇论文都采用“在深度维共享 Transformer 编码器权重、形成循环/递归 Transformer”这一具体机制：RViT 在所有 T 层间共享编码器权重形成循环编码器；Edge-RecViT 的递归 Transformer 由 head、共享 hidden、tail 三组参数构成，token 在共享 hidden 中迭代。共享深度维权重是二者可辨识的共同机制，而非宽泛的“都是 Transformer”。 | §3.2. Recursive Transformer Block, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=4\|p.4]] — “The recursive transformer block consists of three independent parameter layers: a head layer, a shared hidden layer, and a tail layer.” | §3 The Recurrent Vision Transformer Model, [[Sources/PDF/2111.14576.pdf#page=4\|p.4]] — “Furthermore, inspired by the role of recurrent connections in the human’s vi- sual cortex [18], we modify the ViT Transformer encoder module by sharing the encoder weights among...” | 0.86 |
| [[Papers/2609.03216\|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]] | `addresses_same_problem（反向）` | 两篇论文都针对 ViT 推理成本高、固定计算分配忽略输入差异的问题，提出在单一共享主干内按输入难度动态分配计算的自适应高效 ViT 方案；ProgResViT 沿分辨率与宽度轴渐进，Edge-RecViT 沿 token 级递归深度轴分配，研究问题高度一致。 | §Abstract, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=1\|p.1]] — “Token-adaptive methods reduce FLOPs through dynamic depth computation, but they face two limitations: (1) Global attention overemphasizes highly similar foreground regions, caus...” | §Introduction, [[Sources/PDF/2609.03216.pdf#page=1\|p.1]] — “This fixed-cost design ignores two important sources of variation: images differ in difficulty, and correct predictions require different amounts of spatial detail.” | 0.86 |
| [[Papers/2609.15160\|T-LoopFormer: Token-Level Elastic-Depth Looped Transformers for Latent Reasoning With Dynamic Routing]] | `uses_same_mechanism（反向）` | 两篇论文都在参数共享的循环/递归 Transformer 中引入 token 级动态递归深度分配：T-LoopFormer 用两层 MLP 路由器按累积概率决定每个 token 是否继续循环，Edge-RecViT 用两层 MLP 的 EARR 为每个 token 预测递归深度。共享的具体机制是“轻量 MLP 路由器 + token 级递归深度分配 + 共享块迭代”，而非宽泛的循环相似。 | §3.1. Edge-Aware Ranker (EARR), [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=4\|p.4]] — “Edge-Aware Ranker (EARR) EARR is a lightweight two-layer MLP mapping token representations to depth scores: \$\$ \begin{array}{c} \mathbf {H} ^ {(1)} = \operatorname{GELU} (\mat...” | §3.2 Dynamic Token-Choice Routing, [[Sources/PDF/2609.15160.pdf#page=5\|p.5]] — “For each loop i, the router computes the cumulative probability that token τ requires a recursion depth of at least i: M X p(i) τ = ℓ=i πτ,ℓ, (3) and token τ executes loop i (i....” | 0.86 |
| [[Papers/2609.19107\|How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents]] | `uses_same_mechanism（反向）` | 两篇论文都采用共享参数的递归/循环 Transformer 核心：2609.19107 的 prelude–core–coda 中 core 块重复 K 次，Edge-RecViT 的共享 hidden 层被 token 按预测深度迭代复用，属于同一有辨识度的具体机制（权重共享的循环深度）。 | §3.2. Recursive Transformer Block, [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf#page=4\|p.4]] — “The recursive transformer block consists of three independent parameter layers: a head layer, a shared hidden layer, and a tail layer.” | §3 ARCHITECTURES, [[Sources/PDF/2609.19107.pdf#page=6\|p.6]] — “(2025): a prelude of transformer blocks embeds the input, a core of blocks is applied K times, and a coda of blocks produces the output (Equation 2).” | 0.83 |
<!-- LLMWIKI:RELATIONS:END -->

## 可以继续思考

- EARR 输出的深度概率如何转化为每个 token 的实际递归次数？[CLS] 为何被固定为最大深度？
- 为什么作者只共享中间隐藏层而不共享 head 和 tail？消融表如何支持这一设计？
- STB-loss 与 DU-loss 分别防止什么失败模式？去掉它们后精度和 FLOPs 如何变化？

## 原始资料

- [[Sources/PDF/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion.pdf\|本地 PDF]]
- [paper](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Edge-RecViT_Efficient_Vision_Transformer_via_Semantic-Refined_Dynamic_Recursion_CVPR_2026_paper.html)
- [github](https://github.com/RicardoLee510520/Edge-RecViT)

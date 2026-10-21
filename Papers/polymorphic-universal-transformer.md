---
type: paper
paper_id: polymorphic-universal-transformer
title: Polymorphic Universal Transformer
aliases:
- Polymorphic Universal Transformer
authors:
- Yilong Chen
- Zitian Gao
- Yihao Xiao
- Jason Klein Liu
- Xinyu Yang
- Yifan Luo
- Haoming Luo
- Zhengmao Ye
- Tingwen Liu
- Ran Tao
- Bryan Dai
institutions:
- Institute of Information Engineering, Chinese Academy of Sciences
- School of Cyber Security, University of Chinese Academy of Sciences
- IQuest Research
year: 2026
published_date: '2026-07-02'
venue: ACL
category: designs
foundation: false
must_read: false
catalog_fit: strict
mechanism_tags:
- whole-stack
- expert-routed
- adaptive-halting
focus_tags: &id001
- architecture/sharing
- architecture/depth-control
domain_tags: []
model_tags: []
survey_sections: *id001
loop_topology: whole-stack
sharing: expert-routed
depth_control: adaptive-halting
claims:
- compute-efficiency
- failure-mode
comparison: []
status: verified
source_commit: b7ed896a6e211d7c23eaf5427db2ed44af36e79b
---

# Polymorphic Universal Transformer

> [!summary] 一句话结论
> 论文提出 Polymorphic Universal Transformer（PUT），通过条件稀疏子空间、SiLU Attention 与不确定性感知的深度稀疏调度，在共享参数递归框架内缓解表示秩坍缩并降低计算量。

## 作者与单位

| 作者 | 论文署名单位 | 映射状态 |
|---|---|---|
| Yilong Chen | Institute of Information Engineering, Chinese Academy of Sciences；School of Cyber Security, University of Chinese Academy of Sciences | explicit |
| Zitian Gao | IQuest Research | explicit |
| Yihao Xiao | IQuest Research | explicit |
| Jason Klein Liu | IQuest Research | explicit |
| Xinyu Yang | IQuest Research | explicit |
| Yifan Luo | IQuest Research | explicit |
| Haoming Luo | IQuest Research | explicit |
| Zhengmao Ye | IQuest Research | explicit |
| Tingwen Liu | Institute of Information Engineering, Chinese Academy of Sciences；School of Cyber Security, University of Chinese Academy of Sciences | explicit |
| Ran Tao | IQuest Research | explicit |
| Bryan Dai | IQuest Research | explicit |

**论文署名单位：** Institute of Information Engineering, Chinese Academy of Sciences；School of Cyber Security, University of Chinese Academy of Sciences；IQuest Research

## 研究问题

标准 Universal Transformer 虽以共享参数解耦参数规模与逻辑深度，但存在线性计算成本与刚性权重共享导致的表示同质化、过平滑与秩坍缩；作者进一步指出“计算分布偏斜”（Compute Distribution Skew）是超深递归 Transformer 外推失败的主因。

证据：§Abstract, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=1\|p.1]] — “Polymorphic Universal Transformer Yilong Chen<sup>1,2</sup>, Zitian Gao<sup>3</sup>, Yihao Xiao<sup>3</sup>, Jason Klein Liu<sup>3</sup>, Xinyu Yang<sup>3</sup>, Yifan Luo<sup>3</sup>, Tingwen Liu<sup>1,2,</sup>†, Haoming Luo<sup>3</sup>, Zhengmao Ye<sup>3</sup>, Ran Tao<sup>3</sup>‡ , Bryan Dai<sup>3</sup> <sup>1</sup> Institute of Information Engineering, Chinese Academy of Sciences <sup>2</sup> School of Cyber Security, University of Chinese Academy of Sciences <sup>3</sup> IQuest Research chenyilong.616@gmail.com Abstract Although the Universal Transformer (UT) mitigates the diminishing re”

## 前人工作及其不足

| 前人工作 | 研究方式 | 本文指出的不足 | 判断来源 | 证据 |
|---|---|---|---|---|
| [[Papers/1807.03819\|Universal Transformer (UT)]] | 递归复用单组共享参数，并在每步注入深度嵌入以区分迭代步。 | 重复应用同一算子近似 Power Method，使表示收敛到主特征子空间并导致秩坍缩；且每步计算成本均匀、KV 缓存线性增长。 | 本文作者评价 | §2.2 Universal Transformer, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=2\|p.2]] — “Further- Unlike the heterogeneous composition of standard Transformers, this recurrence mirrors the Power Method.” |
| [[Papers/2405.16039\|UTMoE（以 MoE 替换稠密 FFN 的 UT 变体）]] | 用 MoE 层解耦参数数量与激活计算，作为稀疏递归基线。 | 虽通过条件计算推迟饱和，但深度收益仍呈次线性，未能实现持续深度扩展。 | 本文作者评价 | §5.2 Result, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=6\|p.6]] — “UTMoE delays this saturation by introducing conditional computation, but the gains remain sublinear.” |
| 标准深层 Transformer（Vanilla） | 堆叠不同参数的层，以参数增长换取性能。 | 面临内存墙与高质量语料枯竭，朴素扩展接近饱和；在等 FLOPs 下递归模型难以匹配其性能。 | 本文作者评价 | §1 Introduction, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=1\|p.1]] — “They face a persistent "depth paradox": in practice, UTs rarely match the performance of nonrecursive baselines with equivalent FLOPs (Tay et al., 2023; Saunshi et al., 2025).” |
| 动态计算分配（MoE、早退、token 路由跳层等） | 仅激活子网络或按 token 路由以降低计算开销。 | 原文未明确说明这些方法在递归深度场景下的具体不足，仅称本文受其启发设计弹性深度思考架构。 | 本文作者评价 | §A Related Work, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=12\|p.12]] — “Inspired by these works, ITT designs an elastic deep thinking architecture with Adaptive Token Routing (ATR) for efficient and adaptive computational resources allocation.” |

## 本文方法

- 功能多态：以递归深度 t 与状态 H_{t-1} 为条件的稀疏激活 FFN 模块，在共享参数下产生逐步不同的功能实现，并加入可学习步嵌入 P(t)。（§4.1 Functional Polymorphism via Conditional Sparse Subspaces, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=4\|p.4]] — “This allows distinct functional realizations under shared parameters, mitigating spectral collapse.”）
- SiLU Attention：在注意力输出投影后施加无参数的 SiLU 门控（SiLU(O)⊙O），以打破重复凸 token 混合带来的谱收缩。（§4.2 Nonlinearity Enhancement, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=4\|p.4]] — “(7) This parameter-free operation maintains convex token mixing yet alters contraction properties, em- pirically preserving higher-rank dynamics across recursive steps.”）
- 局部深度卷积：在 FFN 内插入因果 depthwise Conv1d，为每个专家的 token 序列提供局部归纳偏置。（§4.2 Nonlinearity Enhancement, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=4\|p.4]] — “We insert a causal depthwise convolution within the FFN to enhance local autoregressive modeling (Gao et al., 2025a): 4.1 Functional Polymorphism via Conditional Sparse Subspaces U = Dropout ( SiLU ( ˜U + Conv1ddw( ˜U; K) )) , (8) where ˜U denotes the FFN intermediate activations and K the Conv1d kernel size.”）
- 深度稀疏：用连续 ReLU 门控替代离散 Top-K 路由，并以幂律调度 κ(t;γ) 随深度降低 FFN 容量，配合逐步 ℓ1 正则与在线调整的 λ 系数匹配目标稀疏度。（§4.3 Sparsity via Adaptive Regularization, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=5\|p.5]] — “We impose a power-law schedule κ(t) to reduce capacity at deeper layers, reflecting a shift from feature ex- pansion to refinement: )−γ , γ > 0.”）
- 统一形式：前缀/后缀层使用独立参数（解耦边界）、每步显式连续加性残差、以及无辅助损失的批级全局负载均衡。（§4.5 Unified Formulation, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=5\|p.5]] — “Prefix and suffix layers use independent parameters, separating se- mantic encoding/decoding from recurrent latent reasoning and maximizing representational capac- ity.”）

## 相较前人的优势

- **实验支持：** 在匹配计算下取得最强平均分，Loop×4 与 Loop×8 均持续优于标准 UT，并与加深的稠密基线相当。（§5.2 Result, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=5\|p.5]] — “Table 1 reports that PUT achieves the strongest average score under matched compute, consistently surpassing standard UT across both Loop 2 and Loop 4 regimes while remaining competitive with depth-increased dense baselines.”）
- **实验支持：** 深度扩展性更好：随思考步数增加准确率单调提升，而 UT 较早饱和。（§5.2 Result, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=6\|p.6]] — “In contrast, PUT exhibits a monotonic and sustained improvement as depth increases, with no visible saturation up to eight steps.”）
- **实验支持：** 训练更稳定、数据效率更高：50B token 预训练中收敛更平滑、困惑度低于 UT 与 Vanilla。（§5.2 Result, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=5\|p.5]] — “PUT converges more smoothly and reaches lower perplexity than UT and the vanilla baseline at similar compute.”）
- **实验支持：** 深度稀疏带来更优的困惑度–FLOPs 权衡，默认配置约 50% 稀疏度。（§5.2 Result, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=8\|p.8]] — “The default configuration achieves a favorable balance between perplexity and FLOPs with approximately 50% sparsity.”）
- **作者主张：** 作者声称在复杂推理性能与基线相当的同时减少 64.7% 计算。（§Abstract, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=1\|p.1]] — “Experiments demonstrate that our model significantly enhances representation rank and robustness, achieving complex reasoning performance comparable to baseline while reducing computation by 64.7%.”）

## 关键实验与结果

- **按 LLaMA2 实例化 137M/156M/500M 规模模型，基线为 Vanilla、Standard UT、UTMoE、PUT，递归模型在 Vanilla 深度 2×/3×/4× 下评估，共享训练预算。：** PUT 在匹配计算下平均分最高；例如 Loop×8 下 PUT×8-A500M 平均 50.8，高于 UTMoE×8-A500M 的 49.7 与 UT-500M 的 47.7。（§Table 1, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=13\|p.13]] — “Vanilla-500M 1.00× 19.45 68.5 64.2 47.5 48.0 25.4 38.2 24.1 54.6 38.5 45.4 Depth ×2-1.09B 1.69× 17.10 73.2 66.5 49.1 51.5 28.8 41.5 26.5 57.2 42.8 48.6 Loop ×4 UT -500M 3.07× 18.20 70.8 65.5 48.0 49.5 26.5 39.8 25.5 55.8 40.2 46.8 UTMoE ×8 -A500M 3.07× 17.55 72.5 66.8 49.3 51.0 28.2 41.0 26.8 57.5 42.0 48.3 PUT ×8 -A500M 2.87× 16.90 74.1 67.5 49.8 52.8 29.1 42.1 27.5 58.8 43.5 49.5 Loop ×8 UT-500M 5.83× 17.65 72.0 66.0 48.8 50.8 27.5 40.5 26.2 56.5 41.5 47.7 UTMoE ×8-A500M 5.83× 16.85 74.5 67.8 50.1 52.5 29.5 42.5 27.8 59.0 44.0 49.7 PUT ×8-A500M 5.49× 16.27 76.0 68.8 50.7 54.0 30.5 43.3 28.5”）
- **消融实验：PUT 4-156M 在 150B token 预训练后，在匹配计算下逐项移除功能多态、SiLU Attention、局部深度卷积、深度稀疏，并比较 ReLU/Top-K 路由与辅助损失。：** 移除功能多态困惑度从 19.69 升至 23.89（最大退化）；移除 SiLU Attention 升至 19.92；移除局部深度卷积升至 20.33；关闭深度稀疏 FLOPs 由 3.29 升至 4.70 且困惑度升至 21.85；Top-K 路由 19.84，辅助损失 20.06。（§5.3 Ablation Studies, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=7\|p.7]] — “Removing functional polymorphism yields the largest drop, increasing perplexity from 19.69 to 23.89.”）
- **稀疏调度超参扫描：变化幂律衰减参数 γ 与 τ。：** 较慢衰减保留更多后期激活 token、FLOPs 更高但困惑度持续改善；激进衰减快速抑制后期计算并损害性能。（§5.2 Result, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=8\|p.8]] — “Slower decay schedules retain more active tokens in later steps, increasing FLOPs while consistently improving perplexity, whereas aggres- sive decay rapidly suppresses late computation and degrades performance.”）
- **非线性位置与 Conv-SiLU 设计消融（固定 FLOPs 预算）。：** 完全移除注意力非线性显著恶化困惑度；在 value 与 output 投影上施加非线性收益最大；小因果核与温和扩张比更大配置更优，额外 dropout 无收益。（§5.2 Result, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=8\|p.8]] — “Among partial variants, applying nonlinearity to the value and output projections yields the most substantial gains, outperforming query- or key-only designs.”）
- **ARC-AGI 1 上的组件消融（8 步内循环、自适应外循环，pass@n）。：** 完整模型 pass@1 为 53.75%；削弱 MLP 激活降至 29.75%；移除 Attention Softmax 崩溃至 2.00%。（§3.3 The Critical Role of Nonlinearity, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=3\|p.3]] — “The full model achieves 53.75% pass@1.”）
- **因果追踪分析：在 ouro-1.4B 模型上以 Patch Effect 度量各递归步的边际重要性。：** 因果效用强烈前置，后期深度收益递减；Attention 的平均 PE 显著大于 MLP，且两者均随深度衰减。（§3.1 Analysis of Universal Transformers, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=3\|p.3]] — “Module-level patching reveals a consistent gap between components: Attention exhibits substantially larger mean PE than the MLP across depths (Figure 2 Left).”）

## 局限性

### 作者明确说明

- 自适应路由与稀疏调度机制引入额外复杂度与计算开销，尤其在训练阶段，可能限制超大规模模型或实时应用中的可扩展性。（§7 Limitations, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=9\|p.9]] — “First, the adaptive routing and sparsity scheduling mechanisms introduce additional complexity and computational overhead, especially during training, which may limit scalability in extremely large models or real-time applications.”）
- 方法效果依赖稀疏衰减率、门控阈值等超参的精细调优，可能无法在不同任务或领域间最优泛化。（§7 Limitations, [[Sources/PDF/polymorphic-universal-transformer.pdf#page=9\|p.9]] — “Second, the effectiveness of our method depends on careful tuning of hyper- parameters such as sparsity decay rates and gating thresholds, which may not generalize optimally across different tasks or domains.”）

### Wiki 保守推断

- Wiki 推断：实验规模限于约 137M–500M 参数、50B–150B token 预训练，未验证更大模型或更长训练下的表现。
- Wiki 推断：评测集中于常识、阅读理解与逻辑类基准及 ARC-AGI 1，未覆盖生成、多模态或长上下文任务。
- Wiki 推断：摘要声称的 64.7% 计算节省未在正文表格中直接给出对应条目，其适用条件需谨慎对待。
- Wiki 推断：深度稀疏的收益依赖幂律调度超参，跨任务迁移性尚未被系统检验。

## 相关概念与主题

[[Topics/whole-stack\|whole-stack]] · [[Topics/expert-routed\|expert-routed]] · [[Topics/adaptive-halting\|adaptive-halting]] · [[Topics/designs\|designs]] · [[Concepts/Universal Transformer\|Universal Transformer]] · [[Concepts/Compute Distribution Skew\|Compute Distribution Skew]] · [[Concepts/Functional Polymorphism\|Functional Polymorphism]] · [[Concepts/Conditional Sparse Subspaces\|Conditional Sparse Subspaces]] · [[Concepts/SiLU Attention\|SiLU Attention]] · [[Concepts/Depth Sparsity\|Depth Sparsity]]

## 相关论文

<!-- LLMWIKI:RELATIONS:START -->
暂无已接受的论文—论文关系。
<!-- LLMWIKI:RELATIONS:END -->

## 可以继续思考

- Power Method 类比如何解释 UT 的表示秩坍缩？
- 条件稀疏子空间与 ReLU 门控如何在共享权重下产生逐步不同的算子？
- 深度稀疏的幂律调度与 ℓ1 正则反馈如何共同决定计算–性能权衡？

## 原始资料

- [[Sources/PDF/polymorphic-universal-transformer.pdf\|本地 PDF]]
- [openreview](https://openreview.net/forum?id=oNM8WcHyRo)
- [paper](https://aclanthology.org/2026.acl-long.1809/)

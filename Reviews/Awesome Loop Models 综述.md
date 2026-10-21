---
type: review
title: Awesome Loop Models 综述
aliases:
  - Loop Models 全景综述
  - Awesome Loop Models Survey
source_commit: b7ed896a6e211d7c23eaf5427db2ed44af36e79b
corpus_size: 337
updated: 2026-10-20
tags:
  - review
  - loop-models
  - recurrent-depth
---

# Awesome Loop Models：从权重共享到可扩展潜在计算

> [!abstract] 核心结论
> Loop model 的真正价值不是“少几层参数”，而是把**参数容量**和**执行深度**部分解耦：同一更新器可以针对不同样本执行不同次数，并在不增加参数的情况下增加测试时计算。这个承诺只有在三个条件同时满足时才成立：循环状态持续取得任务相关进展、训练覆盖了部署时会使用的深度、系统能把额外计算分配给真正困难的输入。否则，更多循环只会带来延迟、状态坍缩或 overthinking。

## 0. 范围、定义与引用方式

本文基于 Awesome-Loop-Models 固定版本 `b7ed896a6e211d7c23eaf5427db2ed44af36e79b` 以及本 Vault 中全部 **337 篇论文**。正文围绕问题和方法组织，不按发表时间逐篇罗列；正文未单独展开的工作收录在文末分主题导航中，因此全部 337 篇都能从本页进入本地论文卡片。

本文采用宽口径定义：只要模型反复应用共享或部分共享的变换来更新同一潜在状态，并把循环次数、停止条件或平衡点求解作为计算轴，就属于 loop model。典型形式可以写成“输入前奏 → 循环核心 → 输出尾声”：前奏产生初始状态，核心执行 `h(t+1) = F(h(t), x)`，尾声从任意一步读出预测。它不同于按 token 展开的传统 RNN，也不同于通过生成更多文字 token 增加计算的显式 Chain-of-Thought（CoT）；loop model 的主要计算发生在隐藏状态或隐式求解过程中。

> [!warning] 证据边界
> 当前语料中 274/337 篇标记为 2026 年工作，很多仍是预印本。本文所说的“共识”是库内多篇论文在各自设置中呈现的一致趋势，不代表已经得到长期、跨机构复现。本文没有联网抓取实时 citation 数；末尾阅读清单依据库内 `survey_core`、`must_read`、历史奠基地位以及后续工作依赖程度整理。

## 1. 研究背景：三个源头汇成一条路线

### 1.1 算法学习：让同一个更新器反复执行规则

Loop model 的第一个源头是 neural algorithm learning。[[Papers/1511.08228|Kaiser et al. (2016)]] 用卷积门控循环单元反复更新二维状态；模型在最长 20 位二进制数上训练，却可在最长 2000 位的加法和乘法上测试，说明权重共享能够形成可重复执行的算法，而不仅是训练长度内的模式拟合。[[Papers/2209.11142|Ibarz et al. (2022)]] 把这种思想推广到 CLRS-30：单一图处理器联合学习 30 种算法，在平均性能上接近单任务专家，研究焦点由“学会一个算法”转为“同一循环处理器能否复用算法原语”。

理论与构造工作随后澄清了能力来源。[[Papers/2301.13196|Giannou et al. (2023)]] 把输入序列视为指令和存储器，构造出能模拟计算机、线性代数程序及上下文梯度算法的常深度循环 Transformer。[[Papers/2311.12424|Yang et al. (2024)]] 在受控的 in-context data fitting 中加入每步输入注入，使循环模型以不到标准 Transformer 10% 的参数学习迭代算法，并观察到分布相关的不动点。[[Papers/2402.13572|Gao et al. (2025)]] 用 prelude–loop–coda 把输入处理、算法执行和输出映射分开，减少 vanilla looped Transformer 把所有角色压进同一块的负担。

长度外推是这条路线的核心检验。[[Papers/2409.15647|Fan et al. (2025)]] 通过自适应步数与步数依赖训练改善算术和算法任务的长度泛化；[[Papers/2410.01405|Xu et al. (2025)]] 则先给出循环 Transformer 的逼近率与结构性限制，再用 timestep modulation 让共享块知道“现在是第几步”。后续理论案例进一步表明，循环可以实现规范化梯度下降、幂法和电路归约，但这些结论依赖明确的结构与训练假设，而不能自动推广到开放域推理（[[Papers/2605.06609|Zhang et al., 2026]]; [[Papers/2606.00605|Wu et al., 2026]]; [[Papers/2608.31067|Ito et al., 2026]]）。

### 1.2 自适应计算：不同输入不该花同样多的步骤

第二个源头是 adaptive computation。[[Papers/1603.08983|Graves (2016)]] 提出 Adaptive Computation Time（ACT），让循环网络以可微的停止概率学习每个输入/输出之间需要多少内部步骤。[[Papers/1807.03819|Dehghani et al. (2019)]] 将这一思想带入 Universal Transformer：同一个 self-attention block 在深度方向共享，并可按位置停止，因此同时保留序列并行性和递归归纳偏置。

这两篇工作确立了一个至今仍未完全解决的问题：**停止规则到底是在识别问题难度，还是只学会了输出置信度、位置或训练深度的统计捷径？** 后来的大量 adaptive loop 工作，实际上都在重新回答这个问题。

### 1.3 隐式深度：不展开所有步骤，直接求最终状态

第三个源头是 implicit model。[[Papers/1909.01377|Bai et al. (2019)]] 的 Deep Equilibrium Model（DEQ）不固定展开深度，而是求解 `z = F(z, x)` 的平衡点，并用隐式微分把训练激活内存从随深度增长改为近似常数。[[Papers/2006.08656|Bai et al. (2020)]] 将单尺度 DEQ 扩展为多分辨率平衡系统，在 ImageNet 与 Cityscapes 上验证隐式层可以承担大型视觉任务。[[Papers/2111.05177|Geng et al. (2021)]] 用 phantom gradient 近似精确隐式梯度，缓解 root solving 和 Jacobian 求解带来的训练成本。

有限 loop 与 DEQ 的差别由此变得清晰：前者关心“执行有限的第几步最好”，后者关心“最终吸引点是什么”。二者共享动力系统视角，却不应因都出现收敛轨迹而被视为同一种训练方法。

### 1.4 被补回的谱系：共享深度早已跨越语言、视觉和算法执行

新目录补全后，loop model 不再像一条从 Universal Transformer 突然开始的窄线。[[Papers/1511.04491|Deeply-Recursive Convolutional Network]] 在超分辨率中把同一卷积层递归到 16 次，并以递归监督和 skip connection 解决训练困难（Kim et al., 2016）；[[Papers/1909.11942|ALBERT]] 将跨层参数共享带入大规模语言预训练，说明“减少独立层”也可以服务表示学习而非显式推理（Lan et al., 2020）；[[Papers/2003.12039|RAFT]] 则把共享更新器变成光流估计的迭代优化器（Teed & Deng, 2020）。三者共同说明，循环的历史主线不是某一种 Transformer 结构，而是**把任务写成可重复应用的状态更新**。

算法学习与自适应计算的中间环节也更完整了。[[Papers/2106.04537|Can You Learn an Algorithm?]] 让 recurrent residual network 在测试时执行更多步来解决更难实例（Schwarzschild et al., 2021）；[[Papers/2107.05407|PonderNet]] 用概率停止分布替代 ACT 的确定性余量机制（Banino et al., 2021）；[[Papers/2202.05826|End-to-end Algorithm Synthesis with Recurrent Networks]] 通过 recall 与 progressive training 抑制长循环 overthinking（Bansal et al., 2022）。在 implicit 分支，[[Papers/2006.08591|Monotone Operator Equilibrium Networks]] 用单调算子保证平衡点唯一且可稳定求解（Winston & Kolter, 2020），而 [[Papers/2211.09961|Path Independent Equilibrium Models]] 把额外测试时迭代是否有效与 path independence 联系起来（Anil et al., 2022）。这批工作使“可扩深”从经验现象变成了同时涉及表示、优化与动力系统的研究问题。

## 2. 现代 Loop Language Models 的核心问题

### 2.1 循环深度能否成为新的 scaling axis？

现代转折来自 latent test-time compute。Huginn 让共享 Transformer block 在隐藏空间反复运行；[[Papers/2502.05171|Geiping et al. (2025)]] 在 3.5B 参数、800B token 的预训练设置中发现，多项任务随推理循环从 1 增至 4、8、16、32 而改善，但不同任务的饱和点不同。Ouro 进一步系统化这一命题：[[Papers/2510.25741|Zhu et al. (2025)]] 在 53M 到 1.36B、1/2/4/8 个 recurrent steps、20B token 的设置下，主张循环深度可以成为模型规模和数据之外的第三条扩展轴。

为什么共享深度可能有效？[[Papers/2502.17416|Saunshi et al. (2025)]] 认为，一类推理任务需要的是长而可复用的计算过程，而不是每一步都由不同参数实现；其构造与实验显示，少参数循环模型可接近同有效深度、更多参数的普通 Transformer。[[Papers/2604.21106|Schwethelm et al. (2026)]] 给这个直觉加入重要定量限制：在其 iso-depth scaling 中，一个共享 recurrence 的等价值约为 0.46 个独立 block；截断反向传播会把它降到 0.38，hyper-connection 可提高到 0.65。也就是说，循环深度有价值，但“一次循环等于一层”通常是错误的预算假设。

规模化工作开始采用更严格对照。[[Papers/2604.12946|Prairie et al. (2026)]] 的 Parcae 以动力系统稳定条件建立 looped LM 的训练与推理缩放律。[[Papers/2607.16051|Gao et al. (2026)]] 的 Loopies 比较 layer-loop 与 model-loop，发现 layer-loop 在大训练预算后有更好的经验缩放和执行局部性。[[Papers/2609.01343|Wang et al. (2026)]] 的 SMELT 同时匹配每 token FLOPs、总参数和 KV cache，报告 compute-optimal 前沿上的训练 FLOPs 节省。三者共同把问题从“小循环模型能否超过大模型”推进到“预算完全匹配时，共享执行是否仍然更优”。

### 2.2 参数复用会不会牺牲知识容量？

循环减少独立层，也减少可用于存储事实和异质特征的参数。[[Papers/2603.08391|Frey et al. (2026)]] 直接比较“think harder”与“know more”：循环主要提升数学推理，memory bank 则恢复常识性能，组合后才在参数和 FLOPs 匹配下优于深层基线。[[Papers/2604.21999|Sapunov et al. (2026)]] 在 Sudoku-Extreme 上发现，单块 Universal Transformer 若没有学习型 memory token 几乎失败；增加 memory token 与增加递归深度在固定精度下可以互换。

MoE 是另一种补容量方法。[[Papers/2405.16039|Csordás et al. (2024)]] 的 MoEUT 以专家层分组和专门归一化，让 Universal Transformer 在语言建模中获得虚拟宽度。[[Papers/2603.04971|Chen et al. (2026)]] 的 Mixture of Universal Experts 让不同深度调用共享专家池，把执行深度转成可路由宽度。[[Papers/2606.04438|Chen et al. (2026)]] 的 LoopMoE 用迭代条件调制和容量平衡，使同一个 token 在不同循环访问不同专家；其 3B 与 9B compute-matched 实验显示相对 Vanilla MoE 的优势随规模扩大。[[Papers/2605.09165|Lee et al. (2026)]] 也发现，稀疏层对 looped LM 的规模化尤为关键。

这些结果支持一个较稳妥的判断：循环擅长复用“怎么处理信息”的参数，但未必擅长压缩“需要记住多少知识”。因此 memory、MoE 和循环是互补轴，而不是互相替代的压缩技巧。

### 2.3 从“多跑几步”转向 loop-native 设计

2026 年 10 月之后，研究重点进一步从证明循环有效，转向让模型从训练、状态到系统都原生支持多深度。[[Papers/2610.01153|LOOM]] 通过残差缩放、逐循环输入重注入和独立 router，把 looped MoE 稳定扩展到 9–12 次循环（He et al., 2026）；[[Papers/2610.12582|Elastic Latent Recurrence]] 用 gated delta update、混合深度训练和预算条件，使同一 4B/30B-A3B checkpoint 在一循环不付精度税、增加循环后继续获益（Ladhak et al., 2026）；[[Papers/2610.19975|LatentLoop]] 则把首次低分辨率处理与后续全分辨率循环结合，在 matched budget 下重新分配序列计算（He et al., 2026）。这些工作共同表明，循环数不是推理时随意调大的旋钮，而是必须进入训练分布、状态更新和计算分配的一级变量。

同一结论也来自系统化消融。[[Papers/2610.23036|Towards Looped Models Done Right, Part I]] 在 matched scale 下拆分 recurrence placement、input injection 与 recurrent state，支持 prelude–core–coda 加输入注入的组合（Huang et al., 2026）；[[Papers/towards-looped-models-done-right-part-ii|Part II: Rethinking at Fixed Points]] 进一步讨论接近固定点后如何截断反向传播、共享终端 KV、蒸馏 prefill 和复用 rollout state（Huang et al., 2026）。这条路线把“循环架构”重新定义为训练轨迹、终点几何和部署缓存的联合设计问题。

## 3. 如何让每一次循环真的推进推理

### 3.1 给共享块阶段感和更丰富的状态通道

严格共享会让每一步倾向于执行近似操作。早期 CoTFormer 允许当前循环关注全部历史循环状态，并以预算路由器选择计算量；[[Papers/2310.10845|Mohtashami et al. (2025)]] 因而把隐藏迭代解释为一种不生成文字 token 的 CoT。[[Papers/2601.21582|Knupp et al. (2026)]] 的 Dreamer 同时使用序列注意力、深度注意力和稀疏专家注意力，缓解单一隐藏宽度承载所有推理阶段的瓶颈。[[Papers/2608.15062|Hegazy et al. (2026)]] 的 RecurrentGPT 则用逐元素门控调制同一循环块，使其在 iso-FLOPs 下以更少参数逼近普通 Transformer。

有些工作直接规定每一步应朝什么方向移动。[[Papers/2608.03624|Shomali et al. (2026)]] 的 LoopMTP 将各步状态与未来多个 token 的嵌入软对齐，并学习聚合中间状态，降低“所有循环做同一件事”的风险。[[Papers/2606.31779|Fan et al. (2026)]] 的 LOTUS 用金标准 CoT token 监督并行潜在块，在 3B 规模缩小 latent reasoning 与显式 CoT 的性能差距。[[Papers/2607.00341|Fu et al. (2026)]] 的 DiscoLoop 同时循环离散实体嵌入与连续隐藏状态，以解决多跳推理中的桥接实体错位。[[Papers/2608.08888|Wang et al. (2026)]] 的 Full-bandwidth Transformer 不做典型 layer recurrence，而是把上一解码步的顶层隐藏状态反馈给下一步，说明“循环带宽”本身也是可设计变量。

### 3.2 奖励过程，而不只奖励最后答案

仅在最后一步监督会允许中间状态任意漂移。[[Papers/2602.10520|Williams et al. (2026)]] 的 RLTT 把奖励分配到完整 latent trajectory，在数学与非数学推理上优于只奖励末状态的 GRPO。[[Papers/2603.19714|Tang et al. (2026)]] 的 LoopRPT 将强化信号前移到循环模型预训练阶段，改善早期循环的可用性和 accuracy–compute Pareto 曲线。[[Papers/2609.01117|Chen et al. (2026)]] 的 Latent Recurrent Thoughts 则在冻结 LLM 前放置任务提议器和微型递归精炼器，使潜变量通过有界残差更新逐步改进。

这类工作强化了“过程监督有用”的经验，但不能据此断言内部轨迹等价于人类 CoT；监督信号可能只是让中间状态更容易被尾声读出。

### 3.3 安装循环：从头训练并非唯一选择

[[Papers/2410.20672|Bae et al. (2025)]] 将预训练 Transformer 的层压成共享递归块，并以 layer-wise LoRA 保留原层差异。[[Papers/2511.07384|McLeish et al. (2025)]] 通过预训练初始化、循环数 curriculum 和数据 curriculum 把现有语言模型改造成 recurrent-depth 模型；在其设置中，这比继续后训练原模型更有效地提升数学推理。[[Papers/2605.11011|Park et al. (2026)]] 的 LoopUS 把预训练层重组为 looped latent refinement，并研究循环扩深。[[Papers/2608.11233|Shapiro et al. (2026)]] 更系统地区分 installation、extrapolation、transfer 与 retention，提醒“成功装上循环”不等于原能力不丢失或新深度可泛化。

训练自由的路线更激进。[[Papers/2605.23872|Chen et al. (2026)]] 直接复用现成 Transformer 层形成循环，[[Papers/2608.17981|Mozer et al. (2026)]] 则把少量深层激活泄漏回浅层以形成 recirculation。它们说明预训练网络中存在可利用的迭代潜力，但由于没有显式的多深度训练，其增益应与“学会了可外推算法”分开解释。

## 4. 稳定性：更多循环为何会变坏

### 4.1 爆炸、停滞、漂移与 overthinking

循环块是离散动力系统。它可能快速收敛、保持边际运动、发生周期振荡，也可能逐步漂离有用表示。[[Papers/2604.07822|Kohli et al. (2026)]] 在受控多跳任务中发现 recurrent-depth Transformer 能做系统泛化和训练深度之外的外推，但默认初始化下不同随机种子差异很大，额外循环也会造成 latent overthinking。[[Papers/2605.26733|Yang et al. (2026)]] 针对“性能随循环数先升后崩”，用动力系统诊断有效性与稳定性的冲突。[[Papers/2608.18222|Viakhirev et al. (2026)]] 把轨迹分为 settling、marginal 和 drifting，并用终端固定点目标把模型推入更安全的测试时深度区域。

不同论文提出了互补稳定手段。[[Papers/2604.12946|Parcae]] (Prairie et al., 2026) 约束注入参数的谱范数；[[Papers/2604.15259|Labovich et al. (2026)]] 结合输入 recall 和外层归一化，同时追求可达性、输入依赖与几何稳定；[[Papers/2605.18797|Fu et al. (2026)]] 用 fully looped 结构简化稳定化；[[Papers/2606.01495|Capps et al. (2026)]] 的 CART 用 context anchor 保留原输入；[[Papers/2607.27656|Kim et al. (2026)]] 的 SCSE 将状态写成 source anchor 与偏差之和，避免深循环遗忘输入。

残差和归一化不是普通实现细节。[[Papers/2606.18524|Wang et al. (2026)]] 论证权重共享需要比普通深网更强的 `1/N` 残差缩放，并给出可跨循环数迁移的参数化。[[Papers/2607.13491|DeepLoop]] (Li et al., 2026) 将残差缩放指数调整为 `1/2` 以稳定深循环。[[Papers/2607.10681|Buehlmaier et al. (2026)]] 把 pre-LayerNorm 解释为隐式增益控制，指出循环 Jacobian 的谱半径比单纯算子范数更能描述稳定预算。[[Papers/2604.21254|Hyperloop Transformer]] (Zeitoun et al., 2026) 则只在循环中段加入 hyper-connection，以增强信号传播和不同循环的表达差异。

### 4.2 收敛不等于算对了

机制研究给出了两个看似相反、实则兼容的观察。[[Papers/2604.11791|Blayney et al. (2026)]] 在 [[Papers/2502.05171|Huginn]]、[[Papers/2510.25741|Ouro]] 与改造模型中发现，循环块可趋向逐层不同的周期固定点，并重复前馈网络中的推理阶段。[[Papers/2605.17811|Shen et al. (2026)]] 则发现同一共享模型可在不同时间尺度上涌现两种角色。共享参数因此并不必然导致同质状态；关键是状态、step signal 和输入注入能否诱导功能分化。

但“有固定点”不能作为成功证据。[[Papers/2607.11116|Singh et al. (2026)]] 在物理结构 DEQ 中发现 lazy identity collapse：模型让初始化直接接近输出，求解器随后只是复制初态。[[Papers/2608.26556|Kim et al. (2026)]] 还发现相同架构、目标和准确率可因初始化进入 fold、Neimark–Sacker 等不同动力学相，从而产生不同测试时 scaling。[[Papers/2605.07277|Jore et al. (2026)]] 的 Bifurcation Models 更指出，多解问题本就需要一组吸引子；强迫单点收敛可能抹掉合法解的多样性。

## 5. 自适应计算：把循环花在何处

### 5.1 样本级与 token 级深度

[[Papers/2507.10524|Bae et al. (2025)]] 的 Mixture-of-Recursions 用轻量路由器给每个 token 分配递归深度，并设计递归级 KV cache；它同时优化参数共享和 token-wise compute。[[Papers/2511.08577|Fu et al. (2026)]] 的 Think-at-Hard 只让被判定为困难的 token 进入额外潜在迭代，并用 depth-aware LoRA 缓解共享限制。[[Papers/2603.01914|Song et al. (2026)]] 的 AdaPonderLM 使用迭代特定门和单调持久 mask，在基本保持语言建模性能时减少平均计算。

[[Papers/2602.11451|Jeddi et al. (2026)]] 的 LoopFormer 不只学习一个停止点，而是通过时间/步长条件和 shortcut consistency，使同一模型在多种用户预算下工作。[[Papers/2607.10110|Yu et al. (2026)]] 的 CHASE 将类似思想放入 Looped Mamba，选择可跳过的 exit state。它们共同代表“elastic depth”：模型不是只在一个最优循环数上准确，而应形成完整的质量—预算曲线。

### 5.2 Gate 是否真的理解难度

[[Papers/2602.08864|Moosa et al. (2026)]] 构造复杂度可控任务，发现 token 级计算量虽能在无监督下与难度相关，却没有自动带来算法泛化，而且提前决策与在线停止会学到不同策略。[[Papers/2607.20519|Popescu et al. (2026)]] 比较 halting gate 与 trajectory readout，发现固定先验深度监督和简单置信度读出有时可匹敌或超过联合学习的门。[[Papers/2509.23314|Pappone et al. (2025)]] 从两尺度动力学出发，以状态二阶差分设计早停，在其延迟—质量实验中优于输出 KL 和一阶变化。

随机深度的作用也不只是在推理时省算力。[[Papers/2606.29983|Kuo et al. (2026)]] 用训练时随机停止与 RL-Halting 降低长度外推的跨种子方差和循环敏感性，但明确发现稳定性不保证最优外推。[[Papers/2608.24136|Kamiya et al. (2026)]] 反过来在推理时把中间 readout 变成反馈力注入状态，无需重训即可引导 Sudoku 和 Maze 轨迹。

### 5.3 层路径、并行路径与真实服务

自适应计算也可以发生在层段。[[Papers/2507.07996|Li et al. (2025)]] 的 CoLa 用 MCTS 为每个输入搜索“跳过或重复哪些预训练层”，无需微调即可改变测试时深度。[[Papers/2606.06574|Li et al. (2026)]] 的 POLAR 学习预测这种 program-of-layers，避免逐样本昂贵搜索。

并行循环试图减少串行等待。[[Papers/2510.24824|Wu et al. (2025)]] 的 PLT 通过跨循环并行和共享 KV 表示，把 latency 拉近普通 Transformer。[[Papers/openreview-modr|Zhang et al. (2026)]] 的 MoDr 在 Huginn 循环块中路由多个 LoRA 分支，把单轨迹改成多分支潜在探索。[[Papers/2606.18023|Yang et al. (2026)]] 的 LoopCoder-v2 对 7B PLT 做逐循环诊断，发现第二次执行贡献主要提升，第三次及以后因位置偏移和递减细化收益而回退。

动态深度落地还会遇到 batching 碎片。[[Papers/2608.09444|Schwethelm et al. (2026)]] 用 Continuous Depth Batching 按循环粒度调度 prelude、core 和 coda，并在 [[Papers/2510.25741|Ouro]] 与 [[Papers/2502.05171|Huginn]] 上改善吞吐和在线延迟。它提醒研究者：平均少几步不等于真实服务更快，必须把调度和尾延迟纳入评估。

## 6. Flat、Hierarchical 与 Equilibrium：结构选择

### 6.1 Flat loop：最简单的基线，也是最重要的对照

Flat loop 反复执行一个 block 或连续的一组 block。它结构简单、参数效率高、容易调节推理深度，但不同计算阶段必须挤在同一个状态更新函数中。[[Papers/2603.21676|Chen et al. (2026)]] 在组合泛化任务中用 depth recurrence 形成“vertical CoT”，并稳定执行超过 20 步；[[Papers/2604.07822|Kohli et al. (2026)]] 进一步显示输入注入、初始化和训练循环数会决定 flat loop 能否外推。

若任务只需要重复同一种局部操作，flat loop 往往足够；若需要规划—执行两种时间尺度，或每一步要调用不同知识子空间，则需要显式增强状态、专家或层级结构。

### 6.2 Hierarchical loop：把计划与执行拆成不同时间尺度

HRM 用快、慢两个循环模块耦合局部计算和高层规划。[[Papers/2506.21734|Wang et al. (2025)]] 在仅约 27M 参数和 1000 训练样本的设定中，于 Sudoku、Maze 和 ARC 等任务报告强结果，因而推动了 tiny recursive reasoner 路线。[[Papers/2604.14442|Han et al. (2026)]] 对 flat 与 hierarchical shared-weight Transformer 做匹配实验，发现双时间尺度结构显著优于朴素 flat iteration，但相对普通独立层 Transformer 的优势会受调参预算影响。

结构细节决定层级是否真实存在。[[Papers/2605.20784|Miyanishi et al. (2026)]] 研究快慢状态的 interaction locality，说明交互位置影响层级计算；[[Papers/2606.03741|Chadha et al. (2026)]] 研究何时重新规划，并把慢状态视为可持续多个快步骤的 subgoal。[[Papers/2602.11698|Yu et al. (2026)]] 的 SpiralFormer 不使用固定双层级，而以 multi-resolution recurrence 捕捉不同尺度依赖。

HRM 的语言扩展包括 [[Papers/2605.20613|Wang et al. (2026)]] 的 HRM-Text，它加入适合语言预训练的归一化和完成目标；[[Papers/2605.28919|Lakkapragada et al. (2026)]] 的 CosmicFish-HRM 面向紧凑语言模型并加入自适应推理；[[Papers/openreview-chaingpt|Zheng et al. (2026)]] 的 ChainGPT 同时使用层内多子步状态更新和层间 recurrent depth；[[Papers/2608.08113|Panwar et al. (2026)]] 的 ReLIT 则把轻量层级递归模块嵌入冻结 TinyLlama，使输出只在递归结束后生成。

### 6.3 Tiny recursive reasoner：小网络、长轨迹

[[Papers/2510.04871|Jolicoeur-Martineau (2025)]] 的 TRM 将 HRM 简化为单个两层小网络，反复更新潜在状态和候选答案，在 Sudoku、Maze 与 ARC-AGI 上显示 7M 参数模型可以形成很强的任务专用推理。[[Papers/2512.14693|Gao et al. (2025)]] 的 Universal Reasoning Model 通过短卷积和截断循环反传改善通用 Transformer 的非线性与训练稳定性。

后续工作主要检验“递归结构的哪一部分真的必要”。[[Papers/2603.08082|Rauba et al. (2026)]] 在字符级算法任务中匹配 block-pass 预算，发现非绑定深度和 flat 双流最稳定，完整自回归 TRM 没有一致收益。[[Papers/2603.05234|Komisarczyk et al. (2026)]] 的 Recursive Inference Machine 把这些模型统一为状态转换，并用 reweighting 改善 ARC/Sudoku 和噪声表格分类。[[Papers/2604.18839|Cameron et al. (2026)]] 的 Denoising Recursion Model 让状态先受损再多步去噪，避免每步只做局部确定性修正。[[Papers/2605.19943|Sghaier et al. (2026)]] 的 Probabilistic TRM 在推理时注入噪声，以跳出确定性递归的次优吸引点。

[[Papers/2605.19376|Baek et al. (2026)]] 将递归推理写成生成过程，[[Papers/2605.21488|Huang et al. (2026)]] 的 Equilibrium Reasoner 则学习吸引子并同时扩展 depth 与 breadth。[[Papers/2606.18206|Movahedi et al. (2026)]] 的 Fixed-Point Reasoner 用收敛作为端到端停止信号，并以 pre-norm 和残差缩放改善深层传播。这些变体表明，tiny reasoner 的核心并非某一个固定 HRM/TRM 图，而是“持久状态 + 可重复更新 + 合适训练目标”的组合。

### 6.4 Implicit / equilibrium：求吸引点而不是挑最后一步

[[Papers/2502.07827|Schöne et al. (2025)]] 的 implicit SSM 通过迭代到固定点恢复 RNN 式非线性状态转移，同时尽量保留并行训练。[[Papers/2605.12466|Fein-Ashley et al. (2026)]] 的 Attractor Model 把有限 looped LM 解释为 Picard 迭代的截断版本，直接在输出嵌入空间求吸引点，以缓解固定深度、训练不稳定和随步数增长的内存。

生成任务也可以采用这一语义。[[Papers/2605.31215|Miele et al. (2026)]] 把 masked generation 写为 fixed-point process，使生成不再依赖固定去噪步数。与之不同，[[Papers/2605.26106|Lee et al. (2026)]] 的 LoopMDM 在本身已有去噪时间轴的 masked diffusion LM 中选择性循环中早期层，证明“去噪迭代”和“网络深度迭代”可以成为两个独立计算轴。

隐式模型的主要风险在反向稳定性。[[Papers/2608.23725|Silva et al. (2026)]] 用 response renormalization 抑制临界 DEQ 的近奇异伴随放大，同时尽量保留良态梯度通道。[[Papers/2607.28989|Silva et al. (2026)]] 的 SILVA Networks 则把隐式更新拆成刺激、局部交互、全局交互、阻尼和读出，以跨图像、分子和图任务识别真正起作用的交互项。[[Papers/2605.09226|Xu et al. (2026)]] 探索将量子信息通过不同路径注入 implicit GNN，扩展了固定点图模型的输入机制。

## 7. 效率与系统：参数少不代表部署便宜

### 7.1 激活、KV cache 与长上下文

有限循环在训练时仍要保存展开轨迹，在自回归推理时还可能重复构建 KV。[[Papers/2605.07721|Vendrell et al. (2026)]] 的 MELT 让每层循环共享固定大小 KV，并用门控更新，使 cache 不随循环深度线性增长。[[Papers/2607.15456|O'Neill et al. (2026)]] 的 Looped Latent Attention 利用循环轴上的低秩结构压缩跨循环 KV，在相同缓存预算下优于按头、层或精度压缩。[[Papers/2604.17224|Çakar et al. (2026)]] 的 LASER 则利用 TRM 展开激活的低维子空间，以动态 SVD 降低训练激活内存。

长序列还受到 attention 二次复杂度约束。[[Papers/2605.20670|Deng et al. (2026)]] 的 LT2 用线性或稀疏 attention 替换循环核心中的全注意力，并显示混合 Full+GDN 结构可在长上下文维持更平坦的 decode 速率。[[Papers/2608.18230|Lin et al. (2026)]] 的 MixerLoop 只循环 Gated DeltaNet mixer，而只执行一次稠密 FFN，从计算分解角度追问：额外 recurrence 应花在信息混合还是知识容量上。

### 7.2 硬件局部性、压缩与小数据

Layer-loop 与 model-loop 即便理论 FLOPs 相同，设备行为也不同。Gao et al. (2026) 指出，连续复用同一层能缩短参数与梯度的复用距离，并减少跨 pipeline stage 的循环依赖。[[Papers/2606.31796|Kwon et al. (2026)]] 的 CHERRY 结合层级专家、深度压缩和选择性监督，探索从 1.8B 到 122B 的循环专家压缩。[[Papers/2606.26488|Jim et al. (2026)]] 则发现，朴素 INT4、剪枝和蒸馏可能保留局部预测，却摧毁递归推理的全局轨迹；逐通道校准和 trajectory fidelity 是更可靠的边缘部署诊断。

[[Papers/2608.26973|Gülbahar et al. (2026)]] 的 RecursiveGPT 关注另一种资源约束：在 10M/100M word 的小数据预训练中，用共享块增加每 token 计算，使参数量与训练数据量不必同步增大。它说明 loop model 的优势有时不在推理扩展，而在数据有限时提高参数利用率。

### 7.3 持久状态存在理论上限

[[Papers/2605.30757|Zhang et al. (2026)]] 比较 CoT 与 compressed loop，证明若循环只能携带固定大小的持久状态，增加循环步数也不能替代 CoT 随生成 token 增长的工作记忆；指针追逐实验中，当状态槽少于链数量时准确率明显崩溃。这给“潜在循环能完全替代显式 CoT”划出重要边界：时间更多不代表工作空间更大。

### 7.4 Loop-native 系统：缓存、量化、动态退出与推测解码

近期系统工作不再把每次循环简单视为一次完整 Transformer 重放。[[Papers/2610.02383|The Surprising Effectiveness of Shared Memory]] 只让首轮写入完整 KV，后续循环读取共享记忆和短局部窗口，显示缓存共享本身可以成为训练归纳偏置（Monea et al., 2026）；[[Papers/2610.07940|Hybrid Latent Attention]] 把旧 token 压成每轮可读的 latent，在 Ouro 上同时缩小 KV 和提高并发（Chen et al., 2026）。[[Papers/2610.09013|Ragged KV]] 进一步让不同 token 以不同深度退出，而无需被 batch 中最深 token 拖住（Mishra et al., 2026）。

压缩与执行也开始利用跨循环相关性。[[Papers/2610.10381|ResidualQuant]] 以末轮 KV 为锚、把其他循环存成 2-bit residual（Kim et al., 2026）；[[Papers/2610.13041|RAMP]] 根据误差会被后续循环衰减的观察，在 Huginn prefill 前段使用 FP8、末段回到 BF16（Wan & Chen, 2026）；[[Papers/2610.21594|LoopAhead]] 从早期循环状态推测未来 token，并用中间循环反馈暂停错误分支（Liu et al., 2026）。这些结果把评估单位从“每 token FLOPs”扩展到 cache bytes、并发数、prefill/decode 吞吐和动态 batch 利用率。

## 8. 实验范式：怎样证明 Loop 真有用

### 8.1 三类预算对照

实验首先要说清比较的是哪一种效率：

- **Iso-parameter**：参数相同，允许循环模型使用更多 FLOPs。它回答“固定模型存储时，多想是否有用”。
- **Iso-FLOPs / iso-depth**：总 block applications 相同，普通模型使用互不共享的层。它回答“共享权重是否提供更好的归纳偏置”。
- **Iso-training-compute**：训练 token、前反向 FLOPs、激活策略和后训练预算均匹配。它回答“用同样的钱训练 loop 是否更划算”。

[[Papers/2510.25741|Ouro]] (Zhu et al., 2025) 同时在参数匹配和计算匹配下比较算术表达式与通用基准；[[Papers/2606.04438|LoopMoE]] (Chen et al., 2026)、[[Papers/2607.16051|Loopies]] (Gao et al., 2026) 和 [[Papers/2609.01343|SMELT]] (Wang et al., 2026) 则把总参数、active FLOPs、训练 token、KV cache 或后训练纳入更严格控制。没有这些对照，“小模型超过大模型”只能支持参数效率，不能支持总计算效率。

### 8.2 算法、推理与常识任务

算法任务常用二进制运算、复制/排序、ListOps、图算法、状态追踪、p-hop、Sudoku、Maze 与 ARC-AGI。它们可以独立改变训练长度、测试长度和组合深度，是检测 algorithmic generalization 的最好显微镜。[[Papers/2604.25551|Bollen et al. (2026)]] 从表达力上证明，无向图中收敛型 RGNN 与满足 graded bisimulation invariance 的中止型 RGNN 等价，说明“何时停”和“是否收敛”在特定图逻辑下可以统一。

通用语言模型通常报告验证 perplexity，以及 ARC、HellaSwag、LAMBADA、OpenBookQA、PIQA、WinoGrande、MMLU、GSM8K 等准确率。[[Papers/2608.29376|Sirivella et al. (2026)]] 在自然语言到 Python 代码生成中沿整个训练轨迹比较 TRM-AR 与参数/深度匹配 Transformer，发现相对优势随训练阶段变化；因此只挑最终或最佳 checkpoint 会误判递归归纳偏置。

### 8.3 机制和动力学指标

除了最终分数，loop paper 至少应报告：逐步 accuracy/loss、不同循环数曲线、隐藏状态位移、停止分布、跨随机种子方差、平均与尾部计算，以及未见深度上的表现。

探针结果尤其需要谨慎。[[Papers/2507.02199|Lu et al. (2025)]] 在 [[Papers/2502.05171|Huginn]] 算术任务中没有找到稳定的 latent CoT 证据，不同循环块和解码器给出不一致解释。[[Papers/2604.09870|Kirin et al. (2026)]] 发现 [[Papers/2510.25741|Ouro]] 状态更倾向关系式而非绝对式偏好编码，但原论文三个主要量化结果因评估错误被高估。[[Papers/2608.03263|Lam-Muir et al. (2026)]] 将组合“点火”定位为 readout interface 上的 commit event，而不是隐藏状态中的阶段广播。[[Papers/2608.16085|Lam-Muir et al. (2026)]] 又区分答案的行为出现、内部可访问性和训练时间发展，指出若探针样本资格由待研究行为本身决定，纵向结论可能不可识别。

## 9. 跨领域应用：哪些问题真的适合迭代精炼

### 9.1 视觉、多模态、生成与逆问题

[[Papers/2604.09168|Goyal et al. (2026)]] 的 ELT 以 loop 内自蒸馏训练图像/视频生成器，使中间深度也能输出，形成 anytime quality–compute trade-off。[[Papers/2608.04879|Gruszczynski et al. (2026)]] 在 recurrent ViT 上比较普通 recurrence、Neural ODE 和深度监督，发现标准 ViT 在 FLOPs 受限时更好，而循环 ViT 在参数存储受限时更有优势；高阶 ODE solver 的提升更像架构偏置，而非单纯数值求解更准。

多模态模型中，[[Papers/2602.09080|Xu et al. (2026)]] 用递归 connector 和单调递归损失，使大型视觉语言模型按设备预算逐步细化。[[Papers/2605.18464|Carnemolla et al. (2026)]] 的 PERL 在冻结 CLIP latent space 中加入轻量循环推理。[[Papers/2607.28751|Wang et al. (2026)]] 的 ReLoop-UME 固定 token workspace，用可学习 retrieval registers 和 recurrent depth 改善通用多模态检索。

几何与逆问题中的循环更像优化器展开。[[Papers/2606.03287|Zhang et al. (2026)]] 的 BA-T 反复更新双视图 bundle adjustment 状态；[[Papers/2605.30215|Burzio et al. (2026)]] 的 Déjà View 循环复用 Transformer 做多视图 3D 重建。[[Papers/2605.19705|Clerc et al. (2026)]] 的 i-DEQ 通过 inertial fixed-point update 改善图像恢复稳定性。[[Papers/2608.20524|Diaz-Delgado et al. (2026)]] 将冻结 CLIP 先验放入 ADMM 展开的泊松逆问题求解器，在去马赛克和去模糊中用自监督目标训练轻量解码器。

### 9.2 机器人、强化学习与世界模型

[[Papers/2602.07845|Tur et al. (2026)]] 的 RD-VLA 用共享动作头在潜在空间反复细化动作；在 LIBERO/CALVIN 上，KL-based adaptive exit 用平均约 7.93 次迭代接近固定 12 次的峰值成功率。[[Papers/2606.06245|Zhang et al. (2026)]] 的 MPCoT 初始化多条潜在动作假设，分别循环细化并依据奖励软聚合，处理单轨迹早期承诺的问题。

[[Papers/2602.05999|Ghugare et al. (2026)]] 从计算受限策略的理论视角说明，增加内部计算可解决更长视野任务，并用 Iterative Reasoning Unit 在在线/离线 RL 中验证。[[Papers/2606.18208|Lu et al. (2026)]] 的 LoopWM 首次系统地把 looped Transformer 用作 world model，通过共享块迭代更新环境潜状态。控制场景的额外约束是实时性：准确率提升若超过控制周期，就不是可用的 test-time scaling。

### 9.3 图、知识图谱与符号求解

[[Papers/2606.22462|Sun et al. (2026)]] 的 AdaR 通过显式步信息和表示—目标关系，在不增加参数时调节图消息传递深度。[[Papers/2607.06527|Bandyopadhyay et al. (2026)]] 的 RSF-GLLM 用 GRU recurrent soft-flow 做可微图推理，再由独立 LLM 生成答案，避免语言生成扰乱图路径。[[Papers/2608.20083|Touayouch et al. (2026)]] 的 SABET-QA 在可微工作记忆中联合更新实体和时间槽，面向复杂 temporal KGQA。

[[Papers/2607.02491|Bertram et al. (2026)]] 的 G-RRM 不替代符号求解器，而是用等变递归模型预测搜索提示；当搜索空间足够大且求解器能覆盖错误提示时才显著加速。[[Papers/2608.14856|Nowrouzi et al. (2026)]] 的 BRAID 把安全博弈中的 best-response dynamics 摊销成权重共享 GNN 的一次均衡映射，并保留对参数扰动的敏感性。

### 9.4 语音、翻译、推荐与时序数据

[[Papers/2606.04678|Kaloga et al. (2026)]] 的 LARM 使用 sparse CTC checkpoint、时钟嵌入、FiLM depth conditioning 和延迟反馈，使 LibriSpeech 的识别质量能随测试循环数增加。[[Papers/2607.18618|Chen et al. (2026)]] 的 LatentMT 在 32 个翻译方向上以 2.6B 模型接近更大系统，但也发现深度收益在早期循环后快速饱和。[[Papers/2608.11352|Kızıltepe et al. (2026)]] 用 RK-2/RK-4 替换手语翻译 decoder 的单步残差更新，在不增加 decoder 参数时提高翻译质量。

推荐系统中的两个 RecRec 关注不同状态设计。[[Papers/2607.10541|Shaik et al. (2026)]] 用 evidence-anchored correction gate 递归精炼持久用户偏好；[[Papers/2607.12945|Deng et al. (2026)]] 则分离 reasoning state 与 prediction state，并以多个 latent interests 支持测试时扩深。

时间序列方面，[[Papers/2605.16048|Farsang et al. (2026)]] 把 input reshaping 与 looped SSM 结合用于分类；[[Papers/2604.27981|Zamanvaziri et al. (2026)]] 的 ITS-Mina 用共享 MLP、external attention 和 Harris Hawks 搜索的 dropout 做多变量预测；[[Papers/2608.21207|Huang et al. (2026)]] 的 CAIR 先用双向 GRU 插补，再以三遍 Transformer refinement 应对真实缺失机制，其收益随缺失难度增加。

### 9.5 科学计算、通信与表格模型

[[Papers/2604.11279|Wang et al. (2026)]] 将高光谱 unmixing 的丰度估计重写为 DEQ，并通过隐式微分保持深展开的内存效率。[[Papers/2606.14498|Lou et al. (2026)]] 的 HamEvo 学习 Kohn–Sham SCF 单步更新并求固定点，用轨迹监督和 density-matrix calibration 支持尺寸与泛函迁移。[[Papers/2605.20389|Kramer et al. (2026)]] 用 nonlocal implicit operator 处理 fMRI 编码与解码，展示平衡模型对长程空间依赖的适用性。

通信领域中，[[Papers/2605.12578|Artemasov et al. (2025)]] 用 recurrent Transformer 联合处理近场和远场 THz wideband channel estimation。[[Papers/2606.00114|Zhang et al. (2026)]] 的 Recursive ViT 同时动态调整深度和宽度，在 AWGN/Rayleigh 信道下优化图像语义通信的质量—资源权衡。

[[Papers/2605.06510|Balef et al. (2026)]] 通过逐层机制分析发现多个 tabular foundation model 存在深度冗余，据此用单层循环模型达到接近六层模型的性能。这里的 loop 不主要服务复杂链式推理，而是把已有模型中重复的推断阶段显式复用。

### 9.6 代码、工具调用与低成本上下文学习

[[Papers/2606.18023|Yang et al. (2026)]] 在代码生成、多语言代码、SQL、数据科学、agentic software engineering 和工具使用上检验 PLT，显示不同任务并不共享同一个最优循环深度。[[Papers/2608.18171|Popescu et al. (2026)]] 在组合工具调用中比较原生和改造 looped LM，发现增加循环通常改善多步工具组合，而自适应退出能以较低平均步骤保持收益。

[[Papers/2608.09888|Engdahl et al. (2026)]] 的 BDH-CQ 把 in-context learning 与小型 recurrent latent reasoner 结合，在 ARC-AGI-1 上探索低参数、低单任务成本的适配。这一类工作把 loop 从通用预训练架构转成任务现场的计算模块。

### 9.7 新前沿：循环成为跨模态的“内部优化器”

新增工作显示，loop 的可迁移部分往往不是 Transformer 形状，而是“保持任务状态并反复修正”的接口。在生成模型中，[[Papers/2610.04198|ALoDLM]] 在 diffusion language model 的每个去噪步内加入 token-wise latent loop（Fang et al., 2026），[[Papers/2610.05538|LiFT]] 用连续深度坐标监督 diffusion Transformer 的每轮流匹配更新（Derakhshani et al., 2026），[[Papers/2610.17877|LoopREG]] 则把已有 representation-supervised block 在推理时重复访问（Wang et al., 2026）。它们说明“扩深”既可以发生在序列解码之外，也可以嵌入另一条时间轴。

在感知与科学任务中，[[Papers/2610.01926|LAST]] 只迭代音频分类 token、复用缓存的 spectrogram keys/values（Al-Tahan et al., 2026）；[[Papers/2610.06949|AdaLoop for Audio Language Models]] 用问题条件停止器选择音频特征精炼深度（Lee & Qi, 2026）；[[Papers/2610.13106|Eco-RNA]] 以采样深度和 fixed-point displacement 训练 RNA foundation model（Chen et al., 2026）；[[Papers/2610.23353|RTSM]] 把 TRM 式共享更新迁移到多变量时序分类（Tenzing et al., 2026）。这些应用的共同点是任务本身存在可解释的 refinement target；仅把分类器机械地多跑几遍，通常不足以复制收益。

## 10. 当前 Insights 与 Commonsense

以下均为 **Wiki 的跨论文归纳**，不是某一篇论文的单独主张。

### 架构层面

- **Loop 的本质是复用计算规则，不是获得免费深度。** 参数存储会下降，但 FLOPs、激活、串行 latency 和调度开销仍然存在。
- **Prelude、core、coda 是一个整体。** 初始状态、每步输入注入、step encoding 和 readout 都会改变循环动力学；不能只比较 recurrent block。
- **Flat、hierarchical、implicit 和 parallel 没有绝对优劣。** Flat 是最可靠的基线；hierarchical 适合计划—执行分离；implicit 适合固定点语义和内存约束；parallel 以更复杂的训练与表示换 latency。
- **参数共享与知识容量存在真实张力。** 算法操作可以复用，事实存储往往需要 memory、FFN 容量或专家宽度。

### 训练与动力学

- **测试时扩深需要在训练时被预演。** 多深度采样、随机停止、深度条件、中间监督或收敛目标至少要有一种；单深度训练后盲目增加循环通常不可靠。
- **稳定、收敛和正确是三个不同条件。** 模型可以稳定地收敛到错误答案，也可以通过复制初始化制造假收敛。
- **更多循环的边际收益通常递减。** 饱和、drift、周期轨迹和 overthinking 是常态，因此必须报告整条 depth–performance 曲线。
- **随机种子和初始化是研究变量。** 它们可能选择不同动力学相，平均分数无法代替逐种子深度轨迹。

### 自适应计算

- **Halting gate 不一定理解难度。** 它可能只利用位置、置信度或训练分布捷径；应与简单置信度、轨迹变化和 oracle depth 比较。
- **省平均 FLOPs 不等于降低真实延迟。** 不同样本不同深度会破坏 batch，服务评估应包含吞吐、尾延迟和调度效率。
- **工作记忆和计算时间不可互换。** 固定大小 latent state 即使运行更久，也未必能完成需要增长工作空间的任务；这是显式 CoT 仍有优势的原因之一。

### 解释与评估

- **“可从隐藏状态读出”不等于“模型正在用该信息推理”。** 探针需结合因果干预、跨步一致性和行为变化。
- **参数效率、推理效率和训练效率必须分别声称。** 只有 parameter/FLOPs/token/cache 等预算匹配，才能得出系统级效率结论。
- **结构化任务最能证明深度外推，开放域任务最能暴露知识容量问题。** 两类基准缺一不可。
- **循环最适合具有自然 refinement operator 的任务。** 算法、图传播、几何优化、控制、SCF 和逆问题通常比无结构的一次性分类更符合 loop 的归纳偏置。
- **安全与可监控性也是深度函数。** [[Papers/2610.02741|Monitorability study]] 没有发现 looped LM 总体必然更不可监控，但不同深度会改变线索可见性（Wang et al., 2026）；[[Papers/2610.10625|SafeBridge]] 与 [[Papers/2610.15218|Running Fewer Loops Removes Refusal Behaviour]] 都表明安全行为会随循环数漂移（Wang et al., 2026; Azizi et al., 2026）。因此安全评估不能只检查默认深度。
- **“最终能算对”不代表中间状态会保留和复用信息。** [[Papers/2610.19768|Learning to Compute Is Not Learning to Retain or Reuse]] 将三种能力分开，并显示随机位置监督显著改善超训练深度的保持率（Zhou et al., 2026）；这为中间监督提供了比“更易优化”更具体的解释。

## 11. 开放问题

- 能否从训练前或训练早期指标预测一个循环算子的安全最大深度？
- 能否统一谱稳定性、有限时间动力学相、trajectory readout 与任务进度？
- memory、MoE 宽度、循环深度和显式 CoT token 之间的 compute-optimal 配比是什么？
- 怎样构造不会被输出置信度或位置捷径破解的自适应深度基准？
- 怎样公平匹配 latent loop 与显式 CoT 的训练数据、生成长度、KV cache、墙钟时间和验证成本？
- 不同模态是否共享输入注入、归一化和停止规则，还是需要模态专用的循环算子？
- 2026 年大量预印本能否在独立实现、更大训练规模和真实服务负载下复现？

相关动态页面：[[Reviews/Method Lineage|方法谱系]] · [[Reviews/Controversies|争议结论]] · [[Reviews/Open Questions|开放问题]]。

## 12. 经典、权威与优先阅读清单

> [!note] 选择口径
> 这不是实时 citation 排名。前三篇为库内明确标记的 `foundation`，接着三篇为 `must_read`；其余是理解算法学习、层级推理、稀疏规模化与机制风险的关键节点。

### Foundations

- [[Papers/1603.08983|Adaptive Computation Time for Recurrent Neural Networks]] — Graves (2016)：学习可变内部计算步数的起点。
- [[Papers/1807.03819|Universal Transformers]] — Dehghani et al. (2019)：共享深度、自注意力和逐位置停止的经典统一。
- [[Papers/1909.01377|Deep Equilibrium Models]] — Bai et al. (2019)：固定点网络与隐式微分的奠基工作。

### Must Read

- [[Papers/2502.05171|Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach]] — Geiping et al. (2025)：Huginn 与大规模 recurrent-depth 预训练。
- [[Papers/2510.25741|Scaling Latent Reasoning via Looped Language Models]] — Zhu et al. (2025)：Ouro 与循环深度 scaling axis。
- [[Papers/2604.12946|Parcae: Scaling Laws For Stable Looped Language Models]] — Prairie et al. (2026)：动力系统稳定性与 scaling law。

### 关键补充

- [[Papers/1511.08228|Neural GPUs Learn Algorithms]] — Kaiser et al. (2016)：算法学习与长度泛化的早期代表。
- [[Papers/2301.13196|Looped Transformers as Programmable Computers]] — Giannou et al. (2023)：循环 Transformer 可编程性的构造性理论。
- [[Papers/2502.17416|Reasoning with Latent Thoughts: On the Power of Looped Transformers]] — Saunshi et al. (2025)：连接深度、参数效率与 reasoning inductive bias。
- [[Papers/2506.21734|Hierarchical Reasoning Model]] — Wang et al. (2025)：快慢层级循环推理。
- [[Papers/2510.04871|Less is More: Recursive Reasoning with Tiny Networks]] — Jolicoeur-Martineau (2025)：极小递归推理器及对 HRM 复杂性的挑战。
- [[Papers/2606.04438|LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling]] — Chen et al. (2026)：循环与专家容量的 compute-matched 规模化。
- [[Papers/2507.02199|Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer]] — Lu et al. (2025)：对 latent CoT 解释的关键反思。
- [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]] — Singh et al. (2026)：识别“假收敛”的重要诊断工作。

## 13. 建议学习顺序

先读 [[Papers/1603.08983|ACT]]、[[Papers/1807.03819|Universal Transformer]] 和 [[Papers/1909.01377|DEQ]]，分别建立“可变步数”“共享深度”“固定点”三种基本语义；再读 [[Papers/2502.05171|Huginn]]、[[Papers/2510.25741|Ouro]] 与 [[Papers/2604.12946|Parcae]]，理解现代 latent test-time compute、规模化和稳定性。随后根据兴趣选择：算法泛化读 [[Papers/1511.08228|Neural GPU]]、[[Papers/2301.13196|Programmable Computers]] 与 [[Papers/2603.21676|Thinking Deeper, Not Longer]]；层级推理读 [[Papers/2506.21734|HRM]]、[[Papers/2510.04871|TRM]] 和 [[Papers/2605.21488|Equilibrium Reasoners]]；大模型系统读 [[Papers/2606.04438|LoopMoE]]、[[Papers/2607.16051|Loopies]]、[[Papers/2605.07721|MELT]] 与 [[Papers/2608.09444|Continuous Depth Batching]]；机制研究读 [[Papers/2507.02199|Latent CoT?]]、[[Papers/2604.11791|Mechanistic Analysis]]、[[Papers/2608.18222|Think Shallow, Solve Deep]] 与 [[Papers/2607.11116|Lazy Identity Collapse]]。

阅读任一论文时建议固定追问五件事：**循环状态是什么；每步是否重新看到输入；训练覆盖哪些深度；比较匹配了哪种预算；作者如何证明更多循环带来的是任务进展而不是重复或漂移。**

<!-- LLMWIKI:CORPUS-COVERAGE:START -->
## 附录：正文未逐篇展开的文献导航

本附录只承担完整覆盖与跳转，不替代上文的综合论证。论文按主要研究问题归组；横跨多个方向的工作只在主要方向出现一次。

### 具身智能与其他任务

- [[Papers/2608.06727|bioMoR: Biology-Guided Mixture-of-Recursions for Effective Genomic Learning]]（Howlader et al. (2026)）；[[Papers/2609.13640|FlowTSFM: Turning Encoder Depth into Quantile Transport]]（Abdessalem et al. (2026)）；[[Papers/2609.21108|REFINEPPO: Learning Continuous Control Policies by Iterative Action Refinement]]（Weerasekara et al. (2026)）；[[Papers/2609.36108|LoopICL: Looping a single transformer block to solve tabular tasks]]（Balef et al. (2026)）。
- [[Papers/2609.37432|Looped Actor: Depth-Recurrent Reasoning Models for Reinforcement Learning]]（Rusch et al. (2026)）；[[Papers/2609.37905|Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction]]（Chopra et al. (2026)）；[[Papers/2610.00368|DeepJEPA: Scaling World Models from Within]]（Jin et al. (2026)）。

### 光流、立体与三维

- [[Papers/2204.08442|Deep Equilibrium Optical Flow Estimation]]（Bai et al. (2022)）；[[Papers/2609.20623|PhGS: Post-Hoc Pruning and Refinement of Single-View Feed-Forward 3D Gaussian Reconstructions]]（Yagawa et al. (2026)）。

### 图、结构数据与科学建模

- [[Papers/2410.15059|Deep Equilibrium Algorithmic Reasoning]]（Georgiev et al. (2024)）；[[Papers/2609.02982|Equation Recast for Canonical Operator Learning Across Parametric PDEs]]（Cheng et al. (2026)）；[[Papers/2609.03358|Time Without Timesteps: Simulating Coupled Dynamical Systems via Self-Consistency]]（Zerihun et al. (2026)）；[[Papers/2609.13920|Finite-Time Node Separation in Recurrent Graph Neural Networks with Persistent Gaussian Perturbations]]（Chehreghani (2026)）。
- [[Papers/2609.29755|On Growth and Form, and Function: Reusable Regulatory Handles Control Phenotypic Variation]]（Hartl et al. (2026)）；[[Papers/2609.30277|Fixed Points Without Fixed Diffusion: Implicit Neural Sheaves for Convergent Test-Time Computation]]（Bourgerie et al. (2026)）；[[Papers/2609.34585|Compute Time Scaling with Recursive Models for Combinatorial Optimization]]（Zhang et al. (2026)）；[[Papers/2610.07559|TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity]]（Li et al. (2026)）。
- [[Papers/2610.14998|Recurrent In-Context Learning for Tabular Foundation Models]]（Vaidhya et al. (2026)）；[[Papers/2610.15106|RELAGRAM: Recursive Latent Graph Model for the Capacitated Vehicle Routing Problem]]（Bickov et al. (2026)）。

### 语言、语音与多模态

- [[Papers/universal-speech-transformer|Universal Speech Transformer]]（Zhao et al. (2020)）；[[Papers/2012.04124|Parameter Efficient Multimodal Transformers for Video Representation Learning]]（Lee et al. (2021)）；[[Papers/2603.29057|LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition]]（Pu et al. (2026)）；[[Papers/2606.09357|Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition]]（Rolland et al. (2026)）。
- [[Papers/2609.03181|Jina-OCR-v1: Efficient Document Parsing with Speculative Decoding and Dense Verifiable Rewards]]（García et al. (2026)）；[[Papers/2609.06746|Reason Through the Latent! Making Latent Visual Reasoning Necessary]]（Park et al. (2026)）；[[Papers/2609.19818|CoRELoop: Parameter-Efficient Controlled Recurrent Refinement for Audio Deepfake Detection]]（Feng et al. (2026)）；[[Papers/2609.27032|LexLattice: Multilingual Extractive Summarization via Neural Cellular Automata on Document Hierarchies]]（Rittikar et al. (2026)）。
- [[Papers/2609.29768|Depth through recurrence: Looped transformers for flow-matching TTS]]（Ai et al. (2026)）；[[Papers/2609.37818|Thinking in Depth, Speaking Directly: Recurrent Latent Reasoning for Paralinguistically Grounded Spoken Dialogue]]（Cai et al. (2026)）；[[Papers/2609.38426|LoopVL: Recurrent Visual Intelligence]]（Qian et al. (2026)）；[[Papers/2610.14594|SpikCTU: A Compact Spiking Network with Adaptive Recurrent Computation for Speech Command Recognition]]（Jin et al. (2026)）。
- [[Papers/2610.21323|AdaLoop: Thinking with the Vision Encoder]]（Han et al. (2026)）。

### 视觉识别、恢复与生成

- [[Papers/2111.05297|Sliced Recursive Transformer]]（Shen et al. (2022)）；[[Papers/2111.14576|Recurrent Vision Transformer for Solving Visual Reasoning Problems]]（Messina et al. (2022)）；[[Papers/2602.02156|LoopViT: Scaling Visual ARC with Looped Transformers]]（Shu et al. (2026)）；[[Papers/2605.01220|Visual Implicit Autoregressive Modeling]]（Jiang et al. (2026)）。
- [[Papers/2605.03999|RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction]]（He (2026)）；[[Papers/2607.00774|Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers]]（Lee et al. (2026)）；[[Papers/2609.11516|LoopVAE: Recurrent Depth Across Scales for Visual Tokenization]]（Lu (2026)）；[[Papers/2609.13688|SONAR: A Structure-Consistent Neural Operator for Null-Space-Aware Sparse View CT Reconstruction]]（Ni et al. (2026)）。
- [[Papers/2609.33306|LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking]]（Peng et al. (2026)）；[[Papers/2609.40305|Looped Diffusion Transformer]]（Chng et al. (2026)）；[[Papers/2610.05109|LoopMoEVR: Loop-Based Degradation-Aware Mixture-of-Experts for Unified UHD Video Restoration]]（Xin et al. (2026)）；[[Papers/2610.09876|Think Before You Paint: Recursive Latent Reasoning for Diffusion Models]]（Skierś et al. (2026)）。
- [[Papers/2610.23302|Look, Reason, Draw a Region: Recursive Refinement for Spatial Context Prediction]]（Tahir et al. (2026)）；[[Papers/edge-recvit-efficient-vision-transformer-via-semantic-refined-dynamic-recursion|Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion]]（Li et al. (2026)）。

### 深度控制与停止

- [[Papers/2609.03216|ProgResViT: Progressive Resolution and Width for Adaptive Vision Transformers]]（Hojjat et al. (2026)）；[[Papers/2609.15160|T-LoopFormer: Token-Level Elastic-Depth Looped Transformers for Latent Reasoning With Dynamic Routing]]（Yu et al. (2026)）；[[Papers/2609.34488|FlexLoop: Depth-Elastic Looped Policies for Adaptive Test-Time Computation in Deep RL]]（Wang et al. (2026)）；[[Papers/2609.35748|Improving Test-Time Scaling with Adaptive Looped Transformers]]（You et al. (2026)）。
- [[Papers/2609.36653|Scheduling Recursive Reasoning in Looped Transformers]]（Wang et al. (2026)）；[[Papers/2610.10996|Invariant-Measure Reasoners: Stable Representations for Latent Reasoning]]（Inui et al. (2026)）；[[Papers/2610.14252|Adaptive-Depth Is a Finishing Stage]]（Piterbarg et al. (2026)）；[[Papers/2610.18174|Looped Reasoning Finishes Earlier Than You Think]]（Park et al. (2026)）。
- [[Papers/2610.20951|LEV: Thinking Fast and Deep with Looped Decision Models]]（Song et al. (2026)）。

### 混合循环架构

- [[Papers/1810.06682|Trellis Networks for Sequence Modeling]]（Bai et al. (2019)）；[[Papers/2310.07096|Sparse Universal Transformer]]（Tan et al. (2023)）；[[Papers/2609.11801|Thinking with Looped Flows]]（Suleymanzade et al. (2026)）；[[Papers/2609.13899|URCHIN: A Horizontal Spiking Language Model for Data-Constrained Pretraining]]（Chiang (2026)）。
- [[Papers/2609.35751|How to Loop MoE: Flatten the Experts, Untie the Attention]]（Wang et al. (2026)）。

### 残差、输入注入与初始化

- [[Papers/2609.33540|Reasoning on the Simplex: Geometric Fixed-Point Models]]（Daulbaev et al. (2026)）；[[Papers/2609.37379|Looped Transformers as Optimizers]]（Huang et al. (2026)）；[[Papers/2610.11570|Scaling to Tens of Thousands of Test-Time Iterations with Loop-Native Attention Residuals]]（Li et al. (2026)）。

### 共享方式与逐步特化

- [[Papers/2104.06022|Lessons on Parameter Sharing across Layers in Transformers]]（Takase et al. (2023)）；[[Papers/2610.00541|Random Recursive Models]]（Mohamud et al. (2026)）；[[Papers/2610.12448|One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts]]（Bulat et al. (2026)）；[[Papers/polymorphic-universal-transformer|Polymorphic Universal Transformer]]（Chen et al. (2026)）。

### 循环状态与记忆

- [[Papers/2609.03379|RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory]]（Wang et al. (2026)）；[[Papers/2609.17251|Persistent Recurrent Memory Between Transformer Layers - Improves Language Model Generalization]]（Hering (2026)）；[[Papers/2609.19521|LSTM-UT and Recurrent-Depth Transformers on Cellular Automata]]（Kavuncu (2026)）；[[Papers/2610.11472|From Chain-of-Thought to Loops: Non-Autoregressive Latent Reasoning via Looped Transformers]]（García et al. (2026)）。
- [[Papers/2610.22796|Causal Latent Workspaces for Looped Transformers]]（Zaznov (2026)）。

### 循环拓扑

- [[Papers/2609.03807|Free Pause Tokens]]（Langford et al. (2026)）；[[Papers/2609.36636|What Makes Recurrence Effective in Looped Language Models?]]（Zhuang et al. (2026)）。

### 参数、数据与计算效率

- [[Papers/2609.09691|Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling]]（Fan et al. (2026)）；[[Papers/2609.33270|Structured Sparse Memory for Recurrent Reasoning]]（Zhao et al. (2026)）。

### 表达能力与推理容量

- [[Papers/2402.01107|Simulation of Graph Algorithms with Looped Transformers]]（Luca et al. (2024)）；[[Papers/2410.08292|Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?]]（Gatmiry et al. (2024)）；[[Papers/2410.21698|On the Role of Depth and Looping for In-Context Learning with Task Diversity]]（Gatmiry et al. (2024)）；[[Papers/2410.11268|Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent]]（Chen et al. (2025)）。
- [[Papers/2609.15932|Recurrent Graph Neural Networks with Set-Based Aggregation]]（Bonet (2026)）；[[Papers/2609.25778|Statistical Gains from Looped Estimation under Parameter Budgets]]（Tian et al. (2026)）；[[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]（Liu (2026)）；[[Papers/2610.19552|Test-Time Forecasting: Recurrent Depth Enables In-Context Dynamics Prediction]]（Lai et al. (2026)）。

### 长度、难度与组合泛化

- [[Papers/2110.07732|The Neural Data Router: Adaptive Control Flow in Transformers Improves Systematic Generalization]]（Csordás et al. (2022)）；[[Papers/2603.02193|Symbol-Equivariant Recurrent Reasoning Models]]（Freinschlag et al. (2026)）；[[Papers/2610.14456|Learning to Extrapolate in Depth with Looped Transformers]]（Yang et al. (2026)）。

### 算法执行与迭代处理器

- [[Papers/1910.10593|Neural Execution of Graph Algorithms]]（Veličković et al. (2020)）；[[Papers/2610.08518|2D Spatial Reasoning with Adaptive Neural Cellular Automata]]（Spitznagel et al. (2026)）。

### 跨深度参数共享

- [[Papers/1807.05353|Recurrent Stacking of Layers for Compact Neural Machine Translation Models]]（Dabre et al. (2019)）；[[Papers/2101.00234|Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers]]（Reid et al. (2021)）。

### 隐式层与平衡模型

- [[Papers/implicitly-defined-neural-networks-for-sequence-labeling|Implicitly-Defined Neural Networks for Sequence Labeling]]（Kazi et al. (2017)）；[[Papers/2009.06211|Implicit Graph Neural Networks]]（Gu et al. (2020)）；[[Papers/1908.06315|Implicit Deep Learning]]（Ghaoui et al. (2021)）；[[Papers/2609.39456|Mutual Equilibrium: Multimodal Representation Learning through Reciprocal Feedback]]（Park et al. (2026)）。

### 把深度折叠进时间

- [[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]（Huang et al. (2026)）。

### Compute-optimal scaling

- [[Papers/2609.19107|How Model Growth, Recursion, and Boundary Operators Influence Scaling Exponents]]（Chen et al. (2026)）；[[Papers/2609.40316|Scaling Laws for Looped Mixture of Experts]]（Chen et al. (2026)）。

### 测试时扩展

- [[Papers/2607.10128|Energy-guided Recursive Model]]（Zhao et al. (2026)）；[[Papers/2609.24196|LoopCD: Loop-wise Contrastive Decoding for Improving Reasoning in Looped Language Models]]（Yu et al. (2026)）；[[Papers/2610.02185|Decoding Looped Transformers Better for (Almost) Free]]（Liu et al. (2026)）；[[Papers/2610.07730|SanSi: A Looped Typed Decision Model for System 1.5 Thinking]]（Gan et al. (2026)）。
- [[Papers/2610.16427|Resample the Answer: Where to Spend Test-Time Compute in Recursive Reasoning]]（Illouz (2026)）；[[Papers/2610.18547|Input-Conditioned Search for Efficient Test-Time Scaling of Recursive Reasoners]]（Shi et al. (2026)）。

### 批处理、调度与并行

- [[Papers/2510.14961|Efficient Parallel Samplers for Recurrent-Depth Models]]（Geiping et al. (2026)）；[[Papers/2609.17184|LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers]]（Cho et al. (2026)）；[[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]（Ha et al. (2026)）；[[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]（Li et al. (2026)）。

### KV cache 与内存

- [[Papers/2609.27373|Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models]]（Wan et al. (2026)）；[[Papers/2609.29812|FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates]]（Yang et al. (2026)）。

### 量化与边缘部署

- [[Papers/2605.16343|LoopQ: Quantization for Recursive Transformers]]（Fang et al. (2026)）；[[Papers/2607.16237|Quantizing Recursive Reasoning Models]]（Ingolfsson et al. (2026)）；[[Papers/2608.13141|MergeOver: Post-Training Token Merging for Recursive Vision Transformers]]（Kim et al. (2026)）；[[Papers/2609.24042|Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints]]（Yang et al. (2026)）。
- [[Papers/2609.30820|Quantizing Looped Transformers: Feedback Exposure and Calibration Blindness]]（Li (2026)）；[[Papers/2609.39277|A Tilted Bowl Is Not a Slippery Slope: Compressing Looped Models]]（Kolawole et al. (2026)）；[[Papers/2610.05265|Loopy: Low-Bit Quantization Framework for Looped Language Models]]（Li et al. (2026)）；[[Papers/2610.16368|LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers]]（Zhao et al. (2026)）。

### 后训练与强化学习

- [[Papers/2607.22083|Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model]]（Lab et al. (2026)）；[[Papers/2609.34218|Loop Dropout: Regularizing Shared Updates in Looped Language Models]]（Zhu et al. (2026)）；[[Papers/2610.10623|Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models]]（Wang et al. (2026)）；[[Papers/2610.13660|Pretraining and Test-Time Training Budgets Matter for ARC: A Controlled Study of VARC and TRM]]（Deliege et al. (2026)）。

### 预训练模型循环化

- [[Papers/2609.31360|Programs-of-Layers in LLMs through the Lens of Cortical Areas]]（Westerhoff et al. (2026)）；[[Papers/2610.08830|MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models]]（Zheng et al. (2026)）；[[Papers/2610.22075|Retrofitting Recurrent Vision-Language Models from Pretrained Backbones]]（Iyengar et al. (2026)）。

### 监督、信用分配与优化

- [[Papers/1803.06396|Reviving and Improving Recurrent Back-Propagation]]（Liao et al. (2018)）；[[Papers/2103.12803|JFB: Jacobian-Free Backpropagation for Implicit Networks]]（Fung et al. (2021)）；[[Papers/2106.14342|Stabilizing Equilibrium Models by Jacobian Regularization]]（Bai et al. (2021)）；[[Papers/2207.00787|Object Representations as Fixed Points: Training Iterative Refinement Algorithms with Implicit Differentiation]]（Chang et al. (2022)）。
- [[Papers/2402.04029|Positive concave deep equilibrium models]]（Gabor et al. (2024)）；[[Papers/2510.10089|What Makes Looped Transformers Perform Better Than Non-Recursive Ones]]（Gong et al. (2025)）；[[Papers/2607.20594|When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers]]（Zhang et al. (2026)）；[[Papers/2609.01449|Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning]]（Drozdova et al. (2026)）。
- [[Papers/2609.05988|DART: Distributional Adversarial Recurrent Training for Algorithm Learning]]（Bao et al. (2026)）；[[Papers/2609.16485|Certified Inference and Training for Deep Equilibrium Networks: A Continuation Framework with Polynomial Complexity Guarantees]]（Borisevich (2026)）；[[Papers/2609.39967|What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling]]（Shakhvalieva et al. (2026)）；[[Papers/2610.00673|Closing the Loop: Practical Training Recipes for Looped Language Models]]（Marchenko et al. (2026)）。
- [[Papers/2610.18649|Tiny Recursive Message Passing]]（Salvatori et al. (2026)）。

### 失败模式与负结果

- [[Papers/2508.16745|Beyond Memorization: Extending Reasoning Depth with Recurrence, Memory and Test-Time Compute Scaling]]（Rodkin et al. (2026)）；[[Papers/2606.24898|Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models]]（Sharma et al. (2026)）；[[Papers/2609.04963|Fractal basins trap latent reasoning]]（Lai et al. (2026)）；[[Papers/2609.16665|Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers]]（Guo et al. (2026)）。
- [[Papers/2610.14982|Fitting Every Hint Is Not Enough: Premature Floods in Recurrent Algorithmic Reasoners]]（Najafgholizadeh et al. (2026)）。

### 机制解释

- [[Papers/2601.10679|Are Your Reasoning Models Reasoning or Guessing? A Mechanistic Analysis of Hierarchical Reasoning Models]]（Ren et al. (2026)）；[[Papers/2609.01924|Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?]]（Wang et al. (2026)）；[[Papers/2609.15498|Same path, different: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG]]（Olszowiec et al. (2026)）；[[Papers/2609.19934|Beyond Depth Truncation: Controlled Evaluation of Depth Utilization in Recursive Language Models]]（Dau et al. (2026)）。
- [[Papers/2609.21383|Prediction Dynamics in Depth-Recurrent Language Models]]（Luo et al. (2026)）；[[Papers/2609.21870|Neural Cellular Automata Learn General Features in their Hidden Channels]]（Guichard et al. (2026)）；[[Papers/2609.22197|Dissecting Hierarchical Reasoning Models: A Mechanistic Study]]（Rodrigues et al. (2026)）；[[Papers/2609.26487|When Recursive Models Finish Computing]]（Krishna et al. (2026)）。
- [[Papers/2609.28809|Stream Recursion Model (SRM)]]（Sorensen et al. (2026)）；[[Papers/2609.33144|Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers]]（Liang et al. (2026)）；[[Papers/2609.39892|Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does]]（Wu et al. (2026)）；[[Papers/2610.18127|Monitoring latent reasoning in looped language models]]（Olszowiec et al. (2026)）。

### 循环为何有效

- [[Papers/2610.19220|Riding the Fixed-Point Curve: Image Classification in the Continuous Thought Machine]]（Hannagan (2026)）。

<!-- LLMWIKI:CORPUS-COVERAGE:END -->

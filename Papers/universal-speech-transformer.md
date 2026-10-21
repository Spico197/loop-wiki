---
type: paper
paper_id: universal-speech-transformer
title: Universal Speech Transformer
aliases:
- Universal Speech Transformer
authors:
- Yingzhu Zhao
- Chongjia Ni
- Cheung-Chi Leung
- Shafiq Joty
- Eng Siong Chng
- Bin Ma
institutions:
- Nanyang Technological University, Singapore
- Machine Intelligence Technology, Alibaba Group
year: 2020
published_date: '2020-10-25'
venue: Interspeech
category: applications
foundation: false
must_read: false
catalog_fit: strict
mechanism_tags:
- whole-stack
- full
- adaptive-halting
focus_tags: &id001
- applications/language-speech-multimodal
domain_tags:
- language-speech-multimodal
model_tags: []
survey_sections: *id001
loop_topology: whole-stack
sharing: full
depth_control: adaptive-halting
claims: []
comparison: []
status: verified
source_commit: b7ed896a6e211d7c23eaf5427db2ed44af36e79b
---

# Universal Speech Transformer

> [!summary] 一句话结论
> 本文首次将 Universal Transformer 引入语音识别，通过去除深度嵌入、仅在编码器前端加一次位置嵌入并改用全隐状态更新，实现逐时间步动态的编码器/解码器深度，在 LibriSpeech、Switchboard 与 AISHELL-1 上以更低计算量超过基线。

## 作者与单位

| 作者 | 论文署名单位 | 映射状态 |
|---|---|---|
| Yingzhu Zhao | Nanyang Technological University, Singapore；Machine Intelligence Technology, Alibaba Group | explicit |
| Chongjia Ni | Machine Intelligence Technology, Alibaba Group | explicit |
| Cheung-Chi Leung | Machine Intelligence Technology, Alibaba Group | explicit |
| Shafiq Joty | Nanyang Technological University, Singapore | explicit |
| Eng Siong Chng | Nanyang Technological University, Singapore | explicit |
| Bin Ma | Machine Intelligence Technology, Alibaba Group | explicit |

**论文署名单位：** Nanyang Technological University, Singapore；Machine Intelligence Technology, Alibaba Group

## 研究问题

语音 Transformer 的编码器与解码器层数固定，缺少 RNN/LSTM 那样的循环归纳偏置：不同语音时间步在音素清晰度与噪声水平上差异很大，却都经过同样固定层数；同时最优层数需逐数据集试错调参。作者希望用动态深度同时解决这两个问题。

证据：§1. Introduction, [[Sources/PDF/universal-speech-transformer.pdf#page=1\|p.1]] — “Despite the advantages mentioned above, the fixed numbers of encoder and decoder layers in the transformer model limit its computation capability.”

## 前人工作及其不足

| 前人工作 | 研究方式 | 本文指出的不足 | 判断来源 | 证据 |
|---|---|---|---|---|
| Speech Transformer [8] | 用自注意力替代 CNN/RNN 的编码器-解码器语音识别模型，可并行计算并捕捉长程上下文。 | 编码器与解码器深度固定，丢失循环归纳偏置，且深度需调参（原文提到 [8] 测试了 5 种深度组合）。 | 本文作者评价 | §1. Introduction, [[Sources/PDF/universal-speech-transformer.pdf#page=1\|p.1]] — “Speech transformer model was tested for performance in [8] with 5 different depth combinations of encoder and decoder.” |
| Very deep self-attention networks [13] | 堆叠最多 48 层编码器/解码器并配合随机残差层以扩大计算能力。 | 仍需调节深度相关超参数，例如测试了 9 种从 4 层到 48 层的深度组合。 | 本文作者评价 | §1. Introduction, [[Sources/PDF/universal-speech-transformer.pdf#page=1\|p.1]] — “[13] tested 9 different depth combinations with depth ranging from 4 layers to 48 layers.” |
| LayerDrop / 按需减深 [14] | 训练极深 Transformer（最多 40 层），训练时随机丢层以在推理时做层剪枝。 | 原文仅将其列为处理深度问题的另一路线，未展开批评；其与动态逐时间步深度的差异由本文整体动机间接体现。 | 本文作者评价 | §1. Introduction, [[Sources/PDF/universal-speech-transformer.pdf#page=1\|p.1]] — “Different from [13], [14] trains very deep transformer models (up to 40 layers) and then randomly drop layers at training time in order to do efficient layer pruning at inference time.” |
| [[Papers/1807.03819\|Universal Transformer [15]]] | Transformer 式架构加逐位置动态停机机制，在 LAMBADA 语言建模上取得当时最优。 | 直接用于 ASR 时存在两个问题：每层重复叠加深度与位置嵌入会稀释隐表示的声学信息；层间只做部分隐状态更新，在极深模型上效率低。 | 本文作者评价 | §1. Introduction, [[Sources/PDF/universal-speech-transformer.pdf#page=2\|p.2]] — “However, universal transformer model has two problems when applied on ASR.” |
| [[Papers/1603.08983\|Adaptive Computation Time [16]]] | 为循环网络逐时间步计算所需计算量（此处即层数）。 | 原文未明确说明其不足，仅作为本文停机机制的来源被引用。 | 本文作者评价 | §2.1. Universal speech transformer, [[Sources/PDF/universal-speech-transformer.pdf#page=2\|p.2]] — “The adaptive computation time technique [16] is applied to each input time step to calculate the required computation re- sources, in this case the numbers of encoder and decoder layers, before emitting the ﬁnal outputs.” |

## 本文方法

- 以 Speech Transformer 为骨架，用 ACT 为每个输入时间步计算停机概率：p_i^j = k·σ(W h_i^j + b)，W、b、k 在所有层共享，L 为预设最大深度。（§2.1. Universal speech transformer, [[Sources/PDF/universal-speech-transformer.pdf#page=2\|p.2]] — “In particular, for the hidden state Hj = (hj 1, ..., hj t) ∈Rt×d in jth layer, a probability vector at ith time step is calculated by a sigmoid function: pj i = kσ(Whj i + b) (1) where W ∈Rd×1, b ∈R1, k is a scaling factor, W, b and k are shared across all layers, i ∈[1, t], j ∈[1, L], L is the maximum depth deﬁned beforehand.”）
- 累积停机概率 halt_i^j 达到 1-ε（ε=0.01）或达到最大深度 L 时确定该时间步层数 N_i，整层深度取所有时间步的最大值 N。（§2.1. Universal speech transformer, [[Sources/PDF/universal-speech-transformer.pdf#page=2\|p.2]] — “where ϵ is a small constant (0.01 in this paper).”）
- 提前停机的时间步把最后隐状态复制前传至后续层，直到所有时间步输出或达到最大深度。（§2.1. Universal speech transformer, [[Sources/PDF/universal-speech-transformer.pdf#page=2\|p.2]] — “Ni < N, the last hidden states are carried forward until all the time steps emit the outputs or when the encoder or decoder reaches the maximum depth.”）
- 修改一：去掉逐层深度嵌入，仅在重复块之前加一次位置嵌入（式 8、9），理由是语音帧窗仅 25ms、时域信息少，反复叠加会稀释声学信息，且本文平均深度约 21 远高于 UT 在 LAMBADA 的约 8。（§2.2. Modifications on universal transformer model, [[Sources/PDF/universal-speech-transformer.pdf#page=3\|p.3]] — “Only the positional embedding is added once before the repeated building blocks as Eq.”）
- 修改二：放弃式 10 的按概率部分更新，直接用多头注意力与前馈网络变换后的状态作为下一层隐表示，实现全更新，避免部分更新带来的更多更新次数与梯度消失。（§2.2. Modifications on universal transformer model, [[Sources/PDF/universal-speech-transformer.pdf#page=3\|p.3]] — “To avoid this problem, and given that our model is already very deep, we use the transformed state \$\tilde { H } ^ { j + 1 }\$ directly as the next layer hidden representation without the probability factor to perform an efficient full update.”）
- 实现细节：编码器最大深度 24、解码器 16，缩放因子 k=0.25，并设最小深度（编码器 10、解码器 6），达到最小深度后才启用动态深度。（§3.2. Experimental setup, [[Sources/PDF/universal-speech-transformer.pdf#page=3\|p.3]] — “For universal speech transformer related hyperparameters, the maximum depth L in encoder is 24, and the maximum depth L in decoder is 16, the scaling factor k is set as 0.25.”）

## 相较前人的优势

- **实验支持：** 相比固定深度基线，WER/CER 相对改善 3.88%–13.7%。（§Abstract, [[Sources/PDF/universal-speech-transformer.pdf#page=1\|p.1]] — “Experiments on LibriSpeech, Switchboard and AISHELL-1 datasets show that our model outperforms a baseline by 3.88%-13.7%, and sur- passes other model with less computation cost.”）
- **实验支持：** 在三个数据集上均优于使用 36 层编码器-12 层解码器的极深 Transformer [13]，且计算成本显著更低（平均编码器深度约 21 层）。（§3.3. Results, [[Sources/PDF/universal-speech-transformer.pdf#page=4\|p.4]] — “Our model surpasses the baseline by 3.88%-13.7%, and outperforms [13] on all three datasets.”）
- **作者主张：** 动态深度免去逐数据集调节深度相关超参数的负担。（§Abstract, [[Sources/PDF/universal-speech-transformer.pdf#page=1\|p.1]] — “It generalizes the speech transformer with dynamic numbers of encoder/decoder layers, which can relieve the burden of tuning depth related hyperparameters.”）
- **作者主张：** 引入循环归纳偏置，使不同复杂度/噪声水平的时间步获得不同计算量。（§1. Introduction, [[Sources/PDF/universal-speech-transformer.pdf#page=2\|p.2]] — “The recurrent nature of universal transformer best suits the needs of recognizing phonemes with different complexity and noise level, at the same time dynamically learning the en- coder and decoder depth, which relieves the burden of tuning depth related hyperparameters.”）

## 关键实验与结果

- **LibriSpeech 100h（Test_clean / Test_other），对比基线、原始 Universal Transformer 及两个消融版本。：** 基线 12.0/29.7；原始 UT 24.2/43.7；本文模型 11.3/28.3；去掉“移除深度嵌入”为 19.5/37.8；去掉“全隐状态更新”为 15.0/32.1。（§3.3. Results, [[Sources/PDF/universal-speech-transformer.pdf#page=4\|p.4]] — “The universal speech transformer model using the efficient full hidden state update and removing the depth embedding for each layer achieves the best performance.”）
- **Switchboard（SWBD / CallHome / All），对比基线及 [13] 的 36/48/60 编码器层模型与其集成。：** 本文 8.3/17.3/12.8，基线 8.8/18.0/13.4，[13] 集成 9.9/17.7。（§3.3. Results, [[Sources/PDF/universal-speech-transformer.pdf#page=4\|p.4]] — “Our model surpasses the baseline by 3.88%-13.7%, and outperforms [13] on all three datasets.”）
- **AISHELL-1（Dev / Test，CER），对比基线与 36Enc-12Dec [13]。：** 本文 5.8/6.3，基线与 [13] 均为 6.4/7.3。（§3.3. Results, [[Sources/PDF/universal-speech-transformer.pdf#page=4\|p.4]] — “of utterances Depth Baseline 8.8 18.0 13.4 36Enc-12Dec [13] 10.4 18.6 - 48Enc-12Dec [13] 10.7 19.4 - 60Enc-12Dec [13] 10.6 19.0 - Ensemble of above 3 [13] 9.9 17.7 - The proposed model 8.3 17.3 12.8 LibriSpeech Test clean 2620 21.118 Test other 2939 21.268 Model AISHELL-1 (CER) Dev Test Switchboard All 4458 21.738 AISHELL-1 Test 5741 21.428 Baseline 6.4 7.3 36Enc-12Dec [13] 6.4 7.3 The proposed model 5.8 6.3 Model LibriSpeech 100h (WER) Test clean Test other Baseline 12.0 29.7 36Enc-12Dec [13] 12.8 30.4 The proposed model 11.3 28.3 related hyperparameters, the maximum depth L in encoder is 24,”）
- **统计三个数据集测试集上所有语音时间步的平均编码器深度。：** LibriSpeech Test_clean 21.118、Test_other 21.268、Switchboard 21.738、AISHELL-1 21.428，均约 21 层，低于 [13] 的 36 层。（§3.3. Results, [[Sources/PDF/universal-speech-transformer.pdf#page=4\|p.4]] — “The average numbers of encoder layers are all around 21 in three datasets.”）
- **定性对比：从 Switchboard 随机抽取两条语音，比较基线与本文模型的识别结果。：** 基线在句尾附近的错误词被本文模型纠正，这些时间步使用了相对更多的层数。（§3.3. Results, [[Sources/PDF/universal-speech-transformer.pdf#page=4\|p.4]] — “It can be seen that for both cases, wrong words near the end of the utterances predicted by the baseline are corrected by our model with relatively higher number of layers in those time steps.”）

## 局限性

### 作者明确说明

- 动态深度在实验中往往偏小，因此需人为设定编码器 10、解码器 6 的最小深度，只在达到最小深度后才做动态深度计算。（§3.2. Experimental setup, [[Sources/PDF/universal-speech-transformer.pdf#page=4\|p.4]] — “During experiments, the dynamic depth for encoder and decoder obtained tends to be small, so we set a minimum depth for encoder and decoder, i.e.”）
- 最大深度 L 仍需事先设定（编码器 24、解码器 16），并非完全免调参。（§2.1. Universal speech transformer, [[Sources/PDF/universal-speech-transformer.pdf#page=2\|p.2]] — “, h _ { t } ^ { j } ) \in \mathbb { R } ^ { t \times \dot { d } }\$ in \$j ^ { t h }\$ layer, a probability vector at \$i ^ { t h }\$ time step is calculated by a sigmoid function: \$\$ p _ {i} ^ {j} = k \sigma (W h _ {i} ^ {j} + b)\tag{1} \$\$ where \$W \in \mathbb { R } ^ { d \times 1 } , b \in \mathbb { R } ^ { 1 }\$ , k is a scaling factor, W, b and k are shared across all layers, \$i \in [ 1 , t ] , j \in [ 1 , L ]\$ , L is the maximum depth defined beforehand.”）
- 去除深度嵌入的合理性建立在语音帧窗仅 25ms、信息量少于词嵌入的假设之上，属于假设性论证而非严格证明。（§2.2. Modifications on universal transformer model, [[Sources/PDF/universal-speech-transformer.pdf#page=3\|p.3]] — “This is based on the assumption that adding the positional and depth embeddings iteratively for each layer will dilute the acoustic information carried by hidden representation, given that each speech frame under analysis only has a window size of 25ms and does not contain much time- domain information.”）
- 未来工作仅提出探索不同语言之间的计算资源差异，说明跨语言分析尚未完成。（§4. Conclusions, [[Sources/PDF/universal-speech-transformer.pdf#page=4\|p.4]] — “In the future, we are interested in exploring computation resource differences between different languages.”）

### Wiki 保守推断

- Wiki 推断：实验仅覆盖 LibriSpeech 100h、Switchboard 300h、AISHELL-1 150h 三个中小规模语料，未验证大规模数据或工业级系统下的表现。
- Wiki 推断：对比对象限于 ESPnet 基线、原始 Universal Transformer 与 [13] 的极深 Transformer，未与其他动态深度或参数共享方法（如 LayerDrop 类方法）做直接实验比较。
- Wiki 推断：平均深度约 21 层且需设最小深度，说明“动态”幅度有限，逐时间步深度分布与计算节省的定量分析未在原文给出。
- Wiki 推断：结论基于单一工具链（ESPnet）与固定超参配置（4 头、256 维注意力、2048 维前馈），对其他配置的稳健性未知。

## 相关概念与主题

[[Topics/whole-stack\|whole-stack]] · [[Topics/full\|full]] · [[Topics/adaptive-halting\|adaptive-halting]] · [[Topics/language-speech-multimodal\|language-speech-multimodal]] · [[Topics/applications\|applications]] · [[Concepts/Universal Transformer\|Universal Transformer]] · [[Concepts/Speech Transformer\|Speech Transformer]] · [[Concepts/Adaptive Computation Time\|Adaptive Computation Time]] · [[Concepts/dynamic depth\|dynamic depth]] · [[Concepts/recurrent inductive bias\|recurrent inductive bias]] · [[Concepts/positional embedding\|positional embedding]]

## 相关论文

<!-- LLMWIKI:RELATIONS:START -->
| 论文 | 关系 | 说明 | 本端证据 | 对端证据 | 置信度 |
|---|---|---|---|---|---:|
| [[Papers/2609.15160\|T-LoopFormer: Token-Level Elastic-Depth Looped Transformers for Latent Reasoning With Dynamic Routing]] | `extends（反向）` | T-LoopFormer明确以Universal Transformer为参数共享循环路线的代表，并指出其固定循环次数、缺乏token级弹性深度，从而提出token-choice路由与recursion-wise KV cache；这是对UT路线的明确沿用与改进，方向为source extends target。 | §1. Introduction, [[Sources/PDF/universal-speech-transformer.pdf#page=2\|p.2]] — “However, universal transformer model has two problems when applied on ASR.” | §2 Related Work, [[Sources/PDF/2609.15160.pdf#page=3\|p.3]] — “However, these methods treat all tokens identically, forcing each of them to undergo the same fixed number of recursion steps regardless of their own hidden states, which may le...” | 0.86 |
| [[Papers/2610.18649\|Tiny Recursive Message Passing]] | `uses_same_mechanism（反向）` | 两篇论文都把自适应停机/自适应计算时间（ACT）作为逐位置或逐顶点的动态深度机制：2610.18649 为每个顶点产生停机 logit 并用光滑最小值池化为图级停机决策；Universal Speech Transformer 用 ACT 为每个输入时间步计算停机概率并据此确定编码器/解码器层数。二者共享“基于累积停机概率决定计算深度”的具体机制，而非仅泛泛的循环结构。 | §2.1. Universal speech transformer, [[Sources/PDF/universal-speech-transformer.pdf#page=2\|p.2]] — “The adaptive computation time technique [16] is applied to each input time step to calculate the required computation re- sources, in this case the numbers of encoder and decode...” | §Adaptive computation time, [[Sources/PDF/2610.18649.pdf#page=5\|p.5]] — “As in all the problems considered in this work, a task is correct if and only if all of the individual cells are correctly classified, we pool with a smooth minimum q = −log P v...” | 0.86 |
<!-- LLMWIKI:RELATIONS:END -->

## 可以继续思考

- 本文的停机机制如何由 p_i^j、halt_i^j 与阈值 ε 决定每个时间步的层数 N_i，整层深度 N 又为何取最大值？
- 为什么作者认为逐层重复叠加位置与深度嵌入会稀释声学信息？这一论证依赖哪些关于语音帧与词嵌入的假设？
- 从表 3 的两个消融结果看，去除深度嵌入与改用全隐状态更新各自贡献了多少性能，能否据此判断哪个修改更关键？

## 原始资料

- [[Sources/PDF/universal-speech-transformer.pdf\|本地 PDF]]
- [paper](https://www.isca-archive.org/interspeech_2020/zhao20i_interspeech.html)

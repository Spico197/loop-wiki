---
type: research-questions
topic: shifted-parallel
---

# shifted-parallel · 研究问题

- 如何在不增加推理延迟和内存开销的前提下，利用循环Transformer的深度计算优势？ — [[Papers/2510.24824|Parallel Loop Transformer for Efficient Test-Time Computation Scaling]]
- 跨循环并行和KV缓存共享能否在保持精度的同时实现接近标准Transformer的效率？ — [[Papers/2510.24824|Parallel Loop Transformer for Efficient Test-Time Computation Scaling]]
- 如何在不产生显式推理 token 的情况下，通过潜在推理提升 VLA 策略的长时程性能？ — [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 深度 K 和宽度 M 如何互补地影响 VLA 推理的测试时计算扩展？ — [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 如何利用奖励信号引导潜在路径评分器，使其与下游执行质量对齐？ — [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- PLT的最佳循环数是多少？为什么？ — [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 每个循环在内部贡献了什么？CLP偏移如何影响循环的有用性？ — [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 显式链式思维与潜在循环推理是互补还是冗余？ — [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 如何加宽自回归Transformer解码步骤间的垂直反馈通道，使非言语化状态能重新进入栈底？ — [[Papers/2608.08888|Full-bandwidth transformer]]
- 如何在保持并行教师强制的条件下训练这种潜在反馈循环？ — [[Papers/2608.08888|Full-bandwidth transformer]]
- 潜在反馈解码能否提升预训练数据效率和推理性能？ — [[Papers/2608.08888|Full-bandwidth transformer]]
- 能否在不增加推理上下文、KV 缓存与解码步的前提下，为下一词预测提供独立于状态流的额外计算？ — [[Papers/2609.03807|Free Pause Tokens]]
- 状态–预测分离的训练开销能否从约 1.9 倍预训练 FLOPs 降到接近标准训练？ — [[Papers/2609.03807|Free Pause Tokens]]
- 下一词交叉熵的改进能否转化为下游聚合能力的提升？ — [[Papers/2609.03807|Free Pause Tokens]]
- 在循环 Transformer 中，额外计算应投入更多时间步还是更大物理深度？ — [[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 跨 token 反馈是否是潜在思考步带来增益的关键？ — [[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 训练时采样思考步数能否让单一模型在推理时灵活使用不同思考步数？ — [[Papers/2609.21605|Trading Depth for Time in Recurrent Transformers]]
- 如何在不训练、不引入辅助草稿模型的前提下，降低循环语言模型每 token T 次串行递归块调用带来的解码延迟？ — [[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]
- 能否把自推测解码的草稿与验证阶段融合为单一连续流水线，使不同位置、不同递归深度的状态在同一次批量递归块调用中推进？ — [[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]
- 跨递归 KV 共享能否消除 WFD 在长上下文下的 KV 流量瓶颈，并在保持精度的同时进一步提升加速比？ — [[Papers/2609.23033|WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models]]
- 循环 Transformer 中 Q/K/V 表示随循环深度成熟的速度是否一致？ — [[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 浅层草稿读取全深度前缀 value 能否在不增加草稿计算的情况下提升草稿-目标一致率？ — [[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 深度异步前缀读取与携带式并行精炼结合能否转化为端到端解码吞吐加速？ — [[Papers/2609.34538|Shallow Queries, Mature Values: Depth-Asynchronous Self-Speculation for Looped Transformers]]
- 如何利用循环语言模型的早期循环状态一次预测多个未来 token，从而突破流水线自推测解码的前瞻深度限制？ — [[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 如何用中间循环反馈在候选进入全深度验证前暂停错误推测分支，减少无效计算？ — [[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 在保持目标模型输出分布无损的前提下，LoopAhead 相对自回归与 LoopSpec 能获得多大解码加速？ — [[Papers/2610.21594|LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models]]
- 如何为深度循环 Transformer 构建自适应探索-沉思模块，以增强推理轨迹的探索性和适应性？ — [[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- MoDr 的多分支动态路由机制能否在几乎不增加参数和计算开销的情况下提升测试时推理性能？ — [[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 无辅助损失的负载均衡策略能否有效缓解路由崩溃并提升模型泛化？ — [[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]

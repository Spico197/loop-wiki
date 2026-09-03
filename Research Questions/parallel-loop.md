---
type: research-questions
topic: parallel-loop
---

# parallel-loop · 研究问题

- 如何在不增加推理延迟和内存开销的前提下，利用循环Transformer的深度计算优势？ — [[Papers/2510.24824|Parallel Loop Transformer for Efficient Test-Time Computation Scaling]]
- 跨循环并行和KV缓存共享能否在保持精度的同时实现接近标准Transformer的效率？ — [[Papers/2510.24824|Parallel Loop Transformer for Efficient Test-Time Computation Scaling]]
- 如何在不产生显式推理 token 的情况下，通过潜在推理提升 VLA 策略的长时程性能？ — [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 深度 K 和宽度 M 如何互补地影响 VLA 推理的测试时计算扩展？ — [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- 如何利用奖励信号引导潜在路径评分器，使其与下游执行质量对齐？ — [[Papers/2606.06245|MPCoT: Reward-Guided Multi-Path Latent Reasoning for Test-Time Scalable Vision-Language-Action]]
- PLT的最佳循环数是多少？为什么？ — [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 每个循环在内部贡献了什么？CLP偏移如何影响循环的有用性？ — [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 显式链式思维与潜在循环推理是互补还是冗余？ — [[Papers/2606.18023|LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling]]
- 如何为深度循环 Transformer 构建自适应探索-沉思模块，以增强推理轨迹的探索性和适应性？ — [[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- MoDr 的多分支动态路由机制能否在几乎不增加参数和计算开销的情况下提升测试时推理性能？ — [[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]
- 无辅助损失的负载均衡策略能否有效缓解路由崩溃并提升模型泛化？ — [[Papers/openreview-modr|MoDr: Mixture-of-Depth-Recurrent Transformers for Test-Time Reasoning]]

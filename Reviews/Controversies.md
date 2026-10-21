# 争议结论

`contradicts` 关系只有在命题和实验条件可比时才会自动接受。

- **pending** · [[Papers/2211.09961|Path Independent Equilibrium Models Can Better Exploit Test-Time Computation]] ↔ [[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]：来源论文主张路径无关（收敛到与初始化无关的同一不动点）是利用额外测试时计算提升困难样本准确率的关键；目标论文则把多平衡点/依赖初始化的多吸引子视为资源，并证明唯一平衡点约束会阻碍表示集合值映射。两者在“唯一不动点是否必要/有益”上立场相反，但目标论文未明确引用来源论文，故置信度低于0.82。
- **pending** · [[Papers/2402.04029|Positive concave deep equilibrium models]] ↔ [[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]]：pcDEQ 的核心主张是必须保证不动点存在且唯一、标准迭代几何收敛，才能获得稳定可用的隐式模型；2609.35274 则明确论证多个平衡点是资源而非缺陷，并证明唯一平衡点（全局压缩）会阻碍表示集合值等变映射。两者在“隐式/循环模型应追求唯一不动点还是多吸引子”这一核心设计立场上直接对立，且双方均给出明确理论证据。
- **pending** · [[Papers/2605.21488|Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning]] ↔ [[Papers/2607.11116|The Equilibrium Is the Initialization: Lazy Identity Collapse in Physics-Structured Deep Equilibrium Reasoning]]：EqR 主张迭代推理模型通过塑造任务条件吸引子景观，使测试时深度/广度扩展可靠地提升推理准确率；而 2607.11116 通过受控实验证明一个带学习初始化的 DEQ 发生“惰性恒等坍缩”，其不动点求解退化为复制初始状态，绕过求解器对精度无影响，即隐式迭代计算可能静默无效。两者对“迭代/均衡推理是否真正进行计算并可从测试时扩展中获益”给出相反结论。
- **pending** · [[Papers/2609.35274|Multi-Attractor GNNs: Set-Valued Expressivity Beyond Unique Equilibria]] ↔ [[Papers/2006.08591|Monotone operator equilibrium networks]]：monDEQ 主张隐深度网络应保证唯一平衡点并用单调算子分裂稳定求解；多吸引子 GNN 论文则明确把多平衡点视为资源，并证明全局压缩（唯一平衡点的充分条件）在加权三角形族上无法几乎必然收敛到有效解，直接与 monDEQ 所依赖的唯一性/收缩路线对立。

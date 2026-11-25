# 构造性证明的思考：原方向、先例、目标与停止规则

## 1. 问题不是只能接受“非构造性分离”

不存在本 work 已知的定理，禁止 VP≠VNP 由显式构造证明直接解决。需要区分四个层级：

- 显式目标族，例如 permanent；
- 对每个规模给出某个证书，可能次数和描述很大；
- 证书本身可在其输入长度的多项式时间构造／求值；
- 对所有规模和预算统一成立的数学证明。

最后一个量词是核心。一个可验证的小规模证书，或存在性地知道某个 kernel 非零，都不是全族的下界证明。反过来，逻辑分离也不要求证书高效生成或 normalized expectation 至少 inverse-polynomial。

## 2. 我们此前的总体方针

从 complete arithmetic model 出发，先严格证明小电路可转成某个函数—表示—算子实现；再找其所有小规模实例共同满足的恒等式、rank bound 或兼容性条件；最后在 permanent 上显式违反，并推进预算到排除每个多项式规模。

优先研究 actual shared multiplicity image，避免只数 source fibers、occurrence、单块维数。用 determinant、quadratic powers、row products、block products 和含相消实例做反例审查。若发现结构放宽已接受 permanent，则承认机制饱和，保留完整反例而不是改称成功分离。

## 3. 原始 oscillator 候选的当前状态

“平衡交换关系 + 精确 Hermite 参数展开 + 复用”已产生：全支撑 Gaussian 的 exact kernel dictionary、真实共享前沿拼接、local rank-two ideal、有限重数方向证书以及 locality/degree 资源对应。

尚未产生：对所有多项式规模线路有效且 permanent 违反的渐近重数空间恒等式。普遍 CCR、自由 source dimension、给每条边独立参数的 tensor network，都不能替代这个目标。

## 4. 最接近的既有文献范式

| 范式 | 可以借用 | 不能自动得到 |
|---|---|---|
| Geometric complexity / multiplicity obstruction | GL modules、coordinate-ring equations、explicit target evaluation | per/det 之区别不等于所有 VP；已知 no-occurrence 有特定范围 |
| Raz elusive maps | 对全模型的 polynomial image noncontainment | Generic map 的存在不能给显式 hard target |
| Narayanan sumsets | Monomial pullbacks、roots-of-unity nonvanishing、精确参数计数 | 当前 weighted-per 在 Gamma 粗参数下 full elusiveness 为假 |
| Hankel / recognizable tree functions | 所有 compatible lift 上的 minimum state dimension | 一个预选 lift 的巨大 rank 不证明最小 rank 大 |
| IPS / elimination | 让输出恒等式成为 local ideal-membership certificate | Nullstellensatz 的存在不保证短证书、低次数或可行搜索 |
| Formal Newton / Hensel | regular implicit polynomial outputs 的精确 circuit reconstruction | 小隐式方程本身不是 hardness；要证明所有小表示不存在 |

相关 sources 的冻结版本、定理位置和当前核对深度见 `04_LITERATURE/`。任何“障碍”须先核对具体模型、证书族、degree、coefficient domain 和复杂度假设。

## 5. 当前最具体的构造对象

归一化 critical-jet map
\[
\Gamma_{N,M,d}(a)=H_d[A_a(X,Y_a(X))]
\]
有显式齐次递归、参数次数界及全模型覆盖。可以尝试构造
\[
F_{n,M}\in\ker\Gamma_{n^2,M,n}^*,\qquad F_{n,M}(\operatorname{per}_n)\ne0.
\]
该接口让证书研究的对象明确；它没有提供证书本身。以方程进行分离时，目标还须在像的闭包外。对 exact image 的其他不变量下界未必要求闭包分离。

第二轮 centered Psi 也应持续保留：它的参数规模更小、次数同样是 O(d)。Gamma 的价值在微分／隐式兼容结构，不应因命名较新就忽略原来的同预算参数化。

## 6. 可能真正需要的新机制

优先寻找保留跨层共享状态的实际联合约束，例如：同一个有限辅助空间上的多阶输运兼容、在 gauge 与预算控制下的非平凡 module relation、或对整套 critical-jet recursion 的消去 invariant。

这些是研究候选，不是我们已经证明存在的 controller 定理。任何候选先须对全部 normalized actions 有效，再验证目标非零；若只对三角电路子族有效，还要证明覆盖或转换成本。一次性提升 copy degree、提高 derivative order 或将幂次量重复张量化，不是已证 amplification。

## 7. 对大目标的贡献标尺

| 交付 | 对 VP/VNP 意味着什么 |
|---|---|
| 字典、等价、精确重述 | 明确研究对象，没有直接新下界 |
| 有限模型证书／分类 | 检验范式与实现，不能外推 |
| 一般模型固定预算的显式 target violation | 真正电路下界，但可能只是多项式 |
| uniform all-budget structural inequality | 有潜力承担关键桥梁；仍需 target scaling |
| 每个多项式预算均被无限多规模排除 | 足以给所需分离 |
| 找到小 regular cubic action 完整产生 permanent | 由反向定理给 permanent∈VP，反而推出 VP=VNP |

持续接受易算反例，是避免证明策略集中在错误轨道上的必要研究机制。多 agent 用来检查不同依赖和寻找反例，不用多数意见代替证明。

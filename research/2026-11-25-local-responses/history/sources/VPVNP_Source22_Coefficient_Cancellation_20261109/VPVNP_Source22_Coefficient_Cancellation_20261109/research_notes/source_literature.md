# 式（22）续轮：文献接口、显式 Gaussian 来源反例与固定切分障碍的适用范围

日期：2026-11-09。作者角色：独立文献与接口核验分支。本文没有证明图目标的式（22）或 VP≠VNP。

## 0. 所针对的量词

目标为 p=T_{H,n}、k=|E|=Θ(log n)、每组空间维数 N=n²。β(p) 是全部满足

U_empty=C, U_E=Cp, U_T⊂Σ_{e∈T}H_e⊗U_{T−e}

的来源族的总维数最小值。已知完整来源递推等价于真实 typed set-multilinear ABP，不可用指定的坏后向配对排除已经通过的前向来源。本分支交付：

1. 一个完全显式、非负整数系数、具有实际低预算来源的 Gaussian/Wick 多项式，其每个切分秩都可精确计算，而且在本轮参数下所有平衡切分秩都为 n^{Ω(k)}。
2. typed ABP 到 ordered ABP 之和的准确阶乘接口；阶乘损失在本目标门槛下可支付，但现有 CKSS 联合概率引理的参数窗口不能覆盖。
3. 对 2026 MFCS self-reducibility 文献的原文核验：定理只约束共同固定切分；robust theorem 的有限维表述缺少足够大次数条件，其证明中的离散小球步骤需修复。给出可核查的小反例与正确的渐近修复。

## 1. 完全显式的 Wick 来源族

令 k=2m 为正偶数，每组变量 X_i=(X_{i,1},...,X_{i,N})。令 g~N(0,I_N) 为同一个实标准 Gaussian 向量（这里仅是有限整数系数多项式的解析表示），定义

W_S(X)=E_g ∏_{i∈S}〈X_i,g〉,

其中 W_empty=1。偶数 |S| 时，它等于

W_S=Σ_{M∈PM(S)}∏_{ij∈M}〈X_i,X_j〉.

### 1.1 Wick 递推的自含推导

取 i∈S，Gaussian 分部积分 E[g_a f(g)]=E[∂_a f(g)] 给出

W_S=Σ_a X_{i,a} E[g_a ∏_{j∈S−i}〈X_j,g〉]
=Σ_{j∈S−i}Σ_a X_{i,a}X_{j,a} W_{S−{i,j}}.

积分收敛，因为被积函数是多项式乘 Gaussian 密度。此递推及 W_empty=1 直接归纳得到匹配展开，不需要把 Wick 定理当作黑箱。每个系数是非负整数；若完整标签出现次数为 c_a，则系数为

∏_a(c_a−1)!!，当全部 c_a 为偶数；否则为 0。

### 1.2 同一个实际前向来源系统

定义

- |S| 偶数：U_S=C W_S；
- |S| 奇数：U_S=span{X_{i,a}W_{S−i}: i∈S,a∈[N]}。

空类型与完整类型正确。对奇数 S，每个列出的生成元属于 H_i⊗U_{S−i}，所以局部包含成立。对偶数 T，任选 i∈T；上面的递推将 W_T 写成 Σ_a X_{i,a}u_a，其中

u_a=Σ_{j∈T−i}X_{j,a}W_{T−{i,j}} ∈ U_{T−i}。

故连更强的 U_T⊂H_i⊗U_{T−i} 都成立。所有包含因此同时来自明确递推，不是把任意多项式打包成同源因子。

由于 dim U_even=1、dim U_odd≤N|S|，

β(W_E)≤2^{k−1}+Nk2^{k−2}。

这里用 Σ_{odd S}|S|=k2^{k−2}（k≥2）。任意复常数模型当然允许这一程序；事实上其所有构造常数可取非负整数。

### 1.3 所有切分的精确秩

令 A⊂[k]，j=min(|A|,k−|A|)，不妨 |A|=j≤k−j。系数矩阵是

M_A(W)_{a,b}=E[g_{a_1}...g_{a_j}g_{b_1}...g_{b_{k−j}}]。

它通过对称张量商因子分解：行索引对应次数 j 齐次单项式，故

rank M_A(W)≤dim Sym^j(C^N)=binom(N+j−1,j)。

反向不等式用正定性。若 f 是非零的复次数 j 齐次多项式，令

h(x)=overline{f}(x)(Σ_a x_a²)^{(k−2j)/2}。

其中 overline f 仅共轭系数，h 的次数恰为 k−j。则矩配对为

E[f(g)h(g)]=E[|f(g)|² ||g||^{k−2j}]>0。

正性成立因为非零实域多项式的零集 Lebesgue 测度为零，Gaussian 密度在 R^N 处处正，且权重在 g≠0 处正。因此矩配对在次数 j 的左空间上无核。

结论：

rank Flat_A(W_E)=binom(N+j−1,j) 对每个 A 精确成立。

在 N=n²、k=Θ(log n) 时，β(W_E)≤n^{O(1)}。而任何平衡 A 都有 j≥k/3，且

binom(N+j−1,j)≥N^j/j!≥(N/j)^j。

所以

log_n rank Flat_A(W_E)≥2j−j log_n j≥(2/3−o(1))k。

其关键含义是：一个同源、实际可计算、没有负系数抵消的来源系统，就能让每个平衡切分都呈现 n^{Ω(k)} 秩。单独或联合收集这些输出切分秩，不能给式（22）所需的来源下界。其他分支给出的泛型 Boolean DAG 例子进一步将所有这些切分秩同时提升到物理空间最大值；本显式 Wick 例子保留无泛型选择的优点。

### 1.4a 任意单一读取顺序的精确最小预算

固定顺序的 ABP 每个中间层宽度至少为对应前缀展开秩；逐层选矩阵行空间基又可同时达到这些秩（标准 Nisan/张量列车实现）。由于 W_E 在变量组置换下完全对称，所有顺序给同一秩序列。令 k=2m，则最小 ordered 总状态数精确为

β_ord(W_E)=2+2Σ_{j=1}^{m−1}binom(N+j−1,j)+binom(N+m−1,m)
=2binom(N+m−1,m−1)+binom(N+m−1,m)。

这不是仅展示一个坏顺序：每个可能顺序都付出同一预算。在 N=n²,k=Θ(log n) 时，β_ord≥n^k/(k/2)!，而真实 unordered 来源预算仍≤2^{k−1}+Nk2^{k−2}=poly(n)。因此从实际来源到单一顺序的规范化确实可能产生超多项式损失。

### 1.4 与图目标的准确区别

Wick 目标的系数约束是“每个全局颜色出现偶数次”，并求和全部合法配对；图目标是“预先指定的每个顶点内，其半边标签全部一致”。前者允许通过改变配对共享中间状态，后者固定了关联结构。因此本例不是 T_{H,n} 的低预算计算，也不反驳式（22）。它排除了“高阶 Gaussian moment / 高阶 Schmidt 秩 / 所有切分同时大秩”本身等于高生成成本的推断。

可把 W 看成单个共同 Gaussian 源的高阶响应。其高阶响应由二阶协方差的 Wick 递推闭合：高阶系数数目大，却不需要等量独立状态。这个图像是上述精确恒等式，不是将 Gaussian 模拟算法直接迁移给 permanent 或图张量。

### 1.5 精确检查

独立程序 `check_wick_sources.py` 枚举 k=4,6、N=2 的系数，在有理数域上检查：

- 全部来源的实际线性独立基；
- 每个非空类型的前向包含；
- 各层来源维数与总预算；
- 每个切分大小的实际秩与 binom(N+j−1,j) 完全一致。

结果保存在 `wick_sources_result.json`。程序是公式检查，不代替任意 k,N 的证明。

## 2. typed ABP 到不同顺序之和：损失到底在哪里

给定总状态数 R 的 typed ABP。对每个排列 σ∈S_k，只保留链

empty⊂{σ1}⊂{σ1,σ2}⊂...⊂E

上的状态与转移，得到 ordered ABP P_σ。每条原路径恰对应一个读取排列，因此

p=Σ_{σ∈S_k}P_σ。

每个 P_σ 的总状态数≤R，最大宽度≤R。因此

ordered-sum-size(p)≤k! β(p)。

反向，将所有 ordered ABP 作不交并并共享源汇即可得到 typed ABP，总状态数不增。故模型间的这个精确接口成立。

但在 k=Θ(log n) 时，

log_n(k!)=Θ(log k)。

所以如果能对目标证明 ordered-sum-size(T_H,n)≥n^{c(log k)²}，除去 k! 以后仍得到 n^{c(log k)²−O(log k)}，足以达到本轮目标量级。不能笼统说“阶乘开销必然耗尽目标优势”。

真正卡住的是已知 ordered-sum 下界的联合参数窗口。

### 2.1 CKSS 原文核对

Prerona Chatterjee, Deepanshu Kush, Shubhangi Saraf, Amir Shpilka,
*Lower Bounds for Set-Multilinear Branching Programs*, CCC 2024, LIPIcs 300, Article 20；SIAM J. Comput. 55(5), 939–976 (2026)。作者稿 https://arxiv.org/html/2312.15874v3 。

重要位置：Definition 1.1/1.3；Lemma 1.7；Theorem 1.9；Lemma 3.1；Section 2.5、Section 5。

Lemma 3.1 对其特定 polynomial F_{N,d}、max-width s、support-size t 得到二择一：

(1) t>exp(d/96)；或
(2) t s^q≥N^{sqrt(dq)/20}，对 12 ln(2t sqrt d)≤q≤d/4。

因此：

- 若从任意 typed program 枚举 k! 顺序，log t≈k log k，而 d=Θ(k)，允许 q 的区间已经空了（或直接落入不产生宽度下界的第一分支）。
- 即使 t≤N^C，取 q=Θ(log t)=Θ(log N)，若 d=Θ(log N)，所得 log_N s 只有常数量级，不能排除所有固定幂。
- 不能把该引理换成 T_{H,n} 使用；它首先针对其构造的 hard polynomial，并依赖其 rank profile。

Theorem 1.9 还给出 poly(N,d) 大小 unordered smABP 与任何单一顺序 n^{Ω(d)} 宽度的分离，因此“把所有来源廉价整理成一个共同顺序”在一般模型中已经被正式文献否定。当前 Wick 例子在本轮对数参数下提供了一个更容易逐公式核查的同类校准，但没有声称它替代该文全部结论。

### 2.2 BDS 的低次数门槛

C. S. Bhargav, Prateek Dwivedi, Nitin Saxena,
*Lower bounds for the sum of small-size algebraic branching programs*, Theoretical Computer Science 1041 (2025), 115214。
作者公开稿：https://bhargavcs.github.io/files/sum-abp-lb.pdf 。

Theorem 1.3 使用 d=O(log N/log log N)，Theorem 1.4 的一般式为 exp(kd log d)=poly(N)。它与 factorial ordered decomposition 的量级相符。它证明对特定低次数模型的超多项式下界足以升级到一般 ABP 下界，不给当前目标的数值下界。

## 3. MFCS 2026 self-reducibility 文章：固定切分接口与一个需修复的量词

Deepanshu Kush,
*On the Tension Between Full-Rankness and Self-Reducibility for Set-Multilinear Polynomials*, MFCS 2026, LIPIcs 386, Article 69, pp.69:1–69:17, published 2026-08-21。

原文：https://drops.dagstuhl.de/storage/00lipics/lipics-vol386-mfcs2026/LIPIcs.MFCS.2026.69/LIPIcs.MFCS.2026.69.pdf
DOI：https://doi.org/10.4230/LIPIcs.MFCS.2026.69

### 3.1 必须先读定义而非摘要

Definition 2 的 S-decomposition 是

g=Σ_{i=1}^w L_i(X^S)R_i(X^{S^c})，

其中所有 i 使用同一个 S。Proposition 11 明确证明最小 w 等于 Flat_S(g) 的矩阵秩。

因此 Theorem 14 对 every balanced S 的大 width 结论，只是在输出有相应 full-rank property 时排除共同固定切分自归约。它没有排除每一项拥有不同 S_i 的前沿，也没有证明 arbitrary-order typed ABP 下界。

其 Lemma 13 写成我们的记号，若每组维数 N、u为平衡±1词，则

w≥relrank_u(g) N^{|Σ_{i∈S}u_i|}。

这是把每个 L_iR_i 在 u 切分下的 rank 不平衡上界相乘，再对 i 用次可加性。不同项若使用 S_i，则只能得到

relrank_u(g)≤Σ_i N^{−|Σ_{j∈S_i}u_j|}。

不能从中挑一个 u 同时让所有 S_i 严重失衡；这是需要另外证明、而且被低预算 all-cut-full-rank 构造校准的共同问题。

图目标在物理组维数 N=n² 下也并非该文意义的 full-rank。例如 3-正则 H 有 |V|=2k/3；平衡半切分的 rank≤n^{2k/3}，而物理最大 rank=N^{k/2}=n^k，因此 relative rank≤n^{−k/3}，不是常数。把每个局部合法子空间压缩成满秩模型的成本，正是我们不能免费忽略的部分。

### 3.2 原文 robust Theorem 15 的有限维表述不能按字面使用

该定理写：若至少ρ比例平衡词满足 relrank_u(g)≥α，则任意ε平衡S的 fixed-S decomposition width满足

w≥α N^{c(ρ,ε)sqrt d}，其中c(ρ,ε)>0。

在 d 未要求充分大的字面量词下，有小反例：

g=〈X_1,X_2〉〈X_3,X_4〉，S={1,2}。

它有宽度w=1的S-decomposition。六个有向平衡词中，四个拆开两条匹配边，relative rank=1。因此取α=1,ρ=2/3,ε=1/2,d=4，定理右端>1，对任意N>1均矛盾。

原文 Appendix A.3 p.69:15 的具体缺口：Paley–Zygmund 给出某个阈值的常数尾概率后，直接说阈值γ趋零使尾概率任意趋近1。有限超几何分布可能在零失衡处有非零原子，因此这个句子不成立。这里不同于那篇已撤回的 ABP barrier；不要混为同一结果。固定S强定理与以下渐近修正版并不受影响。

### 3.3 自含修复：加“d 足够大”并用真正的小球界

令 U为均匀平衡±1词，s=|S|∈[εd,(1−ε)d]，Y=#{i∈S:U_i=+1}。则

Pr(Y=y)=binom(s,y)binom(d−s,d/2−y)/binom(d,d/2)。

中央二项式系数的标准上下界给出

sup_y Pr(Y=y)≤C_ε/sqrt d，

例如可取 C_ε=3/sqrt(ε(1−ε))。于是

Pr(|2Y−s|<γ sqrt d)≤C_ε(γ+d^{−1/2})。

取 γ=ρ/(4C_ε)、d≥(4C_ε/ρ)²，则该小球事件概率≤ρ/2。因此与大小至少ρ的“rank≥α”好事件相交后，至少还剩ρ/2概率满足

|Σ_{i∈S}U_i|≥γ sqrt d。

再代入Lemma 13，得到对足够大d的正确下界

w≥α N^{[ρ/(4C_ε)]sqrt d}。

这说明该文 robust 机制有可严格修复的渐近形式，但对本轮仍仅是固定切分命题，并不能跨越一般前沿的共同选择。

## 4. 文献读取的 web refs（供主控自行打开后引用）

- CKSS full text: turn1085view0; Theorem1.9: turn1087view2; construction/Section5: turn1088view0, turn1088view1; Lemma3.1: turn1088view2.
- BDS author final PDF: turn1087view0; search exactTheorem1.3: turn1085search9.
- MFCS landing: turn1094view0; PDF: turn1095view1; definitions/proof/robust: turn1098view3, turn1098view5.

## 5. 本分支对下一步的判断

从式（22）继续推导时，“每个切分的来源一定需容纳输出所有 Schmidt 方向”不能成立；同一个实际来源族可以通过不同路径的读取顺序共同实现输出的全部大切分秩。Wick 递推给出了这个机制的精确例子。

图目标需要使用的额外结构是固定顶点关联下的精确零系数关系。若继续借助rank，应把这些关系如何约束实际转移或来源的多种展开写入量；仅让输出rank更大、或要求所有平衡rank同时大，已经不足。

该结论仍然是对候选下界机制的排除，不是图目标的数值推进。我们没有找到可合法地将现有文献定理直接代入式（22）的黑箱。

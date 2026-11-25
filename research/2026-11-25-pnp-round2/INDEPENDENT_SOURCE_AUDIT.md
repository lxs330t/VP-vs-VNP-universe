# 新来源证书的独立审计

日期：2026-11-25。审计对象：`EXPANDED_SOURCE_CERTIFICATE.md` 的来源秩界、系数投影、不同来源相加、border 与完整系数误差；并独立核算随后提出的 Grassmann 强化。

**结论：核心定理通过本轮解析复核。** 这不是根据模型名称作出的认可。下面重新给出投影与公共列空间的关键证明，列出主动寻找的反例，记录有限域直接系数计算，并区分两个不同适用范围的来源上界。首创性和到一般电路的模拟不在这项数学审计的已完成结论内。

## 1. 已通过的两条来源上界

写 $n=3k+m$、$m\in\{0,1,2\}$，固定行三元组，使用主稿中同一个联合列分组映射 $\Phi_n$。列分组数为 $N=n!/(6^km!)$。

### 1.1 任意多项式低秩扰动

设

$$
F=\det(W\odot X+R(X)),\quad
R\in\operatorname{Mat}_n(\mathbb C[X]),\quad
\operatorname{rank}_{\mathbb C(X)}R\le d.
$$

则每个列分组 $\Pi$ 满足

$$
\operatorname{rank}\Phi_\Pi(\pi_\Pi F)
\le D_{k,d}:=\sum_{j=0}^{\min(d,k)}\binom kj2^{k-j},
$$

所以联合映射的来源秩至多 $ND_{k,d}$。不需要 `R` 的行只依赖本输入行，也不需要常数右因子。**多项式假设则必须保留**，见第 5 节的有理扰动反例。

### 1.2 行局部线性、常数右因子的强化

在更受限的模型

$$
R=U(X)V,\qquad
U_{ia}(X)=\sum_j u_{iaj}x_{ij},\qquad
V\in\mathbb C^{d\times n}
$$

中，独立核算给出另一个上界

$$
\operatorname{rank}\Phi_\Pi(\pi_\Pi F)
\le 2^k\binom{2d}{d}.
$$

因此该子模型可以取

$$
B_{k,d}=\min\left\{D_{k,d},\ 2^k\binom{2d}{d}\right\}.
$$

这里单个 $\Pi$ 不带 $N$；对全部 $\Pi$ 取矩阵直和后才乘 $N$。强化界的审计推导在第 4 节。`d=1` 的 $2^{k+1}$ 界另由切向推论扩展到任意多项式扰动，见第 4.4 节；一般 `d>1` 的 Grassmann 界尚未这样推广，不能把两个模型混为一谈。

## 2. 最危险的步骤：投影后为何仍有共同列空间

### 2.1 展开物理行，不能把各项的秩直接相加

令 $A=W\odot X$。由 determinant 对物理行的多线性，

$$
F=\sum_{S\subseteq[n]}\det M_S,
$$

其中 $M_S$ 在 $S$ 中使用 `R` 的行，其他行使用 `A` 的行。若 $|S|>d$，所选 `R` 行在 $\mathbb C(X)$ 上线性相关，因此该项是零多项式。没有要求 `U` 的各行相互独立，也没有要求 `W` 可逆。

这一步只把扰动次数限制在 `d`。若随后直接为每个 `S` 单独算秩并相加，会得到远弱的数目。主稿使用固定基线空间消除重复计数，这是必要的强化。

### 2.2 对任意列分组，未触块确实能因式分解

先将不属于分组 $\Pi$ 指定矩形的变量置零。该操作保留 $\pi_\Pi$ 所取的系数，也保留 `R` 的低符号秩：原先所有 $(d+1)$ 阶 minors 为零多项式，代入后仍为零。

称三行块坏，当它包含 $S$ 中至少一个物理行。坏块集合 $T(S)$ 的大小至多 `d`。好块的三行来自 `A`，只在对应三列上非零。因此 Laplace 展开给出

$$
\det M_S=\pm\prod_{b\notin T(S)}\det A_b\cdot H_S(X).
\tag{2.1}
$$

注意：允许全局多项式 `R` 后，$H_S$ 仍可能依赖好块的输入变量。不能在此直接宣称张量因子化已经完成。

补上的关键步骤是**输入行多次数**。每个好块 determinant 的每个单项式已经在它的三个输入行中各有次数 1。最终 permutation 单项式在每个输入行恰有次数 1。由于 $H_S$ 是多项式、没有负次数，其含任何好输入行变量的单项式都不能贡献给目标支持。故在 $H_S$ 内将所有好输入行变量置零，不改变 (2.1) 的目标系数。

此后坏块与余数的剩余系数可以任意纠缠，却已经与好块 determinant 系数真正分离。全局符号、非连续列组及残余 minors 的符号只进入一个标量或剩余张量，不改变下面的列空间包含。

### 2.3 固定来源、固定分组，随后再对所有 S 求和

对每个好块选一个二维空间

$$
E_b\supseteq\operatorname{im}L(\operatorname{coeff}\det A_b)
\subset\mathbb C^3.
$$

若实际秩为 0 或 1，补大到维数 2 即可。`E_b` 只依赖本来源的 `W` 与本分组 $\Pi$，不依赖 `S`。

由上述投影分离，任一展开项的像列都在

$$
\bigotimes_{b\notin T(S)}E_b\otimes
\bigotimes_{b\in T(S)}\mathbb C^3
$$

内。选补空间 $\mathbb C^3=E_b\oplus F_b$、$\dim F_b=1$。对全部 $|T(S)|\le d$ 求和，列空间便落入同一个直和

$$
\bigoplus_{|J|\le d}
\bigotimes_{j\in J}F_j\otimes\bigotimes_{j\notin J}E_j,
$$

其维数是 $D_{k,d}$。这证明了所需共同列空间，避免了错误的“逐项坏块数”相加。

### 2.4 余数块没有被免费丢掉

当 $m=2$ 时，余数有两个独立的 permutation 系数。它们通过 `1×2` 的行向量进入证书，而非被替换成某个固定系数。故整个 $\Pi$ 块的形状是

$$
3^k\times(3^k m!),
$$

余数增加右侧宽度，不增加左侧列空间的维数。余数若与坏块纠缠，仍然只能产生上述左空间中的列。因此 `m=0,1,2` 的论证均成立。

## 3. 量词、不同来源、border 与完整误差

### 3.1 不同来源的基线空间不必相同

证明只需对每个来源单独得到 $\operatorname{rank}\Phi_n(\pi_nF_t)\le ND_{k,d_t}$，然后使用

$$
\operatorname{rank}\sum_t c_t\Phi_n(\pi_nF_t)
\le N\sum_t D_{k,d_t}.
$$

不同来源的 `W`、`R`、好块列空间可以完全不同，允许任意复系数及跨项相消。共用的是固定线性映射 $\Phi_n\pi_n$，不是来源内部的二维空间。

### 3.2 border 不要求基线空间收敛

在固定 `n,r,d` 下，来源参数及各基线空间可以随退化参数变化。每个总和矩阵仍属于同一个秩闭集

$$
\{M:\operatorname{rank}M\le rND_{k,d}\}.
$$

该条件由固定大小 minors 的消失给出。所以只要所取的有限组 permutation 系数收敛，极限仍满足秩上界；参数是否发散、二维空间是否有指定极限，都不是额外假设。

对任意次数的多项式 `R`，应把 border 明确解释为系数极限，至少要求这组有限坐标收敛。不能默默借用一个没有固定次数上界的有限维参数空间定义。

### 3.3 完整范数版本确实使用全部列分组

全部排列按 $\sigma(R_b)=C_b$ 唯一分组，因而 $\pi_n$ 是完整单项式系数空间到 permutation 支持的正交投影，$\Phi_n$ 在该支持上等距。组合映射对完整系数范数收缩。

目标归一化后，平方奇异值谱为

$$
\frac1N p^{\otimes k}\quad\text{重复 }N\text{ 次},
\qquad p=(2/3,1/6,1/6).
$$

余数行向量的范数平方 $m!$ 与 $n!=N6^km!$ 正确抵消。如果只选择一个列分组，这个完整相对误差结论通常无法推出；主稿已经使用了必要的联合映射。

若秩为 $R_0$ 的近似捕获质量至少 $1-\delta^2$，Hölder 指数 $3/2$ 给出

$$
(1-\delta^2)^3
\le R_0\left(\sum_i\lambda_i^{3/2}\right)^2
=\frac{R_0}{N}(25/54)^k.
$$

代入 $R_0\le rND_{k,d}$，得到

$$
rD_{k,d}\ge(1-\delta^2)^3(54/25)^k.
$$

替换为强化的 $B_{k,d}$ 时同理。常数 $54/25$ 及误差指数 3 均正确。若声称 `d=o(n)` 时近似项数仍指数增长，须同时说明 `δ` 固定小于 1，或给出足以抵消衰减的定量条件；任意趋近 1 的 `δ_n` 不保证指数下界。

## 4. Grassmann 强化的独立解析核算

本节只用于行局部线性 `U` 与常数 `V`。

令 $\alpha_1,\ldots,\alpha_d,\beta_1,\ldots,\beta_d$ 为外代数的奇生成元，按全部 $\alpha$ 在前、全部 $\beta$ 在后的顺序表示基。取子代数

$$
\mathcal B=\bigoplus_{q=0}^d
\Lambda^q\mathbb C^d\otimes\Lambda^q\mathbb C^d,
\qquad\dim\mathcal B=\sum_q\binom dq^2=\binom{2d}{d}.
$$

所有元素总外次数为偶数，所以 $\mathcal B$ 是交换代数。定义

$$
Z_{ij}=\left(\sum_a u_{iaj}\alpha_a\right)
\left(\sum_b V_{bj}\beta_b\right),
\quad
\ell(\alpha_I\beta_J)=(-1)^{q(q-1)/2}\mathbf1_{I=J}
\quad(|I|=|J|=q).
$$

### 4.1 Wick 符号确实给出所需 minors

固定 permutation $\sigma$，原来源在该单项式上的系数是

$$
\operatorname{sgn}(\sigma)
\det\left(\operatorname{diag}(W_{i,\sigma(i)})
+U_\sigma V_{[:,\sigma]}\right),
$$

其中 $(U_\sigma)_{ia}=u_{ia,\sigma(i)}$。这是直接对每个输入行取对应变量系数得到的 determinant。

若选择 $S$ 中 $q$ 个扰动因子，按行顺序相乘 $Z_{i,\sigma(i)}$ 时，把全部 $\beta$ 移到全部 $\alpha$ 后面恰产生
$(-1)^{q(q-1)/2}$。再施加 $\ell$ 的同一符号，二者抵消；外代数展开与 Cauchy–Binet 给出

$$
\ell\left(\prod_{i\in S}Z_{i,\sigma(i)}\right)
=\sum_{|I|=q}\det (U_\sigma)_{S,I}\det V_{I,\sigma(S)}
=\det\big((U_\sigma)_{S,:}V_{:,\sigma(S)}\big).
$$

这正是对角基线加低秩更新的主子式展开。因此

$$
\pi_nF=\ell\left(\det((W+Z)\odot X)\right).
\tag{4.1}
$$

右边只有 permutation 单项式；左边必须保留 $\pi_n$，不能把 (4.1) 写成未投影的完整多项式恒等式。

### 4.2 交换代数上的局部 rank-two 分解

局部证书依旧满足 $u_1u_2u_3+v_1v_2v_3=0$，现在系数在交换代数 $\mathcal B$ 中。若 `W` 各相关项非零，$u_1u_2$ 的常数项非零，故为单位。第三列严格满足

$$
\operatorname{col}_3L
=-\frac{v_1v_2}{u_1u_2}\operatorname{col}_1L
+\frac{v_2}{u_2}\operatorname{col}_2L.
$$

所以可以在 $\mathcal B$ 上写成 `3×2` 与 `2×3` 的乘积。张量 $k$ 次并加入余数行向量后，内部维数为 $2^k$。这里没有对一般交换环使用可能不成立的“det=0 等于秩≤2”；使用的是带单位 pivot 的显式因式分解。

### 4.3 取线性泛函只损失 dim B 倍

若 $A=PQ$ 的内部指标数为 $s$，在 $\mathcal B$ 的一组基下，$\ell(PQ)$ 通过每个内部指标对应的乘积配对

$$
\mathcal B\times\mathcal B\to\mathbb C,\quad (a,b)\mapsto\ell(ab)
$$

因式分解。该配对矩阵的秩至多 $\dim\mathcal B$，故

$$
\operatorname{rank}_{\mathbb C}\ell(PQ)
\le s\dim\mathcal B.
$$

不需要损失 $(\dim\mathcal B)^2$。代入 $s=2^k$ 即得强化来源界。一般 `W` 由非零权重的稠密情况取极限得到，因为所需复矩阵的 entries 对原参数是多项式，固定秩上界由 minors 定义，因而闭合。来源中的任意零权重已被覆盖。

### 4.4 已单独闭合的例外：任意多项式 rank-one 扰动

若 $\operatorname{rank}R\le1$，高阶更新 minors 为零，所以

$$
\det(A+R)=\det A+\sum_{i,j}\operatorname{cof}_{ij}(A)R_{ij}.
$$

每个 cofactor 单项式已经使用除 `i` 外的所有行、除 `j` 外的所有列。目标 permutation 系数投影因而迫使 `R_ij` 只贡献 $B_{ij}x_{ij}$，其中 $B_{ij}=[x_{ij}]R_{ij}$。记 $D(W)=\det(W\odot X)$，则

$$
\pi_n\det(A+R)=D(W)+\partial_BD(W)
=\lim_{\varepsilon\to0}\left[(1-\varepsilon^{-1})D(W)+\varepsilon^{-1}D(W+\varepsilon B)\right].
$$

右边是两个原始复权 determinant 来源的 border 极限，因此每个分组的来源秩至多 $2^{k+1}$。此结论无需行局部性；对 `d=1` 可以把 $\min(D_{k,1},2^{k+1})$ 用于所有多项式低秩扰动。这个特例来自更新项只有一阶，并没有证明一般 `d>1` 的同样推广。

## 5. 主动寻找的反例与边界

### 5.1 真正反例：允许有理扰动后定理立即失效

取 $W=I_n$、$A=\operatorname{diag}(x_{11},\ldots,x_{nn})$。令 `R` 只有第 `(1,1)` 项非零，且

$$
R_{11}=\frac{\operatorname{per}_n(X)}{\prod_{i=2}^nx_{ii}}-x_{11}.
$$

它在 $\mathbb C(X)$ 上秩至多 1，但

$$
\det(A+R)=\operatorname{per}_n(X).
$$

当 $n=6,k=2,d=1$ 时，单项来源会要求 $9\le D_{2,1}=8$，矛盾。原因是负次数可以抵消好块 determinant 已使用的变量次数，恰好破坏第 2.2 节的投影消元。

这是一个有效的模型边界反例；原定理的 `R∈C[X]` 排除了它，原证明因此未被推翻。

### 5.2 单点秩不能替代符号秩

在输入 $X=0$ 处，任何无常数项的矩阵都可能秩为 0；例如 `R(X)=X` 在一般输入有满符号秩。行展开中消失的是恒等零 minors，而非一个点上的数值 minors。因此所有主张都必须保留符号秩量词。

### 5.3 当前证书仍有清楚的零点

当 $d\ge k$ 时，$D_{k,d}=3^k$，精确结论只剩 $r\ge1$。这不是证明错误，是滤过已经填满整个左空间。一般电路到低 `(r,d)` 来源的模拟没有建立，不能把这个项数界直接解释为 P/NP 或 VP/VNP 分离。

## 6. 独立计算与其证明力

脚本 `verify_independent_source_audit.py` 没有用过滤空间公式生成来源矩阵。它先用行线性性将每个 permutation 系数变成一个实际 `n×n` determinant，直接在有限域 $\mathbb F_{1009}$ 消元，再按局部六坐标映射放入证书矩阵。检查内容包括随机非连续列分组、含零的 `W`、`d=1,2` 和三种余数。

共 30 项通过，固定种子为 `33020261125`。代表性结果如下：

| n,d | 证书矩阵形状 | 模 1009 的秩 | D 上界 | Grassmann 上界 |
|---|---:|---:|---:|---:|
| 6,1 | 9×9 | 7 | 8 | 8 |
| 8,1 | 9×18 | 7 | 8 | 8 |
| 9,1 | 27×27 | 15 | 20 | 16 |
| 9,2 | 27×27 | 26 | 26 | 48 |
| 11,2 | 27×54 | 26 | 26 | 48 |
| 12,1 | 81×81 | 31 | 48 | 32 |
| 15,2 | 243×243 | 143 | 192 | 192 |

有限计算没有发现反例，也显示 `D` 并非总是锐界。模素数的秩低于上界本身不能证明复数域上界；本报告的上界依据是前面的解析证明。反之，非零模素数 minor 会给相应整数提升的复数秩下界，所以 `d=2,k=3` 的 rank 26 记录与解析上界合在一起，可见该 `D=26` 在这些实例上确实可达。完整有限记录存于 `INDEPENDENT_SOURCE_AUDIT_CHECKS.json`。

## 7. 审计结论与未完成项

通过：多项式低符号秩扰动的 `D` 上界；固定来源的公共过滤空间；非连续列分组与余数块；不同来源相加；系数极限；完整系数相对误差中的常数与范数；行局部线性子模型的 Grassmann 强化；任意多项式 rank-one 扰动的两项切向 border 推论。

已发现并明确排除：有理扰动的 rank-one 反例；单点秩替代符号秩；把源内部的共同空间误要求为跨来源共同；把单一块限制误当完整相对误差；省略 Grassmann 恒等式中的目标支持投影。

未完成：全球文献首创性检索；一般算术或 Boolean 电路到低预算来源的模拟；一般 `d>1` 的强化 Grassmann 上界向任意多项式 `R` 的推广；这些命题的 Lean 形式化。上述未完成项不影响本文已经给出的受限模型解析证明，但决定了它们对主目标的实际适用范围。

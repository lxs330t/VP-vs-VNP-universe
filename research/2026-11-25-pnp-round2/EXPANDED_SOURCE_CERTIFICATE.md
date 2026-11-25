# 低秩多项式扰动下的 determinant 来源证书：项数、通道数与误差的联合下界

日期：2026-11-25。状态：下述主定理有完整代数证明；独立审计与精确小实例计算另见本目录审计文件。本文不声称证明 P≠NP，也不声称证明一般算术电路下界。文献首创性尚未建立。

## 1. 本轮实际扩大了什么

上一轮处理的来源是逐项复权行列式 `det(W⊙X)`。本轮允许

$$
F(X)=\det(W\odot X+R(X)),\qquad
W\in\mathbb C^{n\times n},\quad
R\in\operatorname{Mat}_n(\mathbb C[X]),\quad
\operatorname{rank}_{\mathbb C(X)}R\le d.
\tag{1.1}
$$

其中 `d` 为非负整数。这里的秩是在有理函数域上计算的符号矩阵秩。它是来源结构的参数，不是输入某点的数值秩，也不是求值 `R` 所需的电路大小。允许零权重、非齐次多项式扰动、不同来源具有不同的 `W` 与 `R`。特别地，它包括

$$
R(X)=U(X)V,\qquad U\in\mathbb C[X]^{n\times d},\quad
V\in\mathbb C^{d\times n},
$$

以及左右两侧都含变量但符号秩仍不超过 `d` 的扰动。`U` 不必逐行依赖自己的输入变量。

取 $n=3k+m$、$m\in\{0,1,2\}$，定义

$$
D_{k,d}=\sum_{j=0}^{\min(d,k)}\binom{k}{j}2^{k-j}.
\tag{1.2}
$$

**精确与 border 结论。** 若至多 `r` 个 (1.1) 来源的线性组合，其 permanent 支持上的系数等于 `per_n`，则

$$
\boxed{rD_{k,d}\ge3^k.}
\tag{1.3}
$$

来源允许产生额外单项式；结论不要求各项自身保持 permanent 的支持。额外单项式可以相互抵消，也可以在比较前投影掉。系数极限意义的 border 表示满足同一不等式。若各来源使用不同预算 $d_t$，结论为

$$
\boxed{\sum_{t=1}^rD_{k,d_t}\ge3^k.}
\tag{1.4}
$$

**完整系数误差结论。** 若总和 `Q` 在全部单项式上的系数 Euclidean 范数满足

$$
\|Q-\operatorname{per}_n\|_{\mathrm{coef},2}
\le\delta\sqrt{n!},\qquad0\le\delta<1,
$$

则包括 border 情形在内，有

$$
\boxed{rD_{k,d}\ge(1-\delta^2)^3(54/25)^k.}
\tag{1.5}
$$

`d=0` 恢复上一轮精确下界 $(3/2)^k$ 和固定误差下界 $(1-\delta^2)^3(27/25)^k$。`d=o(n)` 且误差 `δ<1` 固定时，二者仍然对项数给出指数下界。这是受控来源类的扩展；它没有建立从一般电路大小到 `(r,d)` 的转换。

**共享通道的进一步加强。** 当 $R=U(X)V$、`V` 为常数且 `U` 的第 `i` 行只线性依赖 $x_{i1},\ldots,x_{in}$ 时，以上所有左侧预算还可从 $D_{k,d}$ 改进为

$$
E_{k,d}=\min\left\{D_{k,d},\,2^k\binom{2d}{d}\right\}.
\tag{1.6}
$$

这利用一个维数为 $\binom{2d}{d}$ 的平衡偶次 Grassmann 代数保留全部共享通道，证明见附录 A。另有一个不需要逐行条件的特例：任意多项式 rank-one 扰动的投影都是原来源族的一阶切向点，因而也有 $2^{k+1}$ 的预算，见附录 B。

## 2. 系数空间与同一个线性证书

令

$$
m_\sigma(X)=\prod_{i=1}^n x_{i,\sigma(i)},\qquad
\mathcal V_n=\operatorname{span}\{m_\sigma:\sigma\in S_n\},
$$

并令 $\pi_n:\mathbb C[X]\to\mathcal V_n$ 是取出这些单项式系数的正交投影。全部单项式声明为正交归一，所以投影收缩系数范数。

### 2.1 三行块的六系数映射

对一个三行三列块，将三个偶排列的系数记为 $u_1,u_2,u_3$，三个奇排列的实际有符号系数记为 $v_1,v_2,v_3$，定义

$$
L(a)=\begin{pmatrix}u_1&v_1&0\\0&u_2&v_2\\v_3&0&u_3\end{pmatrix}.
\tag{2.1}
$$

对 `det(W⊙X)`，每组的三个匹配都恰好覆盖九条边一次，因此

$$
u_1u_2u_3+v_1v_2v_3=0,
\qquad\operatorname{rank}L(a)\le2.
\tag{2.2}
$$

对 `per_3`，六个系数都是 1，所得

$$
M=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}
\tag{2.3}
$$

秩为 3，平方奇异值是 $4,1,1$。`L` 把六个坐标置于六个不同的矩阵位置，因而是等距映射。

### 2.2 所有列分组的联合映射

固定 `k` 个有序行三元组 $R_1,\dots,R_k$ 与余数行组 $R_*$。遍历所有有序列分组

$$
\Pi=(C_1,\dots,C_k,C_*),\qquad |C_b|=3,\quad|C_*|=m.
$$

分组数为 $N=n!/(6^km!)$。一个排列恰好落在一个分组：$\sigma(R_b)=C_b$。因此

$$
\mathcal V_n=\bigoplus_\Pi\mathcal V_\Pi,
\qquad
\mathcal V_\Pi\simeq(\mathbb C^6)^{\otimes k}\otimes\mathbb C^{m!}.
$$

设 $J_m(z)=z^{\mathsf T}$ 将余数系数放入一个 `1×m!` 行向量，$m=0$ 时按一维处理。将

$$
\Phi_\Pi=L^{\otimes k}\otimes J_m
$$

的所有输出放入矩形块对角矩阵，得到

$$
\Phi_n:\mathcal V_n\to
\operatorname{Mat}_{N3^k,\,N3^km!}(\mathbb C),
\qquad
\|\Phi_n(f)\|_F=\|f\|_{\mathrm{coef},2}.
\tag{2.4}
$$

每个来源、每个来源参数与每个 border 序列都使用这同一个映射。映射的维数是指数级；作为线性代数下界证书，这是允许的，但不能据此推断存在高效计算该证书的算法。

## 3. 核心引理：最多 d 个受扰物理行，只能离开 d 个固定基线空间

**引理 3.1。** 对 (1.1) 中的任意来源与任意列分组 $\Pi$，

$$
\operatorname{rank}\Phi_\Pi(\pi_\Pi F)\le D_{k,d}.
\tag{3.1}
$$

### 3.1 在行上展开，符号秩控制使用扰动的次数

先将不属于 $\bigcup_bR_b\times C_b$ 或余数矩形的变量置零。这不改变 $\mathcal V_\Pi$ 中的系数。重新排列列后，基线 $A=W\odot X$ 是块对角矩阵。此限制也不会增加 `R` 的符号秩：所有 `(d+1)` 阶 minors 原先就是零多项式，代入后仍为零。

利用 determinant 对每行的多线性，

$$
\det(A+R)=\sum_{S\subseteq[n]}\det M_S,
\tag{3.2}
$$

其中 `M_S` 在物理行集合 `S` 使用 `R` 的行，其他行使用 `A` 的行。若 $|S|>d$，所选的 `R` 行在 $\mathbb C(X)$ 上线性相关，故该 determinant 是零多项式。这里使用的是全局符号秩；没有把单点的数值秩冒充多项式矩阵秩。

### 3.2 未触及的三行块可以提取同一个 determinant 因子

称三行块 `b` 为坏块，当且仅当 $R_b\cap S\ne\varnothing$。坏块集合 $B(S)$ 至多有 $|S|\le d$ 个元素；余数行是否被触及不会增加三行坏块的个数。

对所有好块，三个物理行均来自 `A`，并仅支撑在该块的三列上。对这些行作 Laplace 展开，得到

$$
\det M_S=\pm\left(\prod_{b\notin B(S)}\det A_b\right)H_S(X).
\tag{3.3}
$$

`H_S` 可能包含好块的输入变量；这是允许全局混合甚至高次 `R` 时必须处理的地方。

**投影消元事实。** 每个 $\det A_b$ 中的单项式已经在好块的每个输入行各用一个变量。permanent 支持要求每个输入行的总次数恰为 1。因此 `H_S` 中任何含好块输入行变量的单项式，在乘上好块因子之后都被 $\pi_\Pi$ 消掉。所有多项式次数非负，所以不可能通过其他因子抵消这多出来的次数。

等价地，在 `H_S` 内将所有好块输入行的变量置零，不改变 (3.3) 的 permanent 支持投影。随后只需在坏块和余数组上取每行、每列各一次的单项式。因此

$$
\pi_\Pi(\det M_S)
=\pm\left(\prod_{b\notin B(S)}\det A_b\right)G_S,
\tag{3.4}
$$

其中 `G_S` 只含坏块和余数组变量，并且位于它们的 permutation 系数张量空间中。这一步同时解释为什么无需假设 `U` 逐行局部，也无需假设扰动有常数右因子。

### 3.3 必须固定同一来源的好块列空间

固定来源 `W` 和列分组 $\Pi$。对每个三行块定义

$$
V_b\supseteq\operatorname{im}L(\operatorname{coeff}\det A_b),
\qquad\dim V_b=2.
$$

若实际秩小于 2，任取一个包含它的二维空间。**对于本来源的全部 `S`，这些 `V_b` 相同**，因为它们只依赖基线 `W`。不同来源的 `V_b` 可以完全不同；最后使用矩阵秩的次可加性，不要求跨来源共同的列空间。

由 (3.4)，对应项在 $\Phi_\Pi$ 下的列空间包含于

$$
\bigotimes_{b\notin B(S)}V_b\ \otimes\!
\bigotimes_{b\in B(S)}\mathbb C^3.
\tag{3.5}
$$

余数因子 `J_m` 只有一行，所以即使 `G_S` 将坏块与余数完全纠缠，也不会再增加左侧张量空间的维数。

为每个块选择补空间 $\mathbb C^3=V_b\oplus T_b$、$\dim T_b=1$。对所有至多 `d` 个坏块求和，所得空间包含于直和

$$
\mathcal F_{\le d}
=\bigoplus_{\substack{J\subseteq[k]\\|J|\le d}}
\left(\bigotimes_{j\in J}T_j\otimes
\bigotimes_{j\notin J}V_j\right).
\tag{3.6}
$$

其维数恰为

$$
\dim\mathcal F_{\le d}
=\sum_{j=0}^{\min(d,k)}\binom{k}{j}1^j2^{k-j}=D_{k,d}.
$$

这证明 (3.1)。直接将各坏块集合的粗糙秩界相加会重复计算大量共同空间；(3.6) 是本次扩展的关键计数。证毕。

## 4. 精确结论、border 结论与参数解释

每个来源满足

$$
\operatorname{rank}\Phi_n(\pi_nF)\le ND_{k,d},
$$

而目标在每个分组上为 $M^{\otimes k}\otimes\mathbf1_{m!}^{\mathsf T}$，故总秩为 $N3^k$。线性性与秩次可加性给出 (1.3)、(1.4)。

任意固定秩上界对应的矩阵集合由 minors 的消失定义，是闭集。总和的系数极限因此仍满足该界。无需假设每个来源项分别收敛，也无需假设参数、标量或 `R` 的系数有界。若来源的多项式次数随序列变化，只需其有限维 permutation 系数投影收敛，结论仍成立。

由二项式分布恒等式，

$$
\frac{D_{k,d}}{3^k}
=\Pr\{\operatorname{Bin}(k,1/3)\le d\},
\quad
r\ge\frac1{\Pr\{\operatorname{Bin}(k,1/3)\le d\}}.
\tag{4.1}
$$

这给出三种有用读法：

- 当 $d=o(k)$ 时，$D_{k,d}=2^k\exp(o(k))$，所以 $r\ge\exp(k\log(3/2)-o(k))$。
- 当 $r\le n^B$ 时，二项式的 Hoeffding 界给出必要条件 $d\ge k/3-\sqrt{(k/2)\log r}$，从而 $d\ge n/9-O(\sqrt{n\log n})$。
- 若只有一个来源，则本证书要求 $d\ge k$，因为 $d<k$ 时 `D<3^k`。这不是一般 determinant complexity 的新下界，见第 7 节。

当 $d\ge k$ 时 `D=3^k`，该证书失去项数分离能力。**这表示证书不再排除来源，不表示这样的表示已经存在。**

## 5. 全体系数误差与 Rényi 形式

令 $p_n=\operatorname{per}_n/\sqrt{n!}$。$\Phi_n(p_n)$ 的归一化平方奇异值为

$$
\lambda=\frac1N(p^{\otimes k}),
\qquad p=(2/3,1/6,1/6),
\tag{5.1}
$$

并将这组谱重复 `N` 次。因为 $n!=N6^km!$，余数块的平方范数 $m!$ 正好消去，没有残留的误差放大因子。

若 $\|Q-\operatorname{per}_n\|\le\delta\sqrt{n!}$，则由 $\pi_n$ 收缩和 $\Phi_n$ 等距，秩至多 $R=rND_{k,d}$ 的矩阵 $\Phi_n(\pi_nQ/\sqrt{n!})$ 与目标的 Frobenius 距离不超过 `δ`。Eckart–Young–Mirsky 定理意味着目标最大的 `R` 个平方奇异值承载至少 $1-\delta^2$ 的质量。

对任意 $t>0$，Hölder 不等式给

$$
1-\delta^2
\le R^{t/(1+t)}\left(\sum_i\lambda_i^{1+t}\right)^{1/(1+t)},
\quad
\sum_i\lambda_i^{1+t}=N^{-t}\left(\sum_{i=1}^3p_i^{1+t}\right)^k.
$$

所以

$$
\boxed{
rD_{k,d}\ge
(1-\delta^2)^{(1+t)/t}
\left(\sum_{i=1}^3p_i^{1+t}\right)^{-k/t}.
}
\tag{5.2}
$$

允许各项预算不同，只需将左侧换为 $\sum_tD_{k,d_t}$。允许 border，因为同一个秩约束保持闭性。

取 $t=1/2$，$(\sum p_i^{3/2})^2=25/54$，即得到 (1.5)。精确情形应使用满秩结论 (1.3)，而不是拿 (5.2) 在 `δ=0` 的较弱值替代它。

### 5.1 固定误差下的线性通道阈值

记 $H(p)=-\sum_i p_i\log p_i$，$h(a)=-a\log a-(1-a)\log(1-a)$。若 `δ<1` 固定、$d/k\to a<1/3$，则

$$
\frac1k\log D_{k,d}\longrightarrow h(a)+(1-a)\log2.
$$

右侧随 `a` 从 0 到 `1/3` 增加。由 Rényi 熵在 $t\downarrow0$ 时趋向 Shannon 熵，若

$$
h(a)+(1-a)\log2<H(2/3,1/6,1/6),
\tag{5.3}
$$

则可以先固定足够小的正 `t`，再令 `k` 增长，(5.2) 仍强迫 `r` 指数增长。不能直接在固定 `k` 时令 `t=0`，因为误差前因子会退化；以上是先选 `t`、再取渐近的严格用法。

## 6. 带辅助块的 determinant 表示

考虑

$$
\mathcal A(X)=
\begin{pmatrix}
W\odot X+C&U_0+U(X)\\
V&D
\end{pmatrix},
\tag{6.1}
$$

其中 `C,U0,V,D` 都是常数矩阵，`D` 为 `d×d`，`U(X)` 为 `n×d` 的齐次线性矩阵，允许全局线性混合。取 determinant 的次数 `n` 齐次部分时，顶部 `n` 行必须各提供一次线性项，所以 `C`、`U0` 均不贡献。若 `D` 可逆，Schur 公式给

$$
[\det\mathcal A]_n
=\det D\cdot\det(W\odot X-U(X)D^{-1}V).
\tag{6.2}
$$

右侧扰动的符号秩至多 `d`，故相同证书适用。若 `D` 奇异，将其替换为 `D+εI`，对除有限多个 `ε` 外应用 (6.2)，再利用系数连续性与秩闭性取极限。额外低次项不影响 permanent 系数投影，也不能改善相应的完整系数误差下界。

这容许辅助维度和常数耦合，但它没有覆盖任意 `(n+d)×(n+d)` 线性 determinant 表示：底部变量块仍为常数。尤其 `D` 可逆时，它本来就可消成 `n×n` 的一般线性矩阵，不能把 `n+d` 当成不可消去的资源来宣传单项下界。

## 7. 与现有结果的区别以及不能推出的结论

### 7.1 单项 determinant complexity 已有更强约束

Mignon–Ressayre 的经典特征零下界为 $\mathrm{dc}(\operatorname{per}_n)\ge n^2/2$。对于 `R=UV` 且 `U` 线性、`V` 常数，整个来源仍是一个 `n×n` 线性矩阵的 determinant；对足够大的 `n`，一般 determinant complexity 下界已直接排除它等于 permanent，根本无需控制 `d`。对 (6.1) 的可逆辅助块同样如此。

上段比较要求完整多项式恒等式；一般 determinant complexity 下界不能直接排除仅 permanent 支持投影相等的单项来源。

我们的有用结论是**允许多个来源相加、允许源项含额外单项式、允许参数发散的 border，且同时控制来源数与扰动秩的交易**。一般单项 determinant complexity 下界本身没有给出 (1.3) 的这个联合参数公式。本文没有完成足以证明全球首创性的检索。

### 7.2 2025 年 Boolean Sum 工作给出的准确接口

Ian Orzel、Srikanth Srinivasan、Sébastien Tavenas、Amir Yehudayoff 的 *The Algebraic Cost of a Boolean Sum*，FSTTCS 2025，研究同一个 Boolean 变量在多项式族表示中出现多次时，消去它的表示成本。[原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol360-fsttcs2025/html/LIPIcs.FSTTCS.2025.47/LIPIcs.FSTTCS.2025.47.html)

他们的 $\Sigma_Sf$ 将 `S` 中所有实例同时设为 0，再加上同时设为 1 的结果。特别是

$$
\Sigma_{\{x_{11},x_{22}\}}\det_n
=\det_n\big|_{x_{11}=x_{22}=0}
+\det_n\big|_{x_{11}=x_{22}=1}.
\tag{7.1}
$$

它有两个赋值项，不是对两个独立 Boolean 变量的四个赋值求和。文中 $\alpha_f(s)$ 衡量消去至多 `s` 个实例时，能否用与 `n` 无关的固定加法尺寸开销，回到同一多项式族的简单投影；border 版本允许退化。

Theorem 6 为

$$
\alpha_{\rm per}(2)\le3,\qquad
\alpha_{\rm det}(2)=\infty,
\qquad\underline\alpha_{\rm det}(2)=\infty.
\tag{7.2}
$$

其 Claim 7 进一步给

$$
\operatorname{dc}\!\left(\Sigma_{\{x_{11},x_{22}\}}\det_n\right)
\ge2(n-2).
\tag{7.3}
$$

这揭示了与本轮证书相容的机制：局部 Boolean 消去很容易写成两项和，但要将结果压回单一 determinant 的受控表示，可能必须付出随原规模增长的成本。反复局部消去时，必须追踪尺寸增长的累积，而不能从一个局部恒等式直接推出高效全局闭合。该论文已系统研究这一接口，因此我们不能把这个思想本身称为新发现。

与本文的区别是：(7.2) 的参数为同一 Boolean 变量的实例数与恢复族表示的加法尺寸开销；(1.3) 的参数为项数 `r` 与各来源的符号低秩扰动 `d`。本文没有从其中一个定理推出另一个定理，也没有证明它们的参数能够低代价互换。

### 7.3 read-k、rank-one 与我们的通道预算不是同一参数

Hrubeš–Joglekar 的 *On Read-k Projections of the Determinant*，STACS 2025，针对一个变量在 determinant 矩阵中出现多少次，证明 permanent 的 read-k 表示限制。[原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol327-stacs2025/html/LIPIcs.STACS.2025.53/LIPIcs.STACS.2025.53.html)

本模型的 `d` 是整个扰动的符号秩。即使 `d=1`，全局线性 `U` 也可以让一个输入变量进入许多条目；反过来，变量出现次数受限也不保证相对于 `W⊙X` 的扰动秩小。须逐项比较定义，不能仅因都出现“rank”或“read”就视为同一个模型。

Ikenmeyer–Landsberg 的 *On the complexity of the permanent in various computational models* 中，正文 Theorem 2.9 的准确限定是 **rank-one regular determinantal expression**。`regular` 要求常数矩阵的余秩为 1；不能因摘要省略该词就把结论读成任意 rank-one 系数矩阵的表示均不可能，否则 `det(X)` 本身立即成为反例。附录 A 的逐行线性来源中，每个变量的系数矩阵确实至多 rank one，但其齐次常数矩阵为零，不满足该 regular 条件；而且我们的结论允许求和及支持投影，仍须分别比较。[原文 Theorem 2.9](https://arxiv.org/html/1610.00159v1)

### 7.4 表示复杂度与计算复杂度仍有明确缺口

$\prod_{b=1}^k\operatorname{per}_3(X_b)$ 有 `O(k)` 算术电路，但在 `d=0` 来源模型中仍需至少 $(3/2)^k$ 项。这已排除了“受限表示项数自动控制一般电路大小”的推论。加入低秩扰动后，我们证明了更多来源仍无法低成本表示目标；尚未证明一般电路可转成这种来源，或转化后 `(r,d)` 仍足够小。

任意多项式扰动版本还必须额外记账 `R` 本身的计算成本；符号秩低不等于计算容易。另一方面，任意一般线性 determinant 的 permanent 系数投影已经能复现 permanent：

$$
\pi_n\det\operatorname{diag}\left(\sum_jx_{1j},\dots,\sum_jx_{nj}\right)
=\operatorname{per}_n.
\tag{7.4}
$$

因此投影运算只是合法的线性下界测试，并不能视为一个免费的算法步骤。任何通往 P vs NP 的提升，都要补上 Boolean/算术模型、决策/计数、以及表示/共享电路之间的实际转换；本轮没有闭合这些转换。

## 8. 研究判断

本轮新增的是一个可复核的稳定性命题：三行块的费米符号约束，在加入符号秩不超过 `d` 的任意多项式扰动后，仍将来源的系数矩阵限制在一个至多离开 `d` 个基线因子的过滤空间内。`D_{k,d}` 是这个空间的精确维数，完整目标的奇异值分布又给出近似版本。

该结论可作为检验下一条结构提升的刻度：一个候选化简若只引入次线性的扰动通道，则它仍不足以把 permanent 压成多项式项数；若化简越过线性阈值或允许任意共享计算，这个证书便需要新的不变量。下一步应寻找能对共享计算的乘法与消去同时记账的结构参数，而不是继续将表示项数下界称为一般电路下界。

## 参考文献与来源

1. 本仓库前序完整证明：[REWEIGHTED_DETERMINANT_AUDIT.md](../2026-11-25-structure-pnp/audit/REWEIGHTED_DETERMINANT_AUDIT.md)。
2. Ian Orzel, Srikanth Srinivasan, Sébastien Tavenas, Amir Yehudayoff, *The Algebraic Cost of a Boolean Sum*, FSTTCS 2025, DOI: [10.4230/LIPIcs.FSTTCS.2025.47](https://doi.org/10.4230/LIPIcs.FSTTCS.2025.47)。
3. Pavel Hrubeš, Pushkar S. Joglekar, *On Read-k Projections of the Determinant*, STACS 2025, DOI: [10.4230/LIPIcs.STACS.2025.53](https://doi.org/10.4230/LIPIcs.STACS.2025.53)。
4. Thierry Mignon, Nicolas Ressayre, *A quadratic bound for the determinant and permanent problem*, International Mathematics Research Notices 2004(79), 4241–4253, DOI: [10.1155/S1073792804142566](https://doi.org/10.1155/S1073792804142566)，[作者原文](https://math.univ-lyon1.fr/~ressayre/PDFs/permdet.pdf)。
5. Christian Ikenmeyer, J. M. Landsberg, *On the complexity of the permanent in various computational models*, Journal of Pure and Applied Algebra, DOI: [10.1016/j.jpaa.2017.02.008](https://doi.org/10.1016/j.jpaa.2017.02.008)，[arXiv:1610.00159v1](https://arxiv.org/html/1610.00159v1)。

## 附录 A. 逐行线性共享通道的 Grassmann 强化

主定理对任意多项式低秩扰动成立。如果扰动还有逐行线性因子结构，可以给出另一条更强的界。设

$$
F(X)=\det(W\odot X+U(X)V),\qquad
U_{ia}(X)=\sum_{j=1}^n u_{ij,a}x_{ij},\quad
V\in\mathbb C^{d\times n}.
\tag{A.1}
$$

这里 `U` 必须逐行局部且齐次线性，`V` 必须为常数；主定理第 3 节不需要这些附加条件，以下强化需要它们。记 $u_{ij}=(u_{ij,a})_{a=1}^d$、$v_j=V_{:,j}$，以及

$$
B_d=\binom{2d}{d},\qquad
E_{k,d}=\min\{D_{k,d},\,2^kB_d\}.
\tag{A.2}
$$

**定理 A.1。** 对 (A.1) 的每个来源，

$$
\operatorname{rank}\Phi_\Pi(\pi_\Pi F)\le E_{k,d},\qquad
\operatorname{rank}\Phi_n(\pi_n F)\le NE_{k,d}.
\tag{A.3}
$$

所以这些来源的 `r` 项精确或 border 表示满足

$$
\boxed{rE_{k,d}\ge3^k,}
\tag{A.4}
$$

完整系数误差版本为

$$
\boxed{rE_{k,d}\ge(1-\delta^2)^3(54/25)^k.}
\tag{A.5}
$$

第 5 节的整个 Rényi 族同样成立，只需将 `D` 换为 `E`。不同来源具有不同 `d_t` 时，左侧换为 $\sum_tE_{k,d_t}$。

### A.1 用一个有限维交换代数保存全部共享通道

令 $\alpha_1,\ldots,\alpha_d,\beta_1,\ldots,\beta_d$ 是反对易生成元，即所有生成元两两反对易且平方为零。在其外代数中取平衡偶次子代数

$$
\mathcal B_d
=\bigoplus_{q=0}^d
\operatorname{span}\{\alpha_I\beta_J:|I|=|J|=q\}.
\tag{A.6}
$$

`I,J` 内部均按升序排列。每个元素总次数为偶数，所以这个子代数交换；乘积仍保持两个种类的次数相等。其复维数由 Vandermonde 恒等式给出

$$
\dim\mathcal B_d=\sum_{q=0}^d\binom dq^2=\binom{2d}{d}=B_d.
$$

定义线性泛函

$$
\ell_d(\alpha_I\beta_J)
=(-1)^{q(q-1)/2}\,\mathbf1_{I=J},
\qquad |I|=|J|=q,
\tag{A.7}
$$

包括 $\ell_d(1)=1$。它不是代数同态；下面专门计算取此线性泛函的秩成本。

对每条输入边定义平衡偶次元

$$
Z_{ij}=\left(\sum_a u_{ij,a}\alpha_a\right)
\left(\sum_b v_{b,j}\beta_b\right)\in\mathcal B_d.
\tag{A.8}
$$

### A.2 逐系数的 Wick 恒等式

对一个排列 `σ`，将 `U` 的第 `i` 行取 `x_{i,σ(i)}` 的系数，记得到的 `n×d` 矩阵为 $U^\sigma$。将 `V` 的列依次重排为 $\sigma(1),\ldots,\sigma(n)$，记为 $V_\sigma$。逐行局部性保证

$$
[m_\sigma]F
=\operatorname{sgn}(\sigma)\det\left(
\operatorname{diag}(w_{i,\sigma(i)})+U^\sigma V_\sigma
\right).
\tag{A.9}
$$

如果 `U` 使用了其他输入行的变量，单项式 `mσ` 可以由输入行与物理行错配产生，(A.9) 就不再是完整系数公式。这是本强化不能直接推广到第 3 节最一般模型的原因。

对任意 $S=\{i_1<\cdots<i_q\}$，将 $\prod_{i\in S}Z_{i,\sigma(i)}$ 的所有 `α` 移到 `β` 前，会产生 $(-1)^{q(q-1)/2}$。对 `α` 和 `β` 分别作外积展开，再用 (A.7)，第二个同样的符号将其消去。Cauchy–Binet 给出

$$
\ell_d\left(\prod_{i\in S}Z_{i,\sigma(i)}\right)
=\sum_{|I|=q}\det U^\sigma_{S,I}\det(V_\sigma)_{I,S}
=\det(U^\sigma V_\sigma)_{S,S}.
\tag{A.10}
$$

`q>d` 时两侧都为零。对 (A.9) 按使用非对角更新的主子集 `S` 展开，得到精确的投影恒等式

$$
\boxed{
\pi_nF
=\ell_d\!\left(\det((W+Z)\odot X)\right).
}
\tag{A.11}
$$

右侧 determinant 是系数位于交换代数 $\mathcal B_d$ 的多项式，$\ell_d$ 逐系数作用。它天然只有 permutation 单项式。这个恒等式无需除以任何 `w`，所以对零权重也成立。

### A.3 局部三系数关系在该代数中仍可做二维因子分解

对一般位置的 `W`，所有 `w_ij` 都非零。局部映射 `L` 的 $u_1,u_2$ 具有非零复数常数项，其余部分是幂零元，所以在 $\mathcal B_d$ 中可逆。恒等式

$$
u_1u_2u_3+v_1v_2v_3=0
$$

在任意交换代数中仍然成立。`L` 的第三列可以在该代数中写为

$$
\operatorname{col}_3(L)
=-\frac{v_1v_2}{u_1u_2}\operatorname{col}_1(L)
+\frac{v_2}{u_2}\operatorname{col}_2(L).
\tag{A.12}
$$

因此每块都有真正的 $3\times2$ 与 $2\times3$ 因子分解 `L=P_bQ_b`，不是仅凭“determinant 为零”就对带零因子的环宣称一个未经定义的矩阵秩。

张量化 `k` 个块，再乘余数的一行因子，得到每个 $\Pi$ 的系数矩阵在 $\mathcal B_d$ 上的因子分解

$$
\Phi_\Pi\big(\det((W+Z)\odot X)\big)=P_\Pi Q_\Pi,
$$

其中内维为 $2^k$。全局列重排只引入一个整体符号，完全不影响此结论。

### A.4 取线性泛函只付一次代数维数

**有限代数因子分解引理。** 设 `A` 为复维数 `b` 的代数，$P\in\operatorname{Mat}_{a,s}(A)$、$Q\in\operatorname{Mat}_{s,c}(A)$，$\ell:A\to\mathbb C$ 线性，则

$$
\operatorname{rank}_{\mathbb C}\ell(PQ)\le bs.
\tag{A.13}
$$

证明：取 `A` 的基 $e_1,\dots,e_b$，写 $P=\sum_je_jP_j$，其中 `P_j` 为复矩阵。于是

$$
\ell(PQ)=\sum_{j=1}^bP_j\ell(e_jQ).
$$

把 `b` 个左矩阵横向拼接、右矩阵纵向拼接，即得到内维 `bs` 的复矩阵分解。该结论不要求 $\ell$ 乘法保持，也无需误付 `b²` 的成本。

用 (A.11)–(A.13) 得到每个 $\Pi$ 的秩界 $2^kB_d$。对含零权重的 `W`，用所有条目非零的矩阵逼近 `W`；输出矩阵逐系数连续，固定秩上界闭合，所以界保持。结合第 3 节的 `D` 界便是 (A.3)。证毕。

### A.5 这个加强的意义与适用范围

当 `d=1` 时，$B_d=2$，所以共享的一个逐行线性通道只把来源预算从 $2^k$ 增至 $2^{k+1}$，而一般低秩扰动界为 $2^k(1+k/2)$。此时 (A.11) 也可以直接看成逐项 determinant 在权矩阵 `W` 处的函数值加一阶方向导数；rank-`2^k` 矩阵族的一阶切向变化付出至多两倍秩。

对固定 `d`，$B_d$ 是与 `k` 无关的常数；对增长的 `d`，$B_d\le4^d$，所以强化给出

$$
r\ge(3/2)^k\,4^{-d}
$$

以及对应的误差版。`D` 界与 Grassmann 界并非处处强弱一致，应使用二者的最小值；在接近 `d≈k/3` 的区间，二项式尾部界可以更强。

这里出现反对易变量具有明确作用：它们记录有限个共享通道的排他性，禁止同一通道在外积中重复；平衡偶次子代数让 determinant 的交换代数恒等式继续成立。它给出了可计算的状态空间维数成本，没有将费米/玻色类比直接当成复杂性分离证明。

对于固定完整系数误差 `δ<1`，结合 Rényi 形式还能得到比第 5.1 节更好的逐行线性通道阈值。因为 $B_d\le4^d$，若 $d/k\to a$ 且

$$
a<\frac{H(p)-\log2}{\log4}
=\frac{\log_2 3-4/3}{2}\approx0.125815,
\tag{A.14}
$$

则 `r` 仍必须指数增长。证明仍是先固定一个足够小的正 Rényi 参数，再取 `k→∞`。一般多项式扰动的第 5.1 节阈值约为 `d/k<0.0547942`；这里更强的阈值依赖 (A.1) 的附加结构。

## 附录 B. 一通道的切向解释与有理扰动反例

### B.1 任意多项式 rank-one 扰动都是一个切向投影

虽然附录 A 的一般 `d` 强化需要逐行局部性，但 `d=1` 的强化对第 1 节全部多项式扰动成立。若 $\operatorname{rank}_{\mathbb C(X)}R\le1$，则

$$
\det(A+R)=\det A+\sum_{i,j}\operatorname{cof}(A)_{ij}R_{ij}.
\tag{B.1}
$$

每个 cofactor 已使用除了行 `i`、列 `j` 以外的所有输入行列，次数为 `n−1`。要得到 permutation 单项式，`R_ij` 只能贡献其 `x_ij` 的线性项。记 $B_{ij}=[x_{ij}]R_{ij}$，以及 $D(W)=\det(W\odot X)$，便有

$$
\boxed{\pi_n\det(W\odot X+R)=D(W)+\partial_BD(W).}
\tag{B.2}
$$

这是原来源族在 `W` 处的函数值加一阶方向导数，亦即两项来源的 border 极限：

$$
D(W)+\partial_BD(W)
=\lim_{\varepsilon\to0}
\left[(1-1/\varepsilon)D(W)+(1/\varepsilon)D(W+\varepsilon B)\right].
\tag{B.3}
$$

原证书每项预算为 $N2^k$，秩次可加与闭性因此给出 $N2^{k+1}$ 的预算，不需要泛型权重。此推论说明一个任意多项式 rank-one 扰动在当前投影下只能沿原来源族的一个切向方向移动。

### B.2 多项式假设不能放宽成任意有理函数

令 $A=\operatorname{diag}(x_{11},\ldots,x_{nn})$，且只有

$$
R_{11}=\frac{\operatorname{per}_n(X)}{\prod_{i=2}^nx_{ii}}-x_{11}
$$

非零。这个有理矩阵的符号秩为 1，但

$$
\det(A+R)=\operatorname{per}_n(X).
\tag{B.4}
$$

例如 `n=6,k=2,d=1` 时，目标秩为 9，而主证书预算为 8，说明去掉多项式条件后的命题确实错误。失败位置恰在第 3.2 节：有理分母可以抵消好块已使用的行变量，非负次数论证不再成立。此反例本身也没有提供 permanent 算法，因为它已把 permanent 写进 `R_11` 的定义。

## 附录 C. 独立审计、精确复算与新颖性状态

主定理与 Grassmann 加强的独立审计在 [INDEPENDENT_SOURCE_AUDIT.md](INDEPENDENT_SOURCE_AUDIT.md)。该审计从直接 determinant 系数构造小实例，覆盖非连续列分组、零权重、三个余数类与两个扰动秩；记录在 [INDEPENDENT_SOURCE_AUDIT_CHECKS.json](INDEPENDENT_SOURCE_AUDIT_CHECKS.json)。有限域测试只用于捕捉错误，不能单独证明复数域上的秩上界。

本文件另附 [verify_expanded_source.py](verify_expanded_source.py)，记录在 [EXPANDED_SOURCE_VERIFICATION.json](EXPANDED_SOURCE_VERIFICATION.json)。它使用整数外代数运算验证 20 个 Wick 恒等式实例，对含零权重的 48 个排列系数比较直接 determinant 与 (A.11)，并对 `n=6,9,12` 的非连续列分组在有理数域精确计算矩阵秩，分别得到 `7,15,31`。后两者的 Grassmann 上界为 `16,32`，小于一般过滤上界 `20,48`。它也精确检查 $(\sum p_i^{3/2})^2=25/54$ 与二项式概率公式。这里没有把数值阈值当作证明。

本轮以 determinant sums、low-rank perturbations、Grassmann、read-k、rank-one 表示等关键词，核对了第 7 节列出的原始文献。没有找到直接陈述本文 `rD` 或 `rE` 联合交易的来源，但这不足以宣布首创。Grassmann/Wick、Cauchy–Binet、有限代数状态空间与矩阵秩技术本身都是经典工具；可供进一步检索和同行审查的是它们在此特定来源类、permutation 支持投影和完整系数误差下的具体组合结论。


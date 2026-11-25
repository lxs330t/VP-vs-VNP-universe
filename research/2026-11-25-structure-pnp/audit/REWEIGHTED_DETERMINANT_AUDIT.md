# 逐项重赋权行列式之和：独立审计、border 下界与全体系数范数的稳健推广

日期：2026-11-25。审计目标是寻找漏洞；没有预设原论证正确。

## 0. 审计结论

原提出的精确论证成立：若

\[
\operatorname{per}_n(X)=\sum_{t=1}^r c_t\det(W_t\odot X),
\qquad W_t\in\mathbb C^{n\times n},\quad c_t\in\mathbb C,
\tag{0.1}
\]

是独立变量上的多项式恒等式，则

\[
\boxed{r\ge\left\lceil(3/2)^{\lfloor n/3\rfloor}\right\rceil.}
\tag{0.2}
\]

这个下界也适用于 coefficientwise border 表示。没有发现标量系数、零权重、任意复权、跨项抵消或参数发散造成的漏洞。

原先给 block target 的稳健式

\[
r\ge(1-\delta^2)^3(27/25)^k
\]

也成立。**本轮独立审计进一步修复了 full normalized permanent 的固定误差问题：联合所有列分组而非只取一个块限制，可以建立一个全体系数空间上的等距矩阵映射。于是同一个稳健下界也适用于完整 \(\operatorname{per}_n/\sqrt{n!}\)，包括 \(n\equiv1,2\pmod3\)。** 完整证明见第 5–7 节。

这是明确受限模型中的自足初等证明，不依赖 O/A 的一般电路定理。新颖性不能提前定论：Pant–Singh 2026 年已有 signed-determinant 模型的指数下界；本报告逐项说明两种模型和证明的差别。

## 1. 模型、范数和量词

固定 \(n\) 个行标、\(n\) 个列标与 \(n^2\) 个独立变量 \(x_{ij}\)。令

\[
m_\sigma(X)=\prod_{i=1}^n x_{i,\sigma(i)},\qquad
V_n=\operatorname{span}_{\mathbb C}\{m_\sigma:\sigma\in S_n\}.
\]

在 \(V_n\) 中声明这些单项式正交归一。因此

\[
\left\|\sum_{\sigma\in S_n}a_\sigma m_\sigma\right\|_{\mathrm{coef},2}^2
=\sum_{\sigma\in S_n}|a_\sigma|^2,
\qquad p_n:=\frac{\operatorname{per}_n}{\sqrt{n!}},\quad\|p_n\|=1.
\tag{1.1}
\]

定义来源族

\[
\mathcal D_n=\{\det(W\odot X):W\in\mathbb C^{n\times n}\},\qquad
\mathcal S_{n,r}=\left\{\sum_{t=1}^rc_tD_t:D_t\in\mathcal D_n,c_t\in\mathbb C\right\}.
\]

零权重、零项和任意大小的常数均允许。\(W_t,c_t\) 可依赖 \(n\)，但不得依赖输入变量 \(X\)。令 \(\overline{\mathcal S_{n,r}}\) 表示系数空间中的闭包；下面的矩阵秩约束本身为 Zariski 闭条件，所以同时适用于通常的代数 border 闭包。

近似 border 数定义为

\[
\underline r_n^{(\delta)}(p_n)=\min\{r:\exists q\in\overline{\mathcal S_{n,r}},\ \|q-p_n\|_{\mathrm{coef},2}\le\delta\},
\quad0\le\delta<1.
\tag{1.2}
\]

近似对象 \(q\) 无须归一化。这个范数是多项式系数的 Hilbert 范数，不是对数值矩阵 \(X\) 的逐点相对误差，也不是 Boolean 判定错误概率。

## 2. 局部六系数证书

对 \(3\times3\) 的一个 reweighted determinant，按三个偶排列与三个奇排列依次记系数为

\[
a=(u_1,u_2,u_3,v_1,v_2,v_3).
\]

这里 \(v_j\) 已经含 determinant 中的负号。三个偶排列合起来恰覆盖九条边各一次，三个奇排列也如此。因此

\[
u_1u_2u_3=\prod_{i,j=1}^3w_{ij},\qquad
v_1v_2v_3=-\prod_{i,j=1}^3w_{ij}.
\tag{2.1}
\]

这在有零权时仍成立，不需要除以任何权重。

定义线性映射

\[
L(a)=\begin{pmatrix}
u_1&v_1&0\\
0&u_2&v_2\\
v_3&0&u_3
\end{pmatrix}.
\tag{2.2}
\]

由 (2.1)，

\[
\det L(a)=u_1u_2u_3+v_1v_2v_3=0,
\quad\operatorname{rank}L(a)\le2.
\tag{2.3}
\]

对 permanent 的六个系数全为 1，得到

\[
M=L(1,1,1,1,1,1)=
\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix},
\quad\det M=2,\quad\operatorname{rank}M=3.
\tag{2.4}
\]

\(L\) 将六个坐标放到六个不同的矩阵位置，故也是等距映射：

\[
\|L(a)\|_F=\|a\|_2.
\tag{2.5}
\]

标量 \(c\) 不引起问题：\(L(ca)=cL(a)\)，秩不会增加。局部 cubic 关系本身也是齐次的。

## 3. 最短的精确指数证明

先令 \(n=3k\)。将 \(X\) 限制为 \(k\) 个独立 \(3\times3\) 块的块对角矩阵 \(X_1\oplus\cdots\oplus X_k\)。则

\[
\operatorname{per}_n(X)\mapsto\prod_{b=1}^k\operatorname{per}_3(X_b),
\]

而每个来源保持精确乘积结构：

\[
\det(W_t\odot X)\mapsto\prod_{b=1}^k\det(W_{t,b}\odot X_b).
\tag{3.1}
\]

对块系数张量施加 \(L^{\otimes k}\)。目标矩阵是 \(M^{\otimes k}\)，秩为 \(3^k\)。每个来源映成 \(\bigotimes_bL(a_{t,b})\)，秩不超过 \(2^k\)。线性性和矩阵秩的次可加性给

\[
3^k\le r2^k.
\tag{3.2}
\]

对 \(n=3k+m\)，\(m\in\{0,1,2\}\)，将剩余块设为 \(I_m\)。该块在每个来源中只产生一个常数因子，可吸收入 \(c_t\)，所以同样得到 (0.2)。

精确部分事实上对任意特征不为 2 的域成立。特征 2 必须排除：此时 permanent 等于 determinant，且 (2.4) 的满秩目标失效。

## 4. 为什么 border 版本没有额外漏洞

固定 \(r,k\)，每个 \(r\) 项来源和在上述线性矩阵映射下都落入

\[
\{A:\operatorname{rank}A\le r2^k\}.
\]

该集合由 \((r2^k+1)\)-阶 minors 的消失定义，是闭集。因而任何系数收敛极限仍满足同一秩界。允许 \(c_t\) 或 \(W_t\) 的条目发散、允许不同项相互抵消、允许 Laurent 参数，都不会破坏这个闭条件。

这里不需要来源族本身闭，也不需要逐项都有有限极限。只要求总和趋向目标，正是 border 表示允许的情形。

## 5. 单块限制的误差缺陷确实存在

若以完整 \(p_n=\operatorname{per}_n/\sqrt{n!}\) 为归一化目标，单个固定块对角限制只保留 \(6^k\) 个系数（剩余单位块设值），其目标范数为

\[
\alpha_n=\sqrt{6^k/n!}.
\]

从完整目标的误差 \(\delta\) 限制后，再把块目标归一化，误差上界可能被放大为 \(\delta/\alpha_n\)。固定 \(\delta>0\) 时，这个界不能控制在 1 以下。

因此“单块证明的稳健结果直接适用于完整 permanent 的固定相对系数误差”是一个真实漏洞。下面的联合映射修复它；不能省去这一步。

## 6. 联合全部列分组：一个全系数等距共同来源

写 \(n=3k+m\)，\(m\in\{0,1,2\}\)。固定行分组

\[
R_b=\{3b-2,3b-1,3b\}\quad(1\le b\le k),
\qquad R_* =\{3k+1,\ldots,n\}.
\]

若 \(m=0\)，省略 \(R_*\)。遍历所有有序列分割

\[
\Pi=(C_1,\ldots,C_k,C_*),\qquad
|C_b|=3,\quad|C_*|=m.
\]

每个集合内部按升序排列。分割数量为

\[
N=\frac{n!}{6^k m!}.
\tag{6.1}
\]

### 6.1 每个排列系数恰进入一个分组

排列 \(\sigma\) 唯一确定 \(C_b=\sigma(R_b)\) 和 \(C_*=\sigma(R_*)\)。因此

\[
V_n=\bigoplus_{\Pi} V_\Pi,
\quad V_\Pi\simeq(\mathbb C^6)^{\otimes k}\otimes\mathbb C^{m!}
\tag{6.2}
\]

是关于系数内积的正交直和，每个分量有 \(6^k m!\) 个坐标。

对 \(\mathbb C^{m!}\) 使用简单的 row-vector 映射 \(J_m:v\mapsto v^{\mathsf T}\in\mathbb C^{1\times m!}\)。它等距且秩至多为 1；对 \(m=0\) 约定 \(m!=1\)。

对每个 \(V_\Pi\) 使用 \(L^{\otimes k}\otimes J_m\)，再将所有结果放入矩形块对角矩阵，定义

\[
\Phi_n:V_n\longrightarrow
\mathbb C^{(N3^k)\times(N3^k m!)}.
\tag{6.3}
\]

由正交分组和局部等距性，

\[
\boxed{\|\Phi_n(f)\|_F=\|f\|_{\mathrm{coef},2}.}
\tag{6.4}
\]

虽然矩阵维数很大，但这是一个明确的线性证书。证明该受限表示下界不要求证书维数为 \(\operatorname{poly}(n)\)。

### 6.2 所有来源使用同一个映射、同一份预算

固定 \(\Pi\)，令 \(\tau_\Pi\) 为按 \(C_1,\ldots,C_k,C_*\) 内部升序连接得到的列排列。每个属于 \(\Pi\) 的排列可唯一写为列重排 \(\tau_\Pi\) 后接各块的局部排列，因此全局 determinant 符号等于

\[
\epsilon_\Pi\prod_b\operatorname{sgn}(\sigma_b)\,
\operatorname{sgn}(\sigma_*),\qquad\epsilon_\Pi=\operatorname{sgn}(\tau_\Pi).
\]

故 \(\det(W\odot X)\) 的 \(\Pi\)-系数张量是

\[
\epsilon_\Pi\left(\bigotimes_{b=1}^k a(W[R_b,C_b])\right)
\otimes a_*(W[R_*,C_*]).
\tag{6.5}
\]

相应矩阵块秩不超过 \(2^k\)，末尾 row vector 不增加秩。全部 \(N\) 个块相加，得到对**所有**复权矩阵同时成立的

\[
\operatorname{rank}\Phi_n(\det(W\odot X))\le N2^k.
\tag{6.6}
\]

因此若 \(q\in\overline{\mathcal S_{n,r}}\)，则

\[
\operatorname{rank}\Phi_n(q)\le rN2^k.
\tag{6.7}
\]

\(\Phi_n\) 不依赖 \(W\)、来源编号或所选表示；它在分析任何来源之前就固定。这一点正是所需的共同预算性质。

### 6.3 完整归一化目标的谱

令

\[
B=M/\sqrt6,\qquad e_m=(1,\ldots,1)/\sqrt{m!}\in\mathbb C^{1\times m!}.
\]

\(BB^*\) 的三个特征值是

\[
p=(2/3,1/6,1/6).
\tag{6.8}
\]

完整目标 \(p_n\) 的每个块为

\[
\frac1{\sqrt N}B^{\otimes k}\otimes e_m.
\tag{6.9}
\]

因此 \(\Phi_n(p_n)\Phi_n(p_n)^*\) 的非零谱是 \(p^{\otimes k}/N\)，重复 \(N\) 次。总迹为 1，目标秩为 \(N3^k\)。与 (6.7) 对比也再次给出精确下界 (0.2)。

## 7. 全 normalized permanent 的固定误差 border 下界

**定理。** 对所有 \(n\ge1\)，令 \(k=\lfloor n/3\rfloor\)。对所有 \(0\le\delta<1\)，

\[
\boxed{\underline r_n^{(\delta)}(p_n)
\ge\left\lceil(1-\delta^2)^3(27/25)^k\right\rceil.}
\tag{7.1}
\]

**证明。** 取任意 \(q\in\overline{\mathcal S_{n,r}}\)，满足 \(\|q-p_n\|\le\delta\)。令

\[
T=\Phi_n(p_n),\quad A=\Phi_n(q),\quad R=\operatorname{rank}A.
\]

由等距性，\(\|T-A\|_F\le\delta\)。令 \(\lambda_j\) 为 \(TT^*\) 按降序排列的特征值。Eckart–Young 不等式给

\[
1-\delta^2\le\sum_{j=1}^R\lambda_j.
\tag{7.2}
\]

若 \(R\) 超过目标秩，右侧按补零理解，结论仍有效。Hölder 不等式（\(\alpha=3/2\)）给

\[
\sum_{j=1}^R\lambda_j
\le R^{1/3}\left(\sum_j\lambda_j^{3/2}\right)^{2/3}.
\]

而由 (6.8)–(6.9)，

\[
\sum_j\lambda_j^{3/2}
=N^{-1/2}\left((2/3)^{3/2}+2(1/6)^{3/2}\right)^k
=N^{-1/2}\left(\frac5{3\sqrt6}\right)^k.
\]

立方并整理得到

\[
R\ge N(1-\delta^2)^3(54/25)^k.
\tag{7.3}
\]

结合 \(R\le rN2^k\)，\(N\) 完全抵消，得到 (7.1)。证毕。

这里对 \(q\) 已直接使用闭包中的秩界，不需要在取 border 极限时重新分配误差，也不需要预先控制各项常数。

### 7.1 可选的更强渐近底数

同一证明对任意固定 \(\alpha>1\) 给出

\[
\underline r_n^{(\delta)}(p_n)
\ge(1-\delta^2)^{\alpha/(\alpha-1)}
\left[\frac1{2\left((2/3)^\alpha+2(1/6)^\alpha\right)^{1/(\alpha-1)}}\right]^k.
\tag{7.4}
\]

对固定 \(\delta<1\)，先令 \(n\to\infty\)，再令 \(\alpha\downarrow1\)，得到每个三行块的渐近指数率至少

\[
H(2/3,1/6,1/6)-\log2
=\log3-\frac43\log2.
\]

也就是：对任意 \(1<\beta<3/2^{4/3}\approx1.19055\)，存在仅依赖 \(\delta,\beta\) 的正数 \(C_{\delta,\beta}\)，使

\[
\underline r_n^{(\delta)}(p_n)\ge C_{\delta,\beta}\beta^k.
\]

不能把 (7.4) 中 \(\alpha\) 直接代为 1，并忽略误差常数的极限。显式的 (7.1) 没有这个问题，适合作为主陈述。\(\delta=0\) 时，精确/border 的 \((3/2)^k\) 下界更强。

## 8. 反向检验：局部秩恰为 2，且宽模型确实更宽

令

\[
S=\begin{pmatrix}1&1&1\\1&-1&1\\1&1&-1\end{pmatrix},
\qquad E=\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}.
\]

直接展开可得

\[
\det(S\odot X)=\operatorname{per}_3(X)-2x_{11}x_{23}x_{32},
\qquad\det(E\odot X)=-x_{11}x_{23}x_{32}.
\]

所以

\[
\boxed{\operatorname{per}_3(X)=\det(S\odot X)-2\det(E\odot X).}
\tag{8.1}
\]

局部下界 2 是精确的；事实上只需 \(\{-1,0,1\}\) 权重。对 block target \(P_k=\prod_b\operatorname{per}_3(X_b)\)，展开 (8.1) 给出 \(2^k\) 项表示，与本报告下界合成

\[
(3/2)^k\le\underline r(P_k)\le r(P_k)\le2^k.
\tag{8.2}
\]

若坚持所有权重非零，也有显式复数公式。取 \(\omega^3=1,\omega\ne1\)，令

\[
W_\omega=\begin{pmatrix}1&1&1\\1&\omega^2&\omega\\1&\omega&\omega^2\end{pmatrix}.
\]

偶排列的乘积权全为 \(\omega\)，奇排列全为 \(\omega^2\)，因此

\[
\operatorname{per}_3(X)=\frac{\det X+2\det(W_\omega\odot X)}{\omega-\omega^2}.
\tag{8.3}
\]

这也检查了“任意权重”并非签号模型的一种无害改写。

## 9. 文献先例与新颖性边界

**最接近的已检索文献：** Priyanshu Pant and Ranveer Singh, *Exponential Lower Bounds for the Pfaffian Number of Graphs*, arXiv:2605.21077v3，2026-09-12 修订。其 Theorem 1.2 和 Theorem 3.3 研究 \(W_t\in\{\pm1\}^{n\times n}\)，给出 \((8/3)^{\lfloor n/3\rfloor}\) 的下界。证明利用 \(3\times3\) sign 输入上的非零支持计数，然后用块对角结构放大。[原文 HTML](https://arxiv.org/html/2605.21077v3)，[PDF](https://arxiv.org/pdf/2605.21077)。

| 项目 | Pant–Singh 的已检索结果 | 本报告所审计的论证 |
|---|---|---|
| 条目变换 | 只能乘 \(\pm1\) | 可乘任意复常数，包括 0 |
| 同阶矩阵和固定变量位置 | 是 | 是 |
| 局部证书 | sign 输入上的支持大小 | 六系数 cubic 关系的线性矩阵化 |
| 放大 | 独立 \(3\times3\) 块 | 张量秩放大；近似时再联合所有列分组 |
| 精确下界底数/三行块 | \(8/3\) | \(3/2\)，适用于更宽来源族 |
| 本报告固定系数范数误差 | 此处未从该文获得 | 完整目标的 (7.1) |

**两点不应算作我们的增量。** 虽然该文写实系数 \(c_t\)，其支持计数证明同样允许复系数。又因为固定 \(n\) 的 signing 集合有限，\(r\) 项 signed 表示是有限个线性子空间之并，已经闭合，所以 signed 模型的 border 等于 exact。

**真正需要新的论证的是任意条目权重。** 支持计数不能直接搬过来：令 \(W\) 的对角元为 3，其余为 1，则对每个 \(3\times3\) sign matrix \(Z\)，

\[
|\det(W\odot Z)|\ge27-3\cdot3-2=16>0.
\]

所以一个这样的来源已在全部 512 个 sign 输入上非零。并且 (8.2) 表明 \((8/3)^k\) 甚至不可能在允许零权的 block 模型中成立，因为其精确上界已经是 \(2^k\)。

本轮检索覆盖 “sum of determinants”“weighted/reweighted determinants”“additive determinant complexity”“Pfaffian number”“torus orbit/secant”等词，并阅读上述最接近原文。未发现完全同一任意复权、border、全体系数误差陈述的已发表先例；**这不构成全球首创性证明**。应表述为“本轮建立并独立审计的受限模型推广，已有 signed-model 前例，优先权待进一步核对”。

## 10. 已审查的漏洞和模型限制

1. **奇排列负号是否少算？** 没有。三个奇排列系数的乘积含 \((-1)^3=-1\)，这正是 (2.1) 的加号关系来源。
2. **非线性 cubic 能否直接拿来约束求和？** 不能，本证明没有这么做。先将 cubic 写成线性矩阵 \(L(a)\) 的 determinant，再用矩阵秩的次可加性处理求和。
3. **逐块放大是否偷偷假设最优表示分块？** 没有。每个来源最初允许任意完整 \(W_t\)；固定变量限制后，determinant 本身必然分块。联合列分组版本也只用来源系数的精确分解 (6.5)。
4. **来源能否各选不同有利分组而逃掉？** 不能。\(\Phi_n\) 对所有列分组同时收费，并对所有来源固定不变。共同因子 \(N\) 同时出现在来源上界和目标谱下界中。
5. **非一致和任意精度是否破坏结论？** 不会。本模型已经免费允许任意复权，且证明为存在性下界，不要求来源可有效构造。
6. **border 是否允许发散抵消？** 允许；闭 rank minors 处理总和极限，不需要限制单项。
7. **固定误差是否保留？** 单一块限制会失败；第 6 节的全空间等距映射正是不可省略的修复。
8. **是否允许任意 affine-linear determinant 或更大矩阵？** 不允许。增加行列、复制变量、把不同变量混合到某一条目、增加常数项，都可能破坏 (3.1)/(6.5)，不在本结论范围内。
9. **是否只是对某个输入矩阵成立？** 不是，必须为独立变量上的多项式恒等式。对单个数值矩阵讨论此式会丢失证明所用系数约束。
10. **是否给出 VP≠VNP 或 P≠NP？** 不给出。\(P_k=\prod_b\operatorname{per}_3(X_b)\) 本身就可用 \(O(k)\) 个算术门计算，却同样满足本模型中的指数表示下界。

## 11. 与本项目方法的实际联系

这次推广在一个窄而完整的来源宇宙里补上了过去常缺的一步：**给所有合法来源构造同一个载体和同一个预算，再对目标建立不匹配的下界。** 局部关系 \(u_1u_2u_3+v_1v_2v_3=0\) 被提升为线性矩阵秩约束，令任意加权来源都可控；联合列分组则保证范数不被选择一个有利局部而损失。

它能作为我们“共同来源与局部响应”思路的一个成功受限示例，也能给出精确的失败边界：一旦来源允许任意 affine entries 或便宜编码，当前秩上界不再有证明。不能用“来源应当仍然低秩”替代这个缺失定理。

## 12. 精确复核记录

[verify_reweighted_determinants.py](verify_reweighted_determinants.py) 已运行通过，使用 SymPy 精确算术验证：

- 九个符号权重的 cubic 恒等式与 \(\det L=0\)；
- \(L\) 的六维等距性，目标的精确谱 \((2/3,1/6,1/6)\)，Hölder moment 的平方 \(25/54\)；
- (8.1) 的实权/零权公式和 (8.3) 的全非零复权公式；
- 六阶 Leibniz 展开的全部 720 个排列系数在块限制下的因子化；
- \(n=4\)：4 个列分组，全部 24 个坐标等距嵌入，来源/目标总秩为 8/12；
- \(n=5\)：10 个列分组，全部 120 个坐标等距嵌入，来源/目标总秩为 20/30；
- \(n=6\)：20 个列分组，全部 720 个坐标等距嵌入，来源/目标总秩为 80/180；
- 每个组的目标精确奇异值平方分布；
- diagonal-3 权重在全部 512 个 sign 输入上非零，最小绝对值为 16。

有限计算用于发现符号、索引与余数处理错误；全称结果来自上面的解析证明，而不是由这些有限例子外推。


# 任意复权行列式和的指数项数下界

**日期：2026 年 11 月 25 日。** 本文记录本轮独立推导的受限模型结论及完整证明。结论不依赖 O/A；全球文献首创性尚未确认，不构成 VP/VNP 或 P/NP 的一般电路下界。


这一节是在上述研究和技能独立使用之后继续推进得到的。它把“符号阻碍消元”变成了对**所有允许的复权来源**有效的秩证书。证明本身不依赖 O/A 的一般电路下界。

## 1 模型与定理

定义

\[
r_n=\min\left\{r:
\operatorname{per}_n(X)=\sum_{t=1}^r c_t\det(W_t\odot X),
\quad c_t\in\mathbb C,\ W_t\in\mathbb C^{n\times n}\right\}.
\]

\(\odot\) 表示逐项乘法。权重任意、允许为零；每个 determinant 与输入同阶，每个矩阵位置只缩放对应的那个变量。没有增加矩阵阶数、混合不同输入变量或引入辅助变量。允许系数极限的最小项数记为 \(\underline r_n\)。

**定理 4。** 对所有 \(n\ge3\)，

\[
\boxed{r_n\ge\underline r_n\ge
\left\lceil(3/2)^{\lfloor n/3\rfloor}\right\rceil.}
\]

这里的 border 是固定 \(n\) 下，多项式系数空间中至多 \(r\) 项表示的闭包。来源权重和外部系数可以随退化参数变化、甚至发散，只要总多项式收敛。

## 2 三阶局部证书

按三个偶排列、三个奇排列排列六个 permutation-monomial 系数，写成

\[
a=(u_1,u_2,u_3,v_1,v_2,v_3).
\]

对 \(\det(W\odot X)\)，每个偶排列系数是三个权重的乘积，每个奇排列系数多一个负号。把三个偶排列的权重乘在一起，九个位置各出现一次；奇排列也一样。因此

\[
u_1u_2u_3+v_1v_2v_3=0.
\]

这个关系来自经典的三阶 Birkhoff toric cubic；符号翻转把通常的减号改成加号。[S12] 接着把它实现为一个**对系数线性的矩阵**：

\[
\mathcal L(a)=
\begin{pmatrix}
u_1&v_1&0\\
0&u_2&v_2\\
v_3&0&u_3
\end{pmatrix}.
\]

于是每个允许的 determinant 来源都满足

\[
\det\mathcal L(a)=0,
\qquad\operatorname{rank}\mathcal L(a)\le2.
\]

而 \(\operatorname{per}_3\) 的六个系数全为 1，给出

\[
M=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix},
\qquad\det M=2,\quad\operatorname{rank}M=3.
\]

外部系数 \(c_t\) 不改变这个秩上界。这里没有假定权重为实数、非零或 \(\pm1\)。

## 3 块限制与张量放大

令 \(k=\lfloor n/3\rfloor\)，把 \(X\) 限制为 \(k\) 个独立 \(3\times3\) 块和剩余的单位矩阵块组成的块对角矩阵。目标变为

\[
B_k=\prod_{j=1}^k\operatorname{per}_3(X_j).
\]

每个允许的来源变为一个标量乘以

\[
\prod_{j=1}^k\det(W_{t,j}\odot X_j).
\]

将这些多项式的块系数视为 \((\mathbb C^6)^{\otimes k}\) 中的向量，并施加线性映射 \(\mathcal L^{\otimes k}\)。目标矩阵为 \(M^{\otimes k}\)，秩为 \(3^k\)；每个来源矩阵的秩至多 \(2^k\)。因此

\[
3^k\le\sum_{t=1}^r\operatorname{rank}(\text{第 }t\text{ 个来源})
\le r2^k.
\]

这给出精确下界。秩不超过 \(r2^k\) 的矩阵集合由 minors 的消失定义，是闭集；线性映射与系数极限相容。因此相同下界保留到 border 情形。证毕。

## 4 固定误差版本：通过联合列分组保留完整范数

先看块目标 \(B_k\)。\(\mathcal L\) 将六个系数放到六个互异矩阵位置，是 Frobenius 等距。归一化目标 \(M/\sqrt6\) 的奇异值平方为

\[
p=(2/3,1/6,1/6),
\qquad\left(\sum_i p_i^{3/2}\right)^2=25/54.
\]

最优低秩近似与 Hölder 不等式可给出 \((1-\delta^2)^3(27/25)^k\) 的项数下界。但单一块限制不能直接保留完整 permanent 的相对系数误差，因为它只取出很小一部分排列。这是一次真实的中间缺口。

可以用**联合所有列分组**修复。写 \(n=3k+m\)，\(m\in\{0,1,2\}\)。固定行集合分成 \(k\) 个三元组及一个大小为 \(m\) 的余数组，枚举所有相同尺寸的有序列分组 \(\Pi\)，数量为

\[
N=\frac{n!}{6^k m!}.
\]

每个排列唯一确定一组 \(\Pi\)，故全部 \(n!\) 个排列系数被正交分成 \(N\) 组，每组维数 \(6^k m!\)。在每组上施加 \(\mathcal L^{\otimes k}\)，把余数的 \(m!\) 个系数放进一个行向量，再对 \(\Pi\) 取矩阵直和。所得线性映射从完整排列系数的 Euclidean 空间到 Frobenius 矩阵空间是等距。

每个合法 determinant 在每一组内的系数，都等于一个固定整体符号乘以局部 determinant 系数的张量积。因此单个来源的总矩阵秩至多 \(N2^k\)。归一化的完整 \(\operatorname{per}_n/\sqrt{n!}\) 则具有奇异值平方谱：\(p^{\otimes k}/N\)，重复 \(N\) 次。

**定理 5。** 在完整多项式的单项式系数 Euclidean 范数下，若一个至多 \(r\) 项的合法表达式、或其 border 极限 \(Q\)，满足

\[
\|Q-\operatorname{per}_n\|_2
\le\delta\,\|\operatorname{per}_n\|_2,
\qquad 0\le\delta<1,
\]

则

\[
\boxed{r\ge(1-\delta^2)^3
(27/25)^{\lfloor n/3\rfloor}.}
\]

**证明。** 映射后的近似矩阵秩 \(R\le rN2^k\)。最优低秩近似要求其所能捕获的目标谱质量至少为 \(1-\delta^2\)。Hölder 指数取 \(3/2\)，得到

\[
(1-\delta^2)^3
\le R\,N^{-1}(25/54)^k.
\]

故 \(R\ge N(1-\delta^2)^3(54/25)^k\)。与来源上界比较，\(N\) 抵消，即得定理。秩条件闭性同样处理 border。证毕。

这里的误差是**完整系数向量**的相对 Euclidean 误差，不是输入矩阵取值上的逐点误差，也不是最终整数计数的加性误差。固定 \(\delta<1\) 时，这仍是指数下界；精确情况下定理 4 的底数更强。

## 5 为什么它有研究价值，又为什么仍不解决 VP/VNP 或 P/NP

本轮在一个明确受限类里同时闭合了两端：**每个允许来源的秩至多 \(2^k\)，目标秩等于 \(3^k\)**。任意复权、跨项相消和退化极限都没有逃出这个证书。这正是我们旧方法中一直重视、但在一般来源类上未能完成的“全部来源统一上界”。

同时，\(B_k\) 自身有 \(O(k)\) 大小的算术电路：每个三阶 permanent 是常数大小，再把 \(k\) 个结果相乘。它在上述 determinant-sum 表示中却需要指数项。这给出模型边界的精确说明：**指数项数限制了“展成同阶、逐项重赋权 determinant 之和”，没有限制一般电路的乘法与共享计算。** 允许更大矩阵、一般线性代换或其他中间表示后，本证明的来源秩上界尚未成立。

对一般线性代换，甚至已有明确反例：单个行列式

\[
G(X)=\det\operatorname{diag}\left(\sum_jx_{1j},\sum_jx_{2j},\sum_jx_{3j}\right)
\]

在六个排列单项式上的系数全为 1，故 \(\mathcal L(G)\) 的秩已为 3。它还含有别的单项式，所以 \(G\ne\operatorname{per}_3\)，但当前证书看不见这些额外部分。因此不能免费把“提取目标单项式系数”当成对一般简单来源仍保持低秩的操作。

## 6 文献比较与首创性状态

Pant–Singh 的 2026 年论文已对符号权重 \(W_t\in\{\pm1\}^{n\times n}\) 给出更强的 \((8/3)^{\lfloor n/3\rfloor}\) 下界，其证明采用符号测试点上的支撑计数和块放大。[S11] 本节的块放大方向与该已有工作相关，应明确引用；本节采用较弱底数，但允许任意复权并保留 border 与固定系数误差版本。

其论文虽然把外部系数写为实数，支撑计数证明本身同样允许复数外部系数；固定阶数的符号字典有限，固定项数的表示集合也是闭的。因此“外部系数复化”或“符号模型的 border”本身不应被列作我们的增量。真正改变的是内部权重的连续取值范围，以及在该范围上的完整系数误差控制。

两个模型不能混同。在三阶情形，令 \(\omega\) 为原始三次单位根，\(W_\omega\) 的对角元为 \(\omega\)、其余为 1。直接按偶奇排列分组可得

\[
\operatorname{per}_3(X)
=\frac{-1-\omega}{1-\omega}\det X
+\frac{2}{1-\omega}\det(W_\omega\odot X).
\]

因此复权模型 \(r_3=2\)，而上述符号模型至少需要 3 项。符号测试点方法也无法原样推广：取权重对角为 3、非对角为 1，所有符号测试矩阵经重赋权后都严格对角占优，其 determinant 从不为零。

有限的定向检索找到了经典 toric cubic、符号权重的指数先例和相关 Pfaffian-number 工作，尚未找到与本节**任意复权线性秩证书及其 tensor 放大完全相同**的已发表陈述。正确标注是：**本轮独立推导、证明可完整复核、全球首创性待进一步核查。** 不能将“本轮未找到”写成“首次证明”。


## 参考来源

[S11] Priyanshu Pant, Ranveer Singh, Exponential Lower Bounds for the Pfaffian Number of Graphs, arXiv:2605.21077v3, Theorem 3.3. <https://arxiv.org/pdf/2605.21077v3>

[S12] Christian Haase, Andreas Paffenholz, Gröbner Bases for Transportation Polytopes, arXiv:math/0607194. <https://arxiv.org/abs/math/0607194>

符号验证脚本与完整研究报告另附。一般定理依赖本文的解析证明，有限计算只用于检查系数、符号、归一化和实现。

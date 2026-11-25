# 从局部响应到秩资源：两个可以单独核查的新推论

日期：2026-11-25。起点：`history/20261124/RESEARCH_NOTE.md` 第 9 节。

本文给出两项本轮补充：

1. 将给定因子坐标的低秩算法提升为**任意有小电路描述的有界秩多项式矩阵族**的精确算法，给出增长秩的完整组合预算；
2. 将已有局部响应下界转换成一个有明确模型的**保响应压缩的秩资源下界**。

第一项完全不依赖 OpenAI 的新下界。第二项是“局部响应下界成立”的严格推论：以新版欧氏价格定理（本包称外部定理 G）为前提，本包 `LOCAL_JET_THEOREM` 给出所用的显式阶数下界；这里没有独立认证该外部定理。复制插值的一致性归约在本项目 11 月 4 日的材料中已经存在；不能把昨天对它的重新展开作为首次发现。

本笔记不主张以下低秩方法具有文献上的首次性。固定秩永久式算法、占据数系数法、在非奇异常数点展开以消去除法，均有成熟的理论背景。这里新增的是这些方法针对本项目局部 jet 问题的精确组合、增长参数预算，以及它们约束什么压缩模型。

## 1. 模型和已知占据数公式

底域为 $\mathbb C$，电路允许任意常数与共享，只有加法和乘法门。本文把输入准备成本明确计入：若一个多输出电路有 $T_{\rm arith}$ 个算术门，并实际使用 $n_*$ 个不同参数输入，则设 $T=T_{\rm arith}+n_*$。如果原来的大小约定已经计入输入门，可直接用原电路大小作为 $T$ 的上界。未使用的形式变量不计。记
$$
R_{N,h}(Y)=\sum_{\substack{I,J\subseteq[N]\\ |I|=|J|=h}}
\operatorname{PER}Y[I,J],\qquad 1\le h\le N.
$$
若 $Y=UV^{\mathsf T}$，其中 $U,V\in\mathbb C^{N\times r}$，定义
$$
a_\alpha(U)=[t^\alpha]\prod_{i=1}^N\left(1+\sum_{b=1}^rU_{ib}t_b\right).
$$
旧记录中的公式为
$$
R_{N,h}(UV^{\mathsf T})=
\sum_{|\alpha|=h}\alpha!\,a_\alpha(U)a_\alpha(V).
\tag{1}
$$
保存所有 $|\alpha|\le h$ 的状态，状态总数恰为
$$
\boxed{B(h,r)=\binom{h+r}{r}.}
\tag{2}
$$
逐行递推
$$
a^{(i)}_\alpha=a^{(i-1)}_\alpha+
\sum_{b:\alpha_b>0}U_{ib}a^{(i-1)}_{\alpha-e_b}
$$
给出 $O(NrB(h,r))$ 次环运算。此算法是一个任意交换系数环上的多项式恒等式，所以也可在截断幂级数环内运行。

## 2. 定理一：不必先给出因子坐标

### 2.1 精确陈述

设 $P(x)$ 是 $N\times N$ 多项式矩阵，其全部条目由共享电路给出，按上述约定的规模为 $T$，总次数均不超过 $\delta\ge1$。令 $1\le h\le N$、$0\le r\le N$，并假设
$$
\operatorname{rank}_{\mathbb C(x)}P(x)\le r\le N.
\tag{3}
$$
等价地，全部 $(r+1)$ 阶子式恒为零。则存在绝对常数 $C$，使
$$
\boxed{
L\bigl(R_{N,h}(P(x))\bigr)
\le C(\delta h+1)^2
\left(T+Nr\binom{h+r}{r}+1\right).
}
\tag{4}
$$
这里不要求事先给出 $P=UV^{\mathsf T}$，也不要求整个矩阵族共享固定的行空间或列空间。

若 $r=0$，则 $P\equiv0$，所有 $h\ge1$ 的响应都为零，可直接用一个常数电路；式 (4) 仍有效，其中 $B(h,0)=1$。若另行允许 $h=0$，则约定 $R_{N,0}=1$，直接输出常数即可，无须使用 pivot 算法。本文其余非平凡预算均取 $h\ge1$。

这是非一致电路存在性结论：可以选择一个合适的常数点及一个非零子式。它没有声称对任意黑盒输入都提供确定性的、自动寻找这个点的算法。

### 2.2 沿参数空间中的直线取截断

令实际 generic rank 为 $s\le r$。若 $s=0$，结论直接成立。否则选大小为 $s$ 的行列集合 $I,J$，使 $\det P[I,J](x)$ 不恒为零，再选常数点 $a$ 使
$$
\det P[I,J](a)\ne0.
$$
令
$$
K=\delta h,\qquad x(z)=a+z(x-a),\qquad
\mathcal A=\mathbb C[x][z]/(z^{K+1}).
\tag{5}
$$
关键是平移发生在**同一个矩阵族的参数 $x$** 中：$P(x(z))$ 的所有 $(s+1)$ 阶子式仍恒为零。这里没有假设任意两张秩不超过 $s$ 的矩阵相加后仍有秩不超过 $s$。

记
$$
C(z)=P[I,J](x(z)).
$$
其常数项 $C(0)=P[I,J](a)$ 是可逆常数矩阵，所以 $C(z)$ 在 $\mathcal A$ 上可逆。写
$$
C(z)=\sum_{j=0}^KC_jz^j,\qquad
C(z)^{-1}=\sum_{j=0}^KQ_jz^j,
$$
则
$$
Q_0=C_0^{-1},\qquad
Q_n=-C_0^{-1}\sum_{j=1}^nC_jQ_{n-j}.
\tag{6}
$$
式中唯一需要取逆的是常数矩阵 $C_0$，其条目可作为允许的域常数使用。没有变量分母留在最终电路中。

### 2.3 Schur 补恒等式给出截断因子

令
$$
U(z)=P[:,J](x(z)),\qquad
V(z)^{\mathsf T}=C(z)^{-1}P[I,:](x(z)).
$$
全部 $(s+1)$ 阶子式恒零、且 $C(z)$ 可逆，意味着 Schur 补恒零。因此
$$
\boxed{P(x(z))=U(z)V(z)^{\mathsf T}\quad\text{在 }\mathcal A\text{ 中成立}.}
\tag{7}
$$
把式 (1) 的占据数动态规划放到 $\mathcal A$ 中运行，得到
$$
R_{N,h}(P(x(z)))\pmod{z^{K+1}}.
$$
但这个多项式关于 $z$ 的真实次数至多 $\delta h=K$，所以截断已经保留全部信息。将得到的所有 $z$ 系数相加，也就是令 $z=1$，恰好得到
$$
R_{N,h}(P(a+(x-a)))=R_{N,h}(P(x)).
\tag{8}
$$
结果是对整个参数空间的多项式恒等式，包括最后的 $P[I,J](x)$ 恰好奇异的参数点。算法中的可逆点只用于选择展开中心。

这里的“令 $z=1$”只作用于已经恢复的、次数不超过 $K$ 的唯一代表多项式；它不是在商环 $\mathcal A$ 上定义一个 $z\mapsto1$ 的环同态。先证明真实输出次数不超过 $K$，才能进行这一步恢复。

### 2.4 门数核算

长度为 $K+1$ 的截断序列用朴素卷积实现，每个环乘法需要 $O((K+1)^2)$ 个标量门。

- 将实际使用的输入准备成 $a_i+z(x_i-a_i)$：$O(n_*)$ 个标量门，已由 $T$ 覆盖；
- 构造 $P(x(z))$：$O((K+1)^2T)$，即使原电路中间次数很高，截断环运算也保持正确；
- 矩阵逆递推：$O((K+1)^2s^3)$；
- 形成两个矩阵因子：$O((K+1)^2Ns^2)$；
- 占据数动态规划：$O((K+1)^2NsB(h,s))$。

由于 $s\le N$、$B(h,s)\ge s+1$，中间两项被最后一项吸收。再用 $s\le r$ 的单调性，得到 (4)。

对 $h=1$，占据数只有 $0,e_1,\ldots,e_s$，式 (1) 退化为
$$
R_{N,1}(UV^{\mathsf T})=\sum_{b=1}^s\left(\sum_iU_{ib}\right)\left(\sum_jV_{jb}\right),
$$
与所有矩阵条目求和一致；上述吸收预算仍然有效。

### 2.5 Laurent 常数的边界版本

同一构造可以在 $K_\varepsilon=\mathbb C((\varepsilon))$ 上进行。这里要求 $P\in K_\varepsilon[x]^{N\times N}$ 的全部条目关于 $x$ 的次数本身不超过 $\delta$，且秩条件在 $K_\varepsilon(x)$ 上成立。**仅知道 $\varepsilon^0$ 极限的次数或秩不够**；更高 $\varepsilon$ 阶中若隐藏了高次数或更高秩部分，必须另行计价处理。

也可以选择与 $\varepsilon$ 无关的复常数展开点。具体地，一个非零 pivot 行列式是有限 $x$-支撑的 Laurent 系数多项式。取其系数中最低的 $\varepsilon$ 赋值 $\nu$，写作
$$
\det P[I,J](x)=\varepsilon^\nu\bigl(d_\nu(x)+\varepsilon d_{\nu+1}(x)+\cdots\bigr),
\qquad 0\ne d_\nu\in\mathbb C[x].
$$
选 $a\in\mathbb C^{n_*}$ 使 $d_\nu(a)\ne0$，则 $P[I,J](a)$ 在 $K_\varepsilon$ 上可逆。这不是任意常数点，而是一个非空 Zariski 开集中的点。其逆矩阵的条目可带 Laurent 极点，属于本模型允许的常数。

全部后续恒等式在同一个 $\varepsilon$ 下精确成立，不需要截断 $\varepsilon$，也不引入第二个极限。最后输出正则及取常数项的条件仍由所研究的边界表示满足；中间对象允许存在被最终消去的极点。

### 2.6 一条真正关于局部完成的推论

设 $\mathcal V\subseteq\mathbb C^{N\times N}$ 是一个矩阵线性空间，且 $\max_{Y\in\mathcal V}\operatorname{rank}Y\le r$。取线性基参数化 $L:\mathbb C^m\to\mathcal V$，$m\le N^2$，并取线性左逆 $\pi$，使 $\pi\circ L=\mathrm{id}$。

由 (4)，$F(x)=R_{N,h}(L(x))$ 有 $\operatorname{poly}(N,h)B(h,r)$ 大小电路。定义整个矩阵空间上的多项式
$$
Q(Y)=(N-h)!\,F(\pi(Y-J_N)).
\tag{9}
$$
因为 $F$ 为 $h$ 次齐次，
$$
[z^h]Q(J_N+zL(x))=(N-h)!R_{N,h}(L(x)).
$$
它匹配永久式在 $J_N$ 沿整个 $\mathcal V$ 的第 $h$ 阶响应。$\pi$ 只增加多项式开销。因此，低秩方向空间上的可计算性不依赖用户额外提供某个特殊的因子坐标。

## 3. 增长秩：精确状态预算给出的三种范围

占据数状态数的精确判据为
$$
\boxed{\log_2 B(h,r)=O(\log N).}
\tag{10}
$$
若 $T,\delta,h,r$ 均为 $N^{O(1)}$，该条件保证 (4) 是关于 $N$ 的多项式。注意，这只是本构造保证可计算的条件；不是某个多项式实际复杂度的必要条件。下表取 $r\ge1$；$r=0$ 时响应为零，单独处理。

设 $t=\log_2N$、$h=\lceil t^A\rceil$，其中 $A>0$ 固定。对任意正整数 $h,r$，
$$
\begin{aligned}
\max\left\{r\log_2(1+h/r),h\log_2(1+r/h)\right\}
&\le\log_2\binom{h+r}{r},\\
\log_2\binom{h+r}{r}
&\le\min\left\{r\log_2(e(1+h/r)),h\log_2(e(1+r/h))\right\}.
\end{aligned}
\tag{11}
$$
它们给出以下**状态预算的等价分类**：

| 固定的响应阶指数 | $B(h,r)=N^{O(1)}$ 当且仅当 | 可计算性所允许的增长秩 |
|---|---|---|
| $0<A<1$ | $\log_2(r+1)=O(t^{1-A})$ | $r\le2^{O((\log N)^{1-A})}$ |
| $A=1$ | $r=O(t)$ | $r=O(\log N)$ |
| $A>1$ | $r=O(t/\log t)$ | $r=O(\log N/\log\log N)$ |

例如，$h\asymp\sqrt{\log N}$ 时，可计算区间允许
$$
r=2^{O(\sqrt{\log N})},
\tag{12}
$$
远超常数秩或多对数秩。

证明分类不需要 Stirling 的误差控制，隐含常数可依赖固定的 $A$。若 $A<1$ 且 $r\ge h$，(11) 将 $\log B=O(t)$ 等价地化为 $\log(1+r/h)=O(t^{1-A})$；再用 $\log h=O(\log t)=o(t^{1-A})$，得到表中条件。若 $r<h$，状态数自动满足 $\log B\le2h=o(t)$，且表中条件也自动成立。若 $A=1$，(11) 直接给出 $\log(1+r/h)=O(1)$，等价于 $r=O(t)$；反向用 $B\le2^{h+r}$。若 $A>1$，$r\ge t$ 会由单调性使 $\log B\ge\lfloor t\rfloor\log(1+h/\lfloor t\rfloor)=\Omega(t\log t)$，所以预算成立时最终有 $r<t$。再用 $\log(1+h/r)\ge(A-1)\log t$，便得 $r=O(t/\log t)$。反向对这一范围使用 $\log B\le r\log(e(1+h/r))\le r\log(e(1+h))=O(t)$。所有取整均只改变固定常数。

也可用熵形式记录精确预算：
$$
\log_2B(h,r)
=(h+r)H_2\!\left(\frac r{h+r}\right)+O(\log(h+r+1)).
\tag{13}
$$
其中 $H_2$ 是二元熵。这个数量衡量的是需要保持的占据数坐标总量。

## 4. 定理二：保留困难响应的压缩必须保留足够的秩

这一节先把下界作为显式前提，避免把来源审计与内部推论混在一起。

### 4.1 要排除的具体压缩模型

设目标为 $F_N(Y)=R_{N,H_N}(Y)$，并假设已有
$$
\log_2\underline L(F_N)\ge b_N,\qquad b_N/\log N\longrightarrow\infty.
\tag{14}
$$
考虑以下一类精确或形式边界表示：

- 用多项式数量的矩阵族 $P_{j,N}(Y)$ 作为预处理结果；其边长、共享构造电路、条目次数均为 $N^{O(1)}$；
- 每个矩阵族的 generic rank 不超过 $r_N$；
- 读取的响应是 $R_{M_j,k_j}(P_{j,N}(Y))$，其中 $k_j\le H_N$；
- 一个大小 $N^{O(1)}$ 的普通算术电路组合这些响应与原始输入，输出 $F_N$。

预处理是直接由原始输入描述的多项式族；这里不把未计价的其他 oracle 隐藏在预处理中。在边界版本中，所有构造用共同的 Laurent 参数，秩条件在该 Laurent 系数字段上成立，最终输出的常数项为 $F_N$。

### 4.2 必要预算

把定理一代入每个响应调用，再合成解码电路，得到
$$
\underline L(F_N)\le N^{C_0}\binom{H_N+r_N}{r_N}
\tag{15}
$$
其中 $C_0$ 是该表示族的固定常数。因此
$$
\boxed{
\log_2\binom{H_N+r_N}{r_N}
\ge b_N-C_0\log_2N.
}
\tag{16}
$$
这是一个关于**全部响应的高效保真表示**的必要条件，不是说每张高秩矩阵都困难。

### 4.3 具体的秩下界

以新版欧氏价格外部定理 G 为前提，本包 `LOCAL_JET_THEOREM` 给出
$$
H_N=\lceil\sqrt{\log_2N}\rceil,\qquad
b_N\ge c(\log_2N)^{5/4},
\tag{17}
$$
则由 (11)、(16)，
$$
H_N\log_2\left(e\left(1+\frac{r_N}{H_N}\right)\right)
\ge\tfrac c2(\log_2N)^{5/4}
$$
对全部充分大 $N$ 成立，从而
$$
\boxed{r_N\ge2^{\Omega((\log N)^{3/4})}.}
\tag{18}
$$

这比“固定秩不能保留困难响应”具体得多：即使容许多项式规模的辅助维度、预处理和多次响应调用，若要精确保留上述全部独立方向的 jet，压缩后的最大 generic rank 仍必须至少达到 (18)。

式 (12) 是一类输入族的可计算保证，式 (18) 是表示全部困难响应所需的必要资源，两者是不同命题。这里没有证明一个紧的秩相变，也没有构造达到 (18) 的压缩方案。

这里的依赖是“新版 G 外部定理 $\Rightarrow$ 本包 `LOCAL_JET_THEOREM` 的 (3)，即本文 (17) $\Rightarrow$ 秩障碍 (18)”。本包对 G 的接口和内部推论作了核查，但没有独立认证 G 的完整外部证明。如果只使用昨天的旧版本及其“存在某个固定 $A$”结论，则应保留一般式 (16)，不能直接代入 $A=1/2$。

若只考虑给定因子 $P_j=U_jV_j^{\mathsf T}$ 且因子由小电路给出，则不需要预处理条目次数的多项式限制：直接运行 (1) 即可。若因子没有给出，(4) 的除法消去成本依赖 $\delta H_N$，所以条目次数条件不能删除。

## 5. 一个最小的精确核查

考虑不是固定行列空间参数化的简单例子
$$
P(x,y,w)=\begin{pmatrix}
0&x&y\\-x&0&w\\-y&-w&0
\end{pmatrix}.
$$
它的 generic rank 为 $2$。取 $a=(1,0,0)$，前两行列为 pivot，沿参数路径
$(x,y,w)\mapsto(1+z(x-1),zy,zw)$ 在 $z^3=0$ 环内构造逆。直接符号展开与截断因子计算均给出
$$
R_{3,2}(P)=
-w^2+2wx-2wy-x^2-2xy-y^2.
\tag{19}
$$
核查脚本直接实现式 (6) 的截断逆递推和式 (1) 的占据数动态规划，并与独立枚举所有匹配比较；同时核查零秩、零阶、$h=1$、次数大于一的参数族以及带 Laurent 极点但输出正则的例子。上述 skew 例子的最终恒等式在 $x=0$ 的奇异 pivot 参数点也成立。具体测试范围见同目录 `verify_rank_space.py`。这些检查仅用于捕捉展开中心、边界情形和恢复步骤的错误；一般结论来自第 2 节证明。

## 6. 与既有文献的关系及可主张的范围

**低秩永久式已有基础。** Barvinok 的 *Two Algorithmic Results for the Traveling Salesman Problem* (1996) 已给出固定秩矩阵永久式的多项式算法。Arvind、Chatterjee、Datta、Mukhopadhyay 的 FSTTCS 2018 论文在任意域上给出 $n^{O(r)}$ 的 rank-$r$ permanent 算法，并明确回顾了 Barvinok 的结果。因此不能把“低秩使永久式易算”作为本项目首次发现。

- 一手论文：[Univariate Ideal Membership Parameterized by Rank, Degree, and Number of Generators](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2018.7)。
- Barvinok 原文 DOI：[10.1287/moor.21.1.65](https://doi.org/10.1287/moor.21.1.65)。

本轮区别在于保留第 $h$ 阶响应，而非把整个 $N$ 次永久式作为输出；因而预算中出现 $\binom{h+r}{r}$，可以在 $h\ll N$ 时容许远大于常数的增长秩。无因子输入的版本由非奇异点的截断除法消去补齐。

**参数化代数复杂性已有体系。** Bläser–Engels (IPEC 2019) 定义 VFPT、VW[t] 及对应归约，并证明参数化 clique family 的 VW[1]-完备性；还研究了与永久式有关但参数化行为不同的多项式。我们应将 rook response 的阶数 $h$、方向秩 $r$、宿主维数 $N$ 与这些模型对齐，而非再以计数复杂性的 #W[1] 结论代替复数算术电路证明。

- 一手论文：[Parameterized Valiant's Classes](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.IPEC.2019.3)。

**合适的 GitHub 定位。** 可以将此笔记作为“本项目的精确参数推论与可复用证明接口”，给出完整证明、核验脚本和来源说明。是否有全新文献贡献，仍需进一步比对低秩部分永久式、rook polynomial 和参数化算术电路方面的文献；本轮检索不足以排除等价表述已存在。

## 7. 对原始大问题的实际意义与不能倒推的结论

这里最直接的研究接口是：**在声称一个低维模型保留全部目标响应前，先计算它保留的占据数状态数，并核算把原始输入送入该模型的成本。**

对于用户此前的 folding / 降维路线，第 4 节排除的是一个精确代数模型：多项式规模预处理、低秩 jet oracle、多项式规模解码，而且保留全部形式方向响应。它不能直接排除针对某些态、某些可观测量、平均误差或算符范数误差的压缩。那些任务需要另行给出误差到目标响应的稳定性定理。

对于量子计算，$\binom{h+r-1}{h}$ 是 $h$ 个玻色子占据 $r$ 个模式的对称幂维数，截断到全部 $0,\ldots,h$ 阶后得到 $\binom{h+r}{r}$。这给出一个精确的有限模式模拟预算。但这里的矩阵秩是方向矩阵/预处理矩阵的秩；未经映射证明，不能把它认作物理密度矩阵秩、纠缠熵或环境最小维度。

以下结论仍不能从本文倒推：

- exact / formal-border 算术下界不自动给逆多项式加法精度的量子函数优势；归一化、输入可制备性、信号幅度和近似鲁棒性尚未建立；
- 不能据此推出 P$\ne$NP、BQP$\ne$BPP 或因数分解不在 P；
- 不能据此推出 QPCP、常数谱隙或 LOCC 蒸馏的目标极值；这些命题需要把其算子结构实际接入本文的形式响应与误差模型；
- (16) 的秩下界针对有效表示整个困难响应的模型，不是对任意低秩方向的困难性定理，也不是“超过预算阈值就必然困难”。

若要把这项接口推进到量子优势，一个具体而尚未证明的下一步是：构造可高效制备且规范化良好的物理输入族，使保留目标可观测量到 $1/\operatorname{poly}(N)$ 的精度，能稳定恢复本文困难响应到相应精度。现有 exact 恒等式本身没有提供这条误差桥。

## 8. 统一响应阶数带来的进一步推论

`LOCAL_JET_THEOREM.md` 的统一式 (U) 对 $H_0\le H\le N/2$ 给出 $\log_2\underline L(R_{N,H})\ge cx\sqrt{\min\{H,x/\sqrt{\log x}\}}-Cx$，$x=\log_2N$。本节仍以该结论所依赖的新版 G 定理为外部前提。

如果 $H(N)\to\infty$ 且 $H\le x/\sqrt{\log x}$，上面的必要预算与 $\log_2\binom{H+r}{r}\le H\log_2(e(1+r/H))$ 给出

$$\log_2r\ge\Omega(x/\sqrt H).$$

于是 $H=\lceil\log_2\log_2N\rceil$ 时有

$$r\ge2^{\Omega(\log N/\sqrt{\log\log N})}.$$

减去的 $O(x)$ 在 $H\to\infty$ 时被 $cx\sqrt H$ 吸收；由于 $x/\sqrt H\to\infty$，从 $\log(e(1+r/H))$ 得到上述 $\log r$ 下界也不丢失主阶。这仍然不是任意高秩输入的困难性结论，不改变第4节对预处理 degree、完整 Laurent rank 与解码预算的要求。

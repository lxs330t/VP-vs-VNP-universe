# P vs NP 第二轮：共享载体、全局读取与来源稳定性

**研究日期：2026 年 11 月 25 日。项目：VP vs VNP universe。**

**本轮完成了两个表示下界、一条直接连接 SAT 的判定归约，以及一个有明确读取成本的共享表示闭包。P vs NP 尚未解决。** 本文的数学结论不依赖 O/A 或 RH/GRH 证明的正确性；外部工作提供研究动机、可迁移机制及应当准确注明的已有工具。

前序报告把困难定位在“局部化简之后，能否在同一个表示里继续组合并恢复答案”。本轮沿此继续，实际建立了：

- 任意多项式低秩扰动下，行列式来源项数与扰动秩之间的统一下界。
- 在逐行线性共享通道模型中，借助已知 determinant apolar algebra，降低全部通道的联合读取预算。
- 一个局部非负秩至多二、生成器易算、指定系数正性恰好编码 SAT 的接口。
- 共同左右字典下的精确读取算法，以及非负字典下的参数化判定算法。

完整一般证明、独立审计、反例和复算脚本均在本目录。本文说明这些结果如何连接、何处属于已有理论、何处是本轮具体增量，以及仍然欠缺的普适性步骤。

## 1. 结果及归属一览

| 对象 | 本轮闭合的内容 | 应采用的定位 |
|---|---|---|
| 任意多项式、符号秩不超过 $d$ 的扰动 | $rD_{k,d}\ge3^k$，含支持投影、border 与完整系数误差 | 本轮独立来源稳定性证明；全球首创性未建立 |
| 逐行线性共享通道 | $rE_{k,d}\ge3^k$，全局只付一次代数长度 | 已知 apolar 代数与本项目证书的具体结合 |
| 局部非负秩至多二的指定系数 | 正性 NP-complete；完整 SAT 构造及精确重数 | 经典匹配/单项式检测机制的精确接口 |
| 共同有理字典 | 双占据数状态、乘法闭包、精确读取 | 已知低秩算法体系的显式重建 |
| 显式非负共同字典 | 有限支撑类型及固定维 ILP，判定 FPT | 现有算法工具的参数化组合 |
| RH 结构迁移 | 共同目标与混合矩；识别“张成”与“交集”缺口 | 定向研读与已验证反例；没有重跑完整 Lean |
| 一般 Boolean 计算 | 尚无覆盖所有算法的模拟或不变量 | P vs NP 的核心缺口仍在 |

这里的“本轮独立证明”描述我们实际完成的工作，不表示文献中从未出现相同结论。详细归属见第 8 节。

## 2. 从 Alpöge–Claude 的 RH 工作中实际学到了什么

### 2.1 先固定来源与证据层级

本轮定位到作者原始声明、社区维护库和 MIT/Waterloo 核验记录。[1–4] 代码研读固定在原始提交：

40e56bab026552e089d7afcfeff08d2defb9c005。

已读原入口、目标命题、工具链，以及与共同目标空间相关的 StatementFrameF、StatementFR 等声明；同时定向阅读 Rubinstein 的 265 页 v2 指南相关章节。没有通读约 1700 万行代码，也没有在本机重新执行整个 Lean 工程。固定文件、摘要与阅读范围见 RH_SOURCE_AND_TRANSFER.md。

公开核验记录报告完整编译、kernel 重放、独立 kernel 与命题匹配已有通过记录；五个主定理的公理依赖列为 Lean 的标准三项。其范围为 RH 和 Dirichlet L 函数的 GRH。[2–4] 另一方面，人类可读 v2 指南仍把核心不等式归结为十三项尚待在该指南中完整展开的前提。[5] **解释文稿的这十三项前提，不能被描述成正式 Lean 主定理有十三个未证明公理。**

### 2.2 可以迁移的是一套有预算的数学动作

本轮提炼出四步：

1. 把不同局部构造送入同一个目标空间。
2. 证明该共同空间中的配对，确实就是原问题要求控制的量。
3. 保留不同构造之间的混合项，不能只控制每个对角块。
4. 将每次提升的收益与总损失放在同一份预算中。

例如对映射 $B_w:V_w\to H$，令

$$
Q=\sum_wB_wB_w^\dagger.
$$

当 $Q\ne0$ 时，初等线性代数给出

$$
\operatorname{tr}Q^2
=\sum_{w,w'}\|B_w^\dagger B_{w'}\|_{\mathrm{HS}}^2,
\qquad
\dim\sum_w\operatorname{im}B_w
\ge \frac{(\operatorname{tr}Q)^2}{\operatorname{tr}Q^2}.
$$

关键量包含交叉 Gram 块。局部像不必两两正交，其维数之和甚至可以大于目标空间维数。

作者的发现时间线还显示，迭代提升必须同时控制范数、分母和像空间。[1] 指南中的示意预算含 $x/m+m$ 等项，平衡后出现平方根。[5] 这种参数平衡是可核算的数学来源；不能仅凭不同工作都出现平方根，便断言其常数来自同一个费米物理机制。

### 2.3 本项目对这套动作的实际使用

本轮有两项正面实现：

- 所有来源都进入同一个固定系数映射 $\Phi_n$，不再为每个来源分别挑选无法比较的测试。
- 共享通道先放入同一个有限维代数，所有块在其中组合，最后施加一次全局线性读取。

它们完成了“共同对象、组合规则、读取代价”的闭合。在 Boolean 侧，我们又构造了共同选择空间，但发现目标需要的是同一选择的交集，而 frame 本身控制联合像的张成。第 7 节给出精确反例。

## 3. 主定理：任意多项式低秩扰动仍受统一约束

### 3.1 来源模型与全部量词

令 $X=(x_{ij})$ 是 $n^2$ 个独立变量，写 $n=3k+m$，$m\in\{0,1,2\}$。考虑

$$
F_t(X)=\det(W_t\odot X+R_t(X)),
$$

其中

$$
W_t\in\mathbb C^{n\times n},\qquad
R_t\in\operatorname{Mat}_n(\mathbb C[X]),\qquad
\operatorname{rank}_{\mathbb C(X)}R_t\le d_t.
$$

这里各 $d_t$ 为非负整数。允许 $R_t$ 非齐次、依赖所有输入变量、含任意高次项。这里的符号秩是结构限制，**不代表计算 $R_t$ 的成本低**。权重可以为零或任意复数，不同项可以抵消。

令 $\pi_n$ 只保留排列单项式

$$
m_\sigma=\prod_i x_{i,\sigma(i)}.
$$

定义

$$
D_{k,d}=\sum_{j=0}^{\min(d,k)}\binom kj2^{k-j}.
$$

**定理 A。** 若

$$
\pi_n\left(\sum_{t=1}^r c_tF_t\right)=\operatorname{per}_n,
\qquad c_t\in\mathbb C,
$$

则

$$
\boxed{\sum_{t=1}^rD_{k,d_t}\ge3^k.}
$$

若每项 $d_t\le d$，得到

$$
\boxed{rD_{k,d}\ge3^k.}
$$

结论也适用于有限维排列系数收敛意义下的 border 表示：各项或参数不必分别收敛。

这是对上一轮 $d=0$ 的实际扩展。来源可以有额外单项式，也可以跨项相消；只要求总和在指定支持上匹配，所以下界覆盖的条件甚至弱于完整多项式恒等式。

### 3.2 完整证明的核心

三行三列块有六个排列系数。把三个偶排列系数记为 $u_i$，三个奇排列的实际有符号系数记为 $v_i$，构造

$$
L=\begin{pmatrix}
u_1&v_1&0\\
0&u_2&v_2\\
v_3&0&u_3
\end{pmatrix}.
$$

对任意复权 determinant，这些系数满足

$$
u_1u_2u_3+v_1v_2v_3=0,
$$

故 $\operatorname{rank}L\le2$。对 permanent，六个系数全为 1，所得矩阵秩为 3。

固定行三元组和对应列分组，将非块变量置零。把 determinant 按哪些物理行取自 $R$ 展开。使用超过 $d$ 个扰动行的项为零，因为这些行在函数域上线性相关。

每个非零项至多触及 $d$ 个三行块。未触及块通过 Laplace 展开分出原来的 determinant 因子。剩余因子即使依赖好块变量，排列系数投影也会消掉这种依赖：每个好输入行已经使用了一次变量，再使用便超出目标的行次数 1；多项式没有负次数可以抵消它。

对同一来源和分组，所有未触及块共享固定的二维列空间 $V_b$。取

$$
\mathbb C^3=V_b\oplus T_b,\qquad \dim T_b=1.
$$

全部扰动项进入同一过滤空间

$$
\bigoplus_{\substack{J\subseteq[k]\\|J|\le d}}
\left(\bigotimes_{j\in J}T_j\otimes
\bigotimes_{j\notin J}V_j\right),
$$

其维数正是 $D_{k,d}$。目标秩为 $3^k$，秩的次可加性给出定理。不同来源不需要共享同一组 $V_b$。

余数行放入一个单行系数映射，不增加上述左侧空间维数。border 由固定秩上界集合的闭性得到。所有细节见 EXPANDED_SOURCE_CERTIFICATE.md 第 2–4 节及独立审计。

### 3.3 参数含义

有精确的概率表达：

$$
\frac{D_{k,d}}{3^k}
=\Pr\{\operatorname{Bin}(k,1/3)\le d\}.
$$

因而：

- $d=0$ 恢复 $r\ge(3/2)^k$。
- $d=o(n)$ 时，$r\ge\exp(k\log(3/2)-o(k))$。
- 多项式项数 $r\le n^B$ 必须满足
  $$
  d\ge k/3-\sqrt{(k/2)\log r}
  =n/9-O(\sqrt{n\log n}).
  $$
- $r=1$ 时，本证书要求 $d\ge k$。
- $d\ge k$ 时这个证书不再给出项数分离；这不证明表示存在。

这使“增加少量低秩耦合能否绕开旧下界”成为有明确数值答案的问题。

## 4. 共享通道的加强：一次全局读取

### 4.1 更有结构的来源

进一步要求

$$
R=U(X)V,\qquad
U_{ia}(X)=\sum_j u_{ij,a}x_{ij},\qquad
V\in\mathbb C^{d\times n}.
$$

即 $U$ 的物理行只线性依赖对应输入行，$V$ 为常数。设

$$
E_{k,d}
=\min\left\{D_{k,d},\,2^k\binom{2d}{d}\right\}.
$$

**定理 B。** 在此子模型中，定理 A 的 $D$ 全部可以换成 $E$：

$$
\boxed{rE_{k,d}\ge3^k.}
$$

### 4.2 为什么成本可以只支付一次

引入全部相互反对易的 $\alpha_1,\ldots,\alpha_d,\beta_1,\ldots,\beta_d$，取平衡偶次子代数

$$
\mathcal B_d
=\bigoplus_{q=0}^d
\operatorname{span}\{\alpha_I\beta_J:|I|=|J|=q\}.
$$

它交换，且

$$
\dim\mathcal B_d=\sum_q\binom dq^2=\binom{2d}{d}.
$$

设

$$
Z_{ij}=
\left(\sum_a u_{ij,a}\alpha_a\right)
\left(\sum_bV_{bj}\beta_b\right),
\quad
\ell(\alpha_I\beta_J)=(-1)^{q(q-1)/2}\mathbf1_{I=J}.
$$

逐系数 Cauchy–Binet/Wick 计算给出

$$
\boxed{
\pi_n\det(W\odot X+UV)
=\ell\!\left(\det((W+Z)\odot X)\right).
}
$$

三行块的 cubic 在交换代数中仍成立。对一般权重，用一个具有非零常数项的可逆 pivot，可建立真正的内维 2 因子分解。不能在含零因子的代数上仅凭 determinant 为零就宣布“秩为 2”。零权重再由闭性处理。

所有块张量化后，内维为 $2^k$。若有限维代数 $A$ 的维数为 $b$，则对内维 $s$ 的代数矩阵分解有

$$
\operatorname{rank}_{\mathbb C}\ell(PQ)\le bs.
$$

证明是将 $P$ 按 $A$ 的基展开后拼接矩阵。读取只付一次 $b$，因此获得

$$
2^k\binom{2d}{d}.
$$

这里的物理图像有准确数学内容：外代数记录共享通道的排他性，平衡偶次部分保留交换乘法，全局泛函统一恢复系数。它不构成一般费米模拟成本与 Boolean 算法成本的等价。

### 4.3 一个可见的改进

取 $k=4,d=1$。一般过滤预算为

$$
D_{4,1}=16+4\cdot8=48,
$$

共享通道预算为

$$
2^4\binom21=32.
$$

所以精确表示的项数分别至少为 $\lceil81/48\rceil=2$ 与 $\lceil81/32\rceil=3$。一个有理数精确来源实例的实际证书秩为 31。

对固定 $d$，新成本 $\binom{2d}{d}$ 与 $k$ 无关；若逐块独立支付通道成本，就会丢掉这种全局共享带来的收益。

另一个已闭合特例不需要逐行结构。记 $D(W):=\det(W\odot X)$，以 $\partial_B$ 表示对权矩阵 $W$ 的方向导数。任意多项式 rank-one 扰动在排列投影下都是

$$
\pi_n\det(W\odot X+R)=D(W)+\partial_BD(W),
\qquad B_{ij}=[x_{ij}]R_{ij}.
$$

右侧是两个原来源的 border 极限，故也有 $2^{k+1}$ 预算。一般 $d>1$ 的 Grassmann 强化尚未推广到任意全局多项式扰动。

### 4.4 apolar 识别与新颖性纠正

重新分级后，

$$
\mathcal B_d\simeq
\mathbb C[t_{ij}]/\operatorname{Ann}(\det_d),
\qquad t_{ij}\mapsto\alpha_i\beta_j.
$$

其 Hilbert 函数、长度和二次生成元是 Shafiei 已有结果；外代数与 apolar/minor 方法之间的联系已有 Brand 的专门研究。[6–7]

因此应把本轮增量放在**具体来源编码、同一个证书、全局一次读取及其联合参数公式**。我们没有发现一种新的 Grassmann 代数。

还有一条防止过度压缩的精确事实：虽然 $\ell$ 在此基上只有 $2^d$ 个非零位置，乘法配对 $(a,b)\mapsto\ell(ab)$ 的秩却是 $\binom{2d}{d}$。不能仅据泛函支撑稀疏，把通用读取成本降成 $2^d$。对实际来源访问的特殊子空间继续压缩，仍是开放方向。

## 5. 误差、退化与必要边界

### 5.1 误差使用全部系数，而非一个局部切片

遍历所有列分组，建立共同块对角映射 $\Phi_n$。它在排列系数空间上等距，并与全系数投影组成收缩。对归一化 permanent，平方奇异值由

$$
p=(2/3,1/6,1/6)
$$

的 $k$ 重乘积分布给出，并按分组归一化重复。

若

$$
\|Q-\operatorname{per}_n\|_{\mathrm{coef},2}
\le\delta\sqrt{n!},\qquad0\le\delta<1,
$$

则

$$
\boxed{
rD_{k,d}\ge(1-\delta^2)^3(54/25)^k.
}
$$

逐行共享通道模型中可将 $D$ 换成 $E$。任意 $t>0$ 还有

$$
rD_{k,d}\ge
(1-\delta^2)^{(1+t)/t}
\left(\sum_i p_i^{1+t}\right)^{-k/t}.
$$

这来自低秩逼近与 Hölder 不等式，不把某个局部块上的小误差冒充完整系数误差。固定误差、$d=o(n)$ 时仍给指数项数下界。

### 5.2 有理函数版本确实错误

多项式条件承担了关键作用。令

$$
A=\operatorname{diag}(x_{11},\ldots,x_{nn}),\qquad
R_{11}=\frac{\operatorname{per}_n(X)}
{\prod_{i=2}^n x_{ii}}-x_{11},
$$

其余 $R_{ij}=0$。虽然符号秩为 1，却有 $\det(A+R)=\operatorname{per}_n$。有理分母能抵消已经使用的输入行次数，主证明的投影消元遂失效。这个表达已将 permanent 放进 $R$，不提供计算 permanent 的算法。

### 5.3 表示下界的适用范围

要求完整多项式恒等式时，经典 Mignon–Ressayre 一般 determinant complexity 下界，对单个线性 determinant 已经比本轮的某些单项推论更强。它不能直接排除仅排列支持投影等于 permanent 的单项来源。[11] 本轮值得研究的是多项求和、结构化扰动秩、支持投影、border 和误差的联合交易。

更关键的是，$\prod_b\operatorname{per}_3(X_b)$ 有线性规模算术电路，却在旧来源模型中有指数项数成本。受限表示成本可以很大，而共享计算很容易。一般电路到低预算来源的转换，必须另行证明。

## 6. 一个直接连接 SAT 的 Boolean 接口

### 6.1 容易生成的对象与困难读取

输入 $q$ 个 $q\times q$ 有理矩阵，定义

$$
\Lambda(A_1,\ldots,A_q)=
[y_1\cdots y_qz_1\cdots z_q]
\prod_{i=1}^q y^\top A_i z.
$$

对非负输入，$\Lambda>0$ 等价于从每个因子选一个正项，使所有 $y$ 索引与 $z$ 索引各出现一次。它要求同一个选择同时完成两侧匹配。

必须区分三个边界：

| 非负输入的限制 | 正性判定 |
|---|---|
| 每个矩阵秩至多一 | 两次二分匹配，可解 |
| 每个因子至多两个非零单项式 | 冲突 2-SAT，可解 |
| 两项因子与多项秩一因子混合，局部秩均至多二 | NP-complete |

第三行不与前两行矛盾：多项秩一因子可以提供多于两个选择。非负性也不可省略；有符号输入中合法贡献可能互相抵消。

### 6.2 已闭合的 SAT 构造

对有 $m$ 个三文字子句的 3-CNF，按出现位置计 $L=3m$，取 $q=6m$。每个出现位置有两个 $z$ token，分别表示真、假。变量的所有出现位置通过一个循环连接，每个变量因子只有两个双线性单项式。

目标满系数要求每个循环位置恰被使用一次，从而强迫同一变量的各出现位置取同一个真值。每个子句使用一个秩一因子，只能选择未被变量步骤消耗的真文字 token。余下 $2m$ 个 token 由 $2m$ 个秩一填充因子匹配。

全部局部矩阵为 0–1，显式非负秩不超过二。若只对实际出现的变量遍历赋值 $a$，并令 $s_c(a)$ 为第 $c$ 个子句中真文字的出现次数，则

$$
\boxed{
\Lambda(F)=(2m)!\sum_a\prod_{c=1}^m s_c(a).
}
$$

重复文字仍按位置分别计数；未出现变量已删去。于是

$$
\boxed{F\text{ 可满足}\iff\Lambda(F)>0.}
$$

这是决策接口，已经避开“0–1 permanent 非零性只是二分匹配”这一旧漏洞。但它是 SAT 的精确重述与结构限制，不是 SAT 下界。

把因子放进 $2\times2$ 反对称块，可得

$$
\operatorname{Pf}\bigoplus_i
\begin{pmatrix}0&Q_i\\-Q_i&0\end{pmatrix}
=\prod_iQ_i.
$$

所以易求值的 Pfaffian 生成器也能有包含 SAT 的指定系数读取。计算生成器和读出特定系数是不同任务。相关匹配与单项式检测机制已有 Karp、Chen–Fu 等工作，本轮给出针对双线性局部秩及精确重数的完整实现。[8]

### 6.3 一套真正能连续合并的正面模板

假设所有矩阵显式共享左右字典：

$$
A_i=UC_iV^\top,\quad
U\in\mathbb Q^{q\times a},\quad
V\in\mathbb Q^{q\times b}.
$$

令

$$
G(t,w)=\prod_i(t^\top C_iw)
=\sum_{\alpha,\beta}G_{\alpha\beta}t^\alpha w^\beta,
$$

并令 $U_\alpha,V_\beta$ 分别是

$$
\prod_j\sum_\nu U_{j\nu}t_\nu,\qquad
\prod_j\sum_\mu V_{j\mu}w_\mu
$$

的系数。则

$$
\boxed{
\Lambda=\sum_{\alpha,\beta}
G_{\alpha\beta}\,\alpha!\beta!\,U_\alpha V_\beta.
}
$$

处理 $j$ 个因子，只需

$$
S_j=\binom{j+a-1}{a-1}\binom{j+b-1}{b-1}
$$

个双占据数状态。乘入新因子最多更新 $ab$ 个状态；两个子块直接卷积，仍留在同一字典中。总成本

$$
O(qabS_q)
$$

次有理数算术，固定 $a,b$ 时位复杂度也为多项式。特别地 $a=b=2$ 给出 $O(q^3)$ 次算术。该类可解性属于已有低秩多项式取余算法体系；本轮明确了闭包、阶乘读取和实际状态成本。[9]

若 $U,V,C_i$ 全非负且显式给出，还能按其支撑分型。类型总数仅依赖 $a,b$，每个允许类型三元组配置一个整数边数，三组边际要求各类型顶点恰被用完。至多 $2^{ab+a+b}$ 个整数变量。可行整数计数与真正完美匹配等价，调用固定维 ILP 得到

$$
f(a,b)\operatorname{poly}(\text{输入位长})
$$

的正性判定。[10] 这是判定 FPT；不声称精确计数也有相同参数依赖，也不把寻找非负共同分解的成本省略。

## 7. RH 的 frame 为什么还不能直接解决这里的 SAT

对局部非负分解

$$
Q_i=\sum_\nu(u_{i\nu}\cdot y)(v_{i\nu}\cdot z)
$$

展开，有

$$
\Lambda=\sum_\sigma
\operatorname{per}(U_\sigma)\operatorname{per}(V_\sigma).
$$

在共同选择空间上定义两个对角投影 $P_y,P_z$，分别标记同一个 $\sigma$ 是否允许两侧完美匹配。于是

$$
\Lambda>0\iff\operatorname{tr}(P_yP_z)>0.
$$

现在取

$$
Q_1=y_1z_1+y_2z_2,\qquad
Q_2=y_1z_2+y_2z_1.
$$

按四种选择顺序，有

$$
P_y=\operatorname{diag}(0,1,1,0),\quad
P_z=\operatorname{diag}(1,0,0,1).
$$

因此

$$
\boxed{P_y+P_z=I_4,\qquad P_yP_z=0.}
$$

联合像覆盖全部空间，frame 条件达到理想值，仍没有一个同时满足两侧的选择。下一步要控制的是产品重叠或保留同步信息的混合矩。

在 Boolean Fourier 表示中，同一问题写为

$$
\mathbb E[ab]
=\mathbb E[a]\mathbb E[b]
+\sum_{S\ne\varnothing}\widehat a(S)\widehat b(S).
$$

本例的非平凡项恰好抵消常数项。即使原始系数非负，谱中的相关项也不能丢掉。这将“共享是否足够”的问题压缩成了一个可直接检验的相容性要求。

我们还证明了另一条边界：任何忠实表示整个 Boolean 代数

$$
K[x_1,\ldots,x_n]/(x_i^2-x_i)
$$

的有限维幺代数同态，载体维数至少 $2^n$。自然有限差分提升只是对真值表对角表示作固定共轭。这个标准代数事实排除一种无条件小维忠实表示，仍不排除符号压缩、按输入自适应表示或一般算法。

## 8. 新颖性与重要性的判断

### 8.1 最有希望独立成文的内容

**任意多项式低秩扰动的 $rD$ 下界，以及逐行共享通道的 $rE$ 强化。** 两者有完整量词、明确模型、短核心证明、border 与误差稳定性、必要边界反例和独立审计。

定向检索没有找到完全相同的联合参数陈述，但不能据此宣布全球首创。适合继续以“受限来源稳定性定理”接受同行审阅，并补充更系统的相关工作比较。

### 8.2 已有结果的重建与组合

Shafiei 已给 determinant apolar algebra 的长度与生成元，Brand 已研究 exterior/apolar 的联系。[6–7] Chen–Fu 已展示两个各自可解的单项式检测类混合后出现 NP-completeness；低秩字典读取也属于已知算法体系。[8–9] 非负类型 ILP 使用现有 Lenstra–Kannan 算法。[10]

这些部分对本项目有价值，因为它们修补了之前模糊的接口和成本记账。价值应落在精确结合与可用性上，不能改写为原创了这些已有机制。

### 8.3 不能省略的直接近邻

Pant–Singh 已有只翻转条目符号的 determinant-sum 指数下界；该来源类较小，不能自动推广到任意复权及低秩扰动。[12]

Orzel–Srinivasan–Tavenas–Yehudayoff 研究把同一 Boolean 变量的多个出现位置同时消去后，恢复原表示族的成本。[13] 其结论包括

$$
\alpha_{\mathrm{per}}(2)\le3,\qquad
\alpha_{\mathrm{det}}(2)
=\underline\alpha_{\mathrm{det}}(2)=\infty.
$$

这已经系统刻画局部消去与全局表示闭合之间的差异。这里的两处出现位置共享同一个 Boolean 值，是两项和；不能误读为两个独立位的四项和。

### 8.4 对 P vs NP 的实际推进程度

本轮让问题更精确，也增加了能被严格控制的来源模型。尤其是 SAT 接口和共同字典算法，让上下两侧使用同一个读取目标比较。

但距离一般 P vs NP 仍有一个性质不同的缺口：

- 若要推出 P=NP，需要给任意 SAT 实例构造保持目标正性的低成本表示，且构造、合并、读取和位长总成本都为多项式。
- 若要推出 P≠NP，需要证明任意 SAT 多项式算法都必须落入被我们排除的来源或不变量范围，或直接建立适用于全部 Boolean 电路的下界。

目前两条普适性箭头都没有证明。O/A 的一般代数结论、RH 的 frame、局部重连恒等式，均不能替代它们。

## 9. 下一次应优先攻击的最小命题

下一步最值得研究的是**在共享代数中保留同步选择，同时证明合并和读取闭合**。本轮已提供三块可立即使用的输入：

1. 正面模板：双占据数卷积和一次全局 apolar 读取。
2. 必须通过的最小测试：四维反例中的相同选择约束。
3. 必须计入的资源：共同模式数、允许的符号/抵消、系数位长、边界状态和最终读取成本。

一个具体候选是：对明确受限但允许重复选择变量的网络，构造自适应共同代数，刻画两次乘法及一次 Boolean 消去后的最小商；证明商中仍能恢复 $\operatorname{tr}(P_yP_z)$。优先做两步闭包，给出一般公式或最小反例，再讨论递归。

不能预设这样的商对所有 SAT 实例都小。第 6 节已经表明，若其总成本普遍为多项式，它本身就会解决 SAT。失败时要区分“该表示必然增长”与“所有算法必然增长”。

另一条可推进的纯代数子题是：利用来源实际访问的子空间，改进 $\ell(ab)$ 的读取预算，或把一般多项式 rank-one 的切向解释推进到更高 $d$。它有机会产出更强的受限模型定理，但与 Boolean 普适性仍需分别处理。

## 10. 独立审计与复现记录

来源定理经过另一条独立解析审计。重点核对了全局多项式依赖的投影消元、不同来源空间、余数块、border、全系数误差、Grassmann 符号和含零因子代数的 pivot。

Boolean 接口也经过独立审计。审计识别并修复了一个范围表述：两单项式支撑检测使用 2-SAT 时必须明确非负系数。带符号反例已加入正式证明。

有限复算包括：

| 核验 | 本轮记录 |
|---|---:|
| 同步分支恒等式 | 40 个实例 |
| 非负两项因子的 2-SAT 边界 | 40 个实例 |
| SAT gadget 及精确重数 | 27 个实例 |
| 共同字典读取、块卷积 | 各 48 个实例 |
| 非负支撑类型整数边际 | 25 个实例 |
| 整数 Grassmann/Wick 恒等式 | 20 个实例 |
| 实际 determinant 与 Grassmann 系数 | 48 个实例 |
| 有理数精确来源矩阵秩 | 3 个实例：7、15、31 |
| 独立直接系数有限域审计 | 30 个实例 |

这些计算核对公式、符号、重数和实现，普遍结论的依据仍是书面证明。本轮没有新增 Lean 形式化，也没有重新构建 O/A 或 RH 的完整形式化工程。复现命令、依赖和输出文件见本目录 README。

## 参考来源

[1] Levent Alpöge，原作者声明与发现时间线，2026-11-20。<https://alpo.ge/remark.pdf>

[2] 社区维护的 RH/Dirichlet GRH 代码。<https://github.com/leanprover-community/riemann-hypothesis>。原始版本提交见第 2 节。

[3] Andrew Sutherland，MIT 核验页与日志。<https://math.mit.edu/~drew/grh/>

[4] Michael Rubinstein，Waterloo 说明与核验入口。<https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/>；<https://mrubinst.github.io/grh-lean-verification/>

[5] Rubinstein 发起编写，The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function，v2，2026-11-22，working draft。<https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf>

[6] Masoumeh Sepideh Shafiei，Apolarity for determinants and permanents of generic matrices，§2.1、Theorems 2.12–2.13。<https://arxiv.org/abs/1212.0515>

[7] Cornelius Brand，A note on algebraic techniques for subgraph detection，Information Processing Letters 176 (2022)，106242。<https://doi.org/10.1016/j.ipl.2021.106242>

[8] Zhixiang Chen、Bin Fu，The Complexity of Testing Monomials in Multivariate Polynomials，ECCC TR10-114 (2010)，Theorems 5、7、8。<https://eccc.weizmann.ac.il/report/2010/114/download/>。Karp 的原始 3DM 来源与完整自包含归约见 BOOLEAN_GLOBAL_INTERFACE.md。

[9] Arvind、Chatterjee、Datta、Mukhopadhyay，Univariate Ideal Membership Parameterized by Rank, Degree, and Number of Generators，FSTTCS 2018。<https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2018.7>

[10] Lenstra，Integer Programming with a Fixed Number of Variables (1983)；Kannan，Improved Algorithms for Integer Programming and Related Lattice Problems (1983)。<https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1983i/art.pdf>；<https://doi.org/10.1145/800061.808749>

[11] Mignon–Ressayre，A quadratic bound for the determinant and permanent problem (2004)。<https://doi.org/10.1155/S1073792804142566>

[12] Pant–Singh，Exponential Lower Bounds for the Pfaffian Number of Graphs，arXiv:2605.21077v3，Theorem 1.2。<https://arxiv.org/abs/2605.21077>

[13] Orzel、Srinivasan、Tavenas、Yehudayoff，The Algebraic Cost of a Boolean Sum，FSTTCS 2025，Theorem 6、Claim 7。<https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2025.47>


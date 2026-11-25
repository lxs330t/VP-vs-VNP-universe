# 从局部低秩到全局相容：一个直接接入 SAT 的读取接口

日期：2026-11-25。状态：本文中的代数恒等式、归约、闭包定理均附证明；有限核验已通过。没有证明 P=NP 或 P≠NP，也没有把本轮的重新推导称为全球首创。

## 1. 本轮实际推进了什么

前轮已经排除了用局部 jets、单一 Gaussian rank 或全部 Boolean 差分维数直接证明一般电路下界的若干方案。本轮转而固定一个可计算生成器和一个明确读取操作，问：**哪些共享信息足以让乘法后的目标读取仍然可算？**

得到以下完整结果：

| 输入结构 | 满多线性系数的存在性 | 满多线性系数的精确值 |
|---|---|---|
| 每个局部非负矩阵秩至多 1 | 两次二分图匹配，属于 P | 一般仍包含 permanent 计数 |
| 每个因子系数非负，且至多有两个非零单项式 | 冲突 2-SAT，属于 P | 本文未给通用精确计数算法 |
| 混合非负两项因子与非负多项的秩一因子；局部矩阵秩均至多 2 | NP-complete | 至少同样困难 |
| 至多有 $s_2$ 个因子使用两个非负秩一分支 | $O(2^{s_2}q^3)$ 加输入读取成本 | 分支后仍有 permanent 计数 |
| 所有因子共享左右字典，维数 $r,s$ | 包含在下一列的精确算法中 | $O(qrs\binom{q+r-1}{r-1}\binom{q+s-1}{s-1})$ 次有理数算术 |
| 共享字典及核全部非负、显式给出 | $f(r,s)\operatorname{poly}(\text{输入位长})$，FPT | 本文只给上一行的 XP 上界 |

特别地，共享字典 $r=s=2$ 时，精确读取只需 $O(q^3)$ 次算术运算。局部秩都至多为 2 的非负混合输入类则已经可以表达 SAT。非负系数下的两个可解边界必须分开保留：全部秩一通过匹配可解；全部至多两个非零单项式通过冲突 2-SAT 可解。二者混合后的困难性，体现的是“每块简单”和“所有块可在同一套坐标中合并”的差别。

文献定位也已经有实质结论：低秩多项式读取可解性属于既有算法体系；两个各自可解的单项式检测类在相乘后变成 NP-complete，也有 Chen–Fu 2010 的直接先例。本文的价值是把这些现象落实到我们使用的双线性/Pfaffian 生成器，给出完整成本、一个严格 SAT 归约、精确计数式和可工作的共同字典闭包，而非宣称发现新的复杂性分离。详见第 10 节。

## 2. 固定生成器、输入与读取

对整数 $q\ge1$，输入为 $q$ 个 $q\times q$ 有理矩阵 $A_1,\ldots,A_q$。定义

$$
Q_i(y,z)=y^\top A_i z,\qquad
P_A(y,z)=\prod_{i=1}^q Q_i(y,z),
$$

$$
\boxed{\Lambda(A_1,\ldots,A_q)
=[y_1\cdots y_qz_1\cdots z_q]P_A(y,z).}
\tag{1}
$$

直接展开可得

$$
\Lambda(A_1,\ldots,A_q)
=\sum_{\sigma,\tau\in S_q}\prod_{i=1}^q
   (A_i)_{\sigma(i),\tau(i)}.
\tag{2}
$$

非负输入上，

$$
\Lambda>0
\iff \exists\sigma,\tau\in S_q\quad
   (A_i)_{\sigma(i),\tau(i)}>0\quad\forall i.
\tag{3}
$$

这就是三部超图上的完美三维匹配：三个部为因子编号、$y$ 编号、$z$ 编号。Karp 的经典结果包含三维匹配 NP-completeness [R1]；下面不只调用一般三维匹配，而是证明我们所需的秩二限制仍然困难。

这里有三个不同任务：给定 $y,z$ 计算 $P_A(y,z)$；计算 $\Lambda$；判定 $\Lambda>0$。第一个始终容易。第二个与第三个必须分别分析。

## 3. 局部秩一、秩二以及同步选择

### 命题 1：秩一输入的存在性可由两次匹配判定

若所有 $A_i\ge0$ 且 $\operatorname{rank}A_i\le1$，则 $\Lambda>0$ 可在输入位长的多项式时间内判定。

**证明。** 若某个 $A_i=0$，答案为否。否则可取非负分解 $A_i=u_iv_i^\top$。例如选取正 pivot $a_{jk}$，用第 $k$ 列为 $u_i$，第 $j$ 行除以 $a_{jk}$ 为 $v_i^\top$。令 $U,V$ 分别以 $u_i^\top,v_i^\top$ 为第 $i$ 行，则

$$
P_A=\Bigl(\prod_i\sum_j U_{ij}y_j\Bigr)
     \Bigl(\prod_i\sum_k V_{ik}z_k\Bigr),
\quad
\Lambda=\operatorname{per}(U)\operatorname{per}(V).
\tag{4}
$$

非负矩阵的 permanent 为正当且仅当其正项支撑图有完美匹配。因此做两次匹配即可。朴素增广路实现给出 $O(q^3)$ 上界。证毕。

这不是精确计数算法：取 $V=I_q$，式 (4) 就是任意非负 $U$ 的 permanent。

### 命题 2：显式局部分解给出同步分支恒等式

若

$$
A_i=\sum_{a=1}^{r_i}u_{ia}v_{ia}^\top,
\qquad u_{ia},v_{ia}\ge0,
$$

令 $U_{\boldsymbol a},V_{\boldsymbol a}$ 的第 $i$ 行分别为选中分支 $u_{ia_i}^\top,v_{ia_i}^\top$。则

$$
\boxed{
\Lambda=\sum_{\boldsymbol a\in\prod_i[r_i]}
\operatorname{per}(U_{\boldsymbol a})
\operatorname{per}(V_{\boldsymbol a}).}
\tag{5}
$$

**证明。** 对每个因子的秩一项展开，再对每个固定分支使用式 (4)。证毕。

因为没有抵消，存在性等价于存在**同一个**分支向量 $\boldsymbol a$，使两个匹配同时存在。若 $r_i\in\{1,2\}$，有 $s_2$ 个 $r_i=2$，枚举这些分支得到

$$
O(2^{s_2}q^3)+\operatorname{poly}(\text{显式分解输入位长})
\tag{6}
$$

的判定算法。更一般的因子是 $\prod_i r_i$。非负性保证“求和为正”等于“某项为正”；这个推理不适用于一般带符号分解。

可将同步性精确写成三个 matroid 约束。地集是所有 $(i,a)$：一个 partition matroid 要求每个因子至多选一个分支；一个 transversal matroid 要求所选分支能匹配到互异 $y$；另一个要求匹配到互异 $z$。要找大小 $q$ 的共同独立集。这个表述只解释结构，不把三 matroid intersection 当成新定理。

### 最小反例：两侧各自匹配仍不足以同步

取

$$
Q_1=y_1z_1+y_2z_2,\qquad
Q_2=y_1z_2+y_2z_1.
\tag{7}
$$

四种选法的乘积分别为 $y_1^2z_1z_2,y_1y_2z_1^2,y_1y_2z_2^2,y_2^2z_1z_2$，所以 $\Lambda=0$。若以两个单项式分别编码分支 0、1，$y$ 不重复要求两选择不同，$z$ 不重复要求两选择相同。

两个局部矩阵都是满秩 2。三部超图的三个两两投影均存在完美匹配，且四条超边各给权重 $1/2$ 便满足所有分数边际。仍然没有整数完美匹配。因此两侧分别可解、矩阵各自满秩、分数边际可拼接，都不能代替同一个整数见证的存在。

### 必须保留的细节：非负系数、全由两个单项式组成的因子其实可解

若**每个** $Q_i$ 的系数非负，且只有至多两个非零单项式，则用一个 Boolean 变量表示该因子的选择；任何两个选项共享 $y$ 或共享 $z$，就加入禁止两者同时出现的 2-CNF 子句。单项式数为 1 的因子相应用固定选择；某个因子为零时直接回答否。2-SAT 可行等价于所选 $2q$ 个变量没有重复；因为总共有 $2q$ 个变量，这也等价于存在一个目标满多线性项的正贡献。非负性排除抵消，故它等价于 $\Lambda>0$。

非负限定不可省略。取 $q=2$，
$$
Q_1=y_1z_1+y_2z_2,\qquad Q_2=y_1z_1-y_2z_2.
$$
两种合法的不重复选择分别贡献 $+1$ 和 $-1$；它们抵消，所以 $Q_1Q_2=y_1^2z_1^2-y_2^2z_2^2$ 的目标系数为零。支撑上的 2-SAT 有解，不能据此判断一般带符号输入的 $\Lambda$ 非零或为正。

所以下面的困难性允许秩一因子含有很多单项式。困难来自两种容易结构的混合以及同步，而不能概括为“每块有两个选项便 NP-hard”。这也与 Chen–Fu 的单项式检测分类一致 [R2]。

## 4. 定理 3：局部非负秩至多二的正性判定 NP-complete

**精确陈述。** 对输入 $q\ge1$ 和显式非负有理矩阵 $A_1,\ldots,A_q\in\mathbb Q^{q\times q}$，在每个矩阵都显式给为至多两个非负秩一项之和的限制下，判定 $\Lambda>0$ 是 NP-complete。困难性已成立于 0–1 矩阵：每个秩二因子仅有两个单项式，其余因子只有一个非零行。

同一归约也证明普通矩阵秩 $\operatorname{rank}A_i\le2$ 的非负输入类困难。我们不需要假定算法寻找非负分解。

### 4.1 从 3-SAT 构造

设 $F$ 有 $m\ge1$ 个子句，每个子句恰有三个文字出现位置。令 $L=3m$，忽略从未出现的变量。变量 $x_i$ 的出现次数为 $d_i$，出现位置按任意循环顺序编号 $j\in[d_i]$。即使同一文字在子句内重复，其不同出现位置仍分开编号。

设 $q=2L=6m$。使用以下 $q$ 个 $y$-变量：

- 每个文字出现位置一个 $b_{ij}$，共 $L$ 个；
- 每个子句一个 $c_a$，共 $m$ 个；
- 填充变量 $d_h$，$h\in[L-m]$，共 $L-m$ 个。

每个出现位置再配两个 $z$-变量 $z_{ij}^{T},z_{ij}^{F}$，共 $2L=q$ 个。

定义 $q$ 个双线性因子。

**变量因子**，每个出现位置一个：

$$
V_{ij}=b_{ij}z_{ij}^{F}+b_{i,j+1}z_{ij}^{T},
\qquad j+1\pmod {d_i}.
\tag{8}
$$

第一项代表 $x_i=T$，消耗 $F$ token，留下 $T$ token；第二项代表 $x_i=F$。每个因子为两个非负秩一项之和。

**子句因子**，子句 $a$ 的每个出现位置记为 $o\in a$：

$$
C_a=c_a\sum_{o\in a}z_o^{\ell(o)},\qquad
\ell(o)=\begin{cases}T&\text{正文字},\\F&\text{负文字}.\end{cases}
\tag{9}
$$

**填充因子**：

$$
D_h=d_h\sum_o(z_o^{T}+z_o^{F}),
\qquad h=1,\ldots,L-m.
\tag{10}
$$

子句和填充因子均为秩一。令

$$
P_F=\Bigl(\prod_{i,j}V_{ij}\Bigr)
     \Bigl(\prod_aC_a\Bigr)
     \Bigl(\prod_hD_h\Bigr).
\tag{11}
$$

总共有 $L+m+(L-m)=q$ 个因子。显式稀疏单项式表示长度为 $O(m^2)$；即使输出全部 $q\times q$ 矩阵，也只需 $O(m^3)$ 大小。因子共有的线性和可在算术 DAG 中共享，但困难性不依赖这种共享。

### 4.2 为什么强迫一个全局真值赋值

每个 $b_{ij}$ 只出现在变量因子中。设 $e_j=1$ 表示 $V_{ij}$ 选第一项，$e_j=0$ 表示第二项。在目标单项式中，$b_{ij}$ 恰好出现一次，因而

$$
e_j+(1-e_{j-1})=1,
\quad\text{即}\quad e_j=e_{j-1}.
\tag{12}
$$

沿循环全部选择相同。这给每个 $x_i$ 一个一致真值。$d_i=1$ 时仍有两种真值选择，只是该变量因子的矩阵已经为秩一。

完成变量因子选择后，每个出现位置恰留下一个 $z$ token，它的标签就是该变量真值。因此子句因子能选到未被占用的 token，当且仅当它选中的文字为真。不同子句拥有不同出现位置，不会争夺同一个 token。

选完全部 $m$ 个子句后，留下 $L-m$ 个 token，恰好可以与 $L-m$ 个不同填充因子任意双射匹配。这证明

$$
\boxed{F\text{ 可满足}\iff [y_1\cdots y_qz_1\cdots z_q]P_F>0.}
\tag{13}
$$

另一方面，任意非负输入上的正性都有短证据：逐个因子给出一个正项，核对全部 $y,z$ 索引各使用一次。所有权重和索引验证都为多项式成本。故问题 NP-complete。证毕。

### 4.3 更强的精确计数恒等式

设 $n'$ 是 $F$ 中实际出现的变量数。只对这些变量遍历真值赋值 $a\in\{0,1\}^{n'}$，令 $s_c(a)\in\{0,1,2,3\}$ 为第 $c$ 个子句中为真的文字出现次数，则

$$
\boxed{\Lambda(F)=(L-m)!\sum_{a\in\{0,1\}^{n'}}\prod_{c=1}^m s_c(a).}
\tag{14}
$$

未出现变量已在构造前删除，不计其自由赋值重数。原因是每个出现变量的赋值固定全部变量因子；每个子句有 $s_c(a)$ 种选择；每种选择有 $(L-m)!$ 种填充双射。式 (14) 同时核对了归约的两方向与全部重数。它不等于 $(L-m)!\#\mathrm{SAT}(F)$，不可省略子句真文字数的权重。

## 5. 接回 Pfaffian、费米表示与读取成本

令

$$
K_F(y,z)=\bigoplus_{i=1}^q
\begin{pmatrix}0&Q_i(y,z)\\-Q_i(y,z)&0\end{pmatrix}.
\tag{15}
$$

按块的固定次序，

$$
\operatorname{Pf}K_F=\prod_iQ_i=P_F.
\tag{16}
$$

于是，即使是 $2q\times2q$ 的块对角 Pfaffian、每个条目次数仅为 2、每个局部双线性矩阵秩至多 2，其指定满多线性系数的正性已经包含 SAT。所有生成器数值求值和局部因子构造依然容易。

这里的真正转换是把“permanent 的精确计数困难”推进到一个**Boolean 存在性**接口。它没有提供一般电路的下界：为难读取操作命名、把它包装进一个易算 Pfaffian，都不会证明该操作没有另一种多项式算法。

这也限制了简单的采样论证。若独立按各因子的正系数选择单项式，那么获得满多线性项的概率是

$$
p_F=\frac{\Lambda(F)}{P_F(\mathbf1,\mathbf1)}.
$$

在上述构造中

$$
P_F(\mathbf1,\mathbf1)=2^{3m}3^m(6m)^{2m},
$$

若出现变量数为 $n'\le3m$，由式 (14)

$$
p_F\le
\frac{(2m)!\,2^{n'}3^m}{2^{3m}3^m(6m)^{2m}}
\le9^{-m}.
\tag{17}
$$

所以这个具体归一化把所有信号压到指数小的尺度。逆多项式加法精度估计不能从该保证中区分零与正。这是对此读取实现的精度核算，不是任意量子或随机算法的下界。

## 6. 一个确实闭合的替代：所有因子共享左右字典

局部矩阵各自低秩不足够。下面直接要求同一套线性空间在所有因子、所有合并步骤中复用。

### 定理 4：共同字典的精确读取与乘法闭包

设 $r,s\ge1$，显式输入

$$
U\in\mathbb Q^{q\times r},\quad
V\in\mathbb Q^{q\times s},\quad
C_i\in\mathbb Q^{r\times s},\qquad A_i=UC_iV^\top.
\tag{18}
$$

本定理允许负系数。定义

$$
F(t,w)=\prod_{i=1}^q(t^\top C_iw)
 =\sum_{|\alpha|=|\beta|=q}F_{\alpha\beta}t^\alpha w^\beta,
$$

$$
H_U(t)=\prod_{j=1}^q\Bigl(\sum_{a=1}^rU_{ja}t_a\Bigr)
 =\sum_{|\alpha|=q}U_\alpha t^\alpha,
\quad
H_V(w)=\sum_{|\beta|=q}V_\beta w^\beta.
$$

则

$$
\boxed{\Lambda
=\sum_{|\alpha|=|\beta|=q}
F_{\alpha\beta}\,\alpha!\,\beta!\,U_\alpha V_\beta,}
\qquad
\alpha!=\prod_a\alpha_a!.
\tag{19}
$$

若处理了 $j$ 个因子，状态空间只需

$$
D_j=\binom{j+r-1}{r-1}\binom{j+s-1}{s-1}
\tag{20}
$$

个系数。顺序乘入因子、构造 $H_U,H_V$、最后读取，合计

$$
O(qrsD_q)
\tag{21}
$$

次有理数算术运算、$O(D_q)$ 量级的系数存储。固定 $r,s$ 时，位复杂度也为输入位长的多项式。

**证明恒等式。** 令

$$
\ell_a(y)=\sum_jU_{ja}y_j,\quad
m_b(z)=\sum_kV_{kb}z_k.
$$

式 (18) 给出 $P_A(y,z)=F(\ell(y),m(z))$。对任意 $|\alpha|=q$，

$$
[y_1\cdots y_q]\prod_a\ell_a(y)^{\alpha_a}
=\alpha!\,[t^\alpha]\prod_j\sum_aU_{ja}t_a
=\alpha!U_\alpha.
\tag{22}
$$

右边先为每个不同的物理变量 $y_j$ 指派字典标签 $a$，再由 $\alpha!$ 安排同一标签的重复位置。对 $z$ 同理，把两个系数提取代入 $F$ 展开即得式 (19)。

**证明闭包与成本。** $F$ 的中间项只按两组占据数 $(\alpha,\beta)$ 分类。乘入 $t^\top C_iw$ 时，每个状态最多更新 $rs$ 个状态：

$$
F^{(j+1)}_{\alpha+e_a,\beta+e_b}
\mathrel{+}=F^{(j)}_{\alpha\beta}(C_{j+1})_{ab}.
\tag{23}
$$

两个已处理的因子块也可直接做双占据数卷积。结果进入 $D_{j+k}$ 维的同一表示，并不产生新的字典方向。固定 $r,s$ 时，朴素卷积也是多项式；顺序更新给出式 (21) 更简洁的上界。$H_U,H_V$ 使用单组占据数递推，成本包含在式 (21) 中。

**位复杂度。** 可先取所有有理输入分母的公倍数 $D$，其位长至多输入总位长。统一缩放 $U,V,C_i$ 为整数后，最终系数乘了 $D^{3q}$。所有中间系数均为至多 $O(q)$ 次的输入乘积之和；项数最多指数于 $q\log(qrs)$，故其对数、也就是所需位数，仍为输入规模的多项式。由精确整数运算实现式 (23) 即得固定 $r,s$ 的多项式位复杂度。证毕。

### 字典并不需要猜测，但符号受限版本需要额外输入

若仅要求有理字典，不要求非负，可直接求

$$
r=\operatorname{rank}[A_1\ A_2\ \cdots\ A_q],\qquad
s=\operatorname{rank}[A_1^\top\ A_2^\top\ \cdots\ A_q^\top],
\tag{24}
$$

分别选共同列空间、共同行空间的基底，并用有理消元求 $C_i$。这些秩是该种线性字典的最小可能维数，消元位复杂度为多项式。共同秩为零时，所有 $A_i=0$，直接输出 $\Lambda=0$，不使用式 (20)。

局部秩与共同字典秩差别很大。第 4 节构造的共同列空间已覆盖全部 $y$ 坐标。若先把整个 CNF 的子句复制一遍，每个出现变量至少出现两次，那么共同行空间也覆盖全部 $z$ 坐标：每个变量因子的两个不同非零行分别给出对应的 $T,F$ 坐标。因此 SAT 困难子类可以同时满足

$$
\max_i\operatorname{rank}A_i\le2,
\qquad r=s=q.
\tag{25}
$$

另一方面，大共同秩也不是困难证据。取 $A_i=e_ie_i^\top$，便有 $r=s=q$，但 $\Lambda=1$。共同低秩只是一个可解充分条件。

## 7. 进一步闭合：非负共同字典的存在性是 FPT

这一节只处理 $\Lambda>0$，使用非负性抛开数值大小；不声称精确计数获得同样参数依赖。

### 定理 5：支撑类型给出固定维整数规划

若式 (18) 中 $U,V,C_i$ **全部非负且显式给出**，则 $\Lambda>0$ 可在

$$
f(r,s)\operatorname{poly}(B)
\tag{26}
$$

位时间判定，其中 $B$ 是显式输入总位长，多项式的次数独立于 $r,s$。

**证明。** 因子类型为

$$
E_i=\operatorname{supp}(C_i)\subseteq[r]\times[s],
$$

$y$-顶点类型为 $S_j=\operatorname{supp}(U_{j,*})\subseteq[r]$，$z$-顶点类型为 $T_k=\operatorname{supp}(V_{k,*})\subseteq[s]$。分别有至多 $2^{rs},2^r,2^s$ 种类型。

因为全部因子非负，

$$
(A_i)_{jk}>0
\iff E_i\cap(S_j\times T_k)\ne\varnothing.
\tag{27}
$$

记每种类型的顶点数为 $n_E,m_S,\ell_T$。每个允许的类型三元组 $(E,S,T)$ 引入非负整数变量 $x_{EST}$，满足

$$
\sum_{S,T}x_{EST}=n_E,\qquad
\sum_{E,T}x_{EST}=m_S,\qquad
\sum_{E,S}x_{EST}=\ell_T.
\tag{28}
$$

不允许的三元组没有变量。变量总数

$$
d\le2^{rs+r+s}.
\tag{29}
$$

一个完整匹配显然给出这些整数计数。反过来，给定整数解，可按每个类型三元组的 $x_{EST}$ 个名额，从各类型顶点池中分配互不重复的因子、$y$、$z$。边际等式确保所有顶点刚好分完；式 (27) 确保同一允许三元类型内部任意选出的三个实际顶点都是一条正支撑超边。因此整数解能展开为完整匹配。

整数规划的变量数、约束数只依赖 $r,s$，矩阵条目为 0、1，右端最多 $q$。使用固定变量数的整数规划算法，得到 $d^{O(d)}\operatorname{poly}(B)$ 一类上界，已足够推出式 (26)。这里调用的是 Lenstra–Kannan 体系中的已有算法 [R5]，本文新完成的是本接口到有限类型边际的明确等价。证毕。

不能把第 6 节自动求得的任意有理字典直接用于这里：它可能含负数，式 (27) 此时会因抵消失效。定理 5 的非负分解是输入假设，未包含寻找最小非负共同字典的算法。

有限核验脚本使用小规模支撑类型的整数计数枚举来核对等价性，并没有实现或测速 Lenstra–Kannan 算法。FPT 复杂度来自上述归约和所引用定理。

## 8. 研究意义：怎样从“共同载体”走向主问题

本轮把可以成立的提升写成了三条完整箭头：

$$
\text{共同有理字典}
\longrightarrow\text{双占据数乘法闭包}
\longrightarrow\text{精确满系数读取};
$$

$$
\text{共同非负字典}
\longrightarrow\text{有限支撑类型}
\longrightarrow\text{固定维整数相容性判定};
$$

$$
\text{SAT}
\longrightarrow\text{局部秩二双线性块}
\longrightarrow\text{简单 Pfaffian 的正系数读取}.
$$

共同基底的物理图像是：每个局部对象使用同一组模式，合并只增加每种模式的占据数。式 (22) 则负责把模式占据数精确译回不同物理坐标的满占据约束。这个图像的内容全部体现在有限公式里；不需要把矩阵方向秩误认成态的纠缠秩。

通向 P=NP 的最小缺口已很具体：需要一个确定的多项式过程，对任意第 4 节 SAT gadget，构造保持 $\Lambda>0$ 的表示，而且证明其构造、乘法闭包和读取的**总成本**为多项式。例如保证 $s_2=O(\log m)$ 可用式 (6)；保证固定的共同字典维数可用式 (21) 或 (26)。更一般的增长参数须把实际 $D_q$ 或 $f(r,s)$ 代入预算，不能只称其为“低维”。

第 4 节表明，仅从局部秩二直接推出这种表示将已经解决 SAT。因此不能把这个压缩存在性默认为 O/A 结论或局部重连恒等式的免费推论。

通向 P≠NP 还需要另一条现在完全没有闭合的箭头：证明任何 SAT 多项式算法都必须落入一个能被我们下界排除的表示模型。排除某类共同字典、某种 Pfaffian 读取或某种正性分解，不会自动排除任意 Boolean 电路或 Turing 机。本文未给出这个普适性定理。

下一次局部结构提升的筛选标准因此可以更尖锐：候选必须解释如何维护**同一个**全局整数见证，而不仅是各边缘空间、各切割或各局部因子的可解性。式 (7) 是最小相容性测试；式 (11) 是完整 SAT 压力测试；式 (19) 是一个真正通过闭包和读取核算的正面模板。

## 9. 核验范围与复现

运行：

```bash
python research/2026-11-25-pnp-round2/verify_boolean_interface.py
```

脚本仅使用 Python 标准库，固定随机种子 20261125。结果输出到 `BOOLEAN_INTERFACE_VERIFICATION.json`。本次通过：

- 40 个小实例：双置换直接枚举与式 (5) 的分支 permanent 之和一致；
- 40 个全部至多两项的实例：冲突 2-SAT 与直接平方自由状态 DP 的存在性一致；
- 27 个 SAT 实例，包括矛盾、重复文字、重叠变量和随机子句：原始平方自由状态 DP 与式 (14) 的真值赋值加权计数一致；
- 48 个共同字典实例，包括带符号输入：双置换直接枚举与式 (19) 一致；
- 48 次不同因子分块：双占据数卷积与逐因子乘法一致；
- 25 个非负支撑类型实例：整数边际可行性与正系数判定一致；
- 最小例 (7)：系数为零，但三个两两投影都有完美匹配，四条边权重 $1/2$ 满足分数边际。

这些有限核验检查下标、阶乘、重数和支撑分组，不替代第 3–7 节的一般证明。

## 10. 文献核查与新颖性边界

**三维匹配。** Karp 1972 是 NP-completeness 的经典来源 [R1]。第 4 节的变量循环、子句选择和填充结构属于经典 SAT 到三维匹配的机制；本文给出针对双线性局部秩的自包含重建和精确计数式。不能把一般三维匹配困难性称为新结果。

**单项式检测的直接先例。** Chen–Fu 2010 的定理 5 将线性因子乘积的多线性项检测化为匹配；定理 7 处理每个因子只有两项的可解类；定理 8 证明两项因子类与线性因子类相乘后的 NP-completeness [R2]。本文把这个相容性机制限制到双线性、局部秩二和指定满系数。尚未完成排除完全相同表述的优先权核查，适合称为该经典机制在本研究接口中的精确化。

**共同字典算法属于已知低秩体系。** Barvinok 1996 已给固定秩 permanent 算法 [R3]。Arvind–Chatterjee–Datta–Mukhopadhyay 2018 更一般地处理只依赖 $r$ 个线性形式的多项式对单变量生成理想取余后求值 [R4]。第 6 节的 $P_A\in\mathbb Q[\ell_1,\ldots,\ell_r,m_1,\ldots,m_s]$，对理想

$$
I=\langle y_1^2,\ldots,y_q^2,z_1^2,\ldots,z_q^2\rangle
$$

取余时，由于 $P_A$ 恰为 $2q$ 次齐次多项式，唯一可能存留的单项式正是目标满多线性项。因此既有定理已经给出 $q^{O(r+s)}$ 可解性。我们的式 (19) 是明确的双占据数版本，给出精确 $D_q$ 预算、乘法闭包和直接实现；不应把“共同低秩使此读取可解”作为新的算法类别。

**FPT 支撑类型算法。** 第 7 节由支撑分型和固定变量数 ILP 组合得到。固定维 ILP 的算法来自已有的 Lenstra–Kannan 工作 [R5]。这个组合的同名先例没有完成穷尽检索；应将其定位为可复用的参数推论，不能凭检索未命中便声称首创。

本轮没有使用 O/A 或任何黎曼猜想证明的正确性作为数学前提。它处理的是上一轮比较研究暴露的共享、合并与恢复缺口；全部已证命题依赖有限代数、匹配、3-SAT 的经典 NP-completeness 和所注明的整数规划算法。

### 一手来源

[R1] Richard M. Karp, *Reducibility Among Combinatorial Problems* (1972). [原文重印 PDF](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf)，[DOI](https://doi.org/10.1007/978-1-4684-2001-2_9)。

[R2] Zhixiang Chen and Bin Fu, *The Complexity of Testing Monomials in Multivariate Polynomials*, ECCC TR10-114 (2010), 特别是 Theorems 5, 7, 8. [原文 PDF](https://eccc.weizmann.ac.il/report/2010/114/download/)，[arXiv](https://arxiv.org/abs/1007.2673)。后续合著期刊版本：Chen, Fu, Liu, Schweller, *On testing monomials in multivariate polynomials*, TCS, [DOI](https://doi.org/10.1016/j.tcs.2012.03.038)。

[R3] Alexander I. Barvinok, *Two Algorithmic Results for the Traveling Salesman Problem*, Mathematics of Operations Research 21(1):65–84 (1996). [出版页](https://pubsonline.informs.org/doi/10.1287/moor.21.1.65)。

[R4] V. Arvind, Abhranil Chatterjee, Rajit Datta, Partha Mukhopadhyay, *Univariate Ideal Membership Parameterized by Rank, Degree, and Number of Generators*, FSTTCS 2018, article 7. [论文页与全文](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2018.7)。

[R5] H. W. Lenstra Jr., *Integer Programming with a Fixed Number of Variables*, Mathematics of Operations Research 8(4):538–548 (1983). [作者保存的原文](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1983i/art.pdf)。Ravi Kannan, *Improved Algorithms for Integer Programming and Related Lattice Problems*, STOC 1983:193–206. [出版页与 DOI](https://doi.org/10.1145/800061.808749)。参数化时间上界采用 Kannan 的固定变量数版本。

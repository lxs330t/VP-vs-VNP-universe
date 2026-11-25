# 共同系统的文献迁移与相位障碍

本文件由文献与障碍子任务整理。它服务于固定的目标：对所有精确相容流证明 \(\beta(T_{H,n})\) 的数值下界。这里没有得到足以分离 VP 与 VNP 的新下界。完成的内容是一个实际、全局最优状态实现上的相位反例，以及对三个候选迁移接口的准确分类。所有下述有限维空间均在 \(\mathbb C\) 上；“精确”指代数等式，不作数值容差解释。

## 1. 与主报告共同系统的接口

先固定节点来源分解 \(F_S=h_Su_S\)，并固定它们的坐标。前向系统为

\[
A_TC_T=Q_T.
\]

若可解，取一个特解 \(C_T^0\) 与 \(\ker A_T\) 的基矩阵 \(K_T\)，则全部前向解恰为

\[
C_T=C_T^0+K_TZ_T.
\tag{1.1}
\]

代入必须使用同一批转移系数的后向递推，得到

\[
\mathcal L_{u,h}(Z)=b_{u,h}.
\tag{1.2}
\]

式 (1.2) 是固定 \(u,h\) 后的普通复线性系统。它依赖完整系数和相位，不能仅从各来源的维数、局部秩或正定统计量重构。另需保留主任务本轮的校准：固定节点来源之后，\(|T|=j+1\) 的变量 \(Z_T\) 只进入第 \(j\) 层后向方程。因此这个线性系统按相邻两层分块。全局困难是各块使用相同的未知节点来源，而不是固定来源之后又存在尚未写出的跨层 \(Z\) 约束。

以下第 2 节给出相位不能丢失的明确例子；第 3—5 节说明哪些文献结构可准确迁移、哪些迁移只是给原系统换一种表示。

## 2. 本轮构造：四状态、全局最优、局部正数据完全相同的两种输出

### 2.1 命题与实现

考虑两组变量 \(x=(x_1,x_2)\)、\(y=(y_1,y_2)\)，以及有四个节点的集合分层程序

\[
s=\varnothing,\quad x=\{1\},\quad y=\{2\},\quad t=\{1,2\}.
\]

每个状态空间为一维。四条有向边的线性形式是

\[
\begin{aligned}
B_{s,x}&=x_1+x_2,&B_{x,t}&=\tfrac12(y_1+y_2),\\
B_{s,y}&=y_1-y_2,&B_{y,t}&=\tfrac\lambda2(x_1-x_2).
\end{aligned}
\tag{2.1}
\]

它生成的有序词提升为

\[
q_\lambda
=\tfrac12(x_1+x_2)(y_1+y_2)
+\tfrac\lambda2(y_1-y_2)(x_1-x_2).
\tag{2.2}
\]

将变量交换化后，\(x\)-\(y\) 系数矩阵是

\[
M_\lambda=\frac12
\begin{pmatrix}
1+\lambda&1-\lambda\\
1-\lambda&1+\lambda
\end{pmatrix},\qquad
\det M_\lambda=\lambda.
\tag{2.3}
\]

**命题 2.1。** 对所有 \(\lambda\ne0\)，实现 (2.1) 达到该两组多项式的最小总节点维数 \(\beta(p_\lambda)=4\)。然而，对 \(\lambda=1\) 与 \(\lambda=i\)：

1. 每条有向边各自的完整相干 Choi 数据相同；
2. 相同节点规范变换下，全部逐边 Frobenius 范数及由此定义的缩放优化量相同；
3. 所有 King 权的半稳定性、稳定性判断相同；
4. 输出的标签零条件不同：\(p_1=x_1y_1+x_2y_2\)，而 \(p_i\) 的四个系数全非零。

这个命题排除了“先取实际最优实现，再只记录各箭头正数据或 King 锥，就能恢复精确标签零条件”的推理。它没有否定保留跨箭头或跨路径相干的正算子方法。

### 2.2 实际相容流与全局最优性的证明

程序的前向与后向来源可直接取

\[
\begin{aligned}
u_x&=x_1+x_2,&h_x&=\tfrac12(y_1+y_2),\\
u_y&=y_1-y_2,&h_y&=\tfrac\lambda2(x_1-x_2),\\
u_s&=1,&h_s&=p_\lambda,\\
u_t&=p_\lambda,&h_t&=1.
\end{aligned}
\tag{2.4}
\]

前向与后向递推均使用式 (2.1) 的同一批系数，并且

\[
F_x+F_y=h_xu_x+h_yu_y=p_\lambda.
\tag{2.5}
\]

所以这不是任意打包的因子，而是真实门图上的精确相容流。

对任何两组精确相容流，中间层给出 \(p=F_x+F_y\)。在 \(x\mid y\) 切分上，秩次可加性给出

\[
\operatorname{rank}M_p
\le \operatorname{rank}\operatorname{Flat}_x(F_x)
+\operatorname{rank}\operatorname{Flat}_x(F_y)
=r_x+r_y.
\tag{2.6}
\]

非零多项式的两个端点各有秩 1。因此

\[
\beta(p)\ge2+\operatorname{rank}M_p.
\tag{2.7}
\]

当 \(\lambda\ne0\) 时，式 (2.3) 的秩为 2；而 (2.1) 的总状态维数恰为 \(1+1+1+1=4\)。于是下界取等。特别地，后面的相位现象不能用“删除非最小冗余后就会消失”解释。

### 2.3 局部相干 Choi 数据为什么不变

设第 \(e\) 条箭头的物理字母系数向量为 \(b_e=(b_e^a)_a\)。逐边保留全部字母间相干的 Choi 数据是

\[
J_e=b_eb_e^*=\bigl(b_e^a\overline{b_e^b}\bigr)_{a,b}.
\tag{2.8}
\]

将同一箭头的全部字母系数同时乘以 \(e^{i\theta_e}\)，有

\[
(e^{i\theta_e}b_e)(e^{i\theta_e}b_e)^*=b_eb_e^*.
\tag{2.9}
\]

式 (2.1) 从 \(\lambda=1\) 变为 \(\lambda=i\)，只把 \(y\to t\) 这条整箭头乘以 \(i\)。所以不仅通常的 \(\sum_a|b_e^a|^2\) 相同，连

\[
B_e(X)\otimes\overline{B_e(Y)}
\tag{2.10}
\]

这种保留同箭头全部物理字母相干的信息也逐边完全相同。

对任意内部规范变换 \(g\)，规范作用为

\[
B_e\longmapsto g_{\mathrm{head}(e)}B_eg_{\mathrm{tail}(e)}^{-1}.
\tag{2.11}
\]

乘以整箭头单位相位与此作用可交换，而且不改变范数。因此对每个同一 \(g\)，

\[
\sum_e\left\|g_{\mathrm{head}(e)}B_e^{(1)}g_{\mathrm{tail}(e)}^{-1}\right\|_F^2
=
\sum_e\left\|g_{\mathrm{head}(e)}B_e^{(i)}g_{\mathrm{tail}(e)}^{-1}\right\|_F^2.
\tag{2.12}
\]

任何只由这些逐边数据与同一规范集合构成的 infimum、capacity 或 moment-map 范数同样无法区分二者。若把不同箭头先相干相加再取 Gram，则可能保留相位；那种方法不在此反例的排除范围内。

### 2.4 整个 King 锥也相同

把每个物理字母系数视为一条平行箭头。对 \(\lambda\ne0\)，所有这些标量箭头均非零。一维节点的子空间只有 \(0\) 与 \(\mathbb C\)，所以子表示由后继封闭的顶点集合决定。它们恰好是

\[
\varnothing,\quad\{t\},\quad\{x,t\},\quad\{y,t\},
\quad\{x,y,t\},\quad\{s,x,y,t\}.
\tag{2.13}
\]

因此对满足 \(\sigma_s+\sigma_x+\sigma_y+\sigma_t=0\) 的权，采用半稳定约定 \(\sigma(W)\le0\)，其 King 锥由

\[
\sigma_t\le0,\quad
\sigma_x+\sigma_t\le0,\quad
\sigma_y+\sigma_t\le0,\quad
\sigma_x+\sigma_y+\sigma_t\le0
\tag{2.14}
\]

给出。严格不等式描述稳定权。这个集合与非零 \(\lambda\) 无关。

King 锥只记录某类半不变量是否可能非零；它不记录每个具体半不变量的值。因此 (2.14) 不意味着所有半不变量对相位盲目。特别地，两条完整路径的乘积及其线性组合保留了所需相位。

### 2.5 被遗失的量是相对路径相位

在固定端点规范下，每条完整源汇路径的乘积不受内部规范变换影响：沿路径出现的相邻 \(g_v^{-1}g_v\) 逐一约去。两条路径的相对相位 \(\lambda\) 因而不能由内部规范消除。这是有向菱形两条路径间的相干自由度。

\(\lambda=1\) 时，两条路径在两个非法标签上精确相消；\(\lambda=i\) 时，局部正数据相同，但相消失效。对于当前目标，式 (1.2) 或其对偶证书必须保留这种跨路径复相位信息。

**使用边界。** 该例是两组模型中的必要校准，不是扩张图目标的小电路，也不反驳式 (29)。它证明的是某类候选统计量丢失了精确方程所需的信息。仅此不能推断任何依赖完整目标与跨路径 Gram 的下界方法失败。

## 3. 文献结构的精确特化：端点 King 稳定性就是有序最小实现

文献 [L1] 给出 King 的子表示判据；[L2] 将双框架表示的最小性解释为输入生成与输出可观测。下面直接证明本问题的特化，以免稳定性术语掩盖其实际内容。

设 \(Q\) 为有限无环箭图，源为 \(s\)、汇为 \(t\)，且 \(\dim V_s=\dim V_t=1\)。各物理字母视为不同箭头。令 \(q\) 记录每条完整有序路径的系数。定义

\[
\sigma_s=1,\qquad \sigma_t=-1,\qquad \sigma_v=0
\quad(v\ne s,t).
\tag{3.1}
\]

用 \(\sigma(W)\le0\) 作为半稳定性约定。

**命题 3.1。**

\[
\begin{aligned}
\sigma\text{-半稳定}&\iff q\ne0,\\
\sigma\text{-稳定}&\iff\text{有序实现可达且可观测}.
\end{aligned}
\tag{3.2}
\]

**证明。** 只有 \(W_s=\mathbb C,W_t=0\) 的子表示会违反半稳定性。源生成的最小子表示 \(R\) 在汇处为所有完整路径值的张成。若 \(q=0\)，则 \(R_s=\mathbb C,R_t=0\)，所以不半稳定；若 \(q\ne0\)，任何包含源的子表示必含一个非零汇向量，因而不存在上述违例。这证明第一行。

现在假定 \(q\ne0\)。若不可达，则 \(R\subsetneq V\) 是非零真子表示，且 \(R_s=R_t=\mathbb C\)，所以 \(\sigma(R)=0\)，不稳定。若不可观测，设 \(K\) 为所有输出后缀映射共同核组成的最大子表示，则 \(K\ne0\)，且 \(K_s=K_t=0\)，仍有 \(\sigma(K)=0\)。

反过来，若可达且可观测，任何非零真子表示 \(W\) 不可能含源，否则可达性迫使 \(W=V\)；也不可能在汇处为零，否则所有后缀映射在 \(W\) 上为零，迫使 \(W\subseteq K=0\)。故 \(W_s=0,W_t=\mathbb C\)，于是 \(\sigma(W)=-1<0\)。证毕。

**迁移结论。** 上轮已经把候选缩减为有序可达且可观测实现时，每个非零候选自动满足这项自然稳定性。它不能再作为识别图标签条件的新数值门槛。其他权、具体半不变量及其值仍可能有用，但必须证明它们如何约束所有交换化提升。

此处结论是经典实现理论与 [L2] 的直接特化；不作原创定理声称。King [L1] 原文使用相反的权号约定，故引用时必须同步翻转符号。

## 4. 本轮核对：固定线性系统的矩阵扩张没有额外可解性

非交换秩中的矩阵 blow-up 非常有力，但不能把它与已固定来源后的普通线性方程混为一谈。

**命题 4.1。** 对有限维复线性映射 \(L:Z\to Y\)、\(b\in Y\) 以及任意 \(d\ge1\)，

\[
b\in\operatorname{im}L
\iff
b\otimes I_d\in\operatorname{im}(L\otimes\operatorname{id}_{M_d}).
\tag{4.1}
\]

**证明。** 若 \(Lz=b\)，则 \((L\otimes\operatorname{id})(z\otimes I_d)=b\otimes I_d\)。反过来，若矩阵值未知量 \(\mathsf Z\in Z\otimes M_d\) 满足右侧，施加 \(\operatorname{id}_Y\otimes\operatorname{tr}/d\) 得到

\[
L\left((\operatorname{id}_Z\otimes\operatorname{tr}/d)(\mathsf Z)\right)=b.
\tag{4.2}
\]

此外，由向量空间上的张量函子精确性，

\[
\ker(L\otimes\operatorname{id})=\ker L\otimes M_d,
\quad
\operatorname{coker}(L\otimes\operatorname{id})
\cong\operatorname{coker}L\otimes M_d.
\tag{4.3}
\]

若有线性对偶证书 \(\Lambda L=0\)、\(\Lambda b\ne0\)，则
\(\Lambda\otimes\operatorname{tr}/d\) 是扩张系统的同样证书。证毕。

特别地，将式 (1.2) 的每个标量未知数换成 \(d\times d\) 矩阵，同时把右端换为 \(b\otimes I_d\)，不会改变可行性。

### 4.1 与真正非交换秩现象的区别

[L3, Theorem 1.4] 的 blow-up 对象是矩阵铅笔

\[
\mathcal A(Z)=\sum_i A_i\otimes Z_i,
\tag{4.4}
\]

并优化其秩或可逆性。可逆性是非线性行列式条件；它不是“常系数线性方程的解能否扩域”。例如标量斜对称铅笔

\[
\begin{pmatrix}0&z_1&z_2\\-z_1&0&z_3\\-z_2&-z_3&0\end{pmatrix}
\tag{4.5}
\]

始终奇异。代入

\[
D_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
D_2=\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
D_3=\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]

所得 \(6\times6\) 块矩阵

\[
\begin{pmatrix}0&D_1&D_2\\-D_1&0&D_3\\-D_2&-D_3&0\end{pmatrix}
\]

行列式为 1。这与 (4.1) 完全相容，因为二者的问题不同。

[L4] 的 \(\operatorname{ncext}(\alpha,W)\) 还允许一般表示的维数变为 \(d\alpha\)，然后对一般位置的表示求渐近值。它并非保持 \(u,h\) 固定的 \(L\otimes\operatorname{id}\)。若要在当前目标中变动来源或引入非中心未知量，必须重建相容流及其预算；不能把 [L4] 的 max–min 公式直接当成固定残差系统的新解法或新障碍。

## 5. 每个线性障碍都能写成 Ext：准确，但单独不增加下界信息

对箭图 \(1\to2\)，取两个表示

\[
V=(\mathbb C\to0),\qquad W=(Z\xrightarrow{L}Y).
\tag{5.1}
\]

则

\[
\operatorname{Hom}_Q(V,W)\cong\ker L,
\qquad
\operatorname{Ext}_Q^1(V,W)\cong Y/\operatorname{im}L.
\tag{5.2}
\]

第一式由箭头方块交换条件直接得到。第二式可不引用抽象同调定理而直接证明。任何短正合列

\[
0\longrightarrow W\longrightarrow E\longrightarrow V\longrightarrow0
\tag{5.3}
\]

在各顶点作为向量空间都可分裂，故可把中间表示写成

\[
E=\left(Z\oplus\mathbb C\xrightarrow{[L\ b]}Y\right).
\tag{5.4}
\]

变换向量空间分裂只会将 \(b\) 换成 \(b+Lz\)。作为表示的分裂存在，当且仅当存在截面 \(v\mapsto(zv,v)\) 使 \(Lz+b=0\)。这恰好给出 (5.2)。

因此式 (1.2) 的障碍 \([b_{u,h}]\in\operatorname{coker}\mathcal L_{u,h}\) 可以精确理解为一个 Ext 类。它在改变前向特解时不变：改变特解会将 \(b\) 平移一个 \(\operatorname{im}\mathcal L\) 元素。改变核基也不改变这个余核类。

但任何普通线性系统都具有上述 Ext 解释，所以仅建立这个解释没有证明目标端的下界。要产生数值信息，仍须利用该 Ext 类、未知节点来源和图标签系数之间的特殊关系。

## 6. 有序实现理论为何不能直接从交换化输出恢复转移

### 6.1 可以严格使用的文献结论

[L2, Theorem 5.1 与 Corollary 5.2] 将完整有序路径数据 \(q\) 的最小实现描述为

\[
P\longrightarrow\operatorname{Im}q\longrightarrow I.
\tag{6.1}
\]

这里 \(P,I\) 分别为适当的投射与内射表示；所有路径分别保留。节点最小维数是对应路径 Hankel 矩阵 \(q^{(i)}\) 的秩。固定秩上界的完整路径数据组成闭集。

[L5, Appendix B, Theorems 10—12] 给出有限有序 Hankel 的平坦延拓条件

\[
\operatorname{rank}H_{N,N}
=\operatorname{rank}H_{N,N+1}
=\operatorname{rank}H_{N+1,N}.
\tag{6.2}
\]

满足它时，存在维数为上述秩的 \(2N+1\) 阶部分实现，且其最小实现可达、可观测并在同构意义下唯一。其具体算法通过同一列空间上的移位求解 \(\Gamma A_\sigma=\Gamma_\sigma\)。

这些都是可严格迁移的“同一状态空间上的全部移位必须相容”的结构。限制在于：交换化输出只给出多种有序路径系数之和，未指定上述 Hankel 表。对每个选定提升可以使用定理；不能从输出的单个矩阵秩或局部子空间直接取得定理所需的全部有序数据。

### 6.2 一个直接的非分裂校准

对每个变量组集合 \(S\)，令 \(P_S\) 是使用这些组各一次的所有有序词的自由空间，\(\mathcal H_S\) 为交换组多线性系数空间。交换化

\[
c_S:P_S\to\mathcal H_S
\tag{6.3}
\]

与每条“追加一个新组字母”的箭头相容。但若至少有两个非零组，则这套映射不存在保持全部单箭头的截面 \(j\)，且 \(j_\varnothing(1)=1\)。

**证明。** 取不同组的字母 \(x,y\)。单字母箭头迫使 \(j_{\{x\}}(x)=x\)、\(j_{\{y\}}(y)=y\)。沿先 \(x\) 后 \(y\) 的路径要求 \(j_{\{x,y\}}(xy)=xy\)；沿先 \(y\) 后 \(x\) 的路径要求同一向量等于 \(yx\)。但两个有序词在 \(P_{\{x,y\}}\) 中线性独立，矛盾。证毕。

对称化 \(xy\mapsto(xy+yx)/2\) 是向量空间截面，却不保持每一条追加箭头。于是“先对输出对称化，再把经典有序 Hankel 状态实现搬过来”并非免费步骤。这与上轮已知的不同计算顺序不必形成交换方块一致；不应把这个小引理包装成全新下界。

## 7. 对固定目标的实际结论

本轮这些子结果没有改变参数门槛，也没有证明 \(\beta(T_{H,n})\ge n^{\omega(\log k)}\)。它们把一个候选迁移的必要要求具体化：

- 完整有序路径数据、相干复系数与共同移位关系可以进入证书；逐箭头正数据和 King 锥不足以识别输出的精确标签零条件。
- 已固定来源后的共同残差系统已经是线性可行性。矩阵扩张与 Ext 解释不会自动提高它的障碍强度。
- 对每个固定有序提升，最小实现有成熟的 Hankel／双框架理论。决定性量词仍是所有交换化到同一图张量的提升，以及随之变动的所有节点来源。
- 因而根任务当前的目标应继续是：为每个低预算候选来源，构造依赖其完整方向和相位的共同线性对偶证书；或者给出一套同时覆盖所有候选的结构性证书。把相位删去后再估维数无法完成这一步。

根任务另外提出的有限评价证书引理已独立核对：固定 \(P\) 个转移未知数、次数至多 \(k\) 的向量值多项式系统若不可行，则存在至多 \(P+1\) 个点—坐标评价行见证不可行。随机取 \(P+1\) 个完整点、每个坐标在大小 \(Q\) 的网格独立取值，误接受概率至多 \(k(P+1)/Q\)。证明是评价泛函张满有限维列空间的对偶，加一个总次数至多 \(k(P+1)\) 的非零子式与 Schwartz–Zippel。此结论不是本文件的文献主张，也不声称首创；其准确用途是压缩固定候选的不可行证书，不是将随机通过提升为确定可行，更不是解决对所有候选的量词。

## 8. 已实际查阅的原文与使用范围

以下均为作者原文、论文原文或正式会议全文。记录读到的关键部分，不把浏览关键定理说成逐页研读全篇。

### [L1] King 的权稳定性

A. D. King, *Moduli of representations of finite dimensional algebras*, Quarterly Journal of Mathematics **45**(4), 515–530 (1994), DOI [10.1093/qmath/45.4.515](https://doi.org/10.1093/qmath/45.4.515)。

原文：[king.pdf](https://www.math.uni-bielefeld.de/~sek/sem/stability/king.pdf)。实际查阅 Definition 1.1（期刊 p.516）、Proposition 3.1 及其证明（p.521）、Proposition 3.2 与 Theorem 4.1 的语境。所用事实是权半稳定性与所有子表示的权不等式等价。原文权号与本文件相反。

### [L2] 双框架表示与完整路径数据

Marco Armenta, Thomas Brüstle, Souheila Hassoun, Markus Reineke, *Double Framed Moduli Spaces of Quiver Representations*, [arXiv:2109.14589v2](https://arxiv.org/pdf/2109.14589), 11 Oct 2021。

实际查阅 §§2—5，尤其 Lemma 4.1（PDF 第 6 页）、§4 的独立输入／输出框架、Theorem 5.1 的证明（PDF 第 7—9 页）与 Corollary 5.2（PDF 第 10 页）。它把完整路径数据的最小状态解释为像表示，并给出节点路径 Hankel 秩条件。本文件仅使用这些实现与最小性部分；没有从其闭性结论推断交换化后像集的闭性。

### [L3] 算子缩放与非交换秩

Ankit Garg, Leonid Gurvits, Rafael Oliveira, Avi Wigderson, *Operator Scaling: Theory and Applications*, Foundations of Computational Mathematics **20**, 223–290 (2020), DOI [10.1007/s10208-019-09417-z](https://doi.org/10.1007/s10208-019-09417-z)。

作者原文：[GargGOW20.pdf](https://www.math.ias.edu/~avi/PUBLICATIONS/GargGOW20.pdf)。实际查阅引言的定义与主要等价定理、Theorem 1.4（期刊 p.227）、Theorem 1.17、Theorem 1.20，以及容量与系数位复杂度的假设。Theorem 1.4 联系非交换奇异性、所有矩阵 blow-up 奇异、shrunk subspace、CP 秩下降与 null cone。它不把有任意复常数的单位代价门数自动转成有限位复杂度界。

### [L4] 非交换秩与箭图半稳定性

Alana Huszar, *Non-commutative Rank and Semi-stability of Quiver Representations*, [arXiv:2111.00039v1](https://arxiv.org/pdf/2111.00039), 29 Oct 2021。

实际查阅 §2 的定义与 §4 的 Definition 4.3（PDF 第 11 页）、Proposition 4.4、Corollary 4.5、Theorems 4.6（PDF 第 12—13 页）与 4.8（PDF 第 13 页）及相关推导。关键对象是一般位置表示维数增大后的渐近 Hom／Ext。Theorem 4.6 将相应 ncext 写成对子商表示的 Euler 权最大值。此处只用于辨认适用量词，不将其套到固定标量线性系统。

### [L5] 有序 Hankel 的部分实现

Mihály Petreczky, Jan H. van Schuppen, *Partial-realization theory and algorithms for linear switched systems: A formal power series approach*, [arXiv:1010.5160v1](https://ir.cwi.nl/pub/17977/17977A.pdf), 25 Oct 2010；期刊版 Automatica **47**(10), 2177–2189 (2011), DOI [10.1016/j.automatica.2011.08.013](https://doi.org/10.1016/j.automatica.2011.08.013)。

实际查阅 Appendix B 的 Theorems 10—12（PDF 第 52—54 页）、Algorithm 3，以及移位构造的证明段落。平坦秩条件 (B.2)/(B.11) 使用所有相关有序词，推出共享有限状态和唯一最小部分实现。不能只凭交换化的总和恢复其输入数据。

### [L6] 箭图半稳定性的算法

Yuni Iwamasa, Taihei Oki, Tasuku Soma, *Algorithmic Aspects of Semistability of Quiver Representations*, ICALP 2025, LIPIcs **334**, 99:1–99:18, DOI [10.4230/LIPIcs.ICALP.2025.99](https://doi.org/10.4230/LIPIcs.ICALP.2025.99)。

原文：[LIPIcs.ICALP.2025.99.pdf](https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/LIPIcs.ICALP.2025.99/LIPIcs.ICALP.2025.99.pdf)。实际查阅引言 Theorems 1.1 与 1.4、King 判据及算法输入条件。它可以核查已给表示的权不等式；该判据本身不记录目标的指定路径系数。

### [L7] ABP 的闭性范围校准

Markus Bläser, Christian Ikenmeyer, Meena Mahajan, Anurag Pandey, Nitin Saurabh, *Algebraic Branching Programs, Border Complexity, and Tangent Spaces*, CCC 2020, LIPIcs **169**, Article 21。

原文：[LIPIcs.CCC.2020.21.pdf](https://drops.dagstuhl.de/storage/00lipics/lipics-vol169-ccc2020/LIPIcs.CCC.2020.21/LIPIcs.CCC.2020.21.pdf)。实际查阅摘要与模型定义、主要结论的适用范围。非交换单源单汇、trace ABP、交换单调模型的闭性行为不同，不能把其中的闭性结论直接转用于允许任意复抵消的交换 ABP。

### [L8] 张量网络文献（由图约束子任务主读）

Matthias Christandl, Vladimir Lysikov, Vincent Steffan, Albert H. Werner, Freek Witteveen, *The resource theory of tensor networks*, Quantum **8**, 1560 (2024), [arXiv:2307.07394v3](https://arxiv.org/html/2307.07394v3)。§2.1 的超图 GHZ 构造可用于表达当前目标。此处没有核实所谓“Definition 11”，不得引用该编号。

Shawn X. Cui, Michael H. Freedman, Or Sattath, Richard Stong, Greg Minton, *Quantum Max-flow/Min-cut*, [arXiv:1508.04644v3](https://arxiv.org/pdf/1508.04644)。Theorem 3.8 的等式适用独立可选局部张量以及共同整数幂容量；§4 单独讨论共享同一张量时的差异。图约束子任务提供了准确范围校准，本文件不据此导出新的图目标下界。

### 不使用的已撤稿输入

Kush 的 ECCC TR26-043／arXiv:2604.00746 已于 2026 年 5 月撤稿，本轮不以其主张为定理。不能将其与 Chatterjee–Kush–Saraf–Shpilka 的 CCC 2024 sum-of-ordered-ABP 论文混淆；后者由根任务另行核对。

## 9. 精确复算

附带 `phase_blind_check.py` 仅核对命题 2.1 的有限矩阵等式、四状态的子表示清单，以及式 (4.5) 的具体 blow-up 行列式。完整一般证明在正文，程序不替代证明。

## 10. 补充核对：目标的对角环面对称性不能直接规范化最优流

根任务提出的另一个自然路线是：图目标有标签对角环面对称性，能否把任意最优流变成标签坐标兼容的流，而不增加总节点秩？本节只给出严格可证的障碍；不把尚未证明的等预算规范化当作推论。

在式 (2.1) 取 \(\lambda=1\)，则

\[
p=x_1y_1+x_2y_2,\qquad
F_x=\frac12(x_1+x_2)(y_1+y_2),\qquad
F_y=\frac12(x_1-x_2)(y_1-y_2).
\tag{10.1}
\]

这是第 2 节已经证明全局最优、总节点秩为 4 的精确流。目标对环面

\[
D(t):\quad x_i\mapsto t_i x_i,\qquad y_i\mapsto t_i^{-1}y_i
\quad (i=1,2)
\tag{10.2}
\]

不变。

### 10.1 Reynolds 投影确实会增加最优流的总节点秩

令 \(\mathcal R\) 是该环面的零权投影，等价于紧环面上的平均。它将 \(x_i y_j\) 投影为 \(\delta_{ij}x_i y_i\)，故

\[
\mathcal R(F_x)=\mathcal R(F_y)=\tfrac12p.
\tag{10.3}
\]

输入时两个中间节点张量各有切分秩 1，输出时各有切分秩 2。因此两个端点继续各计 1 时，总节点秩由 4 增为 6。这个增加发生在全局最优的实际流上。由线性性保持 \(F_x+F_y=p\)，并不等于保持低秩或同一预算的相容实现。

这个例子也可取任意 \(N\)：令 \(p_N=\sum_{i=1}^N x_iy_i\)，\(P=\mathbf1\mathbf1^T/N\)，用中间节点矩阵 \(P\)、\(I-P\) 构成全局最优流。原中间总秩为 \(1+(N-1)=N\)，Reynolds 后为 \(N+N=2N\)。它显示即便先做到全局最小，平均也不具备秩不增保证。

### 10.2 非平凡一参数环面作用没有有限节点张量极限

代入 \(t_i=\tau^{a_i}\)，有

\[
\begin{aligned}
D(\tau)F_x
&=\tfrac12\bigl(p+\tau^{a_1-a_2}x_1y_2+\tau^{a_2-a_1}x_2y_1\bigr),\\
D(\tau)F_y
&=\tfrac12\bigl(p-\tau^{a_1-a_2}x_1y_2-\tau^{a_2-a_1}x_2y_1\bigr).
\end{aligned}
\tag{10.4}
\]

若 \(a_1\ne a_2\)，两个相反指数中有一个为负，且对应系数非零。所以两个节点张量均没有 \(\tau\to0\) 的有限仿射极限；其发散项只在两节点相加时抵消。若 \(a_1=a_2\)，作用对节点张量本来就平凡，不会获得新的标签坐标兼容性。

内部状态规范变换不会改变张量 \(F_S=h_Su_S\)，所以不能通过内部规范消除 (10.4) 的发散。这说明对固定目标应用一参数群时，不能省去对跨节点发散抵消的控制。

例如 \(a_1=1,a_2=0\) 时，分别射影化或先乘 \(\tau\) 后取极限，会得到

\[
\lim_{\tau\to0}\tau D(\tau)F_x=\tfrac12x_2y_1,
\qquad
\lim_{\tau\to0}\tau D(\tau)F_y=-\tfrac12x_2y_1.
\tag{10.5}
\]

这两个初始项之和为零。原来的非零目标在被丢掉的更高阶层中。因此射影固定点或初始形式的存在，不能自动保留原仿射端点条件。

### 10.3 这个例子没有证明什么

对该两组目标，确实还存在同预算的标签兼容流

\[
F'_x=x_1y_1,\qquad F'_y=x_2y_2.
\tag{10.6}
\]

所以本例不反驳“某个等预算标签兼容实现存在”的命题，更不反驳扩张图上的任何特定存在性结论。它严格反驳的是两条自动推理：逐项 Reynolds 保秩；或对任意最优流选一个非平凡目标对称一参数群，就可直接取有限低秩极限。

若要使用图目标的环面对称性，尚需一条真正的重构论证：从所有跨节点发散与高阶抵消中保留完整目标，并证明重构后的总节点秩预算。一般不增预算的论证本轮没有找到。

### 10.4 可直接证明的正面接口：有序提升本身不变时，最小实现可分级

设标签环面 \(D\) 对每个物理字母作字符作用，且某个完整有序提升 \(q\) 本身为零权向量。对节点 \(S\)，路径 Hankel 矩阵 \(H_S(q)\) 的列以全部 \(S\) 前缀有序词标记，行以补集后缀词标记。将列按前缀字符 \(\chi\) 分组，行按后缀字符 \(\psi\) 分组。因为 \(q\) 为零权，有

\[
H_S(q)_{v,u}=0\quad\text{当 }\chi_u\psi_v\ne1.
\tag{10.7}
\]

所以 \(H_S(q)\) 是按互逆字符配对的块对角矩阵；其核与像都是 \(D\)-分级空间。最小实现可取全部前缀空间商去该核，或等价地取 Hankel 像。追加物理字母 \(a\) 的转移把字符 \(\chi\) 送到 \(\chi\chi_a\)，并由路径 Hankel 的移位一致性在商空间上良定。因此规范最小实现按权分级，而其节点维数仍恰为

\[
r_S(q)=\operatorname{rank}H_S(q).
\tag{10.8}
\]

这说明当**完整有序提升本身**具备对称性时，无需增加节点秩即可使用权结构。这是 [L2] 的像实现与对角权分解的直接推导。

输出交换化 \(\operatorname{comm}(q)=p\) 不变并不够：式 (2.2) 在 \(\lambda=1\) 时含有非零的 \(x_1y_2\) 与 \(y_2x_1\) 有序系数，它们有同一个非零字符，交换化时才互相抵消。所以该 \(q\) 本身不为零权，尽管 \(p\) 不变。平均后 \(\mathcal Rq\) 确为不变提升，但本例的节点秩随之由 4 增到 6。

“存在某个同预算的不变有序提升”因此是一个额外问题，既不由输出对称性推出，也不由已给提升的最小性推出。本文件不引入它作为新的目标猜想；这里只标明经典对称最小实现理论可以使用的准确位置。对于特定图环面，权块是否已经等价于所需的纯标签块，还需检查所选字符是否区分那些标签，不能由“分级”二字直接断言。

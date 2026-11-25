# 单侧标签覆盖：独立审核、谱障碍与来源增强的必要阶数

状态：2026-11-07。本笔记由文献审核分支独立推导，供主报告整合。以下反例适用于当前未限制 L 的全称命题；电路大小很大，不构成多项式大小电路，也不否定只在 L≤n^C 假设下提出的覆盖命题。原覆盖计数正确。

## 1. 覆盖计数与量词

取全部平衡侧 S，而非只取无向切分的一个代表。令 t=ceil((log k)^2)，d≥1。对固定 S,Q，空间 H_{S,alpha} 具有两两不交的系数支撑。因此从每个非零交空间 V_S^[d]∩H_{S,alpha} 中选一个非零向量，所得向量线性独立，标签数至多 dim V_S^[d]。

一个 alpha 对均匀完整顶点赋值 phi 的覆盖概率恰为 n^{-t}。所以

\[
\Pr[\mathrm{covered}]
\le n^{-t}\sum_S\binom{|\partial S|}{t}\dim V_S^{[d]}
\le \binom vt n^{-t}(L+1)^{2d}.
\]

若覆盖≥1/2，

\[
\log_n(L+1)\ge \frac{t}{2d}
-\frac{\log(2\binom vt)}{2d\log n}.
\]

当 v=O(k), k=Theta(log n), d≤c log k 时，第二项趋于0，第一项至少 (1/(2c)+o(1))log k。因此用户给出的充分性和参数推导成立。c 必须是与 n,L、具体电路和常数无关的统一常数。

## 2. 用一个标签比特定义共同谱次数

设 n=2m，标签写为 a=(epsilon,beta)，其中 epsilon∈F_2, beta∈[m]。对每条 e=uw，定义单比特 Walsh 线性形式

\[
Y_e^{\beta_u,\beta_w;p,q}
=\sum_{\epsilon,\eta\in\mathbb F_2}
(-1)^{p\epsilon+q\eta}
X_e{}_{(\epsilon,\beta_u),(\eta,\beta_w)}.
\]

这些 Y 构成每个完整边变量组的线性基；每个 Y 只含四个原变量。
对 S⊆E 和 u∈V 定义酉对合 U_{S,u}：同时翻转所有 e∈S 关联于 u 的端点标签的 epsilon 比特，保持 beta 不变。不同顶点的 U 彼此交换。

对一个 Y 基单项式，其顶点角色（syndrome）为

\[
\sigma_S(b)_u=\sum_{e\in S:e\ni u}b_{u,e}\pmod2,
\qquad U_{S,u}Y_b=(-1)^{\sigma_S(b)_u}Y_b.
\]

定义低角色次数空间

\[
\mathcal D_{S,r}
=\bigoplus_{\sigma:\ |\sigma|\le r}\mathcal H_{S,\sigma}^{\rm eig}.
\]

其中 |sigma| 是非零顶点数。该定义使用实际系数空间上的正交谱分解，不需要选择某个有条件数的源基。

若 A∩B=∅，则角色逐顶点相加，故

\[
\mathcal D_{A,r}\cdot\mathcal D_{B,s}
\subseteq\mathcal D_{A\cup B,r+s}.
\tag{2.1}
\]

任意线性组合都不能产生原先谱支撑之外的角色。

## 3. 纯标签方向的精确与稳健排除

### 定理（任意纯标签块与低谱次数空间的夹角）

设 Q⊆V(S)，|Q|=t，alpha∈[n]^Q。对任意 g∈H_{S,alpha}，有

\[
\|P_{\mathcal D_{S,r}}g\|_2^2
\le \theta(t,r)\|g\|_2^2,
\qquad
\theta(t,r):=2^{-t}\sum_{j=0}^{\min(r,t)}\binom tj.
\tag{3.1}
\]

特别地，r<t 时

\[
\mathcal D_{S,r}\cap H_{S,\alpha}=\{0\}.
\tag{3.2}
\]

**证明。** 对 A⊆Q 记 U_A=∏_{u∈A}U_{S,u}。由于 g 在 Q 上固定完整标签，U_Ag 分别支撑在 alpha 的不同比特翻转标签块中，故 2^t 个向量 U_Ag 两两正交、范数相同。

对 Q 上任意角色 lambda∈F_2^Q，正交角色投影为

\[
\Pi_{Q,\lambda}
=2^{-t}\sum_{A\subseteq Q}(-1)^{\lambda\cdot1_A}U_A.
\]

因上述正交性，

\[
\|\Pi_{Q,\lambda}g\|_2^2
=2^{-2t}\sum_{A\subseteq Q}\|U_Ag\|_2^2
=2^{-t}\|g\|_2^2.
\tag{3.3}
\]

总角色重≤r 蕴含 Q 上角色重≤r，所以

\[
P_{\mathcal D_{S,r}}
\preceq\sum_{\lambda:\ |\lambda|\le r}\Pi_{Q,\lambda}.
\]

相加式(3.3)得到(3.1)。若 g 同时属于 D_{S,r} 且 r<t，则左侧为||g||²而theta<1，因此g=0。证毕。

进一步，对于任何 V⊆D_{S,r}，

\[
\|P_VP_{H_{S,\alpha}}\|_{op}^2\le\theta(t,r).
\tag{3.4}
\]

若 1≤r≤t/2，二项式熵界给出

\[
\theta(t,r)\le
\exp\!\left[-t\log2+r\log(et/r)\right].
\tag{3.5}
\]

在 r=O(log k),t=Theta(log²k) 时，平方重叠至多 exp(-(log2+o(1))t)。因此接下来反例不是由发散系数或极端条件数造成的：低阶来源空间与每个纯标签块在角度上也被分开。

## 4. 实际精确电路及全部门源的四次谱上界

局部Fourier反演直接给出

\[
T_{H,n}=2^{v-2k}
\sum_{\beta:V\to[m]}
\sum_{b\in C_2}
\prod_{e=uw}Y_e^{\beta(u),\beta(w);b_{u,e},b_{w,e}},
\tag{4.1}
\]

其中

\[
C_2=\{b\in\mathbb F_2^{2k}:\ \sum_{e\ni u}b_{u,e}=0\ \forall u\},
\qquad |C_2|=2^{2k-v}.
\]

证明：把每个原 X 用四项逆变换展开；对每个顶点的 epsilon 求和得到 2×其局部奇偶校验指示，整体因子是2^{v-2k}。beta保持为原顶点标签。

共有 M=m^v2^{2k-v} 个词。对每个 b，在每个顶点把 b_{u,e}=1 的关联半边按固定规则两两配对。由局部校验，配对总能完成。构造辅助多重图 K_b：其顶点是原边 E；每个半边配对成为一条辅助边，带原顶点 u 的标签。每条原边仅有两个端点，所以 K_b 最大度≤2，分量都是路径、环或孤立点。

依次列出全部分量，并沿每个路径/环的顺序列出其顶点，得到边序 pi_b。任何前缀P只部分截断至多一个分量，故跨前缀的辅助边至多2条。

对每个原顶点 u，sigma_P(b)_u 正好是带标签 u 的跨前缀辅助边数模2。因此

\[
|\sigma_P(b)|\le2 \quad\text{对每个前缀P},
\qquad |\sigma_E(b)|=0.
\tag{4.2}
\]

每个 Fourier 词按 pi_b 做二输入链乘，再对全部(beta,b)求和，最后乘归一化常数。这是精确的组多线性电路；可共享原变量及 Y 线性形式，但跨词的非空高阶乘积节点保持独立。大小

\[
L=O(kn^2+kM).
\tag{4.3}
\]

全部常数只需±1及2^{v-2k}，所以构造在有理数域上成立。

### 全部原门、全部门对响应的审计

每个非空原门 f_g 都在 D_{I_g,2}：单边线性形式在至多两个顶点有非零角色；链乘前缀满足(4.2)；最终整词和处角色为零。

对任意原门对(u,g)，q_{u,g}必须包括空类型常数端口的响应。分情况：

1. **u,g在同一个乘积链，g是非空高阶前缀。** 响应是两个嵌套前缀之差上的 Fourier 单项式；sigma等于两个前缀sigma之和，重≤4。
2. **g是某个单边线性子电路的非空门，u是一个前缀。** 对该端口求导删除整个边因子，乘上一个标量。删除一条边只改变该边两个端点的角色。因此前缀重≤2变为≤4。原变量输入共享产生多条路径时，逐项具有同一上界，求和不增加谱支撑。
3. **g为空类型的常数端口。** 线性形式对常数端口求导，会把至多一条边上的 Y 换成另一单边线性形式（最简单为某个X）。每个展开项只改变同一条边的两个端点角色，因此上界仍是2+2=4，而不是2+2+2。若该常数在多处使用，路径导数是这些单次替换的和，仍在同一低次数空间。可完全复制各标量节点以简化祖先关系。
4. **u是最终整词求和的某个节点。** 对不共享的高阶前缀，响应为一个后缀；对共享输入或常数端口，响应为若干整词删边/替换边的和。相应上界分别≤2、≤2，均≤4。
5. **u位于单边线性子电路。** 响应为空类型，或仍是单边多项式；上界≤2。

从而每个非空门对来源满足

\[
q_{u,g}\in D_{I_u\setminus I_g,4}.
\tag{4.4}
\]

原重子门前沿在每条乘积链上停止于平衡前缀，h_g^fr是其后缀乘归一化常数，故也在次数≤2的空间。若相同门有多条到达路径，其部分和仍保持该谱支撑界。

所以正式来源族

\[
Z=\{f_g\}\cup\{q_{u,g}\}\cup\{h_g^{fr}\}
\]

全部满足 degree≤4。由(2.1)，

\[
\boxed{V_S^{[d]}\subseteq D_{S,4d}.}
\tag{4.5}
\]

结合第3节，对所有S、所有Q⊆V(S)、所有alpha，只要|Q|>4d，就有

\[
\boxed{V_S^{[d]}\cap H_{S,\alpha}=\{0\}.}
\tag{4.6}
\]

这当然包括所有平衡S及Q⊆∂_H S。令d≤c log k,t=ceil(log²k)，充分大k时t>4d，用户的覆盖概率恰为0。

该构造适用于任何无孤立点图，包括指定扩张图；无需改变H。L是n^{Theta(k)}级，因而该结论不能用来宣称存在多项式大小计算T的电路。

### 两项稳健性

(a) 把实际反向累积电路的中间节点也加入来源，不会自动摆脱障碍。这些节点是同一词路径贡献的部分和；各贡献在上面的删边、替换边或前缀差分类内，仍具有≤4的角色次数。这里未声称对反向电路再任意迭代求所有门对响应仍维持常数4。

(b) 若希望每个词的product-depth为O(log k)，可以对同一pi_b采用连续区间的平衡乘法树。每个区间的角色重≤4，嵌套区间差至多8；常数/输入端口至多增加2。因此正式来源保守满足degree≤8，t>8d仍覆盖0。这仅指这种明确的逐词平衡化，不声称任何混合不同词的深度缩减都保留障碍。

## 5. 来源增强的必要阶数

### 一般谱次数条件

如果某个新增来源族的每个非空来源属于D_{I(z),r0}，则至多d个不交来源乘积张成的空间仍在D_{S,r0 d}。因此生成任何非零纯t标签方向的必要条件是

\[
\boxed{r_0d\ge t.}
\tag{5.1}
\]

这是必要条件，不是充分条件。

### 混合输入导数

若 p(X)∈D_{S,r}，对一个原输入变量X_e(a,b)求导会删除该边组因子。每个Fourier项的角色只可能在e的两个端点改变，故

\[
\partial_{X_e(a,b)}p\in D_{S\setminus\{e\},r+2}.
\tag{5.2}
\]

对组多线性多项式，非零p阶混合输入导数只能涉及p个不同边组。因此所有阶数≤p的输入导数落在次数≤r+2p的空间。

特别地：

- T的完整角色次数为0，因此T的p阶输入导数次数≤2p。
- 将本反例原门源全部增广为其阶数≤p的混合输入导数，所有新来源次数≤4+2p。

于是增强后的单侧空间要出现纯t标签方向，至少需要

\[
(4+2p)d\ge t.
\tag{5.3}
\]

当d=O(log k),t=Theta(log²k)时，固定p不足；必要p=Omega(log k)。不能把该必要阶数写成足够阶数，更不能未经核算就认为全部这些导数拥有可支付的联合源数。

## 6. 已读原文及精确迁移范围

### 可直接支撑所用基础结构

1. G. David Forney, Jr., *Codes on Graphs: Duality and MacWilliams Identities*, arXiv:0911.5508v4. 原文 https://arxiv.org/pdf/0911.5508 。§3.1（PDF pp9–10）给出角色正交与线性码指示函数Fourier变换为对偶码指示函数；§3.5给出一般normal factor graph duality；§4.1给出exact weight generating functions。检索refs：turn781view1、turn783view1、turn783view0。这里的单比特Fourier展开属于这一标准对偶思想；适配词边序、全部门对谱界和覆盖反例由本轮另行证明。

2. G. David Forney, Jr., Pascal O. Vontobel, *Partition Functions of Normal Factor Graphs*, arXiv:1102.0316. 原文 https://arxiv.org/pdf/1102.0316 。§V，PDF p6，给出NFG Fourier对偶及局部变换保持分配函数的证明，包含有环图。检索refs turn781view0、turn783view2。

3. Ran Raz, Amir Shpilka, Amir Yehudayoff, *A Lower Bound for the Size of Syntactically Multilinear Arithmetic Circuits*. 原文 https://www.wisdom.weizmann.ac.il/~ranraz/publications/Psyntmult.pdf 。§3 Theorem3.1：全部一阶导数可在≤5倍大小的syntactically multilinear电路共同生成，导数输出不含被微分变量；Lemma3.3更精确保留可相乘变量关系。检索refs turn781view2、turn782view4。原文的size按边计，不把其常数与本报告按节点计数混用。此结果保证共同导数电路存在，不保证纯标签方向。

4. Mrinal Kumar, Rafael Oliveira, Ramprasad Saptharishi, *Towards Optimal Depth Reductions for Syntactically Multilinear Circuits*, ICALP2019, DOI10.4230/LIPIcs.ICALP.2019.78。原文 https://drops.dagstuhl.de/storage/00lipics/lipics-vol132-icalp2019/LIPIcs.ICALP.2019.78/LIPIcs.ICALP.2019.78.pdf 。Definition13和Lemma14：gate quotient沿right-heavy支定义，并与snipped parse trees对应；§3处理frontier edges。检索refs turn781view3、turn782view2。此gate quotient不等于本题的全部路径导数q；不能混用。

### 特别排除的最新文献误用

Deepanshu Kush, *An Unconditional Barrier for Proving Multilinear Algebraic Branching Program Lower Bounds*, arXiv:2604.00746 / ECCC TR26-043。ECCC https://eccc.weizmann.ac.il/report/2026/043/ 的2026-05-11修订说明明确承认Lemma4.1条件概率/滤过缺口，并说全部结果依赖该引理。检索ref turn773search1。不能用其搜索摘要作为已证的无条件barrier。本轮反例不依赖该文。

## 7. 结论边界

本轮否定的是未限制L、对每个实际精确电路都要求单侧纯标签覆盖的命题，且反例保留全部原门对响应及原前沿乘数。它没有产生一般电路下界，也没有证伪“对每个固定C，仅当L≤n^C时才强迫覆盖”的版本。

谱机制说明精确的一致系数可以由低角色次数、适配排序的Fourier词共同产生，而这些来源无需在低阶乘积中形成任何强局域标签方向。若继续使用当前空间，必须加入实质的大小假设并证明该类低角色计算在小规模中不能发生；或者明确加入能够突破角色次数带宽的来源，并重新收费。

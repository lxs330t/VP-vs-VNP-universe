# 同源缺陷、跨切分修正与有限阶精确提升：本轮分支结果

2026-11-06。本文为主报告的理论分支笔记。没有证明或证伪用户针对精确图目标的最优重组命题。闭合的是：可变阶数的理想邻域反例；一种自然跨切分修正的精确秩反例；以及相关代数结构的成本边界。

## 1. 对象和两个理想

设 $H=(U\sqcup W,E)$ 是无孤立顶点的二分图，$k=|E|$、$m=|V|$，$n\ge2$。记普通多项式环为

$$R=\mathbb C[X^{(e)}_{ab}:e\in E,\ a,b\in[n]].$$

设 $J_{\rm grp}$ 由同一边变量组内任意两个变量的乘积生成。组平方零代数为

$$\mathcal A=R/J_{\rm grp}=\bigoplus_{S\subseteq E}\mathcal H_S.$$

另定义普通环中的不一致单项式理想

$$J_H=\langle X^{(e)}_{\alpha}X^{(f)}_{\beta}:e\ne f\text{ 关联同一顶点 }v,\ \alpha(v)\ne\beta(v)\rangle.$$

令 $I_H$ 为 $J_H$ 在 $\mathcal A$ 中的像。下面不只证明模 $I_H^r$ 的结论，实际证明了普通环中更强的 $J_H^r$ 归属，再传到组平方零商。这避免把不同理想的幂混用。

对完整 incidence 标签 $\lambda$，记

$$M_\lambda=\prod_{e=uv}X^{(e)}_{\lambda(u,e),\lambda(v,e)}.$$

一个顶点是坏的，当且仅当它的全部关联 incidence 标签并非相同。记坏顶点数为 $b(\lambda)$。图目标为

$$T=T_{H,n}=\sum_{b(\lambda)=0}M_\lambda.$$

对每个顶点 $v$，令 $P_v$ 是系数投影，保留 $v$ 处一致的单项式，删除该顶点不一致的单项式。所有 $P_v$ 在单项式基上对角，故两两交换。对 $K\subseteq V$，记

$$P_K=\prod_{v\in K}P_v,\qquad B_v=I-P_v.$$

本节的 $I$ 表示恒等算子时只在 $B_v=I-P_v$ 中使用；理想统一写 $I_H$。

定义廉价原始多项式

$$U_0=\prod_{e\in E}\left(\sum_{a,b=1}^nX^{(e)}_{ab}\right).$$

它的全部完整组多线性系数为 $1$，有 $kn^2-1$ 门的 read-once 公式，并且 $P_VU_0=T$。

## 2. 主定理：任意可变阶 $r$ 的小电路理想提升

**定理 A（有限阶精确提升的显式反例）。** 设 $r\ge1$、$q=2r-2<m$。定义

$$F_r=\sum_{\substack{J\subseteq V\\|J|\le q}}(-1)^{|J|}\left(\prod_{v\in J}B_v\right)U_0.\tag{A1}$$

则：

1. $F_r\in\mathcal H_E$；全部合法系数为 $1$。
2. 对 $b=b(\lambda)\ge1$，

$$[M_\lambda]F_r=
\begin{cases}
0,&1\le b\le q,\\
\binom{b-1}{q},&b\ge q+1.
\end{cases}\tag{A2}$$

3. 在普通多项式环中，$F_r-T\in J_H^r$；从而在 $\mathcal A$ 中，$F_r\equiv T\pmod{I_H^r}$。
4. $F_r$ 有语法组多线性电路，且下列门数界的常数不依赖于 $r$：

$$L_r\le 2kn^2+(k+2)\sum_{j=0}^{q}\binom mj n^j
\le2kn^2+(k+2)(q+1)(mn)^q.\tag{A3}$$

5. 若每个顶点度至少二，则 $F_r\ne T$。特别适用于显式三正则二分扩张图族。它甚至是一个输出系数全部非负的反例，但其小电路允许带符号的求和。

### 2.1 完整系数证明

每个 $B_v$ 在基单项式 $M_\lambda$ 上的特征值为 $1$（$v$ 坏）或 $0$（$v$ 好）。因此

$$[M_\lambda]F_r=\sum_{j=0}^{\min(q,b)}(-1)^j\binom bj.\tag{A4}$$

若 $b=0$，该和为 $1$。对 $b\ge1$，利用 Pascal 恒等式逐项消去得

$$\sum_{j=0}^{q}(-1)^j\binom bj=(-1)^q\binom{b-1}{q},\tag{A5}$$

并按 $q>b-1$ 时二项式系数为零约定。因为 $q=2r-2$ 为偶数，得到 (A2)。这一步同时确定所有应出现、应消失以及仍未消失的系数；没有使用近似。

### 2.2 理想幂归属的构造性证明

若 $M_\lambda$ 在 $F_r-T$ 中系数非零，则由 (A2)

$$b(\lambda)\ge q+1=2r-1.$$

坏顶点被二分成 $U$ 侧和 $W$ 侧，至少一侧包含 $r$ 个坏顶点。任选该侧的 $r$ 个不同坏顶点 $v_1,\ldots,v_r$。在每个 $v_i$ 选择两条标签不一致的关联边 $e_i,f_i$，令

$$m_i=X^{(e_i)}_{\lambda|e_i}X^{(f_i)}_{\lambda|f_i}\in J_H.$$

同一二分侧的不同顶点不共享边，所以这 $r$ 个坏二次因子使用 $2r$ 个不同边组，且

$$m_1\cdots m_r\mid M_\lambda.$$

故 $M_\lambda\in J_H^r$。逐单项式线性求和即得 $F_r-T\in J_H^r$。因所选坏因子支持互不相交，它们在组平方零商中仍非零，传入 $I_H^r$ 也没有任何额外假设。

**精确理想阶与 matching。** 为一个固定 $M_\lambda$ 构造冲突图 $G_\lambda$：它的顶点是原边组 $E$，若 $e,f$ 在某共同顶点的标签不同，就连接 $e,f$。由于 $M_\lambda$ 对每条原边只取一个变量，

$$\max\{a\ge0:M_\lambda\in J_H^a\}
=\nu_{\rm match}(G_\lambda).\tag{A2'}$$

右边是普通图最大匹配数，不是本项目的三次驻值成本 $\nu$。证明是单项式整除：$r$ 个坏二次生成元的乘积整除 $M_\lambda$，当且仅当它们对应 $r$ 条两两不交的冲突边。

在三正则二分图中，常数 $2$ 对这套坏顶点计数截断是锋利的。选 $r-1$ 条互不相交的完美匹配边，把这些边的两个端点标签都设为 $2$，其他 incidence 标签都为 $1$。恰有 $2r-2$ 个坏顶点；任何坏二次因子都须使用至少一条被选择的边，因此冲突图匹配数至多 $r-1$。另一方面，从每条被选择的边选其左端点及一条非匹配邻边，得到 $r-1$ 条不交冲突边，故理想阶恰为 $r-1$。于是若在 (A1) 中使用 $q\le2r-3$，该单项式的系数 $(-1)^q\binom{2r-3}{q}$ 非零，误差不属于 $J_H^r$。这一锋利性只针对按坏顶点数的同类截断，不断言所有构造都需要该次数。

### 2.3 一个明确非零的非法系数

若最小度至少二，可以在每个顶点独立选择一条 incidence 标签为 $1$、另一条为 $2$，剩余 incidence 任意。每条原边的两个端点标签本来就是独立指定的，因此这些顶点选择总能同时实现一个完整单项式 $M_*$。所有 $m$ 个顶点都坏，故

$$[M_*]F_r=\binom{m-1}{2r-2}>0,\qquad [M_*]T=0.\tag{A6}$$

所以反例不是恰好等于目标的形式表达。若允许度一顶点，则将这一非等同性条件改成 $q<|\{v:d_v\ge2\}|$；理想幂归属与门数界不变。

### 2.4 普通算术电路的显式构造与联合预算

不能把 (A1) 中的投影当作免费算子。先展开 $B_v=I-P_v$ 并合并相同的 $P_K$。对 $j=|K|\le q$，其系数为

$$\begin{aligned}
c_{q,j}
&=\sum_{\ell=j}^{q}(-1)^{\ell+j}\binom{m-j}{\ell-j}\\
&=(-1)^{q-j}\binom{m-j-1}{q-j}.
\end{aligned}\tag{A7}$$

因此

$$F_r=\sum_{\substack{K\subseteq V\\|K|\le q}}c_{q,|K|}\,P_KU_0.\tag{A8}$$

给定 $K$ 和标签 $\alpha:K\to[n]$，对每条边定义线性形式

$$L_{e,\alpha}=
\begin{cases}
\sum_{a,b}X^{(e)}_{ab},&u,v\notin K,\\
\sum_bX^{(e)}_{\alpha(u),b},&u\in K,\ v\notin K,\\
\sum_aX^{(e)}_{a,\alpha(v)},&u\notin K,\ v\in K,\\
X^{(e)}_{\alpha(u),\alpha(v)},&u,v\in K.
\end{cases}\tag{A9}$$

那么

$$P_KU_0=\sum_{\alpha:K\to[n]}\prod_{e\in E}L_{e,\alpha}.\tag{A10}$$

任意满足 $K$ 上一致性的单项式只对应一个 $\alpha$，故没有归一化因子，也没有过计数。

全部边行和、列和、总和可共同预计算。每边行和 $n(n-1)$ 门、列和 $n(n-1)$ 门、用行和再形成总和 $n-1$ 门，总数小于 $2kn^2$。对于一个 $|K|=j$，每个 $\alpha$ 的乘积用 $k-1$ 门，$n^j$ 项求和用 $n^j-1$ 门，合计 $kn^j-1$。最后给每个 $K$ 乘系数并求和，安全预算为每项两门。得到 (A3)。所有乘法严格使用不交边组，故该电路语法组多线性。

如果要同时生成 $F_1,\ldots,F_R$，同样可共享所有 $P_KU_0$，其中 $|K|\le2R-2$，得到

$$L_{\rm joint}\le2kn^2+(k+2R)\sum_{j=0}^{2R-2}\binom mj n^j.\tag{A11}$$

这个联合预算同样没有把投影或高阶响应作为免费资源。

## 3. 主定理的参数后果：任何有限阶放宽的定量上限

这里使用的覆盖引理是：若 $Q=\sum_{i=1}^{R}A_iB_i$ 与 $T$ 模 $I_H$ 同余，每个非零乘积在其切分的至少 $t$ 个边界顶点上共同固定标签，则

$$R\ge n^t.\tag{B1}$$

证明只用合法系数全为 $1$：一项在固定的 $t$ 个顶点最多覆盖 $n^{m-t}$ 个合法赋值，所有 $n^m$ 个合法赋值都必须被覆盖。其余非法系数不受限制；复系数抵消也不能创造支持之外的单项式。

其实这一计数只要求每一项的**合法支持**落在某个固定了 $t$ 个顶点具体标签的 cylinder 内；不必要求两侧全部单项式都强 pin。若某一侧因子已经固定这些标签，也足够。所以以下 no-go 对这个更弱的输出要求仍成立。仅说合法部分“一致”则没有任何新增内容：合法单项式按定义已经一致，必须固定一个具体的标签赋值。

考虑一种比用户原命题更强的输入放宽：假定 $F$ 只有一个 $L$ 门电路，且

$$F-T\in I_H^{r(k)}$$

就声称能重组为（甚至只需输出一个模 $I_H$ 与 $T$ 同余的 $Q$）

$$R\le\exp(Ak\log(k+2))\,L^{B\log(k+2)}\tag{B2}$$

个 $t(k)$-pin 平衡乘积，$A,B$ 为与 $k,n,r$ 无关的常数。

**定理 B（有限理想阶信息的定量不充分性）。** 在 $k=\Theta(\log n)$、$q=2r-2<m$、最小度至少二的二分图族上，如果

$$\frac{t(k)}{(r(k)+1)\log(k+2)}\longrightarrow\infty,\tag{B3}$$

那么上述放宽版本不成立。

**证明。** 代入定理 A 的真实小电路 $F_r$。无孤立点给 $m\le2k$，且 $q<2k$。从 (A3) 得到统一于 $r$ 的估计

$$\log_n L_r\le2r+O\left(\frac{r\log(k+2)}{\log n}\right)+O(1).\tag{B4}$$

所有隐常数绝不依赖于 $r$。由于 $k=\Theta(\log n)$，(B2) 的右边满足

$$\begin{aligned}
\log_n R
&\le A\frac{k\log(k+2)}{\log n}
 +B\log(k+2)\log_n L_r\\
&=O((r+1)\log(k+2)).
\end{aligned}\tag{B5}$$

另一方面 (B1) 给 $\log_nR\ge t(k)$，与 (B3) 矛盾。

特别地：

- 仅保留固定 $r$ 阶的 $I_H$-adic 信息，不能据此推出 $t=\omega(\log k)$ 的这种重组。
- 若要求 $t=\gamma k$，上述放宽版本至少需要 $r=\Omega(k/\log k)$。
- 若只要求 $t=\Theta((\log k)^2)$，它至少需要 $r=\Omega(\log k)$。

“至少需要”的量词是对这种只用 $F\equiv T\pmod{I_H^r}$ 作为目标精确信息、并声称 (B2) 的放宽版本。它没有证明原精确命题中的任何算法必然要显式计算这么高阶的理想展开。原命题知道 $F=T$，远强于任意有限阶同余，因此没有被反驳。

这个结果也不是普通 Taylor 展开阶数的直接结论。$I_H$-adic filtration 是这里指定的不一致单项式理想的幂；若讨论几何邻域，应在普通环的 $J_H^r$ 版本中明确采用该 scheme 理想。

该构造没有附赠 $F_r-T\in J_H^r$ 的小普通算术电路成员证书；若还假设能用小电路生成全部普通环系数并精确重构这个差，那么从小 $F_r$ 可直接恢复小 $T$，那已经是另一个额外资源假设。定理 B 严格针对只保留有限阶同余条件的放宽。

作为终点校准，$J_H^r$ 的非零单项式次数至少为 $2r$，所以对次数恰为 $k$ 的输出，若 $r>k/2$，$F-T\in J_H^r$ 自动强制 $F=T$。这只说明 $O(k)$ 阶的形式信息足以恢复精确条件，没有供应低成本处理这些信息的方法。

## 4. 短共同缺陷证书仍不能控制自然跨切分修正秩

这一节给一个真正同源、全部门非零、投影状态也已支付成本的反例。它否定一个自然的中间引理，不否定针对 $T$ 的最优共同重组。

设 $H$ 为三正则二分图，$k=3h$。由 Hall 定理有完美匹配 $S$；删去它剩二正则二分图，又有完美匹配 $S'$。因此 $S,S'$ 不交，$|S|=|S'|=k/3$，每个顶点都跨这两个切分。

令

$$\ell_e=\sum_{a,b}X^{(e)}_{ab},\qquad
U_0=\prod_e\ell_e,\qquad
M=\prod_eX^{(e)}_{11}.$$

分别按 $S$ 和 $S'$ 的切分计算两个不同的乘法树 $U_1,U_2$，它们共享所有 $\ell_e$，但根门不同。最后计算

$$F=(M+U_1)-U_2=M.\tag{C1}$$

全部中间门非零。总门数可精确计为

$$L=k(n^2-1)+3(k-1)+3=kn^2+2k.\tag{C2}$$

三个乘法树分别是 $U_1,U_2,M$；最后的负号计一乘法、两次求和计两加法。

取 $Q\subseteq U$，$1\le t=|Q|\le k/3$。为三个树选择对应平衡停止门，按 cut 合并可取

$$F_S=M+U_0,\qquad F_{S'}=-U_0,$$

因此 $\operatorname{rank}_S F_S+\operatorname{rank}_{S'}F_{S'}\le3$。

最自然的共同修正是

$$E_S=(I-P_Q)U_0,\qquad E_{S'}=-(I-P_Q)U_0.\tag{C3}$$

它满足 $E_S+E_{S'}=0$，而 $G_S=F_S-E_S=M+P_QU_0$、$G_{S'}=F_{S'}-E_{S'}=-P_QU_0$ 都在 $Q$ 一致。

**定理 C（规范修正的精确秩）。**

$$\operatorname{rank}_S E_S
=\operatorname{rank}_{S'}E_{S'}=n^t,\qquad
\sum\operatorname{rank}E=2n^t.\tag{C4}$$

**证明。** 固定一个完美匹配 cut $S$。因为每个 $v\in Q$ 在 $S$ 中只有一条关联边，左因子 $\prod_{e\in S}\ell_e$ 可按 $Q$ 标签分成 $n^t$ 个不交非零切片 $a_\alpha$，其中 $\alpha\in[n]^Q$。记右侧全因子为 $b$，右侧 $Q$ 一致且标签为 $\alpha$ 的切片为 $b_\alpha$。于是

$$E_S=\sum_{\alpha\in[n]^Q}a_\alpha(b-b_\alpha),$$

给秩上界 $n^t$。在左右两侧分别为每个 $\alpha$ 选一个内部一致的代表单项式，其他顶点取标签 $1$。所得系数子矩阵是

$$J_{n^t}-I_{n^t}.$$

其特征值为 $n^t-1,-1,\ldots,-1$，当 $n\ge2,t\ge1$ 时可逆。因此秩下界也是 $n^t$。对 $S'$ 相同。

### 4.1 在这个反例里投影状态不是隐藏资源

由于 $Q$ 全在同一二分侧，它的星互不共享边。对于任意边集 $A$，

$$P_Q^A\prod_{e\in A}\ell_e
=\prod_{u\in Q:A\cap E(u)\ne\varnothing}
\left(\sum_a\prod_{e\in A\cap E(u)}\sum_bX^{(e)}_{ab}\right)
\prod_{e\in A:\ e\text{ 不关联 }Q}\ell_e.\tag{C5}$$

每个度三顶点只有至多七个非空子星。预计算全部行和以及所有这些子星，用 $O(kn^2+kn)$ 门。对 (C1) 的每个原乘法树门，将对应子星相乘，至多额外 $O(k)$ 门；原乘法树门总数为 $O(k)$。原边和内部的加法门不需要投影。加上最上层求和与负号，全部投影门值 $C_g^Q$ 的联合预算为

$$\sigma_Q=O(kn^2+k^2),\tag{C6}$$

常数绝对。因而同一 DAG 的局部缺陷和反向系数

$$\Delta_g^Q=C_a^QC_b^Q-C_g^Q,\quad
E_g^Q=E_a^QF_b+C_a^QE_b^Q+\Delta_g^Q$$

以及

$$\sum_gK_g^Q\Delta_g^Q=0\tag{C7}$$

都有 $\sigma_Q+12L=O(kn^2+k^2)$ 的真实联合电路。

当 $k=\Theta(\log n)$、$t=\gamma k$（$0<\gamma\le1/3$）时，(C4) 为 $n^{\Theta(k)}$，而任何固定常数 $A,B$ 下

$$\exp(Ak\log k)(L+\sigma_Q)^{B\log k}=n^{O(\log k)}.$$

故“短同源缺陷证书，且投影门值已廉价生成，就能上界这组规范跨切分修正秩”为假。

### 4.2 这一反例没有证明什么

最佳共同修正可以直接取

$$E_S'=U_0,\qquad E_{S'}'=-U_0,$$

于是留下 $G_S'=M$、$G_{S'}'=0$，修正总秩仅为 $2$。因此此例绝不否定低成本最优共同重组的存在性。它精确指出：必须同时处理所有 cut 之间可整块删除的零关系；逐 cut 投影、或仅用同源缺陷证书的生成门数给投影修正收费，都不能完成这一步。

该电路输出的是一个合法单项式 $M$，不是完整图目标 $T$。所以一个只对精确 $T$ 成立、实质利用其全部合法系数为一的定理，并未被这个反例否定。这个 scope 必须在主文明确保留。

## 5. Torus-equivariant 线性重traction 的唯一性

对于 $Q\subseteq V$，选参考边 $e_v$。让一个代数 torus 作用在变量上，使完整单项式的权为各个

$$\mathbf1_{\lambda(v,e)=a}-\mathbf1_{\lambda(v,e_v)=a},\qquad v\in Q,\ e\ne e_v,\ a\in[n].$$

这可由给非参考 incidence 标签 $a$ 乘独立尺度 $t_{v,e,a}$，并给参考 incidence 标签 $a$ 乘 $\prod_{e\ne e_v}t_{v,e,a}^{-1}$ 实现。完整组多线性空间的零权部分恰为 $Q$-一致空间。

令 $\mathcal H_E=\bigoplus_\chi V_\chi$ 为权分解。若线性映射 $R:\mathcal H_E\to V_0$ 与 torus 作用交换，且在 $V_0$ 上为恒等，则

$$R|_{V_\chi}=0\quad(\chi\ne0),\qquad R|_{V_0}=I.$$

因为对 $x\in V_\chi$，有 $R(t\cdot x)=\chi(t)R(x)$，同时目标空间作用平凡，所以 $R(t\cdot x)=R(x)$；选择 $\chi(t)\ne1$ 即得 $R(x)=0$。因此这样的线性 retraction 唯一，正是 $P_Q$。

所以第4节的规范修正爆炸不能通过改选另一个仍然 torus-equivariant 的线性投影消除。该结论只针对线性、逐 cut 的对称投影，不排除依赖整个电路的非线性重组、非等变中间状态或跨 cut 相互转移。

## 6. 商代数的精确表示与低阶 syzygy 校准

令 $D=\operatorname{Fun}([n]^V,\mathbb C)$，$e_{v,a}$ 为顶点标签的指标幂等元；令 $Z=\mathbb C[z_e:e\in E]/(z_e^2:e\in E)$。有代数同态

$$\theta:R\to D\otimes Z,\qquad
X^{(e=uv)}_{ab}\mapsto z_e e_{u,a}e_{v,b}.\tag{D1}$$

其核恰为 $J_{\rm grp}+J_H$。证明：这些生成元确在核内；商的标准单项式由 $(S,\phi:V(S)\to[n])$ 参数化，其像是 $z_S$ 乘互不相交的标签 cylinder 指标函数，故对每个 $S$ 线性独立，不同 $S$ 也因 $z_S$ 独立而分开。

在最高组次数上，

$$\theta(U_0)=\theta(T)=z_E\cdot1.$$

因此商中的简单生成并没有记录一个精确普通多项式 lift 的成本。第2节进一步表明：即使保存任意固定阶、乃至缓慢增长阶的理想邻域，仍有明确廉价 lift。

此外，$J_{\rm grp}+J_H$ 有 $O(\Delta kn^4)$ 个二次单项式生成元。任何单项式生成集都是任意单项式序下的 Gröbner 基；其一阶 syzygy 模由

$$\frac{\operatorname{lcm}(m_i,m_j)}{m_i}e_i
-\frac{\operatorname{lcm}(m_i,m_j)}{m_j}e_j\tag{D2}$$

生成，关系总次数至多四。自含证明：逐多次数 $\beta$ 分解一个 syzygy，所有 $m_i\mid X^\beta$ 的坐标系数和为零，因此由两两差生成；每个差都是 (D2) 乘 $X^\beta/\operatorname{lcm}(m_i,m_j)$。

这说明仅提高“理想生成元次数”或“第一层关系次数”不会发现所需的共同生成障碍。真正未控制的是把实际缺陷表达为这些生成元时的系数电路，以及在所有允许零关系中选择低跨切分秩代表的成本。不能把 (D2) 的低次数误写为本轮所需的低门数正规化。

## 7. 文献迁移边界与准确原文

1. **Grochow–Pitassi, Circuit complexity, proof complexity, and polynomial identity testing: The ideal proof system**, JACM 2018；已读作者长稿 §6.1 Lemma 6.1、§6.2。Hilbert-like certificates 构成一个 syzygy 模的陪集；作者明确要求下界性质在加任意 syzygy 后仍保留。本题的跨 cut 修正也必须在零关系陪集中优化，不能只给一个规范代表收费。此处只是结构类比，不声称本题已被归约为 IPS 或从 IPS 得到下界。
   - https://www.cs.toronto.edu/~toni/Papers/jacm-gp.pdf
   - 浏览原文：turn701view1、turn705view4（root 引用前自行 open）。

2. **Bürgisser–Doğan–Makam–Walter–Wigderson, Polynomial Time Algorithms in Invariant Theory for Torus Actions**, CCC 2021, Article 32, DOI 10.4230/LIPIcs.CCC.2021.32；已读 §1.1、§1.3、Theorem 1.3、Corollary 1.4。其高效生成的是 Laurent/rational invariants，允许 division；不提供一般 polynomial invariant 或 Reynolds projection 的廉价电路。本文第5节自行证明线性 retraction 唯一性，不借文献声称它有小电路。
   - https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.32/LIPIcs.CCC.2021.32.pdf
   - 浏览原文：turn701view2、turn705view5。

3. **Werner M. Seiler, Taylor and Lyubeznik Resolutions via Gröbner Bases**, Journal of Symbolic Computation 34(6), 597–608 (2002), DOI 10.1006/jsco.2002.0573。Taylor resolution 为低次单项式关系提供标准背景；(D2) 在本文给出不依赖该文的完整证明。
   - https://www.mathematik.uni-kassel.de/~seiler/Papers/PDF/Taylor.pdf
   - https://arxiv.org/abs/math/0208246

4. **V. Arvind–Partha Mukhopadhyay, The ideal membership problem and polynomial identity testing**, Information and Computation 208(4), 351–363 (2010), DOI 10.1016/j.ic.2009.06.003。其结果区分恒定数量单项式生成元与一般数量生成元；不能把“理想是单项式理想”直接解释成对 succinct input 的无成本 membership/normal form。
   - https://eccc.weizmann.ac.il/report/2007/095/revision/1/download/

5. **Tuomas Hakoniemi–Nutan Limaye–Iddo Tzameret, Hard CNF Instances for Ideal Proof Systems**, arXiv:2605.04544 (2026)。已读引言的模型与 §1 归约说明：其 rank-based feasible interpolation 使用 roABP 的固定分割及低维接口，不适用于这里一般 DAG 跨切分修正。没有据此引入新的未经证明的模型模拟。
   - https://arxiv.org/pdf/2605.04544

## 8. 复算及结论状态

程序 `check_ideal_power_lifts.py` 对 $K_{3,3},n=2$ 枚举全部 $4^9=262144$ 个完整 incidence 单项式：核对 $r=1,2,3$ 的系数、构造每个非零误差单项式的 $r$ 个不交坏二次因子；再在包含正负整数的输入上比较独立的系数枚举求值和标签限制电路求值。另核对 $J_{n^t}-I$ 在 $n=2,3$、$t=1,2,3$ 的精确秩。详见 JSON 结果。

已证：定理 A、B、C；线性等变 retraction 的唯一性；理想商表示及低次 syzygy 校准。

未证：精确计算 $T$ 的一般小 DAG 是否存在低成本 partial-pinning 重组；所有跨切分零关系中是否存在修正秩为 $\exp(O(k\log k))L^{O(\log k)}$ 的代表；VP 与 VNP 的分离。

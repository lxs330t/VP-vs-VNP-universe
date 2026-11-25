# 2026 年 10 月 30 日至 11 月 10 日的 VP/VNP 路线原文账本

审计日期：2026-11-25。范围：本次重新取得的历史报告原文；起点为 Jet Recovery / Joint Structure，终点为 Source28 Joint Certificates。10 月 16—20 日的 FRO、最初立方模型以及原始任务的区别，另由主报告说明。

本文的页码一律是 **PDF 的物理页码**，包含封面与目录，因此可能比页脚页码大一。文末列出源文件。这里逐项核对了所引用的定义、关键证明和最终未闭合命题，未声称重新验证约五百页历史报告的每个推导，也未把有限计算记录当作渐近定理的证明。日期指报告日期，不是文献优先权认定。

## 1. 读完原文后最重要的三项判断

**第一，早期路线真正缺少的是“一般小电路必须支付的联合生成成本”，不是再证明某个响应矩阵很大。** 10 月 30 日已经有从一般共享算术电路到正则立方临界值模型的双向多项式模拟；完整有限 Taylor 数据也已与输出电路复杂度多项式等价。共同二次理想给出了一个确实适用于全部实现的结构量，但它有环境维数的多项式上限。短阶响应还存在一个共同的廉价完成。这些结论解释了为什么把状态空间、全部导数或共同核写得更完整，并不自行产生一般电路下界。[JR, pp. 3–4, 8, 17–18；JS, pp. 6–7, 12–15, 18]

**第二，11 月 4 日已经完成了同态图张量到 rook 多项式的克隆插值归约。** 其关键正是下降阶乘的最低克隆次数强迫同一顶点的 incidence 使用相同逻辑标签。11 月 24 日再展开这个机制，应记为重新推导、简化或补充边界复杂度及参数核算；不能记为第一次在项目中发现。11 月 4 日真正停下的位置是：对任意复系数、任意混合平衡切分的分解，证明目标图张量的数值下界。归约箭头当时已经存在。[RL, pp. 17–20, Theorem 4.2、Corollary 4.8；p. 31, (67)–(68)]

**第三，11 月 8—10 日的共同来源、相容流和证书系统是精确的计算模型刻画，不是已得到的下界。** 最后留下的命题是：每一个低预算来源族都无法生成目标，而不是“某一个候选失败可以检查”或“某一指定前后配对存在障碍”。Forward Completion 原文甚至证明：前向来源一旦通过全部递推并到达终点，就已经给出同预算的真实计算；可以重做后向响应得到相容完成。因此，单个非零障碍类不能再向这套已成功的前向预算收费。[FC, pp. 5–8, Theorem 2.2、Corollaries 2.4–2.5；SC28, pp. 3, 18–19, (28)]

这些都是截至对应历史日期的状态。11 月 24 日 OA 新论文及今天的推论，应单独标明为后来获得的外部输入及本轮归约；不能把历史未闭合命题追认成当时已经证明，也不能把当时的“尚无下界”沿用为今天的最终状态。

## 2. 共同记号与模型变化

历史主线工作在特征零，通常取 $\mathbb C$；电路无除法、非一致、允许任意复常数、共享和抵消。以下三个资源不是同一个量：

| 量 | 定义与保留的信息 | 已证的电路方向 |
|---|---|---|
| $\nu(p)$ | 正则立方势函数产生多项式临界值 $p$ 所需的最少辅助变量 | $\nu(p)\le2s(p)$，且 $s(p)\le C(N+\nu(p)+1)^4(d+1)^2$ |
| $\operatorname{bpr}(T)$ | 任意平衡二切分乘积之和的最少项数；每项可用不同切分，因子计算免费 | 对 $k$ 组多线性输出，$\operatorname{bpr}(T)\le2^k(k+1)^2s(T)$ |
| $\beta(p)$ | 按已读组集合分类、路径可选择不同读取顺序的组多线性 ABP 的最小总状态数 | 一般电路先变为 $L\le2\cdot3^k(s+1)$ 的组多线性电路，再有 $\beta(p)\le(L+1)^{A\log(k+1)}$ |

前两行的原文是 [JS, p. 4；RL, pp. 3–4, 19–20]；第三行的原文是 [FC, pp. 3–4, 18]。$\beta$ 保留共同顺序和转移，因而比一个任意前沿分解多了生成信息，但电路到它的预算含 $O(\log k)$ 指数损失。把研究对象从 bpr 换成 $\beta$，不能继续沿用 bpr 的线性门数阈值。

历史图目标为

$$
T_{H,n}(X)=\sum_{\phi:V(H)\to[n]}\prod_{e=uv\in E(H)}X^{(e)}_{\phi(u),\phi(v)}.
$$

这里 $k=|E(H)|$ 是变量组数，每组有 $n^2$ 个变量；**party 是边，求和标签在顶点上**。按 incidence 腿展开后，它是顶点 GHZ/COPY 因子的乘积，再将同一条边的两条腿归为一个 party。目标要求所有合法半边标签赋值的系数为 1，所有非法赋值的系数为 0，二者缺一不可。[RL, pp. 16–17；FC, p. 3]

## 3. 从立方模型到对数阶 rook：最早未闭合箭头

### 3.1 Jet Recovery，10 月 30 日：恢复闭合，但恢复不是困难性证明

正则模型要求

$$
A_Y(0,y_0)=0,\qquad A_{YY}(0,y_0)\text{ 可逆},\qquad A(X,y(X))=p(X),
$$

且 $\deg A\le3$。有 $L$ 维有限交换代数 $B$ 和 Frobenius 泛函 $\tau$ 时，若外部替换保原点且关于 $X$ 线性，原文直接构造

$$
\nu(\tau(p(\Theta)))\le ML,
$$

辅助 Hessian 为 $H_0\otimes G_\tau$。任意读出可用双倍预算。多点有限 jet 可由原电路在截断环上共同生成；足够的 Hermite 数据又能恢复原输出。单个奇异仿射 jet 也有明确阈值：若逆矩阵最大极点阶为 $e$，则 $J>de$ 足以恢复次数至多 $d$ 的原输出，且恢复电路成本已计入。[JR, p. 4, Direct $ML$ lift；p. 8, Proposition “Circuit equivalence of intrinsic jets and outputs”；pp. 9–10, Inverse-pole recovery]

因此第一处不能直接走的箭头是

$$
\text{完整 jet 可忠实恢复输出}
\quad\not\Longrightarrow\quad
\text{完整 jet 的联合生成需要很多状态}.
$$

它提供了一个正确的成本传输接口；下界仍须由额外的、目标相关的独立估计供给。若只是把“最小共同 jet 复杂度”定义为新量，容易得到与原电路最小化等价的问题。[JR, pp. 17–18]

### 3.2 Joint Structure，10 月 30 日：共同理想真正成立，亦有严格天花板

消去线性状态项后，存在同一组二次式 $q_1,\ldots,q_M$，使

$$
p-p_{\le3}\in(q_1,\ldots,q_M)^2,
\qquad
p-p_{\le3}=\sum_{i,j}q_iq_jb_{ij}(X).
$$

对参数次数 $R$ 的保原点线性变形 $C(T)X$，所有节点、所有 Taylor 阶共同满足

$$
\rho_2(\text{全部高阶响应})\le(2R+1)\nu(p).
$$

这是对全部实现有效的联合必要条件。然而原文紧接着证明

$$
\rho_2(\mathcal G)\le\binom{N+1}{2}
$$

对每个响应族都成立。对 $n\times n$ permanent，$N=n^2$，所以该指标无法给出超过 $O(n^4)$ 的辅助下界。被丢掉的不是“响应是否同源”，而是系数 $b_{ij}$ 的共同计算成本。[JS, p. 6, Theorems 3.2、3.4, (5)–(7)；p. 7, Proposition 3.5, (8)]

此外，对每个固定 Taylor 长度 $J$，存在一个非负有理加权的稀疏排列单项式和，支持数至多

$$
\sum_{h=0}^{J-1}\binom nh^2h!,
$$

同时匹配 permanent 在**整个秩至多一矩阵簇**上所有阶数小于 $J$ 的普通偏导。它是一个共同完成，不是每条路径另造一个输出。固定 $J$ 时它有多项式大小单调电路；所以“全部秩一基点上的固定短 jet”也不能单独识别困难输出。该结论没有覆盖增长的 $J$，也没有推出秩二数据一般电路易算。[JS, pp. 12–15, Theorem 6.1]

在恰有每行、每列一个变量的输出类 $\mathcal D_n$ 中，最后两个窗口已经恢复原难题：

$$
\mathcal H_{n,n-2}=\operatorname{per}_n+\mathbb C\det_n,
\qquad
\mathcal H_{n,n-1}=\{\operatorname{per}_n\}.
$$

但“高窗口已经同样困难”仍不是该困难的下界证明。[JS, p. 15, Proposition 6.5]

### 3.3 Eta，10 月 31 日：把空泛 completion 问题落实为 rook

$\eta(n,k)$ 是所有 $g\in\mathcal D_n$ 中、在全部秩一基点匹配 permanent 的至多 $k$ 阶偏导者的最小 $\nu(g)$。$\mathcal D_n$ 的精确双多次数条件不能删去。所有这类完成强制同一个响应：

$$
[t^h]g(aJ_n+tX)=a^{n-h}(n-h)!R_{n,h}(X),\qquad h\le k,
$$

$$
R_{n,h}(X)=\sum_{|I|=|J|=h}\operatorname{per}(X[I,J]).
$$

原文处理了原实现可能不在 $J_n$ 正则的问题，给出

$$
\nu(R_{n,h})\le(h+1)\eta(n,k).
$$

[Eta, pp. 8–11, Theorems 2.1、2.3, (9)、(14)]

所证明的参数化分类是

$$
\exists f,C\ \forall n,k:\ \eta(n,k)\le f(k)n^C
\quad\Longleftrightarrow\quad\mathrm{VFPT}=\mathrm{VW}[1],
$$

使用报告明确列出的外部参数化代数复杂度输入。对指定对数窗口，$\eta(n,\lceil\log_2 n\rceil)\le n^{O(1)}$ 还推出全部匹配多项式有 $2^{O(h)}(N+1)^{O(1)}$ 电路。该分类没有证明这些复杂度类分离；对数窗口的反向结论也没有由“任意参数函数 $f$”自动获得。[Eta, pp. 14–16, Theorems 2.7–2.8；pp. 30–31, Theorem 5.2]

因此这一阶段最早未闭合的主箭头已经非常具体：**需要对 $R_{n,\Theta(\log n)}$ 给出一般共享电路下界**。空间维数、Specht 分解、短谱滤子或有效采样程序都没有自动给出该生成多项式的电路成本。

### 3.4 Rook Log，11 月 4 日：归约和电路端已闭合，混合切分目标端未闭合

原文的 Theorem 4.2 对有 $k$ 条边、无孤立点的二分多重图 $H$ 证明：$T_{H,n}$ 是至多

$$
B_H=2^{k-1}\prod_v d_v\le2^{3k-1}
$$

个 $R_{kn,k}$ 的保原点线性投影的线性组合。构造先用颜色变量抽取每条模式边恰一次，再把顶点标签复制 $q_v$ 次；一份半边标签配置产生

$$
\prod_{v,i}(q_v)_{m_{v,i}}.
$$

每个非零下降阶乘都含一个 $q_v$。故取 $[\prod_vq_v]$ 强制每个顶点仅使用一个逻辑标签，留下非零系数

$$
\gamma_H=\prod_v(-1)^{d_v-1}(d_v-1)!.
$$

在 $q_v=1,\ldots,d_v$ 上插值即可。这个机制是 11 月 24 日克隆归约的明确历史先例；今天可新增的是统一克隆参数、不同标签域、精确的 host 大小和 border 成本核算，以及接入新的困难性来源。[RL, pp. 17–18, Theorem 4.2, (29)–(34)]

原文同时证明对所有一般电路

$$
\operatorname{bpr}(f)\le2^k(k+1)^2s(f),
$$

并合成从 $\nu(R_{kn,k})$ 到 $\operatorname{bpr}(T_{H,n})$ 的多项式成本上界。于是 $k=O(\log n)$ 下，若能证明混合平衡分割秩 $n^{\omega(1)}$，rook 和 completion 下界就会跟随。[RL, pp. 19–20, Theorem 4.7、Corollary 4.8, (36)、(38)]

原文还证明所有固定切分秩的精确公式

$$
\operatorname{rank}\operatorname{Flat}_S(T_{H,n})=n^{|\partial_HS|}.
$$

扩张给所有平衡切分指数大秩，却不能推出混合秩大。Theorem 4.10 给出实际廉价单调电路：$\operatorname{bpr}(F)\le m-1$、$s_+(F)=O(m^2q)$，同时每个平衡切分秩至少 $q^{2m/9}$。这不是目标的小电路，而是对“所有 cut 各自大秩就足够”这一推理的严格反例。[RL, pp. 21–22, (40)–(44)]

另一路 exact signed-determinant quadrature 得到了 $n^{\Omega(\log n)}$ 测量数下界，允许复权重；其模型固定为该表示。原文同时给出 weighted homomorphism / treewidth 的一般上界， leading exponent 比该表示测量下界更小，明确说明不能免费迁移到所有电路。epsilon 敏感单调模拟的桥梁也已建立，但目标端要求对**每个正 epsilon**有效，普通非负支持计数无法替代。[RL, pp. 12–15, 23–31]

## 4. 11 月 5 日：从切分多样性到共同 Gram，再到共同退化

| 路线 | 实际得到什么 | 最早仍未闭合的箭头 | 原文定位 |
|---|---|---|---|
| Mixed Cuts | 对实际切分共同细分数 $g$ 证明 $g\log_n r\ge c k$；两个切分有维数无关的原子范数正规化；逐项合法支持模型的精确值为 $n^b$ | 一般分解可有 $g=\Theta(k)$；两个 cut 的正规化不能自动推到全部 cuts。需要对全体混合分解付得起的共同抵消预算 | [MC, pp. 5–12, 14, 17–18, 23–24, 26–29] |
| General Cuts | 同一组来源对所有小块产生目标相关的小正谱/重叠需求；四个固定大块的三个配对可完整正规化 | 需求是必要条件，尚未证明小项数不能同时满足。局部重叠自由因子和逐 party 相乘是两项独立损失；递归深度 $O(\log k)$ 不保证总指数 $O(\log k)$ | [GC, pp. 5–16, 28–30] |
| Homologous Supports | 保留双侧来源后得到有限 Gram 精确等价；固定大小删块测试存在同源假阳性；层状情形和有界细块情形可证明下界 | 将全部局部支撑条件升级为**同一组全局系数**的小成本生成，仍未完成；对一个小矩阵计维数不等于能廉价生成其条目 | [HS, pp. 9, 13–19, 20–23, 38–40] |
| Joint Gram | 若原始真实乘积支撑的总空间环面不变，则 $\chi\le r^3n^{-b}$；可把 border 极限平面取为不变，维数不增 | 不变极限平面未必由少量真实允许原子张成。不能把“平面不变”升级成“有不变的低秩原子基” | [JG, pp. 6–10, 32–34] |
| Crosscut Degenerations | 对任意真实 Laurent 证书证明前缀权数需求至少 $n^b$，并刻画可见单切分块以外的共同残余方向 | 多前缀权数不等于多原子或大电路；尚缺对**最优证书**前缀权数的 $C(k)r^{a(k)}$、$a(k)=o(k)$ 上界 | [CD, pp. 32–35, 43–45, (F1)–(F8)] |

### 4.1 共同 Gram 的精确内容及其限度

给两侧来源 $A_i,B_i$，$\dim A_i,\dim B_i\le p_i$，总预算 $r=\sum_i p_i$。定义

$$
E_i=A_i\otimes B_i,\quad
\Phi:\bigoplus_i E_i\to\mathcal H,\quad
G=\Phi^*\Phi,\quad z=\Phi^*\Psi.
$$

则

$$
\chi=z^*G^+z=\|P_{\operatorname{ran}\Phi}\Psi\|^2,
\qquad \dim G\le r^2.
$$

精确表示要求 $\chi=1$。一个足够的目标相关不等式是

$$
zz^*\preceq C(k)r^{a(k)}n^{-b}G,
\quad a(k)=o(k),\quad \log C(k)=o(k\log n),
$$

但报告明确标为未证。复数抵消能把非常小的 Gram 特征值用于目标放大；“每个单项与目标重叠小”不能替代上述联合控制。[HS, pp. 38–40, (80)–(82)]

Joint Gram 又推进了对称性：可以在 Grassmannian 中固定一个包含目标的极限平面，却不能无成本固定每个原子。甚至

$$
\operatorname{span}\{e_{00},(e_0+\varepsilon e_1)\otimes(e_0+\varepsilon e_1)\}
\longrightarrow
\operatorname{span}\{e_{00},e_{01}+e_{10}\}
$$

已展示“由两个原子逼近的平面”不必在极限中有两个独立秩一方向。原文的固定低次方程、PPT 松弛等也有明确假阳性，不能据其矩阵较小宣称恢复了完整 secant 条件。[JG, pp. 6–10, 16–20, 27–32]

Crosscut 把这个问题继续精确化。可见原始切分块 $U_{\rm vis}$ 只捕获 $\chi\le rn^{-b}$ 的目标质量，所以低预算若存在，必须把几乎全部目标放入共同商方向。这是强必要条件，但仍是“若存在，小表示必须怎样运作”，不是“不存在”。前缀权数对所有真实见证都有下界后，仍要证明存在一个受项数控制的短见证；无用冗余甚至能让简单目标的某份见证出现大量前缀字符。[CD, pp. 43–45]

### 4.2 这里已有一个狭义谱点方法上限

Homologous Supports 通过 EPR 环渐近支配 GHZ 星及一个容量多面体，证明对**原始边 party 格式**，存在同一组平衡原子 $a_\ell$ 和权重 $\lambda_\ell$，使所有 universal spectral points $f$ 同时满足

$$
f(T_{H,n})\le B_{H,n}^{(2)}\prod_\ell f(a_\ell)^{\lambda_\ell}
\le B_{H,n}^{(2)}\sum_\ell\lambda_\ell f(a_\ell),
$$

$$
B_{H,n}^{(2)}\le n^2\exp\!\left(\frac{4k}{\lfloor\sqrt n\rfloor}\right).
$$

故任何这类谱点的非负组合 $\mathcal F$ 用直接比值
$\mathcal F(T)/\sup_{a\in\mathcal A_{\rm bal}}\mathcal F(a)$
证明项数时，在 $k=\Theta(\log n)$ 下最多给 $n^{2+o(1)}$。原文没有说真实 bpr 是多项式，也没有给原目标的小电路；渐近支配不能当单次廉价归约。[HS, pp. 34–38, Theorem 10.2]

这个命题已量化所有相关谱点。对同一旧目标、同一原子族，仅换一种 terminal placement 最后仍诱导一个谱点，不能凭这个词语就绕过上限。与 OA 新方法的真正对象区别见第 7 节。

## 5. 11 月 6—7 日：重新接回真实 DAG，仍缺小成本标签正规化

### Exact Circuit 与 Partial Pin

Exact Circuit 核对了真实门图的前沿、伴随、缺陷和完整系数约束。若分解的每个整项全局合法，边界标签必须固定，项数恰为 $n^b$。问题是能否把任意小电路变成这种形式而只付 $F(k)L^{a(k)}$，$\log F=O(k\log k)$、$a=o(k)$。原文把它明确命名为**未证充分命题**，并给出局部门合法不推出已有前沿合法的反例。[EC, pp. 19–21]

Partial Pin 减弱要求，只固定 $t$ 个边界标签。它证明已有局部一致语义的公式可以无损传到前沿；对满足同一语义、乘法深度 $\delta$ 的电路，明确成本为 $2[8(L+1)]^{\delta+1}$。它没有证明任意小电路都具备该语义，或可廉价改成具备它。[PP, pp. 9–12]

报告最后留下的充分预算是：$t=\lceil(\log k)^2\rceil$，存在零和跨切分修正 $E_S$，使 $F_S-E_S$ 各自在一个 $t$ 点集合上合法，且

$$
\sum_S\operatorname{rank}_S(E_S)
\le e^{Ak\log k}L^{B\log k}.
$$

这条若成立，给 $L\ge n^{\Omega(\log k)}$。它当时没有证明。短 syzygy、廉价缺陷输出和某一个规范修正都不够：一个原文例子的规范修正秩为 $2n^t$，换一个代表只需 2；这反驳的是规范构造，不是否定最优修正。[PP, pp. 19–20, 25–26]

### Joint Correction、Single Side、Full Label

Joint Correction 证明最优修正成本 $D_t(F)$ 与一个只依赖输出的最优一致分解成本 $\Omega_t(T)$ 满足

$$
|D_t(F)-\Omega_t(T)|\le\rho(F)\le L.
$$

全部原门值、全路径响应及前沿乘数可联合计算，生成对象数 $\le L^2+2L$，门数 $\le6L^2$。低阶来源乘积空间满足

$$
\sum_S\dim V_S^{[d]}\le(L+1)^{2d}.
$$

但**目标能进入其低阶纯标签块的张成**仍未证。取 $d=O(\log k)$ 可支付，取 $d=\Theta(k)$ 就吞掉所需优势。[JC, pp. 6, 11–12, 19–20, Theorem 2.1, (4.4)、(4.7)]

Single Side 的 Fourier 构造后来否定了“不加大小条件、对所有精确电路成立”的单侧覆盖，也否定相应双侧来源包含。必须保留反例规模：它本身为 $L=n^{\Theta(k)}$，所以没有反驳只对 $L\le n^C$ 考察的候选，也没有反驳允许来源库之外新因子的最优修正。[SS, pp. 4–5, 11–12]

Full Label 更明确揭示量词：若候选说

$$
\forall C>0\ \exists c_C,N_C\ \forall n\ge N_C:
\quad L\le n^C,\ \mathcal C=T
\Longrightarrow\operatorname{Cov}_{d,t}(\mathcal C)\ge\tfrac12,
$$

其中 $d=c_C\log k$、$t=\Theta(\log^2k)$，则覆盖计数早已迫使这些小电路不存在。反过来，若目标确实超多项式，该候选在每个固定规模窗口中为空真。因而它与该图族最终超多项式下界**逻辑等价**；没有因加“小规模”前提就变成一条已较目标容易的必要性质。该量词也不自动给一个统一 $n^{c\log k}$ 数值下界。[FL, pp. 15–17, (7.1)–(7.8)]

## 6. 11 月 8—10 日：共同来源系统最终停在哪里

### 6.1 从任意提升到真实相容流

Cross Order States 允许不同路径读取不同组顺序。对合法提升，原文精确算出加权路径成本；对中心化后仍逐顺序标签不变的提升也有精确答案。一般提升仍能用非不变、跨顺序的零修正来降秩，不能免费取合法部分或平均。缺陷流和立方相容恒等式虽来自同一 DAG，仍未导出目标端数值增长。[CO, pp. 6–12, 16–17]

Compatible Flows 证明双向语义压缩以及

$$
\beta(p)=\min_{\text{精确相容流 }(F,G)}
\sum_S\operatorname{rank}\operatorname{Flat}_S(F_S).
$$

边流必须在同一节点的最小前后支持中，并满足两侧守恒；这严格强于各层分别正确，但它仍是 $\beta$ 的精确重述。[CF, pp. 6–9, Theorems 2.4、2.6；pp. 30–31]

AA Transfer 记录了实际来源矩阵与同一转移系数的外幂/Gram 恒等式；Joint Kernels 将共同核总维数控制为 $O(R^2)$，固定候选的剩余同源参数控制为 $O(R^3)$。这些是有意义的结构上界，但“有很多方程、少量参数”不是显式目标不可解的证明；也不能忽略这些参数对完整复抵消的作用。[AA, pp. 17–19；JK, pp. 9, 19–20]

### 6.2 Joint Equations 到 Forward Completion 的量词校正

Joint Equations 对固定节点族定义

$$
\mathcal O_j=\ker\sigma_j/(\ker A_j+\ker C_j),
\qquad
\omega_j(F)=[g^+-g^-].
$$

在两侧分别可解且层和正确时，共同边流存在当且仅当 $\omega_j(F)=0$。这是真实且完整的**指定候选**判据。[JE, p. 6, Theorem 2.1；pp. 18–19]

Forward Completion 则给出更直接的等价式。若

$$
U_\varnothing=\mathbb C,\quad U_E=\mathbb Cp,\quad
U_T\subseteq\sum_{e\in T}\mathcal H_e\otimes U_{T-e}
$$

对全部 $T\ne\varnothing$ 成立，选基展开就构成一个恰有 $R=\sum_S\dim U_S$ 个状态的实际程序，全部前后响应可用 $O(NR^2)$ 门共同计算。所以

$$
\boxed{\beta(p)=\min_{\text{全部前向来源递推成立}}\sum_S\dim U_S.}
$$

重算后向并语义压缩，可使每个类型的预算不增。若原节点还满足每层和为 $p$，新旧节点之差形成零和修正，总切分秩 $\le2R$。**这里只保证一般相容，不保证旧 Partial Pin 要求的标签一致性。**[FC, pp. 5–7, Theorem 2.2、Corollaries 2.4–2.5]

因此若一个前向来源已通过全部生成检查，某个任意选择的后向配对仍可能 $\omega\ne0$，但那只能拒绝这个配对。这套来源已经能计算 $p$。全称下界要排除全部来源，不能抓住某一个坏配对结束。[FC, p. 7, §2.4]

### 6.3 Source22 到 Source28：最后是合法像的位置，而不是核的大小

按完整半边坐标的合法/非法部分写

$$
\mu_T=\begin{bmatrix}A_T\\ B_T\end{bmatrix}.
$$

对合法向量 $u$，

$$
u\in\operatorname{im}\mu_T
\iff u\in A_T\ker B_T.
$$

$\ker\mu_T$ 是完整零关系；$\ker B_T$ 允许非法项相消后留下合法输出，两者不能混同。即使知道两种核的维数及合法像维数，也不能决定目标是否在像内：还必须知道该像在完整系数空间中的具体位置。Source22 给出最优 GHZ 来源、廉价全切分满秩来源和满支撑下的目标分离证书等校准。[SC22, pp. 6–8, 15–18, 25–27]

Siegel Methods 从共同非零行列式和多点消失阶数抽取了可迁移的代数接口，也证明已失败候选可选稀疏行列式证书。但来源预算不控制任意复常数的高度；数字标签插值次数不是原电路次数；尚未从任意小来源导出足够多的共同降权修正。[SM, pp. 5–10]

Source28 证明独立半边 Segre 代入保持全部组多线性系数信息；目标在这些点上可按顶点因式求值。因此一个**已经给定实际共同 DAG 的候选**可以单侧随机核验，失败时生成精确分离泛函。它没有把随机检测当成精确计数，也没有把一个候选的证伪变成全称排除。[SC28, pp. 4–6, Theorem 2.3]

最后未证的式 (28) 是

$$
\boxed{
R<n^{c(\log k)^2}
\ \Longrightarrow\
p_{\rm leg}\notin A_E\ker B_E,
}
$$

量词遍历所有已经通过真类型前向包含的来源；若较早包含失败，则在那个类型分离。这个命题仍然承载下界的全部核心强度。[SC28, p. 3, (28)；pp. 18–19, §8.2]

电路编译给精确门槛

$$
\log_n(s+1)\ge
\frac{g(k)}{A\log(k+1)}-
\frac{k\log3+\log3}{\log n}
\quad\text{若 }\beta(T_{H,n})\ge n^{g(k)}.
$$

当 $k=\Theta(\log n)$ 时：$g=\Theta(\log k)$ 只给固定幂；需要 $g=\omega(\log k)$ 才能排除全部多项式；$g=c(\log k)^2$ 给 $s\ge n^{\Omega(\log\log n)}$。这些是条件后果。恢复算子的 $n^{\gamma k}$ 维数、一个高预算坏配对，或参数数 $O(R^3)$ 都不能填入这里的全称下界前提。[FC, pp. 18–19；SC28, p. 19, (8.1)]

## 7. 与 OA 新路线对应时，必须保留的对象区别

### 7.1 两种“图张量”不能直接同名替换

| | 历史目标 $T_{H,n}$ | 本轮用 OA 几何输入构造的 $g_{\Gamma,q}$ |
|---|---|---|
| 求和标签 | $\phi:V(H)\to[n]$ | $\psi:E(\Gamma)\to[q]$ |
| 多项式 | $\sum_\phi\prod_{e=uv}X_e(\phi(u),\phi(v))$ | $\sum_\psi\prod_{v}X_v((\psi(e))_{e\ni v})$ |
| 一个外部 party | 一条边 $e$，有 $n^2$ 个变量 | 一个顶点 $v$，有 $q^{\deg v}$ 个变量 |
| incidence 上的基本资源 | 每个顶点一个 GHZ/COPY 星 | 每条边一个 EPR 线 |
| 平衡切分 | 切模式边集合 | 切模式顶点集合 |

旧公式见 [RL, pp. 16–17；FC, p. 3]。本轮的 $g$ 公式见主报告的图张量构造；这里的对照是结构核算，并不是声称 OA 正文始终使用这个简单 expander $g$。OA 11 月 24 日 circuit 论文的 no-ports 分支还使用加权 minors witness，与我们利用其几何价格输入所作的 EPR 特化应分开归属。[OA-C, pp. 10–13, §3.2]

把 $\Gamma$ 作 incidence subdivision，再用克隆插值送到 rook，可以传递**一般电路复杂度**；替换时会附着顶点变量、使用一致性约束及不均匀标签域。它不保持旧张量的原 party 划分，不把新 $g$ 的任一平衡顶点切分变成旧 $T$ 的同一平衡边切分。因此新的 rook 下界不等于已经证明历史上对指定 $T_{H,n}$ 的所有 bpr、$\beta$、标签修正或前缀正规化猜想。

### 7.2 OA 的共同价格比较究竟增加了什么

原文先提取小电路的平衡切分低秩和，**一次性选定所有项共享的 row/terminal placement**。对每个 cut，两个 suppliers/hubs 可以移到该 cut 对应的位置。秩 $R$ 的项用一条承载 $[R]$ 的 wire 连接两端，再把各 index 输送到固定 row sites；它付出 hub 间价格和 index transport 价格。最后求和再付共享 summand index 的 selector 价格。[OA-C, pp. 10–13, Lemma 3.3、§3.2]

因此不能说每项自由选择了一套 terminals，也不能遗漏 selector。价格公理为

$$
H\left(\sum_{j=1}^L T_j\right)
\le\max_jH(T_j)+\delta(A)\log L.
$$

新论文的球内 diagonal-price 引理给 $\delta(A)=O(r\sqrt{\log |A|})$，并由闭性将比较延至固定格式的边界极限。[OA-C, pp. 7–9, Lemmas 2.1–2.2]

这与历史工作共享“先把小电路变成混合切分和，再寻找共同目标相关估计”的出发点。区别是 OA 提供了可实际比较的**统一几何价格、可移动供应点、付费的共享 selector，以及达到供应价格的特定 witness**；历史工作多数停在应有某个共同范数、Gram 或来源限制，而没有证明目标端与所有低预算候选间的数值缺口。

但 hub 移动本身不是对旧谱点上限的反例。旧上限针对旧目标和旧平衡原子族；新比较使用另一个目标/party 结构，OA 原文还使用 weighted price 和专门 witness。要将结论回传到 rook，必须重新核算 incidence 归约。主报告应把这段新组合，与 OA 外部定理本身分别署明。

### 7.3 新结果能接上哪些旧接口

一旦最新来源审计确认一个指定阶数的 $R_{N,h}$ 一般或 border 电路下界，旧的以下部分可以直接继续使用：

1. $[t^h]\operatorname{per}(J_N+tY)=(N-h)!R_{N,h}(Y)$ 识别全方向局部响应；
2. 一切匹配该响应的共同完成必须通过系数提取生成同一个 $R_{N,h}$；
3. Eta 的 Frobenius/regular-basepoint 核算把响应成本传回完成的 $\nu$；
4. 一般电路与正则立方辅助复杂度的多项式模拟给相应辅助下界。

这里得到的是**过去归约接口终于获得了新的目标端困难性输入**。它无需先证明全部历史正规化候选，也不追认这些候选已真。今天对具体 $h=\lceil\log N\rceil$ 及指数强度的最终陈述，应使用主报告最新 OA 来源审计和参数推导，不能沿用前一日仅存在某固定 $A$ 的历史状态。

## 8. 可供主文使用的一段准确历史结论

从 10 月末到 11 月上旬，这条研究主线已经把“同一个非线性系统的所有响应”变成若干有完整成本核算的数学接口：立方实现与一般共享电路的等价、全方向局部响应与 rook 的联系、克隆插值的图张量归约、混合平衡前沿，以及共同来源和相容流的精确实现。它也逐步排除了固定切分秩、逐点谱、低阶理想、免费标签投影、任意配对障碍等不充分证据。

这些工作没有在当时给出对数阶 rook 的一般超多项式下界。最早的断点在于：联合结构或忠实恢复尚未控制共同生成成本；11 月 4 日之后，断点可具体写为任意混合切分的目标下界；11 月 10 日，它被精确重述为所有低预算来源的合法像都漏掉目标。OA 新结果与本轮新归约的作用，是为某个已闭合的旧接口提供独立的困难性来源，而不是把历史上每一个未证正规化步骤自动证明。

## 原文索引

下表所有路径相对 `history/sources/`。报告标题以目录简称列出；编号仅用于本账本定位。

| 简称 | 报告日期 | PDF 路径 |
|---|---|---|
| JR | 10-30 | `VP_VNP_Jet_Recovery_20261030/VP_VNP_Jet_Recovery_20261030/report.pdf` |
| JS | 10-30 | `VP_VNP_Joint_Structure_20261030/VP_VNP_Joint_Structure_20261030/report.pdf` |
| Eta | 10-31 | `VP_VNP_Eta_20261031/VP_VNP_Eta_20261031/report.pdf` |
| RL | 11-04 | `VP_VNP_Rook_Log_20261104/VP_VNP_Rook_Log_20261104/VP_VNP_Rook_Log_Report.pdf` |
| MC | 11-05 | `VP_VNP_Mixed_Cuts_20261105/VP_VNP_Mixed_Cuts_20261105/VP_VNP_Mixed_Cuts_Report_ZH.pdf` |
| GC | 11-05 | `VP_VNP_General_Cuts_20261105/VP_VNP_General_Cuts_20261105/VP_VNP_General_Cuts_Report_ZH.pdf` |
| HS | 11-05 | `VP_VNP_Homologous_Supports_20261105/VP_VNP_Homologous_Supports_20261105/VP_VNP_Homologous_Supports_Report_ZH.pdf` |
| JG | 11-05 | `VP_VNP_Joint_Gram_20261105/VP_VNP_Joint_Gram_20261105/output/pdf/VP_VNP_Joint_Gram_Report_ZH.pdf` |
| CD | 11-05 | `VP_VNP_Crosscut_Degenerations_20261105/VP_VNP_Crosscut_Degenerations_20261105/output/pdf/VP_VNP_Crosscut_Degenerations_Report_ZH.pdf` |
| EC | 11-06 | `VP_VNP_Exact_Circuit_20261106/VP_VNP_Exact_Circuit_20261106/VP_VNP_Exact_Circuit_Report_ZH.pdf` |
| PP | 11-06 | `VP_VNP_Partial_Pin_20261106/VP_VNP_Partial_Pin_20261106/VP_VNP_Partial_Pin_20261106.pdf` |
| JC | 11-07 | `VP_VNP_Joint_Correction_20261107/VP_VNP_Joint_Correction_20261107/VP_VNP_Joint_Correction_Rank.pdf` |
| SS | 11-07 | `VP_VNP_Single_Side_20261107/VP_VNP_Single_Side_20261107/VP_VNP_Single_Side_Counterexample.pdf` |
| FL | 11-07 | `VP_VNP_Full_Label_Structure_20261107/VP_VNP_Full_Label_Structure_20261107/VP_VNP_Full_Label_Structure_20261107.pdf` |
| CO | 11-08 | `VP_VNP_Cross_Order_States_20261108/VP_VNP_Cross_Order_States_20261108.pdf` |
| CF | 11-08 | `VP_VNP_Compatible_Flows_20261108/VP_VNP_Compatible_Flows_20261108/VP_VNP_Compatible_Flows_20261108.pdf` |
| AA | 11-08 | `VP_VNP_AA_Transfer_20261108/VP_VNP_AA_Transfer_20261108.pdf` |
| JK | 11-09 | `VP_VNP_Joint_Kernels_Reproducible_20261109/VP_VNP_Joint_Kernels_20261109/VP_VNP_Joint_Kernels_20261109.pdf` |
| JE | 11-09 | `VPVNP_Joint_Equations_20261109/VPVNP_Joint_Equations_20261109/VPVNP_Joint_Equations_20261109.pdf` |
| FC | 11-09 | `VPVNP_Forward_Completion_Obstructions_20261109/VPVNP_Forward_Completion_Obstructions_20261109.pdf` |
| SC22 | 11-09 | `VPVNP_Source22_Coefficient_Cancellation_20261109/VPVNP_Source22_Coefficient_Cancellation_20261109/VPVNP_Source22_Coefficient_Cancellation_20261109.pdf` |
| SM | 11-09 | `VPVNP_Source22_Siegel_Methods_20261109/VPVNP_Source22_Siegel_Methods_20261109/VPVNP_Source22_Siegel_Methods_20261109.pdf` |
| SC28 | 11-10 | `VPVNP_Source28_Joint_Certificates_20261110/VPVNP_Source28_Joint_Certificates_20261110.pdf` |

OA-C：OpenAI, *Circuit lower bounds for Hamiltonian cycle and the permanent*, 2026-11-24。此次核对范围为 `intro.tex`、`prices.tex`、`comparison.tex` 及对应 PDF pp. 4、7–13；本文件不承担其全套外部定理审计。固定提交、链接与哈希见本仓库 `SOURCES.md`。

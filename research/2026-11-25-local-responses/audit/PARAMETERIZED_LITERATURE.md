# VFPT、VW[1] 与 rook 多项式：原始文献及新颖性复核

日期：2026-11-25。研究范围为复数域上的一般无除法算术电路；涉及本项目下界时允许任意常数和形式 border。本文没有重新认证 OpenAI 外部稿件的证明或其 Lean 形式化。

## 1. 结论先行

1. **二分 matching / rook 多项式的 VW[1] 完备性已有明确文献依据。** Bläser–Engels 2019 全文的 Lemmas 8.6–8.7 给出相应代数归约；Curticapean 2021 的 Theorem 4(2) 明确将二分 matching 多项式列为 VW[1]-complete。本项目不应将这一完备性、或据此得到的抽象参数化困难性，列为首次贡献。
2. **已核对文献证明的是**
   $$
   \mathrm{VFPT}\ne\mathrm{VW}[1]\Longrightarrow\mathrm{VP}\ne\mathrm{VNP}.
   $$
   没有在所核对文献中找到反向蕴含。DPS 2026 把前者称为一个“potentially stronger”假设。准确说法是“VP≠VNP 这一结论本身没有提供所需参数分离”；不能说已经证明两个命题在逻辑上不等价或反向蕴含为假。
3. **新版 OA 的固定网格、增长边维数下界，已可经标准 clique 编码直接推出 VFPT≠VW[1]。** 这一步无需本项目的 clone-to-rook 归约。因而参数化分离应定位为“外部定量定理与既有参数化框架的直接推论”，不宜作为本项目独立攻克的新大问题。
4. **任意无界阶数序列 $h(N)\le N/2$ 的定性结论 $R_{N,h(N)}\notin\mathrm{VP}$，也无需本项目的具体统一下界。** 当 $h(N)\to\infty$ 时，既有 rook 完备性、抽象参数分离和简单 padding 已足够；允许任意稀疏尖峰、仅有 $\limsup h(N)=\infty$ 时，再使用外部 H 对固定 $r$ 后所有充分大 $q$ 成立的下界，即可与既有 fpt-c 完备性、padding 合成证明。见第 5 节的完整量词和预算。
5. 本项目仍有可辨认的具体内容：将早期显式归约与新版外部价格下界接合，保留宿主维数、阶数、border、所有充分大参数以及精确损失；给出统一定量界；把界用于局部 Taylor 响应与低秩资源预算。**这些内容的全球优先权仍须逐条比对，不能由本轮检索未找到完全同式结果来宣布。**

## 2. 先固定对象与定义，避免三个 permanent 名称混淆

### 2.1 本项目的对象

$$
R_{N,h}(Y)
=\sum_{\substack{I,J\subseteq[N]\\|I|=|J|=h}}
 \operatorname{per}Y[I,J]
=\sum_{\substack{M\text{ matching in }K_{N,N}\\|M|=h}}
 \prod_{e\in M}Y_e.
\tag{R}
$$

它选择左侧和右侧各 $h$ 个顶点，既不指定必须覆盖哪 $h$ 行，也不要求所选行列集合相同。

| 文献对象 | 定义或区别 | 已知定位 |
|---|---|---|
| BE19 的 rectangular permanent $\operatorname{rper}_{n,k}$ | $k\times n$ 矩阵，对从全部 $k$ 行到 $n$ 列的单射求和 | VFPT；全文 Example 4.6，p.7；Theorem 5.4，p.12 |
| 本项目 $R_{N,h}$ | 所有大小 $h$ 的二分 matching 的边权生成多项式 | VW[1]-complete，按 fpt-c-reductions |
| BE19 §8 / Cur21 §2.2 的另一种 “partial permanent” | 对恰有 $n-k$ 个不动点的置换求和，保留对角变量 | 与 (R) 相关但不逐字相同；不能仅凭名称识别 |

rectangular permanent 的 VFPT 上界不能用于 (R)。反过来，(R) 的困难性也不反驳该矩形上界。[BE19]

作为上述最后两类对象的一个显式关系，设 $P_{m,k}$ 对恰移动 $k$ 个点的 $m$ 阶置换求和，则

$$
P_{2N,2h}\!\begin{pmatrix}I_N&Y\\J_N&I_N\end{pmatrix}
=h!\,R_{N,h}(Y).
\tag{2.1}
$$

这里 $I_N$ 的非对角项为零，$J_N$ 全为一。每个非平凡置换循环必须左右交替；给定一组 $h$ 条左到右 matching 边，右到左的双射共有 $h!$ 个。这解释了相关文献中两种表述的联系，但本文的完备性引用直接使用 matching 定理，避免依赖名称转换。

### 2.2 标准非一致定义

[BE19] 全文 Definition 4.7，p.7 定义

$$
(f_{n,k})\in\mathrm{VFPT}
\quad\Longleftrightarrow\quad
\exists B,\exists F:\mathbb N\to\mathbb N\quad
L(f_{n,k})\le F(k)n^B
\quad\text{对所有 }n,k.
\tag{2.2}
$$

常数因子可吸入 $F$；脚注 4 明确 $F$ 不要求可计算。Definition 4.15，p.9 采用常数深度、多项式大小、weft 至多一的算术电路之定重 Boolean 求和及 fpt-substitution 闭包定义 VW[1]。Theorem 7.22，p.29 给带顶点权和边权的 clique 多项式的 VW[1] 完备性，归约类型为 fpt-c-reductions。[BE19]

本项目的 exact-to-border 使用是单向而安全的：精确电路是形式 border 电路的特例。因此排除 border FPT 上界，比排除标准 VFPT 更强。不能把这些类换成 Boolean FPT、#W[1] 或数值近似复杂度。

## 3. matching 完备性、指数判据及逻辑关系已有何种证明

### 3.1 matching 的明确先例

[BE19] **全文** §8.1，pp.31–34，专门将 Curticapean–Marx 的计数归约提升为多项式归约。关键结论是：

- Lemma 8.6，p.33，及 p.34 的证明：带指定边色的二分 matching 多项式 VW[1]-hard。
- Lemma 8.7，p.34：用 $2^k$ 次 inclusion–exclusion 查询去除边色，得到 matching 多项式的 VW[1]-hardness。

[Cur21] §2.3，Theorem 4(2)，p.9 明确写出 restricted bipartite matching polynomial 的 VW[1]-completeness，并引用 [BE19, Lemma 8.7]。取其限制函数 $g(n)=n$ 即覆盖全部 matching 阶数，足以涵盖本项目的 $R$。不必借用 #W[1] 或 ETH。

若某一表述同时含顶点权 $a_u$ 与边权 $b_{uv}$，代换

$$
Y_{uv}=a_u a_v b_{uv}
\tag{3.1}
$$

将其化为仅有边权的 (R)，因为 matching 的每个被选顶点只出现一次。该代换有多项式大小电路，符合 fpt-c 模型；二分两侧不足 $N$ 时补零即可。

一个书目上的细节：[Cur21] Theorem 4(2) 的原文使用 “unbounded” $g$，但其证明中把 $g(n)<k$ 的宿主范围界为有限，实际需要相应的有限次水平集性质。本文只使用 $g(n)=n$，完全没有这一歧义；若扩展到任意振荡 $g$，不应不加解释地照搬该句。

本项目此前给出的显式 weft-one membership 也是正确的自包含证明。它证明的事实本身已有上述先例，而不是新建立的复杂度归属。

### 3.2 VP≠VNP 与参数分离的方向

[BE19] Theorem 6.4，pp.14–15 的证明先假设 VP=VNP，再对普通 clique 多项式提取定顶点次数分量，得到参数 clique 的多项式电路，并用其完备性推出 VFPT=VW[1]。因此证明方向为

$$
\mathrm{VFPT}\ne\mathrm{VW}[1]\Longrightarrow\mathrm{VP}\ne\mathrm{VNP}.
\tag{3.2}
$$

[DPS26] p.6 在引出 Theorem E 时明确区分这两个假设。所核对文献并没有证明反向蕴含；也没有给出其不成立的证明。

需要固定参数切片的原因可以直接从 (2.2) 看出。即使知道对角线 $R_{n,n}=\operatorname{per}_n$ 有指数级下界，任意 $F(k)$ 在 $k=n$ 时仍可吸收该增长。例如形式上允许的 $F(k)=2^{k^2}$ 已说明“永久式超多项式下界与某个 FPT 上界在数值尺度上并不直接矛盾”。这不是建立任何复杂度假设之间的逻辑独立性，只是指出通常的对角线论证缺少必要量词。

### 3.3 固定参数的宿主指数判据也有明确先例

[Ike26] §5 与 §7 研究固定次数、宿主维数趋于无穷时的复杂度指数。Claim 7.5，pp.30–31，将 VFPT≠VW[1] 等价于其 complete hypercomputant 的 circuit exponent 序列无界。Proposition 7.11，p.32，进一步由 ABP-width exponent $\xi_d=\omega(\log d)$ 推出参数分离；证明经过深度压缩与公式展开，不能把 $\xi_d$ 当作普通 circuit exponent。

抽象地，若一个 VW[1] 族对任意大 $A$ 都存在固定参数 $k$，使宿主 $n\to\infty$ 时 $L(f_{n,k})>n^A$，便排除了 (2.2)。本项目统一 rook 下界对这一标准判据给出一个具体、可量化的实现；判据本身不宜列为新方法。[Ike26]

## 4. 新 OA 定量下界为何直接给参数分离

这里将以下命题作为**外部输入 H**：[OAI-H] Theorem 4.1，PDF pp.8–10（含完整证明及其应用）。令 $G_r$ 为 $r\times r$ 网格；当 $r^2\le(\log q)^{1/3}$ 时，网格 state sum 有 degree-component border circuit 下界

$$
\underline L(Z_{G_r,q})\ge q^{c\sqrt r}
\tag{H}
$$

对某个绝对 $c>0$ 及充分大的 $q$ 成立。固定 $r$ 后，条件最终自动满足。本文只使用这个 fixed-$r$ 后让 $q\to\infty$ 的接口；(H) 的完整证明和形式化没有在本次审计中重证。

### 4.1 从 state sum 到 clique 的标准兼容图编码

在每个网格顶点 $v$，其局部 label 是

$$
a_v\in[q]^{\deg(v)},\qquad X_{v,a_v}\text{ 为相应局部表变量}.
$$

建立一个分成 $d=r^2$ 组的图：第 $v$ 组的顶点为所有 $(v,a_v)$。同组没有边；不同组的顶点相邻，当且仅当其在共同网格边上的 label 一致；若两网格顶点不相邻，所有跨组对都兼容。顶点权取 $X_{v,a_v}$，边权取兼容关系的 $0/1$ 指示。宿主顶点数满足

$$
M=\sum_v q^{\deg(v)}\le d q^4.
$$

大小 $d$ 的 clique 恰好从每组取一个顶点。兼容性使这些局部 label 唯一组成一个全局网格边标记。因此，带顶点权的标准 clique 多项式满足一个普通投影恒等式

$$
Z_{G_r,q}\le_p\operatorname{Clique}_{M,d}.
\tag{4.1}
$$

没有 $d!$ 归一化：clique 是无序顶点集合，而每个组已标记为网格中的一个位置。

### 4.2 固定大 $r$，只让 $q$ 增长

假设 VFPT=VW[1]。由 clique membership 即可得到某个固定 $B$ 与任意参数函数 $F$，使

$$
L(Z_{G_r,q})
\le F(d)M^B
\le F(r^2)r^{2B}q^{4B}.
\tag{4.2}
$$

先固定足够大的 $r$，使 $c\sqrt r>4B+1$，再让 $q\to\infty$，(H) 与 (4.2) 矛盾。有限输入门或投影记录的常规多项式开销可并入固定指数 $B$。故

$$
\text{外部 H}\Longrightarrow\mathrm{VFPT}\ne\mathrm{VW}[1].
\tag{4.3}
$$

此处只用了 clique 的 VW[1] **membership**；连 clique 的 hardness 都不是必需的。更不需要经过 rook、clone 或本项目的局部响应。这是评价“分离比 OA 又推进了一步”时必须说明的依赖关系。

## 5. 趋于无穷及稀疏无界的 rook 阶数：定性困难性均有直接推论

### 5.1 趋于无穷：抽象参数分离与 padding 已足够

**命题。** 假定 $\mathcal R\notin\mathrm{VFPT}$。设整数函数 $h(N)$ 满足 $0\le h(N)\le N/2$ 且 $h(N)\to\infty$。则

$$
(R_{N,h(N)})_N\notin\mathrm{VP}.
\tag{5.1}
$$

该函数不要求可计算，电路模型为非一致。

**证明。** 反设存在常数 $C,B$ 使 $L(R_{N,h(N)})\le CN^B$。考虑任意 $R_{n,k}$，可先排除 $k>n$ 的零多项式情形。令 $H=h(2n)$。若 $H\ge k$，令 $t=H-k$。有 $H\le n$，因此可构造维数 $2n$ 的分块矩阵

$$
D(Y,u)=Y\oplus uI_t\oplus0_{2n-n-t}.
$$

按各块中所选的 matching 边数展开，有

$$
[u^t]R_{2n,H}(D(Y,u))=R_{n,k}(Y).
\tag{5.2}
$$

因为取 $u^t$ 必须选中全部 $t$ 个 padding 对角项，剩余恰为 $k$ 条来自 $Y$ 的边，且 padding 的系数为一。该式在 $u$ 中的次数至多 $t\le n$，所以至多 $n+1$ 次常数点插值即可恢复。由假设得到大小

$$
O(n^{B+1}+n^2)
$$

的电路，指数与 $k$ 无关。

若 $H<k$，因为 $h(2n)\to\infty$，对每个固定 $k$，这样的 $n$ 仅有有限多个。令

$$
m(k)=\max\bigl(\{n:h(2n)<k\}\cup\{1\}\bigr).
$$

直接枚举 matching 的电路大小至多 $O(km(k)^{2k}+1)$，可全部吸收到任意参数因子 $F(k)$ 中。这给出 $\mathcal R\in\mathrm{VFPT}$，矛盾。证毕。

结合已知 $R$ 的完备性和 (4.3)，即得到 (5.1)。因此“任意趋于无穷的响应阶数都不在 VP”不应单独作为本项目新的技术成果。

### 5.2 稀疏尖峰：外部 H 加既有 fpt-c 完备性仍然足够

**命题。** 假定外部下界 (H)，以及已有的 rook 多项式对 VW[1] 的 fpt-c 完备性。若整数函数 $h(N)$ 满足

$$
0\le h(N)\le N/2,\qquad \limsup_{N\to\infty}h(N)=\infty,
$$

则仍有 $(R_{N,h(N)})_N\notin\mathrm{VP}$。序列可以任意稀疏、非单调或不可计算。

**证明。** 先固定一套既有 fpt-c 归约：从标准参数 clique 到 $\mathcal R$，并与第 4.1 节的兼容图投影复合。于是存在一个**与 $r$ 无关的固定整数 $a\ge1$**，以及只依赖 $r$ 的有限值函数 $F(r)\ge1$、$g(r)\ge1$，使对每个 $r,q$，$Z_{G_r,q}$ 具有一个 rook-oracle 电路，满足：

$$
\begin{aligned}
\text{普通门数、输入连线和 oracle 查询数}&\le T(r,q):=F(r)q^a,\\
\text{每次查询的宿主尺寸 }m&\le F(r)q^a,\\
\text{每次查询的 matching 阶数 }k&\le g(r).
\end{aligned}
\tag{5.3}
$$

将常数倍和输入代换成本吸入 $F$、必要时增加 $a$，可同时满足这些界。这个 $a$ 是全局 fpt-c 归约的宿主指数，并非固定 $r$ 后另选的指数。兼容图的大小为 $M\le r^2q^4$，所以与原有 $f(r^2)M^{a_0}$ 预算复合仍产生这种绝对指数。

反设存在固定 $C,B$，使

$$
L(R_{N,h(N)})\le CN^B
\quad\text{对所有 }N.
\tag{5.4}
$$

可无损地增加 $B$，令 $B\ge2$。先固定足够大的 $r$，使

$$
c\sqrt r>a(B+2)+1.
\tag{5.5}
$$

此后 $r,F(r),g(r)$ 都保持固定。由于 $h$ 无界，可以选取 $N_j\to\infty$，使 $H_j:=h(N_j)\ge g(r)$。令

$$
q_j=\left\lfloor\left(\frac{N_j}{2F(r)}\right)^{1/a}\right\rfloor.
\tag{5.6}
$$

最终 $q_j\ge2$，且 $q_j\to\infty$。取整带来的误差由以下精确界控制：

$$
2F(r)q_j^a\le N_j
<2F(r)(q_j+1)^a
\le2^{a+1}F(r)q_j^a.
\tag{5.7}
$$

因此每次查询的宿主尺寸 $m\le F(r)q_j^a\le N_j/2$，查询次数也至多 $N_j/2$；并且 $k\le g(r)\le H_j$。

对任意这样的 oracle 输入矩阵 $A$，令 $t=H_j-k$。因为 $H_j\le N_j/2$，有 $m+t\le N_j$，所以 padding 恒等式给出

$$
R_{m,k}(A)
=[u^t]R_{N_j,H_j}
\left(A\oplus uI_t\oplus0_{N_j-m-t}\right).
\tag{5.8}
$$

这里 $u$ 是新变量，$A$ 的条目可以是前面电路门或 oracle 的输出；恒等式在相应多项式环上仍成立。右侧对 $u$ 的次数至多 $t\le N_j$，至多 $N_j+1$ 次常数点插值即可恢复系数。将 (5.4) 的电路复制这些次，单个 oracle 的替换规模为 $O(N_j^{B+1})$。这个界计入输入重接、线性组合和常数 gate；$B\ge2$ 也吸收了显式矩阵输入记录的常规成本。按 oracle 电路的拓扑顺序替换，先前输出可共享，不需要展开成公式。

结合 (5.3) 中至多 $N_j/2$ 次查询，总电路大小满足

$$
\begin{aligned}
L(Z_{G_r,q_j})
&\le C' N_j^{B+2}\\
&\le C'\bigl(2^{a+1}F(r)\bigr)^{B+2}
 q_j^{a(B+2)}.
\end{aligned}
\tag{5.9}
$$

右侧前因子在固定 $r$ 后是常数。外部 (H) 的关键是：**对这个固定 $r$，下界对所有充分大的 $q$ 成立**，而非只存在某些与尖峰位置无关的困难宿主。故当 $j$ 足够大时，$r^2\le(\log q_j)^{1/3}$，且

$$
L(Z_{G_r,q_j})\ge\underline L(Z_{G_r,q_j})\ge q_j^{c\sqrt r}.
$$

这与 (5.5)、(5.9) 矛盾。证毕。

这条证明未使用本项目 clone 归约的具体预算，也未使用下面的统一界 (U)。它确实使用了比抽象分离陈述更多的外部信息：固定参数后、对所有充分大宿主成立的定量下界。**不能在本证中仅用 $\mathrm{VFPT}\ne\mathrm{VW}[1]$ 替代 (H)**；第 5.1 节的有限异常集论证对稀疏尖峰同样不够。这是说明本证所需前提，并不是宣称已证明抽象分离无法通过任何其他方法蕴含相同结论。

### 5.3 统一界的增量应保留在具体定量内容上

本项目的统一定量界

$$
\log_2\underline L(R_{N,h})
\ge c x\sqrt{\min\{h,x/\sqrt{\log x}\}}-C_0x,
\quad x=\log_2N,
\tag{U}
$$

若按其声明的全参数范围成立，当然也覆盖任意稀疏尖峰。但这一**定性覆盖范围**已由第 5.2 节从外部 H 和经典完备性得到，不能再单独当作 (U) 的新颖性。应比较的增量是 (U) 的显式 $N,h$ 指数、全参数有效区间、形式 border 模型和资源推论，而不是仅仅“所有无界阶数序列都不在 VP”。

当 $h(N)$ 有界时，直接枚举 matching 给出多项式大小电路。因此，在外部 H 和上述经典归约前提下，已经有定性分类

$$
(R_{N,h(N)})_N\in\mathrm{VP}
\iff \sup_N h(N)<\infty,
\qquad 0\le h(N)\le N/2.
\tag{5.10}
$$

该分类也不要求 $h$ 可计算，且同样不应作为本项目特有的定性突破。

## 6. 参数分离可激活哪些既有分类定理

### 6.1 Homomorphism 多项式的完整 treewidth 分类

[DPS26] Theorem E，pp.6、13，要求 $(F_n)$ 是二分多重图的 p-family，且 $\operatorname{tw}(F_n)$ 非递减。它在 VFPT≠VW[1] 下证明

$$
(\operatorname{hom}_{F_n,n})\in\mathrm{VP}
\iff \operatorname{tw}(F_n)=O(1).
\tag{6.1}
$$

Corollary 3.6，p.13，证明参数分离等价于对所有上述图族同时成立

$$
(\operatorname{hom}_{F_n,n})\in\mathrm{VP}
\iff\operatorname{tw}(F_n)=O(1)
\iff(\operatorname{hom}_{F_n,n})\in\mathrm{symVP}.
\tag{6.2}
$$

因此，接受新版外部 H/G 的相应接口后，可将 (6.1)–(6.2) 列为**由既有定理得到的条件推论**。这覆盖例如 treewidth 仅以 $\log\log n$ 增长的非递减模式图族，超出仅有多项式增长 treewidth 的 VNP-completeness 判据。分类定理及其技术归作者 DPS；本项目的作用是说明新外部输入使其假设得到满足。

### 6.2 Immanant 的慢增长困难性

[Cur21] Theorem 2，p.5 对 partition family $\Lambda$ 给出相应分类：若首列之外的箱数 $b(\lambda)$ 有界，则族在 VP；若 $\Lambda$ 支持其定义下的无界增长 $g\in\omega(1)$，则族不在 VP，除非 VFPT=VW[1]。其 “supports growth” 密度条件见 p.4，不能删去。

例如适当按总大小参数化的 hook 形状 $(\ell_n,1^n)$，其中 $\ell_n$ 为慢增长且趋于无穷的函数，满足 $b=\ell_n-1$。满足该密度条件时，分类覆盖 $\ell_n\asymp\log\log n$ 等情形。它同样是经典定理在新假设下的应用，不是本项目新证明的 immanant dichotomy。

## 7. clone consistency 归约的先例与本项目中的位置

### 7.1 可以确认的公开技术先例

- [CM14] Theorem 4.1，pp.13–17，使用边色、局部碰撞类型和插值，从有色模式子图归约到二分 matching。Lemma 4.2，p.14，以分区和下降阶乘 $(n)_\ell$ 表达复制宿主后的 colorful matching 数；后续用 $5\times5$ 局部矩阵及其 Kronecker 幂分离碰撞类型。
- [CDM17] 式 (2)，p.6，以及式 (14)，p.13，是 partition-lattice Möbius inversion；系数包括 $(-1)^{|V(H)|-|V(F)|}\prod_B(|B|-1)!$。Lemma 3.6，pp.14–15，使用宿主 categorical product 和可逆 homomorphism 矩阵从线性组合中抽取单个 homomorphism 项。
- [BE19] §8 将相关 matching 归约明确放进算术多项式模型，不是单纯依靠 Boolean 计数困难性。

这些足以否定“用颜色、复制、下降阶乘／Möbius 系数强迫局部一致性是一种从无到有的新范式”的表述。但它们不等于已经逐字给出了本项目的单变量最低次系数公式。所查文献中未定位到完全相同的公式，不足以据此宣布首次。

还需注意一个真实模型差别：[CDM17] 的普通无权图 quotient 会把平行边合并；任意矩阵变量上 $Y_{ij}^m\ne Y_{ij}$。因此不能直接把其 Boolean evaluation 定理当作带任意复变量的精确 border 归约。保留边色、平行边与权重恒等式是所需额外核对；[BE19] 或本项目显式恒等式可承担这个接口。

### 7.2 项目自身在 11 月 4 日已经写出了该归约

历史文件

`research/oa_comparison/history_upper/VP_VNP_Rook_Log_20261104/VP_VNP_Rook_Log_20261104/sections/04_tensor.tex`

含 `thm:hom-to-rook`、`eq:clone-coherence`、`eq:full-hom-reduction` 和 `cor:direct-clique-rook`。其开头已引用 BE2019、CDM2017 和 DPS2026，明确定位为：为了保留显式参数损失而完整重写归约。

该历史定理对 $k$ 条边的二分多重图给出

$$
T_{H,n}
=\text{至多 }B_H\text{ 个 }R_{kn,k}\text{ 的线性投影之线性组合},
\qquad
B_H=2^{k-1}\prod_v\deg(v)\le 2^{3k-1}.
\tag{7.1}
$$

所以 11 月 24–25 日的工作可称对该归约的独立重构、复核和参数衔接，不能称此次首次发现。如今把所有 clone 变量合并为一个 $q$，提取 $[q^{|V(H)|}]$，可改变查询预算与宿主系数，但不改变该核心机制的项目内历史归属。

## 8. 建议如何表述贡献

| 可能的宣传性表述 | 审计后的准确表述 |
|---|---|
| “首次证明 rook 属于／完备于 VW[1]” | 已有 BE19/Cur21；本包提供方便复核的 membership 与定量归约 |
| “由 VP≠VNP 推出新的参数分离” | 需要 OA 的固定参数定量接口；仅写 VP≠VNP 隐藏了关键量词 |
| “我们的 clone 方法才得到 VFPT≠VW[1]” | OA-H + 标准 clique 兼容图投影已足够；clone 方法提供另一条定量转移路线 |
| “任意趋无穷阶数的非 VP 是新定理” | 已有完备性 + 参数分离 + 第 5 节 padding 直接推出 |
| “首次用复制与 Möbius 系数强制一致性” | 有明确公开先例；本项目的显式形式和损失应单独比较 |
| “给出局部 jet 的统一 border 下界及低秩资源阈值” | 可保留为本项目具体结果，但必须列外部 G/H 前提及既有归约来源；不主张全球首次 |
| “给出对所有无界阶数序列的定性分类” | 第 5.2 节表明，即使任意稀疏振荡序列，也由外部 H 的 fixed-parameter、all-large-host 下界 + 已有 fpt-c 完备性 + padding 推出；增量须落实到显式定量界和资源结论 |

后续最值得核对的增量是：(U) 的实际指数和适用区域是否优于既有归约接 OA 的直接预算；局部响应模型是否让该预算转移到一个此前未被处理的具体模型；增长秩的 $\binom{h+r}{r}$ 算法与资源下界是否已有等价结果。抽象类分离本身不应承担主要新颖性。

## 9. 一手来源、版本与定位

页码均指下载 PDF 的印刷页码；BE 的全文与 IPEC 短版编号不同，引用时须注明。

1. **[BE19]** Markus Bläser and Christian Engels, *Parameterized Valiant’s classes*, arXiv:1907.12287v2，提交版本 2019-11-22，PDF 标注 2019-11-25。定义 pp.6–10；rper Theorem 5.4 p.12；Theorem 6.4 pp.14–15；Theorem 7.22 p.29；matching Lemmas 8.6–8.7 pp.33–34。 [全文 PDF](https://arxiv.org/pdf/1907.12287v2)。IPEC 2019 正式短版 DOI [10.4230/LIPIcs.IPEC.2019.3](https://doi.org/10.4230/LIPIcs.IPEC.2019.3)。
2. **[Cur21]** Radu Curticapean, *A full complexity dichotomy for immanant families*, arXiv:2102.04340v1，2021-02-08，PDF 标注 2021-02-09。Theorem 2 p.5；definitions 与 Theorem 4 p.9。 [全文 PDF](https://arxiv.org/pdf/2102.04340v1)；STOC 2021 DOI [10.1145/3406325.3451124](https://doi.org/10.1145/3406325.3451124)。
3. **[DPS26]** Prateek Dwivedi, Benedikt Pago, Tim Seppelt, *Lower Bounds in Algebraic Complexity via Symmetry and Homomorphism Polynomials*, arXiv:2601.09343v1，2026-01-14。Theorem E pp.6/13；Corollary 3.6 p.13；相关证明 pp.50–53。 [版本页](https://arxiv.org/abs/2601.09343v1)；[全文 PDF](https://arxiv.org/pdf/2601.09343v1)。
4. **[Ike26]** Christian Ikenmeyer, *Kronecker products and iterated matrix multiplication*, arXiv:2606.08363v1，2026-06-06。Definition 5.1 p.19；Claim 7.5 pp.30–31；Proposition 7.11 p.32。 [全文 PDF](https://arxiv.org/pdf/2606.08363v1)。
5. **[CM14]** Radu Curticapean and Dániel Marx, *Complexity of counting subgraphs: only the boundedness of the vertex-cover number counts*, arXiv:1407.2929v1，2014-07-10。Theorem 4.1 和 Lemma 4.2，pp.13–17。 [全文 PDF](https://arxiv.org/pdf/1407.2929v1)。
6. **[CDM17]** Radu Curticapean, Holger Dell, Dániel Marx, *Homomorphisms Are a Good Basis for Counting Small Subgraphs*, arXiv:1705.01595v1，2017-05-03。式 (2) p.6；式 (14) p.13；Lemma 3.6 pp.14–15。 [全文 PDF](https://arxiv.org/pdf/1705.01595v1)；STOC 2017 DOI [10.1145/3055399.3055502](https://doi.org/10.1145/3055399.3055502)。
7. **[OAI-H]** OpenAI, *Paths, trees and grids separate Valiant’s hierarchy*, 2026-11-24 edition，按项目已固定 commit `3344da59991ed94f9ba711217b29c1d760badfa6`。Theorem 4.1 PDF pp.8–10（覆盖完整证明及其应用），源码 `build/grid.tex`。 [固定版本 PDF](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf)。本文把它作为待外部认证的输入，而非声称此次独立复证。

本次实际读取了上述 BE19、Cur21、DPS26、Ike26、CM14、CDM17 的 PDF 及关键证明；副本和文本提取保存在同一研究目录。未改动 `output/` 中已交付材料。

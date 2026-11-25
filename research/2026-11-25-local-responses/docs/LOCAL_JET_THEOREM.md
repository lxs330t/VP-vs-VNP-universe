# 全方向局部响应的显式阶数下界

> 新颖性与归属更新（2026-11-25）：抽象参数分离及定性阶数阈值有更短的外部/既有文献推导；本文保留具体证明与预算。当前贡献定位见 [新颖性审计](NOVELTY_AUDIT_20261125.md)。

日期：2026-11-25。状态：**以下主定理以 OpenAI 新版 Euclidean price theorem 为外部输入**。本项目给出后续的几何特化、既有归约复用和参数核算；没有重新证明该外部存在性定理。

## 1. 模型与结论

在复数域上，算术电路允许任意常数、共享、加法、减法和乘法，不允许变量除法。记 $L(f)$ 为门数，$\underline L(f)$ 为 formal border 门数：电路常数可在 $\mathbb C((\varepsilon))$ 中，输出正则且零次项为 $f$。中间结果的次数和极点阶数不另设上限。

定义

$$
R_{N,h}(Y)=\sum_{\substack{I,J\subseteq[N]\\|I|=|J|=h}}\operatorname{PER}Y[I,J].
$$

它与全一矩阵 $J_N$ 处的永久式响应满足

$$
[z^h]\operatorname{PER}(J_N+zY)=(N-h)!R_{N,h}(Y). \tag{1}
$$

这里 $Y$ 的 $N^2$ 个条目独立；固定一个小子块或一条数值方向不是同一个问题。

**统一阶数定理。** 假设 [G, Theorem 1.1 及 Lemma 2.1](../SOURCES.md) 的兼容 Euclidean tensor prices 成立。存在固定常数 $c,C,H_0,N_0>0$，对所有整数 $N\ge N_0$、$H_0\le h\le N/2$，令 $x=\log_2N$，有

$$
\boxed{\log_2\underline L(R_{N,h})
\ge c x\sqrt{\min\{h,x/\sqrt{\log x}\}}-Cx.} \tag{U}
$$

常数与 h 及之后选择的函数 $h(N)$ 无关。于是任何 $h(N)\to\infty$、$h(N)\le N/2$ 的整数序列都产生超多项式的全方向响应下界，无需假设单调性。特别地，

$$
h=\lceil\log_2\log_2N\rceil
\quad\Longrightarrow\quad
\underline L(R_{N,h})\ge N^{\Omega(\sqrt{\log\log N})}. \tag{U1}
$$

**有界阶数推论。** 对 $1\le h(N)\le N/2$ 的非一致 family，$R_{N,h(N)}$ 有多项式大小（精确或 border）电路，当且仅当 $h(N)$ 最终有界。正向上界来自直接枚举的 $h!N^{2h}\operatorname{poly}(h)$ 算法；反向若 h 无界，沿 h 趋于无穷的子序列用 (U)，其门数的 N 次幂指数无界。这个 family 的阶数分类以 G 为前提，不是关于所有低秩输入的困难性分类。

**固定幂阶数推论。** 对每个固定 $A>0$，存在 $c_A>0,N_A$，使所有 $N\ge N_A$ 满足，令 $h=\lceil x^A\rceil$，

$$
\log_2\underline L(R_{N,h})\ge
\begin{cases}
c_Ax^{1+A/2},&0<A<1,\\[1mm]
c_Ax^{3/2}/(\log x)^{1/4},&A\ge1.
\end{cases} \tag{2}
$$

特别地，可以明确选择

$$
h=\lceil\sqrt{\log_2N}\rceil:
\quad\underline L(R_{N,h})\ge2^{\Omega((\log N)^{5/4})}, \tag{3}
$$

以及

$$
h=\lceil\log_2N\rceil:
\quad\underline L(R_{N,h})\ge
2^{\Omega((\log N)^{3/2}/(\log\log N)^{1/4})}. \tag{4}
$$

所有渐近常数独立于 $N$；不同固定 $A$ 可使用不同常数与起始阈值。对数底数只改变常数。

## 2. 使用的外部接口

固定所有输出 indices 的 Euclidean 站点。外部定理给出同一个兼容价格 $H$：tensor product 加价格，同一站点的局部线性映射不增价格，维数 $q$ 的 wire 的价格为长度乘 $\log_2q$。有限站点集 $P$ 的公共标签价格为

$$
W(P)\log_2q,
\qquad W(P)=\sqrt{2\pi}\,\mathbb E\max_{p\in P}\langle G,p\rangle.
$$

普通和满足

$$
H\left(\sum_{j=1}^JT_j\right)
\le\max_jH(T_j)+W(P)\log_2J. \tag{5}
$$

固定格式的价格 sublevel 是 Zariski 闭集。未使用的辅助站点不改变价格，所以 (5) 中的 $P$ 只有共同输出站点；不同项可使用不同 hub。

对 $P=\{\pm e_e:1\le e\le D\}$，Gaussian moment bound 给出

$$
\mathbb E\max_{e\le D}|G_e|\le\sqrt{2\ln(2D)},
\qquad W(P)\le2\sqrt{\pi\ln(2D)}. \tag{6}
$$

例如第一式由 $\mathbb E e^{\lambda\max |G_e|}\le2D e^{\lambda^2/2}$ 并对 $\lambda>0$ 优化得到。这个 $\sqrt{\log D}$ 因子是本轮参数改善的来源。

## 3. 有界度 expander 的共同价格估计

取无孤立点简单图 $\Gamma$，有 $d$ 点、$D$ 边，最大度 $\Delta$ 固定，且每个 $d/3\le |S|\le2d/3$ 的割满足 $|\partial S|\ge\gamma d$，其中 $\gamma>0$ 固定。令 $q=2^m$，定义顶点分组的图多项式

$$
g_{\Gamma,m}(X)=\sum_{\alpha:E(\Gamma)\to[q]}
\prod_{v\in V(\Gamma)}X_{v,\alpha|_{E(v)}}. \tag{7}
$$

按已知 table basis 把顶点的 incident indices 拆开，每条边的两个半边 indices 位于 $\pm e_e$。系数张量是 $D$ 个 equality wires 的乘积，故目标价格为 $2Dm$。

### 3.1 一般电路编译出的是什么

任意 $s$ 门电路，提取每个变量组次数为一的部分后，可以按平衡组集合分组，写成至多 $2^d$ 个张量之和，每一项在自己的平衡割上的秩至多

$$
R\le C3^d(s+1). \tag{8}
$$

一个足够的证明是在每门保存所有组次数为零或一的分量，乘法作不交子集卷积；沿展开选择首次进入 $[d/3,2d/3]$ 的门，并按该门及其组集归类。两侧变量组不交，所以得到外积。按相同组集汇总至多带来电路大小的秩预算。该过程允许原电路中任意非多线性中间结果和抵消。新版 H Lemma 4.2 有更好的 $C(s+1)(d+1)^2$ 界，但这里的保守 (8) 已够用。

### 3.2 每个割只支付一个共享 rank label

令 $w_S$ 为 $S$ 一侧全部 terminals 的向量和。内部边抵消，故

$$
\|w_S\|^2=|\partial S|\ge\gamma d.
$$

一个在 $S|S^c$ 上 rank 不超过 $R$ 的任意张量，可由两个 hub 间一条 $R$ 维 wire，加两侧任意局部线性映射供应。这里两侧因子的计算不额外收费，故是对所有低秩项有效的宽松上界。取两个 hub 为

$$
\pm u\frac{w_S}{\|w_S\|},\qquad u=\frac{\sqrt\gamma}{\Delta\sqrt d}.
$$

由 $\sqrt{1+t}\le1+t/2$，发送所有半边 indices 的总长度至多

$$
2D-2u\|w_S\|+Du^2.
$$

加上 hub 间共享标签成本，得到

$$
H(T_S)\le2Dm-2mu\sqrt{\gamma d}+Dmu^2+2u\log_2R. \tag{9}
$$

若 $\log_2R\le(\sqrt\gamma/4)m\sqrt d$，利用 $D\le\Delta d/2$，(9) 变成

$$
H(T_S)\le2Dm-\frac\gamma\Delta m. \tag{10}
$$

所有 cuts 共享同一 terminal placement；各 cut 的 hub 可不同，并同时纳入一个有限 Euclidean 配置。把同一 cut 内的 rank-one 项先合为一个 rank-$R$ 张量至关重要：共同 rank label 按 hub 间距离付 $\log R$，最后只为至多 $2^d$ 个 cut classes 付 selector 费。

由 (5)、(6)，求和最多增加 $2d\sqrt{\pi\ln(2D)}$。因此，只要

$$
m\ge\frac{4\Delta\sqrt\pi}{\gamma}\,d\sqrt{\ln(2D)}, \tag{11}
$$

全体这些和仍满足 $H\le2Dm-\gamma m/(2\Delta)$，与目标价格矛盾。结合 (8)，有

$$
\log_2(\underline L(g_{\Gamma,m})+1)
\ge\frac{\sqrt\gamma}{4}m\sqrt d-O(d). \tag{12}
$$

### 3.3 为什么 formal border 也成立

在固定有限目标次数的系数空间中，取逐组一次分量是线性映射。一个 formal Laurent 电路的该分量的零次项，位于相应 rank-bounded mixed-cut sums 的 Zariski 闭包中。价格 sublevel 闭性直接保留 (10) 加 selector 后的严格余量。中间系数有极点、degree 很高或项间抵消均不破坏这一点。这里不需要把每个低秩因子单独取有限极限。

## 4. 复用 11 月 4 日的 Hom→rook 归约

### 4.1 下降阶乘使 incidence labels 一致

给一个无孤立点简单二分 pattern $H$，有 $t$ 条边、$v$ 个点，每点标签集为 $D_a$，边权为 $W_e$。把每个基础标签复制 $q'$ 次；颜色 inclusion-exclusion 使一个 $t$ 匹配恰好使用每种 pattern-edge 颜色一次。所得匹配加权和是 $q'$ 的次数至多 $2t$ 的多项式

$$
P(q')=\sum_{\text{incidence labels}}\prod_eW_e
\prod_{a,i}(q')_{d_{a,i}}.
$$

每个非空标签类的下降阶乘都有且只有一个 $q'$ 因子；因此最低可能次数为 $v$，恰好选择每个 pattern 点的全部 incidences 使用同一标签。于是

$$
[q'^v]P(q')=c_HZ_H,
\qquad c_H=(-1)^{2t-v}\prod_a(\deg_Ha-1)!\ne0. \tag{13}
$$

在 $q'=0,1,\ldots,2t$ 插值，加 $2^t$ 颜色筛选，就用 $(2t+1)2^t$ 个 $R_{M,t}$ 的常数/变量投影恢复 $Z_H$，其中可统一取

$$
M=2t\max\left\{\sum_{a\in L}|D_a|,\sum_{a\in R}|D_a|\right\}. \tag{14}
$$

该恒等式来自历史 [Rook Log, Theorem 4.2 / clone-coherence](RESEARCH_HISTORY_LATE.md)，本轮不是其首次提出。

### 4.2 把目标图张量送入这个接口

将 $\Gamma$ 的每条边插入一个中点。原顶点的标签是它的全部 incident edge labels 的 tuple，有 $q^{\deg(v)}$ 种；中点标签有 $q$ 种。每条 incidence 的权重检查标签一致，且每个原顶点任选一条 incident edge 携带变量 $X_{v,\cdot}$，其余只携带零或一。这给出 (7) 的 Hom 表达，pattern 边数 $t=2D\le\Delta d$，

$$
M\le2t\max\{d2^{\Delta m},D2^m\}. \tag{15}
$$

若 $t\le h$，再用

$$
[u^{h-t}]R_{N,h}(Y\oplus uI_{h-t}\oplus0)=R_{M,t}(Y) \tag{16}
$$

填充阶数；左式的实际 $u$ 次数不超过 $h-t$，可用 $h-t+1$ 次常数取值恢复。对于 border approximant，即使其 $u$ 次数更高，同一线性取值算子只须在极限多项式上实现 (16)，故归约仍成立。

## 5. 同一 N 下的统一参数选择

令 $x=\log_2N$，固定充分小的 $c_1>0$ 使 $\Delta c_1<1/4$，取 $m=\lfloor c_1x\rfloor$。再取

$$
d\asymp a\min\left\{h,\frac{x}{\sqrt{\log x}}\right\}, \tag{17}
$$

其中 $a>0$ 足够小，舍入到可取固定度 expanders 的偶数规模。标准 bounded-degree expander 存在性足够；本结论不要求一致地生成该 expander。对大 $N$，(11) 成立、$t\le h$，并由 (15) 得

$$
M=\operatorname{poly}(x)N^{\Delta c_1}<N/4,
\qquad M+h-t\le N.
$$

先在 t 阶做 clone 与颜色筛选，再 padding 到 h 阶。因此调用次数至多 $(h-t+1)(2t+1)2^t$，不是 $2^h$；各调用只有常数/变量替换。由于 $h\le N/2$，host 与 padding 同时装得下，且插值次数 $h-t+1\le N$。即使再保守计入 $N^2$ 的替换开销，对数总损失也只有 $O(d+x+\log h)=O(x)$，所有常数可与 h 无关。固定 $H_0$ 足够大以容纳 expander 的偶数取整。将 (17) 代入 (12) 得 (U)。

当 $h=\lceil x^A\rceil$，主项相对于 $Cx$ 发散，吸收损失即得 (2)。对 $0<A<1$，$d\asymp x^A$；对 $A\ge1$，$d\asymp x/\sqrt{\log x}$。

## 6. 任意多项式完成都继承下界

设 $Q$ 是任意次数的多项式，只要求

$$
[z^h]Q(J_N+zY)=(N-h)!R_{N,h}(Y)
$$

对所有独立方向变量成立。对计算 $Q$ 的电路逐门保存 $z$ 次数 $0,\ldots,h$ 的系数，产生 $O((h+1)^2(L(Q)+1))$ 门的 $R_{N,h}$ 电路。相同构造作用于 Laurent 电路，给出

$$
\underline L(R_{N,h})\le C(h+1)^2(\underline L(Q)+1). \tag{18}
$$

所以 (U)、(U1) 及 (2)–(4) 也适用于在该阶响应上匹配永久式的最便宜多项式完成，至多修改损失中的常数。无需限制 $\deg Q$，无需让 $Q$ 在其他阶上等于永久式。

## 7. 与旧路线的边界

旧图目标的 parties 常是图的边，隐标签位于顶点；本证明的目标以顶点为 parties，隐标签位于边。拆开 half-edges 后的价格，也不对跨不同站点混合 indices 的任意粗粒度 GL 变换免费单调。这个区别保留了旧 Homologous Supports 的 universal-spectrum ratio no-go。

另外，旧参数窗若固定 $d=\Theta(\log n),q=n$，不满足 (11)。本证明为 rook response 重新选择 $d$，并没有自动证明旧固定图族上的全部 $\beta$ 或 $p_{\rm leg}\notin A_E\ker B_E$ 命题。

本定理的验证边界见 [CLAIMS](../CLAIMS.md)；关于来源版本与昨天的归属修正见 [ERRATA](../ERRATA.md)。

## 8. 参数化类推论

统一的固定 h 切片排除任意 $f(h)N^B$ 型精确或 formal-border 上界。部分永久式另有一个直接的 weft-1 加权 Boolean 求和表达，因此在相同外部前提下得到 $\mathrm{VFPT}_{\mathbb C}\subsetneq\mathrm{VW}[1]_{\mathbb C}$。完整量词、标准定义及证明见 [参数化分离](PARAMETERIZED_SEPARATION.md)。

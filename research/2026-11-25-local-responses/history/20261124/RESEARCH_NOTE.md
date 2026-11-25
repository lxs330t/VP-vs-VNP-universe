---
title: "秩一基点的多对数阶 Taylor 响应"
subtitle: "复制插值、扩张图张量与一条条件性闭合证明"
author: "独立研究续接记录"
date: "2026年11月24日"
---

# 1. 本轮结论与证据范围

本轮重新阅读了原包的五份说明、启动词、检验程序、Lean 声明文件，复跑了全部原有精确检验，并核对了原包 S1 的相关证明段落。随后取得 S5 的固定版本原稿，核对其严格缩线定义、stretch 定理、边界复杂度模型和低次数应用。这里记录新增推导；原始交接内容保留在 `original/Local_Taylor_Jets/`。

**本轮最强结论是一个明确依赖外部定理的推论：以 S5 的 Theorem 3.1（stretch theorem）为输入，原包的首选目标可以闭合。**

具体地，在复数域、允许任意常数和中间共享的一般无除法算术电路中，存在固定常数 $A,c>0$ 和 $N_0$，使
\[
\boxed{\forall N\ge N_0,\qquad
\underline L\!\left(R_{N,\lceil(\log_2N)^A\rceil}\right)
\ge 2^{c(\log_2N)^{5/4}}.}
\tag{T2}
\]

因此，在全一矩阵 $J_N$ 这一个基点上，只匹配永久式在全部独立方向上的这一阶响应，所需局部完成也有同阶下界。这里的 $A$ 不随 $N$ 变化，但本轮不能给出其数值。

以下内容有完整的本轮证明：复制插值归约、边界模型下的复合、无严格缩线时的扩张图引理、所有充分大 $N$ 的参数匹配、低秩方向公式。本轮没有重新证明 S5 的 stretch 定理，也没有运行 S1 或 S5 的完整 Lean 工程。S5 官方形式化范围说明只明确覆盖 exact circuits 的超多项式分离；不能把本报告依赖的定量 border/stretch 输入说成已经在本轮通过 Lean 验证。

## 1.1 模型

所有对数均为二进制。$L(f)$ 计二输入加法、乘法电路大小，允许任意复常数与共享；减法可由乘以 $-1$ 实现，所有出现的除法均只除以非零常数。$\underline L(f)$ 允许常数位于 $\mathbb C((\varepsilon))$，输出须为
\[
f+\varepsilon g,\qquad g\in\mathbb C[[\varepsilon]][X].
\]
中间结果可以有 Laurent 极点。次数和输入数不作为额外限制。下文的归约均能保持这个模型。

定义
\[
R_{N,h}(Y)=\sum_{\substack{I,J\subseteq[N]\\|I|=|J|=h}}
\operatorname{PER}Y[I,J],\qquad 1\le h\le N.
\]
它是所有大小为 $h$ 的二分匹配的权重和，每个匹配单项式的系数为 $1$。

# 2. 原包起点的核查

在排列乘积中选择 $h$ 个扰动因子后，所选行列必须互异。每个这样的部分匹配恰有 $(N-h)!$ 种排列完成。因此
\[
[z^h]\operatorname{PER}_N(J_N+zY)=(N-h)!R_{N,h}(Y).
\tag{2.1}
\]
若扰动仅在左上 $h\times h$ 块，则右边变为 $(N-h)!\operatorname{PER}_h$。

设 $C(N,h)$ 为所有满足上述全方向响应条件的完成多项式 $Q$ 的最小边界电路大小。对电路每个门保存 $z^0,\ldots,z^h$ 系数，在乘法门做截断卷积，即有
\[
\underline L(R_{N,h})\le C_0(h+1)^2\bigl(C(N,h)+1\bigr).
\tag{2.2}
\]
反向取 $Q(Y)=(N-h)!R_{N,h}(Y)$，利用 $R_{N,h}$ 为 $h$ 次齐次，得到
\[
C(N,h)\le\underline L(R_{N,h})+O(1).
\tag{2.3}
\]
边界情形在 $\mathbb C((\varepsilon))[z]/(z^{h+1})$ 中做同一运算；仅需最终输出关于 $\varepsilon$ 正则。固定线性操作 $[z^h]$ 与最终的 $[\varepsilon^0]$ 相容。

原包正特征部分的主公式与精确见证没有在本轮改变。其脚本的全部既定测试通过。主线继续保持复数域及一般边界电路。

# 3. 新归约：用复制数的最低系数强制标签一致

## 3.1 精确陈述

设 $H=(U,V,E)$ 为没有孤立点的有限简单二分图。记
\[
t=|E|\ge1,\qquad v=|U|+|V|.
\]
每个模式顶点 $a$ 有标签集 $D_a$，边 $e=ab$ 有权表 $W_e(i,j)$。定义
\[
Z_H(W)=\sum_{i_a\in D_a\ (a\in U\cup V)}
\prod_{e=ab\in E}W_e(i_a,i_b).
\tag{3.1}
\]
权表可以是独立变量、重复变量、常数，或给定的多项式。

令
\[
B=\max\left\{\sum_{a\in U}|D_a|,\ \sum_{a\in V}|D_a|\right\},
\qquad M=2tB.
\]
则 $Z_H$ 可以由至多
\[
\boxed{(2t+1)2^t}
\tag{3.2}
\]
个 $R_{M,t}$ 的代入值作有理线性组合得到。当每项 $W_e(i,j)$ 都是 $0,1$ 或某个输入变量时，每个代入都是普通投影，因而
\[
\boxed{\underline L(Z_H)\le C_1(2t+1)2^t
\bigl(\underline L(R_{M,t})+1\bigr).}
\tag{3.3}
\]
精确电路满足同样的界。对一般多项式权表，另计构造这些权表的共享电路开销。

## 3.2 构造

先把每个标签点 $(a,i)$ 复制为
\[
(a,i,1),\ldots,(a,i,q).
\]
模式边 $e=ab$ 对应的每一条宿主边
\[
(a,i,r)\longleftrightarrow(b,j,s)
\]
赋权 $W_e(i,j)$，并赋予颜色 $e$。对 $S\subseteq E$，仅保留 $S$ 中的边色，所得矩阵记作 $Y_{q,S}$。对一般整数 $q\ge0$，矩阵两侧至多 $qB$ 个点；在实际查询的 $0\le q\le2t$ 上，统一补零到 $M\times M$。

定义整数点上的函数
\[
P_H(q)=\sum_{S\subseteq E}(-1)^{t-|S|}R_{qB,t}(Y_{q,S}),
\tag{3.4}
\]
其中尺寸不足以容纳 $t$ 条边时，匹配和按零处理。包含排除使一个匹配仅在每种颜色均出现时保留。它共有 $t$ 条边、$t$ 种颜色，所以每种颜色恰出现一次。

## 3.3 为什么最低系数产生一致性

先独立选择每个 incidence 的底层标签。对于模式顶点 $a$ 及标签 $i$，设 $d_{a,i}$ 条 incidence 选择了该标签。为了构成宿主中的匹配，这些 incidence 使用的复制编号必须互异，有
\[
(q)_{d_{a,i}}=q(q-1)\cdots(q-d_{a,i}+1)
\]
种选择。因此 $P_H(q)$ 实际上是一个次数至多 $2t$ 的多项式，并有精确展开
\[
P_H(q)=\sum_{\text{incidence 标签}}
\left(\prod_eW_e\right)
\prod_{a,i:\,d_{a,i}>0}(q)_{d_{a,i}}.
\tag{3.5}
\]
每个使用中的底层标签贡献至少一个 $q$，而每个模式顶点至少使用一个标签。故最低可能次数为 $v$；恰好在每个模式顶点仅使用一个底层标签时，才有 $q^v$ 项。也就是说，该系数强制同一顶点所有 incidence 标签相等。

由
\[
[q](q)_r=(-1)^{r-1}(r-1)!,\qquad r\ge1,
\]
可得
\[
\boxed{[q^v]P_H(q)=c_H Z_H(W),\qquad
c_H=(-1)^{2t-v}\prod_a(\deg_H(a)-1)!\ne0.}
\tag{3.6}
\]
这是所需归约。注意 $q$ 的次数界是 $2t$，因为每条匹配边有两个端点。

令
\[
\lambda_j=[q^v]\prod_{\substack{0\le r\le2t\\r\ne j}}
\frac{q-r}{j-r},\qquad 0\le j\le2t.
\]
Lagrange 插值将归约写为完全显式的形式
\[
Z_H=\frac1{c_H}\sum_{j=0}^{2t}\lambda_j
\sum_{S\subseteq E}(-1)^{t-|S|}R_{M,t}(Y_{j,S}).
\tag{3.7}
\]

## 3.4 边界电路为何保持有效

复制同一个 $R_{M,t}$ 的近似电路，在每份中作上述精确代入，再作固定有理线性组合。每个输出都有正确的 $\varepsilon^0$ 系数且无负次幂；有限求和仍具有这两个性质。颜色筛选与 $q$ 插值只涉及有限线性操作，不需要任何关于极限速度的一致性假设。

## 3.5 一个可手算的例子

设 $H$ 为两条边共用一个左端点的星形，中心标签为 $a$，两个叶端分别为 $b,c$。则
\[
Z_H=\sum_{a,b,c}u_{ab}v_{ac}.
\]
两次中心标签相同时，克隆因子为 $(q)_2q^2=q^4-q^3$；不同时为 $q^4$。所以
\[
-[q^3]P_H(q)=Z_H.
\]
检验脚本的一组整数权表给出
\[
P_H(q)=1020q^4-552q^3,\qquad Z_H=552.
\]
这验证了系数符号，也显示复制编号不同与底层标签相同可以同时成立。

# 4. 直接把稀疏图张量放入匹配响应

设 $\Gamma$ 为没有孤立点的图，具有 $d$ 个顶点、$D$ 条边、最大度 $\Delta$。每条边携带 $m$ 位标签，$q_0=2^m$。定义图张量的收缩多项式
\[
g_{\Gamma,m}(X)=\sum_{\alpha:E(\Gamma)\to[q_0]}
\prod_{a\in V(\Gamma)}X_{a,\alpha|_{E(a)}}.
\tag{4.1}
\]
每个顶点是一组独立变量；总次数为 $d$，变量数至多 $d2^{\Delta m}$。

将 $\Gamma$ 的每条边细分一次，得到二分 incidence 图 $H$：左点是原顶点，右点是原边。令原顶点 $a$ 的标签为其整个局部元组 $[q_0]^{\deg(a)}$，原边的标签为 $[q_0]$。每个 incidence 检查局部元组的对应坐标与该边标签相等。对每个原顶点选一个 incidence，把它的变量 $X_{a,\rho}$ 也放在这条边上；其余 incidence 仅作一致性检查。

于是每个权表条目都是 $0,1$ 或某个变量，而且
\[
\boxed{Z_H=g_{\Gamma,m},\qquad t=|E(H)|=2D.}
\tag{4.2}
\]
复制归约的公共宿主尺寸可以取
\[
M=2t\max\left\{\sum_a2^{m\deg(a)},D2^m\right\}
\le2t\max\{d2^{\Delta m},D2^m\}.
\tag{4.3}
\]
对于有界度图，匹配阶数 $t=O(d)$，归约次数为 $2^{O(d)}$。这正是后续保持定量下界的关键。

原包建议的团归约也能实现：对 $K_k$ 的 incidence 图，$t=k(k-1)$，右标签用有序对 $(a,b)$、$a\ne b$，一致性边的一侧携带 $x_{ab}$。所得 $Z_H=k!\mathrm{Cl}_{n,k}$。宿主为 $O(k^4n^2)$，查询代价为 $2^{O(k^2)}$。但是 S5 的低次数团应用只给“足够大的常数 $A$”，直接移植可能损失过大。后续证明因此直接使用有界度图张量。

# 5. 无严格缩线时的图张量下界

本节重写 S5 的几何论证，使所用条件及常数可独立核查。

## 5.1 严格缩线的定义

把 $D$ 对终端放在欧氏单位球的 $\pm e_1,\ldots,\pm e_D$。每对终端之间有 $m$ 个独立二元指标，即宽度为 $m$ 的恒等线束，其张量记为 $C_{D,m}$。局部张量表任意；一条宽度为 $b$ 的线束连接位置 $x,y$ 时，成本为 $b\|x-y\|$。局部计算不计成本。

若 $C_{D,m}$ 能写成 $J$ 个这样的网络之和，每个网络成本至多 $w$，并且
\[
w+2D\log_2J<2Dm,
\tag{5.1}
\]
就称存在严格缩线。定义允许内部节点；“无严格缩线”表示对所有有限 $D,m,J$ 均无此证书。它与“存在严格缩线”构成逻辑上的穷尽二分。

## 5.2 平衡乘积分解

设一个 $d$ 组变量的多项式由大小 $s$ 的电路给出，只保留每组次数为 $1$ 的分量。在每个门保存各组次数为 $0$ 或 $1$ 的分量，乘法使用不交子集卷积，成本至多 $C3^d(s+1)$。

在所得分量的展开中，从输出沿着拥有较多变量组的子因子向下，直到第一次遇到组数在 $[d/3,2d/3]$ 内的门，并按这个门及其组集合收集。每项成为一个只依赖该组集合的因子乘以一个只依赖互补集合的因子。因此系数张量可以写成至多 $2^d$ 个项之和，每项在某个平衡割上的秩至多
\[
R\le C3^d(s+1).
\tag{5.2}
\]
这个保守界足够使用；更精细的门级收集可把每割秩界写成 $s$。整个论证适用于 Laurent 系数环。

## 5.3 几何引理

假设每个平衡割 $S$ 都满足
\[
|\partial_\Gamma S|\ge\gamma d,
\qquad \frac d3\le|S|\le\frac{2d}3,
\tag{5.3}
\]
并且
\[
m\ge\frac{2\Delta^2}{\gamma}d^2.
\tag{5.4}
\]
若不存在严格缩线，则存在仅依赖 $\Delta,\gamma$ 的常数 $C_2$，使
\[
\boxed{\log_2(\underline L(g_{\Gamma,m})+1)
\ge\frac{\sqrt\gamma}{4}m\sqrt d-C_2d-C_2.}
\tag{5.5}
\]

证明。对每条边的两个终端选择位置 $\pm e_e$。整个系数张量就是 $C_{D,m}$。对于一个平衡割 $S$，令 $w_S$ 为 $S$ 一侧全部终端的位置向量之和。内部边的两个向量抵消，割边留下一个单位向量，所以
\[
\|w_S\|^2=|\partial_\Gamma S|\ge\gamma d.
\tag{5.6}
\]
设 $b=\lceil\log_2\max\{2,R\}\rceil$。秩至多 $R$ 的项可由两个 hub 间的 $b$ 位桥实现，所有终端把其 $m$ 位指标送往对应 hub。把两个 hub 放在
\[
\pm u\frac{w_S}{\|w_S\|},\qquad
u=\frac{\sqrt\gamma}{\Delta\sqrt d}.
\]
对足够大 $d$，两个 hub 都在单位球内。由 $\sqrt{1+x}\le1+x/2$，所有终端到 hub 的总长度至多
\[
2D-2u\|w_S\|+Du^2.
\]
因此每项网络的成本至多
\[
W\le2Dm-2mu\sqrt{\gamma d}+Dmu^2+2ub.
\tag{5.7}
\]
如果 $b\le m\sqrt{\gamma d}/4$，利用 $D\le\Delta d/2$，可得
\[
W\le2Dm-\frac\gamma\Delta m.
\tag{5.8}
\]
而项数 $J\le2^d$，选择成本不超过
\[
2D\log_2J\le\Delta d^2.
\]
结合 (5.4)，便有 $W+2D\log_2J<2Dm$，产生严格缩线。矛盾说明 $b>m\sqrt{\gamma d}/4$。再用 (5.2)，得到 (5.5)。

## 5.4 边界网络为何也产生精确证书

上述边界电路先给出一个固定有限布局族的网络和的形式极限。形式弧的常数点属于该参数像的 Zariski 闭包。设目标张量 $T$ 在此闭包中。对固定 $r$，$T^{\otimes r}$ 位于所有实际网络和的 $r$ 次幂的线性张成中，因为该线性空间是闭的。

原张量的 ambient 维数固定，$\operatorname{Sym}^r$ 的维数为关于 $r$ 的多项式。因此 $T^{\otimes r}$ 是 $\operatorname{poly}(r)$ 个实际网络和的 $r$ 次幂的线性组合。展开后有至多 $\operatorname{poly}(r)J^r$ 项，每项成本至多 $rW$，终端线宽为 $rm$。额外的选择成本仅为 $O(\log r)$，被原来的线性严格余量吸收。故一个严格的边界缩线会产生某个精确严格缩线。此步也说明 (5.5) 适用于本题的形式边界模型。

# 6. 把所有参数落到同一个 $N$

固定有界度扩张图族，使 $\Delta,\gamma>0$ 与图的大小无关；可在每个充分大的偶数阶选择一张满足 (5.3) 的图。这里只需非一致存在性。

令 $x=\log_2N$。先选择固定 $c_0>0$，使 $c_0\Delta<1/4$；再选择足够小的固定 $a>0$。对每个充分大的 $N$ 取
\[
m=\lfloor c_0x\rfloor,\qquad
d=2\left\lfloor\frac{a\sqrt x}{2}\right\rfloor.
\tag{6.1}
\]
把 $a$ 选得满足 $a^2<\gamma c_0/(8\Delta^2)$，即可在所有充分大的 $N$ 上保证 (5.4)。此外可要求 $\Delta a<1/2$。

由 (5.5)，无严格缩线时
\[
\log_2\underline L(g_{\Gamma,m})\ge c_3x^{5/4}
\tag{6.2}
\]
对固定 $c_3>0$ 成立。归约的原始匹配阶数为
\[
t=2D\le\Delta d=O(\sqrt x),
\]
宿主尺寸满足
\[
M\le\operatorname{poly}(x)2^{\Delta c_0x}
\le N^{1/4+o(1)}<N/2.
\tag{6.3}
\]

现在令 $H=\lceil x^A\rceil$，其中 $A\ge1/2$ 固定。由上述常数选择，最终 $H\ge t$。加入 $H-t$ 条孤立匹配边，每条权重同为 $u$，再补零行列至 $N$，则
\[
[u^{H-t}]R_{N,H}\bigl(Y\oplus uI_{H-t}\oplus0\bigr)
=R_{M,t}(Y).
\tag{6.4}
\]
因为 $u$ 次数至多 $H-t$，使用 $H-t+1$ 个点即可提取。原宿主和孤立边总数为 $M+H-t<N$，所以填充实际可行。代入 (3.3) 得
\[
\underline L(g_{\Gamma,m})
\le C_4(2t+1)2^t(H-t+1)
\bigl(\underline L(R_{N,H})+1\bigr).
\tag{6.5}
\]
其对数开销是
\[
O(t+\log H)=O(\sqrt x+\log x)=o(x^{5/4}).
\]
因此无严格缩线分支已经给出
\[
\boxed{\log_2\underline L(R_{N,\lceil x^A\rceil})
\ge c_5x^{5/4}\quad(A\ge1/2\text{ 固定}).}
\tag{6.6}
\]
这里每个充分大的 $N$ 都单独选参，没有只在一条子列上证明。

进一步取 $d\asymp\min\{H,\sqrt x\}$，同一证明在任意固定 $A>0$ 下给出无严格缩线分支的
\[
\log_2\underline L(R_{N,\lceil x^A\rceil})
\ge\Omega\!\left(x^{\,1+\min\{A,1/2\}/2}\right).
\tag{6.7}
\]
主定理只需要 (6.6)。

# 7. 有严格缩线时：明确调用 S5 的 stretch 定理

S5 Theorem 3.1 的内容是：在相应特征下，若存在严格缩线，则其通用 VNP 家族 $f_n$ 存在固定 $\sigma>0$，使所有充分大的 $n$ 满足
\[
\underline L(f_n)>2^{n^\sigma}.
\tag{7.1}
\]
该原稿甚至允许只在次数 $n$ 的系数空间中逼近。因此它覆盖本题要求整个输出形式趋近的更窄模型。具体地，把本题电路输出投影到有限维的次数 $n$ 系数空间，形式 Laurent 弧的常数点必在相应参数像的 Zariski 闭包。

在复数域，永久式的经典 VNP 投影完备性给出固定常数 $C,b>0$ 和整数尺寸 $p(n)\le Cn^b$，使 $f_n$ 是 $\operatorname{PER}_{p(n)}$ 的投影。于是
\[
\underline L(\operatorname{PER}_{p(n)})\ge2^{n^\sigma}
\]
至多相差模型约定的常数因子。

为了覆盖每个充分大的整数 $r$，取
\[
n=\left\lfloor\left(\frac r{2C}\right)^{1/b}\right\rfloor.
\]
此时 $p(n)\le r$。通过恒等阵填充，$\operatorname{PER}_{p(n)}$ 是 $\operatorname{PER}_r$ 的投影；所以存在 $c_6>0$ 使
\[
\boxed{\log_2\underline L(\operatorname{PER}_r)
\ge c_6r^{\sigma/b}}
\tag{7.2}
\]
对所有充分大的 $r$ 成立。

将 $R_{N,H}$ 的左上 $H\times H$ 块外变量置零，得到 $\operatorname{PER}_H$。因此选择固定
\[
A>\max\left\{\frac12,\frac{5b}{4\sigma}\right\}
\tag{7.3}
\]
即有
\[
\log_2\underline L(R_{N,\lceil x^A\rceil})
\ge c_6x^{A\sigma/b}
\ge c_7x^{5/4}
\]
对所有充分大的 $N$ 成立。

# 8. 合并二分，返回局部完成

如果不存在严格缩线，(6.6) 给出目标，例如取 $A=1/2$ 即可。如果存在严格缩线，S5 的定理给出一个固定 $\sigma$，再按 (7.3) 选择一个固定 $A$。因此，在采用 S5 stretch 定理的前提下，无须确定实际发生哪一支，就能证明 (T2) 的存在量词。

注意：不能在无严格缩线分支引用一个不存在的缩线证书来定义 $\sigma$；正确逻辑是分别在两支中证明“存在固定 $A$”，再用穷尽二分得到同一存在性结论。

由 (2.2)，
\[
\log_2(C(N,H)+1)
\ge\log_2\underline L(R_{N,H})-O(\log H).
\]
因为 $H=\lceil(\log_2N)^A\rceil$，损失只有 $O(\log\log N)$。故存在固定 $A,c'>0$，使任何合格完成 $Q$ 都满足
\[
\boxed{\underline L(Q)\ge2^{c'(\log_2N)^{5/4}}}
\tag{8.1}
\]
对全部充分大的 $N$ 成立。$Q$ 的其他 Taylor 阶、总次数和单项式形状仍然完全自由。

这比仅把原包 S1 的永久式下界代入 $H=\operatorname{polylog}N$ 更强。推进来自两处的配合：复制插值使全方向响应能读出稀疏图的一致性张量；严格缩线的另一分支由外部 stretch 定理提供更强的永久式下界。

# 9. 方向受限时的精确压缩与物理解释

上述下界针对整张独立方向矩阵。若方向本身以因子坐标给出
\[
Y=UV^{\mathsf T},\qquad U,V\in\mathbb C^{N\times r},
\]
则存在另一条精确公式。定义
\[
a_\alpha(U)=[t^\alpha]\prod_{i=1}^N
\left(1+\sum_{b=1}^rU_{ib}t_b\right),
\qquad\alpha!=\prod_{b=1}^r\alpha_b!.
\]
有
\[
\boxed{R_{N,h}(UV^{\mathsf T})
=\sum_{|\alpha|=h}\alpha!\,a_\alpha(U)a_\alpha(V).}
\tag{9.1}
\]
证明是展开每条匹配边的潜在颜色 $b$。左右分别选择顶点并分配颜色；给定每种颜色的占据数 $\alpha_b$，其内部恰有 $\alpha_b!$ 个双射。

保存所有 $|\alpha|\le h$ 的截断系数，只需 $\binom{h+r}{r}$ 个状态，故
\[
L_{U,V}(R_{N,h}(UV^{\mathsf T}))
\le O\!\left(Nr\binom{h+r}{r}\right).
\tag{9.2}
\]
这里明确在给定因子坐标下计电路，未假定从任意独立 $Y_{ij}$ 免费求得因子。固定 $r$ 时，$h=\operatorname{polylog}N$ 显然具有多项式大小电路。

在 $h$ 玻色子空间中，令
\[
|\Omega_{N,h}\rangle=\sum_{|I|=h}|1_I\rangle,
\]
其中 $|1_I\rangle$ 是标准归一化的无碰撞 Fock 基。对对称张量幂 $\Gamma_h(Y)=\operatorname{Sym}^h(Y)$，
\[
\langle1_I|\Gamma_h(Y)|1_J\rangle=\operatorname{PER}Y[I,J],
\]
因此
\[
\boxed{R_{N,h}(Y)=
\langle\Omega_{N,h}|\Gamma_h(Y)|\Omega_{N,h}\rangle.}
\tag{9.3}
\]
若 $Y=UV^{\mathsf T}$，矩阵元通过 $\operatorname{Sym}^h(\mathbb C^r)$ 因子分解，中间维数为 $\binom{h+r-1}{h}$；占据数展开正好给出 (9.1)。这里无需 $Y$ 酉，是精确代数表示。

由此可见，秩一背景 $J_N$ 把 $N-h$ 个未扰动因子压成 $(N-h)!$，而 $h$ 个活跃扰动仍能探测方向矩阵的全部模式。方向本身低秩时，才出现上述可计算的有限模式压缩。

# 10. 更好的普遍上界与一条失败筛选

## 10.1 两侧碰撞分拆

令 $\Pi_h$ 为 $[h]$ 的集合分拆格，
\[
\mu(\pi)=\prod_{B\in\pi}(-1)^{|B|-1}(|B|-1)!.
\]
把 $h$ 条有标号不交边的左右端分别按 $\pi,\sigma$ 合并，所得二分多重图记为 $F_{\pi,\sigma}$。两侧注入性指标的 Möbius 反演给出
\[
\boxed{h!R_{N,h}(Y)=\sum_{\pi,\sigma\in\Pi_h}
\mu(\pi)\mu(\sigma)\operatorname{Hom}(F_{\pi,\sigma};Y).}
\tag{10.1}
\]
必须保留多重边对应的重复权因子 $Y_{ij}^a$，不能使用 Boolean 邻接矩阵的幂等性。

每个商图先消去树枝并保留一元权，余下二核每侧至多 $h/2$ 个顶点；枚举较小侧，另一侧逐点求和。商图数至多 $\operatorname{Bell}(h)^2\le h^{2h}$，由此得到一个完全初等、便于核查的界
\[
L(R_{N,h})\le h^{O(h)}N^{\lfloor h/2\rfloor+2}.
\tag{10.2}
\]
它不是声称最优已知界，仍然容许 (T2)。作为更简单的算法，逐行子集动态规划给出
\[
L(R_{N,h})\le O\!\left(N\sum_{j=0}^h(j+1)\binom Nj\right).
\]
当 $h\le N/3$，特别是本题多对数阶区域，可简化为 $O(Nh\binom Nh)$。在 $h$ 接近 $N/2$ 时不能无条件省掉这项求和。

## 10.2 单一赋权不能在偶圈上替代颜色筛选

考虑只强制顶点度数、再给边类型赋 $\varepsilon^{w_e}$ 以选取“每边一次”的尝试。在 $C_4$ 上，所需重数向量
\[
(1,1,1,1)=\tfrac12(2,0,0,2)+\tfrac12(0,2,2,0)
\]
是两个错误重数向量的中点，三者的各顶点度相同。任何线性赋权下，所需项的 valuation 都是两错误项的平均，不能严格小于二者。任意偶圈上的交替 circulation 给出同样障碍。

该反例仅排除这种没有额外抵消的标量单项式筛选，不排除一般电路抵消或其他构造。主证明保留 $2^t$ 的颜色包含排除，并已证实其参数成本可以承担。

# 11. 精确检验、来源与下一步

## 11.1 已执行的检验

- 原包 `verify_jets.py` 的全部测试通过：全一响应、HC 主块消失、正特征最低秩见证、偏主块响应和低秩因子展开。
- 新复制归约测试包含实际克隆图上的星形枚举、三角形 incidence 的完整标签展开、正确的符号与重数，以及两种标签无法形成三角形时的零输出。
- 新补充脚本核查单变量插值、孤立边填充、图张量代入及低秩方向公式。具体范围以 `verification/RESULTS.txt` 为准。

这些是恒等式与实现的有限范围检验，不是渐近电路下界的数值证明。渐近结论依赖正文的数学证明及已标明的外部输入。

## 11.2 文献用途

S5：OpenAI，*VP and VNP are different*，November 23, 2026 edition，固定提交 `e07100d36b22bcf8bb759f2f1abc7976ba472e47`。本轮使用 Definition 2.1 的严格缩线及 Theorem 3.1 的 stretch 输入；重新展开其无缩线几何论证。原稿与许可证保存在 `sources/openai/`。

原稿链接：<https://github.com/openai/math/blob/e07100d36b22bcf8bb759f2f1abc7976ba472e47/preprints/VP-and-VNP-are-different-November-23-2026/paper.pdf>。

官方形式化范围：<https://github.com/openai/math/blob/main/lean/docs/379.md>。本轮只核对声明范围，没有构建其 Lean 工程。

S1：Claude（Anthropic），*VP ≠ VNP over every field*，原包所附固定版本。其局部匹配起点和边界定义用于对照；本轮 (T2) 的二分不需要比较 S1 flat/contracting 与 S5 shortening/no-shortening。

计数与图同态背景：Curticapean--Marx (2014), arXiv:1407.2929；Curticapean--Dell--Marx (2017), arXiv:1705.01595。前者处理二分匹配参数化计数，后者提供同态基框架。这里的符号恒等式、查询成本与边界电路复合单独证明，不从条件性计数时间下界推出复数电路下界。

参数化代数背景：Bläser--Engels (2019), *Parameterized Valiant's Classes*, arXiv:1907.12287。团多项式的参数化完备性已有研究；本轮不主张复制/插值思想或匹配的参数化困难性具有文献优先权。

投影完备性：Bürgisser, *Completeness classes in algebraic complexity theory*, arXiv:2406.06217。扩张图存在性可参见 Hoory--Linial--Wigderson, *Expander graphs and their applications*, Bull. AMS 43 (2006), 439--561。

## 11.3 精确状态表

| 项目 | 状态 | 依赖与限制 |
|---|---|---|
| 复制系数归约 (3.6)--(3.7) | 本轮纸笔证明、有限精确检验 | 特征零；一般权表需单独计构造成本 |
| 稀疏图张量到 $R$ 的归约 | 本轮纸笔证明 | 阶数 $2|E|$，次数 $2^{O(|E|)}$ |
| 无严格缩线分支 | 本轮展开证明 | 以“无严格缩线”为分支条件 |
| 存在固定 $A$ 的 (T2) | 对 S5 stretch 的已证明推论 | 未在本轮重证或形式化 S5 |
| 所有充分大的 $N$ | 已纳入证明 | 明确取整与双参数填充 |
| 数值化 $A$ | 未得到 | stretch 指数依赖未给出的缩线证书 |
| 对每个固定 $A>0$ 的完整结论 | 未得到 | 仅无严格缩线分支有该强度 |
| 低秩方向公式 | 本轮纸笔证明、精确检验 | 输入为 $U,V$ 因子坐标 |

下一步最值得核查的是 S5 stretch 的独立数学有效性，以及能否取得显式的伸展指数，从而给出具体 $A$。若要求完全去掉该外部输入，仍缺的是严格缩线分支对本题的下界，而不是匹配与标签一致性之间的归约。若接受该外部定理，原包首选目标已不再缺一条内部归约引理。

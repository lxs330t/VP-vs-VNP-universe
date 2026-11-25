# 部分永久式的参数化分离：从统一阶数下界到 VFPT 严格包含

日期：2026-11-25。底域：$\mathbb C$。

## 0. 新颖性更正

本次补充原始文献核查后，抽象分离结论的归属应作如下更正；详细对照见 [新颖性审计](NOVELTY_AUDIT_20261125.md)，版本和页码见 [SOURCES](../SOURCES.md)。

1. **Rook／二分 matching 多项式的 VW[1] 归属和完备性已有文献依据。** Bläser–Engels 的 arXiv v2 全文 Lemmas 8.6–8.7，pp33–34，给出 matching 的代数困难性归约；Curticapean 2021 Theorem 4(2)，p9，明确列出相应 VW[1] 完备性。下文的 weft-1 构造是一个自包含的 membership 证明，不代表新建立了这一归属。
2. **抽象的 $\mathrm{VFPT}\subsetneq\mathrm{VW}[1]$ 也可由外部 H Theorem 4.1 与标准 clique 编码直接推出。** 每个网格顶点的局部标签作为兼容图的一组顶点、局部表变量作为顶点权，给出
   $$
   Z_{G_r,q}\le_p\operatorname{Clique}_{M,r^2},
   \qquad M\le r^2q^4.
   $$
   若 clique 有 FPT 型电路，其大小至多 $F(r^2)r^{2B}q^{4B}$，其中 $B$ 固定。外部 H 的 $q^{\Omega(\sqrt r)}$ 下界允许先固定足够大的 $r$，再让 $q\to\infty$，排除该上界。此推导只需要 clique 的 VW[1] membership，无需 rook 或 clone 归约。
3. **下文原有证明仍条件有效，保留为另一条推导。** 它通过本项目的统一 rook 下界直接排除任意参数因子，另外给出更具体的形式 border 上界排除。其作用是记录该定量接口及完整量词，不应被表述为本项目独有地攻克了抽象参数化分离。

所有涉及外部 G/H 的结论仍以所声明的外部定理为前提；本包没有独立认证其完整证明或 Lean 形式化，也不主张全球首次。特别地，不能把“新版 OA 的固定参数定量下界可推出分离”缩写成“仅由 VP≠VNP 就推出分离”。BE19-full Theorem 6.4 已证明的是相反方向，反向蕴含未由本次所核对文献建立。

## 1. 结论、归属和外部依赖

记 $\mathcal R=(R_{N,h})_{N\ge1,h\ge0}$，其中
$$
R_{N,h}(Y)=\sum_{\substack{I,J\subseteq[N]\\|I|=|J|=h}}
\operatorname{PER}Y[I,J],\qquad 0\le h\le N,
$$
并约定 $R_{N,0}=1$、$R_{N,h}=0$ 对 $h>N$。本笔记证明：

1. 无条件地，$\mathcal R\in\mathrm{VW}[1]_{\mathbb C}$；
2. 以新版欧氏价格外部定理 G 及本包 `LOCAL_JET_THEOREM` 给出的统一下界为前提，$\mathcal R\notin\mathrm{VFPT}_{\mathbb C}$；
3. 因而在相同外部前提下，
   $$
   \boxed{\mathrm{VFPT}_{\mathbb C}\subsetneq\mathrm{VW}[1]_{\mathbb C}.}
   \tag{P}
   $$
这是本包保留的定量 rook 路线：外部 G 提供下界输入，项目的 rook / 局部响应归约和参数核算给出统一阶数下界，下面用标准参数化代数定义完成推论。第 0 节说明了不经过这条路线的直接推导，以及已有文献的归属。

下述替代证明不需要调用 matching 的完备性定理；该完备性本身已有上述文献先例。本文不使用 Boolean #W[1] 假设或 ETH，也不由此宣称 Boolean 参数化计数类发生分离。

## 2. 标准定义的精确对齐

以下定义编号和脚注编号采用 Bläser–Engels, *Parameterized Valiant's Classes*, IPEC 2019 的 **14 页会议版**。与其 **42 页 arXiv v2 全文**的版本区别见文末参考及 [SOURCES](../SOURCES.md)。

- Definition 4.1：参数化 p-family $(p_{n,k})$ 的变量数为 $\operatorname{poly}(n)$，次数为 $\operatorname{poly}(n+k)$。
- Definition 4.7：$(p_{n,k})\in\mathrm{VFPT}$ 当且仅当精确电路大小至多 $f(k)p(n)$，其中 $p$ 为多项式有界函数，$f:\mathbb N\to\mathbb N$ 任意。脚注 5 明确 $f$ 不必可计算，因为模型非一致。
- Definition 4.15：对一个由多项式大小、常数深度、weft 至多 $1$ 的无界扇入电路计算的 p-family $g_n(X,b)$，在恰有 $k$ 个 $1$ 的 Boolean 向量 $b$ 上求和，再取 fpt-substitution 闭包，得到 $\mathrm{VW}[1]$。

其中 weft 是任意输入至输出路径经过的无界扇入门的最大数目。原文编号 4.13 是 fpt-substitution 的传递性引理，不是 VW 类定义。

对 $R_{N,h}$，取 $n=N,k=h$。变量数为 $N^2$，非零多项式次数为 $h\le N$，所以 $\mathcal R$ 符合参数化 p-family 的定义。原文以电路边数计大小；本包的二输入电路门数约定与其只差常数或已明确计入的输入成本，不影响以下 FPT 型上界的排除。

## 3. 无条件 membership：一个 weft-1 加权和

令
$$
E=[N]\times[N]
$$
为所有矩阵格子；令 $\mathcal C$ 为不同格子的无序冲突对，即同一行或同一列中的两个不同格子。其大小为
$$
|\mathcal C|=2N\binom N2=N^2(N-1).
$$
为每个格子 $e$ 设置 Boolean 选择变量 $b_e$，定义
$$
g_N(Y,b)=
\prod_{e\in E}(1-b_e+b_eY_e)
\prod_{\{e,f\}\in\mathcal C}(1-b_eb_f).
\tag{1}
$$
### 3.1 电路规模、深度、weft 和次数

每个括号内因子由常数多个二输入加法、乘法门计算，减法使用常数 $-1$。将全部因子接到同一个无界扇入乘法输出门。总因子数为
$$
N^2+N^2(N-1)=N^3.
$$
因此：

- 电路大小为 $O(N^3)$，按原文边数计数也成立；
- 深度为一个与 $N$ 无关的常数；
- 每条路径至多经过输出处这一个无界扇入门，故 weft 至多 $1$；
- 总次数至多 $2N^3$，变量数为 $2N^2$，故 $(g_N)$ 是普通 p-family。

### 3.2 加权和恒等式

固定 $b\in\{0,1\}^{N^2}$。第一个乘积为
$$
\prod_{e:b_e=1}Y_e.
$$
若选中格子中有冲突对，第二个乘积为零；若没有冲突对，第二个乘积为一。恰有 $h$ 个格子被选择且没有冲突，等价于选择了一个大小为 $h$ 的二分匹配。每个匹配对应唯一的 Boolean 选择向量。因此
$$
\boxed{
R_{N,h}(Y)=
\sum_{\substack{b\in\{0,1\}^{N^2}\\|b|=h}}g_N(Y,b).
}
\tag{2}
$$
当 $h>N$ 时，没有无冲突的选择，等式两侧均为零；当 $h>N^2$ 时，右侧本身为空和；$h=0$ 时两侧均为一。

式 (2) 已经具有 Definition 4.15 的形式。所需 fpt-substitution 可以取恒等代换，宿主参数仍为 $N$，参数仍为 $h$。故
$$
\boxed{\mathcal R\in\mathrm{VW}[1]_{\mathbb C}.}
\tag{3}
$$
该 membership 论证实际上在任意底域都成立；下面的外部下界及最终分离只在本包所论证的复数域上使用。

## 4. 统一下界排除任意参数因子

以下准确使用本包 `LOCAL_JET_THEOREM` 的统一版本。以外部定理 G 为前提，存在固定常数 $c>0,C_0,H_0,N_0$，使对
$$
N\ge N_0,\qquad H_0\le h\le N/2,\qquad x=\log_2N,
$$
有
$$
\boxed{
\log_2\underline L(R_{N,h})
\ge c x\sqrt{\min\{h,x/\sqrt{\log_2x}\}}-C_0x.
}
\tag{4}
$$
其中 $\underline L$ 为本包定义的形式边界电路复杂度。
必要时增大 $N_0$，可保证 $\log_2x>0$，不影响结论。

### 推论：不存在 FPT 型形式边界上界

不存在任意有限值函数 $f:\mathbb N\to\mathbb R_{>0}$ 与固定常数 $B$，使
$$
\underline L(R_{N,h})\le f(h)N^B
\tag{5}
$$
对全部 $N,h$ 成立。

**证明。** 假设 (5)。先选择一个固定整数 $h_*\ge H_0$，使
$$
c\sqrt{h_*}-C_0>B+1.
\tag{6}
$$
然后仅让 $N\to\infty$。因为 $x/\sqrt{\log_2x}\to\infty$，最终同时满足
$$
N\ge N_0,\qquad N\ge2h_*,\qquad
\frac{x}{\sqrt{\log_2x}}\ge h_*.
$$
将 $h=h_*$ 代入 (4)，得到
$$
\log_2\underline L(R_{N,h_*})
\ge(c\sqrt{h_*}-C_0)\log_2N
>(B+1)\log_2N.
$$
所以 $N^{B+1}<f(h_*)N^B$，即 $N<f(h_*)$，与任意大的 $N$ 矛盾。证毕。

这里必须先固定 $h_*$，再让 $N$ 增大。仅知道某条 $h=\operatorname{polylog}N$ 曲线上的超多项式下界，不能排除任意增长快的 $f(h)$；式 (4) 的固定参数切片和统一常数正是本条推导的依据。固定参数宿主指数无界这一判据也有明确先例，见 Ikenmeyer 2026 Claim 7.5。

## 5. 标准 VFPT 分离

假设 $\mathcal R\in\mathrm{VFPT}_{\mathbb C}$。由 Definition 4.7，存在任意函数 $f$ 及多项式有界函数 $p$，使
$$
L(R_{N,h})\le f(h)p(N).
$$
对 $N\ge2$，可以将一个固定常数吸收入 $f$，把右侧写成 $\widetilde f(h)N^B$。由于
$$
\underline L(R_{N,h})\le L(R_{N,h}),
$$
它与第 4 节的推论冲突。因此
$$
\boxed{\mathcal R\notin\mathrm{VFPT}_{\mathbb C}.}
\tag{7}
$$
原文 Lemma 6.1、Lemma 6.2 给出
$$
\mathrm{VFPT}=\mathrm{VW}[0]\subseteq\mathrm{VW}[1].
$$
结合 (3)、(7)，得到 (P)。

标准 VFPT 使用精确电路。第 4 节另外排除了逐参数形式边界大小的同型上界，这更强，但本文不把它未经定义地命名为一个文献已有的“$\overline{\mathrm{VFPT}}$”类。

## 6. 结论的限度

下文路线得到的是一般复数算术电路的参数化分离，依赖已标明的外部 G；第 0 节另给基于外部 H 的直接路线。本文不证明 Boolean #FPT 与 #W[1] 的分离，不重新证明已有的 matching 完备性，也不自动给出有误差容忍的量子计算优势。精确/形式边界计算与数值近似、采样和可制备物理输入之间仍需独立接口。

## 一手参考

1. Markus Bläser and Christian Engels, *Parameterized Valiant's Classes*, IPEC 2019, LIPIcs 148, 3:1–3:14. [论文与元数据](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.IPEC.2019.3)；[会议版 PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol148-ipec2019/LIPIcs.IPEC.2019.3/LIPIcs.IPEC.2019.3.pdf)。本文第 2–5 节采用该版编号：Definition 4.1，p3:4；Definition 4.7 及脚注 5，p3:7；Definition 4.15，p3:8；Lemmas 6.1–6.2，p3:10。
2. 同作者，[arXiv:1907.12287v2 全文](https://arxiv.org/pdf/1907.12287v2)，版本提交 2019-11-22，PDF 标注 2019-11-25。Definition 4.7 及脚注 4，p7；Theorem 6.4，pp14–15；clique 完备性 Theorem 7.22，pp29–31；matching Lemmas 8.6–8.7，pp33–34。不能把全文的脚注、页码与会议版混用。
3. Radu Curticapean, *A full complexity dichotomy for immanant families*, [arXiv:2102.04340v1](https://arxiv.org/pdf/2102.04340v1)，2021-02-08。§2.3、Theorem 4(2)，p9，给出二分 matching 多项式的 VW[1] 完备性；本包仅需其 $g(n)=n$ 的特例。
4. Christian Ikenmeyer, *Kronecker products and iterated matrix multiplication*, [arXiv:2606.08363v1](https://arxiv.org/pdf/2606.08363v1)，2026-06-06。Claim 7.5，pp30–31，是固定参数 circuit exponent 判据的先例；Proposition 7.11，p32，另讨论 ABP-width exponent。
5. 外部 H，*Paths, trees and grids separate Valiant’s hierarchy*，2026-11-24 edition，Theorem 4.1，pp8–9。固定提交、PDF、外部状态及 DPS26 等相关分类定理见 [SOURCES](../SOURCES.md)。

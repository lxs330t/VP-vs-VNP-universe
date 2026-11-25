# 用新的电路层级见证检验旧驻值表示：不可消去的非线性辅助方向

日期：2026-11-25。本笔记的第 3、4 节分别以 OpenAI H、C 原稿的相应下界为外部前提。旧 R07/R08 表示及重构证明属于本项目历史材料；本轮重新核对了这里实际使用的步骤。没有声称进行了 Lean 形式化或全局文献原创性认证。

## 1. 两种不同资源必须分开

令 $p(X)$ 为 $N$ 个变量的多项式。正则三次驻值表示是一个总次数不超过三的多项式 $A(X,Z)$，辅助变量 $Z\in\mathbb C^M$，满足

$$
A_Z(0,z_0)=0,\qquad \det A_{ZZ}(0,z_0)\ne0.
$$

形式隐函数 $Z(X)$ 唯一存在，并要求**完整驻值**

$$
A(X,Z(X))=p(X).
$$

只匹配有限 jet 而完整驻值不是多项式，不在 R08 重构定理的假设内。

在平移与辅助变量的可逆线性归一化后，作用量可写为

$$
A(X,Z)=a(X)+Q(X)^{\mathsf T}Z
+\frac12 Z^{\mathsf T}(I+L(X))Z+C(Z),
$$

其中 $\deg a\le3$、$\deg Q\le2$、$L$ 关于外部变量线性、$C$ 是纯辅助三次齐次式。定义

$$
r=\operatorname{rank}\bigl(v\mapsto D_vC\bigr).
$$

这是 $C$ 的本质变量数；可写 $C(Z)=\tau(RZ)$，$R$ 的秩为 $r$。$M$ 是**全部辅助变量数**，$r$ 是**非线性辅助方向数**。两者不能混用。辅助 GL 坐标变化不改变 $r$；加入无关二次辅助变量可增加 $M$，不会增加这个 $r$。任意非线性坐标变化不视作免费操作。

R07 还定义 $\nu_{\rm crit}(p)$：全部正则三次完整驻值表示中的最小 $M$。它不等于给定表示的 $r$。

## 2. 历史重构定理：少量非线性方向意味着小 ABP

R08 的主定理为：若完整驻值为多项式，则令

$$
b_r=\binom{2r+3}{r},
$$

有

$$
\deg p\le(M+3)b_r,
\qquad \operatorname{ABP}(p)\le C_0(N+M+1)^{14}b_r^{12}. \tag{1}
$$

这里 ABP 的边标记为 affine-linear forms，大小采用历史原文约定；不同标准 gate/edge 约定只有多项式差异，不影响下面的渐近推论。出处：历史 `VP_VNP_R08_Proof_and_Reproduction` 中 `source/VP_VNP_R08.tex` 的主定理与 §§4–5。

### 2.1 证明实际用了什么

先消去二次部分，令 $K=I+L(X)$、$w=RZ$，把驻点方程压缩为 $r$ 个二次方程。通过 $\Delta=\det K$ 与 adjugate 清除变量分母，附加一个关于读出 $\theta$ 的三次方程。使用大小 $b_r$ 的 Macaulay determinant，并给方程加入扰动 $\varepsilon$，使相应矩阵成为非零的 $M_0+\varepsilon I$。

形式分支代入该行列式后为零。取最低非零 $\varepsilon$ 系数，得到非零关系 $F(X,p(X))=0$，同时由 determinant ABP 和系数计数器控制 $F$ 的 ABP。若 $p$ 是重根，先对 $\theta$ 微分至所需次数，再在泛点平移、归一化，使最终关系 $P(X,y)$ 满足 $P(0,0)=0$、$P_y(0,0)=1$。

关键是随后**没有直接调用未证明的任意 ABP 因子闭包**。原证明使用有界次数的 Lagrange 恢复，若要恢复 degree 至多 $d$ 的多项式根，

$$
H_{\le d}\phi(X)
=H_{\le d}\sum_{m=1}^{2d-1}\frac1m[y^{m-1}]
\bigl(y-P(X,y)\bigr)^m. \tag{2}
$$

常数项归一化使 $X=0$ 时的 $y-P$ 没有 $y^0,y^1$ 项；(2) 中 $m$ 足够大时最低 $X$ 次数至少 $\lceil(m+1)/2\rceil$，故超过 $d$ 的项不影响输出。ABP 的串联与 degree counters 控制这些有限操作，得到 (1)。本轮已核对扰动最低系数、重根处理、平移和有限 Lagrange 阶数。

### 2.2 原方法已有的层级解释

对变量数与 degree 均多项式有界的 family，在总辅助预算 $M=\operatorname{poly}(n)$ 下：

- 纯辅助三次项为零的完整驻值表示刻画 VBP；
- $r=O(\log n)$ 的完整驻值表示仍在 VBP，因为 $b_r=2^{O(r)}$；
- 一般正则三次完整表示允许表达 VP；每个小电路可用 gate/Lagrange 编码得到多项式个辅助变量。

因此旧方法已经给出“可表达什么”的字典。当时缺少的，是一个能强迫 $r$ 变大的显式可计算目标。

## 3. 外部 $\mathrm{VP}\setminus\mathrm{VBP}$ 见证给出新的非线性资源下界

取 H 原稿的完全二叉树 state sum

$$
B_{q,h}=Z_{T_h,q},\qquad |V(T_h)|=2^h-1.
$$

每个顶点有一张以 incident edge labels 为 indices 的变量表。自底向上对树收缩并共享子树结果，给出 $O(dq^3)$ 大小的一般电路。H Theorem 5.1 给出：在 $d\le(\log q)^{1/3}$ 的窗内，degree-component border ABP 至少为 $q^{\Omega(\sqrt h)}$。

定义明确的 VP family

$$
F_n=B_{n,\lfloor\log_2(2n)\rfloor}.
$$

其变量数 $N=O(n^4)$、次数 $O(n)$、普通电路大小 $O(n^4)$。投影到高约 $(\log\log n)/3$ 的小子树，H 原稿继而得到

$$
\underline{\operatorname{ABP}}(F_n)
\ge n^{c\sqrt{\log\log n}} \tag{3}
$$

对某个固定 $c>0$ 和全部充分大 $n$ 成立。出处：[H §5, pp10–11](../SOURCES.md)；这里保留其外部预印本地位。

**推论。** 对每个固定 $C>0$，任何满足 $M\le n^C$、完整驻值为 $F_n$ 的正则三次表示，都必须有

$$
\boxed{r\ge\Omega(\log n\sqrt{\log\log n}).} \tag{4}
$$

证明只需比较 (1) 与 (3)。精确 ABP 上界也是 border ABP 的上界，而

$$
\binom{2r+3}{r}\le2^{2r+3}.
$$

于是

$$
c\log_2n\sqrt{\log\log n}
\le14\log_2(N+M+1)+24r+O(1).
$$

第一项只有 $O_C(\log n)$，吸收后得到 (4)。这里无需另证 R08 的 border 版本，因为使用的是精确上界与外部 border 下界的比较。

### 3.1 数学和概念意义

$F_n$ 仍有小的一般电路，也有多项式规模的完整三次表示；(4) 说明在这种预算内，无法把非线性集中到 $O(\log n)$ 个辅助方向。非线性方向是一项真实的表示资源，而非仅由所选坐标产生的表面复杂性。

这个结果把十月的表示定理变成了一个可检验的资源分离。它不等于“VP 多项式都难算”，也没有识别任意物理系统的非高斯性或量子优势。要作物理解释，仍要把具体可实现的操作与 $M,r$ 的成本模型对应起来。

## 4. 旧 permanent 辅助变量目标可以怎样接上外部下界

R07 的有限 Newton 重构给出，degree 不超过 $d$、外部变量数为 $N$ 的完整多项式驻值满足

$$
L(p)\le C(N+M+1)^3(d+1)^2. \tag{5}
$$

C 原稿 Theorem 1.1 声称复数域永久式的 degree-component border circuit 下界

$$
\underline L(\operatorname{PER}_n)
\ge\exp\left(c\frac{(\log n)^2}{(\log\log n)^2}\right). \tag{6}
$$

因此以 (6) 为外部前提，代入 $N=n^2,d=n$ 并反解 (5)，立即得到

$$
\boxed{\nu_{\rm crit}(\operatorname{PER}_n)
\ge\exp\Omega\left(\frac{(\log n)^2}{(\log\log n)^2}\right).} \tag{7}
$$

这是原模型的直接下界翻译；不能将它记作本项目独立证明 VP 与 VNP 分离。相同逻辑可把外部 circuit lower bound 传到旧的 coherent-state 复杂度，只要保留已证明的多项式模拟成本和正确变量约定。

## 5. 旧共同核见证的“存在”与“构造”现在可以分开

R07 的规范化三次 finite-jet 参数映射 $\Gamma_{N,M,d}$ 是全局多项式映射，且其每个输出都满足 (5) 的统一普通电路上界。在 $N=n^2,d=n,M=n^C$ 下，这个上界是 $n^{O_C(1)}$。

若接受 (6)，则对全部充分大 $n$，$\operatorname{PER}_n$ 不在 $\overline{\operatorname{im}\Gamma_{n^2,n^C,n}}$ 内。否则多项式大小电路输出的系数闭包会包含永久式，与 border 下界冲突。

由 Zariski 闭集的定义，遂存在系数多项式 $\mathcal F$ 满足

$$
\Gamma^*\mathcal F=0,
\qquad \mathcal F(\operatorname{PER}_n)\ne0. \tag{8}
$$

这是十月 R07/OPEN-17 所需的同一类**全参数共同核见证的存在性**，现在可经外部结论推出。但该论证没有给出 $\deg\mathcal F$、电路大小、表示论分块、Hermitian projector 或显式公式。研究重点可以因此转移到：构造一个可计算、可解释、具有可控次数的 (8) 见证，或证明所选低次数证书体系确实无法做到。

这里的价值是将旧目标定位得更细：存在性可用外部定理解决，显式证书仍是本方法独有的技术任务。它不把任意低预算前向来源、不同 graph parties 或旧 $\beta$ 参数窗自动纳入该 $\Gamma$ 结论。

## 6. 可继续推进的精确问题

1. 对 $F_n$ 的所有 $M\le n^C$ 表示，最小 $r$ 究竟多大？现有下界为 (4)，一般 gate 编码只给多项式上界，远未匹配。
2. 是否能将外部共同价格证书拉回 $\Gamma$，得到有显式次数与计算成本的 $\mathcal F$？必须处理辅助参数共享、允许稳定化及所有表示，而不能只检验一个方便的子族。
3. 对只在 $J_N$ 匹配某阶 jet 的任意多项式完成，若其驻点分支在 $J_N$ 奇异，如何仍传输辅助变量下界？本轮另有 [singular-center transfer](SINGULAR_CENTER_TRANSFER.md) 处理这个基点问题；不能未经证明直接假定可把正则模型平移到任何基点。

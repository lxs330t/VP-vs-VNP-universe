# 从原点正则的立方实现到任意中心的有限 jet：边界成本转移

日期：2026-11-25。独立审计结论：下述转移成立。它不要求目标展开中心本身存在正则驻点，也不要求对完整输出次数给出任何先验上界。

这里的 $M$ 始终是**全部辅助变量数**。它不是 R08 中纯辅助三次张量的本质变量数 $r(A)$。本文使用标准非一致算术成本，允许任意复常数；边界电路可在一个共同 Laurent 参数上使用任意 Laurent 常数。系数高度、极点阶和寻找分支的算法时间不计为算术门数。

## 1. 定理与准确量词

设 $A(X,Y)\in\mathbb C[X_1,\ldots,X_n,Y_1,\ldots,Y_M]$ 的总次数不超过三，并有 $y_0\in\mathbb C^M$ 满足

$$
A_Y(0,y_0)=0,\qquad \det A_{YY}(0,y_0)\ne0.
\tag{1}
$$

令 $y(X)$ 为该正规种子选定的唯一形式驻点分支。假设它的**完整临界值**恰为一个多项式：

$$
A(X,y(X))=P(X)\in\mathbb C[X].
\tag{2}
$$

对任意固定中心 $a\in\mathbb C^n$ 和任意整数 $h\ge0$，定义全方向齐次 jet

$$
J_{a,h}P(U)=[z^h]P(a+zU).
\tag{3}
$$

则存在绝对常数 $C$，使

$$
\boxed{
\underline L\bigl(J_{a,h}P\bigr)
\le C(n+M+1)^4(h+1)^2.
}
\tag{4}
$$

还可用同一预算共同输出 $J_{a,0}P,\ldots,J_{a,h}P$，把成本理解为多输出电路。为与既有 cubic-to-circuit 界保持同一保守指数，这里取四次幂；下文的直接稠密系数核算实际上可用三次幂的同阶预算。

结论 (4) 也给 degree-component border size 的同一上界，因为构造产生的每个第 $h$ 阶输出本身就是 $U$ 的 $h$ 次齐次多项式，而非仅控制一个更高次数输出的某个未经计价分量。

**不作的推断。** 一般不能把 (4) 的边界电路直接改为中心 $a$ 上的精确小电路：原实现可能在该中心奇异或辅助坐标发散。这个区别正是下面使用 Laurent 分支的原因。

## 2. 完整值为什么在选定代数分支上保持为同一个 $P$

考虑驻点代数集

$$
W=\{(X,Y):A_Y(X,Y)=0\}\subseteq\mathbb A^{n+M}_{\mathbb C}.
$$

点 $(0,y_0)$ 的 $Y$-Jacobian 是可逆矩阵 $A_{YY}(0,y_0)$。因此该点是 $W$ 的光滑点，局部维数恰为 $n$，且它只属于一个不可约分支。记这个不可约分支的约化结构为 $Z$。其投影

$$
\pi:Z\longrightarrow\mathbb A^n,\qquad(X,Y)\longmapsto X
$$

在原点附近由隐函数定理给出局部解析同构。特别地，$\pi$ dominant，$\dim Z=n$，所以其函数域扩张是有限的。这里也可使用一般的 generically finite 判据。[G1]

由于方程是复多项式，形式隐函数分支就是局部收敛解析隐函数的 Taylor 展开。式 (2) 因而说明正则函数 $A(X,Y)-P(X)$ 在 $Z$ 的一个非空解析开片上为零。该开片在不可约代数簇 $Z$ 中 Zariski 稠密，所以

$$
\boxed{A|_Z=P\circ\pi\quad\text{作为 }Z\text{ 上的代数恒等式成立}.}
\tag{5}
$$

这一步排除了“沿新的路径选到了另一临界值”的漏洞。我们以后始终在同一个 $Z$ 上选点。即使 $Z\to\mathbb A^n$ 有多个局部 sheet，或者沿路径发生 monodromy，式 (5) 仍使这些 sheet 的临界值全部为同一个多项式 $P$。不能把另一不可约驻点分支任意混入这个论证。

等价的纯形式论证是：代入 $Y=y(X)$ 得到从多项式环到 $\mathbb C[[X]]$ 的同态；其核是选定分支的素理想，而 $A-P$ 属于该核。原点处的正则性保证它对应上述唯一的 $n$ 维分支。

## 3. 经任意中心选取一条可提升的泛直线

在 $Z$ 中令

$$
Z^\circ=Z\cap\{\det A_{YY}\ne0\}.
$$

这是非空开集，包含 $(0,y_0)$。在此处，方程的 $Y$-Jacobian 可逆，故 $\pi|_{Z^\circ}$ 是有限型 étale 映射。其像

$$
U_0=\pi(Z^\circ)
$$

是 $\mathbb A^n$ 的非空 Zariski 开集。所用事实是 Jacobian 判据、étale 映射的开放性，以及 étale 映射到一个域的纤维由有限可分扩张组成。[G2]

取非零多项式 $D(X)$，使主开集 $D(D)\subseteq U_0$。对指定中心 $a$，选择 $v\in\mathbb C^n$，使

$$
D(a+\varepsilon v)\not\equiv0.
\tag{6}
$$

这种选择总存在。把 $D(a+X)$ 的最低非零齐次部分记为 $D_m(X)$，选 $D_m(v)\ne0$ 即可。于是直线

$$
X(\varepsilon)=a+\varepsilon v
$$

的泛点落在 $U_0$，即使其中心 $a$ 不在 $U_0$。

令 $K=\mathbb C((\varepsilon))$。这条直线泛点处的 $Z^\circ$ 纤维非空且有限型 étale，因此有一个点定义在某个有限扩张 $K'/K$ 上。于是可以选择

$$
b(\varepsilon)\in(K')^M
$$

满足

$$
(a+\varepsilon v,b(\varepsilon))\in Z^\circ,
\qquad
\det A_{YY}(a+\varepsilon v,b(\varepsilon))\ne0.
\tag{7}
$$

这里有限性是有限型零维纤维的性质，不依赖对输出 $P$ 次数的估计。也可以先将 dominant generically finite 映射缩到目标的非空开集上得到有限映射，再选有限纤维的一支。[G1–G2]

## 4. Puiseux 换参使全部系数成为 $\mathbb C$-Laurent 常数

Newton–Puiseux 定理给出

$$
\overline{\mathbb C((\varepsilon))}
=\bigcup_{e\ge1}\mathbb C((\varepsilon^{1/e})).
$$

因为只有有限多个辅助坐标及有限扩张，存在一个共同正整数 $e$，将 $K'$ 嵌入 $\mathbb C((t))$，使 $\varepsilon=t^e$。[G3]

令

$$
a(t)=a+t^e v,\qquad b(t)\in\mathbb C((t))^M,
\qquad H(t)=A_{YY}(a(t),b(t)).
$$

则

$$
A_Y(a(t),b(t))=0,
\qquad H(t)^{-1}\in\operatorname{Mat}_M(\mathbb C((t))).
\tag{8}
$$

$b(t)$ 和 $H(t)^{-1}$ 可以有任意有限极点。无需假设它们在 $t=0$ 有界，也不需要给极点阶一个关于 $n,M,h$ 的上界。

同时，由 (5)，

$$
A(a(t),b(t))=P(a(t)).
$$

更关键的是，这个恒等式将在该点的整个正规局部隐函数分支上成立，而不只是对它的常数项成立。

## 5. 只求 $h$ 阶，不调用完整次数 $\deg P$

在系数域 $F=\mathbb C((t))$ 上，把方向变量记为 $U=(U_1,\ldots,U_n)$，另用 $z$ 记录 Taylor 次数。写

$$
Y=b(t)+u(z,U),\qquad u(0,U)=0.
$$

因为 $A_Y$ 的总次数至多二，平移后驻点方程恰好具有形式

$$
H(t)u+zE(t)U+Q_2(zU,u)=0,
\tag{9}
$$

其中 $E(t)$ 是 $M\times n$ 的 Laurent 常数矩阵，$Q_2$ 是 $(zU,u)$ 的齐次二次向量式。若原方程次数低于二，相关系数为零即可。

写 $u=\sum_{j\ge1}u_j(U)z^j$，则

$$
u_1=-H^{-1}EU,
\qquad
u_j=-H^{-1}[z^j]Q_2\left(zU,\sum_{\ell<j}u_\ell z^\ell\right)
\quad(j\ge2).
\tag{10}
$$

右端只含已计算的系数，因为二次项没有常数因子。归纳可见 $u_j$ 是 $U$ 的 $j$ 次齐次多项式。

计算 $u_1,\ldots,u_h$ 后，代入原三次势函数，并在 $F[U][z]/(z^{h+1})$ 中计算

$$
F_j(t,U)=[z^j]A\left(a(t)+zU,
b(t)+\sum_{\ell=1}^h u_\ell(U)z^\ell\right),
\quad0\le j\le h.
\tag{11}
$$

由于 Hessian 在所取 Laurent 点可逆，整个驻点簇 W 在该点光滑且只有 Z 这一个局部分支。因此全部 U 方向的唯一隐函数解仍位于 Z，而不只是其常数项位于 Z。由局部隐函数唯一性，这正是该 $Z$ 分支的临界值；再用 (5) 得

$$
\boxed{F_j(t,U)=[z^j]P(a+t^ev+zU).}
\tag{12}
$$

等式 (12) 不要求我们计算完整 $P$，也不要求知道其次数。它只用完整值恒等式确保所计算的正规分支输出确实是 $P$。

### 门数

式 (9) 共有 $O(M(n+M+1)^2)$ 个稠密二次系数。所有系数卷积的总预算为

$$
O\bigl(M(n+M+1)^2(h+1)^2\bigr).
$$

每阶乘 $H^{-1}$ 另需 $O(M^2)$ 门；它的矩阵条目是允许的 Laurent 常数，不需要在 $U$ 上求逆。原三次势函数有 $O((n+M+1)^3)$ 个单项式，每个在截断环中用固定次数的卷积计算，另需

$$
O\bigl((n+M+1)^3(h+1)^2\bigr)
$$

门。因此可取

$$
C(n+M+1)^3(h+1)^2
$$

的稠密算术上界，更保守地得到定理中的四次幂。没有乘上 $\deg P$，也没有展开所有 $U$ 单项式：每个 $u_j(U)$ 是同一共享电路中的一个多项式向量输出。

## 6. 为什么任意极点阶不会破坏 border 结论

尽管递推的内部 Laurent 系数可能带极点，式 (12) 表明最终输出实际上位于

$$
F_j(t,U)\in\mathbb C[t,U]
\subseteq\mathbb C[[t]][U],
$$

并且

$$
F_j(0,U)=J_{a,j}P(U).
\tag{13}
$$

于是得到一个固定规模、固定架构的 Laurent 电路，其输出在参数趋零时正则并收敛到所需 jet。

这可以直接推出 Zariski 边界包含：若某多项式关系在该架构的所有复常数输出上恒零，它在常数参数的系数映射中就是恒等式；换成 Laurent 常数后仍成立，再在最终正则输出中令 $t=0$，该关系也在 $J_{a,j}P$ 上为零。所以目标属于该架构输出集合的 Zariski 闭包。

如果所用 border 定义只接受有理函数或 Laurent 多项式常数，也没有问题。电路只有有限多个常数和有限多个加乘门；将每个 Laurent 常数截断到足够高的正次幂，能让最终输出的误差具有正的 $t$-赋值。所需截断精度可能很大，但在该非一致边界模型里，一个给定 Laurent 多项式仍是域常数，门架构不变。我们没有把这些参数函数当作必须逐项计算的额外输入多项式。

因此：

- 极点阶影响逼近精度、系数长度或统一求解成本；
- 它不影响这里的非一致 border 算术门数；
- 若改成有高度约束、精度收费或统一算法模型，本定理不能原样迁移。

以上证明完成 (4)。

## 7. 对局部 permanent 完成的全部辅助变量下界

以下用 $N$ 表示矩阵边长，因此外部变量数为 $n=N^2$。令 $J_N$ 为全一矩阵，$1\le h\le N$。设一个多项式 $P$ 满足

$$
[z^h]P(J_N+zY)
=(N-h)!R_{N,h}(Y).
\tag{14}
$$

不要求 $P$ 双组多线性，不要求它在全部秩一基点匹配，也不要求 $\deg P\le N$。只要求它由某个在原点正则的三次势函数完整表示，辅助数为 $M$。由定理和非零常数缩放，

$$
\boxed{
\underline L(R_{N,h})
\le C'(N^2+M+1)^4(h+1)^2.
}
\tag{15}
$$

从而，若 $S_{N,h}$ 是该 rook 多项式的一个已证 border 下界，则

$$
\boxed{
M\ge
\left(\frac{S_{N,h}}{C'(h+1)^2}\right)^{1/4}
-N^2-1.
}
\tag{16}
$$

该不等式对每一个完整多项式完成及其每一个原点正则实现成立，故也对其中全部辅助变量数的最小值成立。它跨过了“实现只在原点正则，匹配条件在 $J_N$”的中心差异。

若 $h$ 为多对数且 $\log S_{N,h}=b_N$、$b_N/\log N\to\infty$，则 (16) 简化为

$$
\log(M+1)\ge \tfrac14 b_N-O(\log N+\log(h+1)),
$$

进而 $M\ge\exp(\Omega(b_N))$。具体 $b_N$ 必须取自主报告已经审计的最新外部输入及归约；本定理本身不证明 rook 的困难性。

### 与 Eta 旧结论的关系

Eta 原文直接处理齐次双多次数完成，利用齐次性把目标中心缩到原正则邻域，并得到 $\nu(R_{N,h})\le(h+1)\eta(N,k)$ 的精确辅助数传输。本文件处理**任意多项式完成**：齐次缩放不再可用，但允许借助 Laurent 分支和 border 下界。两个结论的量词、目标复杂度和成本不同，不应把其中一个写成另一个的免费特例。

## 8. R08 非线性方向与 OA tree 的独立参数核查

这一小节只核对主报告提供的另一条推论，**不把 $r$ 与本文件的 $M$ 混用**。

R08 主定理（`VP_VNP_R08_Proof_and_Reproduction/VP_VNP_R08/source/VP_VNP_R08.tex`，§5，`thm:main`、`eq:main-size`）对完整多项式临界值给

$$
\operatorname{abp}(p)
\le C_0(N_{
m var}+M+1)^{14}
\binom{2r+3}{r}^{12},
\tag{17}
$$

其中 $r=r(A)$ 是纯辅助三次项的本质变量数。

OA 2026-11-24 的 *Paths, trees and grids separate Valiant's hierarchy*，`tree.tex` 的最后一段，对高树
$B_{n,\lfloor\log_2(2n)\rfloor}$ 给出

$$
\underline{\operatorname{abp}}^{[d]}(B_n)
\ge n^{c\sqrt{\log\log n}}.
\tag{18}
$$

它同时有普通电路 $O(dn^3)=O(n^4)$ 和至多 $O(n^4)$ 个变量，故属于 VP。用精确 ABP 上界比较 degree-component border ABP 下界是有效方向：精确算法特别给出该边界模型中的算法，不需要另行把 R08 的证明升级为 border 版本。

若 $M\le n^C$，$N_{\rm var}\le C_1n^4$，并用

$$
\binom{2r+3}{r}\le2^{2r+3},
$$

则以底二取对数得到

$$
24r\ge
c(\log_2 n)\sqrt{\log\log n}
-14\max\{4,C\}\log_2n-O_C(1).
$$

因此对任意固定 $C$，充分大的 $n$ 上

$$
\boxed{r(A)=\Omega\bigl(\log n\sqrt{\log\log n}\bigr).}
\tag{19}
$$

这个推论确实排除了 $r=O(\log n)$ 的多项式总辅助预算实现，但并不排除 $r,M$ 都是多项式，更不是对该 VP 树族的一般电路下界。它为 R08 中“ABP 下界会迫使非线性方向增长”的旧接口提供了外部数值输入。

## 9. 审计结论与来源

五个要求均已处理：

| 风险点 | 处理方式 |
|---|---|
| 到新中心取错输出分支 | 先固定含原种子的不可约分支，证明 $A\vert_Z=P$ 的全局恒等式 |
| 原点正则不意味着新中心正则 | 仅在趋近新中心的泛直线上求正规驻点，允许中心处发散 |
| 扩张可能无限或出现非复系数 | étale 泛纤维取有限扩张；Newton–Puiseux 后全体坐标属于共同 $\mathbb C((t))$ |
| 无 $\deg P$ 上界 | 二次驻点方程只递推 $h$ 阶，输出按三次式截断求值 |
| Hessian 逆的极点阶未受控 | 非一致 border 模型允许 Laurent 常数；最终输出正则，极点阶不增加门数 |

本文只使用以下经典代数几何输入，其余为上述明确构造与成本推导：

- **[G1]** The Stacks Project, Tag 02NV，尤其 Lemma 29.52.7：dominant finite-type integral morphism 的函数域有限性与在非空开集上的有限性。<https://stacks.math.columbia.edu/tag/02NV>
- **[G2]** The Stacks Project, Tag 03PA, Proposition 59.26.2：Jacobian 形式的 étale 判据、base change、域上的有限可分纤维，以及 étale 映射的开放性。<https://stacks.math.columbia.edu/tag/03PA>
- **[G3]** Newton–Puiseux 定理。可核查的形式化来源：Manuel Eberl, *Formal Puiseux Series*, Archive of Formal Proofs, 2021-02-17；该项目证明特征零代数闭系数域上的 Puiseux 域代数闭。<https://isa-afp.org/entries/Formal_Puiseux_Series.html>

不作本引理文献首创性声明。它是为本项目的奇异中心和无全局次数承诺问题组合使用标准分支几何、Puiseux 展开和有限阶隐函数递推。

## 10. 一个说明奇异中心必要性的例子

取 $A(x,u,v)=x^3+(x-1)uv+u$。原点种子 $(u,v)=(0,1)$ 正则，选定分支为 $u=0,v=1/(1-x)$，完整值为 $P(x)=x^3$。但在中心 $x=1$，驻点方程之一为 $1=0$，根本没有有限驻点。沿 $x=1+t+zU$，分支 $v=-1/(t+zU)$ 的有限 jet 含 Laurent 极点，完整临界值的 jet 却为 $(1+t+zU)^3$ 的系数，最终可令 $t=0$。`verification/verify_singular_center.py` 精确检查这一例子至 h=6。它说明不能用直接平移并假定新中心正则来替代上述证明。

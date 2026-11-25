# VFPT 与 VW[1] 分离：方法必要性与贡献边界的独立审计

日期：2026-11-25。本文只审计逻辑依赖、量词、模型与文献定位；不修改上一轮 output。本文把 OpenAI 2026-11-24 的 G/H/C 原稿中明确列出的定理当作外部输入，并未重新认证其基础几何定理或 Lean 覆盖范围。

## 1. 结论先行

**以 H 的 Theorem 4.1 为外部前提，VFPT⊊VW[1] 已有一个绕开本项目 rook、clone、局部 jet 和立方驻值表示的短证明。** 对固定大小的方格 state sum，构造局部表项的兼容图，它是标准 vertex-weighted clique polynomial 的 0/1 projection。H 给出的主规模指数随固定方格参数增长，直接排除 Clique 的任何 f(k)M^B 上界。Clique 的 weft-1 会员早已在 Bläser–Engels 2019 原文中写出；不需要调用其完备性证明。

更进一步，**H 的现成 grid 下界，加上本项目 11 月 4 日已经存在的 clone 接口和 isolated-edge padding，已能推出一个较弱的统一 rook 下界**：令 x=log₂N，则

$$
\log_2\bigl(\underline L(R_{N,h})+1\bigr)
\ge c x\min\{h,x^{1/3}\}^{1/4}-Cx
\tag{B}
$$

对所有足够大的 N 和 H₀≤h≤N/2 成立。它足以给出“阶数最终有界，当且仅当该单参数 family 有多项式大小电路”的定性分类，包括稀疏而无界的振荡阶数序列。这里额外使用了旧 clone 的定量预算与 padding；不能把这个结论说成仅由抽象类分离自动得到。

所以，本轮 `LOCAL_JET_THEOREM` 更有辨识度的内容是明确的**量化增强**：将式 (B) 的 h^{1/4} 增长改进到 h^{1/2}，并将增长窗口从 (log N)^{1/3} 扩大到 log N/√log log N。任意次数的局部完成、奇异中心转移和秩资源预算则是另一些需要单独证明的接口，仍有独立使用价值。它们的文献首创性不能由本次检索证明。

## 2. 实际核查的外部输入

### 2.1 H 的固定参数定理已经足够

H = OpenAI, *Paths, trees and grids separate Valiant’s hierarchy*, 2026-11-24。

原始文件定位：

- `research/oa_comparison/new_openai/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/intro.tex`，Equation `eq:graph`；
- 同目录 `grid.tex`，Theorem `thm:grid`（正文 Theorem 4.1）及其证明末；
- 同目录 `models.tex`，degree-component border size 定义与 Lemma `lem:projection`。

对图 G=(V,E)，H 的多项式为

$$
Z_{G,q}(X)=\sum_{a\in[q]^E}\prod_{v\in V}X_{v,a|_{E(v)}}.
\tag{1}
$$

这是 edge-label / vertex-table 约定。各 tensor party 是图顶点，不是旧 Rook Log 中每条边一个 party 的 vertex-label 多项式。后文兼容图构造直接作用于 (1)，没有混用两种分组。

令 G=G_r 为 r×r 方格，d=r²。H Theorem 4.1 断言：当 r≥2、r²≤(log₂q)^{1/3} 时，over every field，Z_{G_r,q} 的 degree-component border circuit size 至少为 q^{Ω(√r)}。证明末实际给出更便于检查量词的式子：若 s 为该 border size，则

$$
C(s+1)(r^2+1)^2\ge q^{\alpha(r)},
\qquad
\alpha(r)=\tfrac12\sqrt{\lceil r/3\rceil}.
\tag{2}
$$

C 为绝对常数；这避免了把 Ω 常数误读成任意依赖 r 的常数。对每个固定 r，q→∞ 自动满足 r²≤(log q)^{1/3}，而 α(r)→∞。

H 允许 free affine inputs、任意中间次数，并在代数闭包上取相应的 Zariski closure。这个模型的精确电路集合至少包含通常的 bounded-fan-in 算术电路，所以它的下界适用于下面的精确 VFPT 论证。

### 2.2 BE 的定义与现成会员

BE = Markus Bläser and Christian Engels, *Parameterized Valiant’s Classes*, IPEC 2019，DOI [10.4230/LIPIcs.IPEC.2019.3](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.IPEC.2019.3)。核对了会议版与完整版本 [arXiv:1907.12287v2](https://arxiv.org/abs/1907.12287v2)。

会议版的可定位条目是：Definition 4.1（变量数 poly(n)，不依赖 k；次数 poly(n+k)），Example 4.4（vertex/edge-weighted Clique，p.3:6），Definition 4.7（VFPT，p.3:7；footnote 5 允许不可计算的参数函数），Definition 4.15 及紧接的 Clique 会员公式（p.3:8），Lemmas 6.1–6.2（VFPT=VW[0]⊆VW[1]）。

标准 Clique 是

$$
C_{M,k}(X,E)=
\sum_{\substack{S\subseteq[M]\\|S|=k}}
\prod_{i\in S}X_i\prod_{\{i,j\}\subseteq S}E_{ij}.
\tag{3}
$$

其变量数 O(M²) 与 k 无关；次数为 k+binom(k,2)，在 k>M 时为零。BE 的会员证明就是按 |b|=k 求和的

$$
\prod_{i=1}^M(1-b_i+b_iX_i)
\prod_{i<j}(1-b_ib_j+b_ib_jE_{ij}).
\tag{4}
$$

每个因子用常数深度、bounded-fan-in 电路计算，外层一个大乘积，故内部电路深度恒定、weft≤1、规模 O(M²)。这个公式在每个域上成立。

## 3. 最短证明：只使用 H、标准 Clique 与投影

### 3.1 兼容图投影

固定 r≥2 与 q。构造图 K，其顶点是

$$
(v,\alpha),\qquad
v\in V(G_r),\quad \alpha\in[q]^{E(v)}.
\tag{5}
$$

将 v 看作颜色。方格最大度数为 4，所以顶点总数

$$
M=\sum_{v\in V(G_r)}q^{\deg(v)}\le r^2q^4.
\tag{6}
$$

同色两顶点不连接。不同颜色 u,v 若是方格邻点，仅在两张局部表对共有边给出相同标签时连接；若不是方格邻点，则总是连接。

大小 r² 的 clique 必须恰好选每种颜色一个顶点。相邻表项的一致性恰好使这些表项拼成一个全局 edge labeling。反过来，每个全局 edge labeling 唯一给出一个这样的 clique。

在 C_{M,r²} 中，将 vertex weight X_{(v,α)} 置为目标表项 X_{v,α}，将 edge weight 按兼容关系置为 0 或 1。因此

$$
Z_{G_r,q}\le_p C_{M,r^2}.
\tag{7}
$$

这是一一对应的多项式恒等式，无阶乘、无有理系数、无插值、无 oracle，也没有把 Boolean 计数困难性当作算术电路下界。

### 3.2 固定参数，吸收任意 f(k)

反设 VFPT=VW[1]。由 C∈VW[1]，存在 B 与函数 f，使所有 M,k 都满足

$$
L(C_{M,k})\le f(k)M^B.
\tag{8}
$$

利用 (6)–(7)，

$$
L(Z_{G_r,q})\le f(r^2)r^{2B}q^{4B}.
\tag{9}
$$

先固定 r，使 α(r)>4B；然后让 q→∞。式 (2) 与 (9) 矛盾，因为 f(r²)、r^{2B} 和 C(r²+1)² 此时都是固定常数。f 可以任意快增长，也可以不可计算。

故 C∉VFPT；结合 VFPT⊆VW[1]，得到

$$
\boxed{\mathrm{VFPT}\subsetneq\mathrm{VW}[1].}
\tag{10}
$$

**这个证明既不使用 Clique 的 VW[1]-完备性，也不需要声称未补齐的 (Z_{G_r,q})_{q,r} 已经是 BE 意义下的参数 p-family。** 被反设放入 VFPT 的是标准 C_{M,k}，它的变量与次数条件已经满足。将 M² 视作输入变量总数只会把 4B 改成 8B，不影响固定 r 的选择。

### 3.3 域与 border 的准确加强

在接受 H every-field 定理的前提下，上述推论在每个域上成立：局部兼容性只用 0/1，合法选择没有重数，特征二也不会引入额外抵消。VFPT⊆VW[1] 还可直接由 identity polynomial 的 fpt-substitution 得到，无需额外特征假设。

若假设 Clique 具有 f(k)M^B 的 **degree-component border** 上界，不能在任意高次 approximant 上直接做带常数的投影。先提取 C_{M,k} 的目标次数

$$
D(k)=k+\binom{k}{2}
$$

的同次分量，成本 O((D(k)+1)²(s+1))；再用 (7)，并读取 degree r² 分量。这是 H `models.tex` 的 projection lemma。该损失仅依赖 k，仍可被参数函数吸收，因此相同反证也排除这种 FPT 形态的 border 上界。对复数 formal-border 模型同样成立。

所以 **border 加强本身已经来自 H 的下界，并不是 rook/jet 路线独有的新增困难性。** 标准 VFPT 仍是精确类；若未定义统一的边界参数类，不应随意写一个新符号的“类分离”。

### 3.4 若需要一个显式正规化的 grid 见证族

可另定义 F_{q,r}=Z_{G_r,q} 当 2≤r≤q，否则置零。对给定 q，使用 q² 个顶点槽，每槽 q⁴ 个形式表项变量，共 q⁶ 个变量；边界顶点缺少的方向固定标签 1。这样所有 r 的 F_{q,r} 都嵌入同一组 q⁶ 变量，次数≤q²。

取 κ(r)=max{1,r²}，把兼容图补到 q⁶ 个顶点，额外顶点权重为零。在非活动范围将全部 vertex weights 置零，即使 r=0，也因 κ(r)≥1 而正确得到零。因此

$$
F_{q,r}\le_p C_{q^6,\kappa(r)}
$$

是合法 fpt-projection，F∈VW[1]，而式 (2) 给 F∉VFPT。这个附加版本解决了 p-family 的变量数条件，但不需要放进最短证明。

## 4. H 加旧 clone 已给出的较弱统一 all-h 基准

本节是独立的贡献归属检查。它明确使用本项目 11 月 4 日旧 clone 接口；没有把本节包装成 H 原文直接陈述的 rook 定理。

### 4.1 将 grid state sum 接入旧接口

令方格 G_r 有

$$
d=r^2,\qquad e=2r(r-1).
$$

使用 incidence bipartite pattern：左顶点为 G_r 的顶点，右顶点为 G_r 的边，每条原边产生两条 incidence edges。因此匹配阶数是

$$
t=2e=4r(r-1)\le4r^2=4d.
\tag{11}
$$

左顶点的标签是一张局部赋值表 α∈[q]^{E(v)}，标签数≤q⁴；右顶点的标签是原边的 q 个状态。incidence compatibility 取 0/1，选每个左顶点的一个 incidence 位置承载变量 X_{v,α}，其余兼容权重取 1。全局一致选择给出 (1)。

11 月 4 日 Rook Log 的复制插值接口可对这个有界度 pattern 使用。其安全预算可写成：

$$
M\le C t\max\{d q^4,e q\}\le C' d^2q^4,
\qquad Q_{\rm clone}\le 2^{O(t)}.
\tag{12}
$$

若采用本次重新展开的单一 clone 参数版本，可取不超过 (2t+1)2^t 次查询；这里不需要这个常数改进。原旧稿逐 pattern 顶点插值的版本，在最大度数≤4 时同样是 2^{O(t)}。这些操作是精确的线性组合与变量/常数代入，对 formal border 转移使用同一个参数即可。

事实上无需依赖“不同标签域”的新推广：把每个 pattern 顶点的标签统一补到 q⁴ 个，超出其有效标签域的所有 incident 权重置零即可。旧稿原式的 host 上界 t·q⁴ 已够用，且比 (12) 的保守预算更小。

历史来源：`research/oa_comparison/history_sources/VP_VNP_Rook_Log_20261104/VP_VNP_Rook_Log_20261104/report.tex`，Theorem 4.2、(29)–(34)，PDF pp.17–18；Corollary 4.8 见其后。原定理查询数为 2^{t−1}∏_v deg(v)≤2^{3t−1}，host 为 t·n。`research/oa_comparison/OUR_HISTORY_AND_GAPS.md` §3.4 给出了同一原文定位。当前明确展开在上一轮 clone 归约证明和 `LOCAL_JET_THEOREM.md` 的 incidence/clone 部分。此接口早于 11 月 24 日，不是此次重新推导的首创。

### 4.2 选择参数并检查宿主大小

令 x=log₂N，选择绝对小常数 a>0，并令

$$
u=\min\{h,x^{1/3}\},\qquad
r=\left\lfloor\sqrt{au}\right\rfloor,
\qquad q=\lfloor N^{1/8}\rfloor.
\tag{13}
$$

先把 H₀、N₀ 取足够大，使 r≥2；则 d=r²=Θ(u)，并可选 a≤1/4 保证 t≤4d≤h。又因 log₂q=x/8+O(1)，进一步取小 a 保证

$$
d\le(\log_2q)^{1/3},
$$

满足 H Theorem 4.1 的全部参数条件。式 (12) 给

$$
M\le C'd^2N^{1/2}
\le C'x^{2/3}N^{1/2}\le N/4
\tag{14}
$$

对所有足够大的 N 成立，阈值与 h 无关。所有 left table 输入、host 条目和代入准备的总成本均至多 poly(N)，这里没有把 N² 个原始方向输入当作免费计算。

### 4.3 从阶数 t 增至任意 h≤N/2

给 M×M 查询矩阵另加 h−t 条互不相交的 isolated edges，每条权重为 z，其余交叉边为零。由于

$$
M+(h-t)\le N/4+N/2\le3N/4,
$$

可以补零成 N×N。对应恒等式是

$$
[z^{h-t}]\,R_{N,h}
\left(\operatorname{diag}\bigl(Y,zI_{h-t},0\bigr)\right)
=R_{M,t}(Y).
\tag{15}
$$

原因是 z 只可能来自新增边，达到 h−t 次必须把它们全部选中，余下 t 条恰好来自 Y。z 的次数至多 h−t，故在复数域上用 h−t+1≤N 次常数点求值可以精确提取该系数。对 formal-border 电路同样取这些固定线性组合。此处不主张本节的复数插值归约自动覆盖有限域。

若 R_{N,h} 有大小 s 的 border 电路，组合 (12)、(15) 给 Z_{G_r,q} 的 border 上界

$$
\underline L(Z_{G_r,q})+1
\le2^{O(t)}\operatorname{poly}(N)(s+1).
\tag{16}
$$

固定一次 universal circuit 架构并统一 Laurent 参数，或直接使用线性系数映射的闭包性质，即得到这一 border 版本。必要的同次提取也只增加 poly(N,h)，并入上式。

### 4.4 推出基准与比较

H 的式 (2) 与 r²=Θ(u)、log q=Θ(x) 给

$$
\log_2\bigl(\underline L(Z_{G_r,q})+1\bigr)
\ge c_1 x\,u^{1/4}-O(\log(d+1)).
$$

取式 (16) 的对数并减去成本。因 t=O(u)≤O(x^{1/3})，clone 损失 O(t) 和全部 poly(N) 损失都被 O(x) 吸收，得到 (B)。常数与 h 无关。

对 h(N)→∞，min{h(N),(log N)^{1/3}}→∞；对仅无界、但可以振荡的 h(N)，沿 h 趋于无穷的子序列同样成立。因此式 (B) 已排除这两种情况下的全族多项式大小上界。反向的有界 h 枚举上界是直接的。

| 结论/范围 | H + 11/04 clone + padding | 本轮 expander / mean-width 特化 |
|---|---|---|
| 增长窗口内 | log L≥c x h^{1/4}−Cx | log L≥c x h^{1/2}−Cx |
| 窗口上限 | h≲x^{1/3} | h≲x/√log x |
| 大阶数时的统一饱和界 | log L=Ω(x^{13/12}) | log L=Ω(x^{3/2}/(log x)^{1/4}) |
| h=ceil(log log N) | N^{Ω((log log N)^{1/4})} | N^{Ω(√log log N)} |
| 任意无界 h 的定性分类 | 已能给出 | 给出更强显式速率 |

这里“饱和”只是相应已证下界公式停止增长，不是声称真实复杂度停止增长。

## 5. 文献核查：哪些机制已经存在

本轮针对类定义、匹配归约、图多项式、固定参数指数和低秩算法检索一手来源。结论按原文模型作限制，不从“未搜索到”推出首次性。

| 一手来源 | 实际相关内容 | 对本项目定位的约束 |
|---|---|---|
| Bläser–Engels 2019，Definitions 4.1/4.7/4.15，Example 4.4，完整版本 Theorem 7.22 | 参数代数类、weft-1 Clique 会员、fpt-c 完备性 | 类定义与 Clique 会员不是新贡献；本次最短证明只需会员 |
| BE 完整版本 §8.1，Lemmas 8.6–8.7 | 声称 edge-colorful bipartite matching 及去色 matching polynomial 的 VW[1]-hardness | 不能将“匹配多项式具有参数困难性”作为首次发现；精确归约类型与变量权重需对齐 |
| Curticapean–Marx 2014，Theorem 1.2/4.1，arXiv:1407.2929 | bipartite k-matching 的 #W[1]-hardness 与 ETH 条件算法下界 | 是计数复杂性先例，不自行证明非一致复数一般电路下界 |
| Curticapean–Dell–Marx 2017，arXiv:1705.01595 | 小子图计数中的 homomorphism 基与分类 | 支撑归约背景；需区分数值计数、形式权重以及 tensor 分组 |
| Komarath–Pandey–Rahul，ICALP 2022 / Algorithmica 2023 | monotone homomorphism circuits/ABPs/formulas 与 treewidth/pathwidth/treedepth 的对应 | 限制模型下已有结构分类；不能当成一般有消去电路的下界 |
| Ikenmeyer 2026，arXiv:2606.08363，§7.II，Lemma 7.3、Proposition 7.4、Claim 7.5 | hypercomputant 的 weft-1 定义；补零后的 p-family；固定参数复杂度指数无界与 VFPT≠VW[1] 的联系 | “固定参数、主规模趋无穷、指数越过统一 B”的框架已明确出现 |
| Dwivedi–Pago–Seppelt 2026，arXiv:2601.09343，Theorem E | 在 VFPT≠VW[1] 假设下给 homomorphism polynomial 的 VP 分类；对称类另有无条件分离 | 不是此前一般电路类的无条件分离；新 split 可启用其条件结论，但这也不是新的结构定理 |
| Curticapean 2021，arXiv:2102.04340 | immanant families 在 VFPT≠VW[1] 下的代数困难性分类 | 又一个既有条件推论的应用入口，不宜把原分类重归属给本轮 |
| Arvind–Chatterjee–Datta–Mukhopadhyay，FSTTCS 2018 | 任意域上 rank-r permanent 的 n^{O(r)} 算法，回顾 Barvinok 1996 | 低秩永久式易算并非新发现；本轮应聚焦 h 截断、泛秩多项式输入与完整成本 |

### 5.1 匹配的既有代数困难性与 R_{N,h}

R_{N,h} 是 complete bipartite graph 的 edge-weighted h-matching polynomial。若一个既有 weighted matching polynomial 还含所选顶点的权重，可通过每条边的权重替换

$$
E_{uv}\longmapsto E_{uv}X_uX_v
$$

恢复这些顶点权重，因为匹配中每个被选顶点只出现一次。这个替换的次数和单条成本为常数，适合 fpt-substitution。将缺边置零、两侧补齐，可与 R 对齐。

因此，若采用 BE §8.1 的 matching hardness statement，H 的短类分离加既有代数归约已经能推出 R∉VFPT。本文不把 §8.1 压缩书写的完整 gadget/type-extraction 证明当作已由本轮逐步重证；本报告自己的最短 split 完全不依赖它，式 (B) 使用已经逐步展开的旧 clone 接口。

这既避免遗漏明确的先例，也避免把文献中的计数归约未经核对就换成 border 算术归约。

### 5.2 为什么不能只说“OA 已证明 VP≠VNP，所以一切都直接得到”

BE Theorem 6.4 的方向是 VFPT≠VW[1] ⇒ VP≠VNP；其逆向不是在该文中可任意使用的事实。抽象的一参数超多项式下界并不能直接处理参数函数 f(k) 的任意增长。

这里成功的具体原因是 H **已经提供固定 r、所有足够大 q 的下界，而且 q 的指数随 r 无界**。这一额外量词恰好与 VFPT 的单一主规模指数 B 冲突。

类似地，C 的 Corollary 3.2 给固定 degree 下的 VNP 大指数族，但仅凭“属于 VNP”不能自动断言其参数族有 weft-1 会员。对 C 的见证若走这条路线还须证明会员；H 的局部兼容图已经把这个问题直接解决。

## 6. 上一轮哪些结论仍有实质内容

| 上一轮条目 | 去掉本项目新方法后能否得到 | 合适的贡献描述 |
|---|---|---|
| VFPT⊊VW[1] | H + 标准 Clique 会员 + 兼容图投影即可 | 外部新定理的明确短推论 |
| 对 Clique 排除 FPT 形态的 border 上界 | H 自带 degree-component border，poly(k) 提取后即可 | 边界量词的核对，不是新增下界源 |
| R_{N,h}∉VFPT | 可用 H + 既有 matching hardness；也可用旧 clone | 特定自然族的转移与模型对齐 |
| h 最终有界的定性复杂度分类 | H + 旧 clone 的式 (B) 已能得到 | 有用的目标族推论，但非此次更强几何特化所必需 |
| 统一公式 (U) 的 √h、log N/√log log N 窗口及显式率 | 不由上述短证明或基准 (B) 自动给出 | 本次最清楚的量化特化与参数预算 |
| 任意次数的多项式局部 completion | 类分离本身不包含；需系数提取接口 | 将目标 jet 下界转成不依赖整体 degree 的局部限制 |
| 原点正则、目标中心可能奇异的立方实现转移 | H/G 与类分离均不提供 | 需要独立的选定分支恒等式、Puiseux 提升与有限阶递推 |
| 无显式因子的 generic-rank 多项式矩阵模拟 | 不依赖 OA 下界；也不由类分离给出 | 精确上界、组合状态预算及除法消去的可复用接口 |
| 保全部形式响应的压缩秩下界 | 需局部下界 + 上述模拟 + 完整 preprocessing 成本 | 一个有明确适用模型的资源必要条件 |
| R08 非线性辅助方向下界 | R08 重构 + H 的 tree ABP 下界即可 | 历史表示字典与外部层级见证的具体结合 |

### 6.1 局部完成中真正需要保护的量词

目标是允许一个任意次数的完整多项式 P，仅要求它在给定中心的全方向第 h 阶响应等于永久式响应。若 P 有小电路，截断计算 [z^h]P(a+zU) 只需 poly(h) 开销，与 deg P 无关。这是比“完整永久式难”更贴近原研究问题的接口。

`SINGULAR_CENTER_TRANSFER.md` 则处理更微妙的模型：三次 A(X,Y) 在原点的驻点分支正则，完整临界值是多项式 P，但目标中心 a 可以奇异。该文得到

$$
\underline L(J_{a,h}P)\le C(n+M+1)^4(h+1)^2,
$$

M 是全部辅助变量数。它需要在原点选中的同一不可约分支上证明 A=P，再在 a 附近经有限扩张选 Puiseux lift，而不是假定能把原来的正则点无代价搬到 a。这个证明问题不会被抽象 VFPT 分离代替。

不过分支几何、Newton–Puiseux 和截断隐函数递推都是经典工具。当前可主张的是本项目模型中的完整引理及成本核算；未建立其全球首次性。

### 6.2 秩资源中真正增加的对象

`RANK_RESOURCES.md` 对共享电路规模 T、条目次数≤δ、generic rank≤r 的矩阵 P(x)，给

$$
L(R_{N,h}(P(x)))
\le C(\delta h+1)^2\left(T+Nr\binom{h+r}{r}+1\right).
$$

这比“给定 U,V 时计算 rank-r permanent”增加了输入模型与局部阶数预算：不要求显式因子，允许 generic-rank 多项式族，低秩部分的状态量是 binom(h+r,r)。将它与 (U) 相接，可约束 polynomial preprocessing / 低秩响应 / polynomial decoder 的精确保响应压缩。

必要条件针对能表示整个困难响应的压缩方案。它不是说所有超过某个秩的方向都困难，也不是物理态秩、纠缠熵或近似量子算法下界。

## 7. 建议的研究与发表措辞

可写：

> 以 OpenAI 2026-11-24 的欧氏价格/方格 border 下界为外部输入，标准 Clique 的兼容性编码已直接推出 VFPT⊊VW[1]。本项目在此基础上，把下界转移到全方向永久式局部响应，并给出更强的统一阶数速率、奇异中心局部完成转移，以及低秩预处理的模拟和资源必要条件。复制插值接口已存在于本项目 2026-11-04 的材料。本文不主张对既有计数困难性、参数类定义、低秩永久式算法或外部下界定理的首次发现。

不宜写：

- “只有我们的方法才能从 OA 结果得到 VFPT⊊VW[1]”；第 3 节给出反例路线。
- “border 版本就是我们超过 OA 的关键新点”；H 本来就在更强的 degree-component border 模型中。
- “任意无界阶数的定性分类必须依赖本轮 mean-width 优化”；式 (B) 已足够。
- “旧 β / joint correction / source-label 全称缺口已由此补齐”；新价格输入和不同的图张量分组没有给这些旧命题一个证明。
- “没有查到同一公式，因此首次”；检索只能排查已经找到的先例，不能证明不存在等价定理。

当前最值得独立整理成可审阅结果的是：(i) 与基准 (B) 并排比较的统一定量 (U)；(ii) 无整体次数承诺、允许奇异目标中心的完整局部转移；(iii) generic-rank 多项式输入的精确模拟及其保响应资源推论。它们应各自保留证明、模型与来源，而不是把抽象类分离当作本项目独立产生的一项新的基础突破。

## 8. 一手来源索引

1. Bläser–Engels 2019：[会议版](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.IPEC.2019.3)，[完整版本 arXiv:1907.12287v2](https://arxiv.org/abs/1907.12287v2)。本地 `research/novelty_20261125/BE2019.pdf` 为完整版本，匹配 §8.1 的引用不要误写成会议版页码。
2. Curticapean–Marx 2014：[arXiv:1407.2929](https://arxiv.org/abs/1407.2929)，Theorems 1.2、4.1；本地 `CM2014.pdf`。
3. Curticapean–Dell–Marx 2017：[arXiv:1705.01595](https://arxiv.org/abs/1705.01595)，STOC 2017；本地 `CDM2017.pdf`。
4. Komarath–Pandey–Rahul：[ICALP 2022, 10.4230/LIPIcs.ICALP.2022.83](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2022.83)，*Monotone Arithmetic Complexity of Graph Homomorphism Polynomials*。
5. Ikenmeyer 2026：[arXiv:2606.08363](https://arxiv.org/abs/2606.08363)，[本次可读取的论文 PDF](https://borowiecki.dev/pdf/2606.08363)，§7.II pp.29–31；本地 `Ikenmeyer2026.pdf`。
6. Dwivedi–Pago–Seppelt 2026：[arXiv:2601.09343](https://arxiv.org/abs/2601.09343)，Theorem E、§8.4；本地 `DPS2026.pdf`。此处与 Dawar–Pago–Seppelt 的 ITCS 2026 论文区分。
7. Curticapean 2021：[arXiv:2102.04340](https://arxiv.org/abs/2102.04340)，*A full complexity dichotomy for immanant families*；本地 `Curticapean2021.pdf`。
8. Arvind–Chatterjee–Datta–Mukhopadhyay 2018：[FSTTCS 2018, 10.4230/LIPIcs.FSTTCS.2018.7](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2018.7)。Barvinok 的原始算法来源见 [10.1287/moor.21.1.65](https://doi.org/10.1287/moor.21.1.65)。
9. OpenAI 2026-11-24 G/H/C：以 `research/oa_comparison/new_openai/` 下本次提供的原始 TeX 为定理核对依据。官方更新记录 [openai/math/history.md](https://github.com/openai/math/blob/main/history.md) 记录了 11 月 24 日的三篇新稿；本报告不把仓库发布与外部数学认证等同。

检索范围包含参数代数类、matching polynomial、graph homomorphism polynomial、hypercomputant、immanant 分类和低秩 permanent。未穷尽所有等价表述、未刊稿或未来版本；以上判定区分“已有明确先例”“已给出绕行证明”“仍需本项目接口”与“未完成原创性认证”。

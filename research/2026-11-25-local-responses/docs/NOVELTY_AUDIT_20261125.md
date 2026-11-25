# 参数化分离：重要性、文献先例与本项目的实际增量

核查日期：2026 年 11 月 25 日。底域以复数为主。本文修正上一轮对贡献位置的判断，保留原证明作为条件成立的另一条路线。外部 OpenAI/Anthropic 预印本按固定版本使用；本文不重新认证其完整证明或 Lean 工程。

## 1. 结论

**这条分离本身有理论分量，但作为本项目的独立新成果，其新颖性应明显下调。** 接受新版 OpenAI H 的 Theorem 4.1 后，标准参数化 clique 的成员关系与一个兼容图投影，就能推出

$$
\mathrm{VFPT}_{\mathbb C}\subsetneq\mathrm{VW}[1]_{\mathbb C}.
$$

这条短证明不经过本项目的 rook、clone、Taylor 响应或 R08。上一轮检查了“我们给出的证明链是否成立”，本轮进一步检查“去掉我们的方法，外部结果能否直接到达同一结论”。后一个问题的答案是能，因此归属必须调整。

具体判断如下：

| 问题 | 本轮判断 |
|---|---|
| 结论本身重要吗？ | 重要。它排除了任意参数因子乘统一多项式的电路上界，并解除若干既有分类定理中的代数复杂性假设。 |
| 2019–2026 年既有文献已经无条件证明了吗？ | 所核查文献没有；它们将分离当作假设，给出完备性、等价判据和后果。 |
| 新版 OA 结果已经足以直接推出吗？ | 是。H 的固定网格下界加标准 clique 构造即足够；第 3 节给完整证明。 |
| 我们的方法是抽象分离的必要新环节吗？ | 不是。rook 路线是另一条有效的条件证明，且给出更具体的对象与资源结论。 |
| 可以宣布全球首次明确写出这个推论吗？ | 不能。检索未找到明确同名推论，不构成穷尽优先权证明。 |
| 最值得继续发展的部分是什么？ | 统一的定量局部响应界，以及奇异中心、任意多项式完成、低秩压缩和非线性辅助资源的精确传输。各项仍需分别查新。 |

## 2. 原始文献已经提供了哪些环节

| 文献及定位 | 已有内容 | 对当前贡献定位的影响 |
|---|---|---|
| Bläser–Engels，2019，全文 v2，Example 4.4、Definition 4.7、Definition 4.15、Theorem 7.22 | 参数化代数类；允许任意参数函数的非一致 VFPT；带顶点权及边权的 clique 的成员关系和完备性 | 参数类、clique 和固定参数反证均有标准框架 |
| 同文 Theorem 6.4，pp.14–15 | $\mathrm{VFPT}\ne\mathrm{VW}[1]\Rightarrow\mathrm{VP}\ne\mathrm{VNP}$ | 参数分离是有分量的假设；不能将此箭头倒用 |
| 同文 §8.1，Lemmas 8.6–8.7，pp.33–34 | 二分 matching 的 VW[1]-hardness，采用 fpt-c 归约 | graph/matching 困难性桥接已有明确先例 |
| Curticapean，2021，Theorem 4(2)，p.9 | 对应二分 matching 多项式的 VW[1]-completeness，引用 BE Lemma 8.7 | 本项目的 rook 成员关系及完备性本身不新 |
| Ikenmeyer，2026，§7.II，Claim 7.5，pp.30–31 | complete hypercomputant 的固定参数 circuit exponent 无界，等价于参数分离 | “先固定大参数、再放大主规模”的指数判据已有明确表述 |
| Dwivedi–Pago–Seppelt，2026，Theorem E、Corollary 3.6 | 参数分离与同态多项式的一般电路分类的联系 | 可直接接出有意义的既有后果，分类归原作者 |
| OpenAI H，2026-11-24，Theorem 4.1，pp.8–10 | 固定网格、增长 alphabet 的一般 degree-component border 下界 | 已提供抽象分离所需的全部实质下界输入 |

这里必须区分两种 permanent。BE 的 rectangular permanent 固定全部 $k$ 行、只在列上取单射，属于 VFPT；本项目的

$$
R_{N,h}(Y)=\sum_{\substack{I,J\subseteq[N]\\|I|=|J|=h}}
\operatorname{per}Y[I,J]
$$

同时选择行和列，是全部大小为 $h$ 的二分 matching 的生成多项式。前一种上界不适用于后一种。另一些文献用“partial permanent”表示按不动点数截断的置换和，引用时也须核对定义，不能只看名称。

本项目 11 月 4 日的 Rook Log 已主动引用上述 counting/algebraic 工具，并将 clone 归约的目标写为显式参数预算。它的独立价值应按恒等式、成本和适用模型评价，而非重新主张首次 matching 困难性。

## 3. 不使用本项目方法的短证明

### 3.1 外部 H 的精确输入

令 $G_r$ 为 $r\times r$ 网格，顶点数 $d=r^2$，最大度不超过四。其状态和为

$$
Z_{G_r,q}(X)=\sum_{\sigma:E(G_r)\to[q]}
\prod_{v\in V(G_r)}X_{v,\sigma|_{\delta(v)}}.
$$

H Theorem 4.1 在 $r^2\le(\log_2q)^{1/3}$ 的范围给出

$$
\underline L^{[r^2]}(Z_{G_r,q})\ge q^{\Omega(\sqrt r)}.
$$

该文证明更明确地给出：若 $s$ 为该 degree-component border size，则对绝对常数 $C_0$，

$$
C_0(s+1)(r^2+1)^2\ge q^{\alpha(r)},
\qquad \alpha(r)=\tfrac12\sqrt{\lceil r/3\rceil}.
\tag{1}
$$

因此指数确实随固定网格参数无界增长，不能将其误读成依赖参数的隐藏常数抵消了增长。这里使用比 exact 下界更强的外部结果；反证只需 exact 电路也是该 border 模型的特例。

### 3.2 将状态和投影到标准 weighted clique

每个网格顶点 $v$ 及其入射边标签 tuple $a$ 对应一个候选点 $(v,a)$，同一 $v$ 的候选点构成一组。定义兼容关系：同组点之间没有边；相邻网格顶点的候选点在共同边标签一致时连边；不相邻网格顶点之间的候选点全部连边。候选点数为

$$
M=\sum_v q^{\deg(v)}\le r^2q^4.
$$

取标准多项式

$$
\operatorname{Clique}_{M,k}(x,y)=
\sum_{\substack{S\subseteq[M]\\|S|=k}}
\prod_{i\in S}x_i\prod_{\{i,j\}\subseteq S}y_{ij}.
$$

将顶点权代成对应的 $X_{v,a}$，边权代成兼容图的 $0/1$ 邻接常数。一个大小为 $r^2$ 的 clique 必须每组恰取一个候选点，且共同边标签一致；它与一个全局边标记一一对应。因此

$$
Z_{G_r,q}\le_p\operatorname{Clique}_{M,r^2}.
\tag{2}
$$

没有阶乘系数、clone 插值或后处理。标准 Clique 属于 VW[1]；这个成员关系不需要调用它较深的完备性定理。

### 3.3 固定参数后取极限

若 VFPT 等于 VW[1]，则存在固定 $B$ 和任意有限值函数 $f$，使

$$
L(\operatorname{Clique}_{M,k})\le f(k)M^B.
$$

结合 (2)，得到

$$
L(Z_{G_r,q})\le f(r^2)r^{2B}q^{4B}.
\tag{3}
$$

先固定 $r$ 使 $\alpha(r)>4B$，再令 $q\to\infty$。此时 H 的参数范围最终满足，$f(r^2)$ 以及 (1) 中仅依赖 $r$ 的因子都是固定常数。(1) 与 (3) 的 $q$ 指数冲突，得到矛盾。标准包含关系于是给出严格包含。

**关键依赖只有 H 的固定网格下界和标准 clique 成员关系。** 本证明直接使用合法的 Clique 参数族，不把变量数含有 $r^2$ 因子的原始 grid 状态和未经归一化就叫作参数化 p-family。

H Theorem 7.1 的分类证明本身已经使用固定大 witness 后放大 alphabet 的思路。不过，单独引用其“没有统一 $\operatorname{poly}(d+q)$ 上界”的字面结论还不够；排除任意 $f(d)\operatorname{poly}(q)$ 要使用 Theorem 4.1 的精确切片。

Anthropic Proposition E.10 在 flat 前提下也给出相似的 complete-network 路线，见独立审计。该分支同样无需 rook。本次未证明其 contracting 分支单独足以推出参数分离，故不把 Anthropic 的 VP/VNP 主结论直接当作本推论的黑盒。

## 4. 它的重要性在哪里

### 4.1 排除更精细的算法形态

VFPT 允许 $f(k)$ 任意快增长，要求主规模的多项式指数统一。该分离说明某些标准代数问题的参数影响不能全部塞进前置因子。例如，仅知道对角线 $R_{n,n}=\operatorname{per}_n$ 有指数下界，不会自动驳倒 $f(k)n^B$，因为对角线上 $f(n)$ 可以很大。

已知文献给出参数分离蕴含 VP/VNP 分离；所核查文献没有建立反向蕴含。DPS 将参数分离称作可能更强的假设。我们没有证明反向蕴含为假，也没有建立两个命题的逻辑独立性。当前能完成推论，是因为新版 H 提供了比“VP 不等于 VNP”这句话丰富得多的两参数定量信息。

### 4.2 两类实在的文献后果

**Immanant 分类。** Curticapean Theorem 2 以 VFPT 不等于 VW[1] 为假设，排除满足论文相应增长条件、Young 图第一列之外盒子数无界的 immanant 家族属于 VP。接受 H 后，可将这项既有分类作为条件推论使用。增长条件不能省略，代数结论也不能替换成 Boolean 计数分离。

**图同态多项式分类。** DPS Corollary 3.6 对 treewidth 非递减的二分多重图 p-family $(F_n)$ 给出等价关系：参数分离成立，当且仅当所有这些 family 满足

$$
(\operatorname{hom}_{F_n,n})\in\mathrm{VP}
\iff\operatorname{tw}(F_n)=O(1)
\iff(\operatorname{hom}_{F_n,n})\in\mathrm{symVP}.
$$

这把一个结构参数和一般电路可计算性联系起来，是参数分离的实际理论用途。分类定理归 DPS；本轮只说明新版外部下界如何满足其假设。

这些后果不能据此宣称 Boolean FPT/W[1]、计数类、P/NP 或量子优势的分离。当前讨论始终在指定的算术电路模型中。

## 5. 定性响应阈值也需要降级归属

若 $h(N)\to\infty$ 且 $h(N)\le N/2$，那么 $R_{N,h(N)}$ 非 VP 的定性结论，已经能由既有 matching 完备性、参数分离和填充得出。

假设这一单参数 family 有 $N^B$ 电路。对固定 $k$ 令 $H=h(2n)$，当 $H\ge k$ 时令 $t=H-k$。则

$$
[u^t]R_{2n,H}\bigl(Y\oplus uI_t\oplus0\bigr)=R_{n,k}(Y).
\tag{4}
$$

维数合法，因为 $H\le n$；$u$ 的次数至多 $n$，用至多 $n+1$ 次插值即可提取。对每个固定 $k$，$H<k$ 只会发生在有限多个 $n$，其枚举成本可吸收进任意参数函数。于是整个 rook 参数族属于 VFPT，与已有完备性及分离矛盾。

这个论证本身不覆盖仅沿稀疏子序列无界的振荡 $h$。但使用 H 的固定参数下界对所有充分大 $q$ 成立这一更强信息，再接标准 clique-to-matching 的 fpt-c 归约，可沿尖峰规模选择 $q$，以同样的填充模拟推出矛盾。此时每个固定参数的归约常数都可被足够大的尖峰规模吸收；归约的主规模指数与参数无关。完整量词见 [参数文献审计](../audit/PARAMETERIZED_LITERATURE.md)。这仍不是单凭抽象分离得到的结论。

此外，H 的网格下界结合项目既有 clone 归约，已经给出一个较弱的统一定量基准，见下一节。因此不能再把“所有无界阶数都不具有统一多项式电路”单独包装成新版 expander 特化不可替代的成果。

## 6. 定量增量和资源传输仍值得研究

令 $x=\log_2N$。H 网格加旧 clone/padding 的基准是，对充分大的允许参数，

$$
\log_2\underline L(R_{N,h})
\ge c x\min\{h,x^{1/3}\}^{1/4}-Cx.
\tag{5}
$$

这里选 $r^2$ 为 $\min\{h,x^{1/3}\}$ 的足够小常数倍，$q\asymp N^{1/8}$；匹配阶数小于 $4r^2$，宿主预算为 $\operatorname{poly}(r)q^4$，clone 的单指数损失及填充插值可吸收。完整预算见 [独立增量审计](../audit/INDEPENDENT_NOVELTY_AUDIT.md)。这仍使用项目旧归约，并不是仅由抽象分离得到稀疏序列结论。

本轮 expander/mean-width 特化得到的更强界是

$$
\log_2\underline L(R_{N,h})
\ge c x\sqrt{\min\{h,x/\sqrt{\log x}\}}-Cx.
\tag{6}
$$

因此应比较实际指数和窗口：

| 指标 | H 网格加旧归约的基准 | 本轮精细特化 |
|---|---|---|
| 低阶区间的主指数 | $x h^{1/4}$ | $x h^{1/2}$ |
| 继续利用阶数增长的窗口 | $h\lesssim x^{1/3}$ | $h\lesssim x/\sqrt{\log x}$ |
| 饱和后的主指数 | $x^{13/12}$ | $x^{3/2}/(\log x)^{1/4}$ |
| 全部无界阶数的定性障碍 | 已能推出 | 也能推出，不能重复记作独立新增 |

这一比较说明 (6) 有实在的参数改善，但“有改善”仍不同于“全球首次”或“已达到发表标准”。必须继续核对文献及 G/C 的其他特化能否达到同样的定量范围。

更有本项目辨识度的接口包括：

1. **任意多项式完成与奇异中心。** 将一个指定局部响应的困难性传到所有完成多项式的三次驻值表示；保留完整多项式值、原点正则及 Laurent border 的模型条件，同时去掉全局输出次数和目标中心正则的要求。
2. **保响应低秩压缩。** 将明确的预处理、低秩矩阵族、响应查询和解码预算合成一个成本上界，再由 (6) 得到秩的必要条件。下一步应缩小上下界差距或对接一个具体压缩模型。
3. **VP 内部的非线性辅助资源。** H 的树 family 仍在 VP 中；结合 R08 的 ABP 重构，可限制其三次表示中纯辅助三次项的本质方向数。它讨论一般门数之外的资源，适合寻找匹配上界和表示不变量。

这些命题各有独立证明责任；本轮没有完成它们的穷尽查新。不要把相邻的标准低秩 permanent 算法、系数提取或 Puiseux 工具本身列作新发现。

## 7. 建议的成果组织与研究优先级

将抽象参数分离列成“新版 H 的明确推论”，引用标准框架并附第 3 节短证明。rook 路线可作为具体对象的另一种证明，保留其统一参数核算。

主文更适合围绕“局部响应的定量困难性与辅助资源”组织：先给响应界，再证明表示到响应的上界，最后推出资源限制。这样的主线能清楚显示外部定理与项目接口分别承担什么。

若要推进一个更大的问题，当前可检验的下一步是：求 tree family 的最小非线性方向预算，或在旧共同核/来源系统中构造对全部合法低预算表示有效的显式低复杂度证书。仅把已知类分离换一套表示语言，没有解决这些证书问题。量子信息应用还需要另证稳定性、可制备性与精度成本。

## 8. 检索范围与证据边界

本轮结合一般搜索、题名检索、定理号核对与固定原稿全文检索，覆盖：BE 2019 全文、Curticapean 2021、DPS 2026、Ikenmeyer 2026，相关 matching/homomorphism 原始文献，以及固定版 G/H/C/A。检索词包括 VFPT、VW[1]、parameterized algebraic complexity、partial permanent、bipartite matching、grid lower bounds、OpenAI、Anthropic 及其组合。

固定版 G/H/C 文本中未检索到 VFPT、VW[1] 或 parameterized 的显式陈述。这支持“原稿没有以这些术语直接列出我们所找的推论”，不支持全球首次。新稿发布时间很近，搜索索引也可能不完整。本文的核心新颖性判断主要依赖已写出的短证明，而非搜索未命中。

本轮三路独立复核分别检查外部直接路线、参数文献与 matching 先例、贡献删减和较弱基准；材料保存在 audit 目录。未运行外部 Lean build，也未将有限脚本核验当作一般下界的证明。

## 9. 一手来源

1. Markus Bläser, Christian Engels. *Parameterized Valiant's Classes*.  
   arXiv:1907.12287v2，42 页；会议版 IPEC 2019 为缩写版，定理位置须分别核对。[全文](https://arxiv.org/pdf/1907.12287v2)；[会议版](https://doi.org/10.4230/LIPIcs.IPEC.2019.3)。
2. Radu Curticapean. *A full complexity dichotomy for immanant families*. 2021，28 页，Theorems 2、4。[全文](https://arxiv.org/pdf/2102.04340)。
3. Prateek Dwivedi, Benedikt Pago, Tim Seppelt. *Lower Bounds in Algebraic Complexity via Symmetry and Homomorphism Polynomials*. 2026，Theorem E、Corollary 3.6。[全文](https://arxiv.org/html/2601.09343v1)。
4. Christian Ikenmeyer. *Kronecker products and iterated matrix multiplication*. 2026，§7.II、Claim 7.5、Proposition 7.11。[论文](https://arxiv.org/abs/2606.08363)；[本轮可读全文](https://borowiecki.dev/pdf/2606.08363)。
5. OpenAI. *Paths, trees and grids separate Valiant's hierarchy*. 2026-11-24，固定提交 `3344da59991ed94f9ba711217b29c1d760badfa6`，Theorem 4.1。[原稿](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf)。
6. OpenAI G、C 与 Anthropic A 的固定链接、哈希、证明范围及项目历史来源，见 [SOURCES](../SOURCES.md)、[外部路线审计](../audit/OA_DIRECT_ROUTE.md)、[参数文献审计](../audit/PARAMETERIZED_LITERATURE.md)。

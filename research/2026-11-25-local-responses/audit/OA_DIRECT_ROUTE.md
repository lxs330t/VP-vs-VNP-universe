# OA 原稿直接推出参数化分离：对本项目贡献定位的修正

核查日期：2026-11-25。底域取 C。本文只讨论证明依赖与贡献归属，不重新认证外部预印本的完整正确性。

## 0. 审计结论

**VFPT_C 严格包含于 VW[1]_C 这一抽象类分离，并不需要经过本项目的 clone、rook 或 Taylor-jet 归约。** 新版 OpenAI H 原稿的 Theorem 4.1 已提供足够强的 fixed-grid、variable-alphabet 下界；将该 state sum 直接投影到标准参数化 Clique，即可用一个短反证推出分离。

因此应修正此前可能过高的贡献定位：

- 本项目经 rook 得到的参数化分离证明链是有效的。
- 但该类分离的主要下界输入已经存在于 OpenAI H 原稿；不能把 rook 转移说成这一抽象分离的必要新步骤，也不宜把它作为本项目独立于外部工作的主要突破。
- 本项目更具体的成果是把外部困难性传到指定的部分永久式 R_{N,h}、全一基点的全方向局部响应，以及任意多项式完成和原点正则 cubic 表示的辅助成本。这些具体转移与定量结论和抽象类分离应分别归属。
- 在检查的固定版 G/H/C 中没有发现显式写出的 VFPT 或 VW[1] 分离。但“尚未看到作者用该术语写出”不等于存在新的下界机制，更不构成全球优先权证据。

此前审计验证了本项目证明链成立；本轮补做的是“有没有更短的外部直接路线”这一不同问题。现在找到直接路线后，贡献措辞必须随之收窄。

**问题的重要性与本次新增的证明距离需要分开。** Bläser–Engels 2019 Theorem 6.4（p3:11）证明 VFPT≠VW[1] 蕴含 VP≠VNP，所以该参数化分离本身是有分量的类结构结论。但本次外部原稿已经提供超出“VP≠VNP”一句话的 fixed-pattern 数据，从这些数据到该分离只需下面的短推论。结论重要，并不意味着本项目在这个抽象结论上新增了同等规模的证明突破。

## 1. 固定来源和当前状态

OpenAI 固定提交：`3344da59991ed94f9ba711217b29c1d760badfa6`。其提交时间为 `2026-11-25T00:18:47Z`；本次重新查询官方 GitHub commits API，`main` 仍指向该提交。

相关原稿：

- G：*Euclidean geometry in the asymptotic spectrum of tensors*，86 页。
- H：*Paths, trees and grids separate Valiant’s hierarchy*，21 页。
- C：*Circuit lower bounds for Hamiltonian cycle and the permanent*，80 页。

本次对三篇 PDF 文本和顶层 TeX 源文检索 `VFPT`、`VW[1]`、`parameterized`、`parameterised`，均无命中；另直接阅读 H 的 `grid.tex`、`cuts.tex`、`intro.tex`、`coda.tex` 和 C 的 `comparison.tex`、`intro.tex`。没有发现一条以参数化类名称正式陈述的 corollary。这个限定只针对这些固定版文件。

官方 history 说明新 H 与 C 涵盖 11 月 23 日旧稿结果，旧稿保留。当前 scope 文档报告有限维 Euclidean prices 及 exact arithmetic hierarchy 的形式化范围，同时明确说明 H 的特定定量 grid 下界等尚未形式化。这里使用纸笔原稿中的具体定量接口，不将 scope 声明扩大为对本推论的形式化认证。

## 2. H 已经给出的 fixed-grid 下界

H Theorem 4.1，p8，证明在 pp9–10，源文 `grid.tex`：令 G_r 为 r×r 方格图，r≥2，且

$$
r^2\le(\log_2q)^{1/3}.
$$

则一般 degree-component border 电路满足

$$
\underline L^{[r^2]}(Z_{G_r,q})\ge q^{\Omega(\sqrt r)}.
\tag{H1}
$$

这里

$$
Z_{G_r,q}(X)
=\sum_{a:E(G_r)\to[q]}
\prod_{v\in V(G_r)}X_{v,a|_{E(v)}}.
$$

其次数为 d=r²，每个顶点的 table 有 q^{deg(v)} 个独立变量，故总变量数至多 r²q⁴。

下界中指数的系数不是依赖 r 后可以任意变小的未指定量。H 的证明明确给出，若 s 是该 border size，则

$$
\log_2\bigl(C(s+1)(r^2+1)^2\bigr)
\ge\frac12\sqrt{\lceil r/3\rceil}\,\log_2q,
\tag{H2}
$$

其中 C 是电路分解引理中的绝对常数。证明最后确认其在所给范围内对 r 一致。特别地，可以取一个固定 c>0，使每个固定 r 的充分大 q 都满足 q^{c√r} 下界。

对参数化反证而言，允许 q 的起始阈值依赖固定 r 已经足够；所需关键是 q 的指数随 r 无界增长。原稿的量词比这一最低需求更强。

### H 的 classification 已经使用同一个量词顺序

H Theorem 7.1 在 p16，完整必要性证明到 p19，源文 `coda.tex`。其 circuit 行说明：图 state sums 对 d+q 有统一多项式大小，当且仅当 treewidth 与最大度都在图类上有界。

p19 的证明已经采用这样的步骤：先选足够大的固定 grid witness，使它的 q 指数超过待排除的统一指数，再让 alphabet 大小增长。因而“先固定足够大的 pattern，再让 q 趋于无穷”的核心量词方法不是本项目才加入的。

不过，Theorem 7.1 的字面结论“没有统一 poly(d+q) 上界”本身还不能自动排除任意 f(d)poly(q)；后者允许任意参数因子。真正支撑下面 FPT 反证的精确输入是 (H1) 或 (H2)，而不是只引用 classification 的标题或定性文字。

## 3. Grid state sum 直接是参数化 Clique 的投影

这里没有 clone 或 matching 步骤。

对每个 grid 顶点 v 及其 incident labels 的一个 tuple α，设置一个候选点 (v,α)。候选点总数为

$$
M_0=\sum_vq^{\deg(v)}\le r^2q^4.
$$

把候选点按 v 分成 d=r² 组。定义兼容图：

- 同组的两个不同候选点不相邻。
- 来自不同、且在 grid 中不邻接的顶点的候选点总是相邻。
- 如果 vw 是 grid 边，则 (v,α)、(w,β) 相邻恰好当它们给共享边 vw 指定的标签相同。

令标准参数化 clique polynomial 为

$$
\operatorname{Clique}_{M,d}(Y,E)
=\sum_{\substack{S\subseteq[M]\\|S|=d}}
\prod_{i\in S}Y_i\prod_{\{i,j\}\subseteq S}E_{ij}.
$$

将 E_{ij} 代为上述兼容图的 0/1 邻接常数，将候选点的 Y_{(v,α)} 代为 X_{v,α}。若需将 M_0 填到 M=r²q⁴，新增候选点的权重置零。

一个 d-clique 至多从每组取一个候选点，而恰有 d 组，所以必从每组恰取一个。兼容条件使相邻顶点给共享边相同标签，从而唯一确定整个 grid 的边标记；反过来，每个边标记唯一产生这样的 d-clique。所对应的单项式正是原 state sum 的单项式。因此

$$
\boxed{
Z_{G_r,q}\le_p\operatorname{Clique}_{r^2q^4,r^2}.
}
\tag{H3}
$$

这是只有变量和 0/1 常数的普通 polynomial projection，无 h! 因子、求和后处理或参数插值。精确 clique 电路直接给精确 state-sum 电路，足以与更强的 degree-component border 下界比较。

## 4. 不经过 rook 的完整参数化分离推导

标准 Clique 族属于 VW[1]。也可以直接验证：在恰有 d 个 1 的 Boolean 选择向量 b 上求和如下多项式，便得到 Clique_{M,d}：

$$
g_M(Y,E,b)=
\prod_i(1-b_i+b_iY_i)
\prod_{i<j}\bigl(1+(E_{ij}-1)b_ib_j\bigr).
$$

每个因子由常数多个二输入门计算，将全部因子接到一个大乘积门，得到 O(M²) 大小、常数深度、weft 至多一的电路。此 membership 也是 Bläser–Engels 2019 Definition 4.15 后的标准例子。

假设 VFPT_C=VW[1]_C。则存在任意有限参数函数 f 和固定 B，使

$$
L(\operatorname{Clique}_{M,d})\le f(d)M^B.
$$

由 (H3)，

$$
L(Z_{G_r,q})
\le f(r^2)(r^2q^4)^B
=f(r^2)r^{2B}q^{4B}.
\tag{H4}
$$

现在先固定一个足够大的整数 r，使 c√r>4B+1，再让 q 趋于无穷。最终 r²≤(log₂q)^{1/3}，且 (H1) 给

$$
q^{4B+1}
<q^{c\sqrt r}
\le\underline L^{[r^2]}(Z_{G_r,q})
\le L(Z_{G_r,q})
\le f(r^2)r^{2B}q^{4B}.
$$

这要求任意大的 q 都小于固定数 f(r²)r^{2B}，矛盾。结合标准包含 VFPT⊆VW[1]，得到严格包含。

这条证明直接操作已经合法的参数化 Clique family，故不需要把未作变量数归一化的 (Z_{G_r,q})_{q,r} 宣称为 parameterized p-family。后者若以 q 为主索引、r 无限制，变量数 r²q⁴ 的确还需要 cutoff 或 padding 说明；这里完全绕过这个形式问题。

本反证允许 f 不可计算且任意快增长；r 一经选定，f(r²) 就只是一个固定有限数。这一点与本项目此前 fixed-h 反证相同，但它现在由外部 H 的 fixed-grid 下界直接驱动。

## 5. Anthropic flat 分支也有类似的直接路线

Anthropic 固定稿 *VP ≠ VNP over every field*，固定提交 `11b6c7e3c927df2658f513b6b68ea7f8929c62c5`：

- §2.3，pp8–9，以及 Appendix E.2，pp32–33，定义完整图网络多项式 f_{k,ℓ}。
- Proposition E.10，pp36–37，在 flat 假设下，对 k≥2、ℓ≥100√k，给出
  $$
  L(f_{k,\ell})\ge2^{\ell k^{3/2}/16}.
  $$
- Appendix N.2，p62，将该下界扩展到一般 formal approximating circuits。

置 q=2^ℓ，则 f_{k,ℓ}=Z_{K_k,q}，有 k 个顶点 table，总变量数为 M=kq^{k−1}。采用 §3 完全相同的 table-entry 兼容图，有

$$
f_{k,\ell}\le_p\operatorname{Clique}_{kq^{k-1},k}.
$$

若 Clique 有 f(k)M^B 上界，则

$$
q^{k^{3/2}/16}
\le f(k)k^Bq^{B(k-1)}.
$$

先固定 k 使 k^{3/2}/16>B(k−1)，再令 ℓ→∞，也得到矛盾。该比较明确计入了 q^{k−1} 的 table 大小，没有把它误当作指数与参数无关的 poly(q) 输入族。

因此 Anthropic 的 flat 分支本身已经能通过标准 clique 直接支持参数化分离。新 G 的 Euclidean prices 可以提供这一 flat 假设，于是在本包当前接受的外部前提下，这也是一条不用 rook 的替代路线。

范围必须说明：Anthropic 原稿自身采用 flat/contracting 二分；本次没有证明其 contracting 分支单独给出同一 fixed-pattern 参数化结论。所以这里不把“Anthropic 主结论 VP≠VNP”作为足够推出参数化分离的黑盒，也不声称该分离只凭其 unconditional 主定理的文字就自动成立。

## 6. C 原稿进一步限制了“固定次数视角是我们的新意”这种说法

C Theorem 3.1 与 Corollary 3.2，均在 p10，源文 `comparison.tex`，在 no-ports 特征条件下，已经给出固定充分大偶数 d 的多项式族：变量预算 n 下，次数保持 d，degree-component border 大小为

$$
n^{\Omega(d/\sqrt{\log d})}.
$$

所以“固定次数，放大变量预算，使多项式指数随次数增长”的视角在新 OA 原稿中已有明确 corollary。

但是，该处只明确给出 uniform VNP family；一般 VNP membership 不自动等于 VW[1] membership。其 grouped-power 张量系数并非在这个陈述中被证明有 §3 的二元兼容图表示，且结论还带 no-ports 分支条件。本报告不把这条 C corollary 单独当作一个已闭合的 VW[1] 证明。H 的 grid 路线已经更短、更直接，也没有这个额外分支条件。

## 7. 建议的贡献归属

| 内容 | 经本次审计后的准确归属 |
|---|---|
| 兼容 tensor prices，统一控制不同平衡割与抵消 | 外部 G 的核心输入 |
| fixed-grid 的 q^{Ω√r} 一般电路下界 | 外部 H Theorem 4.1 |
| 固定大 witness 后再放大 alphabet 的方法 | H classification 证明已明确使用 |
| Clique 的 weft-1 membership | 标准参数化代数定义下的已有基本例子 |
| grid table-entry 兼容图投影与 VFPT 反证 | 外部 H 加简单标准构造的短推论；本报告将它明确写出，不主张新下界机制或全球首次 |
| 指定 R_{N,h} 的下界与任意发散 h 的统一阶数结论 | 本项目把外部输入与历史 clone identity 结合后的具体转移，应按其模型和参数单独评估 |
| 全方向局部 jet、任意多项式完成、奇异中心到 border 的辅助成本传输 | 本项目更有区别的应用与接口；全球文献新颖性仍需独立审查 |

适合公开使用的表述是：

> 接受新版 Euclidean price 和 grid 下界后，标准参数化代数定义给出 VFPT_C⊊VW[1]_C。我们的 rook 方法进一步把这种困难性落实到部分永久式及其局部响应，并给出完成与辅助表示的定量限制。

不适合继续使用的表述包括：类分离“主要依赖我们独有的 rook 机制”、我们“首次补齐外部论文无法得到的参数化分离”，或把整个类分离当作与 OA 原稿相独立的重大下界突破。

没有发现原稿显式使用 VFPT/VW[1] 术语，只允许将本次工作描述为明确提出并证明该推论；它不能替代优先权检索。相比原问题中重大类分离的理论重要性，本项目在该抽象结论上的新增证明距离很短。两者需要分开说明。

## 8. 一手来源

- [H PDF：Theorem 4.1 pp8–10；Theorem 7.1 pp16–19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf)
- [H grid.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/grid.tex)
- [H coda.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/coda.tex)
- [G PDF](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)
- [C PDF：Theorem 3.1 与 Corollary 3.2，p10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf)
- [官方形式化范围](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md)
- [官方版本 history](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md)
- [Anthropic 固定版原稿](https://github.com/anthropics/formal-math/blob/11b6c7e3c927df2658f513b6b68ea7f8929c62c5/vp-vnp/paper.pdf)
- [Bläser–Engels，Parameterized Valiant's Classes，IPEC 2019](https://drops.dagstuhl.de/storage/00lipics/lipics-vol148-ipec2019/LIPIcs.IPEC.2019.3/LIPIcs.IPEC.2019.3.pdf)：Definition 4.7 与脚注5在p3:7；Definition4.15及Clique例子在pp3:8–3:9；Lemmas6.1–6.2在p3:10。

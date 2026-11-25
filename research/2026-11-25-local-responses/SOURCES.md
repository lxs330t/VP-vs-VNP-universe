# 固定来源与定位

核查日期：2026-11-25。正文使用以下短名。链接固定到本轮审计的提交；对外部重大定理的“依赖”不表示本项目完成其独立认证。

## O+A 原稿

| 短名 | 原稿 | 使用位置 |
|---|---|---|
| A | Claude (Anthropic), *VP ≠ VNP over every field*, 2026-11-23，70 页 | flat/contracting 结构；任意常数、求和与 border 处理；附录 E/K/N |
| O23 / S5 | OpenAI, *VP and VNP are different*, 2026-11-23，30 页 | 昨天版本的 no-shortening/stretch 二分及旧推论 |
| G | OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 2026-11-24，86 页 | Theorem 1.1 pp1–3；price calculus；Lemma 2.1 p9 |
| H | OpenAI, *Paths, trees and grids separate Valiant’s hierarchy*, 2026-11-24，21 页 | Theorem 3.1 p6；Lemmas 3.2、4.2 pp7–9；Theorem 4.1 pp8–10（固定网格参数的定量电路下界）；Theorem 5.1 pp10–11；Theorem 7.1 p16、证明 pp17–19（图 state sum 分类） |
| C | OpenAI, *Circuit lower bounds for Hamiltonian cycle and the permanent*, 2026-11-24，80 页 | Theorem 1.1；模型和 stronger quantitative border 下界 |

Anthropic 固定提交：`11b6c7e3c927df2658f513b6b68ea7f8929c62c5`。

- [A README 与证明状态](https://github.com/anthropics/formal-math/blob/11b6c7e3c927df2658f513b6b68ea7f8929c62c5/vp-vnp/README.md)
- [A paper.pdf](https://github.com/anthropics/formal-math/blob/11b6c7e3c927df2658f513b6b68ea7f8929c62c5/vp-vnp/paper.pdf)

OpenAI 旧提交：`e07100d36b22bcf8bb759f2f1abc7976ba472e47`。

- [S5 paper.pdf](https://github.com/openai/math/blob/e07100d36b22bcf8bb759f2f1abc7976ba472e47/preprints/VP-and-VNP-are-different-November-23-2026/paper.pdf)

OpenAI 新提交：`3344da59991ed94f9ba711217b29c1d760badfa6`，提交时间 `2026-11-25T00:18:47Z`，北京时间 2026-11-25 08:18:47。

- [G paper.pdf](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)
- [G prices.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/prices.tex)
- [H paper.pdf](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf)
- [H cuts.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/cuts.tex)
- [H grid.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/grid.tex)
- [H tree.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/tree.tex)
- [H coda.tex：Theorem 7.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/coda.tex)
- [C paper.pdf](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf)
- [官方形式化范围](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md)
- [官方版本历史](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md)

本轮下载的 PDF 哈希：

| G/H/C | SHA256 |
|---|---|
| G | `7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5` |
| H | `5fb87fe08aba63af8258ae71d8105b6a26c94dd8fec1fe57a45e68e6303edb99` |
| C | `a7bab8a78dfe73c3f59f190d7c6cc289c30c6340e06afaa5514621f88e62be01` |

本包未运行外部 `lake build`、Comparator、PrintAxioms 或独立内核。固定链接和摘要不是这些验证步骤的替代品。官方 scope 快照若随包附带，仅用于记录当时的文档陈述。

## 相邻文献与标准工具

1. V. Arvind, Abhranil Chatterjee, Rajit Datta, Partha Mukhopadhyay, *Univariate Ideal Membership Parameterized by Rank, Degree, and Number of Generators*, FSTTCS 2018, LIPIcs 122, 7:1–7:18. [DOI / 一手全文入口](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2018.7)。任意域 rank-r permanent 的 $n^{O(r)}$ 算法；回顾 Barvinok 的固定秩算法。
2. Alexander Barvinok, *Two Algorithmic Results for the Traveling Salesman Problem*, Mathematics of Operations Research 21(1), 65–84, 1996. [DOI](https://doi.org/10.1287/moor.21.1.65)。这里作为低秩永久式的历史文献定位，不声称本轮重审完整原文。
3. Markus Bläser, Christian Engels, *Parameterized Valiant’s Classes*, IPEC 2019, LIPIcs 148, 3:1–3:14. [DOI / 会议版一手入口](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.IPEC.2019.3)；[会议版 PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol148-ipec2019/LIPIcs.IPEC.2019.3/LIPIcs.IPEC.2019.3.pdf)。本轮核对 Definition 4.1，p3:4；Definition 4.7 及脚注 5，p3:7；Definition 4.15，p3:8；Lemmas 6.1–6.2，p3:10。它们用于参数化 p-family、任意参数函数的非一致 VFPT、weft-1 membership 及 VFPT=VW[0]。以下另列 arXiv 全文版本，页码和部分编号不可混用。不能以 Boolean counting 的 #W[1] 结果替代复数电路归约。
4. The Stacks Project, [Tag 02NV](https://stacks.math.columbia.edu/tag/02NV)，generically finite morphisms；[Tag 03PA](https://stacks.math.columbia.edu/tag/03PA)，étale Jacobian 判据、开放性与有限可分纤维。
5. Manuel Eberl, *Formal Puiseux Series*, Archive of Formal Proofs, 2021-02-17. [正式来源](https://isa-afp.org/entries/Formal_Puiseux_Series.html)。特征零代数闭系数域上的 Newton–Puiseux。
6. Bassel Mannaa, Thierry Coquand, *Dynamic Newton–Puiseux Theorem*, Journal of Logic and Analysis, 2013. [arXiv 全文](https://arxiv.org/html/1304.6770v2)。亦可核查 Puiseux 域的经典表述。

有界度 expander 的存在性仅作为标准非一致图论工具使用；本轮不主张新的 expander 构造。所有相关归约均显式计入 host 大小、query 数、padding 和 coefficient extraction 成本。

## 参数化文献补充与新颖性定位

以下定位已按原始 PDF 核对；页码采用对应版本的印刷页码。完整贡献对照见 [新颖性审计](docs/NOVELTY_AUDIT_20261125.md)。

| 短名 | 固定版本与一手链接 | 精确定位及本包用途 |
|---|---|---|
| BE19-full | Markus Bläser, Christian Engels, *Parameterized Valiant’s classes*, [arXiv:1907.12287v2 PDF](https://arxiv.org/pdf/1907.12287v2)，版本提交 2019-11-22，PDF 标注 2019-11-25 | Definition 4.7 及脚注 4，p7；Definition 4.15，p9；Theorem 6.4，pp14–15；clique 完备性 Theorem 7.22，pp29–31；colorful matching Lemma 8.6，pp33–34；matching Lemma 8.7，p34。rectangular permanent 是另一个对象：Example 4.6 p7、Theorem 5.4 p12 给出其 VFPT 上界。 |
| Cur21 | Radu Curticapean, *A full complexity dichotomy for immanant families*, [arXiv:2102.04340v1 PDF](https://arxiv.org/pdf/2102.04340v1)，2021-02-08；[STOC 2021 DOI](https://doi.org/10.1145/3406325.3451124) | “supports growth” 条件 p4；Theorem 2 p5 给出参数分离假设下的 immanant 困难性；§2.3、Theorem 4(2) p9 明确列出二分 matching 多项式的 VW[1] 完备性，并引 BE19-full Lemma 8.7。本包仅需其 $g(n)=n$ 的完整 matching 特例。 |
| DPS26 | Prateek Dwivedi, Benedikt Pago, Tim Seppelt, *Lower Bounds in Algebraic Complexity via Symmetry and Homomorphism Polynomials*, [arXiv:2601.09343v1](https://arxiv.org/abs/2601.09343v1)，2026-01-14；[PDF](https://arxiv.org/pdf/2601.09343v1) | Theorem E，pp6、13；Corollary 3.6，p13；相关证明 pp50–53。对 treewidth 非递减的二分多重图 p-family，参数分离等价于统一的 $\operatorname{hom}_{F_n,n}\in\mathrm{VP}\iff\operatorname{tw}(F_n)=O(1)\iff\operatorname{hom}_{F_n,n}\in\mathrm{symVP}$ 分类。 |
| Ike26 | Christian Ikenmeyer, *Kronecker products and iterated matrix multiplication*, [arXiv:2606.08363v1 PDF](https://arxiv.org/pdf/2606.08363v1)，2026-06-06 | Definition 5.1 p19；Claim 7.5 pp30–31 将参数分离与 fixed-degree circuit exponent 无界联系；Proposition 7.11 p32 由 ABP-width exponent $\xi_d=\omega(\log d)$ 推出参数分离。后者的 $\xi_d$ 不应误称为普通 circuit exponent。 |

BE19-full Theorem 6.4 证明的是 $\mathrm{VFPT}\ne\mathrm{VW}[1]\Rightarrow\mathrm{VP}\ne\mathrm{VNP}$。所核对文献没有建立反向蕴含；DPS26 p6 将参数分离称为 potentially stronger 的假设。这不构成反向蕴含为假的证明。

H Theorem 4.1 对固定 $r$、增长 $q$ 给出 $r\times r$ 网格 state sum 的 $q^{\Omega(\sqrt r)}$ degree-component border 电路下界，适用条件为 $r^2\le(\log q)^{1/3}$。该接口配合标准的带顶点权 clique 兼容图投影，已经能推出抽象参数分离，不需要本项目的 rook 归约。H Theorem 7.1 则直接给出独立局部变量表的图 state sum 分类：一般电路的多项式大小条件为 treewidth 与最大度同时有界；其模型应与 DPS26 的共享边变量 homomorphism 多项式区分。这两项均作为外部稿件的结论引用，本包未独立认证其完整证明。

## 本项目原始材料

参见 [history/INDEX.md](history/INDEX.md) 和 `history/ARCHIVES.json`。早期主索引的 `CURRENT_CORRECTIONS.md` 优先用于解释历史表述。Rook Log 与 R08 的原证明均随包保留；本轮文档引用 archive 内路径，不依赖私有下载链接或账号标识。


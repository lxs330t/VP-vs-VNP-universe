# 从 Alpöge–Claude 的 RH 材料到 P vs NP：共同载体、二阶矩与同步选择

研究日期：2026-11-25。状态：原始材料定向研读；两个初等命题与一个精确反例在本文完整证明；没有完成 P vs NP 分离，也没有在本机重建 RH 的整个 Lean 工程。

## 1. 本轮结论

有三项可带回主线的具体进展。

第一，RH 材料中值得迁移的结构是：**把不同局部实现识别为进入同一个目标空间的映射；同时控制规范化、整数结构和混合 Gram 块；最后把这些映射的联合像连接到真正需要估计的配对。** 识别两个图像相似，或分别找到好的局部秩，尚不足以完成这一步。[R1, R4, R5]

第二，本文为本轮非负双线性因子模型实际构造了共同选择空间，并得到

$$
[y_1\cdots y_mz_1\cdots z_m]\prod_{i=1}^mQ_i
=\sum_{\sigma\in[r]^m}\operatorname{perm}(U_\sigma)\operatorname{perm}(V_\sigma).
$$

然而，RH 的 frame 估计控制**联合像的张成**，这里的正性需要**同一选择的交集**。两者之间存在一个四维、可直接验算的反例：$P_y+P_z=I_4$ 是完美 frame，但 $P_yP_z=0$。所以，仅仅把 RH 的二阶矩原样移植过来，即使完全成功，也没有闭合这里的 Boolean 难点。

第三，接着上轮“Boolean 代数没有普通导子”的结果，本文完成了一个天然的有限差分 lift，并证明它与真值表对角表示固定共轭。更一般地，忠实表示整个 Boolean 代数的幺代数同态，其载体维数至少 $2^n$。这是标准半单代数的直接推论，用来精确划定一种候选 lift 的适用范围；它不是一般算法下界。

## 2. 原始来源、固定版本及核验边界

### 2.1 找到了什么

| 材料 | 固定身份或版本 | 本轮实际做了什么 |
|---|---|---|
| Alpöge 的原始声明 | [remark.pdf](https://alpo.ge/remark.pdf)，2026-11-20 公布，4 页 | 全文阅读；第 3–4 页是作者公布的发现时间线 |
| 社区维护的 RH 源码 | [leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis)；本轮固定 original 提交 `40e56bab026552e089d7afcfeff08d2defb9c005` | 阅读原始入口、目标命题、有关 frame 的定义；没有通读约 17M 行 |
| 当前整理分支 | main 在本轮取样时为 `251c7b05dd869ceba1aa42c6001c00b4010f23f9` | 仅用于区别原始提交与正在清理的代码；本文数学读取以 original 为准 |
| 编译环境 | Lean `v4.33.1`；Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` | 实读 toolchain 和 manifest；实读该 Mathlib 提交中的 RH 定义 |
| Rubinstein 的人类可读指南 | [265 页 v2 PDF](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)，working draft，2026-11-22；[TeX](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.tex) | 定向阅读，范围见下文；这份指南不是作者原始论文，也不是已经完全独立闭合的纸笔证明 |
| Sutherland 的核验 | [MIT 核验页](https://math.mit.edu/~drew/grh/)，页面更新至 2026-11-24 05:25 UTC | 阅读状态、目标命题、来源信息及三个具体日志 |
| Rubinstein 的核验 | [Waterloo 说明页](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)与[核验站点](https://mrubinst.github.io/grh-lean-verification/) | 阅读说明和已报告核验范围；没有在本机复跑 |

作者的正式释放载体是其网站的 14 段 Lean 压缩包，GitHub 上的社区维护库是便于研究和清理的入口。原压缩包的合并 SHA-256 在 MIT 记录中为

`9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`。

本轮没有下载并重算整个压缩包的这一摘要；下方列出的选读文件摘要则由本轮实际下载的字节计算。

### 2.2 当前证据应怎样表述

原作者宣布了 RH 及 **Dirichlet L 函数范围的 GRH**，并释放形式化证明。MIT 的一手核验页报告：完整编译、Lean kernel 重放、独立 kernel 和命题匹配均有通过记录。本文进一步阅读了 `audit.log`、`con-leche-compare.log` 和 `lean-paranoid-kernel.log`。核验记录列出的五个主定理只依赖 `propext`、`Classical.choice`、`Quot.sound`；比较日志逐个确认了五个目标命题。[R1, R2, R3]

这构成很强的外部机器核验证据。本文没有重新运行这些工程，因而不把别人的运行报告写成自己的核验结果。上述范围也不自动包括所有 Dedekind zeta、Hecke 或 automorphic L 函数。

另一个不同的问题是人类可读证明的完成程度。Rubinstein 的 v2 指南明确把关键不等式 (M) 归约为十三个假设，并说明这些假设尚未在该指南中逐一无条件证明。这是**该解释文稿的完成范围**，不能反过来当作 Lean 主定理存在十三个未证明公理的证据。[R4]

本轮实读原提交的 `src/Main.lean`，其 RH 目标直接使用 Mathlib 的 `RiemannHypothesis`；实读独立 Mathlib 文件中的定义，确实是排除负偶整数平凡零点及 $s=1$ 后的 $\Re s=1/2$。这排除了仅凭名字推测命题内容的做法；完整语义和依赖核验仍以外部核验记录为依据。[R2, R3, R6]

### 2.3 本轮研读范围

已读：作者声明全部 4 页；Rubinstein 指南的 I.7–I.9、II.4.3、II.6 的结构与来源说明、III.8 的共同目标空间、三类输入及 Lemma T1/Corollary T2、III.11 的假设状态表和总预算；原 Lean 的 `Statements.lean`、`Main.lean`、`MainTheoremsAll.lean`、`StatementFrameF.lean`、`StatementFR.lean`；以及上述核验页和日志。

未完整读：指南的 265 页全文；所有 automorphic、Galois cohomology、局部整数结构的技术证明；全部 Lean 证明依赖；作者私下对话。作者第 3–4 页的发现时间线是公开的压缩回顾，不是完整原始推导日志。

还须区别代码中“存在一个陈述”与“最终定理实际用到它”。指南明确纠正了早期来源表：简化的 `ChainInt`、`FrameLA` 在 archive 中，但未用于最终 RH 定理；实际路径使用 `FrameLA1`、`TheoremF` 等变体。本轮读到了后者的精确类型，未独立重跑其全局依赖分析。[R4, R5]

## 3. 能提炼的数学机制

### 3.1 发现时间线中的真正提升

作者的公开时间线先从 Stepanov 的重数机制出发，再尝试用迭代 theta lift 增加可累计的重数；随后遇到每步成本、分母和像空间覆盖的问题。关键修复涉及把不同 Hecke twist 的整数结构粘到同一配对、控制列之间的总体重叠，而不只是增加链长。[R1]

可迁移动作是：给每次 lift 写清楚“获得的量”“必须保持的结构”“总损失”，然后核对同一输出对象是否真的同时承载所有收益。

### 3.2 一个可核对的预算式

指南 II.4.3 将归一化误差写为

$$
\frac{\mathcal E}{B}\le x^{C\varepsilon}
\left(\frac{x}{m}+\frac{xm}{k}+m+\frac{k}{n^2}\right).
\tag{RH-budget}
$$

这条式子的地位是指南对原形式化结构的提炼；指南自身尚未独立闭合它的全部算术输入。[R4, II.4.3]

只看两个主项，$x/m+m$ 在 $m\asymp\sqrt x$ 平衡；若成本变成 $x/m+m^2$，最优尺度便是 $m\asymp x^{1/3}$，误差尺度变成 $x^{2/3}$。这是普通优化可独立推出的结论。它给本项目的要求是：证明 lift 次数带来可除去的累计收益，并把重复开销准确计入。式子里有平方根，不能单独证明它与 ETH 时间指数的平方根有同一物理来源。完整 RH 参数还带小的 $\varepsilon$ 修正，不能把示意幂次当作所有侧条件均已满足的实际参数。

### 3.3 共同目标与 frame 的精确结构

设 $B_i:V_i\to H$，所有映射进入**同一个**复内积空间。吸收正权重后置

$$
Q=\sum_iB_iB_i^*,\qquad
K_{ij}=B_i^*B_j.
$$

则直接展开迹可得

$$
\operatorname{tr}Q=\sum_i\operatorname{tr}(B_i^*B_i),\qquad
\operatorname{tr}(Q^2)=\sum_{i,j}\|K_{ij}\|_{\mathrm{HS}}^2.
\tag{1}
$$

若 $Q\ne0$，对它的非零特征值应用 Cauchy–Schwarz，得到

$$
\dim\sum_i\operatorname{im}B_i
=\operatorname{rank}Q
\ge\frac{(\operatorname{tr}Q)^2}{\operatorname{tr}(Q^2)}.
\tag{2}
$$

这里不是要求各像空间两两近乎正交。它们的维数总和可以大于 $\dim H$。公式 (1) 控制的是总体重叠；若其二阶矩接近均匀谱，就可推出 (2) 接近整个目标维数。

这与原 Lean 的 `frQ` 和 `FrameLA1` 类型吻合。其更强版本还允许每个来源丢弃一部分方向：若对角 Gram 误差总计为 $e$ 级、总二阶矩过量为 $\eta$、来源删去比例为 $\alpha$，则联合像的余维至多

$$
(\eta+4\alpha+4\sqrt e)\dim H.
\tag{3}
$$

本轮逐行读到的是该命题的**声明类型**；(1)、(2) 的短证明已在本文给出，(3) 的全部 Lean 证明本轮没有重演。[R5]

RH 路线还有一个不可删去的桥梁：实际要估计的双线性配对，须与上述共同空间中的内积识别。指南 III.8 写出的形式为

$$
\mathfrak B_w(\varphi,F)
=\lambda_w\langle s\Psi F,\ P_w\Psi_w\varphi\rangle_H,
$$

其中 $s$ 是共轭线性等距映射，$\Psi,\Psi_w$ 是线性酉映射。共轭线性不是装饰：内积第一个变量的共轭线性正好被它抵消，左右才都是双线性的。[R4, III.8(1)]

因此，真正应借鉴的是“共同空间 + 正确的配对识别 + 可证明的混合矩 + 成本预算”，而非把某个局部秩改称 theta lift。

## 4. 对本轮双线性来源模型实际做一次迁移

以下结论由本项目在本轮直接推导，不把它们归为 RH 文献结论。

### 4.1 构造共同选择空间

设有 $m$ 个双线性因子，每个给定一个非负 rank-one 分解

$$
Q_i(y,z)=\sum_{a=1}^r
\left(\sum_{p=1}^mu_{iap}y_p\right)
\left(\sum_{q=1}^mv_{iaq}z_q\right),\qquad u_{iap},v_{iaq}\ge0.
$$

对共同选择 $\sigma\in[r]^m$，令 $U_\sigma$ 的第 $i$ 行为 $u_{i,\sigma_i,\cdot}$，$V_\sigma$ 同理。展开每个因子的选择并取满多线性系数，严格得到

$$
C:=[y_1\cdots y_mz_1\cdots z_m]\prod_iQ_i
=\sum_{\sigma\in[r]^m}\operatorname{perm}(U_\sigma)\operatorname{perm}(V_\sigma).
\tag{4}
$$

证明只用了分配律及永久式的定义。非负性保证每个加数非负，因此

$$
C>0\iff
\exists\sigma:\operatorname{perm}(U_\sigma)>0
\ \text{且}\ \operatorname{perm}(V_\sigma)>0.
\tag{5}
$$

在共同空间 $\mathcal H=\mathbb C^{[r]^m}$ 上定义对角投影

$$
P_y|\sigma\rangle
=\mathbf1_{\operatorname{perm}(U_\sigma)>0}|\sigma\rangle,
\quad
P_z|\sigma\rangle
=\mathbf1_{\operatorname{perm}(V_\sigma)>0}|\sigma\rangle.
$$

那么

$$
C>0\iff\operatorname{tr}(P_yP_z)>0.
\tag{6}
$$

这里永久式**正性**只需判定相应支持图有无完美匹配，不能把这句话误读为精确计算永久式也已变容易。更精确的加权等式是 $C=\operatorname{tr}(D_yD_z)$，其中 $D_y(\sigma)=\operatorname{perm}(U_\sigma)$，$D_z$ 同理。

这已经构造出一个正确的共同载体，维数是 $r^m$。尚未构造的是：保持同一 $\sigma$ 相关性且成本足够小的压缩、以及相应混合迹的低成本计算或全体来源统一估计。

### 4.2 四维反例：完美 frame 仍不能保证同步

取

$$
Q_1=y_1z_1+y_2z_2,\qquad
Q_2=y_1z_2+y_2z_1.
$$

按每项的第一/第二个单项式，以 $00,01,10,11$ 为共同选择顺序。只有 $01,10$ 使用互异的两个 $y$；只有 $00,11$ 使用互异的两个 $z$。因此

$$
P_y=\operatorname{diag}(0,1,1,0),\qquad
P_z=\operatorname{diag}(1,0,0,1).
$$

于是

$$
P_y+P_z=I_4,\qquad
\frac{(\operatorname{tr}(P_y+P_z))^2}
{\operatorname{tr}((P_y+P_z)^2)}=4,
\qquad
\operatorname{tr}(P_yP_z)=0.
\tag{7}
$$

可以取 $B_y$、$B_z$ 为两个像空间到 $\mathcal H$ 的等距嵌入；那么 $Q=B_yB_y^*+B_zB_z^*=I_4$，完全满足理想 frame 覆盖，满多线性系数却为零。

这直接定位了迁移缺口：**RH 的 frame 步骤控制张成，而 (5) 要求交集。** 共同载体是必要条件，但仅有一个共同载体及完美二阶矩仍不足够。需要的是与所求同步事件匹配的产品或混合矩。

### 4.3 下一条真正需要的估计

在 $r=2$ 时，将共同选择写成 Boolean 立方体上的 $\sigma$，置
$a(\sigma)=\mathbf1_{P_y(\sigma)=1}$、$b(\sigma)=\mathbf1_{P_z(\sigma)=1}$。Walsh 展开给出恒等式

$$
2^{-m}\operatorname{tr}(P_yP_z)
=\mathbb E[ab]
=\mathbb E[a]\mathbb E[b]
 +\sum_{\varnothing\ne S\subseteq[m]}\widehat a(S)\widehat b(S).
\tag{8}
$$

上例是

$$
a=(1-\chi_{\{1,2\}})/2,\qquad
b=(1+\chi_{\{1,2\}})/2.
$$

常数项的 $1/4$ 被同一个二阶角色上的 $-1/4$ 精确抵消。即使原始系数全非负，换到谱表示以后也不能丢掉符号相关性。

一个具体可研究的提升是：在一个明确受限、但允许共享选择的输入类中，证明非平凡混合 Fourier 项的总负贡献严格小于 $\mathbb E[a]\mathbb E[b]$，并给出该证明或所需统计量的完整构造成本。公式 (8) 是精确目标，不是已证明的普遍估计。对所有一般输入期待这样的统一正下界显然不成立，因为上例就是无解输入。若做判定算法，则必须可靠地区分实际抵消与不抵消，而不是预先假设后者。

与 RH 的对应现在可以写得很清楚：它有进入共同 $H$ 的 $B_w$、正确的配对识别及混合 Gram 块定理；我们有共同选择 $\sigma$ 的显式载体和正确读出 (6)，但尚无能够避免指数枚举的同步混合矩闭包。把 (2) 再磨得更尖，不能自动补上 (6)。

## 5. 另一次最小 lift：Boolean 有限差分的精确边界

### 5.1 忠实幺代数 lift 的维数定理

令 $K$ 是任意域，

$$
A_n=K[x_1,\ldots,x_n]/(x_1^2-x_1,\ldots,x_n^2-x_n).
$$

**命题。** 对任意有限维 $K$ 空间 $V$ 及幺 $K$-代数同态
$\Phi:A_n\to\operatorname{End}_K(V)$，存在直和分解

$$
V=\bigoplus_{a\in\{0,1\}^n}V_a,
\qquad \Phi(f)|_{V_a}=f(a)I_{V_a}.
\tag{9}
$$

若 $\Phi$ 忠实，则 $\dim V\ge2^n$。甚至只要求它不把任何 minterm 消成零，结论也一样。

**证明。** 定义

$$
e_a=\prod_{i:a_i=1}x_i\prod_{i:a_i=0}(1-x_i).
$$

这些元素满足 $e_a^2=e_a$、$e_ae_b=0$（$a\ne b$）、$\sum_ae_a=1$，并有 $f=\sum_af(a)e_a$。于是 $\Phi(e_a)$ 为两两乘积为零的幂等算子，和为 $I$。令 $V_a=\operatorname{im}\Phi(e_a)$，便得到 (9)。忠实性或 minterm 不消失条件要求每个 $V_a\ne0$，故维数至少为 $2^n$。证毕。

这不是新发现的表示论，也不是 P≠NP 的证明。它把所排除的要求写全了：**固定输入长度、统一承载整个 Boolean 代数、保加法和乘法的幺同态、忠实、低维**不能同时成立。针对单一函数的非忠实表示、依赖上下文的表示、只保留部分操作的编码，以及指数维但短符号描述的算子，均不被此定理排除。每个 $e_a$ 本身只有 $O(n)$ 的表达式，因此不能以“只保留小电路输入”为由，在统一代数同态中删掉这些 minterm。

### 5.2 一个真的保乘法的有限差分 lift

对一个变量，写 $f_0=f|_{x_i=0}$、$f_1=f|_{x_i=1}$，定义

$$
J_i(f)=
\begin{pmatrix}f_0&f_1-f_0\\0&f_1\end{pmatrix}.
\tag{10}
$$

设 $S=\begin{pmatrix}1&1\\0&1\end{pmatrix}$，直接相乘得

$$
J_i(f)=S\operatorname{diag}(f_0,f_1)S^{-1}.
\tag{11}
$$

所以 $J_i(fg)=J_i(f)J_i(g)$，也保加法和单位。有限差分的乘积律恰好由上三角非对角项实现。迭代所有变量得到

$$
J_{[n]}(f)=S^{\otimes n}
\operatorname{diag}_{a\in\{0,1\}^n}(f(a))
(S^{-1})^{\otimes n}.
\tag{12}
$$

它是一个合法的 lift，但其谱仍然只是全部 Boolean 取值。对 $0/1$ 值函数，在特征零下 $\operatorname{tr}J_{[n]}(f)=\#\{a:f(a)=1\}$，而任意特征下秩均为真值非零的点数。作为符号算子，它可以很短；读取秩或迹的代价并没有因此消失。

例如 AND 的该算子秩为 1，常数 1 的秩为 $2^n$，而两者都有很小电路。因此，无论“秩很大”还是“有一个保乘法的 lift”，都尚未给出通用复杂性证书。这与本轮 (4)–(8) 的结论一致：需要把共享选择的实际读出成本纳入模型。

## 6. 对主目标的工作排序

本轮应该保留 RH 材料真正给出的数学指引：所有局部收益进入同一对象；核对所控统计量与最终目标一致；优化重复使用时的损失。下一步在本项目的优先级是：

1. 在非负双线性因子模型中保留共同选择 $\sigma$，完成 rank-one 与 rank-two 边界的精确判定复杂性分析。
2. 对允许共享的受限来源模型，寻找能控制 (8) 的混合统计量，并明确它对所有允许实现的构造成本。仅有各边缘 matching、各割秩或完美 frame 已被 (7) 排除。
3. 若提出“类似 theta chain”的新表示，先用 (9)–(12) 判断它是否只是完整真值表的换基，再核算每层状态、共享输入、读出和误差；不能只核算局部恒等式的长度。

这些结论把一个模糊的跨领域类比推进成了可计算的选择空间、具体的混合迹和一个最小反例。它们仍是通往 P vs NP 的路线分析，不是该主目标的突破证明。

## 7. 来源索引与可复现身份

- **R1** — Levent Alpöge，原始声明，2026-11-20，pp.1、3–4：<https://alpo.ge/remark.pdf>。网页检索引用：`turn422379015view2`，同源早先引用 `turn119865450view0`。本轮下载 SHA-256：`3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d`。
- **R2** — Andrew Sutherland，MIT 核验页，更新至 2026-11-24 05:25 UTC：<https://math.mit.edu/~drew/grh/>。引用：`turn226818985view0`。正文应把这些运行结果明确归于其记录。
- **R3** — 本轮实读核验日志：<https://math.mit.edu/~drew/grh/audit.log>（`turn826489649view0`）；<https://math.mit.edu/~drew/grh/con-leche-compare.log>（`turn826489649view1`）；<https://math.mit.edu/~drew/grh/lean-paranoid-kernel.log>（`turn826489649view2`）。
- **R4** — Michael Rubinstein，指南及范围说明：<https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/>（`turn226818985view1`）。v2 PDF：<https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf>（`turn140721014view1`）；正文定向部分 I.7–I.9、II.4.3、II.6、III.8、III.11。PDF SHA-256：`b49de5037af55c6df66843db710332a358c4eb1d2799581c673cd2ea17e8ea40`。TeX SHA-256：`e0f49211daeb4156c80f912469c601091f7863418c7b93bea237bae90a9c0500`。
- **R5** — 原始 Lean 固定版本：<https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005>。核心选读路径：`src/Formalism/HarderNarasimhan/StatementFrameF.lean`（SHA-256 `ae794a2e9121b5baf91c46205565433073067ec464c3c341a8fc03dfbb06b2ea`）；`src/Formalism/CorankShare/StatementFR.lean`（SHA-256 `6a58077587c041d78925f57d3a6902e50dcc8ed42fccdc2327aff1e8205fd168`）。这两份通过 raw 下载实际阅读，网页提取器未成功，故没有把失败的网页 ref 当内容引文。
- **R6** — 原入口：<https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean>（`turn422379015view1`）。独立 Mathlib 定义：<https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/RiemannZeta.lean>。本轮下载的后者 SHA-256：`db9f37f08bcce379c502549f604c0e98bf4a39b3a3440606861bbac847f2a1a9`。

引用备注：上面的网页 ref 是本轮检索收据，供主报告定位来源；正式 Markdown/GitHub 阅读以 URL 和固定提交为准。作者及核验者的工作归属于各自作者。本文证明的 (4)–(12) 不主张全球首创；半单表示、系数展开、frame 有效秩和 Walsh Parseval 都是标准数学，新的工作在于把它们放入本项目的精确接口并给出可检验的失效点。

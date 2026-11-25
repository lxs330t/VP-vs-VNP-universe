# Grassmann 来源证书的 apolar 识别与文献归属

日期：2026-11-25。对象：EXPANDED_SOURCE_CERTIFICATE.md 附录 A 的逐行线性共享通道强化。本次为定向核查，不是穷尽的全球优先权检索。

## 1. 结论先行

**附录中的代数就是 generic determinant 的 apolar algebra，在分级上需把 Grassmann 总次数 $2q$ 记成次数 $q$。** 其 Hilbert 函数 $\binom dq^2$ 和长度 $\binom{2d}{d}$ 都是已有结果，不能作为本项目新代数或新维数公式发表。Shafiei 的原文已明确给出两式与完整生成元；Brand 后来直接研究外代数、minor 空间和 apolar 方法之间的联系。[S1–S3]

本轮界
$$
\operatorname{rank}\Phi_\Pi(\pi_\Pi F)
\le 2^k\binom{2d}{d}
$$
的合适归属是：**利用已知 determinant apolar algebra 的长度，控制一个既有三行块秩证书在逐行局部低秩扰动下的统一读取成本。** 本轮具体推导的部分是模型到该代数的逐系数表示，以及它与三行块因子分解的结合。Shafiei 的 Waring/cactus rank 结果本身没有陈述这个 permanent 来源项数与扰动秩的联合公式。

本次未找到相同的“任意复权、逐行线性低秩扰动、来源求和、permanent 支持投影、border/全系数误差”定理。找到了 signed determinant sums 的直接近邻，须在相关工作中保留：Pant–Singh 的 Theorem 1.2 已对只改变条目符号的 determinant sums 给出指数项数下界，其假设比这里狭窄，常数也不同。[S4]

## 2. 精确同构，而非只有维数相似

写
$$
S=\mathbb C[t_{ij}:1\le i,j\le d],\qquad
\mathcal A_{\det_d}=S/\operatorname{Ann}(\det_d),
$$
其中 $t_{ij}$ 按 $\partial/\partial x_{ij}$ 作用。令
$$
\mathcal B_d=\bigoplus_{q=0}^d
\operatorname{span}\{\alpha_I\beta_J:|I|=|J|=q\}
\subseteq\Lambda(\alpha_1,\ldots,\alpha_d,\beta_1,\ldots,\beta_d)
$$
并赋 $\deg(\alpha_I\beta_J)=q$。

### 命题

映射
$$
\boxed{\varphi:t_{ij}\longmapsto\alpha_i\beta_j}
\tag{2.1}
$$
诱导分级交换代数同构
$$
\boxed{\mathcal A_{\det_d}\simeq\mathcal B_d.}
\tag{2.2}
$$

**证明。** 所有 $\alpha_i\beta_j$ 都是偶次元，彼此交换。每个平衡单项式均为这些元之积，差至多一个符号，所以映射满射。Shafiei Theorem 2.12 给出的 apolar ideal 由以下二次关系生成：
$$
t_{ij}^2,\quad
t_{ij}t_{i\ell},\quad
t_{ij}t_{kj},\quad
t_{ij}t_{k\ell}+t_{i\ell}t_{kj}
\quad(i\ne k,\ j\ne\ell).
\tag{2.3}
$$
前三类在外代数中因重复生成元而为零；最后一类的像是
$$
-\alpha_i\alpha_k\beta_j\beta_\ell
-\alpha_i\alpha_k\beta_\ell\beta_j=0.
$$
所以映射通过 $\mathcal A_{\det_d}$。Shafiei §2.1 的式 (5)、(6) 给
$$
\dim(\mathcal A_{\det_d})_q=\binom dq^2,\qquad
\dim\mathcal A_{\det_d}=\binom{2d}{d},
\tag{2.4}
$$
与 $\mathcal B_d$ 相同，满射因此是同构。证毕。[S1]

也可把 $\mathcal B_d$ 看成两个外代数张量积的对角子代数。若张量积采用普通乘法，和“所有 $\alpha,\beta$ 共同反对易”的记号之间要在次数 $q$ 乘上 $(-1)^{q(q-1)/2}$。这只是符号约定，不产生不同的代数。

需要区分两个容易混淆的对象：

- 它不是整个偶外代数；平衡条件 $|I|=|J|$ 是长度从 $2^{2d-1}$ 降到 $\binom{2d}{d}$ 的原因（$d\ge1$）。
- permanent 的 apolar algebra 也有完全相同的 Hilbert 函数，但其交叉二次生成元是减号。相同 Hilbert 函数本身不提供 determinant/permanent 分离；本轮证书还使用乘法中的符号结构与特定 $\Phi_\Pi$。[S1, S2]

## 3. 附录的读取泛函也有准确的 apolar 解释

附录定义
$$
\ell_d(\alpha_I\beta_J)
=(-1)^{q(q-1)/2}\mathbf1_{I=J},\qquad |I|=|J|=q.
$$
通过 (2.1)，它等于
$$
\boxed{
\ell_d(\varphi(P))
=\left.P(\partial)\det(I_d+X)\right|_{X=0}.
}
\tag{3.1}
$$

**核对。** 两边都是 $P$ 的线性泛函，只需检查单项式。重复某个行或列指标时两边都为零。无重复时，将行、列指标分别整理为集合 $I,J$：右侧对 complementary minor 在 $I_d$ 处求值，只有 $I=J$ 时非零；左侧整理所有 $\alpha$ 到 $\beta$ 前的符号和 $\ell_d$ 中的符号正好相消，留下同一个匹配排列符号。

等价的生成函数写法是
$$
\boxed{
\ell_d\!\left(\exp\!\sum_{i,j}x_{ij}\alpha_i\beta_j\right)
=\det(I_d+X).
}
\tag{3.2}
$$
指数在幂零代数中自动截断。式 (3.1) 对标准 apolar algebra 良定义，因为常系数微分与平移交换，$\operatorname{Ann}(\det(X))=\operatorname{Ann}(\det(I+X))$。这里 (3.1)–(3.2) 是本次针对附录符号所作的直接核对；不据此主张新的 apolar 原理。

### 一个实际有用的补充：该读取的乘法配对非退化

定义
$$
H_{\ell_d}(a,b)=\ell_d(ab),\qquad a,b\in\mathcal B_d.
$$
则
$$
\boxed{\operatorname{rank}H_{\ell_d}=\binom{2d}{d}.}
\tag{3.3}
$$

**证明。** 给定非零 $a$，取其最低非零次数 $q$ 的分量 $a_q$。选择 $a_q$ 中一个非零系数对应的基向量 $\alpha_I\beta_J$，令 $b=\alpha_{I^c}\beta_{J^c}$。在 $a_qb$ 的最高次数部分，只有这一对基向量能够存活：另一基向量若与 $I^c,J^c$ 分别不相交，且仍各有 $q$ 个指标，就必须是 $I,J$ 本身。高于 $q$ 的分量乘 $b$ 均为零。因此 $\ell_d(ab)$ 是所选非零系数乘非零符号。故配对无左核；有限维下即非退化。证毕。

这个结论阻止一个看似诱人的过度压缩：虽然 $\ell_d$ 在选定基底上只对 $I=J$ 的 $2^d$ 个位置非零，配对 $\ell_d(ab)$ 的秩仍为 $\binom{2d}{d}$。若希望对**任意**代数元素的乘积用 $h$ 项分离双线性形式
$$
\ell_d(ab)=\sum_{\nu=1}^h f_\nu(a)g_\nu(b),
$$
则必有 $h\ge\binom{2d}{d}$。所以附录因子分解引理的一般“取一次读取泛函”预算不能仅靠泛函的支撑稀疏性降到 $2^d$。具体来源中 $P,Q$ 的条目若落在特殊更小子空间，仍可能改进；(3.3) 没有排除这种针对来源的改进。

## 4. $2^k\binom{2d}{d}$ 的准确构成与应归属的部分

附录证明可拆成下列独立环节：

| 环节 | 数学内容 | 归属判断 |
|---|---|---|
| 共享通道的载体 | $\mathcal B_d\simeq\mathcal A_{\det_d}$，长 $\binom{2d}{d}$ | 已知 determinant apolar algebra；应引 Shafiei |
| 外代数与 apolar/minor 方法的联系 | 两个外代数的对角结构、minor/偏导空间 | 已有直接研究；应引 Brand 2022 |
| 本来源的系数编码 | $\pi_nF=\ell_d(\det((W+Z)\odot X))$ | 本附录对逐行局部来源的具体等价；Cauchy–Binet/Wick 是已有工具 |
| 三行块秩预算 | 每块在该交换代数上有内维 2 的真实因子分解 | 本项目既有 $\Phi$ 的延伸，需给出单位元/零权重论证 |
| 一次读取 | 内维 $s$ 的代数因子分解变成复数内维至多 $s\dim\mathcal B_d$ | 初等有限维线性代数，不是新 apolar 下界定理 |
| 目标比较 | permanent 的证书秩 $3^k$；秩次可加性、闭性、误差谱 | 与本项目具体证书结合，得到联合参数公式 |

Shafiei 的工作提供的是代数及其 Waring/cactus rank 应用；它不单独给出逐行低秩扰动来源的 $\Phi$ 秩界。反过来，本附录也不需要宣称新的 Waring rank 或 apolar length 下界。最稳妥的表述是：

> 利用 determinant 的已知 apolar algebra 作为共享通道载体，我们将三行块证书扩展到逐行线性低秩扰动。代数长度只在全局读取时支付一次，得到每个来源 $2^k\binom{2d}{d}$ 的证书秩预算。

不要从这个形式推断代数具有给定长度的互异点求值分解或 smoothability；附录只用了有限代数上的因子分解及一个线性泛函，不需要上述额外性质。

## 5. 直接文献近邻及其没有覆盖的假设

### 5.1 Shafiei 与 Alper–Rowlands：已知代数，不是同一来源下界

Shafiei 原文 §2.1、Theorems 2.12–2.13 完全覆盖代数长度、Hilbert 函数及 determinant/permanent 两套二次生成元。Alper–Rowlands 的 Theorem 2.2 再次明确列出这些生成元；其研究重点是 syzygies，而非 weighted determinant sums 的低秩扰动成本。[S1, S2]

### 5.2 Brand：已有明确的 exterior/apolar 桥

Brand 2022 的论文引言及 Theorem 5.1、Corollary 5.5 对外代数子代数、minor 空间及 determinant 的 apolar 代数建立同构/商关系。对于其一般线性矩阵，商可能真地缩小；我们这里使用所有 $d^2$ 个独立矩阵坐标，(2.1)–(2.4) 给出严格同构。这是“generic matrix”和一般线性矩阵专门化之间的差异，不是对 Brand 结论的矛盾。[S3]

核查程度：已读出版平台公开的摘要、引言及定理摘录，并用机构主页核对书目信息；未取得全部付费正文。本文的同构证明不依赖未读正文。

### 5.3 Pant–Singh：signed determinant sums 的指数下界

Pant–Singh, arXiv:2605.21077v3, Theorem 1.2 研究
$$
\operatorname{per}_n(X)=\sum_{t=1}^r c_t\det(S_t\odot X),
\quad S_t\in\{\pm1\}^{n\times n},\quad c_t\in\mathbb R,
$$
证明 $r\ge\lceil(8/3)^{\lfloor n/3\rfloor}\rceil$。[S4]

这是指数 determinant-sum 下界的直接先例，不能省略。但它的条目变换只允许符号翻转，没有本附录的复数任意权矩阵和 $U(X)V$。它的结论不能仅通过扩大来源类而保持有效，更没有直接给出这里的通道参数因子 $\binom{2d}{d}$。

### 5.4 read-$k$ 等模型

Hrubeš–Joglekar 2025 的参数是变量在 determinant 矩阵中的出现次数，不是多个来源共享扰动通道的维数。主报告已经区分了这些参数。该论文及其所引 rank-one determinantal-expression 工作提供重要近邻，但不能只凭名字中的“rank”认定为本附录定理。[S5]

## 6. 本次核查支持的发表定位

可以明确断言：

1. 代数 $\mathcal B_d$ 及其长度不是新的；应直接称为 determinant apolar algebra 的平衡 Grassmann 实现。
2. exterior/apolar 的方法联系已有专门文献，不宜称为首次统一费米表示与 apolarity。
3. 新统一来源秩界需要的是具体模型嵌入、共同系数映射和只支付一次读取预算。已查先例没有直接陈述这一整组假设及公式。
4. 当前可将其发布为“已知代数上的一个具体来源稳定性推论/候选新结果，附完整证明和核验”，暂不声称全球首创。

本轮定向查询包括 determinant apolar exterior algebra、weighted/signed determinant sums、permanent low-rank perturbation、read-once determinant sums。搜索未命中同一公式只说明本轮没有定位到它，不构成不存在先例的证明。

## 一手来源与可复核定位

[S1] Masoumeh Sepideh Shafiei, *Apolarity for determinants and permanents of generic matrices*. arXiv:1212.0515，§2.1 式 (5)、(6)，Theorems 2.12–2.13；期刊 DOI 10.1216/JCA-2015-7-1-89。  
[arXiv 页面](https://arxiv.org/abs/1212.0515) · [原文 PDF](https://arxiv.org/pdf/1212.0515) · [DOI](https://doi.org/10.1216/JCA-2015-7-1-89)

[S2] Jarod Alper and Rowan Rowlands, *Syzygies of the apolar ideals of the determinant and permanent*, arXiv:1709.09286，Lemma 2.1、Theorem 2.2。  
[作者保存的原文](https://sites.math.washington.edu/~jarod/papers/apolarity.pdf) · [arXiv](https://arxiv.org/abs/1709.09286)

[S3] Cornelius Brand, *A note on algebraic techniques for subgraph detection*, Information Processing Letters 176 (2022), article 106242. DOI 10.1016/j.ipl.2021.106242，Theorem 5.1、Corollary 5.5。  
[出版平台](https://www.sciencedirect.com/science/article/abs/pii/S0020019021001575) · [TU Wien 机构记录及作者摘要](https://repositum.tuwien.at/handle/20.500.12708/142158?mode=full)

[S4] Priyanshu Pant and Ranveer Singh, *Exponential Lower Bounds for the Pfaffian Number of Graphs*, arXiv:2605.21077v3，Theorem 1.2。  
[arXiv](https://arxiv.org/abs/2605.21077) · [原文 PDF](https://arxiv.org/pdf/2605.21077)

[S5] Pavel Hrubeš and Pushkar S. Joglekar, *On Read-k Projections of the Determinant*, STACS 2025, article 53。  
[原文 HTML](https://drops.dagstuhl.de/storage/00lipics/lipics-vol327-stacs2025/html/LIPIcs.STACS.2025.53/LIPIcs.STACS.2025.53.html)

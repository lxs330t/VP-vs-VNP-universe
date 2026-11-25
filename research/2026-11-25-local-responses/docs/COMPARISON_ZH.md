# O+A 的外部下界与我们的局部响应方法：历史诊断、组合推论与下一步

2026-11-25 · 研究比较与可复核推论 · 工作稿

## 1. 本轮的判断

这项整理有明确的数学价值。旧研究已经建立了一组可复用的成本传输接口：一般电路与正则三次驻值模型、联合 jet 的生成与恢复、图同态张量到 rook 多项式的归约，以及共享来源与相容流的精确计算语义。新的外部下界能够为这些接口提供当时缺少的目标端困难性，进而得到局部响应、秩压缩和非线性辅助资源的结论。

这份材料应定位为**外部定理的机制比较、历史证明缺口的审计，以及有完整假设和证明的资源推论**。本项目不把 O+A 的证明归为自己的结果，也不将未完成的旧命题追认成早已证明。

**11 月 25 日查新后的定位修正。** 新版 OpenAI H 的 Theorem 4.1 已给出 fixed-grid、增长 alphabet 的下界，经标准 Clique 兼容图投影即可直接推出 $\mathrm{VFPT}_{\mathbb C}\subsetneq\mathrm{VW}[1]_{\mathbb C}$，无需经过本项目的 clone/rook 归约。二分 matching/rook 多项式在 fpt-c-reductions 下的 VW[1] 完备性也已有文献；其完备性、参数分离和简单 padding 已能给出 $h(N)\to\infty$ 时非 VP 的定性结论。因此抽象类分离与该定性困难性不应承担本项目的主要新颖性。更具体的研究内容是统一数值下界、border 与全参数范围的核算，以及向局部完成、低秩压缩和辅助表示成本的传输；这些增量仍需逐条比较，不能据此宣布全球首次。[本次查新与归属审计](NOVELTY_AUDIT_20261125.md)

本轮重新取得 25 份历史归档，解出 1,079 个文件；其中包括 10 月 20 日 R01–R07 总包、R08，以及 10 月 30 日至 11 月 10 日的 23 份后续报告。另对照 11 月 24 日的 local-jets 文件和上一轮重构。重点逐项阅读定义、相关定理、决定性反例和最后的未闭合命题，未声称逐字重新验证全部约五百页历史推导。旧 handoff 本身已说明完整早期聊天记录未全部恢复；本轮不会补写不存在的逐字历史。归档、文件哈希及纳入范围见 [history/INDEX](../history/INDEX.md)。

### 必须先修正的一项归属

11 月 24 日那轮被我称作“新增”的 clone/falling-factorial 一致性归约，在 **11 月 4 日 Rook Log 的 Theorem 4.2** 中已经完整出现。两侧碰撞的加权 Möbius 展开及 treewidth 上界也已在旧稿中出现。昨天的工作应记作重新推导、边界模型核查及接入 OA 下界，不能记作这些归约的首次发现。[详细修正](../ERRATA.md)

## 2. 外部材料的版本和证明状态

O+A 在这里指 OpenAI 与 Anthropic 的 VP/VNP 相关预印本。版本不能混用：

| 来源 | 固定版本 | 本轮实际需要的内容 |
|---|---|---|
| Anthropic | 2026-11-23；提交 `11b6c7e…` | 共同谱价格；flat/contracting 两分支；任意常数及 border 的处理 |
| OpenAI 旧 S5 | 2026-11-23；提交 `e07100d…` | no-shortening/stretch 二分；昨天据此得到存在某个固定响应指数 A 的结论 |
| OpenAI G | 2026-11-24 原稿；2026-11-25 提交 `3344da5…` | 兼容 Euclidean tensor prices、mean-width selector、Zariski 闭性 |
| OpenAI H | 同一新提交 | 一般电路/ABP 的 mixed-cut 分解；binary-tree 的 $\mathrm{VP}\setminus\mathrm{VBP}$ 见证 |
| OpenAI C | 同一新提交 | 更强的 permanent/HC quantitative degree-component border 下界 |

G、H、C 的完整名称、固定链接、定理号与 PDF 哈希见 [SOURCES](../SOURCES.md)。这次的新版本使我们不必继续依赖旧 S5 中未知 stretch 指数来选择 A。

Anthropic README 明确说明原稿与 Lean 由 AI 完成、尚未经人类数学家检查。OpenAI 新版 scope 已扩大到有限维 Euclidean prices 和 exact arithmetic hierarchy，但仍将若干更强的定量 border 结论列为未形式化。本轮没有执行两方完整 Lean build、Comparator 或独立内核重放。因此下面将这些重大结果写成**外部预印本输入**，本轮承担的是模型对齐和后续推论的证明。[来源机制审计](OA_MECHANISMS.md)

## 3. 为什么我们当时没证出来

### 3.1 第一条箭头做得多，第二条箭头没有完成

下界工作至少需要

$$
\text{任意小电路}\longrightarrow\text{某类低预算结构},
$$

以及

$$
\text{目标}\notin\text{所有这类低预算结构的集合或闭包}.
$$

我们的 normal forms、共同参数、正则三次势函数、joint jets、共同来源，主要把第一条和两边的成本对应做清楚了。第二条需要一个对全部合法实现有效、在目标上又足够大的量。当时最难的这部分仍未解决。

### 3.2 不能将三种不同障碍混成一个

| 障碍性质 | 历史实例 | 它告诉我们什么 |
|---|---|---|
| 已证明的能力上限 | R05 的 scalar-degree 机制最多输出 $O(N\log d)$；低阶测试饱和 | 继续改进该机制的常数不能得到超多项式下界 |
| 正确的等价重述 | coherent-state 成本、完整三次驻值成本、完整 jet 生成/恢复 | 获得可用字典，但若没有新不变量，最小化问题仍与一般电路同样难 |
| 量词或对象没有覆盖全部实现 | 某一个 lift 的 Hankel rank；某个候选的 Gram；某个前后配对的障碍 | 否定一个表示不等于否定所有低成本表示，必须允许共享、换基及最终抵消 |

R06/R07 的廉价二次幂、determinant-block products、对称 lift 等反例，正是在说明若干“大秩/大谱/大 syzygy 数”并不专属于困难目标。它们是有效的研究收获，不能被外部重大定理抹掉。[十月账本](RESEARCH_HISTORY_EARLY.md)

### 3.3 11 月 4 日以后，缺口已经能写得很具体

Rook Log 已经把困难性问题送到图张量。固定一个切分时，图的展开性给大 flattening rank；一般电路却允许每个求和项在不同切分上低秩。对每个割分别证明大秩，不足以排除这些项的混合与抵消。

一个小例子即可看到量词差别：四方张量 $A=E_{12}(q)\otimes E_{34}(q)$ 在 $12|34$ 上 rank 一，$B=E_{13}(q)\otimes E_{24}(q)$ 在 $13|24$ 上 rank 一。把两者作为独立直和块嵌入同一格式后，$A+B$ 在全部三个平衡割上的 rank 都大，仍然只有两个随项改变切分的乘积项。对特定 expander 的下界还需要共同证书。

11 月 8–10 日的来源系统进一步把这个问题准确化。若一个前向来源族满足全部生成递推并达到目标终点，它已经给出同预算真实程序；可以重新计算后向来源，得到预算不增的相容完成。因此某个指定配对的 $\omega_j\ne0$，只能拒绝该配对，不能拒绝这套已成功的前向来源。

Source28 最后的未证命题是，对**所有**已经通过真类型生成条件的低预算来源，

$$
R<n^{c(\log k)^2}\quad\Longrightarrow\quad
p_{\rm leg}\notin A_E\ker B_E.
$$

候选核验、分离一个失败候选、控制核的维数或参数个数，都没有替代这个全称命题。[后期账本](RESEARCH_HISTORY_LATE.md)

## 4. O+A 真正补入了什么

共同价格机制同时做到四件事：在同一 terminal placement 上评价目标；对每个不同 cut 给低秩供给上界；用共同 selector 价格控制任意项之和；再将价格上界延至闭包。schematically，

$$
H\left(\sum_jT_j\right)
\le\max_jH(T_j)+W(P)\log\#\{j\}.
$$

一个 cut 内先把全部 rank-one 项合为 rank-R 张量，用两 hub 间的一个 R-valued label 共同供应。hub 可随 cut 移动，所有输出 terminals 始终相同。于是既享有低秩带来的供给节省，也没有遗漏求和与抵消的成本。

**困难的新输入是这种共同价格系统的存在性。** G 为此使用了谱几何、真实网络压缩、借线误差预算与终端对角论证；旧两方论文也有各自的收缩/加速分支。它不是将旧逐割秩换成一个简单加权平均，就自然出现的量。

### 为什么没有推翻我们 11 月 5 日的谱方法 no-go

旧目标是 edge-party 的 vertex-GHZ 张量：标签在顶点，变量组在边。新几何特化使用 vertex-party 的 edge-EPR 张量：标签在边，变量组在顶点。新价格还把 table indices 拆开，放到不同 half-edge terminals；跨这些站点的粗粒度 GL 变换不再免费。

旧 no-go 量化旧目标格式上的全部 universal spectral points，限制的是直接的目标/最坏平衡原子谱值比。仅“换一个谱点”或“换 placement”不能逃避它。新论证改变目标/分组，并对一个 cut 的共享 rank label 联合计费。incidence→rook 的归约传输一般电路复杂度，未保持旧 balanced-cut 分组。

所以新 rook 下界不会自动证明旧固定图族上的所有 $\beta$、label repair 或 $p_{\rm leg}$ 命题；旧 $d=\Theta(\log n),q=n$ 的参数窗也需要另做桥接。[模型对照](OA_MECHANISMS.md)

## 5. 组合后已经可以给出哪些结果

### 5.1 全方向响应的显式低阶困难性

定义 $R_{N,h}$ 为全部 h 匹配的加权和，则

$$
[z^h]\operatorname{PER}(J_N+zY)=(N-h)!R_{N,h}(Y).
$$

以新版 G 定理为前提，利用有界度 expander、two-hub 估计及历史 clone 归约，本轮得到对全部 $H_0\le h\le N/2$ 统一成立的界。令 $x=\log_2N$，

$$
\log_2\underline L(R_{N,h})
\ge cx\sqrt{\min\{h,x/\sqrt{\log x}\}}-Cx.
$$

因此在这个范围内，任何趋于无穷的响应阶数都带来超多项式下界；例如 $h=\lceil\log\log N\rceil$ 时已有 $N^{\Omega(\sqrt{\log\log N})}$ 下界。固定有界阶数则可以直接枚举，具有多项式电路。更定量地，

$$
\underline L(R_{N,\lceil\sqrt{\log_2N}\rceil})
\ge2^{\Omega((\log N)^{5/4})},
$$

以及更强的

$$
\underline L(R_{N,\lceil\log_2N\rceil})
\ge2^{\Omega((\log N)^{3/2}/(\log\log N)^{1/4})}.
$$

关键参数改善是共同 selector 的价格只有 $O(d\sqrt{\log d})$，因此 wire label 长度只需 $m\ge C d\sqrt{\log d}$。这取代了昨天的较粗 $m\ge Cd^2$ 门槛，也取消了响应指数 A 的纯存在性限制。[完整证明](LOCAL_JET_THEOREM.md)

这里困难的是全部独立方向的联合响应。固定一条数值方向时，某阶系数仅为一个域常数；固定一个小子块时，也不能承载相同的行列选择结构。

### 5.2 低秩方向为何可算，以及保响应压缩需要多少秩

若 $Y=UV^{\mathsf T}$，占据数公式为

$$
R_{N,h}(UV^{\mathsf T})=
\sum_{|\alpha|=h}\alpha!\,a_\alpha(U)a_\alpha(V),
\quad
a_\alpha(U)=[t^\alpha]\prod_i(1+U_i\cdot t).
$$

全部 degree 至 h 的状态数恰为 $B(h,r)=\binom{h+r}{r}$。本轮进一步证明：若多项式矩阵族 $P(x)$ 条目次数至多 $\delta$、generic rank 至多 r、描述成本 T（计实际使用的输入参数），不必预先提供因子坐标，也有

$$
L(R_{N,h}(P(x)))
\le C(\delta h+1)^2
\left(T+Nr\binom{h+r}{r}+1\right).
$$

在一个非奇异常数 pivot 点沿参数空间展开，截断逆矩阵，再在截断环内运行占据数递推，即得对所有参数成立的多项式算法。固定秩永久式算法在文献中早已有之，本轮不主张这一背景的首次性；新的用途是与局部阶数和增长秩的预算一起核算。[证明、文献与核验](RANK_RESOURCES.md)

与困难性结合后，若一个压缩模型使用多项式成本预处理、次数多项式有界的低秩矩阵族、poly(N) 次阶数至多 H 的 rook 响应及多项式解码，并精确或在 formal border 中恢复全部 $R_{N,H}$，则必须满足

$$
\log_2\binom{H+r}{r}\ge
\log_2\underline L(R_{N,H})-O(\log N).
$$

当 $H=\lceil\sqrt{\log_2N}\rceil$，这给出

$$
r\ge2^{\Omega((\log N)^{3/4})}.
$$

统一阶数界还给出 $H\to\infty$ 且 $H\le x/\sqrt{\log x}$ 时 $\log_2r\ge\Omega(x/\sqrt H)$；在 $H\asymp\log\log N$ 时，所需秩至少为 $2^{\Omega(\log N/\sqrt{\log\log N})}$。这些都是同一个明确压缩模型的必要条件。

这是一个有明确预处理和解码预算的压缩障碍。它没有断言每个高秩输入都难，也不自动约束只保留某些态或某些可观测量的近似压缩。

### 5.3 任意局部完成也需要很多三次辅助变量

这一条直接接回我们最早的非线性系统问题。设任意多项式 P 在 $J_N$ 的第 h 阶全方向响应等于永久式，但它的三次驻值表示只要求在原点正则。不能未经证明就把这个实现平移到 $J_N$，因为那里可能没有有限驻点。

本轮通过固定原不可约驻点分支、沿目标中心的泛直线抬升、Puiseux 换参和有限 h 阶递推，证明

$$
\underline L([z^h]P(a+zU))
\le C(n_{\rm var}+M+1)^4(h+1)^2.
$$

它不依赖 $\deg P$，也不要求中心 a 正则。M 是全部辅助变量数，结论在允许 Laurent 常数的非一致 border 模型中成立。

所以匹配永久式局部响应的任何完整多项式完成，都满足

$$
\underline L(R_{N,h})\le C'(N^2+M+1)^4(h+1)^2.
$$

结合上一节的 h 为对数阶的下界，M 同样必须超多项式。完整多项式值这一假设必须保留；它不能直接推广到任意无限形式临界值。[奇异中心传输证明](SINGULAR_CENTER_TRANSFER.md)

### 5.4 易计算多项式也有不可消去的非线性方向

取新版 H 的二叉树 family $F_n=B_{n,\lfloor\log_2(2n)\rfloor}$。它有 $O(n^4)$ 门的一般电路，外部定理却给

$$
\underline{\operatorname{ABP}}(F_n)\ge n^{\Omega(\sqrt{\log\log n})}.
$$

R08 的旧重构定理说，若完整三次驻值表示有 M 个辅助变量，其中纯辅助三次项只使用 r 个本质方向，则

$$
\operatorname{ABP}(P)\le C(N+M+1)^{14}\binom{2r+3}{r}^{12}.
$$

比较两式，对于每个固定的 $M\le n^C$ 预算，得

$$
r\ge\Omega(\log n\sqrt{\log\log n}).
$$

这个结论在一个仍属于 VP 的显式 family 上区分“总量可控的三次表示”和“只有对数多个非线性方向的表示”。它为旧方法赋予了比单纯门数更多的资源解释。[详细重构与推论](NONLINEAR_AUXILIARIES.md)

### 5.5 参数化代数复杂性中的严格分离

统一阶数界还给出一条直接对应复杂性类的推论。不存在任意有限值函数 f 和固定常数 B，使

$$
\underline L(R_{N,h})\le f(h)N^B
$$

对所有 N、h 成立。证明需要先固定一个足够大的整数 h，使 $c\sqrt h-C>B+1$，再让 N 趋于无穷。统一界最终给出 $\underline L(R_{N,h})>N^{B+1}$，而 $f(h)$ 此时只是常数。仅用一条 $h=\operatorname{polylog}N$ 曲线上的下界，不能完成这一步。

另一方面，令 $E=[N]^2$，令 $\mathcal C$ 为同一行或同一列中的格子冲突对。定义

$$
g_N(Y,b)=\prod_{e\in E}(1-b_e+b_eY_e)
\prod_{\{e,f\}\in\mathcal C}(1-b_eb_f).
$$

对 Boolean b 按重量 h 求和，恰好得到 $R_{N,h}$。验证多项式 $g_N$ 有 $N^3$ 个因子，全部接到同一个无界扇入乘法门，其余门为二输入门。因此它有多项式大小、常数深度和 weft 至多 1，直接符合 Bläser–Engels (2019) 的 Definition 4.15。

于是无条件有 $(R_{N,h})\in\mathrm{VW}[1]_{\mathbb C}$；结合以 G 为前提的统一下界，得到

$$
\boxed{\mathrm{VFPT}_{\mathbb C}\subsetneq\mathrm{VW}[1]_{\mathbb C}.}
$$

这回应了旧 Eta 报告已经提出、但当时仍作为条件假设的参数化代数分离问题。上述证明覆盖标准非一致 VFPT 中任意增长、甚至不可计算的参数函数 f，可以保留为从本包统一 rook 下界出发的一条自包含推论。[定义与完整证明](PARAMETERIZED_SEPARATION.md)

**其归属需要按本次查新结果修正。** 二分 matching/rook 多项式在 fpt-c-reductions 下的 VW[1] 完备性已有 Bläser–Engels (2019) 全文 Lemmas 8.6–8.7，以及 Curticapean (2021) Theorem 4(2) 的明确依据。这里的单一大乘积门构造用于核对当前模型下的 membership，不是首次建立该复杂度归属。

抽象类分离也有一条更短的外部直接路线。H Theorem 4.1 对 $r\times r$ 网格 state sum 给出 $q^{\Omega(\sqrt r)}$ 下界。把每个顶点的 table entries 作为候选点，按共享边标签相容建立兼容图，就得到到 $\operatorname{Clique}_{M,r^2}$ 的普通投影，其中 $M\le r^2q^4$。若 Clique 有 $f(k)M^B$ 上界，便会给网格 $f(r^2)r^{2B}q^{4B}$ 上界；先固定足够大的 r，再让 q 增长即矛盾。由此，H 的 fixed-grid 定量定理与标准 Clique membership 已足以推出分离，clone/rook 不是该抽象结论的必要环节。它应定位为外部 H 与既有参数化框架的短推论；本项目的后续研究重点是指定响应族的定量界及模型资源转移。[直接路线、既有完备性与新颖性边界](NOVELTY_AUDIT_20261125.md)

这个结论属于复数算术电路模型，不推出 Boolean FPT/W[1] 或计数类分离，也不据此认定全球文献首创性。

## 6. 思想上的收获与真正值得追的下一步

第一，研究对象应从某个输出的“大秩”，转为**产生全部相关响应所需的最小联合资源**。共享参数和抵消是资源模型的一部分，而不是证明中应排除的异常情况。共同价格之所以有效，在于它直接面对这种宽模型。

第二，表示定理可以先有价值，下界输入可以后来到达。R08 的非线性方向上界、Rook Log 的 clone 归约、任意完成的 jet 提取，都属于这种可复用接口。外部定理不会让这些工作失去意义；它使我们有机会把原先的条件命题变成有明确前提的实质推论。

第三，量子信息语言需要保持数学对应。$\binom{h+r-1}{h}$ 是 h 个玻色子占据 r 个模式的对称幂维数，截断所有阶得到 $\binom{h+r}{r}$。这是精确的状态计数解释；未经额外映射，r 仍是矩阵/代数方向的秩，不能直接改称密度矩阵秩、纠缠熵或环境维数。

建议将下一阶段分成三个有可检验终点的项目：

| 项目 | 下一条必须证明的命题 | 判断标准 |
|---|---|---|
| 定量局部响应与模型资源 | 将统一阶数界及其向局部完成、增长秩和辅助表示的传输整理为研究稿；逐条比对既有归约接 OA 后的直接预算 | 给出具体指数、formal border 范围和完整成本；明确哪些增量超出已有定性推论，不以抽象类分离承担主要新颖性 |
| 局部响应与压缩资源 | 更紧的 $h,r,N$ 上下界；或在限定操作下证明上述保响应压缩模型与一个实际降维模型等价 | 每步预处理、方向空间和解码成本都已计价；上下界使用同一模型 |
| 非线性辅助表示 | 对 binary-tree family 求最小 r 的更紧下界/匹配上界；或将共同价格拉回旧 $\Gamma$，构造显式低复杂度共同核见证 | 必须对全部允许表示成立，尊重 auxiliary GL 与稳定化；不能只审一个实现 |

若希望推进量子优势、物理模拟等更大的问题，下一条关键桥应是**稳定性**：构造可高效制备和测量的归一化输入族，并证明保留某类观测量到 $1/\operatorname{poly}(N)$ 精度足以恢复困难响应，而归约不把误差放大到不可用程度。当前 exact/formal-border 恒等式没有提供该桥。

因此现阶段不据此宣布 P≠NP、BQP≠BPP、QPCP 或某个物理模型的常数谱隙。可落实的进展已经是明确的代数资源命题；将它们接向这些问题，需要新的模型与误差定理。

## 7. 仓库组织与验证

本包已组织为可上传 GitHub 的研究仓库草稿：主页、比较报告、早晚两段历史账本、外部机制审计、四份主体推论证明与一份奇异中心引理、逐条声明表、修正记录、来源固定、历史源文件和核验脚本。

七组本轮选定的精确检查已运行并通过，覆盖 permanent/rook 系数、clone 插值、低秩占据公式、无因子低秩展开、R08 的有限 Lagrange 恢复，“目标中心没有有限驻点但完整值为多项式”的 Laurent 例子，以及 weft-1 加权和与匹配枚举的一致性。它们检查有限恒等式及实现细节；一般定理依靠文中证明，外部重大定理仍按外部输入处理。[复现说明](../REPRODUCIBILITY.md)

用户已指定本研究的 GitHub 目标为 **VP vs VNP universe**。当前连接账号为 `lxs330t`，尚未找到与该目标名称对应的精确仓库地址；目标正在定位中。内容已准备完成，下一步是定位其 owner/repo URL，并将材料提交到这个已指定的目标。[交付与上传说明](../PUBLISHING.md)

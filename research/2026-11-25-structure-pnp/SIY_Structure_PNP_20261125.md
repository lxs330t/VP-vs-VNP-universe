# 从交叉线到 P vs NP：结构层析与一轮独立探索

**日期：2026 年 11 月 25 日。** 本报告回应两项任务：把 SIY.Z 文章中可观察的研究方法提炼为可复用技能；将该方法与本项目的局部响应、张量表示和资源下界路线结合，实际检验通向 P vs NP 的若干桥梁。

## 1. 本轮结论与贡献范围

文章中最值得保留的研究动作，是把一个初等证明当成结构探针：先抓住能亲手计算的种子，再追问它在另一篇论文中如何被放大为几何、算法或下界。本轮确认了这条思路的价值，并完成了数项具体推导。**本轮没有证明 P=NP 或 P≠NP。** 得到的是可复用研究方法、若干严格的模型内结论，以及对本项目下一步所需桥梁的精确定位。

| 本轮产物 | 数学状态 | 归属与范围 |
|---|---|---|
| 从小证明找大结构技能 | 已写成可执行研究流程 | 受 SIY.Z 文章启发；加入我们自己的成本、反例与迁移检验 |
| 交叉分解的局部压缩率界 | 完整初等证明 | 本轮独立推导；不主张首创；只限制指定的分解证书 |
| 任意复权 determinant 和的指数下界 | 完整秩证书；精确及 border 版本 | 本轮独立推导，不依赖 O/A；符号权重版本已有更强先例，复权版本首创性未确认 |
| 普通交叉与费米交叉的符号差异 | 精确恒等式及四模检验 | 标准 matchgate / Gaussian 理论中的结构 |
| 交叉资源的指数 Gaussian 分解秩 | 已有文献定理的应用 | Wei 等与 Reardon-Smith 的 2026 年预印本已有明确结果 |
| Boolean 等价下有限阶局部响应的消去 | 完整构造与成本界 | 本轮重构；基于初等理想与 Hermite 插值，不主张首创 |
| 用有限差分维数替代 jets 的尝试 | 被线性大小 AND 电路反例否定 | 说明还必须控制共享计算和乘积结构 |
| permanent 的 Gaussian 生成与系数抽取 | 精确正向接口 | 标准生成函数恒等式；成本集中到读取目标系数 |

原始文章由用户提供，包含两张截图。我们未取得能够独立定位至 SIY.Z 的完整简化证明 PDF 或 Lean 工程。因此，本文核查截图中的公式与相关公开论文，不宣称验证了作者全部证明。Anthropic 的 VP/VNP 官方说明在本轮访问时仍标明其 AI 来源及尚无人类数学家检查证明；这里引用具体版本和具体数学接口，不以本报告替代全面认证。[S1–S4]

## 2. 把作者的研究动作提炼成技能

### 2.1 最有价值的六个动作

第一，把难结果删到最小非平凡证书。能够亲手重建一个局部公式、一次重连和一笔资源账，才知道困难究竟在哪里。简短证明提供的价值，是暴露承重结构。

第二，比较不同工作时，先去掉学科名称，比较对象、操作、保持量、成本和量词。两幅图相似是入口；两种操作在所有允许输入上遵循相同规律，才构成可迁移的机制。

第三，研究共同种子的可迭代闭包。一个局部恒等式是否能在全图中反复使用，系数、项数、端口次序和兼容性是否仍受控，往往比认出这个恒等式更重要。

第四，从最后的指数倒推参数平衡。看到平方根时，找出它来自维数增长、集中不等式、优化还是递推深度。保持其中一个参数不变、改变另一个，检验直觉能否预测新结果。

第五，把大问题压成一个真正能攻的最小提升。从目标倒推、从种子正推，定位第一条搬不动的箭头，给它完整输入、输出、量词和预算，并实际尝试证明或找反例。

第六，用便宜对象检验所谓困难性。一个易计算对象若也有高秩、大响应空间或非 Gaussian 性，就说明这些量首先测量某种表示成本。研究应进一步找出它们对一般计算何时有效。

技能的默认流程因此是：**最小证书 → 跨证明字典 → 可迭代结构 → 参数消元 → 最小提升 → 实际推导与反例。** 它与既有物理直觉技能、证明审计技能分工明确，重点负责发现跨工作的机制并推进提升；不会把一次文章分析包装为作者完整认知方式的复制。

技能已创建并安装：[从小证明找大结构](https://chatgpt.com/skills?skill_id=6b06b25d1a9881919f8fbabd48faad7b)。可用名称为 `lift-proof-structure`。已经用一个不提供预期答案的新任务进行了独立使用检验，实际得到了附录 A 的推导。

### 2.2 简单证明为何值得试更大的问题

一个成功的简化可能把多个技术步骤统一成一个可组合的操作。此时，值得尝试的推广不是任意更大的猜想，而是仍能表达在该操作语言中的问题。应问：更大问题多出了哪一种组合方式、量词或恢复成本？这些新增部分能否由同一结构控制？

这给出积极的研究筛选法：优先尝试既能解释已知结果、又能预测一个尚未展示变体的机制。若只能重复原文结论，解释力还有限；若能准确指出一个推广在哪里失效，也已经产生可积累的认识。

## 3. 从一条交叉恒等式到两个论文的共同机制

### 3.1 最小模型可以完整算清

令

\[
X=(v-x)(u-y),\quad V=(u-x)(v-y),\quad H=(x-y)(u-v).
\]

展开得到

\[
\boxed{X=V-H.}
\]

这是二维行列式的 Plücker 关系的一个实例。它允许把两条交叉线改成两种重连方式的带符号和。把每个变量的局部基取为 \((1,t)\)，直接计算系数张量的三种 flattening，得到：

| 张量 | \(xy\mid uv\) | \(xu\mid yv\) | \(xv\mid yu\) |
|---|---:|---:|---:|
| \(X\) | 4 | 4 | 1 |
| \(V\) | 4 | 1 | 4 |
| \(H\) | 1 | 4 | 4 |

只允许前两种切分、每一项可以自行选择一个切分时，\(X\) 恰好需要两个 rank-one 项：上界由 \(V-H\) 给出；一项不可能，因为 \(X\) 在这两个切分上都不是 rank one。第三个切分上的秩为一，必须保留这一限定。

这也立即重现我们旧路线的一个困难：逐割有大秩，不能直接控制采用不同切分的项之和。真正要估计的是共同表示预算及其兼容性。

### 3.2 文章中的平方根联系有定量内容

固定版本的 Anthropic ETH 稿件把局部压缩与全局规模增长分别控制。相关参数满足

\[
e_\ell=\Theta(\rho^\ell),\qquad
\log K_\ell=\Theta(2^\ell),\qquad
\rho=2^{-1/2}.
\]

消去层数得到

\[
\boxed{e_\ell=\Theta((\log K_\ell)^{-1/2}).}
\]

局部常数的计算涉及分级维数的平方根熵，以及

\[
\sqrt{2h+s}+\sqrt{2h-s}\le2\sqrt{2h}.
\]

所以 SIY.Z 抓到的联系确有数学机制。完整解释同时需要局部压缩率和可承受的递归深度。一般变量数形式还带有原稿中的 \(\log\log n\) 因子；不能把所有版本都写成相同的 \(2^{n/\sqrt{\log n}}\)。具体位置为 A-ETH §2.7、Theorem A、Appendix B 与 Theorem D(b)。[S2]

反事实能帮助理解：若保持 \(\rho=2^{-1/2}\)，却把规模增长改成 \(\log K_\ell=\Theta(4^\ell)\)，得到的指数为 \(1/4\)，而不是 \(1/2\)。常数本身没有决定最后的算法界。

### 3.3 更准确的物理图像

可迁移的结构是：**两个切分对应两种组合次序；它们经过不同的中间分级；中间维数增长的凹性，产生可交换的资源预算。** 行列式、Fock 空间和费米符号为这一结构提供自然语言，但全局可计算性还取决于允许操作是否闭合、系数是否可恢复。

上下界共享这样的机制并不矛盾。算法选择便宜的分解来构造表示；下界研究任何低成本表示必须满足的限制。两者可以解释同一可行域的不同侧面，仍然各自需要到 Boolean 判定的桥梁。

## 4. 实际推进一：只改善局部压缩常数，能走多远

以下命题不依赖 O/A 整篇证明的正确性，只依赖明确定义的矩阵秩条件。

**命题 1：局部分解的项数与压缩率交易。** 在特征零域上，设

\[
dX_\lambda=\sum_{i=1}^{q(\lambda)}A_i,
\qquad X_\lambda(x,y,u,v)=[x=v][y=u],\quad d\ne0,
\]

其中 \(x,y,u,v\in\{0,1\}^{\lambda}\)。假设每片沿 \((x,y)\mid(u,v)\) 的秩至多 \(2^{c_i^{\rm row}}\)，另一割的成本 \(c_i^{\rm col}\ge0\)，且

\[
c_i^{\rm row}+c_i^{\rm col}
\le4\rho\lambda+C\log_2(2\lambda).
\]

则

\[
\boxed{\log_2q(\lambda)+4\rho\lambda+C\log_2(2\lambda)\ge2\lambda.}
\]

**证明。** 行由 \((x,y)\) 编号、列由 \((u,v)\) 编号时，\(X_\lambda\) 是 \(2^{2\lambda}\) 阶置换矩阵。因此

\[
2^{2\lambda}
\le\sum_i\operatorname{rank}_{\rm row}A_i
\le q(\lambda)2^{4\rho\lambda+C\log_2(2\lambda)}.
\]

取对数即得。这个证明也指出了例外的成本：若让固定 \(\rho<1/2\)，就必须让 \(q(\lambda)\) 指数增长，或改变被度量的表示模型。

**推论。** 若 \(q(\lambda)=\lambda^{O(1)}\)，一个对所有 \(\lambda\) 有效的固定压缩率必须满足 \(\rho\ge1/2\)。配合 \(\log K_\ell=\Theta(2^\ell)\)，该常数对应的对数改善幂

\[
\alpha=\log_2(1/\rho)
\]

至多为 1。任意固定 \(\alpha\) 的已证时间界 \(\exp(O(n/(\log n)^\alpha))\) 仍不能推出多项式时间，因为 \(n/(\log n)^{\alpha+1}\to\infty\)。

这里限制的是这套上界证书的改进能力。上界没有变成算法运行时间的下界，也没有排除别的算法。研究上的用途很明确：下一步应检查规模增长和跨项共享，不能只追逐更好的 \(1/\sqrt2\) 常数。

## 5. 实际推进二：把普通交叉换成费米交叉，成本去了哪里

### 5.1 负号是需要保存的信息

普通交换与费米交换在 \(|11\rangle\) 上差一个负号：

\[
\mathrm{SWAP}=\mathrm{CZ}\,\mathrm{fSWAP},
\qquad \mathrm{CZ}=e^{i\pi n_1n_2}.
\]

\(n_1n_2\) 是四次费米算子，不能当作自由的二次 Gaussian 演化忽略。固定四个端口的循环顺序，普通 crossing 的非零分量为

\[
C_\varnothing=C_{13}=C_{24}=C_{1234}=1.
\]

偶 Gaussian 签名满足四点 Pfaffian 关系

\[
F_\varnothing F_{1234}
=F_{12}F_{34}-F_{13}F_{24}+F_{14}F_{23}.
\]

代入普通 crossing，得到不可能的 \(1=-1\)。把全占据分量改成 \(-1\) 才得到费米 crossing。它也给出精确两项分解

\[
C=C_{\rm f}+2E_{1111}.
\]

直接展开 \(b\) 个这样的缺陷只给出 \(2^b\) 项。是否能跨缺陷共享计算，需要另一个全局定理。matchgate 的可模拟性对拓扑、端口次序和允许交换有实质条件；相关经典结果见 Bravyi、Jozsa–Miyake 和 Cai–Gorenstein。[S5–S7]

### 5.2 连任意可逆端口换基也不能消除这个单项障碍

对普通 crossing 的四条腿分别施加可逆 \(2\times2\) 矩阵，得到的张量仍为 \(A_{13}\otimes B_{24}\)，其中 \(A,B\) 都可逆。若它是纯 Gaussian，则必须有确定总宇称。这个跨 \(13\mid24\) 的纯积态只能由分别有确定宇称的 \(A,B\) 组成，故它们各自只能是对角或反对角矩阵。

若总宇称为偶，两个情况的 Pfaffian 缺陷分别为

\[
2A_{00}A_{11}B_{00}B_{11},
\qquad -2A_{01}A_{10}B_{01}B_{10},
\]

都非零。若总宇称为奇，先施加第一 Majorana 算子翻转第一条腿，归约到偶宇称情况。故仅靠这样的局部可逆换基，普通 crossing 仍不能变成单个 Gaussian 签名。

这个结论保留固定的四端口顺序和二元局部维数。它不涵盖增大编码维数、非 Gaussian 辅助态、改变比较对象或多项式项求和。

### 5.3 指数 Gaussian 分解秩并不推出 Boolean 困难

归一化交叉态为

\[
|C\rangle=\tfrac12(|0000\rangle+|0101\rangle+|1010\rangle+|1111\rangle).
\]

令 \(K=a_1^\dagger a_3^\dagger-a_3a_1\)、\(U=e^{-\pi K/4}\)。直接作用四个基态可验证

\[
U|C\rangle=|M\rangle,
\qquad |M\rangle=(|0000\rangle+|1111\rangle)/\sqrt2.
\]

\(U\) 是 Gaussian unitary，因此保留 Gaussian 分解秩、border 版本和范数近似版本。Wei、Wu、Zhengwei Liu、Zi-Wen Liu 的预印本 Theorem 12 给出

\[
\underline\chi_{\rm G}^{(\delta)}(|C\rangle^{\otimes k})
\ge c(1-\delta^2)(343/243)^k,
\quad 0\le\delta<1,
\]

其中 \(c>0\) 为绝对常数；此处采用固定模态次序，并允许跨全部模态的 Gaussian 分量。[S8]

我们还独立重构了一个更初等的显式界，随后检索确认它**已经逐式出现在 Reardon-Smith 的 Theorems 1–2 中**：

\[
\underline\chi_{\rm G}^{(\delta)}(|C\rangle^{\otimes k})
\ge\frac{8(1-\delta^2)}{9(k+1)}
\left(\frac{27(8+2\sqrt7)}{256}\right)^k.
\]

其指数底数约为 \(1.401838\)。[S9] 原文的对应陈述针对 exact 与 approximate rank；这里的 border 版本同时使用 [S8] 的有限拷贝秩界。该文也明确将相应四模态作为实现 SWAP 的标准资源。因此，不把这条联系或该常数申报为我们的新结果。

作为 Boolean 关系，\(C^{\otimes k}\) 只是 \(2k\) 对比特的相等约束，可以用 \(O(k)\) 大小的电路判断。于是得到非常有力的路线检验：**一个 Boolean 上容易的问题，在固定费米表示中仍可有指数 Gaussian 分解秩。** 这解释了为什么“费米化需要很多项”不能独自成为 P≠NP 的证据。

范数近似的量词也须保留：整个归一化态的固定误差，并不等价于对某个可能指数小的非零计数提供可靠零检验。

## 6. 实际推进三：我们旧的局部响应方法怎样面对 Boolean 等价

本项目已有工作针对形式多项式、完整局部响应及其恢复成本。该模型中的下界要求相关多项式恒等式在变量空间成立。P vs NP 讨论 Boolean 输入；同一 Boolean 函数允许许多不同的形式延拓。

令

\[
I=\langle x_1^2-x_1,\ldots,x_n^2-x_n\rangle.
\]

两个多项式在 \(\{0,1\}^n\) 上一致，当且仅当它们模 \(I\) 相同。下面两个命题精确说明，普通 jets 对这种等价并不稳定。

### 6.1 非 Boolean 中心：很少的新增门就能消去有限阶响应

**命题 2。** 给定任意多项式 \(F\)、中心 \(a\notin\{0,1\}^n\) 和整数 \(h\ge0\)。取一个 \(a_j\notin\{0,1\}\) 的坐标，设

\[
q_a(x)=\frac{x_j^2-x_j}{a_j^2-a_j},
\qquad
G(x)=F(x)(1-q_a(x))^{h+1}.
\]

则 \(G\) 与 \(F\) 在整个 Boolean 立方体上一致，而 \(G\) 在 \(a\) 处的全部总阶至多 \(h\) 的 jets 为零。

**证明。** Boolean 输入上 \(q_a=0\)，所以 \(G=F\)。在 \(a\) 处，\(1-q_a\) 属于极大理想 \(\mathfrak m_a\)，故其 \(h+1\) 次幂属于 \(\mathfrak m_a^{h+1}\)。相应低阶 Taylor 系数全为零。

用重复平方计算幂，只新增 \(O(\log(h+2))\) 个算术门。对 \(r\) 个这样的中心，把对应因子相乘即可，同时消去所有中心的指定 jets，新增 \(O(r\log(h+2))\) 门。这里是算术门数；若计位复杂度，还须计算中心常数和幂的位长。

### 6.2 所有 Boolean 中心：可以同时变成有限阶局部常数

**命题 3。** 对每个 \(h\ge0\)，令

\[
s_h(t)=\frac{(2h+1)!}{(h!)^2}\int_0^t u^h(1-u)^h\,du.
\]

这是次数 \(2h+1\) 的多项式，满足 \(s_h(0)=0,s_h(1)=1\)，且在 0 和 1 的一至 \(h\) 阶导数均为零。它还可写成整数系数形式

\[
s_h(t)=\sum_{j=0}^h(-1)^j
\binom{h+j}{j}\binom{2h+1}{h-j}t^{h+j+1}.
\]

对任意 \(F\)，定义

\[
F_h(x)=F(s_h(x_1),\ldots,s_h(x_n)).
\]

则 \(F_h\) 保留 \(F\) 的全部 Boolean 值，而在每个 Boolean 点上，所有正的总阶不超过 \(h\) 的混合 jets 均为零。

**证明。** 对 \(b\in\{0,1\}\)，有 \(s_h(b+t)=b+O(t^{h+1})\)。逐坐标代入 \(F\)，任何非常数项的总阶都至少为 \(h+1\)。端点取值则直接保留。用 Horner 方法，预计算所有 \(s_h(x_i)\) 的新增门数为 \(O(n(h+1))\)，系数位长为 \(O(h+\log(h+2))\)。

这不是某个随手选出的坏延拓，而是对任意 \(F\)、任意有限阶数都成立的统一构造。它不推翻我们的形式多项式下界；它明确排除了“不加新约束便把该响应当成 Boolean 函数不变量”的迁移方式。

### 6.3 底层原因：Boolean 代数没有这种普通微分方向

在 \(R=\mathbb Q[x]/I\) 中，任何 \(\mathbb Q\)-线性 derivation \(D\) 都是零。因为

\[
0=D(x_i^2-x_i)=(2x_i-1)D(x_i),
\qquad (2x_i-1)^2=1,
\]

故 \(D(x_i)=0\)。等价地，\(\Omega_{R/\mathbb Q}=0\)。这是一条标准代数事实，解释了上述现象：在有限约化 Boolean 点集上，连续微分方向本来就不内禀；它们来自所选的外部延拓。

### 6.4 一次自然修补也被实际检验了

可以把普通导数改为 Boolean 有限差分

\[
\Delta_i f=f|_{x_i=1}-f|_{x_i=0}.
\]

它确实由 Boolean 函数本身决定。但若只测量全部差分张成空间的维数，仍然失败：对 \(f=\mathrm{AND}_n=\prod_i x_i\)，

\[
\Delta_S f=\prod_{i\notin S}x_i.
\]

这些 \(2^n\) 个函数线性独立，而 AND 只有线性大小的电路。新的度量必须同时处理乘积分解和共享子计算。这个检验把我们重新带回历史工作中尚未闭合的“所有允许表示的共同预算”，而不只是把导数改名。

## 7. 一个正向接口：Gaussian 生成已经容易，读取目标系数仍须计费

对任意 \(n\times n\) 矩阵 \(A=(a_{ij})\)，定义

\[
L_j(t)=\sum_{i=1}^n a_{ij}t_i,
\quad
K_A(t)=\bigoplus_{j=1}^n
\begin{pmatrix}0&L_j(t)\\-L_j(t)&0\end{pmatrix}.
\]

这是一个反对称矩阵，并且

\[
\operatorname{Pf}K_A(t)=\prod_{j=1}^nL_j(t).
\]

从乘积中选出每个 \(t_i\) 恰好一次，对应一个排列。因此

\[
\boxed{
\operatorname{per}(A)
=[t_1\cdots t_n]\operatorname{Pf}K_A(t)
=\left.\partial_{t_1}\cdots\partial_{t_n}
\operatorname{Pf}K_A(t)\right|_{t=0}.}
\]

这个生成多项式本身只有 \(O(n^2)\) 大小的电路。可计算的 Pfaffian / Gaussian 对象确实已经出现；目标是一个需要单独计费的多方向系数读取。物理语言下，需追踪制备和读出的资源，不能只检查中间演化是否 Gaussian。

还有一个直接的相互作用检验。把交换平方零变量表示成偶费米对 \(t_i=\theta_{2i-1}\theta_{2i}\) 后，作用量 \(\eta^{\mathsf T}K_A(t)\eta/2\) 对全体 \((\theta,\eta)\) 含有四次项。对 \(\eta\) 而言是二次，并不代表对全部自由度仍是自由 Gaussian 理论。

这条标准恒等式给我们的方法一个真实位置：全方向局部响应和读取成本，正是表示完成后仍可能保留困难的地方。若下一轮建立新的压缩接口，应同时给出生成成本和恢复成本，不把一个指数数量的响应藏在“最后取系数”里。

这仍然是计数/形式多项式接口。即使确定某种计数表示很难，也不能跳过到 SAT 判定的转换；对于 0–1 矩阵，permanent 的非零性只是二分图是否有完美匹配。

## 8. 本轮进一步闭合的结果：任意复权 determinant 和需要指数项

这一节是在上述研究和技能独立使用之后继续推进得到的。它把“符号阻碍消元”变成了对**所有允许的复权来源**有效的秩证书。证明本身不依赖 O/A 的一般电路下界。

### 8.1 模型与定理

定义

\[
r_n=\min\left\{r:
\operatorname{per}_n(X)=\sum_{t=1}^r c_t\det(W_t\odot X),
\quad c_t\in\mathbb C,\ W_t\in\mathbb C^{n\times n}\right\}.
\]

\(\odot\) 表示逐项乘法。权重任意、允许为零；每个 determinant 与输入同阶，每个矩阵位置只缩放对应的那个变量。没有增加矩阵阶数、混合不同输入变量或引入辅助变量。允许系数极限的最小项数记为 \(\underline r_n\)。

**定理 4。** 对所有 \(n\ge3\)，

\[
\boxed{r_n\ge\underline r_n\ge
\left\lceil(3/2)^{\lfloor n/3\rfloor}\right\rceil.}
\]

这里的 border 是固定 \(n\) 下，多项式系数空间中至多 \(r\) 项表示的闭包。来源权重和外部系数可以随退化参数变化、甚至发散，只要总多项式收敛。

### 8.2 三阶局部证书

按三个偶排列、三个奇排列排列六个 permutation-monomial 系数，写成

\[
a=(u_1,u_2,u_3,v_1,v_2,v_3).
\]

对 \(\det(W\odot X)\)，每个偶排列系数是三个权重的乘积，每个奇排列系数多一个负号。把三个偶排列的权重乘在一起，九个位置各出现一次；奇排列也一样。因此

\[
u_1u_2u_3+v_1v_2v_3=0.
\]

这个关系来自经典的三阶 Birkhoff toric cubic；符号翻转把通常的减号改成加号。[S12] 接着把它实现为一个**对系数线性的矩阵**：

\[
\mathcal L(a)=
\begin{pmatrix}
u_1&v_1&0\\
0&u_2&v_2\\
v_3&0&u_3
\end{pmatrix}.
\]

于是每个允许的 determinant 来源都满足

\[
\det\mathcal L(a)=0,
\qquad\operatorname{rank}\mathcal L(a)\le2.
\]

而 \(\operatorname{per}_3\) 的六个系数全为 1，给出

\[
M=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix},
\qquad\det M=2,\quad\operatorname{rank}M=3.
\]

外部系数 \(c_t\) 不改变这个秩上界。这里没有假定权重为实数、非零或 \(\pm1\)。

### 8.3 块限制与张量放大

令 \(k=\lfloor n/3\rfloor\)，把 \(X\) 限制为 \(k\) 个独立 \(3\times3\) 块和剩余的单位矩阵块组成的块对角矩阵。目标变为

\[
B_k=\prod_{j=1}^k\operatorname{per}_3(X_j).
\]

每个允许的来源变为一个标量乘以

\[
\prod_{j=1}^k\det(W_{t,j}\odot X_j).
\]

将这些多项式的块系数视为 \((\mathbb C^6)^{\otimes k}\) 中的向量，并施加线性映射 \(\mathcal L^{\otimes k}\)。目标矩阵为 \(M^{\otimes k}\)，秩为 \(3^k\)；每个来源矩阵的秩至多 \(2^k\)。因此

\[
3^k\le\sum_{t=1}^r\operatorname{rank}(\text{第 }t\text{ 个来源})
\le r2^k.
\]

这给出精确下界。秩不超过 \(r2^k\) 的矩阵集合由 minors 的消失定义，是闭集；线性映射与系数极限相容。因此相同下界保留到 border 情形。证毕。

### 8.4 固定误差版本：通过联合列分组保留完整范数

先看块目标 \(B_k\)。\(\mathcal L\) 将六个系数放到六个互异矩阵位置，是 Frobenius 等距。归一化目标 \(M/\sqrt6\) 的奇异值平方为

\[
p=(2/3,1/6,1/6),
\qquad\left(\sum_i p_i^{3/2}\right)^2=25/54.
\]

最优低秩近似与 Hölder 不等式可给出 \((1-\delta^2)^3(27/25)^k\) 的项数下界。但单一块限制不能直接保留完整 permanent 的相对系数误差，因为它只取出很小一部分排列。这是一次真实的中间缺口。

可以用**联合所有列分组**修复。写 \(n=3k+m\)，\(m\in\{0,1,2\}\)。固定行集合分成 \(k\) 个三元组及一个大小为 \(m\) 的余数组，枚举所有相同尺寸的有序列分组 \(\Pi\)，数量为

\[
N=\frac{n!}{6^k m!}.
\]

每个排列唯一确定一组 \(\Pi\)，故全部 \(n!\) 个排列系数被正交分成 \(N\) 组，每组维数 \(6^k m!\)。在每组上施加 \(\mathcal L^{\otimes k}\)，把余数的 \(m!\) 个系数放进一个行向量，再对 \(\Pi\) 取矩阵直和。所得线性映射从完整排列系数的 Euclidean 空间到 Frobenius 矩阵空间是等距。

每个合法 determinant 在每一组内的系数，都等于一个固定整体符号乘以局部 determinant 系数的张量积。因此单个来源的总矩阵秩至多 \(N2^k\)。归一化的完整 \(\operatorname{per}_n/\sqrt{n!}\) 则具有奇异值平方谱：\(p^{\otimes k}/N\)，重复 \(N\) 次。

**定理 5。** 在完整多项式的单项式系数 Euclidean 范数下，若一个至多 \(r\) 项的合法表达式、或其 border 极限 \(Q\)，满足

\[
\|Q-\operatorname{per}_n\|_2
\le\delta\,\|\operatorname{per}_n\|_2,
\qquad 0\le\delta<1,
\]

则

\[
\boxed{r\ge(1-\delta^2)^3
(27/25)^{\lfloor n/3\rfloor}.}
\]

**证明。** 映射后的近似矩阵秩 \(R\le rN2^k\)。最优低秩近似要求其所能捕获的目标谱质量至少为 \(1-\delta^2\)。Hölder 指数取 \(3/2\)，得到

\[
(1-\delta^2)^3
\le R\,N^{-1}(25/54)^k.
\]

故 \(R\ge N(1-\delta^2)^3(54/25)^k\)。与来源上界比较，\(N\) 抵消，即得定理。秩条件闭性同样处理 border。证毕。

这里的误差是**完整系数向量**的相对 Euclidean 误差，不是输入矩阵取值上的逐点误差，也不是最终整数计数的加性误差。固定 \(\delta<1\) 时，这仍是指数下界；精确情况下定理 4 的底数更强。

### 8.5 为什么它有研究价值，又为什么仍不解决 VP/VNP 或 P/NP

本轮在一个明确受限类里同时闭合了两端：**每个允许来源的秩至多 \(2^k\)，目标秩等于 \(3^k\)**。任意复权、跨项相消和退化极限都没有逃出这个证书。这正是我们旧方法中一直重视、但在一般来源类上未能完成的“全部来源统一上界”。

同时，\(B_k\) 自身有 \(O(k)\) 大小的算术电路：每个三阶 permanent 是常数大小，再把 \(k\) 个结果相乘。它在上述 determinant-sum 表示中却需要指数项。这给出模型边界的精确说明：**指数项数限制了“展成同阶、逐项重赋权 determinant 之和”，没有限制一般电路的乘法与共享计算。** 允许更大矩阵、一般线性代换或其他中间表示后，本证明的来源秩上界尚未成立。

对一般线性代换，甚至已有明确反例：单个行列式

\[
G(X)=\det\operatorname{diag}\left(\sum_jx_{1j},\sum_jx_{2j},\sum_jx_{3j}\right)
\]

在六个排列单项式上的系数全为 1，故 \(\mathcal L(G)\) 的秩已为 3。它还含有别的单项式，所以 \(G\ne\operatorname{per}_3\)，但当前证书看不见这些额外部分。因此不能免费把“提取目标单项式系数”当成对一般简单来源仍保持低秩的操作。

### 8.6 文献比较与首创性状态

Pant–Singh 的 2026 年论文已对符号权重 \(W_t\in\{\pm1\}^{n\times n}\) 给出更强的 \((8/3)^{\lfloor n/3\rfloor}\) 下界，其证明采用符号测试点上的支撑计数和块放大。[S11] 本节的块放大方向与该已有工作相关，应明确引用；本节采用较弱底数，但允许任意复权并保留 border 与固定系数误差版本。

其论文虽然把外部系数写为实数，支撑计数证明本身同样允许复数外部系数；固定阶数的符号字典有限，固定项数的表示集合也是闭的。因此“外部系数复化”或“符号模型的 border”本身不应被列作我们的增量。真正改变的是内部权重的连续取值范围，以及在该范围上的完整系数误差控制。

两个模型不能混同。在三阶情形，令 \(\omega\) 为原始三次单位根，\(W_\omega\) 的对角元为 \(\omega\)、其余为 1。直接按偶奇排列分组可得

\[
\operatorname{per}_3(X)
=\frac{-1-\omega}{1-\omega}\det X
+\frac{2}{1-\omega}\det(W_\omega\odot X).
\]

因此复权模型 \(r_3=2\)，而上述符号模型至少需要 3 项。符号测试点方法也无法原样推广：取权重对角为 3、非对角为 1，所有符号测试矩阵经重赋权后都严格对角占优，其 determinant 从不为零。

有限的定向检索找到了经典 toric cubic、符号权重的指数先例和相关 Pfaffian-number 工作，尚未找到与本节**任意复权线性秩证书及其 tensor 放大完全相同**的已发表陈述。正确标注是：**本轮独立推导、证明可完整复核、全球首创性待进一步核查。** 不能将“本轮未找到”写成“首次证明”。

## 9. 下一轮应攻什么，以及怎样判断真正有进展

### 9.1 优先任务：全局共享能否跨尺度保持

局部两项展开、甚至指数多个项的存在，本身没有排除共享计算。一个具体目标是：为允许的中间网络定义联合表示，使一次重写同时保留所有后续所需切分的接口，记录表示长度、构造时间与精确恢复时间；然后证明递归合并不导致原来的近似平方规模增长。

从预算看，当前 \(\log K_\ell=\Theta(2^\ell)\) 只容许 \(O(\log\log n)\) 层。若想依靠固定收缩率将主要指数降到 \(O(\log n)\)，需要接近 \(\Theta(\log n)\) 层，并保持全部中间表示和恢复成本在可承受范围。将 \(\log K_\ell\) 降到随 \(\ell\) 线性增长，是一个明确目标预算；它的实现尚未证明。

第一个可做的检验应限于结构化网络族：给出表示、单步合并算法和连续两次合并的精确成本。若第二次合并就失去闭包，就在这个最小实例上找出不兼容的边界数据，而不是再写一个没有成本的存在性分解。

### 9.2 下界方向：必须先通过便宜对象检验

候选不变量至少要通过普通 wiring、AND、等值判定，以及所允许的 Boolean 等价变换。我们已经给出了 Gaussian rank、原始 jets、全部差分空间维数各自失败的具体例子。

这并不要求把所有困难一步解决。可先研究一个受限但非平凡的模型，证明不变量对该模型的所有实现有效，并明确一般 Boolean 电路还缺哪条模拟引理。若这条引理本身等价于 P≠NP，就应继续拆分，避免循环定义。

### 9.3 跨论文的精确联系：比较的不仅是态空间

分拆的 Frobenius 臂腿表示为两种分级空间提供自然字典：若 \(\lambda=(a_i\mid b_i)\)，则 \(|\lambda|=\sum_i(a_i+b_i+1)\)。以奇数能级表示粒子与空穴，能量为 \(2|\lambda|\)。这说明平方根熵的共同来源有可写出的组合对应。

下一条有内容的命题是：能否构造同时保持相关交叉算子、两个割的分解成本、整系数位长和统一构造预算的映射？只证明分级维数相同还不够。完成这种映射可统一两份证明的一部分机制；若不能，也能定位二者真正不同的操作。这是一个比直接宣布“费米化解决 P vs NP”更具体、且可逐步验证的研究任务。

## 10. 验证、归属与后续归档

本轮进行了精确符号运算：Plücker 恒等式及全部三种切分秩；SWAP/fSWAP 符号关系；交叉态到四模 GHZ 资源态的 Gaussian unitary；相关 16 个 Majorana 列向量的正交性；有限阶 Hermite 平坦化；局部规模递推。有限计算用于发现实现和符号错误，普遍命题依赖正文证明。

定理 4 的局部系数关系、矩阵秩证书、Kronecker 放大及固定误差常数均作了独立复核。其一般结论由符号恒等式、秩次可加性与闭性证明，不从有限实验外推。

没有重新构建完整 O/A 或 SIY 的 Lean 工程。没有把上述已有 Gaussian-rank 结果、标准生成函数或标准代数事实归为新定理。局部压缩率界和 jets 的统一消去公式是本轮直接推导的路线诊断，尚未完成它们作为独立命题的全球首创性核查。

后续研究仍以用户指定的 **VP vs VNP universe** 仓库为目标。当前会话尚未定位到该仓库的完整可访问地址，本轮报告已整理为独立研究文档，尚未发布至 GitHub。

## 附录 A：一次独立使用检验得到的额外推导

技能使用任务只给出等值函数

\[
E_n(x,y)=\prod_{i=1}^n(1-x_i-y_i+2x_iy_i),
\]

及它在 \(x\mid y\) 切分上有 \(2^n\) 秩这一事实，要求寻找与 permanent / 张量网络的联系。没有向执行者提供本报告的诊断或预期答案。

### A.1 从一个指定割提升到所有树布局

等值张量可以写成独立配对的乘积。对任意物理划分 \(A\mid A^c\)，若它切断 \(c(A)\) 对配对，则秩恰好为 \(2^{c(A)}\)。这说明高秩来自固定接口切断了许多便宜的二体因子。

令 \(P_n,D_n\) 为 permanent 和 determinant 的行系数张量，均属于 \((\mathbb F^n)^{\otimes n}\)。对每个含 \(k\) 行的划分，都有

\[
\operatorname{rank}\operatorname{Flat}(P_n)
=\operatorname{rank}\operatorname{Flat}(D_n)=\binom nk.
\]

证明方法是按左侧所用的列集合分组：不同列集合的左右支撑两两不交，给出 \(\binom nk\) 个独立块；在 determinant 中加入符号不改变支撑独立性。

允许任意叶标号三价树，每个物理模式只在一个叶节点、内部节点没有物理腿，并对所有局部张量和键维优化。令 \(D_{\rm tree}\) 为所需最大虚键维的最小值。对 \(n\ge3\)，可得到

\[
\boxed{D_{\rm tree}(P_n)=D_{\rm tree}(D_n)=\binom n{\lceil n/3\rceil}.}
\]

下界：任意这样的树都有一条边，较小侧含有介于 \(\lceil n/3\rceil\) 与 \(\lfloor n/2\rfloor\) 之间的叶子；由割秩得到所需键维。上界：把行分成尽量等大的三组接到中央节点，各组内用树合并；每条边只记录该侧占用的列子集，内部节点检查不交并集，determinant 再记录交错符号。最大子集规模不超过 \(\lceil n/3\rceil\)。等值张量则可按配对安排树，最大键维仅为 2。

这与固定树的张量网络秩理论一致。[S10] 还可得到相对 Frobenius 误差 \(\varepsilon<1\) 时的下界 \((1-\varepsilon^2)\binom n{\lceil n/3\rceil}\)，因为这些行割上的非零 Schmidt 系数全部相等。

它给出一项有完整量词的表示下界，也给出自己的边界：determinant 一样具有该下界，所以它不约束所有一般求值算法。

### A.2 从空间维数转向乘法与换基的兼容性

取特征不为 2 的域，令

\[
A_n=\mathbb F[z_1,\ldots,z_n]/(z_1^2,\ldots,z_n^2).
\]

线性代换 \(z_i\mapsto\sum_jM_{ij}z_j\) 保持这个代数，当且仅当每一行至多一个非零元。因为

\[
\left(\sum_jM_{ij}z_j\right)^2
=2\sum_{j<k}M_{ij}M_{ik}z_jz_k,
\]

而不同 \(z_jz_k\) 线性独立。因此可逆线性换元只能是置换加缩放。即使允许非线性自同构，它在 \(\mathfrak m/\mathfrak m^2\) 上诱导的线性部分仍受相同限制，因为高阶项无法改变二次齐次部分。

外代数则允许任意 \(GL_n\) 换基：所有一阶向量 \(u\) 都满足 \(u\wedge u=0\)。所以两种具有相同边界子集维数的表示，可能具有完全不同的消元自由度。在特征 2 中上述区别退化，与 permanent 和 determinant 的合一相符。

这轮使用检验没有得到一般电路下界，但确实从“高秩相似”推进到一个更准确的结构问题：哪些边界乘法允许低成本换基和消元？技能的有效性目前由这一个独立任务支持，不据此声称经过了广泛性能评估。

## 参考来源

- **[S1]** SIY.Z，用户提供的知乎文章与截图：<https://www.zhihu.com/question/2108452100392870032/answer/2108554089164444438>。作者的先前 ETH 回答：<https://www.zhihu.com/question/2098291700204622696/answer/2100839466676049234>。本轮未取得完整 PDF/Lean。
- **[S2]** Claude / Anthropic，A \(2^{o(n)}\) Time Algorithm for 3-SAT，[固定版本 PDF](https://github.com/anthropics/formal-math/blob/11b6c7e3c927df2658f513b6b68ea7f8929c62c5/eth/paper.pdf)。固定提交：`11b6c7e3c927df2658f513b6b68ea7f8929c62c5`。
- **[S3]** Claude / Anthropic，VP ≠ VNP over every field，[同一固定版本 PDF](https://github.com/anthropics/formal-math/blob/11b6c7e3c927df2658f513b6b68ea7f8929c62c5/vp-vnp/paper.pdf)。
- **[S4]** 官方说明与范围：<https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md>；<https://github.com/anthropics/formal-math/blob/main/eth/README.md>；<https://github.com/openai/math/blob/main/lean/docs/378.md>。P vs NP 当前状态：<https://www.claymath.org/millennium/p-vs-np/>。
- **[S5]** Sergey Bravyi，Contraction of matchgate tensor networks on non-planar graphs，arXiv:0801.2989：<https://arxiv.org/abs/0801.2989>。
- **[S6]** Richard Jozsa、Akimasa Miyake，Matchgates and classical simulation of quantum circuits，arXiv:0804.4050：<https://arxiv.org/abs/0804.4050>。
- **[S7]** Jin-Yi Cai、Aaron Gorenstein，Matchgates Revisited，Theory of Computing 10(7), 2014：<https://theoryofcomputing.org/articles/v010a007/>。
- **[S8]** Fuchuan Wei、Kong-Wing Wu、Zhengwei Liu、Zi-Wen Liu，Robust exponential lower bounds for fermionic and bosonic Gaussian ranks，arXiv:2610.02172v1，特别是 Theorem 12：<https://arxiv.org/html/2610.02172v1>。
- **[S9]** Oliver Reardon-Smith，Exponential lower bounds on the fermionic Gaussian rank of magic states and the bosonic coherent state rank of Fock states，arXiv:2610.03699v1，Theorems 1–2：<https://arxiv.org/html/2610.03699v1>。
- **[S10]** Ke Ye、Lek-Heng Lim，Tensor Network Ranks，特别是树网络秩部分：<https://www.stat.uchicago.edu/~lekheng/work/tnr.pdf>。
- **[S11]** Priyanshu Pant、Ranveer Singh，Exponential Lower Bounds for the Pfaffian Number of Graphs，arXiv:2605.21077v3，Theorem 3.3：<https://arxiv.org/pdf/2605.21077v3>。
- **[S12]** Christian Haase、Andreas Paffenholz，Gröbner Bases for Transportation Polytopes，arXiv:math/0607194，三阶 Birkhoff 多面体的 toric cubic：<https://arxiv.org/abs/math/0607194>。

上述 2026 年文献按预印本及其公开形式化说明引用；精确版本、本文自行检查的部分与未完成的全面验证分别保留。

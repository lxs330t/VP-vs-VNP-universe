# 外部 VP≠VNP 材料的机制对照与可移植接口

核查日期：2026-11-25。本文是本项目的阅读、模型对齐与推论记录，不是对全部外部证明的独立认证。

## 0. 先固定版本：11 月 25 日已出现重要新增材料

### Anthropic

- 固定提交及核查时 `main`：`11b6c7e3c927df2658f513b6b68ea7f8929c62c5`，提交时间 `2026-11-23T21:43:48Z`。
- 原稿：Claude (Anthropic), *VP ≠ VNP over every field*，70 页。
- [固定版 README](https://github.com/anthropics/formal-math/blob/11b6c7e3c927df2658f513b6b68ea7f8929c62c5/vp-vnp/README.md)。核查时仍明确写 paper 与 Lean 由 AI 完成、尚未有人类数学家检查。
- README 描述 `lake build`、`PrintAxioms`、Comparator 和 nanoda 的核验流程；本轮没有重新运行这些工程。`Statement.lean` 本身只含定义与目标声明，不能代替证明构建。

### OpenAI 11 月 23 日版

- 固定提交：`e07100d36b22bcf8bb759f2f1abc7976ba472e47`。
- *VP and VNP are different*，30 页；固定版源文为 旧 S5 固定提交中的 `Paper.tex`。
- [固定版论文](https://github.com/openai/math/blob/e07100d36b22bcf8bb759f2f1abc7976ba472e47/preprints/VP-and-VNP-are-different-November-23-2026/paper.pdf)。
- 原 `lean/docs/379.md` 只将 exact superpolynomial separation 列为形式化范围；论文 quantitative border / stretch 强于这一范围。

### OpenAI 11 月 24 日版（实际新增提交在 UTC 11 月 25 日）

- 固定提交：`3344da59991ed94f9ba711217b29c1d760badfa6`，时间 `2026-11-25T00:18:47Z`。
- [固定版 history](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md) 明确说新增 hierarchy 和 circuit lower bound 论文涵盖了旧稿结果，旧稿保持不变；这是新增与扩充，不是撤回。
- 本轮最相关的三个新原稿为：
  1. *Euclidean geometry in the asymptotic spectrum of tensors*，86 页，以下记 **G**。
  2. *Paths, trees and grids separate Valiant’s hierarchy*，21 页，以下记 **H**。
  3. *Circuit lower bounds for Hamiltonian cycle and the permanent*，80 页，以下记 **C**。
- 固定版 PDF 与 TeX 已用于本轮审计；本仓库在 `SOURCES.md` 记录官方地址、提交与 PDF 哈希。
- [当前固定版形式化范围](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md) 声明了有限维 Euclidean tensor prices、exact arithmetic hierarchy 等范围；也明确说 H 的特定定量 grid 下界与 C 的强 quantitative degree-component border 界尚未形式化。不能把旧稿范围说明套给整个新论文族，也不能把新族中某项形式化覆盖扩大到所有定量结论。

在本轮读取的官方来源中未看到上述 VP≠VNP 原稿的撤回通知或已确认致命问题。这个事实只描述检索结果；它不构成数学正确性认证。

## 1. 与我们旧瓶颈直接对应的数学问题

先写出新 H 原稿使用的 vertex-party 图张量；它与我们历史上最常用的 edge-party 图目标并非同一个张量格式，区别见 §1.1。

$$
T_{G,q}=\bigotimes_{e=uv\in E(G)}\Big(\sum_{a=1}^{q}e_a^{(u,e)}\otimes e_a^{(v,e)}\Big).
$$

顶点的全部 incident indices 构成一个变量块。固定割 $S\mid S^c$ 时，flattening rank 恰为

$$
\operatorname{rank}_{S\mid S^c}(T_{G,q})=q^{|\partial S|}.
$$

对这个新目标，一般电路编译产生的相关表示为

$$
T_{G,q}=\sum_{S\text{ balanced}}T_S,
\qquad
\operatorname{rank}_{S\mid S^c}(T_S)\le R.
$$

这里每个 $T_S$ 的低秩割不同，系数允许任意复数与抵消。固定某个割的矩阵秩不能同时控制所有 $T_S$。因此“图在每个平衡割上都有大边界”尚未完成一般电路下界。

一个精确的反事实例子：取四方张量

$$
A=E_{12}(q)\otimes E_{34}(q),\qquad
B=E_{13}(q)\otimes E_{24}(q),\qquad T=A\oplus B.
$$

将两个直和块嵌入同一输出格式，则 T 是两个张量的普通和。A 在 12|34 上秩 1，B 在 13|24 上秩 1；而 T 在三个 2|2 割上的秩分别为 $1+q^2,1+q^2,2q^2$。所以所有平衡 flattening 都很大，仍可有两个随项变化的 rank-one 分块。这不是说我们的特定 expander 图张量容易，而是说明旧“逐割大秩”不能单独闭合混合割问题。C 原稿第 4 页也用这种现象解释为何必须寻找共同的不变量。

### 1.1 历史上的共同谱点 no-go 仍然有效：目标与允许操作均有区别

11 月 5 日 *Homologous Supports* 的 §10，源文件 `sections/09_original_graph_spectral_bridge.tex`，研究的是

$$
T^{\mathrm{edge}}_{H,n}
=\sum_{\phi:V(H)\to[n]}\bigotimes_{e=uv\in E(H)}
 e_{(\phi(u),\phi(v))}^{(e)}
\cong\bigotimes_{v\in V(H)}\Gamma_{C_v}(n).
$$

这里 parties 是原图的边，隐变量是顶点标签，每个 party 的维数是 $n^2$；$C_v$ 是与 v 关联的边集，$\Gamma$ 是共享标签 GHZ 张量。新 H 原稿的 $T^{\mathrm{vertex}}_{G,q}$ 则以图顶点为 parties、边标签为隐变量，每个 party 的维数是 $q^{\deg(v)}$，目标是 EPR wires 的乘积。两个模型交换了 incidence 结构两侧的角色；一般不能把它们当成保持原 parties 的局部同构。

历史 Theorem `original-quadratic-universal-cap` 证明，对所有原 edge-party 格式上的 universal spectral points f，有

$$
\frac{f(T^{\mathrm{edge}}_{H,n})}
 {\sup_{a\in\mathcal A_{\mathrm{balanced}}}f(a)}
\le n^2\exp\!\left(\frac{4|E(H)|}{\lfloor\sqrt n\rfloor}\right).
$$

原证明先以 EPR 环渐近支配每个 GHZ 星，再把得到的最大度四的图代入统一容量定理；相同的一组平衡原子与权重同时适用于全部 f。它限制的是这种“目标谱值除以最坏原子谱值”的证书，也覆盖有限非负谱点组合。它没有给出原目标的小平衡分解，更没有排除真实 border partition rank 超多项式。

新证书还改变了价格的放置格式。它把已知 table basis 中每个 vertex 的 incident index 拆到不同 half-edge terminals；在这些细分站点上使用共同价格，而不是要求价格对原 coarse party 的任意 GL 作用都不变。一个低 rank 割项在两个 hub 内可以任意生成，然后付出逐腿传送和跨 hub rank label 的成本。原 coarse party 内混合不同 half-edges 的任意 GL，不能在新的分离站点放置中免费执行。

计费对象也超出了逐 rank-one 原子比值。先把同一 cut 的全部乘积项合并成一个 rank-R 张量，就能在两个靠近的 hub 间只传一个 R-valued label，代价是 hub 间距乘 $\log R$。最后至多 $2^d$ 个 cut classes 才使用共同输出处的 selector。若直接逐原子使用普通和上界，会为全部原子数支付 $W(P)\log(\text{原子数})$，丢掉这个共同 rank label 的几何优势。因此“一个谱点在全部原子上的最大值”不是这里实际使用的全部联合信息。

所以新结果没有推翻历史 no-go，也不宜描述为“在原来的同一个 universal-spectrum ratio 中找到了漏掉的谱点”。可移植的是新的目标、明确的供给网络计费以及已有 Hom→rook 编译链；旧目标上的 $\beta$、$p_{\mathrm{leg}}$ 和同源像/核问题仍需它们自己的模型桥接。

## 2. Anthropic 原稿：共同价格，以及价格不够平时的另一条证明

### 2.1 不是把某一个 flattening rank 再算得更准

Definition A.1（p19）在张量的局部限制与覆盖关系上定义 spectral point。它在 tensor product 下乘法，并控制任意带符号系数的张量和所形成的覆盖。任意局部线性映射已在允许的操作内，因此系数抵消从一开始就被纳入比较关系。

两方 equality tensor 是 wire，其谱值决定两站点之间的距离。本文进一步得到谱价格的 CAT(0) 几何（Theorem C.1，p25）与 flat/contracting 二分（Theorem D.2，pp29--31）。

这一步正是旧固定割矩阵秩接口所没有的内容：存在一个能同时评价不同割对应资源、并控制其总和的函数。仅知道每个割自己的 rank，尚不能构造这种共同价格。

### 2.2 Flat 分支：一个共同价格处理所有 cut，hub 可以随项移动

关键陈述：

| 位置 | 假设与结论 | 对旧路线的意义 |
|---|---|---|
| Lemma E.4，p33 | 一般电路逐块一次部分能写成按平衡块集分组的乘积和；每个割至多 L 个 rank-one 项 | 编译出的 mixed-cut 表示是一般电路的真实必要结构；没有假设单调性或所有中间结果多线性 |
| Proposition E.5，pp33--34 | flat 假设下完整图 network polynomial 有 $2^{\Omega(\ell k^{3/2})}$ 下界，但最初 $\ell$ 门槛非显式 | 初步共同价格证书 |
| Lemma E.7，p35 | 用 tensor powers 按 type 分组，把求和项数的代价改成输出 parties 的 diagonal exponent | 避免为每个辅助 hub 或每个未知谱点比例支付过大代价 |
| Proposition E.9，pp36--37 | 控制一组 cube facet centers 的共同标签价格 | 使参数门槛定量 |
| Proposition E.10，pp36--37 | $\ell\ge100\sqrt{k}$ 时 $\log_2 L\ge\ell k^{3/2}/16$ | 把几何空间中每个 cut 的节省，放进同一个谱不等式 |
| Lemma N.3，p62 | Laurent 系数的求和也满足相同渐近价格比较 | 覆盖 formal border 而非仅 exact |

每个 cut 有自己的两个 hub，但所有 half-edge terminals 固定，且把全部 hub 同时放进同一个有限 Euclidean 配置。flat 假设提供一个共同谱点逼近整个配置的距离。rank-R 项只需在两个 hub 间传一个 R-valued label，再把数据送到各固定终端。合适移动 hub 会使低 rank 项的供给成本减少。

最后比较的是

$$
\text{目标价格}\le\text{每项最大供给价格}+\text{选择项的共同标签价格}.
$$

整个过程不要求逐项正性。复杂抵消被价格对普通和的上界覆盖。

### 2.3 Contracting 分支：没有证明同一个旧割命题，而是改用计算压缩和对角化

Theorem D.2 的另一分支给张量价格上的严格收缩。Theorem F.6（p40）建立 unitriangular groups 的一致 Poincaré 控制；Theorem G.2（pp41--43）通过谱对偶性把价格不等式变成真实 tensor-network rewriting laws；后续树分解与多尺度 cuts 把任意受限时间计算切成较小片段。

| 位置 | 接口 |
|---|---|
| Theorem J.4，pp54--55 | 在许多时间尺度上同时切割计算，控制片段数、输入长度、运行时间 |
| Lemma K.2，p56 | 小电路的低次部分可通过只遍历一个 parse tree 的加权计数来求值 |
| Lemma K.3，pp56--57 | 若永久式电路太小，则得到可加速所有短通用实例的 accelerator |
| Lemma K.4，p57 | 任意域常数推迟到计数前面的指数账本，允许处理非一致建议 |
| Theorem K.6，pp58--59 | 把建议送到更大尺度，降到有限域，再以 $V=1+V$ 对角矛盾排除 accelerator |
| Theorem K.7，p59 | contracting 情形给 $2^{c(\log m)^2/\log\log m}$ 的永久式下界 |
| Proposition N.4，pp63--64 | 通过代换 $\varepsilon\mapsto\varepsilon^r$ 隔离极点与误差，再提零次系数，排除近似 accelerator |

原稿 p17 明确说明部分机器语义与资源计数只在 Lean development 中完整落实。我们读到了纸笔描述及对应接口，没有重新执行其完整形式化。

## 3. OpenAI 11 月 23 日旧稿：no-shortening/stretch

### 3.1 无缩线分支直接处理混合割

Definition 2.1（旧稿 pp4--5）允许一个对径 equality tensor 是 A 个 tensor networks 的和；每项线长最多 W，若

$$
W+2D\log_2 A<2Dm,
$$

便是严格缩线。该定义本身允许任意常数、任意抵消与不同网络布局。

若无此缩线，给 expander 图张量一个小 mixed-cut 表示，就能对每项按其割安排 hub，获得一个整体严格省线的表示，直接矛盾。这里不需要证明各项系数非负，甚至不必显式求出一个谱点。

### 3.2 Stretch 分支把几何压缩能力转成更强下界

Theorem 3.1（旧稿 p6）说：若存在严格缩线，则指定通用 VNP 家族有 $2^{n^\sigma}$ 的边界电路下界，某个固定 $\sigma>0$。核心负担是缩线规则可迭代、同时为很多通用处理器重放其自身电路，并在 arbitrary constants 与边界极限下完成对角化。其 boundary / residue / Cartier 部分专门处理“输出有限，而组成项有极点”的情形。

旧稿末尾 p26 的低次数 clique 应用采用同样二分：无缩线用较少站点的 network polynomial，有缩线才使用通用 tableau 与伸展下界。这说明把两个分支强行统一为一个大 clique→matching 归约会丢掉重要参数优势。

11 月 24 日那轮我们把 clone 恒等式接到此二分中，得到存在某固定 A 的 local-jet 推论。该 clone 恒等式经本次历史检索已确认在 11 月 4 日的 Rook_Log 记录出现；本轮应称重构、核查及应用，不应称首次发现。

## 4. OpenAI 11 月 24 日新稿：共同 Euclidean 价格成为直接外部接口

### 4.1 精确定理及模型兼容性

G Theorem 1.1（pp1--3）与 H Theorem 3.1（p6）提供以下同一个兼容价格系统。对任意有限 Euclidean 配置 P，以及任意放在这些站点上的有限维域张量：

1. tensor products 的价格相加。
2. 每个站点处的任意局部线性映射不增价格；因此站点处的 invertible local GL 变换不改变价格。
3. dimension-q wire 在 x、y 间的价格是 $\|x-y\|\log_2q$。
4. 一个共同 q-valued label 在非空有限集 P 上的价格是
   $$
   W(P)\log_2q,\qquad W(P)=\sqrt{2\pi}\,\mathbb E\max_{p\in P}\langle G,p\rangle.
   $$
5. 普通和满足
   $$
   H\left(\sum_{j=1}^{J}T_j\right)
   \le \max_jH(T_j)+W(P)\log_2J.
   $$
6. 固定格式与放置时价格的 sublevel 是 Zariski 闭集（G Lemma 2.1，p9；H Theorem 3.1(4)，p6）。

这里的“谱”还有比上述不等式更精确的含义。对正直径的固定输出站点集 P，存在标准 tensor-semiring spectral point $F_P$，使

$$
H(T)=W(P)\log_2 F_P(T).
$$

因此 F 对 direct sum 精确可加，而 H 对 direct sum 是 log-sum-exp：

$$
F_P(T\oplus U)=F_P(T)+F_P(U),\qquad
H(T\oplus U)=W(P)\log_2\bigl(2^{H(T)/W(P)}+2^{H(U)/W(P)}\bigr).
$$

不能把 ordinary sum、direct sum 和 tensor product 三种操作的公式混为一谈。若 $Q(T)$、$R(T)$ 分别是该细分 party 格式的 subrank 和 rank，则归一化与局部单调性给 $Q(T)\le F_P(T)\le R(T)$；tensor powers 给相应渐近比较，Zariski 闭包再覆盖 border restrictions。任意非零整体标量不改变价格，因为乘标量及其逆都是局部映射。对于恰有两个站点的矩阵，价格就是站点距离乘以矩阵 rank 的对数；多站点时并没有把 F 简化成某个固定 flattening rank。

兼容性很重要：增加未使用站点不改变原张量价格。因此每项可以使用不同的 hub；求和代价只看共同输出 terminals，不能把辅助点的数量错计进去。

“局部 GL”也有精确边界：它指同一个价格站点处的所有因子。把原顶点拆成多个位于不同位置的 half-edges 后，任意混合这些 half-edges 的 GL 不再是该放置下的免费局部操作。

形式 Laurent 电路输出在某个固定有限次系数空间中产生形式弧；常数项在对应 Zariski 闭包。因此这些价格闭包性质覆盖本项目允许 arbitrary constants、任意中间次数与抵消的一般 formal border 电路。H 的模型甚至允许免费 affine leaves 和仅逼近目标次数，比本项目要求更宽。

### 4.2 这直接排除旧稿的严格缩线假设

对 D 条对径 m-bit wires，目标价格恰为 $2Dm$。任意每项成本不超过 W 的供给，价格至多 W；J 项相加至多增加 $W(P)\log_2J$。用 origin star 的树上界 $W(P)\le2D$，得到

$$
2Dm\le W+2D\log_2J.
$$

因此接受新 G Theorem 1.1 后，旧稿 Definition 2.1 的 strict shortening 不可能发生。新定理提供了前一轮所需 no-shortening 的直接外部保证，不再需要依赖未知 $\sigma$ 的分支选 A。

新谱点也满足 Anthropic 的 restriction/cover-subadditivity 公理：普通和是 direct sum 的限制。对有限站点集按其共同宽度缩放，wire 距离恰为 Euclidean 距离，因此它提供 Anthropic flat 假设要求的实例。无需声称两个作者的其余收缩假设等价，或证明两篇工作相互独立验证。

### 4.3 新定理的困难在哪里

G Theorem 1.2（p3）的内容是任意域存在任意有限维的 spectral flat。它不是把各个 cut rank 平均起来。G pp2--3 给出的四点例子说明：把不同 flattening ranks 取几何均值一般不满足 direct-sum additivity，所以欧氏线长的 Crofton 表示不自动给出所需 tensor invariant。

G 的证明在 pp29--83 假设最大 flat 维数存在，先降到一个有限域并得到统一 cube exclusion；再通过两条链路反证：

- 全局使用 cube exclusion 取得 bounded-degree port graphs，并把真实网络压缩成带 tagged-permutation gates 的较小网络。
- 局部使用 cube exclusion 安排带 borrowed wires 的路由，获得误差价格可控的 tagged-permutation 实现。
- Theorem 15.1（p74）给许多计算副本的摊销缩小；Lemma 15.2（pp75--76）控制 grid 上复用 borrowed wires 时累积的价格误差。
- Section 16（pp77--83）把加速网络的 trace 分配回原处理器，在保留输入配对与预算下安排精确输出为加速输出加 identity，矛盾于严格的 error-price bound。

这个“共同价格存在性”的全局证明，是我们旧路线真正缺少的新输入。仅改进固定割估计、限制某些抵消模式或增加局部标签验证，并没有提供它。

### 4.4 一般混合割的可直接引用定理

H Lemma 3.2（pp7--8）是最直接的接口。令图 G 有 d 点、e 边，$w=\log_2q$，满足 $2\le d\le w^{1/3}$、$1\le e\le2d$。若目标图张量在至多 $2^d$ 项和的 Zariski 闭包中，每项存在一个跨至少 b 条边的割，且在该割上的秩不超过 R，则充分大 w 时

$$
\log_2R\ge\tfrac12w\sqrt b.
$$

H Lemma 4.2（pp8--9）把一般 s 门电路送进这个接口：逐块一次系数张量属于至多 $2^d$ 个平衡割项的和（或其闭包），每项秩不超过

$$
C(s+1)(d+1)^2.
$$

证明使用输出次数齐次化、逆拓扑累加 gate multiplier、首个平衡门，再按变量块集分组。没有把一般电路偷换成 set-multilinear 电路，也没有要求沿所有路径使用同一变量顺序。

## 5. 本项目可组合出的明确推论

### 5.1 expander 特化改善 H Lemma 3.2 的参数窗

给每条边单独坐标轴，终端集 $P=\{\pm e_i:1\le i\le D\}$。其共同标签价格满足

$$
W(P)=\sqrt{2\pi}\,\mathbb E\max_{i\le D}|G_i|
\le2\sqrt{\pi\ln(2D)}.
$$

设最大度为 $\Delta$，每平衡割跨至少 $\gamma d$ 边。two-hub 估计表明：若 $\log_2R$ 小于常数倍 $m\sqrt d$，每项至少节省常数倍 m 的线长。至多 $2^d$ 项的 selector 代价只为 $O(d\sqrt{\log d})$。因此

$$
m\ge C_0d\sqrt{\log(2d)}
\quad\Longrightarrow\quad
\log_2\underline L(g_{G,m})\ge c_0m\sqrt d.
$$

这里是将新原稿的共同价格机制用于 bounded-degree expanders，并把其统一对所有 b 的门槛按 $b\ge\gamma d$ 重新核算。它不是重新发现共同价格机制。

### 5.2 接回已有 clone 归约后：每个固定 A>0 都有 local-jet 下界

令 $x=\log_2N$，取 $m=c_1x+O(1)$、

$$
d\asymp a\min\left\{x^A,\frac{x}{\sqrt{\log x}}\right\}.
$$

对 expander 作 incidence subdivision，Hom pattern 只有 $h_0=O(d)$ 条边，宿主标签总量为 $\operatorname{poly}(d)2^{\Delta m}$。已有 clone 恒等式用 $\exp(O(d))$ 次匹配查询恢复该 Hom；再将匹配阶数填充到 $h=\lceil x^A\rceil$。选择 $a,c_1$ 足够小，使宿主及 padding 均小于 N。全部归约的对数开销为 $O(d+x+\log h)$，相对于 $x\sqrt d$ 可吸收。

在复数域的一般 formal border 模型中，由新 G 定理这个外部输入，得到

$$
\boxed{
\log_2\underline L(R_{N,\lceil(\log_2N)^A\rceil})
\ge
\begin{cases}
c_A(\log_2N)^{1+A/2},&0<A<1,\\[2mm]
c_A\dfrac{(\log_2N)^{3/2}}{(\log\log N)^{1/4}},&A\ge1,
\end{cases}
}
$$

对每个固定 A，所有充分大 N 都成立。特别可显式取 A=1/2，得到指数 5/4；所需外部输入不再是旧 S5 的 stretch 分支。

这也是 fixed small block 与 whole-matrix directions 的清楚区别：当 A<=1 时，小块的 permanent 可以用 $2^{O(h)}$ 电路求出；全方向的行列选择仍能承载这里的 network 下界。

### 5.3 不能无条件倒推旧变量与旧参数窗

上述 expander 估计需要 $\log q\ge C d\sqrt{\log d}$。如果旧命题固定 $d=k=\Theta(\log n)$、$q=n$，该条件不满足。不能仅凭新价格定理宣布这一旧参数窗已经闭合。

也不能直接把图张量下界改写成旧的 $\beta$、$p_{\mathrm{leg}}\notin A_E\ker B_E$ 或全部来源成本下界。需要重新证明相关线性映射、输入输出格式与成本编译能把旧允许来源送到这里控制的网络供给。任意未知的辅助线性像不自动保持目标价格或目标的 canonical half-edge placement。

### 5.4 binary-tree $\mathrm{VP}\setminus\mathrm{VBP}$ 见证可检验旧辅助变量成本

H §5，Theorem 5.1（pp10--11）：$B_{q,h}=Z_{T_h,q}$，T_h 为 h 层完全二叉树，$d=2^h-1$。普通 circuit 大小 $O(dq^3)$；当 $d\le(\log q)^{1/3}$ 时，degree-component border ABP 大小至少 $q^{\Omega(\sqrt h)}$。

取

$$
F_n=B_{n,\lfloor\log_2(2n)\rfloor}.
$$

它有 $O(n^4)$ 个变量、$O(n)$ 次数与 $O(n^4)$ circuit；通过短子树投影得

$$
\underline{\operatorname{ABP}}(F_n)\ge n^{\Omega(\sqrt{\log\log n})}.
$$

R08 原成本界为

$$
\operatorname{ABP}(p)\le C(N+M+1)^{14}\binom{2r+3}{r}^{12}
$$

本轮对原证明的纸笔重构核对了 Macaulay determinant 的最低非零扰动系数、消去重根、泛点平移及有界阶 Lagrange 恢复，未发现需要无条件 ABP 因子闭包的跳步。以 R08 的 regular cubic 完整表示假设为限，在 N,M=poly(n) 下，此 family 强迫

$$
r=\Omega(\log n\sqrt{\log\log n}).
$$

这里 M 是辅助变量总数，r 是其中按 R08 定义计数的非线性辅助方向数。所以，对每个固定的辅助变量数量上界 $M\le n^C$，非线性辅助方向数 r 都必须超过 $O(\log n)$。这里用到旧 R08 上界与新 H 的 ABP 下界两个输入；本轮纸笔审计不是该组合推论的 Lean 形式化，也不扩大 R08 表示的 regularity 和完整取值假设。

## 6. 新 C 原稿与我们直接需求的关系

C Theorem 1.1（pp1--2）声称 HC 与非二特征 permanent 的一般 degree-component border 下界为

$$
\exp\!\left(c\frac{(\log N)^2}{(\log\log N)^2}\right).
$$

它仍使用一个二分，但分支条件已是是否存在统一非线性 Poincaré port graphs，而不是旧 Definition 2.1 的 strict shortening。

- 无 ports：Theorem 3.1（p10）构造 low-degree explicit tensors；Sections 4--7 为全部 balanced cuts 同时产生更强方向节省，Sections 8--11 用 exterior/minor tensors 构造目标价格接近 star 上界的同一个 tensor。完整的“一个放置对所有割”比 Euclidean expander 两 hub 推论更强，但也更专门。
- 有 ports：Theorem 12.2（p55）给 characteristic-dependent stretched-exponential bound；Sections 13--19 包含真实网络压缩、两种公开 clocks、批量 signed counts、曲线逼近与 residue/Cartier 读取边界值。

不应把其“ports”与普通图是 expander 混同：它要求对整类谱 Hadamard 空间的所有放置都满足同一个非线性 Poincaré 不等式。

本项目全方向 jet 的明确 A 推论只需要 G 的 Euclidean prices 加 H 的平衡分解机制，不必将 C 的全部 stronger witness 技术重新移植。

## 7. 归属、证据与不能声称的事项

- 已完整核对了这里使用的共同价格公理、普通和惩罚、Zariski 闭包、one-cut supply 的几何估计，以及它们与本项目的模型和参数对应。
- 已阅读 G 存在性证明的组织与终端对角论证、Anthropic 两分支主要接口及边界处理；未独立重新实现全部路由、机器语义、Lean 证明或内核重放。因此 G 的价格存在性、S1/S5 原始重大结论仍标为外部预印本输入。
- 不能称两个 AI 实验室的论文构成独立互证。两者共享若干谱几何与压缩主题，且本轮未审计材料产生过程或所有依赖的独立性。
- 当前新三篇没有检索到关于全一基点的 local Taylor jets 或部分二分匹配 R_{N,h} 的同式定理。这里仅记录在这几篇已读取文本中的范围，不能推出全球原创性。
- clone 归约在本项目旧 Rook_Log 中已有；本轮应归为重构和复用。新的可交付贡献是清楚列出外部输入后，完成其对全方向 jet 的模型对齐、定量参数代入及边界核查。

## 8. 固定链接与下载校验

G：[固定版 PDF](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)，SHA256 `7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5`。

H：[固定版 PDF](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf)，SHA256 `5fb87fe08aba63af8258ae71d8105b6a26c94dd8fec1fe57a45e68e6303edb99`。

C：[固定版 PDF](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf)，SHA256 `a7bab8a78dfe73c3f59f190d7c6cc289c30c6340e06afaa5514621f88e62be01`。

本仓库在 `SOURCES.md` 固定来源；scope 原文快照保存在 `sources/`，便于核查当时的形式化范围。

## 9. 最终统一阶数补充

本轮最后的参数核查进一步将 §5.2 的 fixed-A 窗口统一化：存在与 h 无关的常数 c,C,H0,N0，使所有 N≥N0、H0≤h≤N/2 满足

$$\log_2\underline L(R_{N,h})\ge cx\sqrt{\min\{h,x/\sqrt{\log x}\}}-Cx,\qquad x=\log_2N.$$

先在 t=O(d) 阶做颜色筛选，再以不超过N次取值padding到h；颜色损失是2^{O(d)}，不是2^h。因此任意h(N)趋于无穷且h≤N/2均有超多项式下界。完整统一常数与host核算见 `LOCAL_JET_THEOREM.md` §5 和 `audit/LOCAL_JET_AUDIT.md` §7。该强化仍然以 G 为外部前提。

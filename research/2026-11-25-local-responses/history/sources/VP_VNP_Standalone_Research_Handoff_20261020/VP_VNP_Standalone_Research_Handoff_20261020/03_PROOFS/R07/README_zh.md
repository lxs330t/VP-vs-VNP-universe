# VP/VNP · FRO 第七轮研究包

日期：2026-10-19。域：复数域，特征零，非一致、无除法算术电路。

本轮完成了五分支推导与独立审查。**没有证明 VP≠VNP，没有得到 permanent 的超多项式下界，也没有主张新颖性或外部同行认证。** 主要成果是闭合了一个保留真实共享计算的连续变量模型，并排除了若干具体证书机制。

## 最重要的正面结果

若电路有 m 个非标量乘法门，写成

\[
z_a=u_av_a,\qquad p=c_0+c_X\cdot X+c\cdot z,
\]

其中 u、v 是物理变量和先前寄存器的仿射函数。构造三次作用量

\[
\mathcal A(X,z,\lambda)=c_0+c_X\cdot X+c\cdot z+
\sum_a\lambda_a(u_av_a-z_a).
\]

其辅助驻值方程同时给出正向寄存器和反向伴随量；辅助 Hessian 在所有点的行列式恒为 \((-1)^m\)。因此，共同实现不是额外假设，而是每个电路都能显式提供的证人。

反过来，任意有小电路的作用量，如果在一个辅助种子处非退化，且驻值输出是次数至多 d 的多项式，则精确截断 Newton 迭代重构一个小电路。设 M 为辅助维数，L 为作用量乘法成本：

\[
\operatorname{MC}(p)=O\big(((M+1)L+M^3)(d+1)^2\big).
\]

令 ν(p) 为“完整驻值输出恰好等于 p”的三次非退化表示的最小辅助维数，则

\[
\nu(p)\le2\operatorname{MC}(p),\qquad
\nu(p)\le2(\mu(p)+1).
\]

对变量数、次数均多项式有界的族，ν 多项式有界当且仅当该族在 VP 中。这是严格重述和研究接口，并没有消除原来的显式下界难点。

## 比 ν 更便于直接做消去的接口

考虑所有满足

\[
A_Y(0,0)=0,\qquad A_{YY}(0,0)=I_M
\]

的三次作用量。它们构成单一系数仿射空间；设参数为 a。定义

\[
\Gamma_{N,M,d}(a)=H_d[A_a(X,Y_a(X))].
\]

这里 Y 是零种子处的唯一形式驻值分支，H_d 取物理次数 d 的齐次部分。

- Γ 是全局多项式参数映射，d≥2 时坐标对参数的次数至多 2d−2，且此界可达。
- 所有至多 m 个乘法门的齐次输出都由 M=2m 的 Γ 覆盖，包括复用、相消和所有拓扑。
- 原始电路参数族整体经一个全局多项式映射因子化到 Γ；特殊双曲 Hessian 结构保证无需参数平方根或分母。
- 对固定作用量参数，每个 Γ 像点的非标量乘法成本为 O(N²+M²(d+1)²)。通用输出在参数也作为输入时，普通电路大小有 O((N+M+1)³(d+1)²) 的保守上界。
- 只取有限 jet，无须假设完整驻值函数是多项式。这与 ν 的完整输出定义不同；未证明同一 M 下二者的像相同。
- 紧凑生成 Γ(a)(X) 的电路不意味着可低成本列举它的指数长系数向量。

因此下一步可以直接研究 Γ* 的核及其物理 GL_N 表示分解。仍未找到 permanent 违反的、对所有小作用量都成立的预算约束。

## 三个应保留的失败结论

1. **加导数坐标不能增加同次数系数测试的能力。** p→(p,∇p) 是分裂线性嵌入；梯度单独也可由 Euler 恒等式恢复 p。要研究的是实现证人，而不是重复编码输出。
2. **非线性 apolar syzygy 的存在或原始数量不是一般电路障碍。** 已知 permanent/determinant 首次区别在 n=4；但容易计算的 det_a·det_b 已有 Θ(n⁸) 个相应关系，多于 permanent 的 Θ(n⁶)。把所有 Koszul 关系一概商掉也会删去已知的 permanent 区别。
3. **square-zero 锥维数和最高维分量也不够。** 对 n≥4，循环匹配单项式之和加 2det_n 是 concise、完整匹配支持的 VP 族，却与 permanent 有相同的 square-zero 维数 n 和相同的 2n 个最高维行列分量。更细的 scheme、较小分量及联合结构未被排除。

另一个校准是 q_N^m：其全部 catalecticant 达到最大秩，却有 O(log m) 的共享状态上界。Gaussian Gram 证明已重构；此满秩事实和相应复杂度用途已有文献。

## 新近文献的直接启发与迁移边界

Narayanan 的 2026 年 7 月工作 `Arithmetic circuit lower bounds from sumset expansion` 将 elusive-map 的充分条件化为迭代 sumset 展开，并得到指定低深度范围的结果。它没有解决 VP/VNP。

我们补充了一个直接迁移障碍：entrywise-weighted permanent 的系数族 Ψ(T) 本身就是从 C^(n²) 出发的 degree-n 多项式映射。Γ 的粗参数预算 P≥n²、次数预算 2n−2≥n，因此 Ψ 不可能避开**所有**这种维数和次数的映射。应争取的是避开**这个特定的 Γ**，利用其真实驻值递归约束；单纯参数计数和全 elusiveness 条件不会自动提供该结论。

## 阅读与复用

- `report/VP_VNP_FRO_Round7_20261019.pdf`：英文整合稿，含主要定理、详细推导、反例、来源及下一步证明链。
- `report/main.tex`：可编辑正文。
- `agents/model.md`：M1–M8，完整模型、自动微分、Newton、ν、Γ 及全参数归一化。
- `agents/identities.md`：syzygy、Gaussian 最大秩、strength 桥梁及其上限。
- `agents/representation.md`：apolar 乘法、共同谱盲区、square-zero 几何、完整支持反例及最新 elusive-map 对照。
- `agents/targets.md`：per/det 精确数据、Johnson 图局部证明、易算控制族。
- `agents/audit.md`：独立审查和模型边界。
- `tests/`：六个标准库精确计算脚本及 JSON 记录。有理数计算与有限域佐证明确区分。
- `sources/SOURCE_LEDGER.md`：一手文章来源和使用范围。
- `CLAIM_LEDGER.json`：结论状态、证明位置及未闭合依赖。
- `NEXT_ROUND.md`：可直接交给新 work 的任务约束。
- `history/`：上一轮 ZIP 原样保留。它包含更早的材料，未在本轮逐项重新审计。

从 ZIP 根目录运行 `python3 reproduce.py` 可重跑本轮精确检查。`targets.py` 进行多重分次块上的有理消元，耗时通常高于其他脚本。编译正文需 pdflatex；连续编译两遍即可更新交叉引用。

## 尚缺的核心定理

要得到 VP≠VNP，需要排除 permanent 的每一种多项式规模电路，而不只是某个固定预算或 determinant 的特定模型。通过 Γ 路线，一个充分条件是随预算构造系数测试 F，使

\[
\Gamma_{n^2,M,n}^*F=0,\qquad F(\operatorname{per}_n)\ne0,
\]

且预算随 n 足以排除每个固定多项式规模。这样的 F 还未构造。多项式测试消失在像的 Zariski 闭包上；不能把 exact image 与闭包、支持条件与闭包交自动互换。

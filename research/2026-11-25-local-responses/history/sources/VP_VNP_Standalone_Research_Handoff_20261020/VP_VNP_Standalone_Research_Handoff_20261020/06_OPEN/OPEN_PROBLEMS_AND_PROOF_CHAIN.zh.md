# 尚未闭合的主证明链

本文件只列未决目标与已经成立的桥梁，不把候选关系当作存在定理。完整已得结论见主稿、151 条账本及原始证明。

## 1. 最终目标和已经可用的等价

目标为 permanent 不属于复数域的一般非一致 VP。令 n 为矩阵大小，N=n²,d=n。最终须证明
\[
\forall c>0\ \forall n_0\ \exists n\ge n_0:
\operatorname{MC}(\operatorname{per}_n)>n^c.
\]

已有内部证明给下列多项式规模等价，常数和转换细节见 R04、R07：

\[
\begin{aligned}
&\text{poly-size arithmetic circuits}\\
&\quad\Longleftrightarrow\text{poly-dimensional homogeneous shared realizations}\\
&\quad\Longleftrightarrow\text{poly-dimensional regular cubic stationary representations}
\end{aligned}
\]

这里变量数和输出次数都多项式有界；共享状态定义包含输出 slot，驻值分支的**完整值**必须是目标多项式。转换没有把任意形式隐函数都变成完整多项式。

更具体地，\(\nu_{crit}(p)\le2\operatorname{MC}(p)\)，而 \(\nu_{crit}\)、N、d 多项式有界通过 Newton converse 给普通电路多项式上界。因而证明 permanent 的 \(\nu_{crit}\) 非多项式有界足以分离。这是重述，不是降低了已知难度的证明。

## 2. 三条路线共享的缺口

| 路线 | 已有对象 | 仍须证明 | 不足以替代它的东西 |
|---|---|---|---|
| 实际共同状态 | all-profile 拼接、minimum Hankel、mu 及 support-zero source | 所有小实现共同满足且 per 违反的增长型联合约束 | 某个预选 lift 的大 rank、单独存在的块、独立选择的尾部 |
| 三次驻值 | m 门→2m 辅助的全局 regular lift；反向 Newton | 对所有小 cubic actions 的辅助规模下界 | 某个自然表示很大、原始辅助 Hessian 谱、一般 CCR |
| 系数证书 | centered Psi 或 Gamma 的实际系数拉回 | 每个多项式预算的非零核元素 F，且 F(per)≠0 | 只证明核非零、source multiplicity 大或 generic image 维数小 |

最核心的箭头是
\[
\text{small shared implementation}
\ \Longrightarrow\ \mathsf C_{n,s}
\quad\text{and}\quad
\mathsf C_{n,s}(\operatorname{per}_n)\text{ fails},
\]
其中条件必须同时覆盖所有合法小实现，并随着预算 s 增长保持可用。当前没有给出这样的超多项式分离条件。用户提出的“同一套小共享状态”已在模型转换中真实实现；尚未实现的是可区分 hard target 的新强制关系。

## 3. 可精确定义的证书任务

令 \(W_n=\operatorname{Sym}^n\mathbb C^{n^2}\)，令 Gamma 为 R07 实际 normalized critical-jet map。对预算 M 和系数测试次数 k 定义
\[
T_{n,M,k}:\operatorname{Sym}^k(W_n^*)\to\mathbb C[a],\qquad
T(F)=F(\Gamma_{n^2,M,n}(a)).
\]
研究目标不是抽象任意等变映射，而是这个精确拉回。若找到
\[
F\in\ker T_{n,M,k},\qquad F(\operatorname{per}_n)\ne0,
\]
则 permanent 不在该 Gamma 像的 Zariski 闭包中。由于 m-product 电路被 M=2m 覆盖，得到相应一般电路下界。

要分离，需例如对每个 c 在无限多 n 上完成 M=\(\lceil2n^c\rceil\) 的排除。k 可以增长；若要求可高效构造/求值，须另算测试复杂度。固定 k 在预算增长后会遭遇已证饱和机制。

该证书路线要求闭包 nonmembership，比仅排除 exact image 更强。VP≠VNP 本身不保证选定 Gamma 像一定可用多项式方程分离；若难点来自非闭像内部的精确性，需换证书而非偷换 exact/border。

centered Psi 应作为并行比较接口：参数数更小，真实同预算，参数次数同为 O(d)。每个 Gamma 候选若只使用“参数数和次数”两个粗数据，应立即检查是否已被 Psi 的旧论证覆盖。只有真正利用 regular stationary compatibility 的关系才可能新增信息。

## 4. 仍须攻克的小结构

1. **实现约束的提取。** 从 unit-triangular forward/adjoint 或 normalized recursion 提取对整个小辅助空间成立的关系，不能把局部秩二约束当作已经消去后的输出恒等式。
2. **复杂度随预算的控制。** 推导次数、copy 数、辅助状态和 Young-row 资源的定量关系，避免高阶一开就多项式饱和。
3. **真实重数像。** 计算 actual pullback 的 kernel/image 方向，而非只数 plethysm 出现次数；保留 Gram 和非正交基。
4. **目标非消失。** 给 permanent 的精确公式、表示方向或递归；随机样本和非零源重数都不够。
5. **复用与相消鲁棒性。** 不能免费 set-multilinearize 所有中间门；需要 final-output bad-coefficient radical 或更强等价建模。
6. **跨规模增长。** 有限 n 的成功须有归纳、组合或放大定理，且实际成本常数不吞掉下界。先前重复 copy 不是有效放大。
7. **几何范围。** 支持限制、闭包、消去、正则分支及辅助坐标 gauge 的每个交换都须证明。

这些小问题不是独立收集的清单。1–3 形成 easy-side 必要条件，4 给 target-side 违反，5–7 确认覆盖及量词；少任一环都不能闭合总证明。

## 5. 现有 R05 结果到底贡献什么

梯度纤维桥将共享实现成本与复数代数几何直接相连，是可实际推导多项式下界的桥，不应被忽略。其容量形式
\[
\delta^{D_{sl}}\le 2^s\binom{s+D_{sl}}{D_{sl}}
\]
反演只能给 O(N log d) 量级的数值下界。对 permanent，标量机制上限是 O(n² log n)。这既不限制真实 complexity，也不限制全部 FRO，但说明该标量不等式单独不足。

后续若沿它推进，须保留多个纤维/切片在同一实现上的相关性，或保留 module、scheme、乘法和兼容方向；仍需新的 universal cost bound。仅将同一个标量重复相乘可能与重复使用状态的电路同时放大，不自动改善成本反演。

## 6. 阶段贡献的分级

每个新结果应归类为：模型转换、有限校准、失败机制定理、受限模型下界、一般电路固定预算下界、或超多项式量词定理。前四类可以很有价值，但不能写成已接近完成分离的定量结论。当前总体端点停在前几类与带文献输入的多项式下界；最后两条增长型桥梁尚未闭合。

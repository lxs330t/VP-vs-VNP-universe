# Next research round: certified decision compression beyond the current quadratic quotients

Updated 2026-11-25 after Round 6. Read [the latest complete report](research/2026-11-25-pnp-round6/ROUND6_REPORT.md), [claim ledger](research/2026-11-25-pnp-round6/CLAIMS.md), and [reproducible code](research/2026-11-25-pnp-round6/README.md). Preserve all historical research files. Write new material in English and report to the user in Chinese. Existing authorization covers publishing current and subsequent research to this repository; inspect the current head and use an expected-head update.

## Completed checkpoint

- Exact one-bit Boolean projection and its explicit forward identities; attribution to Greve–Raddum–Fløystad–Ytrehus is established.
- Sharp degree growth and the combined degree/hidden-bit/branch inequality. These are representation bounds on an easy punctured-cube predicate.
- Full semantic translation group from an exact affine hull; a sound subgroup from a certified outer hull; an explicit polynomially checkable sparse-identity certificate interface.
- The common-radical/output-image quotient, reversible quadratic shear, exact free-bit multiplier, and polynomial witness lift. The implemented composite algorithm alternates it with ElimLin and then uses scalar quadratic Fourier sums.
- A separate decision-only algorithm for a supplied product-orbit decomposition A(x⊙y)=b, optionally with a checked supplied affine scrambling. The quotient labels satisfy As=b, while exact counting retains weights 3^(k−|s|).
- Exact resource accounting for equivalence/certificate checks; high-rank criterion coNP-completeness on easy surjective maps; Boolean matrix-completion obstruction for varying derivative blocks.
- Targeted independent recheck of Round 4–5 dependencies, independent new proof/code reviews, and seven executed finite verification programs.

Do not relabel these as unperformed future work. Established ElimLin invariance, scalar quadratic Gauss sums, the exact elimination theorem, and classical product-degree mechanisms are not new discoveries of this project. General P versus NP and unrestricted VP versus VNP remain open.

## Primary next lift: varying derivative blocks with certified sections

For a known common isotropic input block U, write Q(w+u)=a(w)+D(w)u. The constant-matrix case is completed by the radical/output quotient. For varying D(w), fixed-w consistency is linear, but finding a suitable Boolean w can be NP-complete, even when U is huge and explicit.

Choose a concrete structural subclass extending the constant case, preferably one reached from a nontrivially coupled circuit/SAT family. Construct domains and witness sections rather than merely assuming they exist. Charge:

1. The time to discover the decomposition from the actual input.
2. The number and description sizes of domains.
3. The construction and deterministic verification of right-inverse/consistency certificates.
4. The residual constraint size, any degree growth, and final nonemptiness readout.
5. The full composed witness lift, represented as an explicit circuit or list when expanded degree would grow.

A general symbolic rank test over an extension field is not enough: [[z,z],[1,z]] has formal determinant z^2+z but no invertible Boolean evaluation. A large isotropic block is not enough: M(w)V=I embeds Boolean matrix completion. A universal complete semantic merge oracle is not an allowed free primitive.

## Parallel positive target: complete orbit normalizers

The product-orbit example suggests studying supplied or effectively discoverable affine generator families with a polynomial-time normal form, an explicit section, and tractable residual constraints. Prove orbit completeness, not merely generator invariance. Separate a many-to-one decision normalizer from a bijective coordinate change with constant free-bit multiplicity; the former can have nonuniform orbit sizes which must not be silently discarded in counting.

Any recognition claim must be proved and implemented. Checking a supplied affine product decomposition is polynomial, but general recognition is not established. A short arbitrary witness map is not automatically a short certificate of its universal soundness.

## Controls and universal gap

Retain the punctured cube, quadratic graph equations z_i+x_i y_i=0, globally coupled product labels A(x⊙y)=b, homogeneous systems with the zero witness, and code-derived easy surjective maps whose universal high-rank certificate is hard to check. A strategy that fails on these can still be a useful restricted algorithm, but its failure is not evidence of intrinsic decision hardness.

To reach P=NP requires a uniform polynomial procedure on arbitrary encoded SAT inputs, including construction and readout. To reach P≠NP through a proposed restricted normalizer requires a justified bridge to all polynomial-time Boolean algorithms or a direct universal argument. No such bridge is supplied by the current parameter bounds. Universal polynomial-size exact-hull certificates of the specified type would imply NP=coNP; no converse for that particular proof system is claimed.

## Deliverable for the next independent round

Close one explicit extension lemma, construct and check its algorithm, or produce a definitive counterexample to the proposed closure property. Include primary-source attribution, complete quantifiers and representation costs, independent review, and finite exact controls. Publish the English result and verify the actual remote commit. Do not claim an unattended background or scheduled process unless one has actually been created.

---

## Earlier handoffs, preserved for history

# Next research round: P vs NP

Updated 2026-11-25. Read [Round 3](research/2026-11-25-pnp-round3/SWAP_PURITY_AND_CANCELLATION.md). Preserve all existing research files. Write new repository material in English and report in Chinese.

The exact weighted specialization, boundary merge, fixed-cut support rank, swap-purity theorem and mixed-cut norm bounds are completed. Do not repackage them as future tasks. The full Boolean question is open. The old graph-tensor signed rank problem with unbounded cancellation is also open.

Next focus: decision-specific representations preserving existential projection without universal weighted queries. A general polynomial-time simulation into small universal linear states or polynomial-mass balanced decompositions is already ruled out by the easy independent-set control. Test any proposed new invariant on arbitrary overlapping Boolean gates, threshold readouts, adaptivity, and the actual rank-two SAT reduction. For the old algebraic route, derive a source-generation-specific mass bound or a cancellation-insensitive certificate; polynomial bit length does not imply polynomial mass. Provide an actual proof or counterexample and full costs, not an unsupported sufficient conjecture.

## Previous Round 2 handoff (preserved)

# 后续研究交接：P vs NP 主目标

更新：2026-11-25。用户已明确授权本研究线当前及后续结果上传本仓库；继续保留远端新改动，使用 expected-head 更新，不重复询问授权。

## 本轮已经完成

第二轮目录：[research/2026-11-25-pnp-round2](research/2026-11-25-pnp-round2/README.md)。

- 任意多项式低秩扰动的统一 $D_{k,d}$ 来源界、border 和完整系数误差。
- 逐行线性共享通道的 apolar/Grassmann $2^k\binom{2d}{d}$ 预算，取与 $D$ 的较小者。
- 任意多项式 rank-one 扰动的值加方向导数解释及两项 border 表示。
- 局部非负秩至多二的 SAT 正系数接口，包含精确重数。
- 共同字典的双占据数乘法闭包、精确读取，以及显式非负字典的类型 ILP/FPT 判定。
- RH 原始 git 固定版本的定向研读、共同空间迁移与四维同步反例。
- 两条独立解析审计、有限精确复算与文献归属核查。

这些任务已执行，不要再把它们列成尚待开展的下一步。

## 首要问题：共享表示能否维护同步交集

候选对象为共同选择空间上的
$$
\operatorname{tr}(P_yP_z),
$$
其中两个投影必须引用同一个分支向量。frame 控制 $P_y+P_z$ 的覆盖不能替代产品重叠：现成反例
$$
P_y=\operatorname{diag}(0,1,1,0),\quad
P_z=\operatorname{diag}(1,0,0,1)
$$
具有 $P_y+P_z=I$ 与 $P_yP_z=0$。

下一次可执行的最小提升：

1. 选择一个允许重复分支变量、明确共享关系的受限网络族。
2. 写出它的共同代数/商及状态，不得直接把指数真值表当作低成本输入。
3. 完整计算两次乘法和一次 Boolean 消去。
4. 证明其仍能恢复上述同步读取，或给出最小闭包反例。
5. 记录构造时间、状态维数、系数位长、合并与读取总成本。

正面模板是本轮双占据数卷积和“先在共同代数组合，最后一次线性读取”。必须解释自适应商怎样选、是否有效构造、怎样保留相关项。

## 可并行的纯代数子题

本轮 apolar 乘法配对一般满秩 $\binom{2d}{d}$，所以不能仅凭读取泛函支撑有 $2^d$ 个位置便压缩。但特定来源中的左右因子可能落在特殊子空间；可以尝试严格刻画可达子空间及限制配对秩。

另一方向：从任意多项式 rank-one 的切向公式继续研究更高 $d$。一般 $d$ 的 Grassmann 强化目前仍要求逐行线性与常数右因子。不要未经证明撤掉这个条件。

## 必须保留的便宜对象及边界测试

- $\prod_b\operatorname{per}_3(X_b)$ 有线性大小算术电路，却有高受限表示成本。
- 一般线性 determinant 的排列支持投影可以等于 permanent；投影读取不免费。
- 有理 rank-one 扰动能直接隐藏 permanent；多项式假设不可丢弃。
- 非负 rank-one 的正性由两次匹配解决。
- 非负两单项式因子类由冲突 2-SAT 解决；signed 类可发生抵消。
- SAT gadget 的局部秩至多二不意味着共同字典小。
- 大共同字典秩也不证明困难：$A_i=e_ie_i^\top$ 仍有 $\Lambda=1$。
- 忠实表示整个 Boolean 代数需要指数载体，但不能据此排除符号或数据自适应算法。

## 通向一般问题的两条未闭合箭头

证明 P=NP 需要任意 SAT 实例的统一多项式构造、合并和恢复过程。证明 P≠NP 需要对全部 Boolean 计算成立的普适模拟或直接不变量。把受限来源、固定读取或某一正表示模型排除，不自动完成后一条箭头。

本轮定理不依赖 O/A 或 RH/GRH。RH 研读与公开 kernel 核验记录是外部来源；本项目没有重跑整个形式化工程。继续使用 lift-proof-structure、riemann-proof-universe、discover-physical-insight 的实际研究动作：精确最小提升、主动反例、独立证明审计、读取预算和文献归属。

## 交付要求

完成一个最小一般命题、实际算法或具体反例，形成带完整量词和证明的研究记录。独立复核关键新步骤；有限计算用于校验，不替代一般论证。成果直接上传本仓库并核验实际远端提交。一次交接不表示后台定时任务已创建。


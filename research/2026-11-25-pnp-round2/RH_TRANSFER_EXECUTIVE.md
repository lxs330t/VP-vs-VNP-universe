# RH 结构迁移：本轮摘要

**实读范围。** 固定 `leanprover-community/riemann-hypothesis` 原提交 `40e56bab026552e089d7afcfeff08d2defb9c005`。读了 `src/` 内的 `Main.lean`、`Statements.lean`、`Supplements/Kernels/MainTheoremsAll.lean`，及 `Formalism/HarderNarasimhan/StatementFrameF.lean`、`Formalism/CorankShare/StatementFR.lean`；另核对工具链和 Mathlib 的 RH 定义，阅读作者声明及人类指南相关章节。没有通读整个工程。

**验证范围。** MIT 等公开记录报告编译、独立 kernel 和命题匹配通过；我们读了日志，没有重跑 kernel。Rubinstein 指南仍依赖十三项待展开前提，这是该文稿的完成边界，不能说成 Lean 主定理用了十三个未证明公理。核验主结论涉及 RH 与 Dirichlet L 函数的 GRH。

**可迁移结构。** 多个局部实现进入同一目标空间，保持正确配对和规范化，再用混合 Gram 块及全局二阶矩控制联合像。它不要求像两两正交；还须核算每次提升的收益与累计损失。

**Boolean 缺口。** 本轮共同选择空间上的反例为

$$
P_y=\operatorname{diag}(0,1,1,0),\quad
P_z=\operatorname{diag}(1,0,0,1).
$$

虽然 $P_y+P_z=I_4$ 是完美 frame，$P_yP_z=0$。联合像覆盖不保证同一选择同时满足两侧；目标需要产品重叠或混合矩。

**已完成的正结果。** 行局部低秩扰动的 Grassmann 证书把共享通道放进同一平衡偶次代数，维数为 $\binom{2d}{d}$。先在其中完成全部块的组合，最后只施加一次全局线性泛函，来源预算成为 $2^k\binom{2d}{d}$，避免逐块重复支付代数维数。这具体实践了“共同载体、保持组合、全局一次读取”。受限模型定理已有完整证明与独立审计，不以 RH 为前提；一般电路到该来源模型的转换仍未闭合。

来源与边界见 [研读报告](RH_SOURCE_AND_TRANSFER.md)；证明见 [独立审计](INDEPENDENT_SOURCE_AUDIT.md)。

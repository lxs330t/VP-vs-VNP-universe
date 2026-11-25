# 几何分支原文阅读记录

本分支的 sum-rank 三角不等式、偶环/路径精确反例、恢复算子低秩核均在 geometry_results.md 中给出独立证明。下面严格区分文献定理和迁移判断。父代理在最终引用前应自行 open 对应 URL。

## 1. Karam：切片秩分解的零关系和 sunflower

Thomas Karam, **Small Sunflowers and the Structure of Slice Rank Decompositions**, arXiv:2308.07101v1, 2023；ITCS 2024, LIPIcs 287, article 67。

- 原文：https://arxiv.org/pdf/2308.07101
- 正式会议原文：https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.67/LIPIcs.ITCS.2024.67.pdf
- 本分支来源 ref：turn739view0；命题段落 turn748view0、turn748view1；结尾问题 turn748view2。

已核对：Definition 3.1 / Proposition 3.2 将切片分解的零恒等式写成带共同一变量因子的 zero form。Theorem 3.3 在任意域适用：d+1 个分解的每个特殊坐标的一变量因子空间若构成真正的线性 sunflower，则可把分解收缩到 sunflower 中心。这里要求花瓣与中心联合直和，不是仅两两交相同。Theorem 3.5(1) 的有限个最小分解空间结论明确假设有限域；3.5(2) 的同一一变量因子之间零关系结论无此限制。

**迁移判断（本轮分析）。** 这是“同源因子如何约束精确抵消”的直接相关技术。它的坐标结构是一变量切片；任意平衡跨切分因子不满足该结构。将每个 S 当作一个新坐标会重复/重叠原变量，不是合法归约。原文 Question 8.4 本身询问 partition rank 的类似定理；本轮未查得可支付目标参数的普适混合切分扩展。因此不应把该结果表述为主修正预算已经有文献支持。

## 2. Recht–Fazel–Parrilo：仿射矩阵秩最小化

Benjamin Recht, Maryam Fazel, Pablo A. Parrilo, **Guaranteed Minimum-Rank Solutions of Linear Matrix Equations via Nuclear Norm Minimization**, SIAM Review 52(3) (2010), 471–501；arXiv:0706.4138。

- 原文：https://arxiv.org/pdf/0706.4138
- 本分支来源 ref：turn739view1；Definition 3.1 与 Theorems 3.2–3.3 原文 turn748view3、turn740view1。

Definition 3.1 在所有 rank≤r 矩阵上要求 Frobenius 范数的受限等距。Theorem 3.2：δ_{2r}<1 保证秩≤r 可行解唯一。Theorem 3.3：δ_{5r}<1/10 保证核范数最小化恢复该解。原文约束是线性矩阵方程，和本轮固定 Q 后的仿射 sum-rank 形式相近。

**迁移失败点（本轮已证）。** geometry_results.md 第7节给出合法单项式在两切分间转移形成的精确核，其 sum-rank=2。因此该结构化算子不满足统一的严格低秩受限等距下界。不能直接搬用矩阵感知/随机矩阵恢复结论。必须先对合法转移商空间建模；本轮没有把这个步骤完成。

## 3. Draisma–Karam：高 partition rank 的有限子张量见证

Jan Draisma, Thomas Karam, **On Subtensors of High Partition Rank**, arXiv:2303.03485v1, 2023。

- 原文：https://arxiv.org/pdf/2303.03485
- 本分支来源 ref：turn756view0。

已读 Theorems 1.1、1.3 及证明框架。Theorem 1.1 对任意域给出随固定张量阶数 d 的多项式见证规模：如果所有足够小的子张量 partition rank≤r，则整个张量 partition rank 有一个关于 r 的多项式上界。Theorem 1.3 用低秩集合上的消失多项式产生这种见证。原文同时明确区分低 partition rank 与其 Zariski 闭包，不能默认它们相同。

**迁移判断。** 本轮需要 k 随 n 增大，并且只允许平衡切分及一致性支撑。事实上取单条边作切片，普通 unrestricted partition rank 对任何本轮图目标都至多 n²，所以它本身不可能提供所需超多项式下界。固定 d 的多项式性本身不够；还需要核查 d=k 时指数和常数增长、以及平衡切分限制是否保留。该论文没有直接给出任意真实 DAG 的修正秩上界。

## 4. Karam：分割秩之间的共同细分

Thomas Karam, **The Interplay between Bounded Ranks of Tensors Arising from Partitions**, arXiv:2310.11356v1, 2023。

- 原文：https://arxiv.org/pdf/2310.11356
- 本分支来源 ref：turn756view1。

这是旧包已使用的参考，本轮只作校准，不将其重新包装为新结果。论文通过 fragmentation 描述多类分割秩有界时另一分割秩有界的条件，也给恒等张量乘积的幂次下界。对本轮其意义是：跨切分抵消一般确实需要共同细分，不能只对每个切分分别做普通矩阵秩论证。但定性有界性或固定阶数幂次下界不等于 k=Θ(log n) 时可支付的 L^{O(log k)} 预算。

## 5. 发现但未据此主张定理的方向

曾检索 sum-rank coding、secant/joins、matrix rigidity/matrix completion 文献。有限域 sum-rank 编码的定义与此一致，但编码恢复常需要特殊测量/最小距离，不能替代这里的结构化零和条件。一般 secant/投影非闭性只提醒精确秩和边界秩须分开；本轮精确反例和三角不等式完全不需要取闭包。没有把未读原文的搜索摘要当作数学依据。

## 6. Lampert–Moshkovitz：determinant 的 partition rank（2026）

Amichai Lampert, Guy Moshkovitz, **Slice Rank and Partition Rank of the Determinant**, ITCS 2026, LIPIcs 362, 90:1–90:15, DOI 10.4230/LIPIcs.ITCS.2026.90。

- 出版者原文 HTML：https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.90/LIPIcs.ITCS.2026.90.html
- 全文版本：https://arxiv.org/abs/2509.06294
- 已读 Theorem 13 完整证明，Remark 14、Theorem 16。来源 refs：turn758view1、turn759view0。

Theorem 13 给 \(\operatorname{prk}(\det_n)\ge\log_2n+1\)。它选取分解中的最小变量块，共同杀死该块的因子；线性代数确保可用线性无关输入向量，det 的 SL_n 对称性把它们转成标准基，于是剩下较小的 determinant。Remark 14 明确指出这种单次仅保证杀掉一项的归纳至多给对数级下界。Theorem 16 给出 det_4 的三个二二切分乘积展开。

**本轮迁移校准。** geometry_results.md 附录 A 独立证明 d≥3 复制张量的半边局部稳定变换只能是共同标签置换及对角缩放。该结论不主张首创，仅说明上述任意 SL_n 标签归一化不能原样迁移到三度图顶点；新的图目标消去操作必须另行证明能保存目标。

书目信息复核：Recht–Fazel–Parrilo 的 SIAM 官方 DOI https://epubs.siam.org/doi/abs/10.1137/070697835；Karam ITCS 官方记录 https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2024.67。


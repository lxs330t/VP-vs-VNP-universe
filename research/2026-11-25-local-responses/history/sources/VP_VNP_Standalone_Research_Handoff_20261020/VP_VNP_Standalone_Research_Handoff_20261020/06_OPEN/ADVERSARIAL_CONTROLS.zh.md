# 必要反例与停止规则

每个新指标先过本表，再投入大规模表示计算。表中“失败”只针对相应机制，不是整个 FRO 范式不可能。

| 候选简化 | 已有控制族或事实 | 应作的判断 |
|---|---|---|
| 所有易算多项式的 canonical derivative/catalecticant ranks 都小 | q^a=(Σx_i²)^a，成本 O(log a)，middle catalecticant 满秩 | 原始 rank 不能直接由成本控制 |
| 任意一个树 lift 的 Hankel rank 大即可 | 易算乘积可有预选 lift 的指数 rank | 必须对所有合法 lifts 取最小 |
| 只看 perfect-matching 系数，任意高阶足够 | ∏_iΣ_jt_ijx_ij 与 weighted permanent 的 matching 坐标完全相同 | 必须控制最终坏支持系数为零 |
| 先取闭包再交支持总等价 | 一般集合的闭包/交不交换，且已有退化警示 | 证明特定模型等价，否则用正确 radical |
| 固定 coefficient degree/copy-locality 可覆盖任意预算 | k 个纯幂/k-sparse 模型给已证饱和 | 提升增长参数并给新成本分析 |
| generic/full Gram spectrum 可以分 per/det | 符号对角酉共轭给完整谱一致 | 分析实际群块方向和联合乘法 |
| 更大的 apolar Hilbert function 代表更难 | per/det 同 Hilbert function；Gaussian powers 很大仍易算 | canonical module dimension 不等于 realization complexity |
| square-zero cone 维数 n 代表 permanent hardness | n≥4 的 concise、full-support VP 族 h_n 有同维数和最高维分量 | 必须证明更多 joint structure；不能夸大为完整 scheme 相同 |
| raw beta_2,4 或 nonlinear syzygy 数代表成本 | cheap determinant-block products 的数目超过 permanent | 原始计数失败 |
| 商掉全部 Koszul relation 可修复 | 已知 permanent-only 类本身为 Koszul | 会连目标区别一起删除 |
| arbitrary small regular implicit system 给 hard output | Newton converse：多项式次数有界的完整 critical value 仍可多项式重构 | 隐式化本身不制造复杂度 |
| regular branch 自动完整多项式 | Catalan 例 A=y²/2−xy−y³/3 | 保留完整值的次数承诺，或只谈 finite jet |
| 任意 auxiliary Hessian 特征值都内禀 | 线性坐标变换是合同 S^TKS，允许添加独立二次变量 | 建立 gauge/stabilization 协变且有预算的量 |
| weighted-per map 应是 full elusive | 它自己是 n² 参数 degree-n map | 只能问规避特定小模型像 |
| scalar fiber bound 可能自动变超多项式 | 已证反演数值上限 O(N log d) | 需要更丰富的相关结构 |
| 加更多 copy 自动放大下界 | R05 朴素 copy-amplification 反例、R06 饱和 | 必须给保留共享成本的放大定理 |

同样必须测试：determinant、Fermat sums、row products、disjoint block products、非齐次相消实例、maximal-degree powers、合法除法且有可去极点的程序。每个测试要用相同输入维数、次数、支持和成本约定，不能通过改变模型让对照失效。

停止规则：若指标只对方便子类成立、被某个廉价 VP 控制族违反，或目标本身已落入放宽像，就记录精确反例及失败范围，停止把该指标宣传为总下界候选。若小模型计算找不到关系，结论仅是该范围无证书；不能由有限失败推断全范围不存在。

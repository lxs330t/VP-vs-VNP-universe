VP/VNP × 函数—表示论—算子：第六轮研究包
日期：2026-10-19

先读结论
本轮没有证明 VP≠VNP，也没有得到新的渐近超多项式下界。已闭合的是：实际共享状态模型与电路成本转换；若干候选证书机制的严格限制；保留输出零系数的修复；以及 3×3 匹配支持三次多项式的完整状态复杂度分类。正面有限结果与 slice strength / 支持覆盖方法有直接文献先例，不宣称新颖性。

建议阅读顺序
1. VP_VNP_FRO_Round6_20261019.pdf：13 页英文数学报告，含符号表、定理、证明与适用范围。
2. proposition_ledger.json：每项结论、成本、依赖与局限。
3. agents/audit.md：尤其是支持约束与 border 闭包不交换的提醒。
4. agents/model.md 与 agents/toric.md：完整三次分类和所有 profile 的量词。
5. agents/saturation.md：低系数次数饱和、quartic 加强与明确标出的外部定理。
6. sources.csv：一手文献、版本、使用位置及不适用范围。
7. NEXT_ROUND_CONTRACT.txt：下一轮唯一主问题与交付标准。

本轮最重要的结果
A. 把一般无除法电路转换为共享齐次状态时，可以使用同一个 profile，且对目标参数给出多项式提升：mu(p) ≤ (d−2) MC(p)。允许内部非齐次、复用与任意相消。
B. 无条件证书在低系数次数会饱和：预算 s ≥ k(ell(d)−1) 时，一个实际 profile 已使全部次数≤k的系数测试拉回单射。这里 d 是物理次数，k 是输出系数上的次数，两者不能混淆。
C. 只观察 permanent 的非零匹配系数，任何阶的 coherent 测试都失败：行乘积 Q=prod_i sum_j t_ij x_ij 仅用 n−2 个状态，却在这些坐标上给出完全相同的函数。缺失的是 permanent 其他系数必须为零的信息。
D. 正确修复是在参数环中加入最终输出的坏系数理想 J_bad，再研究 C[theta]/sqrt(J_bad) 中的实际拉回。不能假定中间态也具有匹配支持。
E. 修复后仍存在低次饱和：s ≥ k(d−2) 时，一个 profile 已包含全部 k-稀疏支持正确的系数向量。条件证书的次数也必须随排除预算增长。
F. 对任意 3×3 匹配支持三次 p，mu(p)=max(活跃偶排列数,活跃奇排列数)。因此 per_3 和 det_3 都恰需三个内部状态。预算一的完整系数理想由同奇偶的两两乘积生成；预算二的理想为 (e1e2e3,o1o2o3)。首个秩差分别是 21>15 和 55>54。这些证书次数最优。
G. 将线性理想的 torus 退化推广到一般高次状态空间会失败：乘法像维数可在极限从6降为5，导致实现兼容性丢失。报告给出精确的一参数子群反例。
H. weighted permanent 与 weighted determinant 的完整 Fischer/Gaussian 拉回 Gram 算符酉共轭；全谱相同，但这不排除物理表示块中相对方向的信息。

一个必须保留的限定
支持条件证书一般控制 closure(im Phi ∩ S)，而不是 closure(im Phi) ∩ S。前者足以证明精确电路下界，但不能自动声称一般 border 下界。三次情形通过额外的 Grassmannian 闭性论证，才获得相同的 unrestricted border 结论。

对最终 VP/VNP 的意义
本轮把容易产生虚假进展的几条路线排除了，并给出了可复用的精确代数接口。尚缺的是：对任意多项式预算、所有实际共享状态 profile，建立可随规模增长的支持条件恒等式，且 permanent 违反而多项式电路 determinant 满足。有限三次分类不能承担这个角色。把 Hermite/Wick 基、表示分解或谱计算换一种写法，也不会自动产生缺失的恒等式。

文件与复现
main.tex 是报告源文件。需要 LaTeX 的 amsmath、amssymb、amsthm、mathtools、booktabs、tabularx、hyperref、microtype、fancyhdr 等常用包；运行 pdflatex 两次即可编译。
精确核验仅需 Python 3 标准库：在本目录执行 python3 run_all_checks.py。
五个测试分别检查模型转换、指数纤维/符号、饱和、支持覆盖、审查反例。整数和 Fraction 运算，无浮点秩判定。verification/ 包含本轮实际运行记录。小规模计算不能代替一般证明。

baseline/ 下的第五轮 ZIP 原样保留，仅用于历史追溯；本轮没有对其中全部旧结论重新作数学认证。跨轮引用以本轮报告中明确重证的内容为准。

研究状态
五个协作分支的推导已经相互交叉审查，但不是外部同行评审，也不是形式化证明。文献优先权未得到穷尽核查。未经说明，不应将此包作为 VP/VNP 分离或重大渐近下界的证明传播。

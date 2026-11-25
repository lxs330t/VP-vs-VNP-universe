# CV 化与函数—表示论—算子：原始提示、精确落点及边界

## 1. 用户提出的核心思路

研究起点是：许多量子计算对象写成 Tr(O_f U rho U†)，其中 O 来自自然测量，f 是记录上的后处理，U 来自物理演化群。先由光子数等守恒量分扇区，再分解 U⊗U* 的相关阶；寻找使函数正交分解与算符分解兼容的嵌入。GBS 的 PNR–Hahn 是具体样板，拓展至全算符空间时使用 Wick/Gaussian symbols。

第二个提示是：将离散变量的问题转到连续结构，再使用函数分析、特殊函数、微分算符或连续几何。此提示不要求最终得到物理 CV 量子算法，也不意味着“有连续表示就容易/困难”。

最初迁移到 VP/VNP 的候选问题是：能否在多颜色振子中利用平衡交换关系及电路参数的精确 Hermite 展开，证明小电路复用强制满足的重数空间恒等式，而 permanent 不满足？该渐近命题至今未闭合。已有精确字典、局部生成关系与有限反例/证书，不是该最终恒等式。

## 2. O/G/f 身份证

| 层级 | O：读出／检测对象 | G：演化或对称作用 | f：函数及其域 |
|---|---|---|---|
| 原始 GBS | PNR PVM，O_f=Σ_s f(s)|s><s| | U(m) 在 Sym^n(C^m) 上的共轭 | photon records；uniform compositions 参考测度上的 Hahn |
| 一般测量 | PVM 或带 setting 的 POVM frame | 逐项声明物理群、噪声半群或控制分布 | measurement records、settings；不与问题输入函数混淆 |
| 算术系数证书 | O_F=|v_F><v_F| 或重数核正投影 | GL_N 变量替换；U_N metric；copy commutants | 输出系数上的多项式 F，拉回后是线路参数函数 |
| 共享作用量 | 混合导数块、Schur complement、由实际 image 构造的测试 | 物理变量 GL_N；辅助 gauge 与稳定化 | action 系数上的 critical-jet map 与其测试拉回 |

算术问题另外必须给带成本的操作类 C。加法、乘法、复用和相消不是仅由 G 的 irreps 决定。把不同层级的对象同名为“correlation order”不会自动给复杂度传递。

## 3. 精确的函数—算符兼容标准

物理形式为 E Q_lambda=P_lambda E，E†E=K_E，D E=E L。核、参考测度、度量与简并重数必须声明。若完整群作用存在，另有 E T_g=Ad_R(g) E；只有谱投影兼容时不应写这个更强关系。

一般 POVM 给线性正映射而非代数同态。Pauli X,Y,Z 无共同本征基，但 setting-labelled frame 可表示它们；点乘的 score 不必对应算符乘积。全算符 Wick symbols 也不意味着普通函数乘法等于算符乘法；normal ordering、star product 或 contractions 要显式处理。

算术 FRO 中，定义 T:F↦F(Phi(theta))，E=T†，于是 Sigma=E E†。对全支撑 Gaussian，ker Sigma=ker T 是实际消失方程。它是物理范式的一个严格数学实例，不是把任意量子测量结论原封不动搬到电路下界。

## 4. Schur–Weyl 与 oscillator 具体贡献了什么

GL(V) 与 S_r 在 V^⊗r 上互为交换子；ket/bra 两侧给左右置换。Sym^k(Sym^d V) 是 dk 个物理槽上的嵌套对称子空间；实际重数由 block 内/间的置换结构组织。全波函数空间、operator space、参数函数空间和系数测试空间分别列出后，才能比较其群和阶数。

颜色 a,b 间交换算符 B_ab=Σ_i a†_(a,i)a_(b,i) 提供 invariant-operator 语言；回路平衡对应每色数目守恒。CCR 本身是对所有多项式的恒等式。成本信息来自某个具体 Phi 的像或共享生成规则，不能来自普遍 CCR。

有限成功例说明：同一个 Young diagram 中，便宜线路与 target 可以占据不同重数方向；“两边都出现该表示”不否定方向证书。但 occurrence/multiplicity dimension 也不自动给真实拉回矩阵的 rank。

## 5. CV 化的四种不同含义

1. **Bargmann/Fock 等距实现。** x^alpha→(a†)^alpha|0>，范数为 alpha!；这是多项式与振子的精确字典。
2. **Gaussian 参数积分。** E theta^alpha bar(theta)^beta=alpha! delta，Gram kernel 编码系数方程。Gaussian 选择给全支撑/正性；不自动控制条件数或计算量。
3. **Hermite/Wick 正交展开。** 使参数乘法的 contractions 精确可追踪；重复使用的参数不能变成独立 Gaussian 副本。
4. **形式隐函数／三次驻值。** 电路的 forward/reverse 变量进入同一 regular action，有限 jet 用 Newton 或齐次递归生成。这是 algebraic continuous lifting，不是物理平稳相位近似或积分采样算法。

前三种字典不会凭空降低参数数、证书次数或模式数；第四种已经证明与 VP 族复杂度双向相连，却仍未给 target-specific 非包含。

## 6. 特殊函数与微分方程的联系应如何保留

统一点是生成元的两种实现 D E=E L，而非相同函数名。Hahn 差分算子与角动量 Casimir、Hermite 与 OU/谐振子 ground-state transform、Laguerre 与径向分离，各有精确参考测度和边界条件。

两模式 Hahn 的 ell(ell+1) 是 adjoint angular rank 的 Casimir。氢原子能量按 −1/N_principal²，不能混淆。一般 Wick bidegree 内可含多个 operator orders，高 Gaussian chaos 可含 Haar invariants；不能按总 chaos degree 免费删去不变量。

对 VP/VNP 最具体的 Gaussian 计算是 q_N^a 的正定 Gram 与 harmonic spectrum。它既给精确算子分析，也产生容易计算的高秩控制族，阻止把大函数空间维数误当成计算复杂性。

## 7. 已识别的总体局限

- Canonical derivative/apolar 模块可以指数大，而最小共享实现很小。
- 只记录每个块存在或各自维数，遗漏了同一电路的联合实现条件。
- 给后处理任意复杂度会把所有 hard part 藏到尾部。
- 任意完整 Gram 的谱或 pair-additive invariant probe 可以对 per/det 失明。
- Gamma 虽给显式 shared witness，但它的辅助坐标不唯一；普通隐藏 Hessian 谱不是 invariant。
- 精确代数分离不需要逆多项式归一化权重；物理算法、稳定数值和近似 lower bound 若需要鲁棒性，须另证。

以上保留用户方法提示的力量，也规定它当前尚不能填补的逻辑缺口。完整物理框架、分类、例子、R57 字典及其未证 uniform gap 全在 `07_CONTEXT/OGf/`，不将那些开放物理目标作为 VP/VNP 已证前提。

VP–VNP / FRO 第二轮集中研究包
日期：2026-10-16

先读这个结论

本轮没有证明 VP≠VNP，也没有得到新的超多项式 permanent 一般电路下界。
已经完成的是：保持乘法预算的精确模型、共同参数递推、全前缀幂理想约束、
方程次数与副本作用阶的对应定理、有限目标证书，以及几条严格的方法饱和界。
所有“内部新推导”均不自动构成文献首创；优先权尚未完成全面检索。

建议阅读顺序

1. Research_Report.pdf：10 页英文主稿，含完整证明与最终依赖链。
2. CLAIM_LEDGER.tsv：逐条记录结论、状态、参数、局限及证明位置。
3. agents/centered_joint.md：共同参数、流与 routing maps、局部秩约束。
4. agents/independent_audit2.md：独立审查、边界条件及反例检查。
5. 其他 agents/ 文件：算符、局域性、目标与规模障碍的详细分支。
6. code/run_all.py：一键重新运行全部本轮精确核验。
7. NEXT_ROUND_BRIEF.zh.txt：可直接交给下一轮的研究任务。

关键模型

域为 C；仿射运算免费，仅计 nonscalar multiplication。
任意 m 次乘法电路可以保持预算地化为
  h_i=(L_i+sum_{t<i} b_it h_t)(M_i+sum_{t<i} e_it h_t)。
后处理取 p=[sum_i k_i h_i]_d。
这是所有实际 homogeneous 小电路输出的安全上覆盖，但“取齐次分量”本身不免费。
严格例子：(1+x)^8 用 3 次乘法，其七次分量 8x^7 需要 4 次。

最有价值的正面结构

把此前 h_t 暂时换成独立变量 z_t，每个局部门是一个秩≤2的复对称二次型。
全矩阵的 3×3 minors 刻画局部门条件，局部三副本的 S_(2,2,2) 分量消失。
因此一般电路是这些局部 FRO 约束的三角拼接塔。
本轮已经写出精确共享递推，H_2=Q，H_3=AQ，H_4=A^2 Q+B(Q,Q)，
并证明 A、B、Q 不能独立选择：它们必须来自同一组 L,M,b,e。
局部共享关系包括 A_i A_i^T−4q_i S_i=D_i D_i^T。
这些是 generation data 约束；尚未消去中间量成为有效的输出系数证书。

已经证明的全电路下界关系

令 s_split2(p)=min{s:p=sum_i L_i M_i G_i，deg G_i=d−2}。
则对非零 degree-d homogeneous p，
  MC(p)≥s_split2(p)+ceil(log2 d)−1。
证明允许常数、非齐次中间量、复用和相消，不需要先付 homogenization 开销。
与 Brand–Kaski–Wang arXiv:2607.02241v2 和 ESA 2026 的显示关系比较，
它移除了经 H(f) 传递时的 (d+1)^2 因子，并有 degree-budget 加项。
这是一条可独立审阅的加强关系，尚未宣称文献首创或复杂度纪录。

方法饱和界：必须带入下一轮

一、所有前缀 I_s=(L1M1,...,LsMs) 同时满足
  p_d ∈ I_s^{r_s},
  r_s=max(0,ceil((d−2^(m−s))/(2^s−1)))。
但是 permanent 在 m=C(n,2)+ceil(log2 n) 已通过整个“未计余因子成本”的层级。
证明给出 C(n,2)+1 个显式 Walsh-sign split quadrics。
这只是理想成员放松的可行性；绝不是 permanent 的这个乘法数上界。
若同时加回端口变量张成限制，增加 O(n²) 端口即可，仍是多项式饱和。

二、复锥 X 的最低非零方程次数 a(X)，恰等于 Sym^D(W) 上非零通用
湮灭算符的最小输出副本作用阶（D≥a(X)）。增加 D 不能降低该阶数。
小电路含 r 个 d 次幂之和，故非零 r-local 通用湮灭算符要求 m<r ell(d)。
这里 ell(d) 是 addition-chain length；平衡振子词长 r 至多支撑 r 个颜色。
全局 P_lambda 的作用阶必须明确；不能因为表达式短就认为它局域。

三、有限 jet map 的 graph degree≤d^N；只用该对数和指数成本界，
容量最多 O(N log d)。VP 中的 Fermat 家族已经饱和这个尺度。

完整有限校准

所有两乘法门的 cubic degree components 恰为三个线性形式之积。
三元三次式的 Brill 协变量 B(p)=p wedge det Hess p 给出
  B^†B=72 P_(7,3,2)，方程空间维数 35。
同一证书检测实际 permanent 的线性限制
  per([[x,y,z],[z,x,y],[-2y,z,x]])=x^3−2y^3+z^3，
归一化 projector 权重为 1/18。
它只给 MC(per_3)≥3，弱于 Hessian 的 5；用途是闭合完整证书链。

FRO 对应与物理直觉

参数函数空间：完整的反全纯 trigraded Bargmann 空间。
E 将参数正交基送到共同系数向量；E†E=G，EE†=Sigma。
对实际 U(N) 作用，E T_g=R(g)E，E Q_lambda=P_lambda E，
对应的 Lie/Casimir 生成元满足 E L=D E。
这些关系不自动适用于任意 source-color 或 target-color 算符。
特别要分清：物理输入变量环的梯度商代数/Fock 核，与输出系数元多项式核，
是不同空间，不能以两者都叫“kernel”就直接等同。
Johnson/Hahn disjointness map 给出了匹配-minor 目标中一个真实的谱交织例子。

下一步真正缺少的箭头

局部 rank-two 约束
  → 保持共享中间量的精确拼接
  → 输出系数空间的规模化缺失重数方向
  → 同一方向在 permanent 上非零
  → 对每个固定 c 排除 MC≤n^c（无穷多 n）
  → VP≠VNP。
前两个对象已经精确定义；后面的规模化分离仍未完成。
系数方程证明的是闭包/border 非成员，因此比精确非成员更强。

复现

Python 3.10+，NumPy。绝大多数代码仅用标准库。
在解压后的任意目录执行：python3 /绝对路径/code/run_all.py
结果与完整日志写入 results/。
大矩阵使用整数恒等式、模素数秩下界与严格维数上界；无浮点特征向量论证。
主稿 LaTeX 源码位于 report/main.tex；用 pdflatex 编译两次。
prior_round1/ 保留上一轮全部研究文件，便于在新 work 继续。
本轮 agents/ 中少量较早的较弱上界作为推导记录保留，以主稿和 ledger 为准。

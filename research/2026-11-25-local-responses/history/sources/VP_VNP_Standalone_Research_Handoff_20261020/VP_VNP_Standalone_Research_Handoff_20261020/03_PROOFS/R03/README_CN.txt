VP vs VNP / Function–Representation–Operator / 第三轮集中研究
日期标签：2026-10-16

先读结论
========
本轮没有证明 VP≠VNP，也没有得到 permanent 的超多项式下界。不宣称下列有限结果的文献首创性。
真正推进的是：把“共享电路参数 → 输出函数方程 → 表示重数方向 → 正算符证书”完整闭合了几个小模型，同时证明已有若干放松会在多项式预算饱和。

阅读顺序
========
1. PDF 技术报告：main.pdf（纯英文，11页，含证明与总目标的依赖关系）。
2. agents/local_elimination3.md §§11–13：三次式分类、二维重数块、精确 Gram 和投影算子。
3. agents/audit3.md 与 agents/audit3_mc5_accepted.md：一般中间量下四门、五门四次式的完整分类、border 术语修正。
4. agents/shared_gluing3.md：新 mixed-prefix 定理以及为什么仍会饱和。
5. agents/shared_gluing3_homogeneous_quartics.md：所有变量数的齐次电路精确校准。
6. agents/target3.md：同一个输出证书在实际 per_4 限制上的非零检验。
7. CLAIM_LEDGER.tsv、NEXT_ROUND_BRIEF.txt：哪些已证、哪些还缺，以及下一轮的可检验交付。

本轮闭合的结果
==============
一、真正算出了一个二维重数空间
三元齐次三次式的精确乘法成本≤3，当且仅当 p=ℓQ 且 rank(Q)≤4。三元情况下 exact 类维数8，但 degree-three projection 类闭包已经是整个10维空间。
在 Sym^12(Sym^3 C^3) 的 det^12 块中，重数恰为2。取 Aronhold 不变量 S_4、T_6：
  exact 三门的函数求值像 = span(1,1)，函数核 = span(1,-1)；
  projected 三门像秩 = 2。
完整构造 S（25项）、T（103项）、Δ=S^3−T^2（2040项），不是只在 Hesse 样本上拟合。
在 Riesz 基 (v_{S^3},v_{T^2}) 中：
  G = [[20125/11,10045/11],[10045/11,88445/22]]；
  A_Δ = (1/281)[[64,-217],[-64,217]]；
  A²=A，GA=A^T G，物理合法像方向=(217,64)。
自然 Fischer 约定 ||x^α||²=α!。Fermat cubic 的归一化湮灭投影权重=22/88515。
这把函数、表示、内积、算符和目标非零性全部闭合；不是渐近 spectral gap。

二、局部秩二门约束的证书框架准确闭合
每个门写作 ξ_i^T C_i ξ_i，合法门等价于 rank(C_i)≤2。
J=Σ_i I_3(C_i) 是素理想，必须使用全部行列三阶子式，不能只用主子式。
投影模型的输出方程恰等价于
  F(Ψ)=Σ H_{i,α} Δ_{i,α}，deg_{C,k} H=((d−1)D−3,D)。
完整性不是下界：仍需找 F、控制其结构，并证明同一个 F(permanent)≠0。
精确齐次输出必须加入所有非目标次数的终端方程，理想实际可能非根；因此一般需要 F(O_d)^a 的 radical 证书。
另有逐项显式的 Brill–Hessian 局部子式恒等式、任意预算二次式的完整行列式校准。

三、共享拼接产生了严格更强的输出约束，但其容量也查明
令 s+t+u=m，I_s=(q_1,...,q_s)，J_{s,t}=(q_{s+1},...,q_{s+t})。
  p_d∈I_s+J_{s,t}^r，r=max(0,ceil((d−2^u)/(2^t−1)))，t≥1。
若 2^u+2^t≤d，临界集包含余维≤2s+t的线性空间。
这比此前所有 uncosted prefix-power 条件严格更强，m=3,d=4 即可看到区别。
但把一个 R-generator split-quadratic ideal 放入前缀后，R+O(log d) 预算就满足全部新条件。permanent 仍在 O(n²) 预算通过。
只保留临界余维 κ 的版本，对 per_n 至多给出 n+O(log n)，不能支撑 VP/VNP 分离。

四、一般电路的有限精确分类
任意变量数、允许非齐次中间量、共享与相消：
  精确齐次四次式若 MC≤4，则一定是两个二次式的乘积。
进一步的五门分类也已经闭合：精确齐次四次式若 MC≤5，则 κ(p)≤3。
由此 MC(x^4+y^4+z^4)=5，MC(x_1^4+x_2^4+x_3^4+x_4^4)=6；另 MC(x^3+y^3+z^3)=4。
五门证明覆盖独立高次路径在后续操作数内相消的情形；规范接受版包含补齐的全部分支。
三元四次式的预算3与4的“逐参数齐次输出闭包”均为11维 conic-product 锥；预算3的投影闭包却是整个15维空间。
P=(xz−y²)z² 的 exact MC=4，homogeneous-output border MC=3，给出了显式三门退化。

五、齐次中间门模型下的所有变量数定理
定义 HMC：每个中间门都齐次，免费线性组合保持次数。
对 d≥4：HMC(p)≥κ(p)+ceil(κ(p)/2)。
特别地：HMC(Σ_{i=1}^N x_i^4)=N+ceil(N/2)。
证明已经包括 linear×cubic 路径和任意复用，既不只限于 depth two，也没有假设无相消。
尚未证明一般 MC 下同样的所有N公式。N=3、4已由各自的一般电路分类独立得到；任意预算下的混合次数相消仍未得到同样的统一定理。

六、在实际 permanent 限制上使用同一个证书
四元四次式的固定220×220梯度 Macaulay 行列式 F_220，在全部 projected MC≤3 上为0。
对报告给出的实际 per_4 四变量限制：F_220=115117 mod 1000003，故在C上非零。
更内在的 degree108 discriminant 与 I_4^27 同属 det^108；I_4(xyzw)=576，而 xyzw 只需3门。
所以这是“同一表示内不同重数方向”的真实例子，不是缺少整个Young图。
结合五门分类，同一个 F_220 和 discriminant 还在全部 exact MC≤5 四次式上消失，实际 per_4 限制的 exact 成本至少6。得到的 permanent 下界仍弱于已有 Hessian 校准8，不是渐近突破。

必须保留的模型区别
==================
X_ex=Y_m∩W_d；X_proj={ [f]_d : f∈Y_m }。
  closure(X_ex) ⊆ closure(Y_m)∩W_d ⊆ closure(X_proj)。
第一项是 homogeneous-output border；中间项是普通 full-output border 限定在齐次目标上。
closure 与终端齐次截面不能无证明交换。本轮 Fermat 的 border 精确值，只对逐参数齐次输出闭包作出结论。
所有模型在多项式次数的族上可通过≤binom(d,2)倍成本的显式齐次化桥接；同预算的有限行为仍可完全不同。

对于大命题意味着什么
==================
FRO 已经成为可精确验证的证书语言；但证书语言的完备性不等于找到了超多项式证书族。
若走输出方程路线，需要对每个常数c，在m=n^c的全电路模型上找到 F_{n,c}(Ψ)=0 且 F_{n,c}(per_n)≠0。
真正剩下的是随预算增长的共享参数实际像定理与同证书的渐近目标非零性；仅源空间特征标、局部秩、任意cofactor理想或标量临界余维都不够。
若目标只要求 exact VP≠VNP，直接构造每个目标参数纤维的 Nullstellensatz 反证有时比要求 border 分离更弱；研究路线应主动区分。

复算
====
进入本轮目录运行 python3 code/run_all.py。
14项精确核验全部通过，包括直接从稀疏不变量系数独立重算Gram的审查。只依赖Python标准库，使用整数、Fraction或模素数消元；完整输出见 results/verification_summary.json 与 verification_logs/。
这些核验检验具体公式、矩阵和例子；一般定理由报告中的证明承担。
prior_round2/ 下保留上一轮完整ZIP，其中也保留第一轮内容。

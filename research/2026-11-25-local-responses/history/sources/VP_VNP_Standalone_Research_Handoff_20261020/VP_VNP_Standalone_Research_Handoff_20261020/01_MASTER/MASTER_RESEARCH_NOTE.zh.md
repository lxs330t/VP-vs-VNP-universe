# VP 与 VNP：独立研究交接主稿

整理日期：2026-10-20。本文中的“VP vs VPNP / VP vs vpnp”统一按本 work 的既定目标解释为 **VP vs VNP**。

本文先定义对象，再给证明链、成果及边界。它与 `ALL_PROOFS_COMPILED.md`、七轮未改写的原始报告共同构成交接文本：主稿负责统一符号和现行解释，原始报告保留全部公式、证明和计算细节。`UNIFIED_CLAIMS.json` 收录七轮账本的全部 151 条记录；没有把历史的“proved”字样重新解释为外部认证。任何旧稿中的开放猜想、外部输入或模型放宽，都须按本稿和 `CURRENT_CORRECTIONS.md` 读取。

**当前端点：未证明 VP≠VNP；未得到超多项式 permanent 电路下界。** 已有模型等价、有限成本精确分类、支持条件证书、共享状态—梯度纤维桥、带明确外部输入的多项式下界推导，以及三次非退化驻值表示。失败机制与反例是重要成果，也不是总体 FRO 方法失效的证明。

## 1. 原始问题与逻辑量词

工作域为复数域，特征零，采用允许任意复常数的非一致、无除法算术电路。次数、变量数和规模是不同参数。

若族 \((p_n)\) 的变量数与次数均为 n 的多项式，且具有多项式规模算术电路，则它属于 VP。VNP 的标准求和定义为
\[
p_n(X)=\sum_{b\in\{0,1\}^{q(n)}}g_n(X,b),\qquad (g_n)\in\mathrm{VP},\quad q(n)=\operatorname{poly}(n).
\]
Permanent
\[
\operatorname{per}_n(X)=\sum_{\sigma\in S_n}\prod_{i=1}^n x_{i,\sigma(i)}
\]
在特征零是 VNP 完全族。证明它不属于 VP 足以分离 VP 与 VNP。

本 work 的目标不是先排除某个固定拓扑、单调电路、set-multilinear 电路或固定深度模型，而是覆盖任意复用、任意相消、所有合法拓扑的多项式规模电路。一个充分量词为
\[
\forall c>0\ \forall n_0\ \exists n\ge n_0:
\operatorname{MC}(\operatorname{per}_n)>n^c.
\]
不要求未经证明的“从某个 n 起处处如此”，但仅一个固定 c、一个有限 n 或某个受限模型不够。总次数的齐次化只有多项式开销；对 n 行逐一 set-multilinear 化则可能指数昂贵，不能无成本假定。

Determinant 是必须通过的易算控制族。它对弱斜/代数分支程序模型具有完备性，不能直接当作所有 VP 电路的完备代表。仅区别 permanent 与 determinant，甚至仅有通常意义的超多项式 determinantal-complexity 下界，都不能未经适当模型转换直接宣布 VP≠VNP。

## 2. 统一符号：避免跨轮同字异义

| 本稿符号 | 含义 | 历史符号与注意事项 |
|---|---|---|
| N,d | 物理多项式变量数、总次数 | permanent 为 N=n²,d=n |
| m | 非标量乘法门数 | MC；加法、标量运算、fanout 免费 |
| HMC | 中间对象必须齐次的乘法成本 | 不等于一般 MC |
| E(p) | p 的 essential-variable 维数 | 不是输入声明的 N 必然全部活跃 |
| r_st(p) | 全部齐次共享状态空间维数之和的最小值 | R4/R5 中的 rho(p)=eta(p)，不要与量子态 rho 混用 |
| mu(p) | 内部齐次共享状态维数，不含输入与唯一输出 | mu=r_st−E−1 |
| k | 输出系数上的多项式测试次数／copy 数 | 早期报告多写 D；不是物理次数 d |
| D_sl,delta | 梯度切片的维数、齐次次数 | R5 的 D 与上行 D 不同 |
| b(D_sl,delta) | 纤维计数反演的标量下界函数 | R5 曾写 nu(D,delta) |
| nu_crit(p) | 完整驻值输出为 p 的三次非退化表示的最小辅助维数 | R7 的 nu(p)，与上行无关 |
| M | 三次作用量辅助变量数 | 不是 r_st、mu 或乘法成本 |
| Gamma | 归一化三次作用量的有限 critical-jet 参数映射 | R5 的“梯度 graph Gamma”本文改称 Gr(grad p) |
| G,K_E | 对称群、嵌入的 Gram 算子 | 早期 E†E=G 中的 G 应改写为 K_E |

每个下界须携带域、输出精确性、cost convention、输入规模、次数、所有拓扑量词及 exact/border 范围。逆多项式归一化谱权重是稳定算法任务的要求，不是精确代数下界的逻辑必要条件；后者严格非零即可。

## 3. 方法的起源：O、G、f 与 CV 化

最初物理对象是测量 O=(Omega,M)、群作用 R:G→U(H)、后处理函数 f，输入态 rho 为任务数据：
\[
\mathcal E_O f=O_f=\int f(s)M(ds),\qquad
\mu_f(g)=\operatorname{Tr}[O_fR(g)\rho R(g)^\dagger].
\]
选定参考测度、函数空间与算符内积后，检验
\[
\mathcal E Q_\lambda=P_\lambda\mathcal E,\quad
\mathcal E^\dagger\mathcal E=K_E,\quad
\mathcal D\mathcal E=\mathcal E L.
\]
若函数模型承载完整物理群作用，才进一步要求
\(\mathcal E T_g=\operatorname{Ad}_{R(g)}\mathcal E\)。PNR 对角空间通常只满足谱投影兼容，而不在任意被动光学共轭下封闭。非交换测量可用带设置标签的 POVM frame 处理；该线性映射不必保持乘法或内积。

GBS 的具体起点是固定光子数扇区
\[
\mathcal H_{m,n}=\operatorname{Sym}^n\mathbb C^m,\quad
\operatorname{End}(\mathcal H_{m,n})=\bigoplus_{j=0}^nV_{n,j}.
\]
Uniform-composition 参考测度上的 Hahn 分阶与对角算符的 correlation order 精确对应。Down–up 链的特征值为
\[
\theta_j=1-\frac{j(m+j-1)}{n(m+n-1)}.
\]
删除与插回率中的 Bose enhancement 是对应的物理来源。等 squeezing 下的输入谱衰减、固定阶系数的可计算性及 Monte Carlo 方差合起来，才给 inverse-polynomial additive-error 的平均情形经典估计。表示分解本身不等于算法；结果不等于全输出分布可采样。完整等 squeezing 推导在 `07_CONTEXT/OGf/02_CASE_STUDIES/01_GBS_HAHN_EQUAL_SQUEEZING.zh.md`，原文 PDF 也已保留。

“离散问题连续化”的启发在本 work 落实成两种不同工具：

1. 将离散线路及其参数展开为 Bargmann/Gaussian/Hermite 函数和多颜色振子上的表示，精确保留复用；
2. 将共享电路写成含辅助变量的三次驻值系统，再用形式微分方程和 Newton 重构分析。

两者都不是物理 CV 量子算法的自动实现；形式 Gaussian 测度也不是已制备的量子态。多项式次数、常数访问、正交基转换、辅助规模和后续提取成本必须另算。

在算术复杂性中，O/G/f 的角色变为：O 是系数证书对应的正算符，G 是变量替换对称群及其交换子结构，f 是目标系数上的测试函数。还必须加上**带成本的运算类 C**，即允许的加、乘、共享和相消。G 负责组织模式，不能替代运算规则。几何对称性本身不记录电路成本。

## 4. Schur–Weyl、重数与真正的 FRO 证书

令 V 为线性形式空间，W_d=Sym^d V。系数 copy 空间为 H_k=Sym^k(W_d)。Schur–Weyl 给出
\[
V^{\otimes r}=\bigoplus_{\lambda\vdash r}S_\lambda V\otimes[\lambda].
\]
作用在 ket/bra 两侧会出现左右置换；算术系数 copy 空间则是在 V^(⊗dk) 中对块内 S_d 与块间 S_k 对称，即与 wreath-product 对称有关。不能把这些不同的 S_n 标签和 GBS 的光子数 n 无条件等同。

对真实参数映射 Phi(theta)∈W_d，定义系数拉回
\[
T_{\Phi,k}:F\longmapsto F(\Phi(\theta)),\qquad
\Sigma_{\Phi,k}=T_{\Phi,k}^\dagger T_{\Phi,k}.
\]
函数侧用任意全支撑 Gaussian；代数核与该正权重的具体选取无关。若 Phi^⊗k=Σ_alpha theta^alpha w_alpha，复 Gaussian 正交性给
\[
\Sigma=\sum_\alpha\alpha!\,|w_\alpha\rangle\langle w_\alpha|,
\quad\ker\Sigma=\{F:F\circ\Phi=0\}.
\]
在群稳定的全模型上 twirl 后
\[
H_k=\bigoplus_\lambda V_\lambda\otimes M_\lambda,
\qquad\Sigma=\bigoplus_\lambda I_{V_\lambda}\otimes\sigma_\lambda.
\]
真正需要的是实际重数像 ran sigma_lambda，而非 source multiplicity、抽象 plethysm 的出现性或一个任意等变映射的泛型秩。

### 核—闭包等价的完整证明

\(\langle F,\Sigma F\rangle=\mathbb E|F(\Phi(\theta))|^2\)。非零多项式在某开集非零，全支撑测度给该开集正质量；所以此期望为零当且仅当拉回恒零。有限维正性给 range/kernel 的正交关系。锥的消失理想按次数分解，故
\[
p\notin\overline{\operatorname{im}\Phi}
\iff\exists k,F:\ F\circ\Phi=0,\ F(p)\ne0.
\]
Riesz 向量 v_F 给正证书 O_F=|v_F><v_F|，其 coherent expectation 是 |F(p)|²。若 easy 类由多个 profile 覆盖，允许的核是各个核的**交**；分别存在不兼容的局部证书，不能直接当作共同证书。有限 profile 可以取各自证书的乘积，但必须记录次数和复杂度，且各因子都须在同一目标非零。

多颜色平衡交换算符和 CCR 是构造这些 commutant 算符的语言。CCR 对所有多项式成立，只有加入实际共享参数像的成本约束才可能分离。固定词长、固定 copy-locality 与任意多 copy 的全局投影是不同资源。

## 5. 一般电路的精确中心化：第二轮已闭合的统一接口

一般乘法序列的操作数属于 {1,X,此前寄存器} 的仿射张成。逐门令 a=u(0),c=v(0)，以
\[
h=(u-a)(v-c),\qquad uv=h+av+cu-ac
\]
替换原乘积；这样不增加乘法数，得到
\[
h_i=\left(L_i+\sum_{j<i}b_{ij}h_j\right)
     \left(M_i+\sum_{j<i}e_{ij}h_j\right),
\quad\operatorname{ord}_0h_i\ge2.
\]
对 d≥2，Psi_(m,N,d)=[Σ_i k_i h_i]_d 精确覆盖所有 m-product 输出的 degree-d components。参数数为 2mN+m²，参数三次分级为 (d,d−2,1)，总参数次数为 2d−1。证明是把每项展开为 full binary parse tree：d 个线性叶、d−1 个乘法顶点、d−2 条非根内部边、一个输出权。

这已是低次数、覆盖全部拓扑的参数化。第一轮较粗的 2^(m+1)−1 次数界没有变成错误结论，只是后来得到更精确的中心化版本。

**Projected membership 不等于同预算完整实现。** 三次平方生成 (1+x)^8，其 degree-seven component 是 8x^7；但 MC(x^7)=4，而非 3。次数传播排除三门最后产生七次，链 x²,x³,x⁶,x⁷ 给上界。总齐次化给
\[
\operatorname{MC}(p)\le\operatorname{HMC}(p)
\le\binom d2\operatorname{MC}(p).
\]
所以 projected 模型对下界是安全放宽，且在多项式族层面仍对应 VP；有限同预算问题则不可混用。

## 6. 真实共享拼接、局部秩二理想与前缀约束

### 6.1 共享参数不能独立化

Bargmann 的标准复 Gaussian 满足 E(theta^alpha bar(theta)^beta)=alpha! delta_alpha,beta。实 Hermite 有乘法公式
\[
\operatorname{He}_\alpha\operatorname{He}_\beta
=\sum_{\gamma\le\alpha\wedge\beta}
\binom\alpha\gamma\binom\beta\gamma\gamma!
\operatorname{He}_{\alpha+\beta-2\gamma}.
\]
转换保持有限多项式空间；单靠换基不产生新方程。前沿结点 v 的复制需求必须联合保留，满足 Σ_v d_v k_v=dk；同一结点被两条支路使用时 copy 数相加。例：q=ax+by 复用为 q² 的 discriminant 为零；换成独立 (ax+by)(cx+dy) 后 discriminant=(ad−bc)²，已经改变模型。

### 6.2 局部完整刻画

把先前寄存器当独立坐标，一个 centered quadratic gate 等于两个线性形式的乘积，当且仅当其复对称系数矩阵秩≤2。对应全部 3×3 minors 给局部理想 J；在不同 gate 的独立坐标上，这是经典 prime symmetric-determinantal 结构。

因此 projected 系数方程 F 消失，当且仅当 F 的通用拉回属于 J。它给完整的局部 ideal-membership 证书接口。对 exact homogeneous output 还须加入其他次数输出为零的理想 K，并使用 sqrt(K)；K 可非根式。Nullstellensatz 的存在不保证低次数乘子或可计算的短证书。

### 6.3 前缀理想幂及其损失

设 q_i=L_iM_i，I_s=(q_1,…,q_s)=(h_1,…,h_s)。m-product 的 d 次输出满足
\[
p_d\in I_s^{r_s(d)},\quad
r_s(d)=\max\left(0,\left\lceil\frac{d-2^{m-s}}{2^s-1}\right\rceil\right).
\]
证明：把 s 个前缀寄存器暂当一次原子，尾部符号次数≤2^(m−s)。含 a 个前缀原子的项恢复物理变量后次数≤2^(m−s)+a(2^s−1)；若 a<r_s(d)，不贡献 d 次项。

选择 s=m−ceil(log₂d)+1 得到
\[
\operatorname{MC}(p)\ge S_{d-2,1,1}(p)+\lceil\log_2d\rceil-1.
\]
这里 S 是 split-quadratic strength，所有操作数仍允许非齐次。后续还有 mixed-prefix/tail ideal-power 和临界空间约束；完整公式在 R03 的共享拼接报告。

但这些未计尾部实现成本的约束会饱和：全部二次单项式前缀可使任意高次形式属于其生成代数，困难性全藏在后处理尾部。对 permanent，Walsh 组合的 split quadratics 已使整套旧 flag 在 O(n²) 预算可行。R03 更强 hierarchy 也仍接受多项式预算的 permanent。它们是必要条件，不是电路刻画。

## 7. 全部共享状态的内禀成本与 Hankel 解释

取齐次子空间 U_e⊂W_e，满足 U_d=Cp 及
\[
U_e\subseteq\sum_{a+b=e}\operatorname{span}(U_aU_b).
\]
定义
\[
r_{st}(p)=\min\sum_{e=1}^d\dim U_e,\qquad
\mu(p)=\min\sum_{e=2}^{d-1}\dim U_e.
\]
最优可取 U_1 为 essential-variable 空间，故 mu=r_st−E−1。每个内部坐标是低阶坐标的**二次表达式**，不等于一个乘法门：dense sum of products 的电路成本不能免费消失。

R04 证明：该最小维数等于在所有适当非结合树 lift 上最小 Hankel rank；是最小化所有兼容 lift，不能用某个随意选取的对称 lift 的大秩代替。其证明把树列向量当状态，context 使二元乘法良定义；反向由一个 graded-state tuple 选定非结合乘法树，context 的线性响应因子化通过这些状态。

成本转换包括
\[
r_{st}\le2\operatorname{HMC}+1,\quad
r_{st}\le E+\operatorname{HMC},\quad
\operatorname{HMC}\le r_{st}^2,\quad
\mu(H_dp)\le(d-2)\operatorname{MC}(p).
\]
最后一个转换有全参数多项式提升，保留全部共享与相消。由此，多项式有界的 MC、HMC、r_st、mu 对多项式次数族等价于 VP。此等价是原目标的精确重述，不是已经得到 hard-target 下界。

校准：r_st(L^d)=ell(d)+1；r_st(q_N^(2^h))=N+h+1，mu=h；Fermat quartic 的 r_st=2N+1，而 HMC= N+ceil(N/2)。完整低次数公式与 essential-dimension/degree envelope 保存在 R04 的模型和 target 分支。

## 8. 梯度纤维：正面预算桥与明确的标量上限

用 s 个内部状态写
\[
y_j=Q_j(z,y_{<j}),\qquad p=Q_0(z,y),\quad \deg Q_j\le2.
\]
引入 reverse adjoints
\[
\lambda_j=\partial_{y_j}Q_0+\sum_{k>j}\lambda_k\partial_{y_j}Q_k,
\quad\nabla_zp=\partial_zQ_0+\sum_j\lambda_j\partial_zQ_j.
\]
对任意线性 V:C^(D_sl)→C^N、R:C^N→C^(D_sl) 及平移 B，先求完整梯度再组成 H(x)=R∇p(B+Vx)。R 不必为 V^T。

若 H(x)=c 有 Z 个不同的孤立非奇异解，将 (x,y) 和 lambda 分为两组，前向 s 个方程双次数≤(2,0)，伴随与输出共 s+D_sl 个方程≤(1,1)。双齐次 Bézout 给
\[
Z\le[S^{D_{sl}+s}T^s](2S)^s(S+T)^{s+D_{sl}}
=2^s\binom{s+D_{sl}}{D_{sl}}.
\]
三角消去保证每个原纤维点唯一提升且非奇异；无须把自由张量当作真实状态。

若 H 各分量齐次同次数 delta≥1，且**在复数代数闭包上** H^−1(0)={0}，则其分量组成齐次参数系，Hilbert series 为 (1−t^delta)^D_sl/(1−t)^D_sl；有限平坦映射的一般纤维有 delta^D_sl 个不同点。因此
\[
\delta^{D_{sl}}\le2^{\mu(p)}\binom{\mu(p)+D_{sl}}{D_{sl}},
\quad\mu(p)\ge b(D_{sl},\delta).
\]
一般非齐次 circuit 将最后一门吸收到二次输出，还得到 MC(p)≥1+b(D_sl,delta)。Valid-division 必须先处理原环境中的闭梯度 graph，再取切片，得到
\[
\deg\operatorname{Gr}(\nabla p)\le2^m\binom{m+N}{N};
\]
不能把这里 N 无条件换成 D_sl，或把电路直接特化到所有分母都为零的切片。

以 log₂ 为底，L=log₂delta：
\[
b(D_{sl},\delta)\ge D_{sl}[L-\log_2(1+L)-\log_2e]_+,
\quad b(D_{sl},\delta)\le\lceil D_{sl}\log_2\delta\rceil.
\]
由于 D_sl≤N、delta≤d−1，这个**标量证明机制**反推出的下界最多 O(N log d)。对 permanent 最多 O(n² log n)。这不意味着真实电路复杂度有该上界，也不排除 FRO 的其他联合结构。

原生 multiscale band 理想还给出
\[
\mu(p)\ge\left\lceil\frac{\operatorname{codim}\operatorname{Crit}(p)}2\right\rceil
\lfloor\log_2(d-1)\rfloor,
\quad\mu(p)\ge\operatorname{codim}\operatorname{Crit}(p)\ (d\ge4).
\]
它们保留复用，但对 permanent 的单一 codimension 仍只有多项式量级。

### 文献依赖下的 permanent 推导不能遗漏

R05 重构 Xie 的 proper-subpermanent dimension 与 Guo 的 matching-minor/roots-of-unity 构造后，记录
\[
\liminf\frac{\mu(\operatorname{per}_n)}{n^2\log_2\log_2n}\ge\frac14,
\quad
\liminf\frac{L_{div}(\operatorname{per}_n)}{n^2\log_2\log_2n}\ge\frac14.
\]
这是包内推导和既有几何输入的组合，未声称新数量级或独立发表优先权。该轮具体 proof 与依赖全部保存；本次交接不把它升级为外部认证。

更强的 n²log n 分支**单独依赖**冻结 smooth-slice 外部几何定理：小切片对应 leading constant 1/34596；另一个较大 printed proposition 若成立则给 9/96100。二者不可混用。此前只读了关键 Lean declaration/proof terms，没有运行完整 Lean；本次补齐并按旧哈希核对 57 个冻结源文件，仍不宣称已执行 Lean 或验证 Mathlib 证明闭包。它们不是 VP/VNP 分离，也不应从“cubic border determinantal complexity”标题直接转述成一般电路结论。

## 9. 有限正面证书与精确分类：保留，但不替代渐近机制

| 对象 | 结论 | 精确范围与证据 |
|---|---|---|
| Binary quartic、两项 Waring | rank-five 振子正证书，指定归一化权重 1/7 | Waring-only；被便宜的一般 DAG 违反 |
| Binary quartic、一般 projected MC≤2 | 恰为二次式的平方；三 copy rank-seven 证书；x⁴+y⁴ 权重 1/5 | 真正有限成本分类，MC(x⁴+y⁴)=3 |
| Ternary cubic、projected MC≤2 | Chow_3，Brill 模块 S_(7,3,2)；B†B=72P | 指定实际 per3 restriction 权重 1/18，所得下界弱于 Hessian |
| Exact MC≤3 cubic | p=ell Q，rank Q≤4；反向可实现 | 任意变量数；不可混同 projected 类 |
| Ternary cubic multiplicity block | det^12 重数二，exact image rank一，projected rank二 | 真实重数方向，而非表示缺失 |
| Exact quartic MC≤4 | p 为两个二次式的乘积 | 允许非齐次中间项与终端相消 |
| Exact quartic MC≤5 | codim Crit(p)≤3 | 给 Fermat4 quartic 精确 MC=6 |
| Homogeneous Fermat quartic | HMC(Σ_i x_i⁴)=N+ceil(N/2) | 全 N，但不自动是一般 MC 的全 N 等式 |
| 实际 per4 slice | 固定 220×220 系数矩阵行列式非零 mod 1000003 | 同一证书排除 projected MC3 / exact MC5；所得 per4≥6 弱于 Hessian≥8 |
| Maximal degree d=2^m | 所有 m-product 顶次输出为 c(LM)^(2^(m−1)) | 特殊预算边界，相关闭包等式在此成立 |
| 该 power family | 真实二元 power pullback 的像、重数和 K_s 共变式 | 依赖 RSWY/较早 b=2 定理；多一门即消除某些低阶方程 |

Ternary cubic 的完整数值闭合值得作为后续回归：令 Hessian identity 定义的 Aronhold invariants 为 S,T，discriminant Delta=S³−T²。在 (S³,T²) 的非正交 Riesz 基中
\[
K=\begin{pmatrix}20125/11&10045/11\\10045/11&88445/22\end{pmatrix},\quad
P_\Delta=\frac1{281}\begin{pmatrix}64&-217\\-64&217\end{pmatrix}.
\]
P²=P 且 KP=P†K；不能把它要求成普通 Euclidean 对称矩阵。Fermat cubic 的归一化权重为 22/88515，精确 MC=4。

Maximal-degree 二元族的实际共变式
\[
K_s=(2s-1)(p,(p,p)_{2s-2})_2-s(s+1)^2p(p,p)_{2s}
\]
在 q^s 上为零，在 x^(2s)+y^(2s) 上为
\[
6s^2(s-2)((2s)!)^2(x^{2s}+y^{2s})\ne0\quad(s\ge3).
\]
其 source multiplicity=floor(s/3)+1，实际像 rank一。这个正确的 growing-family 结果仍只控制最大次数预算：一个额外门已能使指定二元低阶方程失效。

## 10. 饱和、支持与符号：第六轮的完整修复

### 10.1 低系数次数饱和

若预算足以包括 k 个纯 d 次幂之和，则任何次数≤k 的系数方程都恒零：对 Σ_i t_i ell_i^d 取 t_1…t_k 系数得到极化形式在纯幂上的值，纯幂张成 W_d，故测试本身为零。

在 mu 状态模型，一份实际 addition-chain profile 已给阈值
\[
s\ge k(\ell(d)-1)\quad\Longrightarrow\quad\text{无非零无条件系数方程，次数≤k}.
\]
若先要求输出在任意给定 monomial support 中，包含全部 k-sparse 正确支持输出的一份 profile 给
\[
s\ge k(d-2)\quad\Longrightarrow\quad\text{无非零条件系数方程，次数≤k}.
\]
这限制证书阶数，不禁止增长阶数的证书。固定 copy-locality 和固定 Young-row 深度也有分别证明的容量上限；增加总 copy 数不能自动修复一个已饱和的局域或行数扇区。

### 10.2 只看 matching 系数会全阶失败

\[
Q_T(X)=\prod_i\sum_jt_{ij}x_{ij}
\]
只用 n−2 个内部状态，且在全部 perfect-matching 坐标上与 per_n(T⊙X) 完全相同。其额外非 matching 系数却不为零。因此只研究非零目标支持上的任意阶函数仍无法给下界。

修复是在参数环加入最终输出坏系数理想 J_bad，研究
\[
\mathbb C[\theta]/\sqrt{J_{bad}},\qquad
F\circ\Phi\in\sqrt{J_{bad}}.
\]
它等价于 F 消失于所有**精确满足支持的输出**及其闭包。禁止反过来假定每个中间状态都匹配支持。

严格区分
\[
\overline{\operatorname{im}\Phi\cap S}
\quad\text{与}\quad
\overline{\operatorname{im}\Phi}\cap S.
\]
对一般模型未证明二者相同。有限 cubic 情形有额外 Grassmannian 闭性论证，不可推广成普遍 border 结论。

### 10.3 精确 cubic matching 模型

对 3×3 matching-supported cubic，令 e_i、o_i 为三组偶/奇排列系数，则
\[
\mu(p)=\max(\#\{e_i\ne0\},\#\{o_i\ne0\}),\qquad
\mu(\operatorname{per}_3)=\mu(\det_3)=3.
\]
预算一理想由同奇偶两两乘积生成；预算二理想为 (e_1e_2e_3,o_1o_2o_3)。首个严格拉回秩差为 21>15、55>54。它是完整有限分类，不能外推超多项式。

完整 weighted-per/det Fischer Gram 算符可由系数符号对角酉共轭联系，故全谱相同。这不等于该酉来自物理变量替换，也不等于它保持 apolar 联合乘法；物理表示块中的方向仍可能有信息。

## 11. 第七轮：共同微分、三次驻值与 Newton 反向定理

### 11.1 共同微分是实际存在的计算

对 m-product 正向序列 z_a=u_av_a，reverse sweep 每门增加 lambda_av_a、lambda_au_a 两个乘积，故
\[
\operatorname{MC}(p,\nabla p)\le3m.
\]
令 T_ab=alpha_ab v_a+beta_ab u_a (b<a)、D=I−T，则
\[
\nabla z=D^{-1}C,\quad\lambda=D^{-T}c,\quad
H_p=\sum_a\lambda_a(\nabla u_a\nabla v_a^T+\nabla v_a\nabla u_a^T).
\]
D 为 unit triangular，逆是有限和；Hessian rank≤2m。Permanent 在全一矩阵的 Hessian 为 (n−2)!(J−I)⊗(J−I)，得到已知 MC≥ceil(n²/2)，但 determinant 也可有满秩 Hessian。

Canonical jet p→(p,∇p) 是分裂线性重编码；Euler 给梯度的线性逆。固定次数系数测试与支持理想不变。在 Fischer metric 下 J†J=(d+1)I。它不能绕过已有饱和；需要研究实现证人本身。

### 11.2 正向三次作用量

\[
\mathcal A(X,z,\lambda)=c_0+c_X\cdot X+c\cdot z
+\sum_a\lambda_a(u_av_a-z_a).
\]
驻值方程先按门顺序解 z，再反序解 lambda，给唯一全局多项式分支；critical value=p，A_X=∇p。辅助 Hessian
\[
K=\begin{pmatrix}R&-D^T\\-D&0\end{pmatrix},\quad
\det K=(-1)^m,
\]
在所有点成立。交换 block rows 后为三角矩阵，直接证明行列式；K 的 inverse 也由 D 的多项式逆写出。物理 Hessian 为 Schur complement
\[
H_p=A_{XX}-A_{XY}K^{-1}A_{YX}.
\]
它保留同一套前向状态、反向敏感度与输出，因而回应“共同控制只是期待”的早期质疑。它并没有保证任意后来抽取的巨大模块都能独立便宜地求出。

### 11.3 反向定理及完整推导

一般小电路作用量 A(X,Y) 的辅助梯度 F=A_Y、Jacobian J=A_YY，若 F(0,y0)=0、J0 可逆，考虑 X→tX，在 C[X][[t]] 中迭代
\[
Z'=Z-BF(tX,Z),\quad
J'=J(tX,Z'),\quad B'=B(2I-J'B)\pmod{t^{2q}}.
\]
由 F(Z)=O(t^q)、BJ=JB=I+O(t^q)，Taylor 给 F(Z')=O(t^(2q))；两个 inverse errors 分别平方，所以 precision 倍增。最低非零差系数被 J0 杀死的反证给形式分支唯一性。

Stationarity 给值误差二阶：若 Z−Y=O(t^q)，则
\[
A(tX,Z)-A(tX,Y)=F(tX,Y)^T(Z-Y)+O((Z-Y)^2)=O(t^{2q}).
\]
若完整 critical value 是次数≤d 的多项式，q≥ceil((d+1)/2) 后取模 t^(d+1)，再 t=1 就精确恢复 p。每个 t 系数用共享电路表示，不枚举所有 X monomials。series product 用 O(q²) 乘法，几何精度求和给
\[
\operatorname{MC}(p)=O(((M+1)L+M^3)(d+1)^2),\quad L=\operatorname{MC}(A).
\]
初始 y0、J0^−1 是允许的非一致复常数；这不是寻找分支、bit-complexity 或数值收敛盆定理。

有限次数承诺不可删：A=y²/2−xy−y³/3 有 regular Catalan 分支 y−y²=x，完整 critical value 非多项式；只有有限 jets 保证便宜。三次驻值消去也不自动等于 Gaussian/振荡积分。

定义 nu_crit(p) 后，正向得 nu_crit≤2MC、nu_crit≤2(mu+1)。三次 action 的 dense evaluation 为多项式规模，反向得多项式 nu_crit 当且仅当族属于 VP。mu 状态转换须显式加入输出 slot，故 +1 不能删。

## 12. 当前统一 critical-jet 接口：Gamma 的严格含义

令全部三次 action 满足 A_Y(0,0)=0、A_YY(0,0)=I_M，free coefficient 数为
\[
P=\binom{N+M+3}{3}-M-\frac{M(M+1)}2.
\]
写成
\[
A=a(X)+b(X)^TY+\tfrac12Y^TY+\tfrac12Y^TH(X)Y+\tfrac16C(Y,Y,Y),
\]
其中 b=b1+b2，H 对 X 一次，C 为常系数三次张量。零种子形式分支满足
\[
Y_1=-b_1,\quad
Y_r=-\mathbf1_{r=2}b_2-HY_{r-1}
-\frac12\sum_{u+v=r}C(Y_u,Y_v).
\]
所以在完整参数多项式环上无需分母就有唯一解，deg_aY_r≤2r−1，并且
\[
\Gamma_{N,M,d}(a)=H_d A(X,Y_a(X)),\qquad
\deg_a\Gamma\le2d-2\quad(d\ge2).
\]
标量 A=Y²/2+bXY+cY³/3 给系数 −Cat_(d−2)b^dc^(d−2)/d，次数上界可达。

所有≤m-product 输出由 M=2m 覆盖。对电路 lift，种子可多项式求出；其 K0 的 unit-triangular D0 允许
\[
\delta z=D_0^{-1}\xi,\quad
\delta\lambda=\eta'+\tfrac12D_0^{-T}R_0D_0^{-1}\xi
\]
将二次项变成 −eta'^T xi，再用固定复变换变成 (U^TU+V^TV)/2。故**整族**电路参数多项式因子化通过 Gamma，而不只是逐点存在归一化。一般 regular-action family 的全局多项式归一化未声称成立。

每个 fixed-a 像点都有
\[
\operatorname{MC}(\Gamma(a))=O(N^2+M^2(d+1)^2),
\]
通用输出（参数也计输入）的普通电路 size 有 O((N+M+1)³(d+1)²) 上界。共享 XX、XY_r、Y_uY_v 即可直接由递归构造；tensor contractions 在固定系数下为免费线性组合。

**必须并列比较两个接口：**

| 接口 | 参数规模、次数 | 保留与放宽 |
|---|---|---|
| Centered Psi_(m,N,d) | 2mN+m²；2d−1 | 精确对应 m-product 的齐次 component；完整输出可能需齐次化开销 |
| Gamma_(N,2m,d) | O((N+m)³)；2d−2 | 覆盖同一 easy 类，且有 regular implicit 几何；整个像的 circuit budget 是较大的多项式 |

Gamma 不是“首次无拓扑低次数参数化”，也未证明它在固定预算下严格更强。其价值在于共享微分、辅助坐标对称和生成元结构可直接研究。nu_crit 要求完整值为 p；Gamma 只取 finite jet，二者 fixed-M image 不同问题。参数紧凑不等于能便宜列出指数长输出系数。

Gamma 对物理 GL_N 变量替换等变，对辅助正交坐标变换不变，加独立二次变量可稳定化。它的 vanishing ideal 可分解成实际表示模块；普通辅助 Hessian 特征值按 S^TKS 合同变化，不是内禀谱不变量。

## 13. Apolar 与联合乘法：真实区别及其反例

定义 A_p=C[Y]/Ann(p)，Ann 通过微分作用定义。对 per_n、det_n，
\[
\dim(A_p)_j=\binom nj^2,\quad\dim A_p=\binom{2n}n.
\]
前者是 signless square-zero/zeon 对角代数，后者是两份 exterior algebra 的对角乘积。各 generator multiplication 的 rank 与自然 aggregate Laplacian 谱一致；差异在 coherent joint products。

当 n≥3，Square-zero cone Z2(A)={a∈A1:a²=0} 对 determinant 是 rank≤1 矩阵锥，维数 2n−1；对 permanent 是所有 2×2 permanent 方程的零集，维数 n。后者的 row/column/2×2 quadric 分类已有 Laubenbacher–Swanson 文献；不声称定义理想根式。

Alper–Rowlands 的已知 Betti 公式给
\[
\beta_{2,4}(\det_n)=0,\quad
\beta_{2,4}(\operatorname{per}_n)=2\binom n2\binom n4.
\]
首次非线性 first-syzygy 区别在 n=4。R07 用 J(4,2) 上的 sums/differences 重构局部 kernel dimension18、linear-prolongation ranks18/17，完整有理检查已保留。

但这些不是 circuit budget 指标：

- Disjoint determinant blocks 的 apolar resolutions 张量积给 beta_2,4=binom(a+1,2)²binom(b+1,2)²=Theta(n⁸)，易算且 matching-supported，超过 permanent 的 Theta(n⁶)。
- 已知 permanent-only 非线性类本身就是 Koszul relation；把全部 Koszul classes 商掉也会把该区别全部删掉。
- 对 n≥4，h_n=Σ_r∏_i x_(i,i+r)+2det_n 是 concise、完整匹配支持的 VP 族。通过两种 complementary completions 的 2×2 determinant 非零，证明其 square-zero cone 与 permanent 有相同维数 n 和同样的 2n 个最高维行列分量。更低分量和 schemes 可不同。

完整共享实现约束可能仍有用，但尚未找到由这些 canonical invariants 推出超多项式辅助规模的定理。

## 14. Gaussian power 是整个计划的必要反例控制

令 q=Σ_i x_i²，p=q^a。其 middle differential matrix 为
\[
\partial^{\alpha+\beta}q^a=2^aa!\,\mathbb E[G^{\alpha+\beta}],\quad|\alpha|=|\beta|=a.
\]
这是严格正定的 real Gaussian Gram，故 middle catalecticant 满秩；低阶 annihilator 乘到中阶会矛盾，得到全部 Hilbert 函数
\[
h_j=\binom{N+\min(j,2a-j)-1}{\min(j,2a-j)}.
\]
与此同时 mu(q^a)≤ell(a)=O(log a)，dyadic 时精确等于 log₂a。满秩事实是经典结果，Gesmundo–Landsberg 已将此类 easy forms 用于受明确参数限制的 shifted-partial 非分离定理。

R04 还给出 O(N) harmonic/Fischer eigenvalues
\[
C_a\big|_{q^j\mathcal H_{a-2j}}
=2^aa!\frac{(N/2+a-j)_j}{j!}I,
\]
以及 growing-singleton strength 下界
\[
S_{2a-k,1^k}(q^a)\ge
\frac{\binom{N+a-1}{a}}{2^k\binom{N+a-\lceil k/2\rceil-1}{a-\lceil k/2\rceil}}
\ge2^{-k}(N/a)^{\lceil k/2\rceil}.
\]
所以若试图用 circuit cost 的固定次幂统一控制所有 k，该机制失败；允许 exponent 随 k 增长的界未被排除。Raw Gaussian evaluation 与 Wick-ordered evaluation 不同，不能漏掉 contractions。

## 15. 构造性证明、文献障碍与剩余主命题

“构造性”在这里须区分：显式 hard family、显式系数证书、证书可高效求值、以及对所有 n 成立的统一证明。这些不是同一要求。逻辑上的下界证书可以高次数或描述很大；若另加 poly-time test/低次数等算法要求，需逐项核对自然证明、hitting set、PIT 或 IPS 相关假设。

Raz elusive-map 方法和 Narayanan 2026 年 7 月的 sumset 方法是紧密先例。但 weighted-per coefficient map Psi_+(T) 本身就是从 C^(n²) 出发的 degree-n 映射；在 Gamma 的粗预算 P≥n²、r=2n−2≥n 下，竞争映射直接取它自己并 padding，故该 target **不可能 full (P,r)-elusive**。只需规避特定 Gamma，而不是规避所有同维数同次数映射；后者是过强且在本例为假的要求。单纯参数维数上界也不能自动形成秩差。

当前三条等价或充分研究目标如下：

1. **共同状态路线：**对所有合法 profile 和每个多项式预算，证明 permanent 所需 mu 超出预算，保留所有尾部、复用、相消及 support-zero 约束。
2. **驻值表示路线：**证明 nu_crit(per_n) 非多项式有界。不能只找一个表示的大谱或一个 canonical derivative module 的大维数，必须对所有小表示有效。
3. **Gamma 证书路线：**找到实际系数函数 F，使 Gamma*F=0 且 F(per_n)≠0，并有足以排除每种多项式规模的预算量词。方程消失于像的闭包，因此要求比 exact nonmembership 更强。

所有路线仍缺少同一个关键结构：**某个由小规模共享实现强制满足、能随预算扩展、且 permanent 违反的联合兼容性约束。** 它没有被重数出现性、原始谱、单一纤维度、支持内计数或换正交基替代。

下一轮应先固定一个 Gamma/实际 profile 的具体关系，然后让模型、算符、表示、目标和审查五个角色分别处理同一命题的不同依赖；不再并行积累互不相干的“per/det 区别”。若 easy control 反例成立，完整失败定理就是有效交付。每个阶段在对最终分离的贡献上应标记：模型转换、有限校准、受限下界、一般固定预算下界，或真正超多项式预算定理。

更详细的研究任务卡、应避免的陷阱及优先文献见 `06_OPEN/`。没有用“未来可能很有前景”代替任何未证的箭头。

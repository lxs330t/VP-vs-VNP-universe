# 电路分支：共同修正、单一负背景正规形，以及图相等约束的 discrepancy 障碍

## 0. 结论和适用范围

本分支没有证明用户所需的共同修正总秩预算，也没有得到一般电路下界。以下三点是可以完整复核的成果。

1. **保留真实门图的正背景正规形。** 任意复数域组多线性电路，若输出实系数张量 \(F\)，可以用线性门数损失生成两个单调组多线性电路输出 \(U_E\pm\epsilon F\)，其中 \(U_S=\prod_{e\in S}\sum_{a,b}X^{(e)}_{a,b}\)。原来的每个门都有一对共同生成的状态 \(U_{S_g}\pm\epsilon_gf_g\)。这是 Hrubeš 的 \(\epsilon\)-敏感正规化思想在当前模型的显式门图版本，不能作为全新的一般定理宣称。
2. **仅保留正前沿仍然不增加可用信息。** 对实张量，某个小 \(\epsilon>0\) 下 \(U+\epsilon F\) 的非负平衡乘积秩，与 \(F\) 的复平衡乘积秩只差常数因子和一个加性常数。因此，正前沿加一个通用 rank-one 负背景本身不能替代需要的新联合约束；必须继续保留实际门图及下面的成对递推。
3. **本轮独立推导的迁移障碍。** 图张量的“全部顶点标签一致”谓词，在任意边切分、任意输入概率分布下，矩形 discrepancy 都至少为 \(1/11\)。所以图 inner-product 文献里的指数小 discrepancy 机制不能直接用于本题，甚至不能靠更换输入分布修复。这与单切分精确矩阵秩 \(n^{|\partial S|}\) 完全相容。

以下所有“平衡切分”都指整个边变量组的切分，不拆开一个边组内的两个标签指标。修正问题仍严格采用**每个切分组只有一个共同 \(Q_S\)** 的量词，未使用按 \((S,Q)\) 另行细分的放宽。

## 1. 对象和符号

令 \(H=(V,E)\) 是无孤立点图，\(k=|E|\)，每条边 \(e=uv\) 对应变量组 \(X^{(e)}=(X^{(e)}_{a,b})_{a,b\in[n]}\)。总变量数 \(N=kn^2\)。

\[
T_{H,n}=\sum_{\phi:V\to[n]}\prod_{e=uv\in E}X^{(e)}_{\phi(u),\phi(v)}.
\]

对 \(S\subseteq E\)，定义
\[
U_S=\prod_{e\in S}u_e,
\qquad u_e=\sum_{a,b\in[n]}X^{(e)}_{a,b},
\qquad U_\varnothing=1.
\]

因此 \(U_S\) 在组集合 \(S\) 的每个组多线性单项式上系数都为 \(1\)。组多线性门 \(g\) 的类型记为 \(S_g\)：加法门两个输入同类型，非标量乘法门的两个类型不交。

## 2. 同门图的成对正状态正规形

### 命题 2.1

设一个大小 \(L\) 的复数域、二输入、无除法、允许复用的组多线性电路输出实系数 \(F\)。存在 \(\epsilon_0>0\)，使两个多项式
\[
U_E+\epsilon_0F,\qquad U_E-\epsilon_0F
\]
可由一个联合单调组多线性电路生成，门数不超过
\[
100(L+N+k+1).
\tag{2.1}
\]
对每个 \(0<\epsilon\le\epsilon_0\) 也有相同渐近预算。若输入电路本身为实电路，则每个原门 \(g\) 都对应两个输出
\[
P_g^\pm=U_{S_g}\pm\epsilon_g f_g,
\qquad \epsilon_g>0,
\tag{2.2}
\]
并且所有 \(P_g^\pm\) 共同沿原 DAG 的局部替换图生成。每个非空类型上的这两个多项式在全部合法类型单项式上都有严格正系数。

这里“单调”只指新电路里的实常数非负。\(\epsilon_g\) 和其他标量是可自由选取的实常数，不是在新电路中额外计算它们的数值。

### 完整构造

**实化。** 写每个复门输出 \(f_g=a_g+ib_g\)。加法分别计算实部和虚部；乘法使用
\[
\Re(f_hf_j)=a_ha_j-b_hb_j,
\qquad
\Im(f_hf_j)=a_hb_j+b_ha_j.
\]
每个原乘法门需要四个乘法、两个加法和至多一个乘 \(-1\) 的门；类型不变。零虚部可以作为相应类型的零输出。因而可以取实电路大小 \(L_{\mathbb R}\le8L+2\)。输出取其实部即为 \(F\)。下面对实电路工作。

**常数输入。** 若 \(f_g=c\in\mathbb R\)、类型为空，取
\[
\epsilon_g=\frac1{2(1+|c|)},\qquad P_g^\pm=1\pm\epsilon_gc.
\]
两个常数均严格大于或等于 \(1/2\)。

**变量输入。** 对组 \(e\) 的变量 \(x=X^{(e)}_{a,b}\)，取 \(\epsilon_g=1/2\)，并直接单调计算
\[
P_g^-=(u_e-x)+\tfrac12x,
\qquad
P_g^+=(u_e-x)+\tfrac32x.
\tag{2.3}
\]
这里没有使用一个减法门：所有补和 \(u_e-x\) 可由每组的前缀和、后缀和及相应拼接，用至多 \(3N\) 个加法共同生成；式 \(2.3\) 对全部输入增加至多 \(4N\) 个门。

**加法门。** 若 \(f_g=f_h+f_j\)，两个输入类型同为 \(S\)。置
\[
\epsilon_g=\frac{\epsilon_h\epsilon_j}{\epsilon_h+\epsilon_j},
\quad
\alpha=\frac{\epsilon_j}{\epsilon_h+\epsilon_j},
\quad
\beta=\frac{\epsilon_h}{\epsilon_h+\epsilon_j}.
\]
则 \(\alpha,\beta>0\)、\(\alpha+\beta=1\)、\(\alpha\epsilon_h=\beta\epsilon_j=\epsilon_g\)，所以
\[
P_g^\pm=\alpha P_h^\pm+\beta P_j^\pm
=U_S\pm\epsilon_g(f_h+f_j).
\tag{2.4}
\]
联合增加四个标量乘法和两个加法。

**乘法门。** 若 \(f_g=f_hf_j\)、\(S_h\cap S_j=\varnothing\)，置 \(\epsilon_g=\epsilon_h\epsilon_j\)。计算
\[
\begin{aligned}
P_g^+&=\tfrac12(P_h^+P_j^++P_h^-P_j^-),\\
P_g^-&=\tfrac12(P_h^+P_j^-+P_h^-P_j^+).
\end{aligned}
\tag{2.5}
\]
展开后，两式的交叉项分别抵消，得到
\[
P_g^\pm=U_{S_h}U_{S_j}\pm\epsilon_h\epsilon_jf_hf_j
=U_{S_g}\pm\epsilon_gf_g.
\]
式 \(2.5\) 本身只使用非负实常数和加乘：联合增加四个乘法、两个加法、两个标量乘法。

原图每个门的一对状态只计算一次，所有后继共享。输入补和预算至多 \(7N\)，每个原实门新增至多 \(8\) 个门，再计入 \(U_E\) 和常数，得到 \(2.1\) 的保守明确界。正系数由输入情形、严格正权重和组不交乘法归纳保持。

对较小 \(\epsilon\)，令 \(\theta=\epsilon/\epsilon_0\in(0,1]\)，再用
\[
U_E\pm\epsilon F=(1-\theta)U_E+\theta P_o^\pm
\tag{2.6}
\]
即可。

### 2.2 对共同修正目标的准确意义

把精确电路写为
\[
F=\epsilon_0^{-1}(P_o^+-U_E).
\tag{2.7}
\]
这说明一般精确模型可以规约到：**一个单调组多线性 DAG，加上最后一个通用 rank-one 背景的减法**。所有非法系数都可在最后一处抵消。因而“负门数量少”“只有一个缺陷背景”“中间各门全支撑”不能作为一般模型低复杂性的替代指标。

取 \(P_o^+\) 的真实单调乘法前沿，得到
\[
U_E+\epsilon_0F=\sum_i A_i(X^{S_i})B_i(X^{S_i^c}),
\quad A_i,B_i\text{ 系数非负},
\quad i\le O(L+N).
\tag{2.8}
\]
任选一个允许平衡切分将 \(U_E=U_SU_{S^c}\) 放入该组，就得到一个精确计算 \(F\) 的真实前沿，除一个组可能带负项外，其余组均非负。

若能只针对这种正规形证明用户的共同修正预算，便能转回原电路的前沿。确切地，设原前沿为 \(F_S\)，正规形前沿为 \(F'_S\)，且正规形得到一致输出组 \(G_S\)。允许引入新切分后，所有族都在切分并集上以零补齐，令
\[
E_S=F_S-G_S.
\]
则 \(\sum_SE_S=0\)，原输出不变，每个非零 \(G_S\) 保留自己的一个共同 \(Q_S\)，并且
\[
\sum_S\rank_S E_S
\le\sum_S\rank_S F_S+\sum_S\rank_S G_S
\le L+\sum_S\rank_S F'_S+\sum_S\rank_S E'_S.
\tag{2.9}
\]
对只在原前沿出现而 \(G_S=0\) 的切分，零张量在任意 \(Q_S\) 上一致；扩张图在足够大 \(k\) 时提供所需 \(|\partial S|\ge t\)。这一转移没有把不同 \(Q\) 的组暗中合并。

计算 \(T_{H,n}\) 的电路必须读取所有 \(N\) 个变量；无论把输入门计入大小，还是仅计二输入运算门，均有 \(N=O(L)\)。因此上面的线性损失不会改变所提预算的量级。

### 2.3 \(\epsilon\) 的真实代价

令 \(b_g=-\log_2\epsilon_g\)。上面的递推严格给出
\[
b_g=\log_2(2^{b_h}+2^{b_j})\quad(+),
\qquad
b_g=b_h+b_j\quad(\times),
\tag{2.10}
\]
输入常数则有 \(b_g=1+\log_2(1+|c|)\)。这个数依赖实际常数和门图，不能在任意复常数模型中直接替换成 \(O(k\log n)\)，更不能无条件换成 \(O(\log k\log L)\)。

例如，即使计算本来极廉价的 \(U_E\)，若每组 \(m\) 个变量通过二输入求和计算，再把 \(k\) 组相乘，式 \(2.10\) 的直接递推也会产生 \(\epsilon_0=(2m)^{-k}\)。这是该统一递推的损失，不是 \(U_E\) 的真实复杂度下界；它说明仅靠此正规化中显式得到的 \(\epsilon_0\) 无法直接支付目标预算。

另一个独立的标量校准是固定门数电路 \(x\mapsto Cx\mapsto C^{-1}(Cx)=x\)，其中 \(C>0\) 任意。按上述输入和乘法递推，输出扰动参数为
\[
\epsilon_o=\frac{C}{8(C+1)^2},
\]
它在门数不变、输出仍为单个系数为 \(1\) 的单项式时也能任意趋近于零。这只反驳“此具体门图正规化自动给出大小依赖的 \(\epsilon_0\) 下界”，不反驳同一输出存在另一种更好的正规形。对未知的 \(T\) 电路也可在输出附加这一相消标量对；因此最终的修正预算必须不受这种无害标量重参数化影响。


## 3. 正前沿的存在本身等价于普通跨切分秩

设 \(\mathcal B\) 是非空的允许切分集合，\(\operatorname{br}_{\mathbb C}(F)\) 表示最少复乘积项数，每项可以使用自己的 \(S\in\mathcal B\)。\(\operatorname{br}_+(P)\) 表示两个因子都系数非负的对应最少项数。

### 命题 3.1

对任意非零实张量 \(F\)，
\[
\operatorname{br}_{\mathbb C}(F)-1
\le \inf_{\epsilon>0}\operatorname{br}_+(U_E+\epsilon F)
\le4\operatorname{br}_{\mathbb C}(F).
\tag{3.1}
\]
右侧上界对某个 \(\epsilon_0>0\) 成立；对所有足够小的 \(\epsilon>0\)，右侧加 \(1\) 即成立。

**证明。** 设复秩为 \(r\)。对一个复乘积 \(A\otimes B\)，取实部得到
\[
\Re(A\otimes B)=\Re A\otimes\Re B-\Im A\otimes\Im B.
\]
所以 \(F\) 可以写成至多 \(2r\) 个实乘积 \(C_i=A_i\otimes B_i\)，符号可吸收到 \(A_i\) 中。因坐标有限，可选 \(a_i,b_i>0\)，使 \(U_{S_i}\pm a_iA_i\)、\(U_{S_i^c}\pm b_iB_i\) 全部系数严格为正。置 \(\epsilon_i=a_ib_i\)。有
\[
U_E+\epsilon_iC_i
=\tfrac12(U_{S_i}+a_iA_i)(U_{S_i^c}+b_iB_i)
+\tfrac12(U_{S_i}-a_iA_i)(U_{S_i^c}-b_iB_i).
\tag{3.2}
\]
令
\[
\epsilon_0=\left(\sum_i\epsilon_i^{-1}\right)^{-1},
\qquad w_i=\epsilon_0/\epsilon_i,
\qquad \sum_iw_i=1.
\]
则
\[
U_E+\epsilon_0F=\sum_iw_i(U_E+\epsilon_iC_i)
\]
有至多 \(4r\) 个非负乘积项。较小 \(\epsilon\) 用式 \(2.6\) 再加一个 \(U_E\) 项。

反向若 \(U_E+\epsilon F\) 有 \(q\) 个非负平衡乘积项，减去一个 \(U_E\) 项并除以 \(\epsilon\)，即为 \(F\) 的 \(q+1\) 项复平衡分解。证毕。

**解释。** 这条命题不涉及电路成本，也不涉及标签固定或 \(Q_S\)。它准确排除了一个潜在误解：仅把复杂抵消改写为“许多正项之和减去一个通用背景”，不会比原来的普通平衡秩问题更强。可用的新信息必须在命题 2.1 的**同一个 DAG 的全部成对递推**里，而不能只保留式 \(2.8\) 的存在性。

## 4. 图一致性谓词的通用 discrepancy 下界

固定任意边切分 \(E=S\sqcup S^c\)。行输入 \(x\) 是 \(S\) 内所有边端点的标签，列输入 \(y\) 是 \(S^c\) 内所有边端点的标签。令
\[
\mathsf{Con}_H(x,y)=1
\]
当且仅当所有顶点的全部关联边都给它同一个标签。图张量系数矩阵就是这个 \(0/1\) 矩阵。

对任意行列输入分布 \(\mu\)，定义
\[
\operatorname{disc}_{\mu,S}(\mathsf{Con}_H)
=\max_{R=A\times B}
\left|\sum_{(x,y)\in R}\mu(x,y)(2\mathsf{Con}_H(x,y)-1)\right|.
\tag{4.1}
\]

### 命题 4.1（本轮独立推导）

对所有 \(H,n,S\) 和所有输入概率分布 \(\mu\)，
\[
\boxed{\operatorname{disc}_{\mu,S}(\mathsf{Con}_H)\ge\frac1{11}.}
\tag{4.2}
\]

特别是，这一结论不依赖边界大小、扩张率或标签数；它阻止对原标签一致性谓词直接套用“所有平衡切分均有指数小 discrepancy”的方法。

### 完整证明

令 \(B=\partial_HS\)。一个行输入若在每个顶点的 \(S\)-侧关联边上局部一致，就能读出唯一的边界标签向量 \(\lambda\in[n]^B\)。定义
\[
A_\lambda=\{x:x\text{ 在 }S\text{ 内局部一致，且边界标签为 }\lambda\},
\]
同样定义 \(B_\lambda\) 为列侧的局部一致输入。不同 \(\lambda\) 的 \(A_\lambda\) 两两不交，\(B_\lambda\) 也两两不交，并且
\[
\mathsf{Con}_H^{-1}(1)=\bigsqcup_{\lambda\in[n]^B}A_\lambda\times B_\lambda.
\tag{4.3}
\]

记接受总质量
\[
p=\mu(\mathsf{Con}_H^{-1}(1)).
\]
全输入矩形的偏差绝对值为 \(|2p-1|\)。若 \(p\le5/11\)，它至少是 \(1/11\)，结论成立。

现在设 \(p\ge5/11\)。对每个 \(\lambda\) 独立以概率 \(1/2\) 选中，令选择集合为 \(Z\)，取矩形
\[
R_Z=\left(\bigcup_{\lambda\in Z}A_\lambda\right)
\times\left(\bigcup_{\lambda\in Z}B_\lambda\right).
\tag{4.4}
\]
任意接受输入位于同一个编号块，因此落入 \(R_Z\) 的概率为 \(1/2\)。任意拒绝输入若两侧都局部一致，其两个不同编号必须都被选中，因此概率为 \(1/4\)；如果有一侧不局部一致，落入概率为 \(0\)。所以
\[
\begin{aligned}
\mathbb E_Z\sum_{(x,y)\in R_Z}\mu(x,y)(2\mathsf{Con}_H(x,y)-1)
&\ge\frac p2-\frac{1-p}{4}\\
&=\frac{3p-1}{4}\\
&\ge\frac1{11}.
\end{aligned}
\tag{4.5}
\]
至少存在一个 \(Z\) 达到该期望。命题得证。

### 4.2 为什么不与精确秩矛盾

每个块 \(A_\lambda\times B_\lambda\) 在系数矩阵中是全一矩阵；块间为零。所有边界标签均可实现，所以
\[
\rank\operatorname{Flat}_S(T_{H,n})=n^{|B|}.
\tag{4.6}
\]
discrepancy 允许矩形包含非法输入，只要求总体有统计偏差；精确块秩不允许把应当为零的系数漏掉。因此常数 discrepancy 与巨大精确秩描述的是不同要求。

均匀半边标签分布下这个区别更直接：合法概率为
\[
p_{\rm unif}=n^{|V|-2k},
\]
故全矩形已经给出 \(\operatorname{disc}\ge|1-2n^{|V|-2k}|\)，在有界度扩张图的通常参数中趋近于 \(1\)。命题 4.1 进一步说明，改换到任何非均匀分布也不能得到趋于零的 discrepancy。

## 5. 文献接口及原参数审计

### 5.1 Hrubeš 2020

Pavel Hrubeš, *On \(\epsilon\)-sensitive monotone computations*, **Computational Complexity 29**, article 6 \(2020\), DOI [10.1007/s00037-020-00196-6](https://doi.org/10.1007/s00037-020-00196-6)。作者原文：<https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf>。

已读 Thm 2.1、Lemma 4.1、Lemma 4.4 和 §4.1。一般定理把低次数实电路计算转换为通用多项式加足够小扰动的单调计算，§4.1 讨论其他通用多项式及多线性情形。命题 2.1 是这个思想在当前带类型 DAG 上的显式成对实现；“一般抵消可集中到最后一次减法”本身不是本轮首创。

原文定理只保证某个依赖输入电路的 \(\epsilon_0>0\)。当前允许任意复常数，因此我们保留式 \(2.10\)，不把 \(\epsilon_0\) 无条件换成某个仅依赖门数的阈值。

工具引用：`turn743view0`, `turn746view0`, `turn746view2`。

### 5.2 Chattopadhyay–Ghosal–Mukhopadhyay 2022

Arkadev Chattopadhyay, Utsab Ghosal, Partha Mukhopadhyay, *Robustly Separating the Arithmetic Monotone Hierarchy via Graph Inner-Product*, **FSTTCS 2022**, LIPIcs 250, article 12, pp.12:1–12:20, DOI [10.4230/LIPIcs.FSTTCS.2022.12](https://doi.org/10.4230/LIPIcs.FSTTCS.2022.12)。

原文 PDF：<https://drops.dagstuhl.de/storage/00lipics/lipics-vol250-fsttcs2022/LIPIcs.FSTTCS.2022.12/LIPIcs.FSTTCS.2022.12.pdf>。

已读 Thm 1.1、Thm 1.2、§2.1、§2.5、§4。其图 inner-product 为
\[
\operatorname{IP}_G(a_1,\ldots,a_q)
=(-1)^{\sum_{uv\in E(G)}\langle a_u,a_v\rangle},
\quad a_v\in\{0,1\}^m,
\]
变量组放在**顶点**，系数谓词为内积奇偶性。Thm 1.2 对常度扩张图给出通用背景加减该 \(0/1\) 系数多项式的单调电路下界 \(2^{\Omega(qm)}\)，但要求 \(\epsilon\ge2^{-cqm}\)。其证明使用 \(\gamma=2^{-\Omega(qm)}\) 的 discrepancy，并给出形如 \(\epsilon/(3\gamma)\) 的下界。

这不是我们“边组、顶点标签全相等”的张量。命题 4.1 证明原谓词的 discrepancy 在任何分布下都是常数下界，故这一路径不能原样迁移。即使找到一个可控的表示变换，还必须支付变换后的 \(\epsilon\) 损失；只知道 \(\epsilon>0\) 不足以满足该文阈值。

若仅能保证 \(\epsilon\ge L^{-c_1k}\)，而某个方法的目标优势为 \(n^{c_2k}\)，代入下界也只得到
\[
L\ge \epsilon n^{c_2k}\ge L^{-c_1k}n^{c_2k}
\quad\Rightarrow\quad
L\ge n^{c_2k/(1+c_1k)}=n^{\Omega(1)},
\]
并不排除所有固定幂次。当前目标要求的是只有 \(O(\log k)\) 次幂的损失，这个差别不能忽略。

工具引用：`turn753view0`, `turn754view0`, `turn754view2`, `turn754view4`（第 2 页截图核读）。

### 5.3 其他已核对的来源

- Alexis de Colnet and Stefan Mengel, *A Compilation of Succinctness Results for Arithmetic Circuits*, KR 2021, pp.205–215, DOI [10.24963/kr.2021/20](https://doi.org/10.24963/kr.2021/20)。PDF <https://proceedings.kr.org/2021/20/kr2021-0020-de-colnet-et-al.pdf>。Lemma 10 对确定性正函数电路说明改去负常数可单调化。这里的确定性指两个加法分支在赋值上支撑不交，不能由输出系数非负推出。对当前正式组多线性多项式，必须先使用一热赋值对应系数再检查这一条件。未把此受限定理作为新进展。
- C. S. Bhargav, Shiteng Chen, Radu Curticapean, Prateek Dwivedi, *Monotone Bounded-Depth Complexity of Homomorphism Polynomials*, MFCS 2025, DOI [10.4230/LIPIcs.MFCS.2025.19](https://doi.org/10.4230/LIPIcs.MFCS.2025.19)。已读引言与主要定理以核对图宽度/单调复杂性接口；这些界不能跨越本题的任意复系数抵消。
- Benjamin Rossman and Davidson Zhu, *Multi-Quadratic Sum-Of-Squares Lower Bounds Imply VNC1 ≠ VNP*, ITCS 2026, DOI [10.4230/LIPIcs.ITCS.2026.113](https://doi.org/10.4230/LIPIcs.ITCS.2026.113)。已读 §5 的联合分解秩 \(\rho\) 与 §6 的 partial-transpose 上界，未找到能保持当前完整边组并解决目标修正预算的直接迁移，故未声称应用其公式得到本题下界。

## 6. 对根任务最有用的剩余检验

可以把用户的待证共同修正预算等价地集中到以下更具体的真实电路子问题：

> 对命题 2.1 的成对 DAG，若输出差 \(P_o^+-U_E=\epsilon_0T_{H,n}\)，能否利用全部局部恒等式 \(2.4\)–\(2.5\)，在**对任意小 \(\epsilon_0>0\) 都统一**的预算内，把这一差的真实平衡前沿重组为各有一个 \(|Q_S|\ge\lceil\log^2k\rceil\) 的一致组，并将总跨切分修正秩控制在 \(\exp(O(k\log k))L^{O(\log k)}\)？

这没有证明原命题，只减少了需要直接处理的符号形式：可以只面对一个单调 DAG 与一个通用背景的最终差。它同时说明为什么普通支持覆盖、少量负门、正前沿存在性，以及图 IP 的低 discrepancy 都不足够。真正未控制的部分是：**同一 DAG 的成对互补状态，能否以低秩代价把一个任意小的精确系数方向从通用背景中共同提取出来。**


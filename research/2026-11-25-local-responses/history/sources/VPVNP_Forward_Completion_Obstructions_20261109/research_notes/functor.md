# 层障碍在物理限制下的行为：两类反例与显式常秩退化

本札记服务于固定目标 (29)、局部来源映射 (30)、层障碍 (24)。以下全为精确复线性代数；没有得出图目标上的低预算反例，也没有得出 VP 与 VNP 分离。

## 1. 首先区分两种投影后的来源

设物理限制为 $P=\bigotimes_eP_e$，并把限制后的物理空间取为 $H'_e=P_eH_e$（所以每个 $P_e$ 对其指定目标满射）。候选节点为 $F_S$，最小两侧支持为 $U_S,W_S$。限制后的节点是 $F'_S=PF_S$，其最小支持只保证

$$U'_S\subseteq P_SU_S,\qquad W'_S\subseteq P_{E\setminus S}W_S.$$

固定边空间 $D_{S,T}=U_S\otimes H_{T-S}\otimes W_T$ 的直接像为

$$\bar D_{S,T}=P_SU_S\otimes P_{T-S}H_{T-S}\otimes P_{E\setminus T}W_T.$$

它可能严格大于重取最小支持后的 $D'_{S,T}$。

**命题 1（继承支持的自然性）。** 若对限制后的边仍使用 $\bar D_{S,T}$，则投影所有边张量把相容流变为相容流，并诱导 $\mathcal O_j\to\bar{\mathcal O}_j$，使 $\omega_j(F)\mapsto\bar\omega_j(PF)$。投影模型的不相容证书可逐节点与 $P$ 复合拉回。

证明：投影与每个入端和出端的求和交换，故把 $\ker A,\ker C,\ker\sigma$ 分别映入对应核。对商取诱导映射即得；共同解及对偶拉回直接代入即可。

**命题 2（所有节点秩保持时可以重取最小支持）。** 若对每个节点

$$\operatorname{rank}\operatorname{Flat}_S(PF_S)=\operatorname{rank}\operatorname{Flat}_S(F_S)=r_S,$$

则 $U'_S=P_SU_S,W'_S=P_{E-S}W_S$，从而 $D'_{S,T}=\bar D_{S,T}$，命题 1 对原最小来源模型成立。

证明：最小支持维数均为 $r_S$，像空间维数至多 $r_S$；包含关系迫使维数相等及空间相等。特别地，每个节点两侧的限制在该最小支持上单射。这里没有断言诱导的障碍映射为单射。

### 1.1 重取最小支持可以把相容族变成不相容族

取三组 $x,y,z$，至少有坐标 $x_0,x_1,y_0,y_1,z_0$，令

$$p=x_0(y_0+y_1)z_0-x_1(y_0-y_1)z_0.$$

节点设

$$F_\varnothing=F_{xyz}=p,\quad F_x=p,\quad F_{xy}=x_0(y_0+y_1)z_0,\quad F_{xz}=-x_1(y_0-y_1)z_0,$$

其余节点零。沿两条链 $\varnothing\to x\to xy\to xyz$ 与 $\varnothing\to x\to xz\to xyz$ 发送相应张量，即为原最小支持上的相容流。$F_x$ 的 $x|yz$ 秩为 2，两个二组节点秩为 1。

物理坐标删除 $y_1\mapsto0$ 后，$F'_x=(x_0-x_1)y_0z_0$，故 $U'_x=\mathbb C(x_0-x_1)$。可是 $F'_{xy}=x_0y_0z_0$，而它唯一非零前驱为 $x$。因此

$$F'_{xy}\notin U'_x\otimes H'_y\otimes W'_{xy}.$$

投影节点族连前向局部生成都失败。继承原二维 $P_xU_x$ 时没有问题。故不能把“投影后重饱和候选的失败”当成原候选的反证。投影后的输出当然仍有廉价实际程序；压缩它一般会改变指定节点张量。这个例子与总体最小成本 $\beta$ 的限制单调性完全相容。

## 2. 显式四组族：全部真坐标投影都消去真实障碍

令 $M\ge3,m=M-1$，前三组空间 $X,Y,Z$ 的维数为 $m$，第四组 $W$ 的维数为 $M$。写 $V=X\otimes Y\otimes Z$。第四组基为 $w_1,\ldots,w_M$，在其上取泛函

$$a=(1,\ldots,1),\qquad b=(1,2,\ldots,M),\qquad q=a+b.$$

设三个超平面 $J_1=\ker a,J_2=\ker b,J_3=\ker q$。它们的基分别取

$$j_i=w_i-w_M,\quad \ell_i=Mw_i-iw_M,\quad v_i=(M+1)w_i-(i+1)w_M,\qquad1\le i\le m.$$

定义三个张量

$$R_1=\sum_{r,i=1}^m x_r y_i z_r j_i,$$
$$R_2=\sum_{r,i=1}^m x_r y_r z_i\ell_i,\qquad R_3=\sum_{r,i=1}^m x_r y_r z_i v_i,$$

以及固定输出 $p=R_1+R_2+R_3$。

节点族为

$$F_x=F_y=F_z=p/3,\quad F_w=0;$$
$$F_{xy}=R_1,\quad F_{yz}=R_2,\quad F_{xz}=R_3,$$

其他二组节点零；三组节点 $F_{xyw}=R_1,F_{yzw}=R_2,F_{xzw}=R_3,F_{xyz}=0$；两端为 $p$。

### 2.1 逐节点最小支持与预算完全可算

$R_1$ 的 $xy|zw$ 展开把基向量 $x_ry_i$ 一一映到独立的 $z_rj_i$；故其秩为 $m^2$，且 $W_{xy}=Z\otimes J_1$。同理

$$W_{yz}=X\otimes J_2,\qquad W_{xz}=Y\otimes J_3,$$

三个秩都是 $m^2$。

证明 $p$ 在 $x|yzw,y|xzw,z|xyw$ 上皆满秩 $m$，只需看任何一个第四组坐标切片。对 $1\le i\le m$，

$$p_i:= [w_i]p=\sum_r x_ry_i z_r+(2M+1)\sum_r x_ry_rz_i.$$

对 $x$，第 $r$ 行为 $y_i z_r+(2M+1)y_rz_i$，它们线性独立；$r=i$ 的独特坐标系数为 $2M+2\ne0$。对 $y$，除第 $i$ 行外，各行是非零不同的 $x_rz_i$；第 $i$ 行含 $\sum_rx_rz_r$，因此同样独立。$z$ 对称地处理。

最后坐标为

$$p_M=-\sum_{r,i}x_ry_i z_r-\sum_{r,i}(2i+1)x_ry_rz_i.$$

对 $x$ 行的线性关系 $\sum_r\alpha_r[ x_r]p_M=0$，查看 $y_rz_r$ 坐标得到 $-(2r+2)\alpha_r=0$。对 $y$，查看 $x_rz_i,r\ne i$ 先得到每个行系数为零；对 $z$，查看 $x_ry_i,r\ne i$ 同理。这里 $m\ge2$。所以每个单独 $w_i$ 切片都具有三种单组满秩。

由此 $U_x=X,U_y=Y,U_z=Z$，关键层六条边的空间精确为

$$D_{x,xy}=D_{y,xy}=V\otimes J_1,$$
$$D_{y,yz}=D_{z,yz}=V\otimes J_2,$$
$$D_{x,xz}=D_{z,xz}=V\otimes J_3.$$

三个三组节点在其原生切分上的秩都是 $m$。总节点秩预算为

$$R=2+3m+3m^2+3m=3m^2+6m+2.$$

首末层及二组到三组层都有显然共同流：各自发送需求，二组到三组只添 $w$。故唯一可失败的是六边形中层。

### 2.2 对六边形共同方程作完整消元

一般令左需求 $L_x,L_y,L_z$，右需求 $R_1,R_2,R_3$，并且各层和相等、$R_i\in V\otimes J_i$。设边 $x\to xy$ 上的未知量为 $A$。其余五条边由 $A$ 强制表示为

$$g_{y,xy}=R_1-A,\quad g_{y,yz}=A+L_y-R_1,$$
$$g_{x,xz}=L_x-A,\quad g_{z,yz}=R_2-A-L_y+R_1,$$
$$g_{z,xz}=R_3-L_x+A.$$

它们属于相应边空间，当且仅当

$$a(A)=0,\quad b(A)=b(R_1-L_y),\quad q(A)=q(L_x).$$

因 $q=a+b$，可解性准确等价于一个 $V$ 值等式

$$D:=q(L_x)+b(L_y)-b(R_1)=0.$$

本例 $L_x=L_y=L_z=p/3$，并且 $a(R_2)=a(R_3)$，故

$$D=\frac{(a+2b)p-3bR_1}{3}=\frac13\sum_{r,i}(M-i)x_ry_i z_r\ne0.$$

所以本节点族通过全部单侧生成和层和，却不相容。对任意检测 $D$ 的 $\rho\in V^*$，完整对偶可取

$$\varphi_x=\rho\otimes q,\quad\varphi_y=\rho\otimes b,\quad\varphi_z=0,$$
$$\psi_{xy}=\rho\otimes b,\quad\psi_{yz}=\psi_{xz}=0.$$

逐边差分别为 $\rho\otimes a,0,\rho\otimes b,0,\rho\otimes q,0$，准确湮灭全部允许空间；配对值为 $\rho(D)$。

事实上全部通常向量割条件也通过。六边形按右端染三色，每色恰为两条相邻边。如果一个割跨至少两色，允许边之和包含 $V\otimes(J_i+J_j)=V\otimes W$，覆盖全部需求；如果只跨一色，它隔离相应右端节点（或其补集），需求恰落在 $V\otimes J_i$；无跨边时总需求为零。

本层 $\dim\mathcal O=\dim V=m^3$，通过上述消元障碍可直接识别为 $D$。另一核算：$\dim\mathcal E=6m^4$，$\operatorname{rank}A=3m^4$，$\operatorname{rank}C=3m^3M$，$\operatorname{rank}\sigma=m^3M$，$c=\dim(K^+\cap K^-)=m^3(M-2)$，代入旧公式得到 $m^3$。

### 2.3 任意非空真坐标投影之后，原最小来源候选皆相容

取非空真子集 $I\subsetneq[M]$，令 $P_I:W\to\mathbb C^I$ 保留相应坐标。因为 $a,b,q$ 的所有坐标均非零，每个超平面 $J_i$ 都满足

$$P_IJ_i=\mathbb C^I.$$

理由：指定保留坐标后，至少一个丢弃坐标可用来解唯一的超平面方程。三个右节点的最小后向支持因而分别为 $Z\otimes\mathbb C^I,X\otimes\mathbb C^I,Y\otimes\mathbb C^I$：原右节点对 $H_{\rm remaining}\otimes J_i$ 满秩，投影后仍对其像满秩。因每个 $w_i$ 单切片都有三种单组满秩，左节点最小前向支持仍是 $X,Y,Z$。

所以投影后六条关键边的允许空间全部等于 $V\otimes\mathbb C^I$。六边形连通，层和相等即保证有复数向量流。其余层照旧有显然流，故全部投影节点族相容。

特别地，若只删除一个坐标，$J_i\to\mathbb C^{M-1}$ 全是同构：**全部节点原生秩保持，关键层每条允许边的投影都是单射，而非零障碍仍被映为零。** 丢失的是不同边空间之间的共同线性关系，不是单个节点秩或单条边的坐标信息。

这说明：对任意 $t$，取 $M>t$，只检验第四组任意 $\le t$ 个系数坐标的全部投影，仍不能推出原候选相容，也不能保证检测其非零障碍。投影各自的共同解不必来自一套共同原解。

## 3. 同一显式族产生固定输出、固定节点秩的非闭相容集

再取 $c=(1^2,2^2,\ldots,M^2)$。$a,b,c$ 线性无关。令

$$u=\tfrac45w_1-\tfrac15w_2,\quad u_1=-\tfrac25w_1+\tfrac25w_2,\quad u_2=\tfrac65w_1-\tfrac35w_2.$$

它们满足 $q(u)=1,c(u)=0,u=u_1+u_2,a(u_1)=0,b(u_2)=0$。记

$$W_0=(\operatorname{id}_V\otimes c)R_3\in V.$$

定义多项式变形

$$R_1(t)=R_1+tW_0\otimes u_1,\quad R_2(t)=R_2+tW_0\otimes u_2,$$
$$R_3(t)=R_3-tW_0\otimes u.$$

三者之和恒为原 $p$。前两者仍落在 $V\otimes J_1,V\otimes J_2$；第三者落在

$$V\otimes J_3(t),\quad J_3(t)=\ker(q+tc).$$

因为 $I-tuc$ 可逆（$c(u)=0$，逆为 $I+tuc$），且把 $J_3(0)$ 同构到 $J_3(t)$。节点族照第 2 节设置，但用 $R_i(t)$ 替换右节点及对应三组节点，左节点 $p/3$ 固定。

所有节点秩在 $t=0$ 已达到各自允许空间的最大值。所选非零极大子式是 $t$ 的多项式，在零点不为零，所以除去一个不含零的有限参数集合后，所有节点秩向量以及预算 $R$ 保持不变。

对 $t\ne0$，法向量 $a,b,q+tc$ 独立。六边形共同方程为

$$a(A)=0,\quad b(A)=b(R_1(t)-p/3),\quad(q+tc)(A)=q(p/3)+t c(p/3).$$

注意最后的右端必须是 $(q+tc)(p/3)$，不能遗漏 $t c(p/3)$。三个独立泛函组成 $W\twoheadrightarrow\mathbb C^3$，故对每个 $V$ 系数均可解，整个候选相容。$t=0$ 则由第 2 节非零 $D$ 不相容。

更精确地，消去前两式得到任何共同解都必须满足

$$t\,c(A)=D+t\left(c(p/3)-b(u_1)W_0\right),$$

即

$$c(A)=\frac Dt+c(p/3)-\frac25W_0.$$

由于 $D\ne0$，至少一个固定系数泛函在每个共同解上按 $1/t$ 发散。因此这不是找到了某个不良表示而另有有界共同表示：**该指定节点族上的所有共同边流均必须发散。**

结论：即使固定输出 $p$，固定逐节点秩，局部来源始终满秩，且节点张量本身多项式有界地收敛，相容节点族的集合仍可非闭。极限会产生新的 $\omega_j\ne0$。这不表明固定输出复杂度集合不闭；同一 $p$ 仍可换用其他相容节点族。它只是禁止把（24）的全称候选搜索未经证明地紧化为闭集，或免费用有界共同边流实现所有极限。

## 4. 填充到等组维数

上述前三组维 $m$、第四组维 $M$。若模型要求每组维 $N=n^2$，可取 $M=N$、$m=N-1$，把前三组嵌入固定 $(N-1)$ 维坐标子空间。所有节点秩和输出不变。部分边的自由物理组因填充而增加额外坐标，但任何共同解经前三组坐标投影都还原为上面的共同解；故原不相容性保持，既有相容解也仍有效。对偶扩展为在额外坐标上为零即可。关键层的 $w$ 投影仍在每条允许边上单射。

此时 $R=3(N-1)^2+6(N-1)+2=3N^2-1=3n^4-1$，仍属多项式预算。然而输出为上述显式廉价 $p$，不是指定扩张图张量。这些例子约束的是一般推理步骤，不推翻图目标（24）。

## 5. 文献接口与边界

Ghrist–Hiraoka, *Applications of Sheaf Cohomology and Exact Sequences to Network Coding*, RIMS Kôkyûroku 1752 (2011), pp.31–40，原文 https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1752-05.pdf。其框架强调固定线性网络信息的全局可延拓性可由余核与长正合列控制。这里继承边空间的投影自然性符合这一思想；但重取张量最小支持是依赖需求的非线性操作，不能直接视为固定 sheaf 的态射。

Maszczyk, *Distributive lattices and cohomology*, arXiv:0811.3997。三超平面非分配关系提供可见的共同关系；本札记没有调用该文定理推导复杂度，而是把所有六边形方程直接解出。

上述命题与反例是针对本项目模型的本轮推导，不作历史首创性声称。最核心的新校准是：要把物理限制用作（24）的检测器，必须说明来源是否继承、何时允许重饱和、以及为什么不同投影的解能联合提升；保留每个节点的秩仍不足以解决最后一步。

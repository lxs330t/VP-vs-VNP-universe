# 参数化分离接口的独立最终审计

> 新颖性与归属更新（2026-11-25）：抽象参数分离及定性阶数阈值有更短的外部/既有文献推导；本文保留具体证明与预算。当前贡献定位见 [新颖性审计](../docs/NOVELTY_AUDIT_20261125.md)。

日期：2026-11-25。

审计对象：

- [参数化分离证明](../docs/PARAMETERIZED_SEPARATION.md)
- [统一局部响应下界](../docs/LOCAL_JET_THEOREM.md)

**结论：数学接口通过审计。** 在保留外部 Euclidean price theorem G 及已经审计的统一 rook 下界作为前提的情况下，证明正确得到

$$
\mathcal R\in\mathrm{VW}[1]_{\mathbb C},\qquad
\mathcal R\notin\mathrm{VFPT}_{\mathbb C},\qquad
\mathrm{VFPT}_{\mathbb C}\subsetneq\mathrm{VW}[1]_{\mathbb C}.
$$
第一项 membership 无条件；后两项依赖已声明的外部输入。未发现需要修改定理、量词或证明的实质漏洞。本审计没有重新认证外部 G 的完整证明，也没有新增文献首创性或 Boolean 类分离声明。

## 1. 统一下界确实覆盖固定参数切片

`LOCAL_JET_THEOREM` 的 (U) 给固定常数 c,C,H₀,N₀，使所有 N≥N₀、H₀≤h≤N/2 同时满足

$$
\log_2\underline L(R_{N,h})
\ge c\,x\sqrt{\min\{h,x/\sqrt{\log x}\}}-Cx,
\qquad x=\log_2N.
$$
这些常数不依赖 h。其证明中的 expander 度、平衡扩张常数、m/x 比例及 d 的缩放比例都先固定。d≤a x/√log x 保证价格条件统一成立；h₀=O(d) 阶的 clone/color 操作带来 exp(O(d)) 开销，而后续到 h 阶的 padding 只带来 poly(h) 开销。因 h≤N/2，总对数损失为 O(x)，常数亦与 h 无关。

对一个固定的 h≥H₀，让 N 增大并不会破坏证明：最终 x/√log x≥h，所用 expander 的大小固定为 Θ(h)，标签维数继续随 N 增长。故该切片有下界

$$
\underline L(R_{N,h})\ge N^{c\sqrt h-C}
$$
对所有充分大的 N 成立。偶数取整及最小 expander 大小已由 H₀ 容纳。两文件对 log x 所用底数的区别仅改变固定常数，不改变这一接口。

## 2. 任意参数因子 f(h) 被正确排除

假设存在有限值函数 f 和固定指数 B，使

$$
\underline L(R_{N,h})\le f(h)N^B
$$
对所有 N,h 成立。先选择一个固定整数 h*≥H₀，使 c√h*−C>B+1。再只让 N 增大，最终同时有 h*≤N/2 和 x/√log x≥h*。于是

$$
N^{B+1}<\underline L(R_{N,h_*})\le f(h_*)N^B,
$$
这要求任意大的 N 都小于固定有限数 f(h*)，矛盾。

这里没有给 f 预设可计算性、增长率、单调性或指数型上界。h* 可以极大但固定，N 的选取可以取决于 f(h*)；这与非一致复杂度模型完全相容。证明没有把沿 h=polylog N 的下界误用为排除任意 f(h) 的证据。

标准 VFPT 上界是精确电路上界。精确电路特别是 formal border 电路，因此上述更强的 border 排除蕴含标准 VFPT 排除。将一个 p-bounded 函数 p(N) 写成常数乘 N^B 并将该常数吸入 f(h) 也是合法的。

## 3. VW[1] membership 构造通过逐项检查

令 E=[N]×[N]，冲突对集合包含同一行或同一列的不同格子对。它有 N²(N−1) 个元素。定义

$$
g_N(Y,b)=
\prod_{e\in E}(1-b_e+b_eY_e)
\prod_{\{e,f\}\in\mathcal C}(1-b_eb_f).
$$
所有 N³ 个因子直接接到同一个无界扇入乘法输出门。每个因子内部只需常数多个二输入加乘门，减法可由常数 −1 实现。因此按边数计电路大小仍是 O(N³)，深度为固定常数，每条输入输出路径至多经过一个无界扇入门，weft 至多一。变量总数为 2N²，次数至多 2N³；所以 (g_N) 符合所需普通 p-family 条件。

对 Boolean b，选择因子给出所选边权之积，冲突因子恰好排除非匹配。一个 h 匹配只对应一个 Boolean 选择向量，没有 h! 的排列重复。故

$$
R_{N,h}(Y)=\sum_{|b|=h}g_N(Y,b).
$$
h=0、N<h≤N²、h>N² 三种边界情况也与族的定义一致。该式就是定义中的 weighted Boolean sum，fpt-substitution 可取恒等代换。无需调用 matching 完备性或任何计数复杂度假设。

## 4. 标准定义及包含关系已与原文核对

核对来源为 Bläser–Engels, *Parameterized Valiant's Classes*, IPEC 2019 原始 14 页 PDF：

- Definition 4.1，p3:4：参数化 p-family 的变量数和次数要求与这里一致。
- Definition 4.7 及脚注 5，p3:7：VFPT 允许任意参数函数，明确不要求可计算。
- Definitions 4.14–4.15，p3:8：weft 的路径定义，以及常数深度、多项式大小的 weighted-sum 和 fpt-substitution 定义。
- Lemmas 6.1–6.2，p3:10：VFPT=VW[0]，以及 VW[0]⊆VW[1]。

原文通常电路采用二输入加乘门并按边数计大小；与本包的二输入门数模型只差常数因子，减法的转换也只有常数开销。membership 专门使用定义允许的无界扇入模型，并未把无界扇入乘法门误用于 VFPT 上界模型。

一手来源：[论文元数据](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.IPEC.2019.3)；[原始 PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol148-ipec2019/LIPIcs.IPEC.2019.3/LIPIcs.IPEC.2019.3.pdf)。

## 5. 交付判断

结论可以按当前条件性表述交付。它使用的是统一 fixed-h 切片指数无界这一事实，并严格排除了标准非一致 VFPT 允许的任意有限参数因子。membership 则完全显式且无条件。审计发现的两处公式排版损坏已由主报告流程修正，不影响上述数学判断；本文件没有修改其他交付文件。

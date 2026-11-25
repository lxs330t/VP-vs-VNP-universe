# 快速符号与量词

| 符号 | 含义 |
|---|---|
| VP / VNP | 多项式规模算术电路族 / VP 族的布尔指数求和 |
| per_n / det_n | n×n permanent / determinant |
| N,d | 多项式变量数、物理次数；per 为 n²,n |
| MC=m | 加法、标量乘、fanout 免费时的非标量乘法门数 |
| HMC | 所有中间门齐次的对应成本 |
| E | essential-variable dimension |
| r_st | 对所有合法齐次共享状态实现取最小的总状态维数 |
| mu | 内部状态维数，r_st−E−1 |
| k | 系数测试次数/copy 数，不等于 d |
| Psi | R02 centered 全拓扑参数化；历史也有 weighted-per map 同名，须带下标 |
| Gamma_(N,M,d) | 归一化 cubic action 的 degree-d critical-jet map |
| nu_crit | 完整 critical value 等于 p 时的最小辅助维数，不是有限 jet 的最小值 |
| D_sl,delta | 梯度切片维数和次数 |
| b(D_sl,delta) | R05 纤维容量反演数值；旧稿 nu(D,delta) |
| G / K_E | 对称群 / 嵌入 Gram 算子，避免都写 G |

下界目标的充分量词：对每个常数 c 和每个 n0，存在 n≥n0 使 MC(per_n)>n^c。只固定一个 c 不足以分离。

每个证书都须说明 exact 还是 border、是否只控制 projected homogeneous component、是否要求 final support、是否对所有拓扑及允许的复用/相消有效。

完整公式和成本转换见主稿第 1、2、5、7、11、12 节；本表不能替代定义。

# 下一轮：一个共同命题，多个依赖审查

这是未来研究方案，不表示本次交接打包已经启动新的证明突破或后台多 agent。

## 1. Focus

优先处理一个可否证的问题：**从 normalized cubic critical recursion 或 centered 真正共享实现中，能否提取一个保留联合乘法与辅助预算的实际拉回约束，并找到 permanent 的首次违反？**

不要先让每个分支自由选择一种 per/det 区别。开始时必须固定同一个参数映射、同一小参数范围和一个具体候选关系。候选可以失败；但失败后须有精确反例。当前包没有已经成立的增长型候选，下一轮不得将“应当存在”作为假设隐去。

可选起点是 Gamma 的低阶完整消去，与 centered Psi 的同预算对照。先确定 primitive relation 是否已经由纯幂、低 copy 饱和或辅助稳定化杀死；之后才扩展规模。低阶计算只是校准，最终仍需增长型证明。

## 2. 五个角色及统一交付

| 角色 | 负责同一命题的哪一环 | 必须交付 |
|---|---|---|
| 模型和成本 | all-circuit 覆盖、精确输出、辅助 gauge、budget 变化 | 完整定义及转换证明；exact/border 标记 |
| 实际代数/算符 | source equations、真实拉回、radical/消去、正算符 | 可复核的矩阵或符号公式，不用 generic 等变映射替换 |
| 表示与函数 | 同一 pullback 的真实重数方向、Gram、参数增长 | 明确模块、kernel 和关系的等变性证明 |
| 目标与易算控制 | permanent evaluation；det、q^a、h_n、block controls | 精确非零公式或最小反例及参数范围 |
| 独立审查 | 全部量词、闭包、相消、成本、外部定理和放大步骤 | 逐条核查或反证；与其他角色独立判断 |

主线程维护统一符号、依赖图、最终证明和状态账本。角色可并行，但不得各自改变问题以产生表面一致的成功。多个 agent 一致不代替证明。

## 3. 每张命题卡

1. 域、变量、次数、exact/projected、cost、支持、全部拓扑量词。
2. 精确结论及所有常数/渐近范围。
3. 证明依赖：内部哪条定理；外部论文的版本和位置。
4. 逐式推导；计算以有理数或明确素数进行。
5. 易算控制与反例搜索结果。
6. 对最终目标的贡献：只是模型整理、有限下界，还是能扩展的 budget bound。
7. 若想放大，单列 amplification theorem 的完整语句和成本；未证就标未证。

## 4. 决策门

| 阶段 | 继续的最低条件 | 失败时产物 |
|---|---|---|
| 候选定义 | 在全小模型上有精确意义，成本与辅助变换可追踪 | 定义修正或适用子类说明 |
| easy-side | 对所有合法参数成立，有公式证明 | 最小 counterexample / 条件不充分定理 |
| target-side | 同一个关系在 permanent 非零 | 当前范围无分离的精确结论 |
| 增长 | 参数能排除增长预算，证明无饱和和免费模型转换 | 局部成功但不能放大的边界 |
| 总结 | 明确距 ∀c 排除仍缺哪条箭头 | 完整可复用失败机制或条件性定理 |

## 5. 不必重做的部分

无需重证明 VP/VNP 定义、Gaussian kernel dictionary、centered normal form、minimum-state 等价、reverse AD、cubic lift 或 Newton converse，除非本轮改变假设或发现具体漏洞。引用时仍须阅读原证明，不只引用摘要。R05 的来源依赖也应沿用当前隔离方式。

文献检索围绕尚缺的具体箭头扩展：recognizable weighted tree functions、algebraic realization/minimal systems、implicit complexity、syzygies/derived compatibility、differential elimination、GCT actual multiplicities 与 elusive/sumset maps。借用结果前核对其控制的是任意电路、某种线性表示还是固定深度模型。

## 6. 本轮结束应保存

一份主证明/反例文本，一份全部命题状态账本，一份代码与精确输出，一份 source audit，一份“对总目标新增了哪条箭头/仍缺什么”的短稿。若未闭合最终结论，直接说明，不用增加无关例子掩盖剩余核心难点。

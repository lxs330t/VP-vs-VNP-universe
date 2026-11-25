# 阅读路线与可独立继续研究的条件

## 先读什么

快速恢复研究状态：先读根目录 README，再读 `01_MASTER/MASTER_RESEARCH_NOTE.zh.md` 的第 1–5、7–8、11–15 节和 `CURRENT_CORRECTIONS.md`。随后读 `06_OPEN`。这一步恢复定义、全部模型转换和真正未决的箭头。

完整数学审阅：按 R01→R07 顺序阅读 `03_PROOFS` 的报告及 agents/分支文本。`01_MASTER/ALL_PROOFS_COMPILED.md` 将 77 份去重文本集中在一处，保留公式和证明；其中 LaTeX 以原始代码围栏保存，以避免转换时漏公式。需要渲染阅读时打开各轮 PDF；需要定位语句时使用 `THEOREM_STATEMENT_INDEX.json`。该索引只自动提取 LaTeX theorem 等环境，不声称枚举正文中的每个结论。

不要只读 151 条账本。它们是原始账本的无损并集；正文内的补充推导、反例、证明中间引理、未编号等式仍须从完整报告读取。不同轮次可能重复同一结果，也可能更换成本或输出定义。主稿与纠正表统一这些区别，而不删除旧记录。

## 每轮到底推进了什么

| 阶段 | 主线 | 必须继续保留的边界 |
|---|---|---|
| OGf 起源 | O、G、f；Hahn/Wick/Hermite；生成元双重实现；测量 frame | 读出谱兼容不等于完整群交织；函数衰减不自动给算法 |
| R01 | Gaussian 系数拉回与实际重数核；共享 Hermite 拼接；最初振子证书 | Waring 与一般 DAG 不同；个别段落使用不同成本 |
| R02 | centered 同预算参数化；rank-two gate ideal；prefix powers；有限 cubic 证书 | projected component 不等于同成本 exact output；prefix 条件会多项式饱和 |
| R03 | exact/projected 分离；真实二重数方向；低成本 cubic/quartic 分类 | 小规模证书不外推；homogeneous-output border 与普通 border 不同 |
| R04 | minimum coherent-state/Hankel 等价；Gaussian power；power-family 共变式 | 必须对所有 lifts 取最小；易算幂次可有巨大 rank |
| R05 | shared forward/adjoint→梯度纤维；多尺度下界；文献几何输入 | 标量容量上限 O(N log d)；smooth-slice 分支有单列外部依赖 |
| R06 | support-zero radical；低次数饱和；matching cubic 完整分类 | 只看非零支持全阶失败；先闭包再交支持可能错 |
| R07 | cubic stationary lift；Newton converse；normalized Gamma；apolar 联合乘法 | 已得到模型等价，不等于目标下界；便宜 VP 反例排除若干新候选 |

## 原始方法论入口

原始 `07_CONTEXT/OGf` 包完整保留以下分支：GBS/等 squeezing/Hahn/down–up；Pauli/Walsh；channel tomography 和 randomized benchmarking；passive bosonic benchmarking；homodyne/heterodyne；非对角 Wick symbols；fermions/slice harmonics；fixed spin/threshold；SYK disorder；R57 的 Wick/conditional-variance；depolarizing→Gaussian；PPT/Werner/Krawtchouk；低阶生成元与 BQP；近期测量/学习/传播文章。

自然测量 O、演化群 G、后处理 f 的组织原则仍是来源，不能重写成只有 f 的分类。迁入 VP/VNP 后必须再引入带成本的运算类，因为群对称不记录线路复用和相消。

## 证明状态如何读

“proved”是历史研究稿对内部证明的标签，不是外部同行审稿认证。按以下四层核对：语句及假设→完整证明→有限计算回归→外部输入的原文及范围。任何缺层都须保留标记。当前主稿给核心推导，其余全式见未改写原稿。摘要与原文冲突时必须回溯并提交明确修正，不能默默选择较强版本。

## 离线与在线

定义、研究状态、内部证明、附带计算和原始物理方法均可离线阅读。部分外部论文只有可追溯链接或 theorem locator；需要重新独立证明该外部定理时应联网取得全文。冻结 smooth-slice 源文件已补齐，但其 Mathlib 依赖和 Lean 可执行环境未捆绑。

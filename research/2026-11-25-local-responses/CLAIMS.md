# 声明、证明责任与依赖台账

2026-11-25。状态“内部已推导”指本包给出纸笔证明并完成所述复核，不表示已经同行评审或 Lean 形式化。“外部依赖”不被当作本项目独立证明。

| ID | 声明 | 状态 | 依赖与证明位置 |
|---|---|---|---|
| E-G | 兼容有限维 Euclidean tensor prices、mean-width diagonals、ordinary-sum bound 和闭性 | 外部预印本输入 | G Theorem 1.1 / Lemma 2.1；官方 scope 声明有限维相关形式化，本轮未运行 |
| E-H | grid 的 fixed-pattern 电路下界；binary-tree family 的 quantitative degree-component border ABP 下界 | 外部预印本输入 | H Theorems 4.1、5.1 及小子树投影；不扩大官方 exact hierarchy 的形式化范围 |
| E-C | permanent 的 $\exp(c(\log n)^2/(\log\log n)^2)$ border 下界 | 外部预印本输入 | C Theorem 1.1；官方说明该强定量 border 界尚未形式化 |
| H-CLONE | clone 最低次数提取 Hom 的恒等式 | 历史已证明，本轮复核 | 11/04 Rook Log Theorem 4.2；本轮仅重新展开并应用 |
| H-R08 | $\operatorname{ABP}(P)\le C(N+M+1)^{14}\binom{2r+3}{r}^{12}$ | 历史定理，本轮核对关键证明 | R08 完整多项式值、原点 regular；不能套任意形式级数 |
| N-JET | 统一 h 的 $\log\underline L(R_{N,h})\ge cx\sqrt{\min\{h,x/\sqrt{\log x}\}}-Cx$ | 条件推论，内部已推导 | E-G + H-CLONE + circuit decomposition；LOCAL_JET_THEOREM |
| N-ORDER | 在 $1\le h(N)\le N/2$ 的 family 中，poly-size exact/border 电路当且仅当 h 最终有界 | 条件推论；定性内容可由更弱基准推出 | 趋于无穷时已有完备性与 padding 足够；任意无界时 H fixed-grid 加已有归约也足够；不将其另记为新特化独有成果 |
| N-PARAM-MEMBER | $(R_{N,h})\in\mathrm{VW}[1]_{\mathbb C}$ | 已知事实的自包含重证 | BE19 全文 §8.1、Cur21 Theorem 4(2) 已有 matching 完备性；原显式 weft-1 验证器保留 |
| N-PARAM-SEP | $\mathrm{VFPT}_{\mathbb C}\subsetneq\mathrm{VW}[1]_{\mathbb C}$ | 外部 H 与标准 Clique 的短推论 | H Theorem 4.1 加兼容图投影直接证明；原 N-JET 路线为另一种证明；不是主要依赖本项目的新类分离；不主张 Boolean 分离 |
| N-COMP | 任意次数多项式完成的同阶全方向响应继承 N-JET | 条件推论，内部已推导 | 系数截断成本 $O(h^2(s+1))$；无需完整 degree bound |
| N-RANK-UP | 无预给因子、有小描述的 generic-rank-r 矩阵族上界 | 内部已推导，不依赖 OA | 参数空间展开、截断 Schur 补、占据数 DP；RANK_RESOURCES |
| N-RANK-BUDGET | $\binom{h+r}{r}=N^{O(1)}$ 的三种固定 A 范围 | 组合预算分类 | 不是实际复杂度充要分类；RANK_RESOURCES §3 |
| N-COMPRESS | 保响应低秩预处理/解码的必要秩预算 | 条件推论 | N-JET + N-RANK-UP；完整矩阵族的 degree/rank 条件及 poly decoder 必须保留 |
| N-CENTER | 任意中心 $\underline L(J_{a,h}P)\le C(n+M+1)^4(h+1)^2$ | 内部已推导，不依赖 OA | 完整多项式 critical value、标准代数几何和 Puiseux、Laurent 常数；SINGULAR_CENTER_TRANSFER |
| N-AUX-JET | 任意局部完整多项式完成需要超多项式总辅助数 M | 条件推论 | N-CENTER + N-JET；不能把 M 改成 R08 的 r |
| N-TREE-R | 显式 VP 树族在 $M\le n^C$ 时 $r\ge\Omega(\log n\sqrt{\log\log n})$ | 条件推论 | E-H + H-R08；NONLINEAR_AUXILIARIES §3 |
| N-PER-AUX | $\nu_{crit}(\operatorname{PER}_n)\ge\exp\Omega((\log n)^2/(\log\log n)^2)$ | 直接外部下界翻译 | E-C + 历史 cubic-to-circuit 重构；不作独立 VP/VNP 证明主张 |
| N-KERNEL-EXISTS | 每个多项式辅助预算的 $\Gamma$ 共同核有检测 permanent 的某个多项式 | 条件存在性推论 | E-C + uniform circuit bound + Zariski nonmembership；没有给出显式低度/小电路见证 |
| O-OLD-GRAPH | 旧固定 edge-party family 的全部 $\beta$ / $p_{leg}\notin A_E\ker B_E$ 目标 | 本包未闭合 | 新 EPR/vertex-party 归约不保持旧 party grouping 和原参数窗 |
| O-ROBUST | 对可制备归一化物理输入的 inverse-polynomial 精度难度 | 未证明 | 需要误差稳定性、制备/测量与成本映射 |
| O-NOVELTY | 具体定量响应及资源接口的全球首创性 | 未认定；抽象 split 的贡献定位已下调 | 本轮查明直接外部路线、matching 先例及较弱统一基准；见 NOVELTY_AUDIT_20261125 |

## 已完成的验证范围

本轮对新参数定理、原来源接口、奇异中心传输和非线性方向推论进行了分别推导和交叉复核；七组精确小实例脚本全部通过。未重新认证 OA 的全部路由/机器语义/对角化证明，未执行它们完整的 Lean build；也未重新运行全部历史核验程序。外部与历史责任范围分别保留，避免用有限实验代替一般定理。


参数化分离的最后一次交叉复核见 [PARAMETERIZED_AUDIT](audit/PARAMETERIZED_AUDIT.md)，包括标准定义、统一常数、固定 h 极限顺序与 weft-1 构造。

## 新颖性复核

[2026-11-25 新颖性审计](docs/NOVELTY_AUDIT_20261125.md) 区分结论本身的重要性与本项目新增证明距离；其归属判断优先于旧稿对成果位置的描述。原参数证明的正确性复核与本轮新颖性复核回答不同问题。

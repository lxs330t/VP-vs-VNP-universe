# 十月 R01–R08：原方法做成了什么，缺少什么

审计日期：2026-11-25。主要依据 2026-10-20 的 `Standalone_Research_Handoff` 中 `CURRENT_CORRECTIONS.md`、`UNIFIED_CLAIMS.md`、各轮 claim ledger 和相关证明，以及独立的 R08 proof/reproduction 包。历史原文保持原状；本文件给出当前解释，不把后来的外部定理追认成当时已证明的结果。

## 1. 早期目标的共同结构

从一般算术电路出发，将“少量乘法门”编译为一种可分析的来源：联合 FRO/Gram、共享局部门参数、coherent states、梯度纤维、正则三次驻值模型。每条路线都需要两种不同的工作：

$$
\text{小电路}\longrightarrow\text{低预算来源}
\qquad\text{和}\qquad
\text{目标不属于任何这样的来源}.
$$

十月的主要成果集中在第一条、若干可验证的有限成本分离，以及对过弱证书的明确反例。一般 permanent 的超多项式排除尚未完成。

## 2. 逐阶段账本

| 阶段 | 已完成的可保留成果 | 当时没有闭合的箭头 | 现在应如何使用 |
|---|---|---|---|
| R01 | 全拓扑 triangular normal form；joint Bargmann/Hermite gluing；Gram/共同核的精确重述；低成本有限见证 | 非空 generic kernel 不推出目标 permanent 非消失；各 topology 的核必须真正共同 | 提供正确来源空间与证书语义，不单独产生渐近目标下界 |
| R02 | same-budget centered map；参数次数降到 $2d-1$；共享参数融合；每个局部门 rank-two 模型；prefix flags | 某些前缀必要条件在多项式预算就饱和；目标可通过全部 flags；要排除实际全参数像 | 用作精确编译器，并保留已证饱和阈值 |
| R03 | 局部 rank-two minors 的素理想及 quotient；输出消去与 radical 条件；小预算精确校准 | 局部 ideal 短不保证短的输出方程；Nullstellensatz 只给存在不控制次数；目标共同 multiplicity gap 仍缺失 | 支持未来 pullback/消去证书的严谨构造 |
| R04 | $\eta(p)=\rho(p)$ 的 coherent graded-state 刻画；$\rho\le2\operatorname{HMC}+1$、$\operatorname{HMC}\le\rho^2$；状态共享与 gauge 规则 | 与电路等价的新最小化问题不会自动变容易；某个对称 lift 的大 Hankel rank 不是对全部 lifts 的下界 | 作为成本传输定理，或寻找尊重最小实现的内在不变量 |
| R05 | 梯度纤维不等式 $\delta^D\le2^\mu\binom{\mu+D}{D}$；若干带精确来源前提的 polynomial lower bounds | 选定 scalar-degree 机制的数值天花板为 $O(N\log d)$；对 $N=n^2,d=n$ 无法输出超多项式门数 | 保留真实多项式进展及条件；转向联合结构，不能把天花板误当实际电路上界 |
| R06 | 投影/支持条件的正确 radical 证书；低阶饱和阈值；廉价 row-product 模仿目标统计的反例 | 只看某些系数、谱或低阶测试时，廉价 family 可匹配全部观测；仍无目标的高预算 radical 见证 | 用反例筛掉过弱不变量，明确哪些参数必须联合保留 |
| R07 | 任意 $m$ 乘法电路可编码为 $2m$ 辅助变量的正则三次驻值；Newton 有限重构；全局多项式 jet map $\Gamma$；apolar/平方零测试的反例 | 仍需 $\Gamma^*\mathcal F=0$ 且 $\mathcal F(\operatorname{PER})\ne0$，适用于全部足够大预算；只有模型等价尚不够 | 接外部 border lower bounds，得到原资源下界和见证存在性；显式见证仍待构造 |
| R08 | 二次辅助 sector 与 VBP 的对应；本质非线性方向 $r$ 的 ABP 上界 $\operatorname{poly}(N,M)2^{O(r)}$；finite Lagrange 根恢复 | 当时没有显式 VP family 的适用 ABP 下界；不收费的任意 readout 会破坏 naive Hankel/Lie-rank 解释 | 现在接新版 H 的 binary-tree witness，强迫 $r=\Omega(\log n\sqrt{\log\log n})$ |

本表 R04 的 $\eta(p)$ 与 10 月 31 日文件中记作 $\eta(n,k)$ 的匹配/矩阵量不是同一对象；R05 的 slice 量和 R07 的 $\nu_{\rm crit}$ 也不能只按字母合并。

## 3. 三类不同的“卡住”

### 3.1 真正的证书能力上限

R05 的 $O(N\log d)$ scalar mechanism ceiling、R02/R06 的低阶饱和，以及廉价二次幂拥有巨大 catalecticants 的例子，都是对指定方法能力的数学约束。它们说明继续优化同一标量或同一有限阶测试的常数，不会跨越目标门槛。

但必须保留适用范围：这些结论没有证明所有 FRO、所有联合表示论证书或所有几何方法不可能。它们更没有给出永久式的多项式电路上界。

### 3.2 表示正确，但最小化问题仍与原难题等价

$\rho$、$\nu_{\rm crit}$ 及完整 jet 的最小联合生成成本拥有清晰的计算含义。然而两边多项式模拟意味着：若没有新不变量，证明这些量超多项式仍承担原电路下界的难度。新的表述可以使后续证据可移植，不能凭表述本身作复杂度分离。

### 3.3 对一个实现成立，不等于对所有低成本实现成立

固定 topology、选定 forward/backward 配对、一个 lift、一个 gauge、一个来源 Gram 或一个支持分解，都可以是具体可算对象。下界要求它们的**全部合法实现**同时受限。共享参数不应拆成独立标签；允许 final cancellation 时，不应把每个 intermediate 强制成 matching-supported。

这不是细枝末节。历史已出现 easy quadratic powers、determinant-block products 和 symmetrized lifts 等反例，说明“目标看起来很大”的量也可能在小电路 family 上同样大，甚至更大。

## 4. 外部结论究竟给旧路线增加了什么

OA 新的共同价格系统解决的是一种联合下界接口：在同一输出 placement 下控制每个不同 cut 的供应成本，并用同一个普通和不等式处理抵消。它不是把一个历史 Gram 的秩算得更大，也不是自动给出 R07 的显式 annihilator。

对已经证明与一般电路多项式相关的旧资源，外部电路下界可直接转为资源下界。对 $\Gamma$，外部 border lower bound 可推出共同核见证的存在；要找到一个小、明确、具有结构的见证，仍是独立研究任务。

R08 的情形尤其清楚：外部 $\mathrm{VP}\setminus\mathrm{VBP}$ 见证与原 $\operatorname{ABP}\le\operatorname{poly}(N,M)2^{O(r)}$ 恰好匹配，产生了 [非线性辅助方向下界](NONLINEAR_AUXILIARIES.md)。这利用了旧方法的细粒度资源解释，超出了简单复述外部 VP 与 VNP 分离。

## 5. 需要保留的历史边界

- R05 的某些 permanent polynomial corollaries 依赖当时导入的 smooth-slice 几何命题；本轮不将它们升级为已重新认证的无条件结论，也不抹掉原稿的真实条件性进展。
- 全输出闭包、先投影再闭包和闭包后投影不能一般互换。$\overline{\operatorname{im}\Phi\cap S}$ 与 $\overline{\operatorname{im}\Phi}\cap S$ 也不能一般互换。
- 原点正则的完整驻值模型与一个可能无限级数的 finite-jet 模型要分开。完整多项式值、degree promise 和基点正则性在各传输定理中各司其职。
- 旧 handoff 已明确说明完整早期聊天逐字记录与逐行文献检索措辞未全部恢复。本轮使用可取得的写作记录、源码和核验日志；不会声称读到了未提供的全部对话。

## 6. 原始定位

统一入口见 [历史索引](../history/INDEX.md)。关键路径以原归档内路径给出：

| 资料 | 原归档中的位置 |
|---|---|
| 10 月 20 日当前修正 | `VP_VNP_Standalone_Research_Handoff_20261020/01_MASTER/CURRENT_CORRECTIONS.md` |
| R01–R07 命题总账 | 同包 `01_MASTER/UNIFIED_CLAIMS.md` |
| R01/R02/R03 | 同包 `03_PROOFS/R01/`、`03_PROOFS/R02/`、`03_PROOFS/R03/` |
| R04/R05/R06 | 同包 `03_PROOFS/R04/`、`03_PROOFS/R05/`、`03_PROOFS/R06/` |
| R07 证明与账本 | 同包 `03_PROOFS/R07/report/main.tex`、`03_PROOFS/R07/CLAIM_LEDGER.json` |
| R08 主证明 | `VP_VNP_R08_Proof_and_Reproduction` 包中 `VP_VNP_R08/source/VP_VNP_R08.tex` |

本轮逐项复核用于新推论的定理与关键证明，没有重跑所有历史脚本或重新证明每一条 ledger 项。具体新运行的核验见 [REPRODUCIBILITY](../REPRODUCIBILITY.md)。

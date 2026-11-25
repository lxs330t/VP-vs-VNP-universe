# 修正与版本变化

## 2026-11-25：参数化分离与响应阈值的新颖性修正

上一轮将 VFPT/VW[1] 分离列为值得独立成文的主要组合结果。进一步查新发现，新版 OpenAI H Theorem 4.1 通过标准 weighted Clique 的兼容图投影即可直接推出同一结论，不需要本项目的 rook、clone 或 Taylor 响应机制。因此原条件证明保留，贡献定位下调为外部定量定理与标准框架的短推论。

Rook/matching 的 VW[1] 成员关系乃至完备性已有 BE19 全文 Lemmas 8.6–8.7、Cur21 Theorem 4(2) 的明确先例；固定参数指数判据也在 Ike26 Claim 7.5 中出现。趋于无穷的响应阶数的定性困难性可由既有完备性与 padding 得到；更一般的无界阶数可用 H 的固定网格下界与已有归约处理。

本轮精细特化的可比较增量是实际下界指数、参数窗口和资源传输。H 网格与旧 clone 归约已经给出较弱统一基准，不能把同一定性阈值重复列作新特化独有的成果。详见 [新颖性审计](docs/NOVELTY_AUDIT_20261125.md)。目前没有主张这些剩余具体结论的全球首创性。

## 2026-11-25：clone 归约的项目内归属

11 月 24 日 `RESEARCH_NOTE.md` 将 clone/falling-factorial coherence reduction 作为当轮新增内容呈现。重新检索原始研究后，确认 11 月 4 日 Rook Log 已有完整证明：`sections/04_tensor.tex` 中 `thm:hom-to-rook`、`eq:clone-coherence` 和 `eq:full-hom-reduction`。

同日 Rook Log 也已有两侧碰撞的 weighted Möbius 表达和 treewidth upper bound，不能把昨天的重新展开记为它们在项目内的首次提出。

正确的当轮贡献是独立重构、模型与 border 核查、参数核算，以及引入 OA 外部困难性后获得的 local-jet 推论。本包保留昨天的原文快照，使用本文件校正其历史定位，不改写旧文件使它看似从未有过归属错误。

## 2026-11-25：外部版本已变化

昨天采用 OpenAI 11/23 S5 的 no-shortening/stretch 二分，最后 A 只有存在性保证。最新固定提交 `3344da59991ed94f9ba711217b29c1d760badfa6` 新增 G/H/C 三篇相关论文，其中 G 的 Euclidean prices 提供直接外部接口。

因此今天不再用未知 stretch 指数来选择响应阶数。mean-width selector 的精细核算给出统一 h 参数界；固定 A 推论、$h=\lceil\log\log N\rceil$ 和任意发散阶数情形均据此重写。

昨天关于“OpenAI 只形式化 exact separation”的描述属于旧 S5 版本；新版 scope 已扩大，仍未覆盖所有更强的 quantitative border 结论。本包按具体 theorem 和版本分别陈述。

## 2026-11-25：图张量分组与旧 no-go

不能把历史 edge-party / vertex-label GHZ 图目标直接改称新版 vertex-party / edge-label EPR 目标。新价格在 half-edge terminals 上工作，旧粗粒度 party 的任意 GL 不全是免费操作。旧 universal-spectrum ratio 上限仍有效；新推论不自动闭合旧 $\beta$、label repair 或固定 $d=\Theta(\log n),q=n$ 的目标。

## 2026-11-25：输入预算、奇异中心与辅助资源术语

- 无因子低秩算法的 T 计入实际使用输入参数的仿射替换成本；秩与 degree 条件必须在完整 Laurent 近似族上成立，不能只检查极限。
- 原点正则不能直接推出任意响应中心正则。本轮新增单独的 Laurent/Puiseux 传输证明，避免这一跳步，且保持完整多项式值假设。
- M 是全部辅助变量数；r 是纯辅助三次项的本质变量数。树族推论约束 r，任意局部完成推论约束 M，不能混用。


# Local Responses and Nonlinear Resources in Algebraic Complexity

**Working research dossier · 2026-11-25 · 中文主文，英文摘要**

本仓库比较 OpenAI / Anthropic 最新代数复杂性预印本与本项目自十月以来的研究，保留历史证明、明确未闭合箭头，并给出局部响应、保响应压缩和三次驻值表示的组合推论。

[新颖性审计 PDF](VPVNP_Novelty_Audit_20261125.pdf) · [修订比较报告 PDF](VPVNP_Comparison_Report_20261125.pdf) · 完整推导及历史证据见下列源码。

## 2026-11-25 novelty correction

**The abstract separation $\mathrm{VFPT}_{\mathbb C}\subsetneq\mathrm{VW}[1]_{\mathbb C}$ is a short corollary of OpenAI H, Theorem 4.1, and standard weighted Clique membership. Our rook/clone route is an alternative proof, not a necessary new ingredient.** Rook/matching completeness and the fixed-parameter exponent criterion have published precedents. The qualitative divergence threshold also follows from existing reductions once the external lower bound is accepted. The more distinctive material to evaluate is the explicit quantitative response bound and its transfer to constrained representations. See the [full novelty audit](docs/NOVELTY_AUDIT_20261125.md), including a complete direct proof, prior-art table and weaker quantitative baseline. Global priority for the remaining quantitative and resource statements is not established.

## Start here

1. [本轮新颖性审计](docs/NOVELTY_AUDIT_20261125.md) 与 [修订比较报告](docs/COMPARISON_ZH.md)
2. [逐条声明及依赖](CLAIMS.md)
3. [十月 R01–R08 账本](docs/RESEARCH_HISTORY_EARLY.md) 与 [10 月末至 11 月 10 日账本](docs/RESEARCH_HISTORY_LATE.md)
4. [外部证明的机制与版本](docs/OA_MECHANISMS.md)
5. [历史归属修正](ERRATA.md)

## Main mathematical content

Let $R_{N,h}(Y)$ be the weighted sum of all size-h matchings in an $N\times N$ matrix of independent variables. It is the h-th homogeneous response of the permanent at the all-ones matrix, up to the factor $(N-h)!$.

**Conditional external input.** The lower bounds below use the Euclidean tensor-price theorem in OpenAI's November 24, 2026 preprint, pinned in [SOURCES](SOURCES.md). This repository does not independently certify that theorem or claim its proof as a project contribution.

For fixed constants $c,C,H_0,N_0>0$, all $N\ge N_0$ and $H_0\le h\le N/2$, with $x=\log_2N$, the project reduction gives

$$
\log_2\underline L(R_{N,h})
\ge cx\sqrt{\min\{h,x/\sqrt{\log x}\}}-Cx.
$$

Consequently any diverging response order $h(N)\le N/2$ has superpolynomial general formal-border circuit complexity. In particular, $h=\lceil\log\log N\rceil$ already gives $N^{\Omega(\sqrt{\log\log N})}$. Bounded h admits a direct polynomial-size enumeration algorithm. The uniform fixed-h slices exclude every $f(h)N^B$ circuit bound. Together with a self-contained proof of the already-known weft-1 membership, this gives an alternative conditional proof of $\mathrm{VFPT}_{\mathbb C}\subsetneq\mathrm{VW}[1]_{\mathbb C}$ under the stated external input. The proof uses a bounded-degree expander specialization of the external price theorem, the project's **November 4 clone interpolation identity**, and padding; it does not claim that the clone identity was first found in the current round.

| Note | Content | External dependence |
|---|---|---|
| [Local jet theorem](docs/LOCAL_JET_THEOREM.md) | Uniform h bound; arbitrary polynomial completions | G: Euclidean prices |
| [Parameterized separation](docs/PARAMETERIZED_SEPARATION.md) | Alternative rook proof of a separation already implied by H plus standard Clique; known membership rederived | Uniform local-jet bound or direct H route; Bläser–Engels framework |
| [Rank resources](docs/RANK_RESOURCES.md) | Factor-free low-rank matrix-family algorithm; precise occupancy budget; compression obstruction | Algorithm independent of G; obstruction uses jet lower bound |
| [Singular-centre transfer](docs/SINGULAR_CENTER_TRANSFER.md) | Small regular cubic realizations give small border jets at any centre, without a global output-degree bound | Standard algebraic geometry; resource lower bounds additionally use G |
| [Nonlinear auxiliaries](docs/NONLINEAR_AUXILIARIES.md) | Explicit VP family requires $r=\Omega(\log n\sqrt{\log\log n})$ nonlinear auxiliary directions under polynomial total-auxiliary budget | Historical R08 reconstruction plus H: binary-tree ABP lower bound |

The target matrices, tensor party groupings, arithmetic model, completeness of the critical value and rank/degree promises are part of each statement. Exact or formal-border lower bounds do not by themselves provide finite-precision quantum advantage.

## What this repository establishes and records

- New derivations are written with explicit external hypotheses and proof steps.
- Historical achievements, failed candidates and open universal statements have separate entries.
- Seven selected exact verification scripts pass; they check finite identities, not asymptotic lower bounds or the external Lean developments.
- The abstract parameterized separation is attributed to an immediate consequence of the external H lower bound and standard literature. Global novelty of the remaining quantitative and resource statements has not been certified. Low-rank permanent algorithms and the algebraic-geometric ingredients have established precedents.
- This is an AI-assisted research working draft. Authorship and licensing of a future release remain with the project owner; see [scope and attribution](AUTHORSHIP_AND_SCOPE.md).

## Reproduce

Python 3.12.14 and SymPy 1.14.0 were used for the recorded run.

```bash
python -m pip install -r requirements.txt
python verification/run_all.py
```

See [REPRODUCIBILITY](REPRODUCIBILITY.md) for precise scope and [verification/RESULTS.json](verification/RESULTS.json) for the actual run. No external Lean build was executed in this audit.

## Research archive and next work

[history/INDEX.md](history/INDEX.md) indexes 25 recovered historical archives and the November 24 records. Project reports and sources are retained; bundled external literature and unrelated background collections are omitted with an explicit inventory. Historical texts are snapshots and may contain superseded claims: current interpretation is governed by [CLAIMS](CLAIMS.md) and [ERRATA](ERRATA.md).

The most concrete next tasks are to tighten the response/rank tradeoff, determine the minimal nonlinear dimension of the tree family, construct explicit shared-kernel witnesses for the historical critical-value map, and establish a stable finite-precision bridge before proposing a physical-computation consequence. See the comparison report and [PUBLISHING](PUBLISHING.md).


## Project destination

The owner has designated **VP vs VNP universe** for subsequent results in this research line. The exact remote URL remains to be resolved; no upload is claimed without a verified remote commit. See [PUBLISHING](PUBLISHING.md).

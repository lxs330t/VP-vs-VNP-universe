# Round 8 claim ledger

Date: 2026-11-25. General P versus NP and unrestricted VP versus VNP are unresolved in this project.

| ID | Precise claim | Status and limits |
|---|---|---|
| R8.1 | For affine carriers with one deleted point each, direction-intersection dimension at least two fills the sum; dimension one leaves the unique hole `p+q+ell`. | Proved by counting carrier decompositions; implemented with source recovery. Nonzero overlap alone does not imply fullness. |
| R8.2 | For a connected overlap graph of `t` rank-two planes with total rank `R`, the sum of their nonzero supports is one-hole when `R=t+1` and full when `R<=t`. | Proved, constructive and polynomial from the supplied wiring. Does not infer independence of disconnected overlap components. Unknown input scrambling is not automatically recovered. |
| R8.3 | Three pairwise-transverse two-plane directions spanning dimension four give a full affine sum carrier after deleting one point per affine carrier. | Proved and implemented. A specific extension beyond binary nonzero-overlap merging; not a general closure theorem. |
| R8.4 | For one three-label quadratic block on each edge, a connected tree misses exactly `h_v=deg(v)-1 mod 2`; a connected cyclic graph is surjective. | Exact support and polynomial original-source witnesses. Isolated vertices are included. |
| R8.5 | The graph source count equals the stated signed-activity independence polynomial and weighted orientation sum; at target `h`, it is `2^(2E-V)` times the sink-free orientation count. | Algebraic identities proved and checked on every target of all simple graphs through four vertices. Exact source-counting #P-hardness uses the established general SFO theorem, a proved subdivision/interpolation bridge to simple graphs, and exact polynomial scaling/Turing reductions. No parsimonious reduction or unconditional counting/decision separation claimed. |
| R8.6 | The graph source for `K_n`, `n>=3`, has optimal edge-order boundary width `n-1` while the symbolic decision solver is polynomial. | Proved; minimum orders enumerated only for `n=3,4`. `n=2` has width zero. Width is a sufficient parameter, not intrinsic decision hardness. |
| R8.7 | For fixed nonempty `S` with arbitrary affine wiring/targets, the problem is polynomial if `S` is affine and NP-complete otherwise. | Explicit three-corner restriction and 3-coloring reduction. A specialization of established Schaefer/CSP theory, not a new global dichotomy. Homogeneous zero-target problems with `0 in S` are a different, trivial class. |
| R8.8 | NP-completeness persists for nonzero rank-two supports whose contribution planes are pairwise transverse; for each fixed `k`, it persists when every at-most-`k` original planes are in direct sum. | Proved by minimum-degree coloring wiring and a clone reduction. Does not assert output-bit statistical independence or rule out adaptive algorithms carrying larger composite representations. |
| R8.9 | Actual local translation periods can be discovered from explicit support tables, quotiented repeatedly, and lifted back to source labels in polynomial time. | Implemented and proved. Tables do not grow. Existence and witnesses are preserved; arbitrary nonuniform weights are not. Every inherited boundary width is nonincreasing. |
| R8.10 | With a supplied block order, exact weighted elimination uses at most `2^kappa` states per cut, where `kappa` is the dimension of the past/future span intersection. | Proved and implemented for explicit positive weighted local supports. Local support construction is charged; a tested actual-Gram extraction wrapper is provided. |
| R8.11 | Optimizing this ordering is FPT in its minimum width over a fixed finite field. | Composes R8.10 with Jeong--Kim--Oum Theorem 6.3, personally checked in the primary paper. Their algorithm is not reimplemented or reproved. The included small layout search is exponential. |
| R8.12 | A supplied sparse output-Walsh relation is exactly verifiable with polynomially many scalar Gauss correlations; singular-safe finite-dictionary optimization is polynomial in dictionary length. | Proved and implemented. Dictionary discovery/completeness is not free. Failure is UNKNOWN. |
| R8.13 | On a punctured output cube, an exact target-excluding output relation needs all `D=2^m` Walsh coefficients; a `K`-term normalized function obeys `E p^2 >= w_min(D/K-1)`. | Elementary Fourier/Parseval argument; expanded-list model only. The singleton predicate has a short factored formula. Source-aware proofs can be short. |
| R8.14 | On the coupled chain, exact relations need `D=2^(t+1)` characters; the generic `2^(-3t)` acceptance threshold requires `K>=D-1`. | Proved. If the stronger certified fiber threshold `2^(-2t)` is used, the derived necessary bound is only `K>D/2`, still exponential. Do not transfer the near-full bound to that improved threshold. |
| R8.15 | Uniform deterministic polynomial construction of the minimal attained-energy polynomial for every quadratic Boolean system is equivalent to `P=NP`. | Elementary support-only reformulation with both directions proved. Polynomial output length is insufficient; no exact-counting consequence from `P=NP` is assumed. The universal nonminimal annihilator is not enough. |

## Historical and external dependencies

The local quadratic map and scalar Gauss interface come from the completed Rounds 6--7. The singleton/punctured-cube representation mechanism already appears in Round 6. The singular-safe actual Gram principle is a Round 7 result; the new certificate note supplies explicit source laws, quantitative dictionary comparisons and the coupled-chain transfer.

The fixed-support classification has a classical CSP antecedent. Boundary states are a trellis/dynamic-programming mechanism with a known subspace-layout theorem. Sink-free orientations and their independence-polynomial connection are established research. The project-specific work is the explicit construction, exact constants, support closure, witness lifts, cost accounting and comparison inside this quadratic interface. Comprehensive global priority has not been established.

## Scope of verification

Four main packaged exact suites and an auxiliary SFO subdivision/interpolation check were executed; their output is in `VERIFICATION.json`. Independent agents read the key proofs and implementations, reran the other branches and checked additional targets. These are independent reasoning and computational audits, not proof-assistant certification. Finite checks do not establish asymptotic theorems by themselves.

## Corrected exploratory statement

The provisional idea that every nonzero intersection fills the sum of two punctured spaces was rejected before publication. A one-dimensional intersection leaves one missing point. The exact two-case rule and its counterexample are in the main proof note. No historical published mathematical file was rewritten.

## Remaining universal gap

The supported operations do not cover every affine wiring of the three-point local support. That remaining class is NP-complete, even with the stated original-block restrictions. A larger symbolic calculus needs an effective construction, a resource bound, a sound readout and witness recovery. Exponential cost for an expanded correlation dictionary or a boundary table supplies no lower bound for all polynomial-time Boolean algorithms.

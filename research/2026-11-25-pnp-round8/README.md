# Round 8: exact support renormalization and the collective coupling problem

Date: 2026-11-25. English research record; the user-facing report is in Chinese.

Start with [ROUND8_REPORT.md](ROUND8_REPORT.md), then [CLAIMS.md](CLAIMS.md) and [SOURCES_AND_PROVENANCE.md](SOURCES_AND_PROVENANCE.md). The main advance is a constructive Boolean support calculus for genuinely coupled quadratic blocks, together with a precise NP-complete residual coupling problem. General P versus NP remains open.

## Reading map

| File | Content |
|---|---|
| [PUNCTURED_SUPPORT_AND_ORIENTATIONS.md](PUNCTURED_SUPPORT_AND_ORIENTATIONS.md) | Exact affine/punctured support merges, connected-plane classification, three-plane extension, source witnesses, graph support, independence polynomial and sink-free orientations |
| [affine_dichotomy.md](affine_dichotomy.md) | Fixed-support affine/non-affine classification; coloring reduction; hardness with every fixed number of original planes in direct sum; constructive local-period quotient |
| [boundary_elimination.md](boundary_elimination.md) | Exact weighted boundary recurrence, charged ordering cost, local actual-Gram extraction, coupled path and triangle-strip families |
| [certificate_bounds.md](certificate_bounds.md) | Target-specific Gram certificates, explicit sparse-Walsh obstruction on easy quadratic systems and coupled chains, decision-complete minimal energy polynomial |
| [independent_audit.md](independent_audit.md) | Independent proof/code audit of the four branches, primary theorem check and executed reruns |
| [affine_cross_audit.md](affine_cross_audit.md) | Additional independent certificate optimization checks and mathematical cross-checks |
| [VERIFICATION.json](VERIFICATION.json) | Aggregate executed record from the packaged files |

## Reproduce

Use Python 3.10 or newer; this round uses the standard library only. Keep the unchanged Round 6 and Round 7 directories next to this one, because the certificate interface and local-moment extraction reuse their quadratic Gauss and exact rational-algebra implementations.

From the repository root:

```bash
python research/2026-11-25-pnp-round8/run_checks.py
```

This runs four main exact suites and one auxiliary SFO subdivision/interpolation check, and writes their individual JSON records and the aggregate `VERIFICATION.json` beside the scripts. The general theorems are supported by written proofs; finite enumeration checks signs, multiplicities, support logic and witness reconstruction.

| Program | Executable interface |
|---|---|
| `punctured_support_solver.py` | Exact affine/punctured merge rules, three-plane merge, recursive source lift, graph-family solver |
| `affine_dichotomy.py` | Local support classification, translation-period quotients and reverse lifts, coloring/source reductions and graph controls |
| `boundary_solver.py` | Positive weighted wiring solver, witness backtracking, cut-width calculation, small exhaustive layout search, actual-algebra support extraction |
| `boundary_examples.py` | Fixed quadratic source, graph wiring, pinned triangle strips and invertible output changes |
| `certificate_solver.py` | Sparse exact/approximate UNSAT certificate verifier, singular-safe dictionary optimization, explicit punctured source and chain maps |
| `verify_sfo_subdivision.py` | Independent local orientation tables, simple-graph subdivision counts and exact interpolation checks for the graph-class hardness bridge |

The generic symbolic merger is incomplete: an unsupported coupling produces `UnsupportedCoupling`, meaning UNKNOWN. A boundary state-budget failure raises `BoundaryBudgetExceeded`, also UNKNOWN. A failed sparse certificate is UNKNOWN. These outcomes must not be interpreted as NO. Certified support exclusion and a completed exact boundary recurrence can return NO.

The general FPT layout-construction theorem is an external dependency of a theoretical corollary. `optimal_order_small` is an exponential small-instance verifier, not an implementation of that theorem. The sink-free orientation counting-hardness and approximation theorems are cited external results; this round does not implement their algorithms or reprove their hardness reductions.

## Completed comparison examples

- An 80-vertex chain: 237 source bits and exactly `2^80 - 1` reachable outputs, with exact YES/NO and reconstructed YES witnesses from a polynomial support description.
- An 80-cycle: 240 source bits and full output support, with directly checked witnesses.
- The complete graph on 20 vertices: 570 source bits, full output support and optimal explicit boundary width 19, while symbolic support merging remains polynomial.
- A 64-vertex pinned triangle strip: 558 source bits, 250 equations, at least `3^125` reachable syndromes and at least 126 energies. Width is four; the implemented YES and NO runs retain at most three states and attempt 1,110 and 1,106 transitions respectively.

These are deliberately structured controls, not performance evidence on arbitrary SAT. Their role is to show which resource costs belong to a representation and which operations actually preserve decision with a constructive witness section.

## Continuity

Round 7 supplied the three-label quadratic block, exact scalar correlations, actual Gram algebra and energy closure. Round 6 already used a punctured cube as a representation control. This round extends those ideas to a coupled support calculus and audits the remaining collective relation problem. Established CSP, trellis, Fourier and orientation results retain their attribution. No global novelty claim, unrestricted lower bound or Lean formalization is made.

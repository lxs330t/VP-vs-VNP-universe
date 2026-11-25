# Round 7: correlation order and constructive decision compression

Date: 2026-11-25. Research materials are in English; the user-facing report is in Chinese.

This round applies the user's O–G–f/correlation-order handoff to the P-versus-NP decision line. It supplies two exact algorithms with charged coefficient costs, a concrete family separating their retained spaces, and a finite-operator certificate with deterministic witness recovery. It does not resolve P versus NP, claim global priority for established moment machinery, or supply Lean formalization.

## Read first

- [Integrated report and proofs](ROUND7_REPORT.md).
- [Claim ledger, access assumptions and limits](CLAIMS.md).
- [Energy moments, Krawtchouk coordinates, Christoffel filters and Prony closure](CORRELATION_FILTERS.md).
- [Boolean flatness, multiplication leakage and operator witness extraction](INTRINSIC_CORRELATIONS.md).
- [Independent analytic and code audit](INDEPENDENT_AUDIT.md).
- [Sources, exact attachment provenance and reading scope](SOURCES_AND_PROVENANCE.md).
- [Executed verification record](VERIFICATION.json).

## Completed results

For a supplied quadratic map Q:F2^N -> F2^m, every specified constraint-character coefficient is an exact polynomial-time scalar quadratic Gauss sum. The exponent stays quadratic even at large constraint-correlation order.

The adaptive actual-Gram algorithm constructs the algebra of all functions on im Q in time polynomial in N, m and r=|im Q|. It uses at most O(m r^2) correlation queries, yields exact target-fiber counts, and extracts input witnesses by pinning. It avoids enumerating complete correlation-order layers. The parameter r can be exponential.

The energy algorithm uses H=sum_i q_i as an integer sum, and s=|im H|. Its first singular actual Hankel matrix yields the monic polynomial g(t)=product_{e in im H}(t-e). SAT holds exactly when g(0)=0. Its cost is

\[
\operatorname{poly}(N,m,s)\sum_{j\le\min(2s,m)}\binom mj.
\]

This is XP in s. Although s<=m+1 always, the coefficient-construction cost is not bounded by the radial matrix dimension. The equivalent partition-function identity is g(z d/dz)Z(z)=0; minimality among polynomials in the Euler operator is essential.

On t copies of the quadratic block q1=1+xy, q2=1+xz+yz, q3=q1+q2, the full syndrome support has size 3^t, while H is constantly 2t. The energy method uses order-two correlations and closes in dimension one. The specified Round 6 ElimLin/radical/Fourier fallback retains nonlinear dimension 2t and enumerates 4^t phases. An unknown invertible affine change of input variables does not prevent the energy method from detecting the same law. These are comparisons of specified methods on structured contradictions, not unrestricted hardness claims.

The operator branch proves exact leakage identities and a local-to-global disturbance estimate. For a supplied rational involution family, a global clause-cost matrix K is computable in polynomial time. If K-I is not PSD, an exact rational negative direction supplies a state of expected violation count below one, followed by deterministic witness extraction. Failure returns UNKNOWN. Discovering useful operators from an arbitrary formula is not solved.

## Code and dependencies

All programs use Python's standard library and exact integer/Fraction arithmetic. The two quadratic solvers import the unchanged backend from `../2026-11-25-pnp-round6/quadratic_fourier_solver.py`; keep the sibling directory when copying these files. No network access, SDP package, floating-point eigensolver, or truth-table oracle is used by the solvers.

| Program | Purpose |
|---|---|
| `actual_gram_solver.py` | Adaptive actual-character basis, multiplication matrices, counts and input witnesses |
| `moment_energy_solver.py` | Exact correlations, energy moments, singular-safe Christoffel quantity, energy support and witnesses |
| `certified_operator_rounding.py` | Explicit rational model validation, global clause cost, state-threshold search and extraction |
| `test_actual_gram_solver.py` | Independent truth-table comparisons and algebra identities |
| `test_moment_energy_solver.py` | Moment, filter, support, witness and structural controls |
| `verify_operator_rounding.py` | Exact rational matrix models, disturbance bounds, extraction and leakage identities |
| `audit_correlation_algebra.py` | Separate generic-distribution algebra and exhaustive small affine-group audit |
| `run_checks.py` | Execute the four verification programs and write `VERIFICATION.json` |

From the repository root:

```bash
python research/2026-11-25-pnp-round7/run_checks.py
```

The tests enumerate only small instances to compare against independently evaluated ground truth. Their existence does not turn the solvers into truth-table algorithms. The 40-input-variable algebra example is handled by its two-dimensional output support and the exact Gauss backend.

## Executed finite checks

| Suite | Executed checks |
|---|---|
| Actual Gram | 47 algebras, 284 target-fiber counts, 24 witness self-reductions; involution, metric-adjoint and commutation identities; a 40-variable support-two instance; safe budget exhaustion |
| Energy moments | 100 systems, 1,060 power moments, 480 Krawtchouk identities, 580 Christoffel checks, 25 witness reductions, 54 binomial formulas, 18 parity coincidences, 23 Chebyshev checks and explicit structural families |
| Operator models | 80 models, 240 local-to-global inequalities, 39 supplied-state witness extractions, 56 state-threshold extractions and 204 leakage identities; the 39 and 56 counts overlap |
| Independent algebra audit | 40 arbitrary output distributions, 251 target masses, log-support interpolation bounds and complete affine-group averages over 2, 24 and 1,344 transformations |

All four packaged programs passed. Exact output is in their adjacent result JSON files and the aggregate record. General theorems rely on the proofs, not these finite examples. Independent branches reviewed the principal new derivations and code; this is analytical/code review, not a proof-assistant certificate.

## Continuation

The next target is an effectively constructed task-specific correlation module, or a coefficient-aggregation rule, for a coupled family beyond the solved examples. Charge its discovery, Gram entries, multiplication/readout behavior, exactness or decision margin, and witness lift. The main report specifies the unresolved universal step. Preserve the prior affine/product-orbit controls and the distinction between an actual uniform-input moment oracle and an unknown satisfying-state moment table.

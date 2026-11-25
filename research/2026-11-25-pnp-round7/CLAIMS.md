# Round 7 claim ledger

Date: 2026-11-25. Theorems below concern explicit inputs and the costs stated here. No unrestricted P-versus-NP conclusion, global novelty claim, or Lean verification is made.

## Established inputs and transferred mechanisms

| ID | Statement | Attribution / status |
|---|---|---|
| C0 | Circuits admit a polynomial-size quadratic F2 gate encoding with unique internal gate values. | Standard gate encoding; explicit AND/NOT/output equations in the report. |
| C1 | A specified product of quadratic output signs has an exact polynomial-time scalar Gauss sum. | Classical quadratic-form analysis; the unchanged verified Round 6 backend is reused. High constraint order does not raise F2 degree. |
| C2 | Actual moments form PSD Gram matrices; flat extension and commuting multiplication matrices recover finite supported measures. | Established positive moment, border-basis and Prony theory. The Boolean proof is included. |
| C3 | Krawtchouk level sums equal radial energy moments after triangular basis conversion. | Classical Walsh/orthogonal-polynomial identity, with normalization checked against NIST DLMF. |
| C4 | Low-order code/parity information can agree despite different satisfiability, including easy affine controls. | Already proved in project Round 5; reused and not counted as a new result. |

## Completed constructive derivations in this round

| ID | Exact statement | Cost / limits | Location |
|---|---|---|---|
| R7.1 | The pullback Gram is G[S,T]=beta[S symmetric-difference T]. Standard orthogonal Walsh orders, including order zero, intertwine iff the induced output law is uniform on the full cube. | Concerns this grading and actual metric; other bases and the ambient output-register isometry remain available. | Report §3; audit §2 |
| R7.2 | If the actual output support is nonempty and proper, the independent-output-flip generator does not descend through the pullback. | A boundary-point kernel witness proves failure. Relation-adapted generators are not excluded. | Report §3; audit §2 |
| R7.3 | Adaptive exact Gram residual tests construct the full output-function algebra, target masses and input witnesses. | Polynomial in N,m,r, where r=|im Q|; O(mr^2) correlation queries and polynomial rational bit length. r can be exponential. A budget exhaustion gives no decision. | Report §4; `actual_gram_solver.py` |
| R7.4 | The first singular energy Hankel matrix occurs at order s=|im H|; its monic null polynomial g detects SAT by g(0)=0 and reconstructs the energy law. | XP cost poly(N,m,s) times sum_{j<=min(2s,m)} binomial(m,j). Pinning never increases s. First singularity prevents a spurious zero root. | Report §5; `CORRELATION_FILTERS.md`; `moment_energy_solver.py` |
| R7.5 | The same g is the minimal monic polynomial in D=z d/dz annihilating Z(z)=sum_x z^{H(x)}. | Minimality is only among p(D). The universal order-(m+1) annihilator supplies no decision; initial moments still cost resources. | Report §5; supplementary energy note and audit |
| R7.6 | The t-block family has r=3^t and s=1. Order-two energy moments refute it, while the specified Round 6 affine-consequence/common-radical/Fourier procedure retains d*=2t. | Strict comparison of specified procedures. Unknown invertible affine input scrambling preserves the example and efficient moment access. No general SAT lower bound or invariance under arbitrary equation mixing. | Report §5; energy note and audit |
| R7.7 | The singular-safe endpoint Christoffel bound obeys alpha<=lambda_k; lambda_k<2^-N certifies UNSAT. Dense-YES/gapped-NO promises admit a charged Chebyshev filter. | Positive lambda before closure does not imply SAT. Exact precision, coefficient count, sampling and density are separate resources. | Report §6; energy note |
| R7.8 | I-X_i^2=L_i*L_i and [X_i,X_j]=L_j*L_i-L_i*L_j for compressed commuting Boolean multiplication. | Operator leakage is stronger information than one scalar discarded tail. Sign rounding is not a free rational operation. | Report §7; intrinsic note §3 |
| R7.9 | A supplied small rational involution family with a state of global expected clause cost below one yields a deterministic witness. The state threshold is decidable by K-I not PSD and an exact rational negative direction. | Polynomial in explicit matrix size and bit length. Failure means UNKNOWN. Constructing useful operators from the formula is unproved; scalar operators already encode ordinary witnesses. | Report §7; intrinsic note §4; `certified_operator_rounding.py` |
| R7.10 | Affine twirling gives exact mean, variance and Fourier-level energy formulas; rare-event normalization remains visible. | Averaging leaves the normalized SAT count in the constant coefficient. Sampling controls are not lower bounds on formula-aware algorithms. | Report §6; independent audit §8 |

These are project derivations and a constructive assembly of established mathematics. A comprehensive priority search for every formulation has not been completed.

## Important distinctions

1. **Three degrees.** F2 algebraic degree, original-input real Walsh degree and constraint-label correlation order are different. A dense quadratic F2 phase can have full real input degree.
2. **Two moment sources.** Actual output moments under uniform input are computed by Gauss sums. A satisfying-state moment sequence is an unknown object and may contain the answer. Low-degree pseudoexpectations need not be an actual measure.
3. **Two dimensions and access costs.** The full output algebra has dimension r, potentially exponential. The energy algebra has dimension s<=m+1 on every input, but constructing its entries can require exponentially many correlations. Abstract polynomial dimension is insufficient.
4. **Decision and counting.** Both exact algorithms happen to recover counts on their resource-bounded domains. Their guarantees therefore do not establish that arbitrary counting is as easy as decision.
5. **Precision.** A probability as small as 2^-N has O(N)-bit exact description. It can require exponentially many naive samples without requiring exponential arithmetic per accessible coefficient.
6. **Truth and verification.** Finite tests validate examples and implementation behavior. Independent human-readable derivations support universal statements; no formal proof assistant was run.
7. **Model comparisons.** The block example separates the specified algorithms. Easy affine and product-orbit examples rule out treating a large retained parameter as intrinsic decision hardness.

## Unclosed steps

- A uniform polynomial method for constructing useful correlation coordinates or aggregating all needed level sums on arbitrary encoded SAT.
- A universal small task-specific module with an efficiently computable certificate of Boolean readout correctness.
- A general way to find the small operator family and its useful state from the formula. State-threshold search after operators are supplied is completed, not this discovery step.
- Any bridge from a lower bound for the specific moment/Gram/operator models to all polynomial-time Boolean algorithms.
- A full novelty search or Lean formalization.

The R57 all-order gap mentioned in the supplied framework remains an unrelated open item in that source and is not used as a premise. General P versus NP and unrestricted VP versus VNP remain unresolved in this project.

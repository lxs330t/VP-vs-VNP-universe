# Round 9 claim ledger: active checkpoint

Date: 2026-11-26. No general P-versus-NP or VP-versus-VNP conclusion is established.
The requested six-hour window is ongoing; actual execution and publication
records are separate from theorem status.

| ID | Precise claim | Status, provenance, and limits |
|---|---|---|
| R9.1 | Maximum rank deficiency equals clause count minus maximum independent-transversal size; the canonical smallest maximum-deficient core is computable with polynomially many matroid-intersection calls. | Proved and implemented. Rado/Edmonds are classical; the basic affine core reduction is already in the retrieved Nov.23 preprint. No novelty claim for the parameter/core. |
| R9.2 | Core projection has a polynomial affine section satisfying every outside clause on every core-coordinate input. Every satisfying core fiber has at least 2^(d-t+k) explicit solutions. | Proved and verified. Existence and witnesses are preserved; exact counts/weights are not generally preserved. |
| R9.3 | A critical t-clause, rank t-1 core has full target support or exactly one missing coset. A candidate point and t+1 affine witness sections for every other target are deterministically constructible in polynomial time. | Direct Rado/linear-algebra proof; implemented and independently audited. The candidate itself remains UNKNOWN. Global novelty not established. |
| R9.4 | General deficiency-one affine-clause feasibility is polynomially equivalent to binary complementarity with one odd linear functional: x_i(Ax)_i=0, e·x=1. | Exact normal-form proof and production wrapper, including original-variable witness lifting. Normalization uses original augmented literals, not arbitrary sums treated as literal equations. |
| R9.5 | For symmetric A, the complementary solution span on a connected component equals the kernel of its diagonal functional. | Proved via singleton/path generators; implemented and exhaustively checked through dimension5. Symmetry has a checkable Lagrangian paired-matrix condition. No universality of symmetry claimed. |
| R9.6 | For strongly connected A and any nonzero h, the spans of K(A) and K(A+diag h) together fill the ambient space. An odd-functional witness in one member of the pair is deterministically constructible. | Proved from R9.3; paired oracle implemented and checked. Does not choose a prescribed member or compute isolated nonsymmetric intrinsic spans. |
| R9.7 | SCC propagation is polynomial whenever zero-field components are supported intrinsically; symmetric components are supported, and arbitrary components receiving a nonzero field can be activated using R9.6. | Proved, implemented, and checked with actual-solution span bases. Unsupported isolated nonsymmetric blocks return UNKNOWN. |
| R9.8 | Quotienting normal spaces by a supplied h-dimensional center and grouping equal projections gives exact DP in 2^(h+q)poly(L), q=h+s-R. | Proved with source recovery and exact counts for the complete input formula. Implementation discovers zero/input-plane lines/planes in polynomial time. A state cap returns UNKNOWN. No universal small-center theorem. |
| R9.9 | The common-tip family has q<=k+1; at k=1 it uses at most four syndrome states. Arbitrary affine shifts and invertible coordinate changes are handled. | Proved and implemented. Homogeneous binary-spike odd/even behavior is classical (Oxley1987); new project role is explicit affine normalization, discovery, and witness accounting. |
| R9.10 | Fixing a nonconstant core-clause literal and deleting only that clause preserves raw maximum deficiency exactly. Imposing h independent core-span equations and deleting q core clauses leaves deficiency at least k+h-q. | Proved and checked. Additional tautology deletion or other collective operations can change the conclusion; no lower bound for arbitrary algorithms. |
| R9.11 | Deficiency one can have unbounded cores, exponentially small SAT density, or no sparse affine coordinate even after invertible coordinate changes. | Explicit controls and a probabilistic theorem, with finite exact witnesses. Several controls are easy; these are representation/strategy limits, not inherent hardness. |
| R9.12 | The kernel parameter obeys k=rank(A)-t+max_I(|I|-rank A_I). The minimum-degree-three coloring controls have k>=|V|/2. | Exact rank-duality proof and checks. This explains the scope of parameterized algorithms without assuming P!=NP. |
| R9.13 | An odd complementary witness exists iff a principal pivot leads to a zero diagonal with odd transformed target coordinate. | Proved with witness transformations and checked. No polynomial bound on the general pivot search. |
| R9.14 | The residual target is equivalent to inclusion of nonzero-principal-minor supports under specified rank-one updates. | Proved. Ordinary principal-minor equality does not solve this automatically; a concrete PME pair has different target answers. Missing reduction remains explicit. |
| R9.15 | General affine-clause SAT has a claimed randomized 2^k poly(L), polynomial-space algorithm in a Nov.23,2026 primary preprint. | External theorem, key arguments independently audited. Its full evaluator and reported Lean proofs were not independently rebuilt here. Not a deterministic P algorithm or a result proved first by this project. |

## Rejected exploratory claims

- A candidate exceptional target need not be absent: full support is possible.
- Every deficiency-one NO core need not have a direction touching at most two
  clauses or a symmetric paired representation. Exact small counterexamples
  are retained.
- Small input-plane centers, low-occurrence directions, and symmetry together
  have not been proved universal. A source-backed seven-cycle control defeats
  several proposed sufficient tests.
- An equality algorithm for principal minors cannot be applied to support
  inclusion without a separate reduction.
- Bounded deficiency, a short symbolic state, or successful finite enumeration
  is not an unrestricted complexity bound.

## Verification meaning

`VERIFICATION.json` indexes actual exact-arithmetic runs. The papers contain
the asymptotic proofs. Independent agents audited overlapping mathematical
claims and selected implementations; this is not proof-assistant certification.
The user-facing report must distinguish this active checkpoint from later
scheduled research and must not claim elapsed time that has not occurred.

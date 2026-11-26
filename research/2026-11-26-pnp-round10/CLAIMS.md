# Round 10 claim ledger

Date: 2026-11-26. The single-functional problem is now implemented with a
general one-sided randomized polynomial search procedure. A general
deterministic polynomial procedure and P versus NP remain open here.
Global priority of the specialized derivations is not established.

| ID | Statement | Status and limits |
|---|---|---|
| R10.1 | For arbitrary binary A and e!=0, the weighted parity fingerprint is formally nonzero exactly when an odd complementary point exists. | Direct minimal-support proof, independently audited and checked. Randomized tractability is already implied by the retrieved rank-deficiency preprint. |
| R10.2 | A product of r+1 affine factors summed over F2^r has the division-free one-collision minor expansion, over any characteristic-two coefficient field. | Proved. The summation domain remains binary; coefficients need not be binary. |
| R10.3 | Every numerical fingerprint in R10.2 is evaluable in O(r^3) field operations using full-rank, corank-one and lower-rank cases. | Proved, independently implemented and checked. A singular F4 example has nonzero value; numerical rank loss is not itself a zero certificate. |
| R10.4 | A nonzero evaluation yields an original complementary witness after at most 2n endpoint evaluations and a binary Gaussian solve. Total bounded-error search uses O(n^3 s+n^4) field operations over q=O(n). | Implemented and checked. Unit-endpoint extraction has an antecedent in the retrieved preprint; the complete specialized implementation and singular-safe evaluation are this project checkpoint. Failed trials return NOT_FOUND, not deterministic UNSAT. |
| R10.5 | Independent uniform field sampling misses a YES instance with probability at most (n/q)^s<=2^-s. Every returned witness is correct. | Standard polynomial root bound applied with q>=2n. Seeded verification is not worst-case derandomization. Field construction is polynomial for the prescribed q=O(n). |
| R10.6 | Directed modules compose through an exact 8-entry table (incoming field, support parity, target parity), with counts and witnesses in 2^w poly(n) time. | Proved, implemented, independently audited. Polynomial splitter discovery is included; w is the width of the actual verified tree, not an unproved optimal width. Width caps yield UNKNOWN. Modular decomposition itself is classical. |
| R10.7 | Uniform twin expansion has an exact solution-span direct sum with internal even subspaces only in active cells. | Proved and checked with actual-solution generators. The quotient span must be supplied or computed with its cost charged; the standalone code uses a bounded exhaustive quotient. |
| R10.8 | Unequal seven-cycle blowups have solution span ker(1^T), YES targets exactly e outside {0,1}, and explicit full/target counts. | Proved for all positive cell sizes, implemented with discovered cells and original witnesses. The base seven-cycle obstruction has an established cyclic-cover antecedent. |
| R10.9 | For A_n=I+P+P^2, span K(A_n)=F2^n at n=5 and all n>=8; all nonzero targets have direct witnesses. At n7 the span is even parity, and n3,4,6 are explicitly handled. | Proved by tilings and local swaps; exact tests through n18 and a growing n1001 control. No classification of arbitrary circulant matrices is claimed. |
| R10.10 | The family in R10.9 is modular-prime for n>=4, yet exact target counts have a fixed 3-state transfer formula. | Proved and checked. This rejects module width as intrinsic hardness. Transfer-matrix counting is established methodology. |
| R10.11 | There are arbitrary-size strongly connected unit-diagonal A and A^T with identical principal minors and opposite uniform-target answers. | Explicit proof and exact tests. Original principal-minor data are insufficient; target-aware auxiliary reductions remain possible. The family is easy, so no general lower bound follows. |
| R10.12 | Arbitrary strong nonsymmetric principal-minor supports need not form a delta-matroid. | Explicit 3-by-3 symmetric-exchange counterexample. No rejection of properly justified delta-matroid reductions. |
| R10.13 | The target is equivalent to an odd-labeled rainbow circuit, or a distinguished rainbow circuit in a lifted binary matrix. | Proved and checked. Ordinary maximum-size intersection ranks are identical on every input. No valid deterministic parity reduction has been established. |
| R10.14 | The generalized joint-syndrome problem x in K(A), Cx=b is NP-complete even for a direct sum of symmetric swap blocks. | Explicit witness-preserving three-coloring reduction, equivalent to the earlier three-point wiring mechanism. The only external hardness input is graph 3-colorability. No NP-hardness of the single-functional problem is claimed. |
| R10.15 | All fixed-A single-functional answers determine only span K(A); common weights (1,t) can annihilate a nonzero fingerprint even in dimension two. | Exact counterexamples. Neither rules out new encodings, asymmetric hitting sets, or algorithms outside those summaries. |

## Audit interpretation

Written proofs establish the quantified statements. Exact finite checks catch
implementation and algebraic errors on their stated domains. Independent
researcher agreement is an audit, not formal certification. No Lean replay,
unrestricted P-versus-NP result, six-hour execution claim, or global novelty
claim is made. Historical Round 9 files are preserved.

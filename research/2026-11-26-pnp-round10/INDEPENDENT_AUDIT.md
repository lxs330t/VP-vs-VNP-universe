# Round 10 independent audit record

Date: 2026-11-26. This records actual checks in this research session. It is
not formal proof-assistant certification and does not establish global novelty.

## General algebra and production implementation

The general-algebra branch independently derived the one-collision minor
formula and its full-rank, corank-one and lower-rank evaluations. Its separate
finite-field implementation was compared with binary-cube direct summation
and the production evaluator on 330,054 inputs. These included 44,156
corank-one inputs. The suite also checked the explicit minor expansion,
original-coordinate fingerprints, deterministic endpoint extraction, and the
rainbow-circuit formulation. These are overlapping check categories, not a
sum of distinct input counts. See general_algebra_results.json.

The literature-audit branch independently checked the written minimal-support
completeness proof, all-rank formulas, endpoint extraction, the lifted
distinguished-circuit formulation and the minimal-support proof that extends
the circuit to a full independent transversal. It did not rerun the entire
general-algebra suite, and no second exhaustive execution is counted here.

The structural branch read the production implementation independently. It
checked input construction for arbitrary A,e, extension-field and bit-cost
claims, singular branch handling, witness verification, and the distinction
between seeded tests, independent uniform sampling and a deterministic NO
certificate. No blocking implementation issue was found.

## Deterministic structures and obstructions

The structural branch proved and implemented the eight-entry module table,
charged splitter discovery, matrix-reconstruction validation, active-cell
twin-span theorem, unequal seven-cycle blowups, and the prime cyclic family.
Its exact tests are recorded in structure_quotients_results.json. The
literature-audit branch separately checked these proofs, including the tiling
local moves, odd-weight construction, module primeness and transfer counts.
Those proof checks are not represented as another execution of the full suite.

The literature-audit branch constructed and checked the strongly connected
transpose family, nonsymmetric delta-matroid counterexamples and the elementary
ordinary-nonzero criterion. The root reviewer inspected the precise scope:
original principal-minor data are insufficient, while auxiliary target-aware
constructions remain possible. These examples establish no general lower bound.

## Joint-decision boundary and integrated report

The root reviewer proved the fixed-A span-summary limitation, the explicit
three-coloring reduction for a direct sum of swap blocks, and the common-weight
fingerprint counterexample. The literature-audit branch independently audited
the reduction and reran its exact verifier read-only: 75 graphs, 5,421 vertex
assignments and 1,767 full block assignments. It also independently checked
the common-weight identity at all 30 elements across F2,F4,F8,F16. These reruns
are explicitly distinguished from the root verification records.

The final integrated read-only audit covered ROUND10_REPORT.md, CLAIMS.md,
DECISION_BOUNDARY.md and NEXT_TARGETS.md. It found no mathematical scope error.
One attribution wording issue was corrected before publication: the existing
rank-deficiency preprint already treats singular weights by interpolation.
This round provides direct all-rank formulas and does not repair an alleged
source correctness bug. Randomized tractability and endpoint extraction are
explicitly credited to that antecedent.

The root reviewer reconciled the proofs, exact result records, primary sources
and next targets. A further elementary consequence is stated explicitly: a
polynomial deterministic SAT reduction to this single-functional RP language
would itself imply NP=RP; it is not supplied by the current normal form.

## Remaining limitations

General deterministic polynomial-time binary complementarity is unresolved in
this project. A negative randomized trial sequence returns NOT_FOUND. The
joint-syndrome problem is NP-complete, but this is not an NP-hardness result
for a single functional. Module width can grow, and an unbounded module-prime
family is nevertheless easy. Ordinary matroid rank comparisons do not implement
the distinguished rainbow-circuit condition. No general P-versus-NP result,
Lean kernel replay, or six-hour uninterrupted execution is asserted.

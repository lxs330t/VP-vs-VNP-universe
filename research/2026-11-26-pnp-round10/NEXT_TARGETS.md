# Continue from the completed Round 10 interface

Read ROUND10_REPORT.md, CLAIMS.md, general_algebra.md, DECISION_BOUNDARY.md and
the audits before starting. The general randomized solver, all-rank evaluator,
deterministic extraction and the structural families are completed work.

## Primary deterministic target

For the specific multihomogeneous polynomial

    Z(lambda,mu) = sum_{e*x=1} product_i
                  [lambda_i(1+x_i)+mu_i(1+(A*x)_i)],

construct a nonzero evaluation deterministically in polynomial time when it is
not identically zero, or give an exact formal-zero certificate with a polynomial
construction algorithm. Cubic numerical evaluation is already solved, including
singular extension-field weights. Witness recovery after a nonzero value is
already solved in quartic field-operation cost.

Do not replace all weight pairs by (1,t): the two-variable swap control makes
that specialization identically zero on a YES instance. No fixed-seed sampling
or absence of small counterexamples is a hitting-set proof.

## Exact combinatorial interface

The equivalent lifted matrix is

    M' = [[A, I], [e^T, 0]],   u=(0,1),

with one color per column pair. Seek a rainbow circuit containing u, or a full
independent transversal of size n whose span contains u. The ordinary unpointed
rainbow-circuit theorem omits the crucial target. Ordinary maximum intersection
sizes before/after contracting u both equal n for every input, so that rank test
cannot work. The directed-cycle control may require flipping all n pairs from
the identity transversal; a fixed exchange-radius bound is false.

Deterministic linear matroid parity is already available in the primary
literature. The missing step is a valid target-preserving reduction, not
derandomizing ordinary parity. Preserve the existential quantifier SOME
compatible span; a contraction rank loss can instead encode ALL maximum spans.

## Principal-minor and symmetry safeguards

The unbounded U_n/U_n^T control has identical principal minors but different
uniform-target answers, even with unit diagonal and one strong component.
Thus use additional target-aware data if pursuing auxiliary matrices. The
support-inclusion singularity mask from Round 9 remains necessary. Arbitrary
nonsymmetric principal supports also fail delta-matroid exchange.

## Structural growth that remains meaningful

The 8-entry module interface is closed and its discovery/witness costs are
implemented. Uniform twins have a precise active-cell span formula; arbitrary
nonuniform e is already handled. I+P+P^2 has a direct full-span classification
and a three-state count despite modular primeness. Do not call large module
width or a large nonsymmetric SCC intrinsic hardness.

Possible further lift: a provably closed interface for low-rank interactions
between modules that are not uniform, retaining all boundary/target parity
information with a charged parameter. Start with a specific growing family
outside the completed module and cyclic classes and test old counterexamples.

## Keep the stronger P-versus-NP task separate

Multiple simultaneous conditions Cx=b are NP-complete already for A=directsum
[[0,1],[1,0]], although every single nonzero target then has a unit witness.
All single-functional answers reveal only span K(A). A universal joint-syndrome
compression would need a new shared-witness construction; it cannot be inferred
from the solved individual queries. Read the explicit graph reduction.

Publish new English proofs/code/claim records with existing authorization,
preserve all earlier mathematical snapshots, inspect the fresh remote head,
never force-push, and verify the resulting commit and file tree. Report actual
work in Chinese. No unsupported elapsed-time, formalization or novelty claim.

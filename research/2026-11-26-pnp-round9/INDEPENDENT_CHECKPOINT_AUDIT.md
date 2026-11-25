# Independent checkpoint audit

Date: 2026-11-26. This records the completed cross-review before publication.
It is an audit record, not a proof-assistant certificate.

## Mathematical and implementation cross-checks

The core-algorithm researcher independently read the root implementation
candidate_hole.py, checked its construction against the all-but-one proof,
and reran the complete verify_candidate_hole.py suite. The run returned PASS.
The implementation selects original literal rows, constructs independent
exclusion equations, restores affine constant shifts, and returns UNKNOWN at
the candidate even when exhaustive checks show the support is full.

The root and literature researcher independently retrieved and read the actual
rank-deficiency preprint. The primary-source audit reports the argument checked,
the antecedent status of the parameter/core, and the unavailable formal proof
replay. The separate geometry, complementarity and core researchers produced
proofs, implementations and exact finite controls whose records are indexed
in VERIFICATION.json.

## Final integrated-document review

The core-algorithm researcher read ROUND9_REPORT.md, CLAIMS.md, NEXT_TARGETS.md
and README.md against the frozen core, candidate and principal-kernel files.
No concrete blocker or factual overclaim was found in that review. In particular,
the review checked canonical cores, affine sections, candidate UNKNOWN semantics,
branching limits, dense-coordinate controls, principal-pivot equivalence,
the unresolved support-inclusion/PME gap, finite-test scope, attribution,
and the unfinished six-hour window. The reviewer made no changes.

The root additionally checked Python syntax, JSON parsing and the 63 relative
links in the updated root reading maps against the actual remote base tree plus
new checkpoint paths. Historical files absent from this local partial working
copy were checked by remote tree membership, not assumed missing.

## Limits

Independent agreement does not replace the written proofs. Finite exhaustive
checks do not establish asymptotic coverage. No Lean kernel was run, no
polynomial algorithm for general nonsymmetric complementarity is established,
and no general P-versus-NP conclusion follows.

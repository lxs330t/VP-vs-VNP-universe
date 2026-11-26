# Round 10: general binary complementarity and the joint-decision boundary

The user asked for independent research on

    exists x in F2^n: x_i (A x)_i = 0 for every i, and e^T x = 1.

## Reading order

1. [ROUND10_REPORT.md](ROUND10_REPORT.md): integrated outcome, proofs and scope.
2. [CLAIMS.md](CLAIMS.md): exact statement status and attribution.
3. [general_algebra.md](general_algebra.md): singular-safe evaluator,
   minimal-support completeness, witness extraction and rainbow-circuit gap.
4. [structure_quotients.md](structure_quotients.md): exact modules, twins,
   unequal blowups, and the growing prime cyclic family.
5. [DECISION_BOUNDARY.md](DECISION_BOUNDARY.md): one functional versus
   joint linear constraints, with the explicit NP-complete bridge.
6. [audit_structural_obstructions.md](audit_structural_obstructions.md) and
   [literature_audit.md](literature_audit.md): verified obstructions and primary
   sources, including the already existing randomized parameterized theorem.
7. [NEXT_TARGETS.md](NEXT_TARGETS.md), [INDEPENDENT_AUDIT.md](INDEPENDENT_AUDIT.md)
   and [VERIFICATION.json](VERIFICATION.json): continuation and evidence.

## Production interface

Python 3.10 or later; standard library only. Run from this directory.

```python
from fingerprint_solver import solve

# Row masks [2,1] encode [[0,1],[1,0]]; target3 encodes (1,1).
answer = solve([2, 1], 3, trials=20)
```

`SAT` contains a checked original-coordinate witness. `NOT_FOUND` means that
the chosen number of randomized trials did not find a nonzero fingerprint.
Under independent uniform trials its false-negative probability is bounded;
it is not a deterministic UNSAT certificate. A zero target is the separate
immediate deterministic `UNSAT` case. Optional fixed seeds support reproducible
tests, with no fixed-seed worst-case guarantee.

`structure_quotients.py` provides deterministic exact counting and witness
algorithms for discovered or validated module trees, uniform twin expansions,
and the explicit cyclic family. The reported structural parameter is charged,
and a supplied resource cap returns `UNKNOWN` rather than `UNSAT`.

## Reproduction

```bash
python verify_general_algebra.py
python verify_fingerprint_solver.py
python verify_structure_quotients.py
python audit_structural_obstructions.py
python verify_decision_boundary.py
```

The five suites have actually run and passed. They use exact binary/extension
field arithmetic and exact integer counts. The independent evaluator has
330,054 comparisons with direct summation and the production implementation.
Test domains and limitations are indexed in VERIFICATION.json. The complete
Round 10 folder is sufficient for these commands; no prior-round Python import
or external package is required.

Research files and commits are in English; user reports are in Chinese.
This round is actual completed interactive research, separately recorded in
EXECUTION_LOG.md. It does not treat the earlier scheduled window as six
completed hours of uninterrupted computation. General deterministic binary
complementarity and P versus NP remain unresolved.

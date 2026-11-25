# Round 9: rank-deficiency cores and deterministic support sections

Date: 2026-11-26. This is an active checkpoint inside the user's requested
six-hour research window, not a claim that six uninterrupted hours have run.
Read `SESSION_PLAN.md` and `EXECUTION_LOG.md` for actual execution records.
General P versus NP remains unresolved.

## Read first

- `ROUND9_REPORT.md`: integrated mathematical findings and next research targets.
- `CLAIMS.md`: exact statements, status, attribution, and limitations.
- `deficiency_one.md`: a deterministic all-but-one support theorem, finite-field
  complementarity normal form, and a symmetric deterministic subclass.
- `core_preprocessing.md`: canonical cores, affine sections, exact restriction
  budgets, and a dense-coordinate counterexample theorem.
- `spike_geometry.md`: rank duality, classical spike controls, and discoverable
  small-center quotient algorithms with explicit witness recovery.
- `literature_audit.md`: primary literature and the directly relevant November
  2026 randomized rank-deficiency preprint, with validation limits.
- `principal_kernel.md`: the principal-kernel and principal-pivot
  reformulation, and the exact missing bridge to principal-minor algorithms.

## What is actually new in this project checkpoint

The parameter and basic affine-clause core reduction already appear in the
retrieved November 23 preprint. They are reconstructed and implemented here,
with explicit attribution. The main next lift achieved here is a deterministic
polynomial construction of at most t+1 affine witness sections covering every
target except one candidate for a critical deficiency-one core. Whether that
candidate is reachable is a separate problem; failure at the candidate means
UNKNOWN, not UNSAT. Recognized symmetric and quotient-center structures solve
additional unbounded-dimensional subclasses exactly. Global priority of these
project derivations has not been established.

## Implementations and verification

All arithmetic in the reference solvers is exact over F2, using integer masks.
No SAT oracle is hidden in preprocessing or witness recovery.

```bash
python verify_rank_core.py
python verify_candidate_hole.py
python deficiency_one_verification.py
python verify_audit_spike_geometry.py
python verify_dense_directions.py
python verify_complementarity_solver.py
python verify_paired_diagonal.py
python principal_kernel.py
python audit_cyclic_cover_control.py
```

Additional verification scripts are listed in `VERIFICATION.json` when their
results have been collected. The historical common-tip implementation uses
NetworkX for general matching; the broader quotient-center implementation uses
rank tests and grouping. The production complementarity wrapper records exact normalization and
original-witness round-trip checks.

`explore_critical_geometry.py` is a finite counterexample search, not an
asymptotic proof. It records a small counterexample to a rejected structural
guess. The routines used by a solver return UNSUPPORTED/UNKNOWN when their
assumptions or resource budgets fail.

Finite checks complement the written proofs. No Lean kernel replay or general
P-versus-NP separation is claimed. Retrieved third-party source PDFs are kept
outside the repository and are not republished.

## Continuation rule

Do not restart from the proposed rank-core idea as if it were unproved or new.
The remaining deterministic question is the exceptional target of a general
deficiency-one core. Look for a complete effective decomposition, a valid
principal-minor identity reduction, or a new construction beyond the tested
subclasses. At every step keep the general NP-complete wiring family in view;
its kernel rank deficiency can grow linearly, so bounded-deficiency algorithms
alone do not settle P versus NP.

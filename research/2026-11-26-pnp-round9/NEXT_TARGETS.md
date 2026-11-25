# Continue from the first Round 9 checkpoint

Read ROUND9_REPORT.md, CLAIMS.md, deficiency_one.md, principal_kernel.md,
spike_geometry.md, and VERIFICATION.json. Do not repeat already completed
core/preprocessing and all-but-one constructions as new work.

## Primary unresolved deterministic target

Given binary A and nonzero e, find x with

    x_i (A x)_i = 0 for every i, and e·x=1,

or prove none exists. This is exactly the general maximum-rank-deficiency-one
affine-clause question, via the implemented normalizer. An isolated nonsymmetric
strong component is the remaining intrinsic case after the current SCC solver.

Two exact alternate interfaces:

1. The unique candidate target h from the all-but-one support cover. All other
   targets already have polynomially constructible witnesses.
2. Principal-pivot orbit search: find a nonsingular principal set P and an
   outside coordinate i with transformed A_ii=0 and transformed e_i=1.

## Literature-based lead requiring a real bridge

Chatterjee/Ghosh/Gurjar/Raj, STOC2025, give deterministic principal-minor equality
and equality tests for two rank-one-symbolic determinant polynomials. Our target
currently gives support inclusion under rank-one updates, with singularity mask
(1+det A[S]) e_S^T adj(A[S]). Find a valid auxiliary-matrix or determinant-pair
encoding, or a rigorous obstruction to a specific proposed encoding. The PME
counterexample in principal_kernel.md already rules out using A's principal
minor data alone. Do not cite the equality theorem as if it solved inclusion.

## Structured finite frontier

The matrix A=I+P+P^2 on a directed seven-cycle, e=all ones, has no odd
complementary vector. Nonzero solutions are cyclic words with no00 and no111;
on length7 they have four ones. It produces a critical seven-clause rank-six
NO instance. Exact constants, all small-center checks, and the primary
Aaronson/Groenland/Johnston source are in spike_geometry.md and its records.
This defeats several low-occurrence/symmetry/small-center guesses, but has
a short direct proof and is not a hard-family claim.

The blown-up family I_(7m)+C7 tensor J_m has a constant-size group-parity
description and a growing nonsymmetric strong component. Try recognizing
such binary twin/equitable parity quotients without supplied group labels;
charge discovery and preserve target e, especially if its coefficients are
nonuniform within groups. Avoid presenting unbounded SCC size as hardness.

## Further constructive possibilities

- Expand effective center discovery beyond input-plane subspaces, with an
  explicit polynomial search or a proved parameter bound.
- Use the collective deficiency budget k_new>=k+h-q to design operations
  that delete more satisfied constraints than the rank they consume.
- Analyze whether paired diagonal-witness queries can solve a prescribed
  member without silently replacing it by the easier member of the pair.
- Seek an efficient generating set for the span of kernels of principal
  submatrices, or a closure operation stable under principal pivots.
- For new positive results, test against both easy large-correlation controls
  and the coloring wiring whose rank deficiency grows linearly.

## Scheduling and publication

This research belongs to the window ending 2026-11-26 07:00:42 Asia/Shanghai.
The scheduled task continues hourly; actual timestamps must be logged rather
than claiming continuous six-hour reasoning. Each run should make new concrete
progress, save a separately named checkpoint, verify remote publication, and
preserve concurrent work. The final run should provide the integrated Chinese
report with precise claims, limitations, sources, and actual execution record.

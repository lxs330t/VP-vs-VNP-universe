# Round 6: certified quadratic compression and decision-specific quotients

Date: 2026-11-25. English research record; user reports are in Chinese.

**Read first:** [integrated report](ROUND6_REPORT.md) and [claims/scope](CLAIMS.md). This round does not resolve P versus NP. It supplies complete analytic derivations, exact reference implementations, adversarial reviews, and finite checks of a concrete extension of the previous quadratic-elimination route.

## Results and reading map

| Topic | Complete record |
|---|---|
| Exact translation group from the affine support; checkable hull certificates and their cost | [Integrated report, Sections 3–4](ROUND6_REPORT.md) · [independent certificate/code audit](AUDIT_ADDENDUM.md) |
| Quadratic shear, common-radical/output-image quotient, exact count and witness lifts | [Fourier and quotient note](QUADRATIC_FOURIER.md) · [independent nonlinear derivation](NONLINEAR_MERGING.md) |
| Decision-only orbit quotient A(x⊙y)=b, supplied affine scrambling, nonuniform counting weights | [Nonlinear merging](NONLINEAR_MERGING.md) |
| Exact one-bit projection and degree/auxiliary/branch tradeoff | [Projection proof](PROJECTION_TRADEOFF.md) |
| ElimLin invariance, quadratic Gauss sums, high-rank certificate hardness, isotropic-block limit | [Fourier note](QUADRATIC_FOURIER.md) |
| Earlier dependency recheck and semantic-equivalence complexity | [Independent audit](INDEPENDENT_AUDIT.md) |
| What is established literature, what was derived here, and what remains unproved | [Claim ledger](CLAIMS.md) |

The effective improvement is a nonlinear witness lift computed from linear-algebra data. It can remove graph constraints z_i+x_i y_i=0 even though their solution set has no nonzero translation periods. A separate orbit quotient solves the structured family A(x⊙y)=b without tracking the weighted code enumerator needed for exact counting. Both remain scoped algorithms; finding an arbitrary instance's useful decomposition is not assumed free.

## Reproduce all finite checks

Python 3.10 or later; standard library only. From this directory:

```bash
python3 run_checks.py
```

The driver runs seven check programs, fails on any unsuccessful assertion or subprocess, and writes [VERIFICATION.json](VERIFICATION.json). Individual scripts also save their named JSON outputs. Random seeds are fixed. A small elapsed-time field in the radical-solver test is machine-dependent; its count, witness validity, dimensions, and operation counts are exact.

| Check program | Executed scope |
|---|---|
| `verify_semantic_elimination.py` | 510 systems; 7,200 projected assignments; 4,610 polynomial certificate identities; 6 sharp-degree examples |
| `affine_symmetry.py` | 295 nonempty systems; full-period formula, quotient reconstruction, and sound outer hulls |
| `audit_round6.py` | 503 independent stabilizer checks; 476 separator/support-degree checks |
| `verify_quadratic_fourier.py` | 700 scalar Gauss checks; 540 exact counts; 540 high-rank/fiber checks; 780 code-rank checks; 540 padding checks; 800 isotropic-fiber checks |
| `test_quadratic_fourier_solver.py` | 11 edge cases; 100 random counts/witnesses; 100 affine fixed-point comparisons; 100 equation mixings; 100 scalar checks |
| `test_quadratic_radical_solver.py` | 10 edge cases; 100 random systems; 629 quotient witness lifts; 150-variable graph family |
| `test_orbit_quotient.py` | 7 edge cases; 80 orbit/weighted-count controls; 80 supplied affine certificates and lifts; 80 corrupted certificates rejected; 4 invalid inputs rejected |

These categories overlap in instances and must not be added up as if they were disjoint independent theorems. The finite checks catch representation, normalization, sign, and lift errors. General correctness and complexity conclusions rely on the written proofs and the named external theorems. No Lean verification was performed.

## Reusable exact quadratic solver

`quadratic_fourier_solver.py` provides the base ElimLin/Fourier method. `quadratic_radical_solver.py` adds alternating common-radical/output-image elimination. Their polynomial encoding is the same: bit 0 is the constant, the next n bits are linear coefficients, and remaining bits index x_i x_j with i<j in lexicographic order. Use the readable constructor rather than manually packing coefficients.

```python
from quadratic_fourier_solver import encode_polynomial, evaluate
from quadratic_radical_solver import solve_with_radical

# Variables x, y, z; equation z + x*y = 0.
q = encode_polynomial(3, [(2,), (0, 1)])
result = solve_with_radical([q], 3)
assert result.count == 4
assert evaluate(q, result.witness, 3) == 0
assert result.quadratic_dimension == 0
```

The result includes the exact count, an original-coordinate witness or `None`, the residual variable/equation dimensions, accumulated free-bit exponent, and scalar Gauss-sum counts. `find_witness=False` omits self-reduction. Unconstrained original variables contribute to the count. The runtime is 2^d_* times a polynomial, where d_* is the final quadratic-span dimension; there is no general polynomial-time guarantee.

For 50 equations z_i+x_i y_i=0 on 150 variables, the packaged test returns exactly 2^100 solutions, removes the entire residual core, and uses one trivial scalar Gauss sum. This verifies the intended structural speedup. It is not a benchmark for unrestricted quadratic feasibility.

## Decision-only orbit solver

`orbit_quotient.py` implements the supplied structured form A(x⊙y)=b, with Gaussian elimination on the orbit label s and the explicit section (x,y)=(ones,s). It does not invoke the exponential counting solver.

```python
from orbit_quotient import solve_orbit_system

# Two pairs. Row 0b11 means s_0 + s_1 = 1.
result = solve_orbit_system([0b11], n_pairs=2, target=1)
assert result.feasible
assert result.witness is not None
```

The canonical variable order is x_0,...,x_(k-1),y_0,...,y_(k-1). An optional certificate supplies an invertible affine map **from original coordinates to canonical coordinates**:

```text
canonical = affine_offset XOR sum_j affine_basis[j] * original_j
```

With `input_polynomials` supplied, the program checks exact quadratic-coefficient identities and rejects an incorrect decomposition. It verifies and returns the witness in the original coordinates. An inconsistent affine quotient returns `feasible=False`. The routine does not search for a hidden decomposition and does not compute the weighted count sum_{As=b}3^(k-|s|).

## Affine-support symmetry module

`affine_symmetry.py` uses a separate explicit ANF format: a polynomial is a `frozenset` of square-free monomial masks, with mask 0 for the constant monomial. Its `support_periods(polys, anchor, support_basis)` routine performs only polynomial-time linear algebra. The caller must supply a sound affine support; when that support is exact, the returned basis is the full semantic translation group. The finite test driver enumerates small cubes to obtain a ground truth, but the extraction routine itself does not enumerate the solution set.

The certificate interface proving that a supplied affine support is exact is a mathematical specification in the report and audit. A general search algorithm for those certificates is not implemented or assumed.

## Continuity and publication

This round extends [Round 5](../2026-11-25-pnp-round5/LOCAL_DECISION_DUAL_CODES_AND_QUADRATIC_ELIMINATION.md), with a targeted recheck of [Round 4](../2026-11-25-pnp-round4/THERMODYNAMIC_MASKING_AND_DECISION.md). Existing historical research files are preserved. Current next targets are in [the root handoff](../../NEXT_ROUND_P_VS_NP.md).

Git history is the authoritative publication receipt for this round. The root `UPLOAD_STATUS.json` remains the historical Round 2 import record; it is not silently relabeled as a new receipt. The root manifest is updated to include Round 6 and restore its omitted Round 4–5 entries.

"""Decision and witness lifting for a supplied bilinear orbit quotient.

Input class: A (x_0*y_0, ..., x_(n-1)*y_(n-1))^T = b over F_2.
The matrix A is supplied as bit-mask rows.  The algorithm solves A*s=b by
Gaussian elimination and lifts with x=ones, y=s.  It does not count solutions
and does not recognize this form inside an arbitrary quadratic system.

Optional certificate: the caller supplies an invertible affine map from the
original 2*n coordinates to canonical (x,y) coordinates and a quadratic input
list.  We verify coefficient-wise that this map puts each input equation into
the claimed form.  Polynomial encoding matches quadratic_fourier_solver.py.
The optional affine map is supplied, never searched for.
"""

from dataclasses import dataclass
from typing import Iterable, Optional

from quadratic_fourier_solver import (
    affine_solve, encode_polynomial, evaluate, monomial_masks, restrict,
)


@dataclass(frozen=True)
class OrbitSolution:
    feasible: bool
    syndrome: Optional[int]
    canonical_witness: Optional[int]
    witness: Optional[int]
    pair_count: int
    equation_count: int
    input_identity_verified: bool


def _valid_mask(value, n, label):
    if not isinstance(value, int) or value < 0 or value >= (1 << n):
        raise ValueError(f"{label} must be a nonnegative {n}-bit integer")


def _apply_affine(z, offset, basis):
    out = offset
    for j, v in enumerate(basis):
        if (z >> j) & 1:
            out ^= v
    return out


def canonical_equations(rows: Iterable[int], n_pairs: int, target: int = 0):
    """Encode the asserted canonical equations A(x*y)+b=0.

    Canonical variable order is x_0,...,x_(n-1),y_0,...,y_(n-1).
    """
    if not isinstance(n_pairs, int) or n_pairs < 0:
        raise ValueError("n_pairs must be a nonnegative integer")
    rows = tuple(rows)
    for row in rows:
        _valid_mask(row, n_pairs, "matrix row")
    _valid_mask(target, len(rows), "target")
    result = []
    for j, row in enumerate(rows):
        monomials = [(i, n_pairs + i) for i in range(n_pairs) if (row >> i) & 1]
        if (target >> j) & 1:
            monomials.append(())
        result.append(encode_polynomial(2 * n_pairs, monomials))
    return tuple(result)


def solve_orbit_system(
    rows: Iterable[int],
    n_pairs: int,
    target: int = 0,
    *,
    input_polynomials: Optional[Iterable[int]] = None,
    affine_offset: int = 0,
    affine_basis: Optional[Iterable[int]] = None,
) -> OrbitSolution:
    """Decide the supplied orbit-quotient class and return a witness.

    The optional affine map is
        canonical = affine_offset XOR sum_j affine_basis[j] * original_j.
    It must be an invertible map on exactly 2*n_pairs bits.  If
    input_polynomials is supplied, it is checked against this coordinate map
    and the row-ordered canonical equations.  A mismatch raises ValueError.

    An infeasible result means A*s=b is inconsistent, which is equivalent to
    infeasibility of the supplied structured system.  witness=None otherwise
    is never used.  Zero-variable satisfiable inputs have witness integer 0.
    """
    rows = tuple(rows)
    canonical = canonical_equations(rows, n_pairs, target)
    n = 2 * n_pairs
    _valid_mask(affine_offset, n, "affine_offset")
    basis = (tuple(1 << i for i in range(n)) if affine_basis is None
             else tuple(affine_basis))
    if len(basis) != n:
        raise ValueError("affine_basis must contain exactly 2*n_pairs columns")
    for v in basis:
        _valid_mask(v, n, "affine basis column")
    transform_rows = tuple(
        sum(((basis[j] >> i) & 1) << j for j in range(n)) for i in range(n)
    )
    homogeneous = affine_solve(((row, 0) for row in transform_rows), n)
    if homogeneous is None or homogeneous[1]:
        raise ValueError("supplied affine map is not invertible")

    inputs = None if input_polynomials is None else tuple(input_polynomials)
    if inputs is not None:
        if len(inputs) != len(rows):
            raise ValueError("input equation count differs from matrix row count")
        size = len(monomial_masks(n))
        if any(not isinstance(q, int) or q < 0 or q.bit_length() > size
               for q in inputs):
            raise ValueError("invalid encoded quadratic input polynomial")
        expected = tuple(restrict(q, n, affine_offset, basis) for q in canonical)
        if inputs != expected:
            raise ValueError("supplied orbit decomposition fails coefficient identity")

    linear = affine_solve(
        ((row, (target >> j) & 1) for j, row in enumerate(rows)), n_pairs
    )
    if linear is None:
        return OrbitSolution(False, None, None, None, n_pairs, len(rows),
                             inputs is not None)

    syndrome = linear[0]
    canonical_witness = ((1 << n_pairs) - 1) | (syndrome << n_pairs)
    rhs = canonical_witness ^ affine_offset
    inverse = affine_solve(
        ((row, (rhs >> i) & 1) for i, row in enumerate(transform_rows)), n
    )
    if inverse is None or inverse[1]:
        raise ArithmeticError("verified affine bijection failed to invert")
    witness = inverse[0]
    if _apply_affine(witness, affine_offset, basis) != canonical_witness:
        raise ArithmeticError("affine witness lifting failed")
    if any(evaluate(q, canonical_witness, n) for q in canonical):
        raise ArithmeticError("canonical witness violates a claimed equation")
    if inputs is not None and any(evaluate(q, witness, n) for q in inputs):
        raise ArithmeticError("lifted witness violates the checked input")
    return OrbitSolution(True, syndrome, canonical_witness, witness,
                         n_pairs, len(rows), inputs is not None)

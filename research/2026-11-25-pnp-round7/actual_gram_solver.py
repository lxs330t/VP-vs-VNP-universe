"""Exact, adaptive correlation algebra for Boolean quadratic maps.

For Q:F_2^n -> F_2^m, every output-character correlation is a quadratic
Gauss sum.  This module builds a basis of the actual output function algebra
by exact Gram-residual tests, without enumerating a complete degree layer.
Its cost is polynomial in n, m, and r=|im Q|.  The parameter r can be
exponential; this is not an unrestricted polynomial-time SAT algorithm.

Polynomial encoding is inherited from the repository's Round 6 reference
solver.  All moments, Gram inverses, tests and readouts use exact rationals.
"""

from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import sys
from typing import Optional

_backend = Path(__file__).resolve().parent.parent / "2026-11-25-pnp-round6"
if not _backend.is_dir():
    raise ImportError("This module requires the sibling Round 6 solver directory")
sys.path.insert(0, str(_backend))
from quadratic_fourier_solver import (  # noqa: E402
    encode_polynomial, evaluate, gauss_sum, monomial_masks, restrict,
)


class BasisBudgetExceeded(RuntimeError):
    """A caller-supplied basis-size budget was reached before closure."""


def _matvec(matrix, vector):
    return [sum((a * b for a, b in zip(row, vector)), Fraction(0))
            for row in matrix]


def _dot(u, v):
    return sum((a * b for a, b in zip(u, v)), Fraction(0))


class CorrelationOracle:
    def __init__(self, equations, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("n must be a nonnegative integer")
        self.equations = tuple(equations)
        width = len(monomial_masks(n))
        if any(not isinstance(q, int) or q < 0 or q.bit_length() > width
               for q in self.equations):
            raise ValueError("invalid encoded quadratic polynomial")
        self.n, self.m = n, len(self.equations)
        self.cache = {0: Fraction(1)}
        self.gauss_calls = 0

    def __call__(self, mask):
        if not isinstance(mask, int) or not 0 <= mask < (1 << self.m):
            raise ValueError("invalid output-character mask")
        if mask not in self.cache:
            remaining, q = mask, 0
            while remaining:
                bit = remaining & -remaining
                q ^= self.equations[bit.bit_length() - 1]
                remaining ^= bit
            self.cache[mask] = Fraction(gauss_sum(q, self.n), 1 << self.n)
            self.gauss_calls += 1
        return self.cache[mask]


@dataclass
class CorrelationAlgebra:
    n: int
    m: int
    basis_masks: tuple
    gram: tuple
    multiplication: tuple
    gauss_calls: int
    distinct_correlations: int
    max_queried_order: int
    candidate_tests: int

    @property
    def support_size(self):
        return len(self.basis_masks)

    def mass(self, target=0):
        """Exact probability Q(X)=target for uniform original X."""
        if not isinstance(target, int) or not 0 <= target < (1 << self.m):
            raise ValueError("target is outside the output cube")
        r = self.support_size
        vector = [Fraction(int(j == 0)) for j in range(r)]
        for i, matrix in enumerate(self.multiplication):
            shifted = _matvec(matrix, vector)
            sign = -1 if (target >> i) & 1 else 1
            vector = [(a + sign * b) / 2 for a, b in zip(vector, shifted)]
            if not any(vector):
                return Fraction(0)
        norm_squared = _dot(vector, _matvec(self.gram, vector))
        expectation = _dot(self.gram[0], vector)
        if norm_squared != expectation or not 0 <= norm_squared <= 1:
            raise ArithmeticError("the target readout failed the idempotent check")
        return norm_squared

    def count(self, target=0):
        value = self.mass(target) * (1 << self.n)
        if value.denominator != 1:
            raise ArithmeticError("target mass has a nonintegral original count")
        return value.numerator


def build_algebra(equations, n, max_basis: Optional[int] = None):
    """Build the entire actual output algebra by generator-closure tests.

    max_basis is an optional resource limit, not an assumption of the theorem.
    Exceeding it raises BasisBudgetExceeded; it does not report UNSAT.
    """
    if max_basis is not None and (not isinstance(max_basis, int) or max_basis < 1):
        raise ValueError("max_basis must be positive or None")
    oracle = CorrelationOracle(equations, n)
    basis = [0]
    known_dependent = set()
    basis_set = {0}
    inverse = [[Fraction(1)]]
    cursor = tests = 0
    while cursor < len(basis):
        for i in range(oracle.m):
            candidate = basis[cursor] ^ (1 << i)
            if candidate in basis_set or candidate in known_dependent:
                continue
            cross = [oracle(a ^ candidate) for a in basis]
            coefficients = _matvec(inverse, cross)
            residual = 1 - _dot(cross, coefficients)
            tests += 1
            if residual < 0:
                raise ArithmeticError("a true Gram residual was negative")
            if not residual:
                known_dependent.add(candidate)
                continue
            if max_basis is not None and len(basis) >= max_basis:
                raise BasisBudgetExceeded(
                    f"More than {max_basis} independent correlation features required"
                )
            size = len(basis)
            updated = [
                [inverse[a][b] + coefficients[a] * coefficients[b] / residual
                 for b in range(size)] + [-coefficients[a] / residual]
                for a in range(size)
            ]
            updated.append([-v / residual for v in coefficients] + [1 / residual])
            inverse = updated
            basis.append(candidate)
            basis_set.add(candidate)
        cursor += 1

    gram = tuple(tuple(oracle(a ^ b) for b in basis) for a in basis)
    matrices = []
    for i in range(oracle.m):
        columns = []
        for source in basis:
            candidate = source ^ (1 << i)
            cross = [oracle(a ^ candidate) for a in basis]
            coefficients = _matvec(inverse, cross)
            if _dot(cross, coefficients) != 1:
                raise ArithmeticError("generator closure was not attained")
            columns.append(coefficients)
        matrices.append(tuple(tuple(col[row] for col in columns)
                              for row in range(len(basis))))
    return CorrelationAlgebra(
        n, oracle.m, tuple(basis), gram, tuple(matrices), oracle.gauss_calls,
        len(oracle.cache), max(mask.bit_count() for mask in oracle.cache), tests,
    )


@dataclass(frozen=True)
class SolveResult:
    count: int
    witness: Optional[int]
    output_support_size: int
    basis_masks: tuple
    counting_gauss_sums: int
    witness_gauss_sums: int
    maximum_support_during_self_reduction: int
    max_queried_correlation_order: int


def solve(equations, n, target=0, find_witness=True, max_basis=None):
    """Count a target fiber and optionally recover one original input witness."""
    original = tuple(equations)
    algebra = build_algebra(original, n, max_basis=max_basis)
    count = algebra.count(target)
    witness = None
    witness_calls = 0
    maximum_support = algebra.support_size
    maximum_order = algebra.max_queried_order
    if find_witness and count:
        current, remaining, witness = original, n, 0
        for original_bit in range(n):
            basis = tuple(1 << j for j in range(1, remaining))
            zero_branch = tuple(restrict(q, remaining, 0, basis) for q in current)
            branch_algebra = build_algebra(zero_branch, remaining - 1,
                                          max_basis=max_basis)
            if branch_algebra.support_size > algebra.support_size:
                raise ArithmeticError("pinning enlarged the output support")
            witness_calls += branch_algebra.gauss_calls
            maximum_support = max(maximum_support, branch_algebra.support_size)
            maximum_order = max(maximum_order, branch_algebra.max_queried_order)
            if branch_algebra.count(target):
                current = zero_branch
            else:
                witness |= 1 << original_bit
                current = tuple(restrict(q, remaining, 1, basis) for q in current)
            remaining -= 1
        actual_target = sum(evaluate(q, witness, n) << i
                            for i, q in enumerate(original))
        if actual_target != target:
            raise ArithmeticError("lifted witness violates the target equations")
    return SolveResult(count, witness, algebra.support_size, algebra.basis_masks,
                       algebra.gauss_calls, witness_calls, maximum_support,
                       maximum_order)

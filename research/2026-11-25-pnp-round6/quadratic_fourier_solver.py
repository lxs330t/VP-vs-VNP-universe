"""Exact unweighted Boolean quadratic counting and witness construction.

The algorithm is ElimLin followed by quadratic Gauss sums.  Its running time is
2**d times a polynomial in the input size, where d is the surviving quadratic
span dimension.  It is not polynomial for unrestricted systems.

Encoding: a polynomial is a nonnegative integer.  Bit 0 is the constant;
bits 1..n are x_0,...,x_(n-1); subsequent bits are x_i*x_j in lexicographic
order over i<j.  Addition of polynomials is XOR.  Use encode_polynomial for a
readable constructor.  Assignment bit i gives x_i.  All arithmetic is exact.

Example:
    q = encode_polynomial(3, [(), (0,), (1, 2)])  # 1+x_0+x_1*x_2
    result = solve([q], 3)
    assert result.count == 4
    assert evaluate(q, result.witness, 3) == 0

This is a small reusable reference implementation, not an optimized MQ solver.
"""

from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from typing import Iterable, Optional


@lru_cache(maxsize=None)
def monomial_masks(n: int) -> tuple[int, ...]:
    return (0,) + tuple(1 << i for i in range(n)) + tuple(
        (1 << i) | (1 << j) for i, j in combinations(range(n), 2)
    )


def encode_polynomial(n: int, monomials: Iterable[Iterable[int]]) -> int:
    """Build a polynomial from variable-index tuples, with () for constant 1.

    Repeated monomials cancel.  Repeated indices use x_i**2=x_i.  Any monomial
    with more than two distinct indices is rejected.
    """
    if not isinstance(n, int) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    indices = {mask: i for i, mask in enumerate(monomial_masks(n))}
    result = 0
    for monomial in monomials:
        mask = 0
        for i in monomial:
            if not isinstance(i, int) or not 0 <= i < n:
                raise ValueError("variable index outside 0..n-1")
            mask |= 1 << i
        if mask not in indices:
            raise ValueError("polynomial degree exceeds two")
        result ^= 1 << indices[mask]
    return result


def evaluate(q: int, x: int, n: int) -> int:
    """Evaluate a valid encoded polynomial on an n-bit assignment."""
    value = 0
    masks = monomial_masks(n)
    while q:
        bit = q & -q
        mask = masks[bit.bit_length() - 1]
        value ^= int((x & mask) == mask)
        q ^= bit
    return value


def _xor_selected(vectors: tuple[int, ...], mask: int) -> int:
    value = 0
    while mask:
        bit = mask & -mask
        value ^= vectors[bit.bit_length() - 1]
        mask ^= bit
    return value


def gauss_sum(q: int, n: int) -> int:
    """Return sum_x (-1)**q(x) using symplectic elimination, in poly time."""
    ev = lambda x: evaluate(q, x, n)
    c = ev(0)
    polar = lambda x, y: ev(x ^ y) ^ ev(x) ^ ev(y) ^ c
    remaining = [1 << i for i in range(n)]
    phase, pairs = c, 0
    while True:
        pair = next(((i, j) for i, j in combinations(range(len(remaining)), 2)
                     if polar(remaining[i], remaining[j])), None)
        if pair is None:
            if any(ev(v) ^ c for v in remaining):
                return 0
            return (-1 if phase else 1) * (1 << (n - pairs))
        i, j = pair
        u, v = remaining[i], remaining[j]
        phase ^= (ev(u) ^ c) & (ev(v) ^ c)
        remaining = [w ^ (u if polar(w, v) else 0)
                     ^ (v if polar(w, u) else 0)
                     for k, w in enumerate(remaining) if k not in pair]
        pairs += 1


def affine_solve(equations: Iterable[tuple[int, int]], n: int):
    """Solve a*x=b over F_2; return (offset, kernel basis), or None."""
    rows = [a | (b << n) for a, b in equations]
    pivot_cols, p = [], 0
    for col in range(n):
        k = next((k for k in range(p, len(rows)) if rows[k] & (1 << col)), None)
        if k is None:
            continue
        rows[p], rows[k] = rows[k], rows[p]
        for k in range(len(rows)):
            if k != p and rows[k] & (1 << col):
                rows[k] ^= rows[p]
        pivot_cols.append(col)
        p += 1
    if any((a & ((1 << n) - 1)) == 0 and (a >> n) for a in rows):
        return None
    offset = sum(((rows[j] >> n) & 1) << col
                 for j, col in enumerate(pivot_cols))
    basis = []
    for free in range(n):
        if free not in pivot_cols:
            v = 1 << free
            for j, col in enumerate(pivot_cols):
                v |= ((rows[j] >> free) & 1) << col
            basis.append(v)
    return offset, tuple(basis)


def restrict(q: int, n: int, offset: int, basis: tuple[int, ...]) -> int:
    """Substitute x=offset+sum_j basis[j]*z_j into q, in the Boolean ring."""
    ev = lambda x: evaluate(q, x, n)
    c, out, j = ev(offset), ev(offset), 1
    for v in basis:
        out |= (ev(offset ^ v) ^ c) << j
        j += 1
    for u, v in combinations(basis, 2):
        out |= (ev(offset ^ u ^ v) ^ ev(offset ^ u) ^ ev(offset ^ v) ^ c) << j
        j += 1
    return out


@dataclass(frozen=True)
class ReducedSystem:
    original_n: int
    n: int
    equations: tuple[int, ...]
    offset: int
    basis: tuple[int, ...]
    affine_iterations: int
    inconsistent: bool = False

    @property
    def d(self) -> int:
        return len(self.equations)

    def lift(self, z: int) -> int:
        """Lift a remaining assignment to the original coordinates."""
        if self.inconsistent:
            raise ValueError("cannot lift an inconsistent reduction")
        if z < 0 or z >= 1 << self.n:
            raise ValueError("assignment is outside the remaining space")
        return self.offset ^ _xor_selected(self.basis, z)


def elimlin(equations: Iterable[int], n: int) -> ReducedSystem:
    """Extract all affine combinations, substitute, and repeat to a fixed point.

    The returned map is bijective between remaining solutions and original
    solutions.  Unconstrained variables are retained, so their multiplicity is
    included in the exact count.
    """
    if not isinstance(n, int) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    qs = tuple(equations)
    size = len(monomial_masks(n))
    if any(not isinstance(q, int) or q < 0 or q.bit_length() > size for q in qs):
        raise ValueError("invalid encoded polynomial for n variables")
    original_n, offset, steps = n, 0, 0
    basis = tuple(1 << i for i in range(n))
    while True:
        pivots, affine = {}, []
        for q in qs:
            while q >> (n + 1):
                p = q.bit_length() - 1
                if p in pivots:
                    q ^= pivots[p]
                else:
                    pivots[p] = q
                    break
            else:
                if q:
                    affine.append(((q >> 1) & ((1 << n) - 1), q & 1))
        qs = tuple(pivots.values())
        if not affine:
            return ReducedSystem(original_n, n, qs, offset, basis, steps)
        solution = affine_solve(affine, n)
        steps += 1
        if solution is None:
            return ReducedSystem(original_n, 0, (), 0, (), steps, True)
        local_offset, local_basis = solution
        qs = tuple(restrict(q, n, local_offset, local_basis) for q in qs)
        offset ^= _xor_selected(basis, local_offset)
        basis = tuple(_xor_selected(basis, v) for v in local_basis)
        n = len(local_basis)


def _count_reduced(reduced: ReducedSystem) -> tuple[int, int]:
    if reduced.inconsistent:
        return 0, 0
    d, q, old_gray, total = reduced.d, 0, 0, 0
    for i in range(1 << d):
        gray = i ^ (i >> 1)
        diff = gray ^ old_gray
        if diff:
            q ^= reduced.equations[diff.bit_length() - 1]
        total += gauss_sum(q, reduced.n)
        old_gray = gray
    denominator = 1 << d
    if total % denominator:
        raise ArithmeticError("Fourier orthogonality divisibility failed")
    return total // denominator, denominator


@dataclass(frozen=True)
class SolveResult:
    count: int
    witness: Optional[int]
    remaining_variables: int
    quadratic_dimension: int
    affine_iterations: int
    counting_gauss_sums: int
    witness_gauss_sums: int


def solve(equations: Iterable[int], n: int, find_witness: bool = True) -> SolveResult:
    """Count common zeros exactly and, if requested, return one witness.

    witness=None means no witness was requested or the system is inconsistent.
    For a satisfiable zero-variable system the witness is integer 0.
    Count includes all n variables, including free ones.  No weights are used.
    """
    qs = tuple(equations)
    reduced = elimlin(qs, n)
    count, calls = _count_reduced(reduced)
    witness, witness_calls = None, 0
    if find_witness and count:
        prefix, z = [], 0
        for i in range(reduced.n):
            pin = 1 << (i + 1)
            trial = elimlin(reduced.equations + tuple(prefix) + (pin,), reduced.n)
            if not trial.inconsistent and trial.d > reduced.d:
                raise ArithmeticError("affine restriction raised quadratic dimension")
            zero_count, more_calls = _count_reduced(trial)
            witness_calls += more_calls
            if zero_count:
                prefix.append(pin)
            else:
                prefix.append(pin | 1)
                z |= 1 << i
        witness = reduced.lift(z)
        if any(evaluate(q, witness, n) for q in qs):
            raise ArithmeticError("constructed witness fails an input equation")
    return SolveResult(count, witness, reduced.n, reduced.d,
                       reduced.affine_iterations, calls, witness_calls)

"""Exact common-radical/output-image preprocessing for quadratic systems.

This extension preserves quadratic_fourier_solver.py.  It alternates ElimLin
with the quotient proved in QUADRATIC_FOURIER.md, Section 5.  If R is the
common polar radical and L={Q(r)+Q(0):r in R}, one reduces to pi*Q on a
complement of R and multiplies the solution count by 2**(dim(R)-dim(L)).
Each quotient and witness lift uses polynomial-time linear algebra.  The final
Fourier count still costs 2**d times a polynomial, for the residual d.

Public entry point: solve_with_radical(equations, n, find_witness=True).
Polynomial and assignment encodings are those of quadratic_fourier_solver.
"""

from dataclasses import dataclass
from typing import Iterable, Optional

from quadratic_fourier_solver import (
    affine_solve, elimlin, evaluate, monomial_masks, restrict, solve,
)


def _xor_selected(vectors, mask):
    value = 0
    while mask:
        bit = mask & -mask
        value ^= vectors[bit.bit_length() - 1]
        mask ^= bit
    return value


def polar_rows(q: int, n: int) -> tuple[int, ...]:
    """Rows of the alternating polar matrix, read from quadratic coefficients."""
    rows = [0] * n
    masks = monomial_masks(n)
    q &= ~((1 << (n + 1)) - 1)
    while q:
        bit = q & -q
        monomial = masks[bit.bit_length() - 1]
        first = monomial & -monomial
        second = monomial ^ first
        rows[first.bit_length() - 1] ^= second
        rows[second.bit_length() - 1] ^= first
        q ^= bit
    return tuple(rows)


def _extend_basis(initial, n):
    pivots = {}

    def add(v):
        while v:
            p = v.bit_length() - 1
            if p in pivots:
                v ^= pivots[p]
            else:
                pivots[p] = v
                return True
        return False

    for v in initial:
        if not add(v):
            raise ArithmeticError("radical basis is dependent")
    complement = []
    for i in range(n):
        if add(1 << i):
            complement.append(1 << i)
    return tuple(complement)


def _image_with_right_inverse(columns):
    """Echelon basis of the output image, with preimages in column coordinates."""
    pivots = {}
    for j, value in enumerate(columns):
        preimage = 1 << j
        while value:
            p = value.bit_length() - 1
            if p in pivots:
                output, source = pivots[p]
                value ^= output
                preimage ^= source
            else:
                pivots[p] = (value, preimage)
                break
    return tuple(pivots[p] for p in sorted(pivots))


@dataclass(frozen=True)
class RadicalStep:
    original_n: int
    original_equations: tuple[int, ...]
    radical_basis: tuple[int, ...]
    complement_basis: tuple[int, ...]
    quotient_rows: tuple[int, ...]
    image_right_inverse: tuple[tuple[int, int], ...]

    @property
    def radical_dimension(self):
        return len(self.radical_basis)

    @property
    def image_dimension(self):
        return len(self.image_right_inverse)

    @property
    def count_exponent(self):
        return self.radical_dimension - self.image_dimension

    def lift(self, w_coordinates: int) -> int:
        """Lift a quotient zero to a zero of all original equations."""
        if w_coordinates < 0 or w_coordinates >= 1 << len(self.complement_basis):
            raise ValueError("quotient assignment outside its coordinate space")
        w = _xor_selected(self.complement_basis, w_coordinates)
        output = sum(evaluate(q, w, self.original_n) << i
                     for i, q in enumerate(self.original_equations))
        right_inverse = {value.bit_length() - 1: (value, source)
                         for value, source in self.image_right_inverse}
        r_coordinates = 0
        while output:
            p = output.bit_length() - 1
            if p not in right_inverse:
                raise ValueError("assignment does not solve the quotient equations")
            value, source = right_inverse[p]
            output ^= value
            r_coordinates ^= source
        return w ^ _xor_selected(self.radical_basis, r_coordinates)


def radical_quotient(equations: tuple[int, ...], n: int):
    """Return (new equations, new n, lifting step), or None if R is zero.

    Input is assumed validated, for example by elimlin.  The original system
    has 2**step.count_exponent times as many zeros as the returned system.
    """
    rows = [row for q in equations for row in polar_rows(q, n) if row]
    homogeneous_solution = affine_solve(((row, 0) for row in rows), n)
    if homogeneous_solution is None:
        raise ArithmeticError("homogeneous polar system was inconsistent")
    _, radical_basis = homogeneous_solution
    if not radical_basis:
        return None
    complement_basis = _extend_basis(radical_basis, n)
    m = len(equations)
    constants = tuple(evaluate(q, 0, n) for q in equations)
    image_columns = tuple(
        sum((evaluate(q, r, n) ^ constants[i]) << i
            for i, q in enumerate(equations))
        for r in radical_basis
    )
    image_right_inverse = _image_with_right_inverse(image_columns)
    annihilator_solution = affine_solve(((col, 0) for col in image_columns), m)
    if annihilator_solution is None:
        raise ArithmeticError("homogeneous image-annihilator system was inconsistent")
    _, quotient_rows = annihilator_solution
    if len(quotient_rows) != m - len(image_right_inverse):
        raise ArithmeticError("image and annihilator dimensions disagree")
    new_equations = tuple(
        restrict(_xor_selected(equations, row), n, 0, complement_basis)
        for row in quotient_rows
    )
    step = RadicalStep(n, equations, radical_basis, complement_basis,
                       quotient_rows, image_right_inverse)
    return new_equations, len(complement_basis), step


@dataclass(frozen=True)
class RadicalSolveResult:
    count: int
    witness: Optional[int]
    remaining_variables: int
    quadratic_dimension: int
    affine_iterations: int
    radical_steps: int
    radical_variables_removed: int
    output_dimensions_removed: int
    count_multiplier_exponent: int
    counting_gauss_sums: int
    witness_gauss_sums: int


def solve_with_radical(equations: Iterable[int], n: int,
                       find_witness: bool = True) -> RadicalSolveResult:
    """Count and find a zero, after alternating ElimLin and radical quotients.

    All original variables, including free variables, contribute to count.
    The witness is in original n-bit coordinates.  Passing find_witness=False
    avoids self-reduction and returns witness=None even for a nonempty system.
    """
    original_n, original_equations = n, tuple(equations)
    qs, steps = original_equations, []
    affine_iterations = radical_steps = removed_variables = removed_outputs = exponent = 0
    while True:
        affine = elimlin(qs, n)
        affine_iterations += affine.affine_iterations
        if affine.inconsistent:
            return RadicalSolveResult(0, None, 0, 0, affine_iterations,
                                       radical_steps, removed_variables,
                                       removed_outputs, exponent, 0, 0)
        steps.append(affine)
        qs, n = affine.equations, affine.n
        quotient = radical_quotient(qs, n)
        if quotient is None:
            break
        qs, n, step = quotient
        steps.append(step)
        radical_steps += 1
        removed_variables += step.radical_dimension
        removed_outputs += step.image_dimension
        exponent += step.count_exponent
    residual = solve(qs, n, find_witness=find_witness)
    count = residual.count << exponent
    witness = residual.witness
    if witness is not None:
        for step in reversed(steps):
            witness = step.lift(witness)
        if not 0 <= witness < 1 << original_n:
            raise ArithmeticError("lifted witness is outside the original space")
        if any(evaluate(q, witness, original_n) for q in original_equations):
            raise ArithmeticError("lifted witness violates an original equation")
    return RadicalSolveResult(count, witness, residual.remaining_variables,
                               residual.quadratic_dimension,
                               affine_iterations + residual.affine_iterations,
                               radical_steps, removed_variables, removed_outputs,
                               exponent, residual.counting_gauss_sums,
                               residual.witness_gauss_sums)

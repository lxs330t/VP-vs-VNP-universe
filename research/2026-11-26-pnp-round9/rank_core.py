"""Exact rank-deficiency core reduction for affine two-form clauses.

The input is a conjunction of conditions (b0.z+c0, b1.z+c1) != (0,0)
over F_2. Integer bit masks represent vectors. No SAT oracle is used in
preprocessing. The implementation uses a deliberately simple polynomial
partition/linear matroid-intersection algorithm, not an optimized solver.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Iterable, Sequence


def parity(value: int) -> int:
    return value.bit_count() & 1


def row_basis(rows: Iterable[int]) -> tuple[int, ...]:
    """An independent echelon basis, with descending leading positions."""
    pivots: dict[int, int] = {}
    for original in rows:
        value = original
        while value:
            p = value.bit_length() - 1
            if p in pivots:
                value ^= pivots[p]
            else:
                pivots[p] = value
                break
    return tuple(pivots[p] for p in sorted(pivots, reverse=True))


def rank(rows: Iterable[int]) -> int:
    return len(row_basis(rows))


def reduce_mod(vector: int, basis: Sequence[int]) -> int:
    """Linear quotient map with kernel span(basis)."""
    value = vector
    for row in basis:
        if value & (1 << (row.bit_length() - 1)):
            value ^= row
    return value


def coordinates(vector: int, basis: Sequence[int]) -> int:
    """Coordinates in the supplied independent basis, with exact checking."""
    pivots: dict[int, tuple[int, int]] = {}
    for i, original in enumerate(basis):
        value, coeff = original, 1 << i
        while value:
            p = value.bit_length() - 1
            if p in pivots:
                old, old_coeff = pivots[p]
                value ^= old
                coeff ^= old_coeff
            else:
                pivots[p] = (value, coeff)
                break
        if not value:
            raise ValueError("coordinate basis is dependent")
    value, answer = vector, 0
    while value:
        p = value.bit_length() - 1
        if p not in pivots:
            raise ValueError("vector is outside coordinate span")
        old, old_coeff = pivots[p]
        value ^= old
        answer ^= old_coeff
    return answer


def solve_linear(equations: Iterable[tuple[int, int]], dimension: int) -> int:
    """Solve exact affine equations; choose zero for free coordinates."""
    pivots: dict[int, tuple[int, int]] = {}
    for original, original_rhs in equations:
        if original < 0 or original >> dimension or original_rhs not in (0, 1):
            raise ValueError("invalid linear equation")
        value, rhs = original, original_rhs
        while value:
            p = value.bit_length() - 1
            if p in pivots:
                old, old_rhs = pivots[p]
                value ^= old
                rhs ^= old_rhs
            else:
                pivots[p] = (value, rhs)
                break
        if not value and rhs:
            raise ValueError("inconsistent affine equations")
    answer = 0
    for p in sorted(pivots):
        row, rhs = pivots[p]
        bit = rhs ^ parity(row & answer)
        answer |= bit << p
    return answer


@dataclass(frozen=True)
class Clause:
    rows: tuple[int, int]
    constants: tuple[int, int] = (0, 0)

    def values(self, point: int) -> tuple[int, int]:
        return tuple(parity(row & point) ^ constant
                     for row, constant in zip(self.rows, self.constants))

    def satisfied(self, point: int) -> bool:
        return any(self.values(point))


@dataclass(frozen=True)
class Candidate:
    group: int
    vector: int
    original_vector: int
    constant: int
    combination: int


def candidates_for(
    clauses: Sequence[Clause],
    groups: Iterable[int],
    quotient_basis: Sequence[int] = (),
) -> list[Candidate]:
    """At most three tagged nonzero vectors per local quotient row space."""
    result: list[Candidate] = []
    for j in groups:
        clause = clauses[j]
        seen: set[int] = set()
        for alpha in (1, 2, 3):
            row = constant = 0
            for i in (0, 1):
                if (alpha >> i) & 1:
                    row ^= clause.rows[i]
                    constant ^= clause.constants[i]
            projected = reduce_mod(row, quotient_basis)
            if projected and projected not in seen:
                seen.add(projected)
                result.append(Candidate(j, projected, row, constant, alpha))
    return result


def independent_transversal(candidates: Sequence[Candidate]) -> list[Candidate]:
    """A maximum common independent set of partition and linear matroids.

    An augmenting exchange graph uses partition-addable vertices as sources
    and linear-addable vertices as sinks. Breadth-first search is essential:
    the symmetric difference along a *shortest* augmenting path is used.
    """
    chosen: set[int] = set()
    count = len(candidates)
    while True:
        selected = sorted(chosen)
        outside = [i for i in range(count) if i not in chosen]
        owners = {candidates[i].group: i for i in selected}
        predecessor: dict[int, int | None] = {}
        queue: deque[int] = deque()
        for i in outside:
            if candidates[i].group not in owners:
                predecessor[i] = None
                queue.append(i)

        def linear_ok(remove: int | None, add: int) -> bool:
            rows = [candidates[i].vector for i in selected if i != remove]
            rows.append(candidates[add].vector)
            return rank(rows) == len(rows)

        sink: int | None = None
        while queue:
            node = queue.popleft()
            if node not in chosen:
                if linear_ok(None, node):
                    sink = node
                    break
                for old in selected:
                    if old not in predecessor and linear_ok(old, node):
                        predecessor[old] = node
                        queue.append(old)
            else:
                removed_group = candidates[node].group
                for new in outside:
                    group = candidates[new].group
                    if new not in predecessor and (group == removed_group or group not in owners):
                        predecessor[new] = node
                        queue.append(new)
        if sink is None:
            return [candidates[i] for i in sorted(chosen)]
        node: int | None = sink
        while node is not None:
            if node in chosen:
                chosen.remove(node)
            else:
                chosen.add(node)
            node = predecessor[node]
        vectors = [candidates[i].vector for i in chosen]
        assert rank(vectors) == len(chosen)
        assert len({candidates[i].group for i in chosen}) == len(chosen)


@dataclass(frozen=True)
class CoreReduction:
    dimension: int
    clauses: tuple[Clause, ...]
    deficiency: int
    transversal_size: int
    core_indices: tuple[int, ...]
    core_basis: tuple[int, ...]
    core_clauses: tuple[Clause, ...]
    outside_representatives: tuple[Candidate, ...]

    @property
    def core_dimension(self) -> int:
        return len(self.core_basis)

    def project(self, point: int) -> int:
        if point < 0 or point >> self.dimension:
            raise ValueError("point outside ambient Boolean cube")
        return sum(parity(row & point) << i for i, row in enumerate(self.core_basis))

    def core_satisfied(self, core_point: int) -> bool:
        return all(clause.satisfied(core_point) for clause in self.core_clauses)

    def extend(self, core_point: int) -> int:
        """Extend every satisfying core point; no search over free bits."""
        if core_point < 0 or core_point >> self.core_dimension:
            raise ValueError("point outside core Boolean cube")
        if not self.core_satisfied(core_point):
            raise ValueError("a nonsatisfying core point cannot be extended by this section")
        equations = [(row, (core_point >> i) & 1)
                     for i, row in enumerate(self.core_basis)]
        equations += [(rep.original_vector, 1 ^ rep.constant)
                      for rep in self.outside_representatives]
        result = solve_linear(equations, self.dimension)
        assert self.project(result) == core_point
        assert all(clause.satisfied(result) for clause in self.clauses)
        return result

    def section(self, core_point: int) -> int:
        """The same affine section on all core points, without SAT checking.

        It always satisfies outside clauses, and preserves all core values.
        It is an affine map with global right inverse property project(section)=id.
        """
        if core_point < 0 or core_point >> self.core_dimension:
            raise ValueError("point outside core Boolean cube")
        equations = [(row, (core_point >> i) & 1)
                     for i, row in enumerate(self.core_basis)]
        equations += [(rep.original_vector, 1 ^ rep.constant)
                      for rep in self.outside_representatives]
        return solve_linear(equations, self.dimension)


def preprocess(clauses: Sequence[Clause], dimension: int) -> CoreReduction:
    """Return the canonical smallest maximum-deficiency core and a section."""
    clauses = tuple(clauses)
    if dimension < 0:
        raise ValueError("negative dimension")
    for clause in clauses:
        if len(clause.rows) != 2 or len(clause.constants) != 2:
            raise ValueError("each clause must have two affine forms")
        if any(row < 0 or row >> dimension for row in clause.rows):
            raise ValueError("row outside ambient dimension")
        if any(c not in (0, 1) for c in clause.constants):
            raise ValueError("constants must be Boolean")
    t = len(clauses)
    all_groups = tuple(range(t))
    full = independent_transversal(candidates_for(clauses, all_groups))
    delta = t - len(full)
    core: list[int] = []
    if delta:
        for excluded in all_groups:
            groups = [j for j in all_groups if j != excluded]
            partial = independent_transversal(candidates_for(clauses, groups))
            delta_without = t - 1 - len(partial)
            if delta_without < delta:
                core.append(excluded)
    basis = row_basis(row for j in core for row in clauses[j].rows)
    assert len(core) - len(basis) == delta
    reduced = tuple(Clause(tuple(coordinates(row, basis) for row in clauses[j].rows),
                           clauses[j].constants) for j in core)
    core_set = set(core)
    outside = tuple(j for j in all_groups if j not in core_set)
    representatives = independent_transversal(candidates_for(clauses, outside, basis))
    assert len(representatives) == len(outside)
    return CoreReduction(dimension, clauses, delta, len(full), tuple(core), basis,
                         reduced, tuple(representatives))


def restrict_affine(clauses: Sequence[Clause], offset: int, columns: Sequence[int]) -> tuple[Clause, ...]:
    """Pull clauses back along z = offset + sum_i columns[i] * u_i."""
    result = []
    for clause in clauses:
        new_rows = tuple(sum(parity(row & col) << i for i, col in enumerate(columns))
                         for row in clause.rows)
        constants = tuple(c ^ parity(row & offset)
                          for row, c in zip(clause.rows, clause.constants))
        result.append(Clause(new_rows, constants))
    return tuple(result)


def all_solutions(clauses: Sequence[Clause], dimension: int) -> list[int]:
    """Exponential reference routine for small verification instances only."""
    return [point for point in range(1 << dimension)
            if all(clause.satisfied(point) for clause in clauses)]


if __name__ == "__main__":
    # This four-clause, rank-three core is inconsistent.
    clauses = (Clause((1, 2)), Clause((1, 2), (0, 1)),
               Clause((1, 4), (1, 0)), Clause((1, 4), (1, 1)))
    core = preprocess(clauses, 3)
    print({"deficiency": core.deficiency, "core": core.core_indices,
           "core_dimension": core.core_dimension,
           "small_reference_solutions": all_solutions(core.core_clauses, core.core_dimension)})

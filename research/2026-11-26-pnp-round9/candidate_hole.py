"""Deterministic all-but-one support cover for a critical deficiency-one core.

There is no SAT oracle and no polynomial identity test in this construction.
The candidate target remains UNKNOWN unless a separate solver handles it.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from rank_core import (Candidate, Clause, coordinates, independent_transversal,
                       parity, preprocess, rank, solve_linear)


def nonzero_null_vector(rows: Sequence[int], dimension: int) -> int:
    current_rank = rank(rows)
    if current_rank == dimension:
        raise ValueError("nullspace is zero")
    for i in range(dimension):
        if rank([*rows, 1 << i]) > current_rank:
            return solve_linear([*((row, 0) for row in rows), (1 << i, 1)], dimension)
    raise AssertionError("unit vectors should span the ambient space")


@dataclass(frozen=True)
class AffineWitnessChart:
    target_normal: int
    fingerprint_constant: int
    selected_rows: tuple[int, ...]
    selected_target_rows: tuple[int, ...]
    selected_occurrences: tuple[int, ...]

    def covers(self, target: int) -> bool:
        return bool(parity(self.target_normal & target) ^ self.fingerprint_constant)

    def witness(self, target: int, dimension: int) -> int:
        if not self.covers(target):
            raise ValueError("target is outside this chart")
        return solve_linear([(row, 1 ^ parity(target_row & target))
                             for row, target_row in zip(self.selected_rows,
                                                        self.selected_target_rows)],
                            dimension)


@dataclass(frozen=True)
class CandidateHoleCover:
    clauses: tuple[Clause, ...]
    dimension: int
    quotient_dimension: int
    coefficient_columns: tuple[int, ...]
    complement_columns: tuple[int, ...]
    target_rows: tuple[int, ...]
    charts: tuple[AffineWitnessChart, ...]
    candidate: int

    def decode_constants(self, constants: int) -> tuple[int, int]:
        """Return (source translation, quotient target) for c=B*x0+N*b."""
        if constants < 0 or constants >> (2 * len(self.clauses)):
            raise ValueError("constant vector outside occurrence space")
        coeff = coordinates(constants, self.coefficient_columns + self.complement_columns)
        return coeff & ((1 << self.dimension) - 1), coeff >> self.dimension

    def canonical_values(self, source: int, target: int) -> tuple[int, ...]:
        rows = tuple(row for clause in self.clauses for row in clause.rows)
        return tuple(parity(row & source) ^ parity(target_row & target)
                     for row, target_row in zip(rows, self.target_rows))

    def witness(self, target: int) -> int | None:
        """Return an exact source point off the candidate; None means UNKNOWN."""
        if target < 0 or target >> self.quotient_dimension:
            raise ValueError("target outside quotient")
        if target == self.candidate:
            return None
        for chart in self.charts:
            if chart.covers(target):
                point = chart.witness(target, self.dimension)
                values = self.canonical_values(point, target)
                assert all(values[2*i] or values[2*i+1] for i in range(len(self.clauses)))
                return point
        raise AssertionError("full-rank chart equations must separate the candidate")

    def witness_for_constants(self, constants: int) -> int | None:
        shift, target = self.decode_constants(constants)
        point = self.witness(target)
        return None if point is None else point ^ shift


def construct_cover(clauses: Sequence[Clause], dimension: int) -> CandidateHoleCover:
    """Build t+1 charts for a t-clause minimal deficiency-one core of rank t-1.

    Clause constants are intentionally ignored: the output handles every choice
    of the 2t occurrence constants simultaneously via their quotient target.
    Preconditions are checked by polynomial matroid-intersection preprocessing.
    """
    clauses = tuple(Clause(c.rows) for c in clauses)
    t = len(clauses)
    if dimension != t - 1:
        raise ValueError("core must have t-1 effective coordinates")
    reduction = preprocess(clauses, dimension)
    if (reduction.deficiency != 1 or reduction.core_indices != tuple(range(t))
            or reduction.core_dimension != dimension):
        raise ValueError("input is not a minimal full-rank deficiency-one core")
    occurrence_rows = tuple(row for clause in clauses for row in clause.rows)
    occurrence_count = 2 * t
    b_columns = tuple(sum(((row >> j) & 1) << i
                          for i, row in enumerate(occurrence_rows))
                      for j in range(dimension))
    assert rank(b_columns) == dimension
    basis = list(b_columns)
    n_columns = []
    for i in range(occurrence_count):
        if rank([*basis, 1 << i]) > len(basis):
            basis.append(1 << i)
            n_columns.append(1 << i)
    quotient_dimension = occurrence_count - dimension
    assert len(n_columns) == quotient_dimension
    target_rows = tuple(sum(((column >> i) & 1) << j
                            for j, column in enumerate(n_columns))
                        for i in range(occurrence_count))
    charts = []
    normals = []
    while len(charts) < quotient_dimension:
        probe = nonzero_null_vector(normals, quotient_dimension)
        candidates = []
        for i, (row, target_row) in enumerate(zip(occurrence_rows, target_rows)):
            augmented = row | (parity(target_row & probe) << dimension)
            if augmented:
                candidates.append(Candidate(i // 2, augmented, row, 0, 1 << (i % 2)))
        chosen = sorted(independent_transversal(candidates), key=lambda c: c.group)
        assert len(chosen) == t
        selected_occurrences = tuple(2*c.group + (0 if c.combination == 1 else 1)
                                     for c in chosen)
        selected_rows = tuple(occurrence_rows[i] for i in selected_occurrences)
        selected_target_rows = tuple(target_rows[i] for i in selected_occurrences)
        assert rank(selected_rows) == dimension
        transposed = tuple(sum(((row >> j) & 1) << i
                               for i, row in enumerate(selected_rows))
                           for j in range(dimension))
        relation = nonzero_null_vector(transposed, t)
        target_normal = 0
        for i, row in enumerate(selected_target_rows):
            if (relation >> i) & 1:
                target_normal ^= row
        fingerprint_constant = 1 ^ parity(relation)
        assert parity(target_normal & probe) == 1
        normals.append(target_normal)
        charts.append(AffineWitnessChart(target_normal, fingerprint_constant,
                                        selected_rows, selected_target_rows,
                                        selected_occurrences))
    candidate = solve_linear([(c.target_normal, c.fingerprint_constant) for c in charts],
                             quotient_dimension)
    assert rank(normals) == quotient_dimension
    return CandidateHoleCover(clauses, dimension, quotient_dimension, b_columns,
                              tuple(n_columns), target_rows, tuple(charts), candidate)

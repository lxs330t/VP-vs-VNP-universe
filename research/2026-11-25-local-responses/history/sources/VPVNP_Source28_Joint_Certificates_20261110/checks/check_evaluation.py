#!/usr/bin/env python3
"""Exact finite checks of the shared Segre-evaluation interface.

The graph is the bipartite four-cycle with oriented edges
    (0, 1), (2, 1), (2, 3), (0, 3),
and labels are 0, 1 internally (1, 2 in the output's column descriptions).
Each edge has two independent half-edge vectors of length two.  Thus
X_e[a,b] = y_{u,e,a} y_{v,e,b}; vectors at the same vertex but different
incident edges are deliberately different.

Two candidate terminal source matrices are checked:
  * A real one-dimensional chain of proper sources, whose prefix output is
    prod_{e<3} sum_{a,b} X_e[a,b].  Its four terminal columns fail to generate
    T_C4,2.  Five sampled points produce a cofactor separation certificate.
  * The canonical fixed-order boundary sources for the first three edges.
    Boundary vertices 0 and 3 have four label assignments; summing over
    internal vertices 1 and 2 produces four source basis polynomials.
    Their 16 terminal columns generate T_C4,2 with four coefficients equal
    to one.  Seventeen sampled points retain rank 16.

All values, matrix ranks, determinants, and certificates use exact integers
or SymPy rational arithmetic.  A fixed PRNG seed makes the finite experiment
reproducible; the general randomized-rank theorem is proved separately.
These checks are not evidence of a universal source lower bound or a VP/VNP
separation.  No floating point computations are performed.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import random
from functools import reduce
from pathlib import Path
from typing import List, Sequence

import sympy as sp


EDGES = ((0, 1), (2, 1), (2, 3), (0, 3))
LABELS = range(2)
SEED = 20261110
ALPHABET = (1, 2, 3, 4, 5)
Point = List[List[List[int]]]


def sample_point(rng: random.Random) -> Point:
    """Return point[edge][endpoint][label], with all entries independent."""
    return [
        [[rng.choice(ALPHABET) for _ in LABELS] for _ in range(2)]
        for _ in EDGES
    ]


def edge_matrices(point: Point) -> List[List[List[int]]]:
    return [
        [[point[e][0][a] * point[e][1][b] for b in LABELS] for a in LABELS]
        for e in range(len(EDGES))
    ]


def target_factorized(point: Point) -> int:
    """O(k n) evaluation after the half-edge Segre substitution."""
    answer = 1
    for vertex in range(4):
        incidences = [
            (e, endpoint)
            for e, pair in enumerate(EDGES)
            for endpoint, v in enumerate(pair)
            if v == vertex
        ]
        factor = sum(
            math.prod(point[e][endpoint][a] for e, endpoint in incidences)
            for a in LABELS
        )
        answer *= factor
    return answer


def target_by_labels(x: Sequence[Sequence[Sequence[int]]]) -> int:
    """Independent, finite 2^4-vertex-assignment definition of the target."""
    return sum(
        math.prod(x[e][phi[u]][phi[v]] for e, (u, v) in enumerate(EDGES))
        for phi in itertools.product(LABELS, repeat=4)
    )


def chain_row(point: Point) -> List[int]:
    x = edge_matrices(point)
    prefix = math.prod(sum(map(sum, x[e])) for e in range(3))
    return [prefix * x[3][a][b] for a, b in itertools.product(LABELS, repeat=2)]


def canonical_boundary_basis(x: Sequence[Sequence[Sequence[int]]]) -> List[int]:
    # Boundary labels are (a,b) at vertices (0,3); internal labels are
    # (i,j) at vertices (1,2).  Edge 1 is oriented (2,1).
    return [
        sum(x[0][a][i] * x[1][j][i] * x[2][j][b] for i, j in itertools.product(LABELS, repeat=2))
        for a, b in itertools.product(LABELS, repeat=2)
    ]


def canonical_row(point: Point) -> List[int]:
    x = edge_matrices(point)
    source_values = canonical_boundary_basis(x)
    return [
        source_values[2 * a + b] * x[3][c][d]
        for a, b, c, d in itertools.product(LABELS, repeat=4)
    ]


def integer_matrix(matrix: sp.Matrix) -> List[List[int]]:
    return [[int(matrix[i, j]) for j in range(matrix.cols)] for i in range(matrix.rows)]


def check_target_oracle(points: Sequence[Point]) -> None:
    for point in points:
        assert target_factorized(point) == target_by_labels(edge_matrices(point))


def failed_chain_check(rng: random.Random) -> dict:
    for attempt in range(1, 101):
        points = [sample_point(rng) for _ in range(5)]
        matrix = sp.Matrix([chain_row(point) for point in points])
        target = sp.Matrix([target_factorized(point) for point in points])
        augmented = matrix.row_join(target)
        determinant = augmented.det()
        if determinant != 0:
            break
    else:
        raise AssertionError("Fixed-seed search failed to retain augmented rank five")

    check_target_oracle(points)
    assert matrix.rank() == 4
    assert augmented.rank() == 5
    cofactors = [
        (-1) ** i * matrix.extract([j for j in range(5) if j != i], range(4)).det()
        for i in range(5)
    ]
    gcd = reduce(math.gcd, (abs(int(value)) for value in cofactors))
    assert gcd > 0
    weights = sp.Matrix([value / gcd for value in cofactors])
    first_nonzero = next(value for value in weights if value != 0)
    if first_nonzero < 0:
        weights = -weights
    residual = weights.T * matrix
    target_value = (weights.T * target)[0]
    assert residual == sp.zeros(1, 4)
    assert target_value != 0
    assert all(value.is_Integer for value in weights)

    return {
        "candidate": "prefix product-of-sums chain; endpoint replaced by graph target",
        "proper_source_types": [[], [0], [0, 1], [0, 1, 2]],
        "proper_source_dimensions": [1, 1, 1, 1],
        "total_budget_including_target": 5,
        "proper_generation": "u_empty=1; u_prefix(i+1)=(sum_ab X_edge(i)[a,b])u_prefix(i)",
        "terminal_columns": [
            {"last_edge_labels_one_based": [a + 1, b + 1]}
            for a, b in itertools.product(LABELS, repeat=2)
        ],
        "samples": points,
        "sample_attempts": attempt,
        "matrix": integer_matrix(matrix),
        "target_values": [int(value) for value in target],
        "rank_matrix": 4,
        "rank_augmented": 5,
        "augmented_determinant": str(determinant),
        "raw_signed_cofactors": [str(value) for value in cofactors],
        "certificate_weights_primitive": [int(value) for value in weights],
        "certificate_support_size": sum(value != 0 for value in weights),
        "certificate_times_matrix": [int(value) for value in residual],
        "certificate_target_value": str(target_value),
        "oracle_equals_vertex_assignment_sum_at_all_samples": True,
        "exact_certificate_verified": True,
    }


def canonical_source_check(rng: random.Random) -> dict:
    coefficients = sp.Matrix([
        int(a == c and b == d)
        for a, b, c, d in itertools.product(LABELS, repeat=4)
    ])
    for attempt in range(1, 101):
        points = [sample_point(rng) for _ in range(17)]
        matrix = sp.Matrix([canonical_row(point) for point in points])
        if matrix.rank() == 16:
            break
    else:
        raise AssertionError("Fixed-seed search failed to retain canonical rank sixteen")

    target = sp.Matrix([target_factorized(point) for point in points])
    augmented = matrix.row_join(target)
    check_target_oracle(points)
    residual = matrix * coefficients - target
    assert residual == sp.zeros(17, 1)
    assert augmented.rank() == 16

    # This independent formal identity is small: 16 vertex assignments in
    # 16 indeterminates.  It checks that the canonical coefficients are a
    # polynomial identity, not merely a fit at the sampled points.
    formal_entries = sp.symbols("x0:16")
    formal_x = [
        [[formal_entries[4 * e + 2 * a + b] for b in LABELS] for a in LABELS]
        for e in range(4)
    ]
    formal_sources = canonical_boundary_basis(formal_x)
    formal_canonical = sum(
        formal_sources[2 * a + b] * formal_x[3][a][b]
        for a, b in itertools.product(LABELS, repeat=2)
    )
    formal_target = target_by_labels(formal_x)
    assert sp.expand(formal_canonical - formal_target) == 0

    return {
        "candidate": "canonical fixed-order prefix boundary-label sources",
        "prefix_edges": [0, 1, 2],
        "boundary_vertices": [0, 3],
        "internal_vertices": [1, 2],
        "terminal_source_dimension": 4,
        "terminal_columns": [
            {"boundary_labels_one_based": [a + 1, b + 1],
             "last_edge_labels_one_based": [c + 1, d + 1]}
            for a, b, c, d in itertools.product(LABELS, repeat=4)
        ],
        "canonical_generation_coefficients": [int(value) for value in coefficients],
        "samples": points,
        "sample_attempts": attempt,
        "matrix": integer_matrix(matrix),
        "target_values": [int(value) for value in target],
        "rank_matrix": 16,
        "rank_augmented": 16,
        "generation_residual": [int(value) for value in residual],
        "oracle_equals_vertex_assignment_sum_at_all_samples": True,
        "formal_canonical_identity_verified_by_expansion": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).resolve().parents[1] / "results" / "evaluation_check.json",
    )
    args = parser.parse_args()
    rng = random.Random(SEED)
    result = {
        "scope": "Finite exact C4,n=2 checks; not a universal lower bound or a separation proof.",
        "arithmetic": "Python integers and SymPy exact integer/rational linear algebra; no floats",
        "seed": SEED,
        "sampling_alphabet": list(ALPHABET),
        "point_encoding": "samples[t][edge_index][endpoint_index][label_index], all zero-based",
        "graph_edges": [list(edge) for edge in EDGES],
        "graph_bipartition": [[0, 2], [1, 3]],
        "n": 2,
        "k": 4,
        "N": 4,
        "failed_chain": failed_chain_check(rng),
        "canonical_source": canonical_source_check(rng),
        "passed": True,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "passed": True,
        "failed_chain_ranks": [4, 5],
        "failed_chain_certificate_value": result["failed_chain"]["certificate_target_value"],
        "canonical_ranks": [16, 16],
        "output": str(args.output),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

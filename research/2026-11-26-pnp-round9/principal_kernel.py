"""Exact small-instance audit of principal-kernel reductions.

Only triangular_span_generators is a polynomial decision subroutine.
The general complementarity enumeration is expressly a finite verifier.
"""

import json
import random
from pathlib import Path

from rank_core import parity, rank, row_basis, solve_linear


def matvec(rows, vector):
    return sum(parity(row & vector) << i for i, row in enumerate(rows))


def complementary_points(rows):
    return [x for x in range(1 << len(rows)) if x & matvec(rows, x) == 0]


def principal(rows, indices):
    return tuple(sum(((rows[i] >> j) & 1) << k for k, j in enumerate(indices))
                 for i in indices)


def det(rows):
    return int(rank(rows) == len(rows))


def pivot(rows, pivot_indices, target):
    """Principal pivot transform, including the induced target functional."""
    n = len(rows)
    selected = set(pivot_indices)
    assert det(principal(rows, tuple(sorted(selected)))) == 1
    transform = tuple(rows[i] if i in selected else 1 << i for i in range(n))
    swapped_output = tuple(1 << i if i in selected else rows[i] for i in range(n))
    inverse_columns = [solve_linear([(row, int(i == j)) for i, row in enumerate(transform)], n)
                       for j in range(n)]
    new_rows = tuple(sum(parity(row & column) << j for j, column in enumerate(inverse_columns))
                     for row in swapped_output)
    new_target = sum(parity(target & column) << j for j, column in enumerate(inverse_columns))
    return new_rows, new_target, transform


def triangular_span_generators(rows):
    """Actual complementary vectors spanning K(A), for upper triangular A."""
    n = len(rows)
    if any(row & ((1 << i)-1) for i, row in enumerate(rows)):
        raise ValueError("matrix must be upper triangular")
    generators = []
    for i in range(n-1, -1, -1):
        if not ((rows[i] >> i) & 1):
            generators.append(1 << i)
        else:
            witness = next((v for v in generators if parity(rows[i] & v)), None)
            if witness is not None:
                generators.append((1 << i) ^ witness)
    assert all(x & matvec(rows, x) == 0 for x in generators)
    assert rank(generators) == len(generators)
    return generators


def verify_matrix(rows, counters):
    n = len(rows)
    points = complementary_points(rows)
    for target in range(1 << n):
        witnesses = [x for x in points if parity(target & x)]
        # Rank-one update support-inclusion characterization, including mask.
        bad_minor = False
        for mask in range(1, 1 << n):
            indices = tuple(i for i in range(n) if (mask >> i) & 1)
            block = principal(rows, indices)
            if det(block):
                continue
            for i in indices:
                modified = list(rows)
                modified[i] ^= target
                if det(principal(modified, indices)):
                    bad_minor = True
        assert bad_minor == bool(witnesses)
        if witnesses:
            witness = min(witnesses, key=int.bit_count)
            support = tuple(i for i in range(n) if (witness >> i) & 1)
            assert rank(principal(rows, support)) == len(support)-1
            endpoint = next(i for i in support
                            if det(principal(rows, tuple(j for j in support if j != i))))
            pivot_set = tuple(j for j in support if j != endpoint)
            new_rows, new_target, transform = pivot(rows, pivot_set, target)
            assert not ((new_rows[endpoint] >> endpoint) & 1)
            assert (new_target >> endpoint) & 1
            assert matvec(transform, witness) == 1 << endpoint
            assert {matvec(transform, x) for x in points} == set(complementary_points(new_rows))
            for x in points:
                assert parity(target & x) == parity(new_target & matvec(transform, x))
            counters["minimal_witness_pivot_checks"] += 1
        counters["target_checks"] += 1
    if not any(row & ((1 << i)-1) for i, row in enumerate(rows)):
        generators = triangular_span_generators(rows)
        assert rank(generators) == rank(points)
        assert rank([*generators, *points]) == rank(generators)
        counters["triangular_matrices"] += 1


def main():
    counters = {"target_checks": 0, "minimal_witness_pivot_checks": 0,
                "triangular_matrices": 0, "matrices": 0}
    for n in range(1, 4):
        for bits in range(1 << (n*n)):
            rows = tuple((bits >> (i*n)) & ((1 << n)-1) for i in range(n))
            verify_matrix(rows, counters)
            counters["matrices"] += 1
    rng = random.Random(261126919)
    for _ in range(100):
        rows = tuple(rng.randrange(16) for _ in range(4))
        verify_matrix(rows, counters)
        counters["matrices"] += 1

    a, b, e = (0, 3), (0, 2), 2
    for mask in range(4):
        indices = tuple(i for i in range(2) if (mask >> i) & 1)
        assert det(principal(a, indices)) == det(principal(b, indices))
    assert any(parity(e & x) for x in complementary_points(a))
    assert not any(parity(e & x) for x in complementary_points(b))

    output = {"status": "PASS", "checks": counters,
              "pme_does_not_determine_target_answer": {
                  "A_rows": a, "B_rows": b, "target": e,
                  "K_A": complementary_points(a), "K_B": complementary_points(b)},
              "limits": ["General checks enumerate exponentially many principal subsets/points.",
                         "No polynomial principal-minor-equivalence reduction is established.",
                         "Triangular algorithm is polynomial and outputs actual generators."]}
    Path(__file__).with_name("principal_kernel_results.json").write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()

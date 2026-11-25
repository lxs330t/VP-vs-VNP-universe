"""Exact certificate checks for the <=3-group block partition construction.

All matrices have integer entries. Full rank modulo the displayed prime proves
the same full rank over Q (and hence C). Finite checks complement the proof.
"""
from itertools import combinations, product
from functools import lru_cache
from random import Random
import json


def rank_mod_prime(matrix, prime):
    rows = [[value % prime for value in row] for row in matrix]
    pivot_row = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next(
            (r for r in range(pivot_row, len(rows)) if rows[r][column]), None
        )
        if pivot is None:
            continue
        rows[pivot], rows[pivot_row] = rows[pivot_row], rows[pivot]
        inverse = pow(rows[pivot_row][column], prime - 2, prime)
        rows[pivot_row] = [(a * inverse) % prime for a in rows[pivot_row]]
        for r in range(pivot_row + 1, len(rows)):
            scale = rows[r][column]
            if scale:
                rows[r] = [
                    (a - scale * b) % prime
                    for a, b in zip(rows[r], rows[pivot_row])
                ]
        pivot_row += 1
    return pivot_row


def main():
    k, n = 4, 2
    dimension = n * n
    prime = 2147483647
    rng = Random(20261109)
    tensors = {}
    for size in range(1, 4):
        for block in combinations(range(k), size):
            tensors[block] = {
                labels: rng.randrange(1, 10001)
                for labels in product(range(dimension), repeat=size)
            }

    @lru_cache(None)
    def value(groups, labels):
        if not groups:
            return 1
        first, *rest = groups
        by_group = dict(zip(groups, labels))
        result = 0
        for tail_size in range(min(2, len(rest)) + 1):
            for tail in combinations(rest, tail_size):
                block = (first,) + tail
                remaining = tuple(i for i in groups if i not in block)
                result += tensors[block][tuple(by_group[i] for i in block)] * value(
                    remaining, tuple(by_group[i] for i in remaining)
                )
        return result

    coefficients = {
        half_labels: value(
            tuple(range(k)),
            tuple(n * half_labels[2 * i] + half_labels[2 * i + 1] for i in range(k)),
        )
        for half_labels in product(range(n), repeat=2 * k)
    }
    assert all(v > 0 for v in coefficients.values())
    tested = 0
    nontrivial = 0
    for restriction in product(range(-1, n), repeat=2 * k):
        free_halves = [h for h in range(2 * k) if restriction[h] == -1]
        for group_cut in range(1 << k):
            left = [h for h in free_halves if (group_cut >> (h // 2)) & 1]
            right = [h for h in free_halves if h not in left]
            expected = n ** min(len(left), len(right))
            tested += 1
            if expected == 1:
                # All coefficients are strictly positive; these ranks are 1.
                continue
            if len(left) > len(right):
                left, right = right, left
            matrix = []
            for ll in product(range(n), repeat=len(left)):
                row = []
                for rr in product(range(n), repeat=len(right)):
                    labels = list(restriction)
                    for h, a in zip(left, ll):
                        labels[h] = a
                    for h, a in zip(right, rr):
                        labels[h] = a
                    row.append(coefficients[tuple(labels)])
                matrix.append(row)
            actual = rank_mod_prime(matrix, prime)
            assert actual == expected, (restriction, group_cut, actual, expected)
            nontrivial += 1
    assert tested == (n + 1) ** (2 * k) * 2**k
    state_bound = 2**k + dimension * (2 ** (k - 2) * (k*k - 3*k + 4) - 1)
    print(json.dumps({
        "k": k,
        "halfedge_dimension": n,
        "group_dimension": dimension,
        "restriction_cut_events": tested,
        "nontrivial_matrix_checks": nontrivial,
        "full_rank_prime": prime,
        "all_maximal_rank_over_C": True,
        "state_bound": state_bound,
        "coefficient_seed": 20261109,
    }, indent=2))


if __name__ == "__main__":
    main()

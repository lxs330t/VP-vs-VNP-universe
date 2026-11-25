"""Exact finite checks for the monomer--dimer rank-profile obstruction.

Uses only Python's standard library.  These checks do not replace the proofs.
"""
from fractions import Fraction
from itertools import combinations, product
from math import prod
import json


def matchings(vertices):
    if not vertices:
        yield (), ()
        return
    first, *rest = vertices
    for pairs, singles in matchings(rest):
        yield pairs, (first,) + singles
    for other in rest:
        remaining = [v for v in rest if v != other]
        for pairs, singles in matchings(remaining):
            yield ((first, other),) + pairs, singles


def rational_rank(matrix):
    rows = [[Fraction(x) for x in row] for row in matrix]
    pivot_row = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next(
            (r for r in range(pivot_row, len(rows)) if rows[r][column]),
            None,
        )
        if pivot is None:
            continue
        rows[pivot], rows[pivot_row] = rows[pivot_row], rows[pivot]
        value = rows[pivot_row][column]
        rows[pivot_row] = [entry / value for entry in rows[pivot_row]]
        for r in range(len(rows)):
            if r != pivot_row and rows[r][column]:
                value = rows[r][column]
                rows[r] = [
                    a - value * b for a, b in zip(rows[r], rows[pivot_row])
                ]
        pivot_row += 1
    return pivot_row


def main():
    k, dimension = 4, 2
    pair_weights = dict(
        zip(combinations(range(k), 2), [2, 3, 5, 7, 11, 13])
    )
    singleton_weights = [17, 19, 23, 29]
    all_matchings = list(matchings(list(range(k))))
    coefficients = {}
    for labels in product(range(dimension), repeat=k):
        coefficients[labels] = sum(
            prod(pair_weights[tuple(sorted(pair))] for pair in pairs)
            * prod(singleton_weights[i] for i in singles)
            for pairs, singles in all_matchings
            if all(labels[i] == labels[j] for i, j in pairs)
        )
    tested = 0
    for restriction in product(range(-1, dimension), repeat=k):
        free = [i for i in range(k) if restriction[i] == -1]
        for mask in range(1 << len(free)):
            left = [e for j, e in enumerate(free) if (mask >> j) & 1]
            right = [e for e in free if e not in left]
            matrix = []
            for left_labels in product(range(dimension), repeat=len(left)):
                row = []
                for right_labels in product(range(dimension), repeat=len(right)):
                    labels = list(restriction)
                    for e, label in zip(left, left_labels):
                        labels[e] = label
                    for e, label in zip(right, right_labels):
                        labels[e] = label
                    row.append(coefficients[tuple(labels)])
                matrix.append(row)
            actual = rational_rank(matrix)
            expected = dimension ** min(len(left), len(right))
            assert actual == expected, (restriction, left, actual, expected)
            tested += 1
    assert tested == (dimension + 2) ** k
    state_bound = 2**k + dimension * ((k - 2) * 2 ** (k - 1) + 1)
    print(json.dumps({
        "k": k,
        "group_dimension": dimension,
        "restriction_cut_events": tested,
        "all_maximal_rank": True,
        "state_bound": state_bound,
    }, indent=2))


if __name__ == "__main__":
    main()

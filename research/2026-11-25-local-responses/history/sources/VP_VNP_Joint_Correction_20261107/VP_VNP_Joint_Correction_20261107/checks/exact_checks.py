"""Finite exact checks of the graph-cut formulas, not a general proof."""
from itertools import product
import json
from pathlib import Path

import sympy as sp


def cut_boundary(edges, cut):
    vertices = set(v for edge in edges for v in edge)
    return sorted(v for v in vertices
                  if any(v in edges[i] for i in cut)
                  and any(v in edges[i] for i in range(len(edges)) if i not in cut))


def flatten_graph(edges, cut, n=2):
    cut = sorted(cut)
    other = sorted(set(range(len(edges))) - set(cut))
    vertices = sorted(set(v for edge in edges for v in edge))
    out = sp.zeros(n ** (2 * len(cut)), n ** (2 * len(other)))

    def index(phi, positions):
        value = 0
        for i in positions:
            a, b = edges[i]
            value = n * n * value + n * phi[a] + phi[b]
        return value

    for assignment in product(range(n), repeat=len(vertices)):
        phi = dict(zip(vertices, assignment))
        out[index(phi, cut), index(phi, other)] += 1
    return out


def main():
    cycle = [(i, (i + 1) % 6) for i in range(6)]
    path = [(i, i + 1) for i in range(6)]
    cases = [
        ("C6_prefix", cycle, {0, 1, 2}),
        ("C6_four_boundary", cycle, {0, 2, 3}),
        ("C6_six_boundary", cycle, {0, 2, 4}),
        ("P7_prefix", path, {0, 1, 2}),
        ("P7_three_boundary", path, {0, 2, 3}),
        ("P7_five_boundary", path, {0, 2, 4}),
    ]
    results = []
    for name, edges, cut in cases:
        matrix = flatten_graph(edges, cut)
        boundary = cut_boundary(edges, cut)
        actual = matrix.rank()
        expected = 2 ** len(boundary)
        assert actual == expected
        results.append(dict(name=name, cut=sorted(cut), boundary=boundary,
                            matrix_shape=list(matrix.shape), rank=actual,
                            expected_rank=expected))

    # Two-boundary same-cut merging obstruction, labels are 0 and 1.
    a = sp.eye(4)[:, 0]           # (0, 0)
    b1 = sp.eye(4)[:, 1]          # (0, 1)
    b2 = sp.eye(4)[:, 2]          # (1, 0)
    g1, g2 = a * b1.T, a * b2.T

    def is_consistent(matrix, coordinate):
        for row, col in product(range(4), repeat=2):
            row_labels, col_labels = divmod(row, 2), divmod(col, 2)
            if row_labels[coordinate] != col_labels[coordinate] and matrix[row, col] != 0:
                return False
        return True

    assert (g1.rank(), g2.rank(), (g1 + g2).rank()) == (1, 1, 1)
    assert is_consistent(g1, 0) and not is_consistent(g1, 1)
    assert is_consistent(g2, 1) and not is_consistent(g2, 0)
    assert not is_consistent(g1 + g2, 0) and not is_consistent(g1 + g2, 1)
    results.append(dict(name="two_boundary_merge", individual_ranks=[1, 1],
                        sum_rank=1, sum_consistent_u=False, sum_consistent_v=False))

    result = {"field": "rational exact", "n": 2, "checks": results,
              "scope": "Finite checks of formulas only; no expander lower bound is tested or implied."}
    target = Path(__file__).with_name("exact_checks.json")
    target.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

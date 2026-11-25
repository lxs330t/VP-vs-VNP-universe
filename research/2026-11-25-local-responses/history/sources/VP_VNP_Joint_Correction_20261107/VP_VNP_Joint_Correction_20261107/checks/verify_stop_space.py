"""Exact checks of the new three-star stopping-space obstruction.

Small symbolic tests supplement, but do not replace, the proof in
stop_space_obstruction.md.  All arithmetic is over Q.
"""

from dataclasses import dataclass
from collections import defaultdict
from itertools import product
import json
import sympy as sp


@dataclass
class Node:
    groups: frozenset
    coeffs: dict


class DAG:
    def __init__(self):
        self.operations = 0

    def var(self, group, label):
        key = [0, 0, 0]
        key[group] = label
        return Node(frozenset([group]), {tuple(key): 1})

    def const(self, scalar):
        return Node(frozenset(), {(0, 0, 0): scalar})

    def add(self, p, q):
        assert p.groups == q.groups
        self.operations += 1
        d = defaultdict(int, p.coeffs)
        for m, c in q.coeffs.items():
            d[m] += c
        return Node(p.groups, {m: c for m, c in d.items() if c})

    def mul(self, p, q):
        assert not p.groups & q.groups
        self.operations += 1
        d = defaultdict(int)
        for a, c in p.coeffs.items():
            for b, e in q.coeffs.items():
                assert all(not (x and y) for x, y in zip(a, b))
                d[tuple(x or y for x, y in zip(a, b))] += c * e
        return Node(p.groups | q.groups, {m: c for m, c in d.items() if c})

    def sum(self, nodes):
        nodes = list(nodes)
        assert nodes
        out = nodes[0]
        for node in nodes[1:]:
            out = self.add(out, node)
        return out


def subtract(p, q):
    d = defaultdict(int, p)
    for m, c in q.items():
        d[m] -= c
    return {m: c for m, c in d.items() if c}


def flat(poly, side, n):
    other = [i for i in range(3) if i not in side]
    rows = list(product(range(1, n + 1), repeat=len(side)))
    cols = list(product(range(1, n + 1), repeat=len(other)))
    result = sp.zeros(len(rows), len(cols))
    rmap, cmap = {x: i for i, x in enumerate(rows)}, {x: i for i, x in enumerate(cols)}
    for monomial, coefficient in poly.items():
        r = tuple(monomial[i] for i in side)
        c = tuple(monomial[i] for i in other)
        result[rmap[r], cmap[c]] = coefficient
    return result


def check(n):
    dag = DAG()
    x, y, z = [[dag.var(i, j) for j in range(1, n + 1)] for i in range(3)]
    minus_x = dag.mul(dag.const(-1), x[0])
    minus_y = dag.mul(dag.const(-1), y[0])
    a = [dag.mul(dag.add(x[j], minus_x), y[j]) for j in range(1, n)]
    b = [dag.mul(dag.add(y[j], minus_y), z[j]) for j in range(1, n)]
    b_gate = dag.sum(b)
    c_gate = dag.mul(x[0], dag.sum(z))
    f_xy = dag.sum(dag.mul(a[j - 1], z[j]) for j in range(1, n))
    f_yz = dag.mul(x[0], b_gate)
    f_xz = dag.mul(y[0], c_gate)
    output = dag.sum([f_xy, f_yz, f_xz])
    target = {(j, j, j): 1 for j in range(1, n + 1)}
    assert output.coeffs == target
    assert dag.operations == 8 * n - 3

    f = [f_xy.coeffs, f_yz.coeffs, f_xz.coeffs]
    sides = [(0, 1), (1, 2), (0, 2)]
    front_ranks = [flat(p, s, n).rank() for p, s in zip(f, sides)]
    assert front_ranks == [n - 1, 1, 1]

    g = [{(j, j, j): 1 for j in range(2, n + 1)}, {(1, 1, 1): 1}, {}]
    e = [subtract(p, q) for p, q in zip(f, g)]
    eranks = [flat(p, s, n).rank() for p, s in zip(e, sides)]
    assert eranks == [n - 1, 1, 1]
    esum = defaultdict(int)
    for p in e:
        for monomial, coefficient in p.items():
            esum[monomial] += coefficient
    assert not any(esum.values())

    # All available A_xy directions have independent illegal coordinates.
    bad_matrix = sp.Matrix([[node.coeffs.get((1, j, 0), 0)
                             for node in a] for j in range(2, n + 1)])
    assert bad_matrix == -sp.eye(n - 1)
    assert b_gate.coeffs[(0, 1, 2)] == -1
    assert c_gate.coeffs[(1, 0, 2)] == 1

    # Forced illegal identity minor in *every* allowable correction E_xy.
    forced = sp.Matrix([[f_xy.coeffs.get((1, j, ell), 0)
                         for ell in range(2, n + 1)] for j in range(2, n + 1)])
    assert forced == -sp.eye(n - 1)
    assert f_yz.coeffs[(1, 1, 2)] == -1
    assert f_xz.coeffs[(1, 1, 2)] == 1

    return {"n": n, "internal_gates": dag.operations,
            "frontier_ranks": front_ranks,
            "optimal_correction_ranks": eranks,
            "optimal_correction_sum": sum(eranks),
            "frozen_stop_spaces_have_zero_legal_part": True}


if __name__ == "__main__":
    print(json.dumps([check(n) for n in range(2, 7)], indent=2))

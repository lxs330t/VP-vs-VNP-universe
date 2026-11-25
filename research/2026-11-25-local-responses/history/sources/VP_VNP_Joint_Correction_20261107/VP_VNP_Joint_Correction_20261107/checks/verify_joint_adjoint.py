"""Exact finite audit of the newly used all-path adjoints.

These tests use rational coefficient dictionaries and a tracked, shared DAG.
They check the derivative identities against coefficient differentiation;
they do not prove the unproved expander source-space inclusion.
"""

from collections import defaultdict
from itertools import product
import json
import sympy as sp


def plus(p, q):
    r = defaultdict(int, p)
    for a, c in q.items():
        r[a] += c
    return {a: c for a, c in r.items() if c}


def times(p, q):
    r = defaultdict(int)
    for a, c in p.items():
        for b, d in q.items():
            assert all(not (x and y) for x, y in zip(a, b))
            r[tuple(x or y for x, y in zip(a, b))] += c * d
    return {a: c for a, c in r.items() if c}


class DAG:
    def __init__(self):
        self.nodes = []

    def input(self, group, label):
        a = [0, 0, 0]
        a[group] = label
        self.nodes.append(('input', (), frozenset([group]), {tuple(a): 1}))
        return len(self.nodes) - 1

    def const(self, value):
        self.nodes.append(('const', (), frozenset(), {(0, 0, 0): value}))
        return len(self.nodes) - 1

    def binary(self, op, u, v):
        gu, gv = self.nodes[u][2], self.nodes[v][2]
        pu, pv = self.nodes[u][3], self.nodes[v][3]
        if op == '+':
            assert gu == gv
            groups, p = gu, plus(pu, pv)
        else:
            assert not gu & gv
            groups, p = gu | gv, times(pu, pv)
        self.nodes.append((op, (u, v), groups, p))
        return len(self.nodes) - 1

    def sum(self, nodes):
        out = nodes[0]
        for v in nodes[1:]:
            out = self.binary('+', out, v)
        return out

    def reverse(self, root):
        adj = [{} for _ in self.nodes]
        adj[root] = {(0, 0, 0): 1}
        for i in range(root, -1, -1):
            op, inputs, groups, p = self.nodes[i]
            if not adj[i] or not inputs:
                continue
            u, v = inputs
            if op == '+':
                du = dv = adj[i]
            else:
                du = times(adj[i], self.nodes[v][3])
                dv = times(adj[i], self.nodes[u][3])
            adj[u] = plus(adj[u], du)
            adj[v] = plus(adj[v], dv)
        for i, p in enumerate(adj):
            for a in p:
                groups = frozenset(j for j, label in enumerate(a) if label)
                assert groups == self.nodes[root][2] - self.nodes[i][2]
        return adj


def run(n):
    c = DAG()
    x, y, z = [[c.input(g, a) for a in range(1, n + 1)] for g in range(3)]
    minus = c.const(-1)
    nx = c.binary('*', minus, x[0])
    ny = c.binary('*', minus, y[0])
    aa = [c.binary('*', c.binary('+', x[j], nx), y[j]) for j in range(1, n)]
    bb = [c.binary('*', c.binary('+', y[j], ny), z[j]) for j in range(1, n)]
    b = c.sum(bb)
    cc = c.binary('*', x[0], c.sum(z))
    fxy = c.sum([c.binary('*', aa[j-1], z[j]) for j in range(1, n)])
    fyz = c.binary('*', x[0], b)
    fxz = c.binary('*', y[0], cc)
    root = c.sum([fxy, fyz, fxz])
    assert c.nodes[root][3] == {(j, j, j): 1 for j in range(1, n + 1)}
    adj = c.reverse(root)
    for j, zz in enumerate(z, 1):
        assert adj[zz] == {(j, j, 0): 1}
    pair_count = 0
    for u in range(len(c.nodes)):
        q = c.reverse(u)
        for group, leaves in enumerate([x, y, z]):
            for label, v in enumerate(leaves, 1):
                expected = {}
                for monomial, coeff in c.nodes[u][3].items():
                    if monomial[group] == label:
                        key = list(monomial)
                        key[group] = 0
                        expected[tuple(key)] = coeff
                assert q[v] == expected
        pair_count += sum(bool(p) for p in q)
    # Pure xy directions belong to the actual gate-pair source span (d = 1).
    rows = list(product(range(1, n+1), repeat=2))
    source_vectors = []
    for u in range(len(c.nodes)):
        for p in c.reverse(u):
            if p and all(a and b and not zz for a, b, zz in p):
                source_vectors.append([p.get((a, b, 0), 0) for a, b in rows])
    mat = sp.Matrix.hstack(*[sp.Matrix(v) for v in source_vectors])
    rk = mat.rank()
    for j in range(1, n+1):
        e = sp.Matrix([int(a == j and b == j) for a, b in rows])
        assert mat.row_join(e).rank() == rk
    return dict(n=n, total_nodes=len(c.nodes), nonzero_pair_sources=pair_count,
                all_pair_input_derivatives_verified=True,
                adjoint_pure_xy_sources_at_d1=True, xy_source_dimension=rk)


if __name__ == '__main__':
    print(json.dumps([run(n) for n in [2, 3, 4]], indent=2))

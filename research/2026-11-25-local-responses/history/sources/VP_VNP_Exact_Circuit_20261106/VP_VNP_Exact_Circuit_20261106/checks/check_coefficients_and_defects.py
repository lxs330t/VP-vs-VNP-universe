"""Finite exact checks accompanying, not replacing, proofs in exact_constraints.md.

All coefficients are Python integers or Fractions.  No numerical tolerances.
Run: python exact_checks.py > exact_checks.json
"""

from collections import Counter
from fractions import Fraction
from itertools import product
import json


def clean(p):
    return {m: c for m, c in p.items() if c}


def add(p, q, scale=1):
    out = Counter(p)
    for m, c in q.items():
        out[m] += scale * c
    return clean(out)


def mul(p, q):
    out = Counter()
    for a, x in p.items():
        for b, y in q.items():
            out[tuple(sorted(a + b))] += x * y
    return clean(out)


class Graph:
    def __init__(self, edges, n):
        self.edges = edges
        self.n = n
        self.k = len(edges)
        self.vertices = sorted({v for edge in edges for v in edge})
        self.left = sorted({u for u, v in edges})
        self.right = sorted({v for u, v in edges})
        self.inc = {v: [i for i, edge in enumerate(edges) if v in edge]
                    for v in self.vertices}
        self.ref = {v: es[0] for v, es in self.inc.items()}
        self.variables = [(e, a, b) for e in range(self.k)
                          for a in range(n) for b in range(n)]
        self.ids = {var: i for i, var in enumerate(self.variables)}
        self.ward_pairs = [(v, e) for v in self.vertices
                           for e in self.inc[v] if e != self.ref[v]]

    def label(self, var, v):
        e, a, b = self.variables[var]
        u, w = self.edges[e]
        return a if v == u else b if v == w else None

    def full_monomials(self):
        for ab in product(range(self.n * self.n), repeat=self.k):
            yield tuple(self.ids[(e, t // self.n, t % self.n)]
                        for e, t in enumerate(ab))

    def consistent(self, m, vertices=None):
        vertices = self.vertices if vertices is None else vertices
        return all(len({self.label(x, v) for x in m
                        if self.variables[x][0] in self.inc[v]}) <= 1
                   for v in vertices)

    def projector(self, p):
        return {m: c for m, c in p.items() if self.consistent(m)}

    def target(self):
        return {m: 1 for m in self.full_monomials() if self.consistent(m)}

    def all_poly(self):
        return {m: 1 for m in self.full_monomials()}

    def one_poly(self):
        return {tuple(self.ids[(e, a, a)] for e in range(self.k)): 1
                for a in range(self.n)}

    def ward_weight(self, m, v, e, a):
        return sum((1 if self.variables[x][0] == e else -1)
                   for x in m
                   if self.variables[x][0] in (e, self.ref[v])
                   and self.label(x, v) == a)

    def ward(self, p, v, e, a):
        return clean({m: c * self.ward_weight(m, v, e, a)
                      for m, c in p.items()})

    def cyclic(self, p, v):
        out = Counter()
        for m, c in p.items():
            transformed = []
            for x in m:
                e, a, b = self.variables[x]
                u, w = self.edges[e]
                if v == u:
                    a = (a + 1) % self.n
                if v == w:
                    b = (b + 1) % self.n
                transformed.append(self.ids[(e, a, b)])
            out[tuple(sorted(transformed))] += c
        return clean(out)

    def group_euler_residual(self, p, e):
        return clean({m: c * (sum(self.variables[x][0] == e for x in m) - 1)
                      for m, c in p.items()})

    def anchor(self, p):
        return sum(c for m, c in p.items()
                   if all(self.variables[x][1:] == (0, 0) for x in m))

    def checks(self, p):
        return {
            "group_euler": all(not self.group_euler_residual(p, e)
                               for e in range(self.k)),
            "single_label_ward": all(not self.ward(p, v, e, 0)
                                     for v, e in self.ward_pairs),
            "all_label_ward": all(not self.ward(p, v, e, a)
                                  for v, e in self.ward_pairs
                                  for a in range(self.n)),
            "cyclic": all(self.cyclic(p, v) == p for v in self.vertices),
            "anchor": self.anchor(p) == 1,
        }

    def defect(self, a, b):
        ab = mul(a, b)
        return add(ab, self.projector(ab), -1)


def kernel_dimension_for_sm(graph):
    """Permutation orbit constraints + diagonal Ward constraints, no floats."""
    monomials = list(graph.full_monomials())
    parent = {m: m for m in monomials}

    def find(m):
        while parent[m] != m:
            parent[m] = parent[parent[m]]
            m = parent[m]
        return m

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[a] = b

    for m in monomials:
        for v in graph.vertices:
            shifted = next(iter(graph.cyclic({m: 1}, v)))
            union(m, shifted)
    orbits = {find(m) for m in monomials}
    killed = {find(m) for m in monomials
              if any(graph.ward_weight(m, v, e, 0)
                     for v, e in graph.ward_pairs)}
    return {"ambient_dimension": len(monomials),
            "cyclic_orbits": len(orbits),
            "ward_killed_orbits": len(killed),
            "kernel_dimension": len(orbits - killed)}


def projection_spectrum(graph):
    counts = Counter()
    q = len(graph.ward_pairs)
    for m in graph.full_monomials():
        failures = sum(graph.label(m[e], v) != graph.label(m[graph.ref[v]], v)
                       for v, e in graph.ward_pairs)
        eigenvalue = sum(graph.ward_weight(m, v, e, a) ** 2
                        for v, e in graph.ward_pairs for a in range(graph.n))
        assert eigenvalue == 2 * failures
        projection = Fraction(1)
        for j in range(1, q + 1):
            projection *= 1 - Fraction(eigenvalue, 2 * j)
        assert projection == int(graph.consistent(m))
        counts[eigenvalue] += 1
    return dict(sorted(counts.items()))


def defect_dag_check(graph):
    """A reused DAG with exact cancellation, checking D1--D4 by integers."""
    # Gates are tuples (kind, child1, child2), or ('input', polynomial).
    nodes = []

    def inp(p):
        nodes.append(("input", p))
        return len(nodes) - 1

    def gate(kind, a, b):
        nodes.append((kind, a, b))
        return len(nodes) - 1

    variable_nodes = {x: inp({(x,): 1}) for x in range(len(graph.variables))}

    def sum_nodes(items):
        value = items[0]
        for item in items[1:]:
            value = gate("add", value, item)
        return value

    def product_nodes(items):
        value = items[0]
        for item in items[1:]:
            value = gate("mul", value, item)
        return value

    edge_sums = [sum_nodes([variable_nodes[graph.ids[(e, a, b)]]
                           for a in range(graph.n) for b in range(graph.n)])
                 for e in range(graph.k)]
    first = gate("mul", edge_sums[0], edge_sums[1])
    second = gate("mul", edge_sums[2], edge_sums[3])
    cheap_full = gate("mul", first, second)
    other_first = gate("mul", edge_sums[0], edge_sums[2])
    other_second = gate("mul", edge_sums[1], edge_sums[3])
    other_full = gate("mul", other_first, other_second)
    neg = inp({(): -1})
    negative_full = gate("mul", neg, other_full)
    cancel = gate("add", cheap_full, negative_full)
    target_node = sum_nodes([product_nodes([variable_nodes[x] for x in m])
                             for m in graph.target()])
    out = gate("add", cancel, target_node)
    f, c, errors, defects, supports = [], [], [], {}, []
    for i, node in enumerate(nodes):
        if node[0] == "input":
            fi = node[1]
            support = {graph.variables[x][0] for x in next(iter(fi))}
        elif node[0] == "add":
            assert supports[node[1]] == supports[node[2]]
            support = supports[node[1]]
            fi = add(f[node[1]], f[node[2]])
        else:
            assert not supports[node[1]] & supports[node[2]]
            support = supports[node[1]] | supports[node[2]]
            fi = mul(f[node[1]], f[node[2]])
        supports.append(support)
        assert all(len(m) == len(support)
                   and {graph.variables[x][0] for x in m} == support for m in fi)
        ci = graph.projector(fi)
        ei = add(fi, ci, -1)
        f.append(fi)
        c.append(ci)
        errors.append(ei)
        if node[0] == "input":
            assert not ei
        elif node[0] == "mul":
            a, b = node[1:]
            dg = add(mul(c[a], c[b]), ci, -1)
            defects[i] = dg
            rhs = add(add(mul(errors[a], f[b]), mul(c[a], errors[b])), dg)
            assert rhs == ei
    contexts = [{} for _ in nodes]
    contexts[out] = {(): 1}
    for i in range(len(nodes) - 1, -1, -1):
        node = nodes[i]
        if node[0] == "add":
            a, b = node[1:]
            contexts[a] = add(contexts[a], contexts[i])
            contexts[b] = add(contexts[b], contexts[i])
        elif node[0] == "mul":
            a, b = node[1:]
            contexts[a] = add(contexts[a], mul(contexts[i], f[b]))
            contexts[b] = add(contexts[b], mul(contexts[i], c[a]))
    syzygy = {}
    for i, dg in defects.items():
        syzygy = add(syzygy, mul(contexts[i], dg))
    for i, context in enumerate(contexts):
        complement = set(range(graph.k)) - supports[i]
        assert all(len(m) == len(complement)
                   and {graph.variables[x][0] for x in m} == complement for m in context)
    assert f[out] == graph.target()
    assert not syzygy and not errors[out]
    return {"dag_nodes": len(nodes),
            "arithmetic_gates": sum(node[0] != "input" for node in nodes),
            "nonzero_local_defects": sum(bool(d) for d in defects.values()),
            "nonzero_weighted_sources": sum(bool(mul(contexts[i], d))
                                             for i, d in defects.items()),
            "exact_output_error_zero": True,
            "exact_shared_syzygy_zero": True,
            "all_gate_and_context_support_types_exact": True,
            "note": ("Actual typed arithmetic DAG; reused edge sums, two crossing product trees, "
                     "and an explicitly enumerated small target.")}


def main():
    g = Graph([(0, 2), (0, 3), (1, 2), (1, 3)], 2)
    target, all_poly, one = g.target(), g.all_poly(), g.one_poly()
    square = mul(target, target)
    zero = {}
    cases = {"target": g.checks(target), "omit_ward": g.checks(all_poly),
             "omit_cyclic": g.checks(one), "omit_group_euler": g.checks(square),
             "omit_anchor": g.checks(zero)}
    assert all(cases["target"].values())
    assert not cases["omit_ward"]["single_label_ward"]
    assert all(cases["omit_ward"][x] for x in ("group_euler", "cyclic", "anchor"))
    assert not cases["omit_cyclic"]["cyclic"]
    assert all(cases["omit_cyclic"][x]
               for x in ("group_euler", "single_label_ward", "anchor"))
    assert not cases["omit_group_euler"]["group_euler"]
    assert all(cases["omit_group_euler"][x]
               for x in ("single_label_ward", "cyclic", "anchor"))
    assert not cases["omit_anchor"]["anchor"]
    assert all(cases["omit_anchor"][x]
               for x in ("group_euler", "single_label_ward", "cyclic"))
    kernel = kernel_dimension_for_sm(g)
    assert kernel["kernel_dimension"] == 1
    left = {m: 1 for m in g.full_monomials() if g.consistent(m, g.left)}
    right = {m: 1 for m in g.full_monomials() if g.consistent(m, g.right)}
    hadamard = {m: c * right[m] for m, c in left.items() if m in right}
    assert hadamard == target
    assert g.projector(all_poly) == target
    # Segre maps each incidence-labelled tuple to its half-edge exponent tuple.
    half_images = {
        tuple((v, e, g.label(x, v)) for e, x in enumerate(m) for v in g.edges[e])
        for m in g.full_monomials()
    }
    assert len(half_images) == len(all_poly)
    star_product = set()
    for labels in product(range(g.n), repeat=len(g.vertices)):
        phi = dict(zip(g.vertices, labels))
        star_product.add(tuple((v, e, phi[v]) for e in range(g.k) for v in g.edges[e]))
    target_half = {
        tuple((v, e, g.label(x, v)) for e, x in enumerate(m) for v in g.edges[e])
        for m in target
    }
    assert star_product == target_half
    result = {
        "status": "all exact checks passed",
        "parameters": {"graph": "K_2,2", "n": g.n, "k": g.k},
        "necessity_counterexamples": cases,
        "full_sm_linear_constraints": kernel,
        "projection_laplacian_spectrum": projection_spectrum(g),
        "hadamard": {"left_support": len(left), "right_support": len(right),
                     "intersection_support": len(target), "identity_exact": True,
                     "formula_gate_count_each": g.k * g.n**2 - 1},
        "segre": {"full_sm_images_distinct": len(half_images),
                  "target_factorization_exact": True,
                  "half_edge_formula_gate_count": 2 * g.k * g.n - 1},
        "shared_defect_recurrence": defect_dag_check(g),
        "scope": "Finite exact sanity checks; the general proofs are in exact_constraints.md."
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

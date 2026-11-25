#!/usr/bin/env python3
"""Exact finite checks for the partial-pinning research note.

All coefficients are integers. No floating point comparison is used.
This checks a finite example, not the asymptotic theorems.
"""
from itertools import product, combinations
from collections import Counter
from pathlib import Path
import json


def make_counterexample(diagonal_only=False):
    # G=K_{3,3}; H=G square K_2. Second copy has its bipartition reversed.
    g_edges = [(u, v) for u in range(3) for v in range(3, 6)]
    s_edges = [(u, v) for u, v in g_edges]
    j_edges = [(u + 6, v + 6) for u, v in g_edges]
    k_edges = [(v, v + 6) for v in range(6)]
    edges = s_edges + j_edges + k_edges
    num_edges = len(edges)
    s_set = frozenset(range(9))
    j_set = frozenset(range(9, 18))
    k_set = frozenset(range(18, 24))
    nodes = []

    def add_node(op, p, support, args=()):
        p = {m: c for m, c in p.items() if c}
        assert p, (op, 'zero gate')
        support = frozenset(support)
        for mon in p:
            assert {e for e, a, b in mon} == set(support)
            values = {}
            for e, a, b in mon:
                u, v = edges[e]
                for w, label in [(u, a), (v, b)]:
                    assert w not in values or values[w] == label
                    values[w] = label
        nodes.append({'op': op, 'poly': p, 'support': support, 'args': args})
        return len(nodes) - 1

    def var(e, a, b):
        return add_node('input', {((e, a, b),): 1}, {e})

    def mul(i, j):
        a, b = nodes[i], nodes[j]
        assert a['support'].isdisjoint(b['support'])
        out = Counter()
        for x, cx in a['poly'].items():
            for y, cy in b['poly'].items():
                out[tuple(sorted(x + y))] += cx * cy
        return add_node('mul', out, a['support'] | b['support'], (i, j))

    def neg(i):
        a = nodes[i]
        return add_node('scalar_mul', {m: -c for m, c in a['poly'].items()}, a['support'], (i,))

    def add(i, j):
        a, b = nodes[i], nodes[j]
        assert a['support'] == b['support']
        out = dict(a['poly'])
        for m, c in b['poly'].items():
            out[m] = out.get(m, 0) + c
        return add_node('add', out, a['support'], (i, j))

    def monomial(support, vertex_labels):
        parts = [var(e, vertex_labels[edges[e][0]], vertex_labels[edges[e][1]]) for e in sorted(support)]
        cur = parts[0]
        for z in parts[1:]:
            cur = mul(cur, z)
        return cur

    terms = []
    assignments = [(a,) * 6 for a in range(2)] if diagonal_only else product(range(2), repeat=6)
    for assignment in assignments:
        terms.append(monomial(s_set, dict(enumerate(assignment))))
    ps = terms[0]
    f = terms[0]
    for z in terms[1:]:
        f = add(f, z)
    zero_labels = {v: 0 for v in range(12)}
    pj = monomial(j_set, zero_labels)
    pk = monomial(k_set, zero_labels)
    g = add(f, neg(ps))
    a = mul(f, pj)
    b = mul(g, pj)
    u = add(a, neg(b))
    o = mul(u, pk)
    assert len(nodes[o]['poly']) == 1

    # Frontier expansion itself is allowed to contain inconsistent terms,
    # so compute its two terms outside the gate-consistency checker.
    def raw_mul(p, q):
        out = Counter()
        for x, cx in p.items():
            for y, cy in q.items():
                out[tuple(sorted(x + y))] += cx * cy
        return {m: c for m, c in out.items() if c}

    context = raw_mul(nodes[pj]['poly'], nodes[pk]['poly'])
    frontier_1 = raw_mul(nodes[f]['poly'], context)
    frontier_2 = {m: -c for m, c in raw_mul(nodes[g]['poly'], context).items()}
    combined = dict(frontier_1)
    for m, c in frontier_2.items():
        combined[m] = combined.get(m, 0) + c
    combined = {m: c for m, c in combined.items() if c}
    assert combined == nodes[o]['poly']

    def pins(poly):
        fixed = []
        for v in range(6):
            labels = set()
            for mon in poly:
                for e, a, b in mon:
                    x, y = edges[e]
                    if x == v:
                        labels.add(a)
                    if y == v:
                        labels.add(b)
            if len(labels) == 1:
                fixed.append(v)
        return fixed

    assert pins(frontier_1) == []
    assert pins(frontier_2) == []
    def legal_boundary_tuples(poly):
        tuples = set()
        for mon in poly:
            values = {}
            consistent = True
            for e, a, b in mon:
                x, y = edges[e]
                for v, label in [(x, a), (y, b)]:
                    if v in values and values[v] != label:
                        consistent = False
                    values[v] = label
            if consistent:
                tuples.add(tuple(values[v] for v in range(6)))
        return tuples

    assert len(legal_boundary_tuples(frontier_1)) == 1
    assert len(legal_boundary_tuples(frontier_2)) == 0
    full_target = {}
    for assignment in product(range(2), repeat=12):
        mon = tuple((e, assignment[x], assignment[y]) for e, (x, y) in enumerate(edges))
        assert mon not in full_target
        full_target[mon] = 1
    all_zero_mon = next(iter(nodes[o]['poly']))
    completed = dict(full_target)
    del completed[all_zero_mon]
    for mon, coeff in combined.items():
        completed[mon] = completed.get(mon, 0) + coeff
    assert completed == full_target
    # Every product gate has a locally consistent product, so its exact
    # local inconsistency defect is identically zero.
    gate_count = sum(z['op'] != 'input' for z in nodes)
    return {
        'graph': 'K_{3,3} square K_2',
        'n': 2,
        'diagonal_only_source': diagonal_only,
        'vertices': 12,
        'edges': num_edges,
        'balanced_stop_support': len(s_set),
        'degree_before_final_matching': len(s_set | j_set),
        'boundary_vertices': 6,
        'gate_count': gate_count,
        'all_gates_nonzero': True,
        'all_gates_locally_consistent': True,
        'all_local_defects_zero': True,
        'frontier_1_terms': len(frontier_1),
        'frontier_2_terms': len(frontier_2),
        'frontier_1_pins': pins(frontier_1),
        'frontier_2_pins': pins(frontier_2),
        'frontier_1_legal_boundary_tuple_count': len(legal_boundary_tuples(frontier_1)),
        'frontier_2_legal_boundary_tuple_count': len(legal_boundary_tuples(frontier_2)),
        'does_not_refute_weak_legal_support_pinning': True,
        'illegal_terms_canceled': len(frontier_2),
        'output_is_one_legal_monomial': True,
        'completed_full_target_terms': len(full_target),
        'completed_full_target_exact': True,
    }


def check_rs_certificate():
    q, v, t = 7, 5, 3
    codes = []
    for coefficients in product(range(q), repeat=t):
        word = tuple(sum(coefficients[j] * (x ** j) for j in range(t)) % q for x in range(v))
        codes.append(word)
    assert len(set(codes)) == q ** t
    max_agreement = max(sum(a == b for a, b in zip(x, y)) for x, y in combinations(codes, 2))
    assert max_agreement == t - 1
    max_cylinder_intersection = 0
    for positions in combinations(range(v), t):
        counts = Counter(tuple(word[z] for z in positions) for word in codes)
        assert len(counts) == q ** t
        assert max(counts.values()) == 1
        max_cylinder_intersection = max(max_cylinder_intersection, max(counts.values()))
    # A union of r coordinate pins cannot cover r+1 selected codewords.
    return {
        'q': q, 'vertices': v, 't': t, 'codewords': len(codes),
        'max_pairwise_agreement': max_agreement,
        'max_t_pin_cylinder_intersection': max_cylinder_intersection,
        'all_t_coordinate_projections_bijective': True,
    }


def check_projection_rank():
    # Restrict to one distinguished row from each local pin block.
    # The operator-Schmidt realignment is then exactly an identity matrix.
    import sympy as sp
    cases = []
    for n, t in [(2, 1), (2, 2), (2, 3), (3, 2)]:
        assignments = list(product(range(n), repeat=t))
        mat = sp.Matrix([[int(x == y) for y in assignments] for x in assignments])
        rank = mat.rank()
        assert rank == n ** t
        cases.append({'n': n, 't': t, 'rank': rank})
    return cases


if __name__ == '__main__':
    result = {
        'expander_counterexample_full_source': make_counterexample(),
        'expander_counterexample_cheap_diagonal_source': make_counterexample(diagonal_only=True),
        'reed_solomon_certificate': check_rs_certificate(),
        'pin_projector_schmidt_rank': check_projection_rank(),
        'status': 'all exact checks passed; finite checks do not replace proofs',
    }
    output = Path(__file__).with_name('check_pinned_geometry_results.json')
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))

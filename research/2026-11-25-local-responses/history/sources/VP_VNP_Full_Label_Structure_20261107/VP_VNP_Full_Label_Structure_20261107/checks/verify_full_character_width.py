#!/usr/bin/env python3
"""Exact finite checks for full cyclic characters and restricted graph tensors.

All arithmetic is integer/cyclotomic or rational. These finite checks are not
proofs of the arbitrary-graph theorems. No third-party package is required.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import math
import time


def graph_data(edges):
    vertices = sorted({u for e in edges for u in e})
    assert vertices == list(range(len(vertices)))
    incidence = [[] for _ in vertices]
    for e, (u, v) in enumerate(edges):
        assert u != v
        incidence[u].append(2 * e)
        incidence[v].append(2 * e + 1)
    return vertices, incidence


def boundary(edges, incidence, subset):
    return tuple(
        u for u, positions in enumerate(incidence)
        if 0 < sum((subset >> (p // 2)) & 1 for p in positions) < len(positions)
    )


def syndrome(incidence, frequencies, subset, n):
    return tuple(
        sum(frequencies[p] for p in positions if (subset >> (p // 2)) & 1) % n
        for positions in incidence
    )


def critical_word(incidence, n):
    assert n >= max(map(len, incidence))
    freq = [0] * sum(map(len, incidence))
    for positions in incidence:
        for p in positions[:-1]:
            freq[p] = 1
        freq[positions[-1]] = (1 - len(positions)) % n
    return tuple(freq)


def minimal_zero_sum_checks():
    instances = 0
    subset_checks = 0
    for n in range(2, 10):
        for r in range(1, n + 1):
            seq = [1] * (r - 1) + [(1 - r) % n]
            assert sum(seq) % n == 0
            instances += 1
            for mask in range(1, (1 << r) - 1):
                assert sum(seq[j] for j in range(r) if (mask >> j) & 1) % n
                subset_checks += 1
    return {"instances": instances, "proper_subsets": subset_checks, "all_passed": True}


def branchwidth_dp(edges):
    _, incidence = graph_data(edges)
    full = (1 << len(edges)) - 1
    cut = {s: len(boundary(edges, incidence, s)) for s in range(full + 1)}
    width = {0: 0}
    tree = {0: None}
    split_tests = 0
    for count in range(1, len(edges) + 1):
        for s in range(1, full + 1):
            if s.bit_count() != count:
                continue
            if count == 1:
                width[s] = cut[s]
                tree[s] = s
                continue
            first = s & -s
            best = None
            best_split = None
            a = (s - 1) & s
            while a:
                b = s ^ a
                if b and (a & first):
                    value = max(cut[s], width[a], width[b])
                    split_tests += 1
                    if best is None or value < best:
                        best = value
                        best_split = (a, b)
                a = (a - 1) & s
            width[s] = best
            tree[s] = (s, tree[best_split[0]], tree[best_split[1]])
    return width[full], tree[full], {"subsets": full + 1, "split_tests": split_tests}


def tree_subsets(tree):
    if isinstance(tree, int):
        return [tree]
    return [tree[0]] + tree_subsets(tree[1]) + tree_subsets(tree[2])


def check_critical_boundary(edges, n):
    _, incidence = graph_data(edges)
    freq = critical_word(incidence, n)
    full = (1 << len(edges)) - 1
    for s in range(full + 1):
        actual = tuple(u for u, a in enumerate(syndrome(incidence, freq, s, n)) if a)
        assert actual == boundary(edges, incidence, s)
    w, tree, stats = branchwidth_dp(edges)
    word_width = max(
        sum(a != 0 for a in syndrome(incidence, freq, s, n))
        for s in tree_subsets(tree)
    )
    assert word_width == w
    return {
        "n": n,
        "critical_halfedge_word": freq,
        "all_subsets": full + 1,
        "branchwidth": w,
        "critical_word_width_on_optimal_tree": word_width,
        "tree_search": stats,
        "all_passed": True,
    }


def cyclotomic_multiply(a, b, n):
    # Exact Q(omega) arithmetic: omega^2 = -1-omega for n=3, -1 for n=4.
    x, y = a
    z, w = b
    return (x * z - y * w, x * w + y * z - (y * w if n == 3 else 0))


def roots(n):
    if n == 3:
        return ((1, 0), (0, 1), (-1, -1))
    if n == 4:
        return ((1, 0), (0, 1), (-1, 0), (0, -1))
    raise ValueError("Exact dense checks currently support n=3 or n=4")


def tensor_dft(values, n, axes, sign):
    powers = roots(n)
    kernel = [[powers[(sign * a * b) % n] for a in range(n)] for b in range(n)]
    length = n ** axes
    assert len(values) == length
    current = list(values)
    for axis in range(axes):
        stride = n ** (axes - axis - 1)
        block = n * stride
        nxt = [(0, 0)] * length
        for start in range(0, length, block):
            for offset in range(stride):
                vector = [current[start + offset + a * stride] for a in range(n)]
                for b in range(n):
                    real, omega = 0, 0
                    for a, value in enumerate(vector):
                        if value == (0, 0):
                            continue
                        x, y = cyclotomic_multiply(kernel[b][a], value, n)
                        real += x
                        omega += y
                    nxt[start + offset + b * stride] = (real, omega)
        current = nxt
    return current


def check_full_fourier(edges, n):
    vertices, incidence = graph_data(edges)
    axes = 2 * len(edges)
    assignments = list(product(range(n), repeat=axes))
    target = [
        (int(all(len({labels[p] for p in inc}) == 1 for inc in incidence)), 0)
        for labels in assignments
    ]
    transformed = tensor_dft(target, n, axes, -1)
    valid_flow = [
        all(sum(freq[p] for p in inc) % n == 0 for inc in incidence)
        for freq in assignments
    ]
    for actual, valid in zip(transformed, valid_flow):
        assert actual == ((n ** len(vertices), 0) if valid else (0, 0))

    flow_indicator = [(int(valid), 0) for valid in valid_flow]
    reconstruction = tensor_dft(flow_indicator, n, axes, +1)
    scale = n ** (2 * len(edges) - len(vertices))
    for actual, expected in zip(reconstruction, target):
        assert actual == (scale * expected[0], 0)
    return {
        "n": n,
        "all_frequency_coefficients_checked": len(assignments),
        "nonzero_flow_coefficients": sum(valid_flow),
        "predicted_nonzero_flows": n ** (2 * len(edges) - len(vertices)),
        "all_original_coefficients_reconstructed": len(assignments),
        "legal_original_coefficients": sum(x[0] for x in target),
        "illegal_original_zero_coefficients": sum(x[0] == 0 for x in target),
        "normalization": str(Fraction(n ** len(vertices), n ** (2 * len(edges)))),
        "arithmetic": "exact integer pairs in Z[omega]",
        "all_passed": True,
    }


def check_frequency_dp(edges, n):
    vertices, incidence = graph_data(edges)
    full = (1 << len(edges)) - 1
    w, tree, _ = branchwidth_dp(edges)
    total_halfedges = 2 * len(edges)
    max_charge = 0
    state_total = 0
    compatible_products = 0

    def recurse(node):
        nonlocal max_charge, state_total, compatible_products
        if isinstance(node, int):
            s = node
            edge = (s & -s).bit_length() - 1
            allowed_boundary = set(boundary(edges, incidence, s))
            states = {}
            for p, q in product(range(n), repeat=2):
                freq = [-1] * total_halfedges
                freq[2 * edge] = p
                freq[2 * edge + 1] = q
                freq = tuple(freq)
                charge = syndrome(incidence, freq, s, n)
                if any(a and u not in allowed_boundary for u, a in enumerate(charge)):
                    continue
                assert charge not in states
                states[charge] = {freq: 1}
        else:
            s, a_node, b_node = node
            a, left = recurse(a_node)
            b, right = recurse(b_node)
            assert a & b == 0 and a | b == s
            allowed_boundary = set(boundary(edges, incidence, s))
            states = defaultdict(dict)
            for charge_a, poly_a in left.items():
                for charge_b, poly_b in right.items():
                    charge = tuple((x + y) % n for x, y in zip(charge_a, charge_b))
                    if any(x and u not in allowed_boundary for u, x in enumerate(charge)):
                        continue
                    compatible_products += 1
                    max_charge = max(max_charge, sum(x != 0 for x in charge))
                    for word_a, coeff_a in poly_a.items():
                        for word_b, coeff_b in poly_b.items():
                            word = tuple(x if x >= 0 else y for x, y in zip(word_a, word_b))
                            assert syndrome(incidence, word, s, n) == charge
                            states[charge][word] = states[charge].get(word, 0) + coeff_a * coeff_b
            states = dict(states)
        assert len(states) == n ** len(boundary(edges, incidence, s))
        for charge, poly in states.items():
            assert all(coeff == 1 for coeff in poly.values())
            assert all(syndrome(incidence, word, s, n) == charge for word in poly)
            max_charge = max(max_charge, sum(x != 0 for x in charge))
        state_total += len(states)
        return s, states

    root_s, result = recurse(tree)
    assert root_s == full
    assert set(result) == {tuple(0 for _ in vertices)}
    root_poly = result[tuple(0 for _ in vertices)]
    expected_words = {
        freq for freq in product(range(n), repeat=total_halfedges)
        if all(sum(freq[p] for p in inc) % n == 0 for inc in incidence)
    }
    assert set(root_poly) == expected_words
    assert max_charge <= w
    return {
        "n": n,
        "branchwidth": w,
        "maximum_DP_character_support": max_charge,
        "state_count_across_tree": state_total,
        "compatible_state_pair_products": compatible_products,
        "root_monomials": len(root_poly),
        "all_root_coefficients_equal_one": True,
        "all_passed": True,
    }


def sparse_rational_rank(rows):
    basis = {}
    for row_key in sorted(rows):
        row = {c: Fraction(value) for c, value in rows[row_key].items() if value}
        while row:
            pivot = min(row)
            if pivot not in basis:
                scale = row[pivot]
                row = {c: x / scale for c, x in row.items()}
                basis[pivot] = row
                break
            factor = row[pivot]
            for col, value in basis[pivot].items():
                updated = row.get(col, Fraction(0)) - factor * value
                if updated:
                    row[col] = updated
                else:
                    row.pop(col, None)
    return len(basis)


def encode(labels, n):
    out = 0
    for a in labels:
        out = n * out + a
    return out


def restricted_rank_check(edges, n, halfedge_allowed):
    vertices, incidence = graph_data(edges)
    full = (1 << len(edges)) - 1
    effective_sets = [set.intersection(*(set(halfedge_allowed[p]) for p in inc)) for inc in incidence]
    vertex_assignments = []
    for phi in product(range(n), repeat=len(vertices)):
        # Apply the actual halfedge masks, not the effective-set shortcut.
        if all(phi[u] in halfedge_allowed[2 * e] and phi[v] in halfedge_allowed[2 * e + 1]
               for e, (u, v) in enumerate(edges)):
            vertex_assignments.append(phi)
    actuals = []
    for s in range(full + 1):
        rows = defaultdict(lambda: defaultdict(int))
        for phi in vertex_assignments:
            left, right = [], []
            for e, (u, v) in enumerate(edges):
                dst = left if (s >> e) & 1 else right
                dst.extend((phi[u], phi[v]))
            rows[encode(left, n)][encode(right, n)] += 1
        actual_rank = sparse_rational_rank(rows)
        expected_rank = (
            math.prod(len(effective_sets[u]) for u in boundary(edges, incidence, s))
            if all(effective_sets) else 0
        )
        assert actual_rank == expected_rank, (n, s, actual_rank, expected_rank)
        actuals.append(actual_rank)
    return {
        "effective_vertex_domain_sizes": list(map(len, effective_sets)),
        "remaining_legal_assignments": len(vertex_assignments),
        "flattenings_checked": full + 1,
        "ranks_by_edge_subset": actuals,
        "all_passed": True,
    }


def check_restricted_ranks(edges, n):
    vertices, incidence = graph_data(edges)
    ell = (n - 1).bit_length()
    universe = set(range(n))

    def lift_vertex_domains(domains):
        return [set(domains[u]) for e in edges for u in e]

    cases = {
        "unrestricted": [universe.copy() for _ in range(2 * len(edges))],
        "same_low_bit_at_every_vertex": lift_vertex_domains([
            {a for a in range(n) if (a & 1) == 0} for _ in vertices
        ]),
        "one_high_bit_at_one_vertex": lift_vertex_domains([
            {a for a in range(n) if ((a >> (ell - 1)) & 1) == 1} if u == 0 else universe
            for u in vertices
        ]),
        "different_bits_by_vertex": lift_vertex_domains([
            {a for a in range(n) if ((a >> (u % ell)) & 1) == ((u // ell) & 1)}
            for u in vertices
        ]),
        "empty_vertex_domain": lift_vertex_domains([set() if u == 0 else universe for u in vertices]),
        "arbitrary_vertex_domains": lift_vertex_domains([
            {0, 1}, {1, n - 1}, {0, n - 1}, {n - 1}
        ]),
    }
    # Different incident edges may restrict different bits of a common vertex.
    masks = []
    for e, (u, v) in enumerate(edges):
        for u_here in (u, v):
            bit = e % ell
            value = u_here % 2
            masks.append({a for a in range(n) if ((a >> bit) & 1) == value})
    cases["different_halfedge_bits"] = masks
    masks = [universe.copy() for _ in range(2 * len(edges))]
    masks[incidence[0][0]] = {a for a in range(n) if (a & 1) == 0}
    masks[incidence[0][1]] = {a for a in range(n) if (a & 1) == 1}
    cases["contradictory_incident_bits"] = masks
    return {
        "n": n,
        "arithmetic": "exact sparse Gaussian elimination over Q",
        "cases": {name: restricted_rank_check(edges, n, masks) for name, masks in cases.items()},
        "total_flattenings_checked": len(cases) * (1 << len(edges)),
        "all_passed": True,
    }


def main():
    started = time.monotonic()
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    k33 = [(u, v) for u in range(3) for v in range(3, 6)]
    results = {
        "scope": "Finite exact consistency checks; not substitutes for arbitrary-graph analytic proofs.",
        "minimal_zero_sum_sequences": minimal_zero_sum_checks(),
        "critical_boundary": {
            "C4": [check_critical_boundary(c4, n) for n in (3, 4)],
            "K3_3": [check_critical_boundary(k33, n) for n in (3, 4)],
        },
        "full_fourier_expansion_C4": [check_full_fourier(c4, n) for n in (3, 4)],
        "frequency_DP_C4": [check_frequency_dp(c4, n) for n in (3, 4)],
        "restricted_flattening_ranks_C4": [check_restricted_ranks(c4, n) for n in (3, 4)],
    }
    results["elapsed_seconds"] = round(time.monotonic() - started, 3)
    output = Path(__file__).with_name("verify_full_character_width_results.json")
    output.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "all_passed": True,
        "result_file": str(output),
        "elapsed_seconds": results["elapsed_seconds"],
        "Fourier_coefficients_checked_each_direction": sum(x["all_frequency_coefficients_checked"] for x in results["full_fourier_expansion_C4"]),
        "restricted_flattenings_checked": sum(x["total_flattenings_checked"] for x in results["restricted_flattening_ranks_C4"]),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

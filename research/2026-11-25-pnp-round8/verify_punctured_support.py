"""Exact finite checks for support-only merging and its graph specialization."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json
from pathlib import Path
import random

from punctured_support_solver import (
    Node, UnsupportedCoupling, affine_support, basis, build_overlap_tree,
    combine, graph_nodes, intersection, lift_sources, lift_values, merge, phi,
    solve_graph, merge_three,
)


def points(support):
    return {support.offset ^ combine(support.directions, x)
            for x in range(1 << support.dimension)} - ({support.hole} if support.hole is not None else set())


def pow2(exponent):
    return F(1 << exponent) if exponent >= 0 else F(1, 1 << -exponent)


def graph_distribution(n, edges):
    local = Counter(phi(x) for x in product((0, 1), repeat=3))
    result = Counter({0: 1})
    for u, v in edges:
        new = Counter()
        for old, mass in result.items():
            for label, weight in local.items():
                new[old ^ combine((1 << u, 1 << v), label)] += mass * weight
        result = new
    assert sum(result.values()) == 1 << (3 * len(edges))
    return result


def degree_vector(n, edges):
    degrees = [0] * n
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1
    return degrees


def independent_set_formula(n, edges, target):
    degrees = degree_vector(n, edges)
    value = F(0)
    for mask in range(1 << n):
        if any((mask >> u) & 1 and (mask >> v) & 1 for u, v in edges):
            continue
        exponent = sum(degrees[v] for v in range(n) if (mask >> v) & 1)
        sign = -1 if ((mask & target).bit_count() + exponent) & 1 else 1
        value += sign * pow2(-exponent)
    return pow2(3 * len(edges) - n) * value


def orientation_formula(n, edges, target):
    degrees = degree_vector(n, edges)
    total = 0
    for orientation in range(1 << len(edges)):
        outgoing = [0] * n
        for j, (u, v) in enumerate(edges):
            outgoing[v if (orientation >> j) & 1 else u] += 1
        weight = 1
        for v in range(n):
            if not outgoing[v]:
                sign = -1 if (((target >> v) & 1) + degrees[v]) & 1 else 1
                weight *= 1 + sign
        total += weight
    return pow2(2 * len(edges) - n) * total


def width(n, edges, order):
    left = [0] * n
    remaining = degree_vector(n, edges)
    answer = 0
    for j in order:
        u, v = edges[j]
        left[u] += 1
        left[v] += 1
        remaining[u] -= 1
        remaining[v] -= 1
        answer = max(answer, sum(bool(left[i]) and bool(remaining[i]) for i in range(n)))
    return answer


def main():
    rng = random.Random(2026112508)
    merge_checks = lift_checks = connected_checks = graph_checks = fiber_checks = 0
    rules = Counter()
    for case in range(300):
        a = basis(rng.randrange(16) for _ in range(rng.randrange(5)))
        b = basis(rng.randrange(16) for _ in range(rng.randrange(5)))
        oa, ob = rng.randrange(16), rng.randrange(16)
        ha = (oa ^ combine(a, rng.randrange(1 << len(a)))) if a and rng.randrange(2) else None
        hb = (ob ^ combine(b, rng.randrange(1 << len(b)))) if b and rng.randrange(2) else None
        sa, sb = affine_support(oa, a, ha), affine_support(ob, b, hb)
        left, right = Node(sa, leaf=0), Node(sb, leaf=1)
        node = merge(left, right)
        if node is None:
            continue
        expected = {x ^ y for x in points(sa) for y in points(sb)}
        assert points(node.support) == expected
        merge_checks += 1
        rules[node.rule] += 1
        for target in expected:
            witness = lift_values(node, target)
            assert sa.contains(witness[0]) and sb.contains(witness[1])
            assert witness[0] ^ witness[1] == target
            lift_checks += 1

    # A one-dimensional intersection leaves its nonzero vector unattainable.
    left = Node(affine_support(0, (1, 2), 0), leaf=0)
    right = Node(affine_support(0, (2, 4), 0), leaf=1)
    node = merge(left, right)
    assert node.support.hole == 2 and points(node.support) == set(range(8)) - {2}

    for _ in range(90):
        count = rng.randrange(1, 8)
        blocks = [(1, 2)]
        for j in range(1, count):
            parent = rng.choice(blocks)
            shared = combine(parent, rng.randrange(1, 4))
            while True:
                second = rng.randrange(1, 64)
                if second != shared:
                    break
            blocks.append((shared, second))
        root = build_overlap_tree(blocks)
        actual = {0}
        for columns in blocks:
            actual = {x ^ combine(columns, s) for x in actual for s in (1, 2, 3)}
        assert points(root.support) == actual
        rank = len(basis(v for pair in blocks for v in pair))
        assert (root.support.hole is not None) == (rank == len(blocks) + 1)
        for target in actual:
            witness = lift_sources(root, target, blocks)
            assert witness is not None
        connected_checks += 1

    transverse_lifts = 0
    for _ in range(40):
        while True:
            columns = [rng.randrange(1, 16) for _ in range(4)]
            if len(basis(columns)) == 4:
                break
        a, b, c, d = columns
        planes = ((a, b), (c, d), (a ^ c, b ^ d))
        root = build_overlap_tree(planes)
        assert root.rule == 'three-transverse-planes-fill'
        assert points(root.support) == set(range(16))
        for target in range(16):
            assert lift_sources(root, target, planes) is not None
            transverse_lifts += 1
        nodes = [Node(affine_support(0, pair, combine(pair, rng.randrange(4))), leaf=i)
                 for i, pair in enumerate(planes)]
        shifted = merge_three(*nodes)
        assert points(shifted.support) == set(range(16))
        for target in range(16):
            answer = lift_values(shifted, target)
            assert all(nodes[i].support.contains(answer[i]) for i in range(3))
            assert answer[0] ^ answer[1] ^ answer[2] == target
            transverse_lifts += 1

    for n in range(5):
        possible = tuple(combinations(range(n), 2))
        for edge_mask in range(1 << len(possible)):
            edges = tuple(e for j, e in enumerate(possible) if (edge_mask >> j) & 1)
            counts = graph_distribution(n, edges)
            _, components = graph_nodes(n, edges)
            degrees = degree_vector(n, edges)
            for mask, root, vertices, order in components:
                if len(vertices) == 1:
                    assert points(root.support) == {0}
                elif len(order) == len(vertices) - 1:
                    hole = sum(((degrees[v] - 1) & 1) << v for v in vertices)
                    assert root.support.hole == hole
                else:
                    assert root.support.hole is None
            for target in range(1 << n):
                result = solve_graph(n, edges, target)
                assert (result is not None) == bool(counts[target])
                assert independent_set_formula(n, edges, target) == counts[target]
                assert orientation_formula(n, edges, target) == counts[target]
                fiber_checks += 1
            graph_checks += 1

    # The width lower bound is checked exhaustively only at n=3,4.
    complete_widths = {}
    for n in (3, 4):
        edges = tuple(combinations(range(n), 2))
        minimum = min(width(n, edges, p) for p in permutations(range(len(edges))))
        assert minimum == n - 1
        complete_widths[str(n)] = minimum

    # These instances are solved without enumerating global supports.
    n = 80
    path = tuple((j, j + 1) for j in range(n - 1))
    hole = sum(1 << v for v in range(1, n - 1))
    assert solve_graph(n, path, hole) is None
    assert solve_graph(n, path, hole ^ 1) is not None
    cycle = path + ((n - 1, 0),)
    for _ in range(8):
        assert solve_graph(n, cycle, rng.getrandbits(n)) is not None
    clique_n = 20
    clique = tuple(combinations(range(clique_n), 2))
    for _ in range(8):
        assert solve_graph(clique_n, clique, rng.getrandbits(clique_n)) is not None

    unsupported_is_unknown = False
    try:
        build_overlap_tree(((1, 2), (4, 8)))
    except UnsupportedCoupling:
        unsupported_is_unknown = True
    assert unsupported_is_unknown
    report = {
        'seed': 2026112508,
        'status': 'PASS',
        'supported_random_affine_punctured_merges': merge_checks,
        'recursive_decomposition_lifts': lift_checks,
        'merge_rules': dict(rules),
        'connected_plane_arrangements': connected_checks,
        'three_transverse_plane_source_and_shifted_lifts': transverse_lifts,
        'all_simple_graphs_through_four_vertices': graph_checks,
        'exact_graph_fibers_and_two_partition_identities': fiber_checks,
        'exhaustive_complete_graph_minimum_width': complete_widths,
        'large_path': {'vertices': 80, 'source_bits': 237, 'support_size': str((1 << 80) - 1), 'yes_and_no_checked': True},
        'large_cycle': {'vertices': 80, 'source_bits': 240, 'witnesses': 8},
        'complete_graph': {'vertices': 20, 'source_bits': 570, 'minimum_boundary_width_proved': 19, 'witnesses': 8},
        'unsupported_coupling_returns_unknown': unsupported_is_unknown,
        'scope': 'Exact finite implementation checks; general statements use the accompanying proofs.',
    }
    Path(__file__).with_name('punctured_support_results.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()

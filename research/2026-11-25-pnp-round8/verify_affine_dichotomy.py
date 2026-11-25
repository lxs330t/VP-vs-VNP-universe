"""Finite exact checks for the local-support dichotomy and period quotient."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path
import random

from affine_dichotomy import (
    PHI_CHARACTERS, PHI_FIBERS, PHI_WEIGHTS, affine_data, apply, basis, clone_graph,
    contribution_supports, coupled_correlation, coupled_output, graph_coupling,
    extend_core_coloring, graph_weighted_count, local_periods,
    nonaffine_plane, parity, phi, quotient, reduce_periods, span,
    three_color_core, xor_sum,
)


def assignments(supports, target):
    keys = tuple(supports)
    for labels in product(*(supports[j] for j in keys)):
        if xor_sum(labels) == target:
            yield dict(zip(keys, labels))


def main():
    rng = random.Random(2026112508)
    support_checks = nonaffine_checks = affine_checks = 0
    for k in range(4):
        cube = tuple(range(1 << k))
        for mask in range(1, 1 << len(cube)):
            support = {x for x in cube if (mask >> x) & 1}
            plane = nonaffine_plane(support)
            data = affine_data(support)
            assert (plane is None) == (data is not None)
            periods = local_periods(support)
            assert all({x ^ u for x in support} == support for u in span(periods))
            if plane is None:
                a, directions = data
                assert {a ^ u for u in span(directions)} == support
                affine_checks += 1
            else:
                x, u, v = plane
                assert len(basis((u, v))) == 2
                assert support & {x, x ^ u, x ^ v, x ^ u ^ v} == {x, x ^ u, x ^ v}
                color_map = {color: x ^ (u if not (color & 1) else 0)
                             ^ (v if not (color & 2) else 0) for color in (1, 2, 3)}
                assert set(color_map.values()) == {x, x ^ u, x ^ v}
                nonaffine_checks += 1
            support_checks += 1

    assert PHI_WEIGHTS == {1: 2, 2: 2, 3: 4}
    assert PHI_CHARACTERS == {0: 1, 1: Fraction(-1, 2), 2: Fraction(-1, 2), 3: 0}
    assert set().union(*(set(v) for v in PHI_FIBERS.values())) == set(range(8))

    quotient_cases = lifted_witnesses = width_checks = 0
    for _ in range(160):
        d, t = rng.randrange(1, 5), rng.randrange(0, 5)
        supports = []
        for j in range(t):
            c = tuple(x for x in range(1 << d) if rng.random() < 0.4)
            supports.append(c or (rng.randrange(1 << d),))
        target = rng.randrange(1 << d)
        reduced = reduce_periods(supports, target)
        before = list(assignments(reduced.original, target))
        after = list(assignments(reduced.residual, reduced.target))
        assert bool(before) == bool(after)
        for candidate in after[:8]:
            lifted = reduced.lift(candidate)
            assert xor_sum(lifted.values()) == target
            assert all(lifted[j] in supports[j] for j in range(t))
            lifted_witnesses += 1
        for stage in reduced.stages:
            if stage['kind'] != 'period':
                continue
            old = stage['before']
            directions = stage['directions']
            keys = tuple(old)
            centered = {j: basis(x ^ old[j][0] for x in old[j]) for j in keys}
            for cut in range(len(keys) + 1):
                left = basis(x for j in keys[:cut] for x in centered[j])
                right = basis(x for j in keys[cut:] for x in centered[j])
                total = basis(left + right)
                width = len(left) + len(right) - len(total)
                pl = basis(quotient(x, directions) for x in left)
                pr = basis(quotient(x, directions) for x in right)
                projected_width = len(pl) + len(pr) - len(basis(pl + pr))
                assert projected_width <= width
                width_checks += 1
        quotient_cases += 1

    # Every family of affine contribution supports must reduce completely.
    all_affine_cases = 0
    for _ in range(40):
        d, t = 5, rng.randrange(1, 7)
        supports = []
        for _j in range(t):
            a = rng.randrange(1 << d)
            directions = basis(rng.randrange(1 << d) for _k in range(rng.randrange(4)))
            supports.append(tuple(a ^ x for x in span(directions)))
        target = rng.randrange(1 << d)
        reduced = reduce_periods(supports, target)
        assert not reduced.residual
        basepoint = xor_sum(c[0] for c in supports)
        free = basis(x ^ c[0] for c in supports for x in c)
        feasible = quotient(target ^ basepoint, free) == 0
        result = reduced.solved_assignment()
        assert (result is not False) == feasible
        all_affine_cases += 1

    # A global quotient exposes a second free direction which was not a local
    # period initially: {0,a} absorbs a, turning {a,b,a+b} into {0,b}.
    cascade = reduce_periods(((0, 1), (1, 2, 3)), 3)
    assert not cascade.residual
    assert xor_sum(cascade.solved_assignment().values()) == 3
    cascade_period_steps = sum(s['kind'] == 'period' for s in cascade.stages)
    assert cascade_period_steps == 2

    # Contribution-image quotients retain a source-label section.
    supports, sections = contribution_supports(((1, 2, 3), (1, 2, 3)), ((1, 0), (0, 2)))
    reduced = reduce_periods(supports, 3)
    lifted = reduced.solved_assignment()
    labels = tuple(sections[j][lifted[j]] for j in range(2))
    assert coupled_output(((1, 0), (0, 2)), labels) == 3

    graph_cases = coupling_label_checks = 0
    for n in range(5):
        possible = tuple(combinations(range(n), 2))
        for edge_mask in range(1 << len(possible)):
            edges = tuple(e for j, e in enumerate(possible) if (edge_mask >> j) & 1)
            maps = graph_coupling(n, edges)
            for colors in product((1, 2, 3), repeat=n):
                edge_labels = tuple(colors[u] ^ colors[v] for u, v in edges)
                proper = all(edge_labels)
                assert proper == all(colors[u] != colors[v] for u, v in edges)
                if proper:
                    labels = tuple(colors) + edge_labels
                    assert coupled_output(maps, labels) == 0
                    sources = tuple(PHI_FIBERS[s][0] for s in labels)
                    assert coupled_output(maps, tuple(phi(x) for x in sources)) == 0
                    coupling_label_checks += 1
            graph_cases += 1

    # The NP-hard restriction has minimum degree at least three and
    # pairwise-trivially-intersecting rank-two contribution planes.
    # Peeling records the explicit extension of each surviving coloring.
    core_checks = core_lifts = disjoint_plane_checks = 0
    core_samples = [
        (4, tuple(combinations(range(4), 2))),
        (6, tuple((u, v) for u in range(3) for v in range(3, 6))),
        (7, ()),
    ]
    for _ in range(90):
        n = rng.randrange(8)
        edges = tuple(e for e in combinations(range(n), 2) if rng.random() < 0.55)
        core_samples.append((n, edges))
    for n, edges in core_samples:
        vertices, core_edges, removed = three_color_core(n, edges)
        degrees = [sum(v in e for e in core_edges) for v in range(len(vertices))]
        assert all(d >= 3 for d in degrees)
        original_yes = any(all(c[u] != c[v] for u, v in edges)
                           for c in product((1, 2, 3), repeat=n))
        core_yes = False
        for c in product((1, 2, 3), repeat=len(vertices)):
            if any(c[u] == c[v] for u, v in core_edges):
                continue
            core_yes = True
            lifted = extend_core_coloring(vertices, c, removed)
            assert all(lifted[u] != lifted[v] for u, v in edges)
            core_lifts += 1
        assert original_yes == core_yes
        # An empty core is mapped to a fixed minimum-degree-three YES graph.
        pn, pe = (len(vertices), core_edges) if vertices else core_samples[1]
        maps = graph_coupling(pn, pe)
        planes = [set(span(columns)) for columns in maps]
        assert all(len(p) == 4 and not local_periods(p - {0}) for p in planes)
        for a, b in combinations(planes, 2):
            assert a & b == {0}
            disjoint_plane_checks += 1
        core_checks += 1

    # Pairwise-zero intersections alone do not force hardness or sparse image.
    easy_planes = [set(span(columns)) for columns in ((1, 2), (4, 8), (5, 10))]
    assert all(a & b == {0} for a, b in combinations(easy_planes, 2))
    assert {xor_sum(xs) for xs in product(*(p - {0} for p in easy_planes))} == set(range(16))

    # For a graph of minimum degree at least k, any k contribution planes
    # are in direct sum.  Complete-bipartite clone edges preserve 3-coloring.
    independent_subfamily_checks = clone_coloring_checks = 0
    clone_samples = [
        (2, ((0, 1),), 2), (2, ((0, 1),), 3), (2, ((0, 1),), 4),
        (3, tuple(combinations(range(3), 2)), 2),
        (3, tuple(combinations(range(3), 2)), 3),
        (4, tuple(combinations(range(4), 2)), 2),
    ]
    for n, edges, k in clone_samples:
        cn, ce = clone_graph(n, edges, k)
        assert min(sum(v in e for e in ce) for v in range(cn)) >= k
        original_colorings = [c for c in product((1, 2, 3), repeat=n)
                              if all(c[u] != c[v] for u, v in edges)]
        for c in original_colorings:
            lifted = tuple(c[v // k] for v in range(cn))
            assert all(lifted[u] != lifted[v] for u, v in ce)
        clone_yes = False
        for c in product((1, 2, 3), repeat=cn):
            if any(c[u] == c[v] for u, v in ce):
                continue
            clone_yes = True
            representative = tuple(c[k * v] for v in range(n))
            assert all(representative[u] != representative[v] for u, v in edges)
            clone_coloring_checks += 1
        assert clone_yes == bool(original_colorings)
        maps = graph_coupling(cn, ce)
        for size in range(1, k + 1):
            for chosen in combinations(maps, size):
                assert len(basis(column for columns in chosen for column in columns)) == 2 * size
                independent_subfamily_checks += 1

    brute_histograms = character_checks = 0
    for n, edges in [(2, ((0, 1),)), (3, ((0, 1), (1, 2))),
                     (3, ((0, 1), (1, 2), (0, 2)))]:
        maps = graph_coupling(n, edges)
        hist = Counter(coupled_output(maps, tuple(phi(x) for x in source))
                       for source in product(range(8), repeat=len(maps)))
        assert hist[0] == graph_weighted_count(n, edges)
        denominator = 8 ** len(maps)
        for dual in range(1 << (2 * len(edges))):
            actual = Fraction(sum(((-1) ** parity(dual & y)) * w for y, w in hist.items()), denominator)
            assert actual == coupled_correlation(maps, dual)
            character_checks += 1
        brute_histograms += 1

    record = {
        'seed': 2026112508,
        'all_nonempty_supports_through_dimension_three': support_checks,
        'affine_supports': affine_checks,
        'nonaffine_three_corner_restrictions': nonaffine_checks,
        'random_period_quotient_instances': quotient_cases,
        'lifted_residual_witnesses': lifted_witnesses,
        'cut_width_nonincrease_checks': width_checks,
        'all_affine_complete_reductions': all_affine_cases,
        'global_period_cascade_steps': cascade_period_steps,
        'graphs_through_four_vertices': graph_cases,
        'proper_colorings_lifted_to_quadratic_inputs': coupling_label_checks,
        'degree_three_core_equivalences': core_checks,
        'peeled_vertex_coloring_lifts': core_lifts,
        'hard_family_pairwise_zero_plane_checks': disjoint_plane_checks,
        'pairwise_zero_full_image_counterexamples': 1,
        'bounded_subfamily_direct_sum_checks': independent_subfamily_checks,
        'clone_graph_colorings_projected': clone_coloring_checks,
        'brute_force_quadratic_output_histograms': brute_histograms,
        'factored_correlation_identities': character_checks,
        'phi_weights': PHI_WEIGHTS,
        'status': 'PASS',
        'scope': 'Exact finite checks; complexity classifications rely on the written reductions and established NP-completeness of 3-coloring.',
    }
    Path(__file__).with_name('affine_dichotomy_results.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps(record, indent=2))


if __name__ == '__main__':
    main()

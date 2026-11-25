"""Independent exact checks of the multigraph-to-simple SFO counting bridge.

No imports from the support solver are used.  General-graph loop orientations
follow Cohn--Pemantle--Propp: one orientation per self-loop.  All graph sizes in
the executed tests are bounded; the asymptotic reduction is proved in the note.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def sfo_count(n, edges):
    """Exhaustive orientation enumeration, with a Gray-code outdegree update."""
    degrees = [0] * n
    free = []
    for u, v in edges:
        degrees[u] += 1
        if u != v:
            free.append((u, v))
    zero = degrees.count(0)
    count = int(zero == 0)
    orientation = 0
    for step in range(1, 1 << len(free)):
        j = (step & -step).bit_length() - 1
        u, v = free[j]
        if (orientation >> j) & 1:
            u, v = v, u
        if degrees[u] == 1:
            zero += 1
        degrees[u] -= 1
        if degrees[v] == 0:
            zero -= 1
        degrees[v] += 1
        orientation ^= 1 << j
        count += zero == 0
    return count


def subdivide(n, edges, length):
    assert length >= 3
    out, next_vertex = [], n
    for u, v in edges:
        path = [u] + list(range(next_vertex, next_vertex + length - 1)) + [v]
        next_vertex += length - 1
        out.extend(zip(path, path[1:]))
    assert all(u != v for u, v in out)
    assert len({tuple(sorted(e)) for e in out}) == len(out)
    return next_vertex, tuple(out)


def state_polynomial(n, edges):
    """Directly enumerate the three local edge states, not the subdivision."""
    coefficients = [0] * (len(edges) + 1)
    for states in product(range(3), repeat=len(edges)):
        outgoing = set()
        for (u, v), state in zip(edges, states):
            if state:
                outgoing.add(u if state == 1 else v)
        if len(outgoing) == n:
            coefficients[states.count(0)] += 1
    return coefficients


def evaluate(coefficients, z):
    value = 0
    for coefficient in reversed(coefficients):
        value = value * z + coefficient
    return value


def interpolate_zero(points):
    value = Fraction(0)
    for i, (x, y) in enumerate(points):
        term = Fraction(y)
        for j, (other, _) in enumerate(points):
            if j != i:
                term *= Fraction(-other, x - other)
        value += term
    return value


def main():
    local_cases = 0
    for length in range(1, 9):
        effects = Counter()
        for signs in product((-1, 1), repeat=length):
            if any(a == 1 and b == -1 for a, b in zip(signs, signs[1:])):
                continue
            effects[(signs[0] == 1, signs[-1] == -1)] += 1
        expected = {(True, False): 1, (False, True): 1}
        if length > 1:
            expected[(False, False)] = length - 1
        assert effects == expected
        local_cases += 1

    examples = [
        ('empty_graph', 0, ()),
        ('isolated_vertex', 1, ()),
        ('single_edge', 2, ((0, 1),)),
        ('single_loop', 1, ((0, 0),)),
        ('two_parallel_edges', 2, ((0, 1), (0, 1))),
        ('three_parallel_edges', 2, ((0, 1), (0, 1), (0, 1))),
        ('loop_and_edge', 2, ((0, 0), (0, 1))),
        ('two_loops_and_edge', 2, ((0, 0), (1, 1), (0, 1))),
        ('loop_and_parallel_edges', 2, ((0, 0), (0, 1), (0, 1))),
        ('three_loops_one_vertex', 1, ((0, 0), (0, 0), (0, 0))),
        ('triangle', 3, ((0, 1), (1, 2), (2, 0))),
        ('three_edge_path', 4, ((0, 1), (1, 2), (2, 3))),
        ('isolated_plus_parallel', 3, ((0, 1), (0, 1))),
    ]
    records, evaluations = [], 0
    maximum_edges = maximum_vertices = 0
    for name, n, edges in examples:
        coefficients = state_polynomial(n, edges)
        original_count = sfo_count(n, edges)
        loops = sum(u == v for u, v in edges)
        points = []
        for length in range(3, len(edges) + 4):
            new_n, new_edges = subdivide(n, edges, length)
            observed = sfo_count(new_n, new_edges)
            assert observed == evaluate(coefficients, length - 1)
            points.append((length - 1, observed))
            evaluations += 1
            maximum_edges = max(maximum_edges, len(new_edges))
            maximum_vertices = max(maximum_vertices, new_n)
        constant = interpolate_zero(points)
        assert constant.denominator == 1
        assert constant == coefficients[0] == (1 << loops) * original_count
        records.append({'name': name, 'source_vertices': n,
                        'source_edges': len(edges), 'source_loops': loops,
                        'source_sfo_count': original_count,
                        'state_polynomial_coefficients_low_to_high': coefficients,
                        'interpolated_constant': int(constant)})

    result = {'status': 'PASS', 'local_path_orientation_tables': local_cases,
              'multigraph_cases': len(examples),
              'exhaustive_subdivided_simple_graph_counts': evaluations,
              'exact_constant_interpolations': len(examples),
              'maximum_subdivided_edges': maximum_edges,
              'maximum_subdivided_vertices': maximum_vertices,
              'cases': records,
              'scope': 'Exact finite identity checks; the polynomial-time Turing reduction is proved in the accompanying note.'}
    path = Path(__file__).with_name('sfo_subdivision_results.json')
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

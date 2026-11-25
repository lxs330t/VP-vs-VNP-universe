#!/usr/bin/env python3
"""Exact finite checks for graph cumulants and prefix-weight inequalities.

These computations audit identities on finite examples.  They do not replace
the symbolic proofs or establish a general circuit or border-rank bound.
Only the Python standard library is required.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
import json
import random


def add_scaled(dst, src, scalar):
    for key, value in src.items():
        dst[key] += scalar * value
        if not dst[key]:
            del dst[key]


def edge_multiply(left, right):
    """Each edge has a square-zero augmentation subspace."""
    out = defaultdict(Fraction)
    for aa, av in left.items():
        for bb, bv in right.items():
            if any(a and b for a, b in zip(aa, bb)):
                continue
            out[tuple(a or b for a, b in zip(aa, bb))] += av * bv
    return {key: val for key, val in out.items() if val}


def connected(vertices, edges):
    if not vertices:
        return False
    reached = {next(iter(vertices))}
    while True:
        new = set(reached)
        for u, v in edges:
            if u in vertices and v in vertices and (u in reached or v in reached):
                new.update((u, v))
        if new == reached:
            return reached == vertices
        reached = new


def verify_graph_log(vcount, edges, n):
    k = len(edges)
    moment = {}
    expected = {}
    for labels in product(range(n), repeat=vcount):
        coordinate = tuple(labels[u] * n + labels[v] for u, v in edges)
        assert coordinate not in moment, "Graph must have no isolated vertices."
        moment[coordinate] = Fraction(1)
        changed = {v for v, label in enumerate(labels) if label}
        if connected(changed, edges):
            expected[coordinate] = Fraction(1)
    augmentation = dict(moment)
    del augmentation[(0,) * k]
    power = augmentation
    logarithm = defaultdict(Fraction)
    for q in range(1, k + 1):
        add_scaled(logarithm, power, Fraction((-1) ** (q + 1), q))
        power = edge_multiply(power, augmentation)
        if not power:
            break
    assert dict(logarithm) == expected, (vcount, edges, n)


def graph_checks():
    count = 0
    for vcount in (2, 3, 4):
        all_edges = list(combinations(range(vcount), 2))
        for bits in product((0, 1), repeat=len(all_edges)):
            edges = [edge for bit, edge in zip(bits, all_edges) if bit]
            if {v for edge in edges for v in edge} != set(range(vcount)):
                continue
            for n in (2, 3):
                verify_graph_log(vcount, edges, n)
                count += 1
    five_vertex_examples = [
        [(0, 1), (1, 2), (2, 3), (3, 4)],
        [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)],
        [(0, 1), (0, 2), (0, 3), (0, 4)],
        list(combinations(range(5), 2)),
    ]
    for edges in five_vertex_examples:
        for n in (2, 3):
            verify_graph_log(5, edges, n)
            count += 1
    return count


def combinatorial_prefix_checks():
    count = 0
    sharp = 0
    weights = (-1, 0, 1)
    for h in (1, 2, 3):
        all_valuations = [
            dict(zip(weights, vals))
            for vals in product(range(h + 2), repeat=3)
            if 0 in vals
        ]
        # The sentinel h+1 means absent, which cannot affect the prefix/output.
        for u in all_valuations:
            for v in all_valuations:
                prefix = {a + b for a in weights for b in weights if u[a] + v[b] < h}
                possible = {a for a in weights if u[a] + v[-a] <= h}
                assert len(possible) <= len(prefix) + 1
                sharp += len(possible) == len(prefix) + 1
                count += 1
    assert sharp
    return count, sharp


def actual_polynomial_prefix_checks(trials=2000, seed=20261105):
    rng = random.Random(seed)
    for _ in range(trials):
        h = rng.randrange(1, 6)
        pweights = sorted(rng.sample(range(-8, 9), rng.randrange(2, 10)))
        qweights = sorted(rng.sample(range(-8, 9), rng.randrange(2, 10)))
        u = {a: rng.randrange(h + 2) for a in pweights}
        v = {b: rng.randrange(h + 2) for b in qweights}
        u[rng.choice(pweights)] = 0
        v[rng.choice(qweights)] = 0
        ap = {}
        bp = {}
        for weight, order in u.items():
            ap[weight] = [0] * (h + 1)
            if order <= h:
                ap[weight][order] = rng.choice((-2, -1, 1, 2))
                for degree in range(order + 1, h + 1):
                    ap[weight][degree] = rng.randrange(-2, 3)
        for weight, order in v.items():
            bp[weight] = [0] * (h + 1)
            if order <= h:
                bp[weight][order] = rng.choice((-2, -1, 1, 2))
                for degree in range(order + 1, h + 1):
                    bp[weight][degree] = rng.randrange(-2, 3)
        prefix_actual = set()
        output_pairs = set()
        for a in pweights:
            for b in qweights:
                coefficients = [
                    sum(ap[a][j] * bp[b][degree - j] for j in range(degree + 1))
                    for degree in range(h + 1)
                ]
                if any(coefficients[:h]):
                    prefix_actual.add(a + b)
                if a + b == 0 and coefficients[h]:
                    output_pairs.add(a)
        prefix_valuation = {a + b for a in pweights for b in qweights if u[a] + v[b] < h}
        possible_pairs = {a for a in pweights if -a in v and u[a] + v[-a] <= h}
        assert prefix_actual == prefix_valuation
        assert output_pairs <= possible_pairs
        assert len(possible_pairs) <= len(prefix_actual) + 1
        # A degree-three ramification preserves exactly the prefix weight set.
        ramified = {a + b for a in pweights for b in qweights if 3*u[a] + 3*v[b] < 3*h}
        assert ramified == prefix_actual
    return trials


def mask_multiply(left, right):
    out = defaultdict(Fraction)
    for a, av in left.items():
        for b, bv in right.items():
            if not a & b:
                out[a | b] += av * bv
    return {key: val for key, val in out.items() if val}


def permutation_sign(perm):
    inv = sum(perm[i] > perm[j] for i in range(len(perm)) for j in range(i + 1, len(perm)))
    return (-1) ** inv


def determinant_cycle_checks(trials=30, seed=20261106):
    rng = random.Random(seed)
    for test in range(trials):
        k = 1 + test % 5
        matrix = [[1 if test < 5 else rng.randrange(-2, 3) for _ in range(k)] for _ in range(k)]
        det = {0: Fraction(1)}
        cycle_expected = {}
        for size in range(1, k + 1):
            for subset in combinations(range(k), size):
                mask = sum(1 << i for i in subset)
                principal = 0
                cycles = 0
                for perm in permutations(range(size)):
                    value = 1
                    for i, j in enumerate(perm):
                        value *= matrix[subset[i]][subset[j]]
                    principal += permutation_sign(perm) * value
                    seen, at = set(), 0
                    while at not in seen:
                        seen.add(at)
                        at = perm[at]
                    if len(seen) == size:
                        cycles += value
                if principal:
                    det[mask] = Fraction(principal)
                if cycles:
                    cycle_expected[mask] = Fraction((-1) ** (size + 1) * cycles)
        aug = {mask: coef for mask, coef in det.items() if mask}
        power = aug
        logdet = defaultdict(Fraction)
        for q in range(1, k + 1):
            add_scaled(logdet, power, Fraction((-1) ** (q + 1), q))
            power = mask_multiply(power, aug)
        assert dict(logdet) == cycle_expected
    return trials


if __name__ == '__main__':
    comb_count, sharp_count = combinatorial_prefix_checks()
    results = {
        "status": "all exact finite checks passed",
        "graph_cumulant_instances": graph_checks(),
        "prefix_valuation_instances": comb_count,
        "prefix_sharp_instances": sharp_count,
        "actual_polynomial_prefix_instances": actual_polynomial_prefix_checks(),
        "determinant_cycle_instances": determinant_cycle_checks(),
        "scope": "finite sanity checks; not substitutes for the general proofs",
    }
    print(json.dumps(results, indent=2, ensure_ascii=False))

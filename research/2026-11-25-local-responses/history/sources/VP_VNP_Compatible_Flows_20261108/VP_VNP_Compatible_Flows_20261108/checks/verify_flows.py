"""Exact small checks of support-flow feasibility and order-lift ranks.

These finite rational checks do not prove an asymptotic lower bound.
Run with Python 3 and SymPy; no network or random floating point is used.
"""
from itertools import product
import json
import sympy as sp


K = 3
ASSIGNMENTS = tuple(product(range(2), repeat=K))
TYPES = tuple(range(1 << K))


def positions(mask):
    return tuple(i for i in range(K) if mask & (1 << i))


def tensor(coordinates):
    return sp.Matrix([coordinates.get(a, 0) for a in ASSIGNMENTS])


def flatten(v, mask):
    side, other = positions(mask), positions(7 ^ mask)
    rows = tuple(product(range(2), repeat=len(side)))
    cols = tuple(product(range(2), repeat=len(other)))
    index = {a: i for i, a in enumerate(ASSIGNMENTS)}
    def entry(i, j):
        assignment = [0] * K
        for p, a in zip(side, rows[i]):
            assignment[p] = a
        for p, a in zip(other, cols[j]):
            assignment[p] = a
        return v[index[tuple(assignment)]]
    return sp.Matrix(len(rows), len(cols), entry)


def edge_vector(mask, edge, u, x, w):
    left = positions(mask)
    right = positions(7 ^ (mask | (1 << edge)))
    def coordinate(a):
        ui = sum(a[p] << (len(left) - 1 - j) for j, p in enumerate(left))
        wi = sum(a[p] << (len(right) - 1 - j) for j, p in enumerate(right))
        return u[ui] * x[a[edge]] * w[wi]
    return sp.Matrix([coordinate(a) for a in ASSIGNMENTS])


def flow_system(frontiers):
    left, right, ranks = {}, {}, {}
    for s in TYPES:
        m = flatten(frontiers[s], s)
        left[s] = m.columnspace()
        right[s] = [row.T for row in m.rowspace()]
        ranks[s] = m.rank()
    constraints = [('out', s) for s in TYPES if s != 7]
    constraints += [('in', s) for s in TYPES if s != 0]
    block = {key: j for j, key in enumerate(constraints)}
    columns = []
    for s in TYPES:
        for e in range(K):
            if s & (1 << e):
                continue
            t = s | (1 << e)
            for u, w, a in product(left[s], right[t], range(2)):
                x = sp.eye(2)[:, a]
                g = edge_vector(s, e, u, x, w)
                column = sp.zeros(8 * len(constraints), 1)
                for key in [('out', s), ('in', t)]:
                    j = 8 * block[key]
                    column[j:j + 8, 0] = g
                columns.append(column)
    matrix = sp.Matrix.hstack(*columns)
    rhs = sp.Matrix.vstack(*(frontiers[s] for _, s in constraints))
    rank = matrix.rank()
    augmented = matrix.row_join(rhs).rank()
    return {
        'native_ranks': {str(s): ranks[s] for s in TYPES},
        'equations': matrix.rows,
        'unknowns': matrix.cols,
        'rank': rank,
        'augmented_rank': augmented,
        'feasible': rank == augmented,
    }


def hankel_ranks(words):
    """words maps tuples of (group, label) to rational coefficients."""
    groups = sorted({letter[0] for word in words for letter in word})
    ranks = {}
    for mask in range(1 << len(groups)):
        subset = {g for i, g in enumerate(groups) if mask & (1 << i)}
        length = len(subset)
        selected = [(w[:length], w[length:], c) for w, c in words.items()
                    if {t[0] for t in w[:length]} == subset]
        if not selected:
            ranks[str(mask)] = 0
            continue
        rows = sorted({a for a, _, _ in selected})
        cols = sorted({b for _, b, _ in selected})
        ri, ci = {x: i for i, x in enumerate(rows)}, {x: i for i, x in enumerate(cols)}
        m = sp.zeros(len(rows), len(cols))
        for a, b, c in selected:
            m[ri[a], ci[b]] += c
        ranks[str(mask)] = m.rank()
    return {'ranks': ranks, 'total': sum(ranks.values())}


def word_lifts():
    def w(s):
        return tuple((a, 0) for a in s)
    examples = {
        'non_invariant_kernel': {w('xyz'): 1, w('xzy'): -1, w('yxz'): 1},
        'compressed': {w('yxz'): 1},
        'locally_reduced_not_optimal': {w('xyz'): 1, w('yzx'): 1, w('zxy'): -1},
        'globally_smaller': {w('xyz'): 1},
    }
    out = {name: hankel_ranks(q) for name, q in examples.items()}
    assert [v['total'] for v in out.values()] == [6, 4, 8, 4]
    return out


def two_group_classification():
    examples = [sp.Matrix([[1, 7], [0, 0]]),
                sp.Matrix([[1, 1], [1, 1]]) / 2,
                sp.Matrix([[1, 2, 0], [0, 0, 1], [1, 0, 1]])]
    out = []
    for c in examples:
        n = c.rows
        q = {}
        for a, b in product(range(n), repeat=2):
            if c[a, b]:
                q[(('x', a), ('y', b))] = c[a, b]
            d = sp.eye(n)[a, b] - c[a, b]
            if d:
                q[(('y', b), ('x', a))] = d
        state = hankel_ranks(q)['total']
        defect_rank = (c*c - c).rank()
        assert state == n + 2 + defect_rank
        out.append({'n': n, 'state_count': state, 'idempotency_defect_rank': defect_rank})
    return out


def main():
    p = tensor({(0, 0, 0): 1})
    fake = {
        0: p, 7: p,
        1: tensor({(0, 1, 1): 1}),
        2: tensor({(0, 1, 1): -1, (1, 1, 0): 1}),
        4: tensor({(0, 0, 0): 1, (1, 1, 0): -1}),
        3: p/3, 5: p/3, 6: p/3,
    }
    for level in range(4):
        assert sum((fake[s] for s in TYPES if s.bit_count() == level), sp.zeros(8, 1)) == p
    good = {s: p/sp.binomial(3, s.bit_count()) for s in TYPES}
    bad_result, good_result = flow_system(fake), flow_system(good)
    assert set(bad_result['native_ranks'].values()) == {1}
    assert not bad_result['feasible']
    assert good_result['feasible']
    report = {
        'arithmetic': 'exact rational SymPy',
        'fake_frontiers': bad_result,
        'compatible_control': good_result,
        'word_lift_examples': word_lifts(),
        'two_group_classification': two_group_classification(),
        'all_checks_passed': True,
    }
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()

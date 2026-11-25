#!/usr/bin/env python3
"""Exact finite checks for the common-source kernel bounds.

The general theorem is proved in homological.md. This script checks the
coefficient indexing, ambient-dimension-free inequality, evaluation injection,
explicit first-jet reconstruction, global joint budget, and determinant
extremizers over exact rational arithmetic. It is not an asymptotic proof.
"""
from __future__ import annotations

import itertools
import json
import math
import random
import sympy as sp

RNG = random.Random(20261109)


def tuples(N, t):
    return list(itertools.product(range(N), repeat=t))


def random_basis(rows, rank):
    if rank == 0:
        return sp.zeros(rows, 0)
    while True:
        F = sp.Matrix(rows, rank, lambda i, j: RNG.randrange(-2, 3))
        if F.rank() == rank:
            return F


def source_matrix(N, Fs):
    t = len(Fs)
    ri = [F.cols for F in Fs]
    labels = tuples(N, t)
    small = tuples(N, t - 1) if t else [()]
    lookup = {x: j for j, x in enumerate(small)}
    columns = [(i, a, alpha) for i in range(t) for a in range(N)
               for alpha in range(ri[i])]
    A = sp.zeros(len(labels), len(columns))
    for row, label in enumerate(labels):
        for col, (i, a, alpha) in enumerate(columns):
            if label[i] == a:
                complement = label[:i] + label[i + 1:]
                A[row, col] = Fs[i][lookup[complement], alpha]
    return A, columns


def source_eval(N, Fs, point):
    t = len(Fs)
    small = tuples(N, t - 1)
    values = []
    for i, F in enumerate(Fs):
        groups = [j for j in range(t) if j != i]
        coeff = sp.Matrix(1, len(small), lambda _, r:
                          sp.prod(point[j][a] for j, a in zip(groups, small[r])))
        values.append(coeff * F)
    return values


def derivative_eval(N, Fs, point, source, differentiated):
    """N by r_source matrix of one-group first derivatives."""
    assert source != differentiated
    t = len(Fs)
    groups = [j for j in range(t) if j != source]
    pos = groups.index(differentiated)
    out = sp.zeros(N, Fs[source].cols)
    for row, label in enumerate(tuples(N, t - 1)):
        weight = sp.prod(point[j][a] for j, a in zip(groups, label)
                         if j != differentiated)
        for alpha in range(Fs[source].cols):
            out[label[pos], alpha] += weight * Fs[source][row, alpha]
    return out


def first_jet_matrix(N, Fs, points, columns):
    t = len(Fs)
    out = sp.zeros(len(points) * t * N, len(columns))
    for q, point in enumerate(points):
        values = source_eval(N, Fs, point)
        jets = {(j, i): derivative_eval(N, Fs, point, j, i)
                for j in range(t) for i in range(t) if j != i}
        for i in range(t):
            for b in range(N):
                row = (q * t + i) * N + b
                for col, (j, a, alpha) in enumerate(columns):
                    if i == j:
                        out[row, col] = values[j][0, alpha] if a == b else 0
                    else:
                        out[row, col] = point[j][a] * jets[j, i][b, alpha]
    return out


def evaluation_library(N, Fs):
    t = len(Fs)
    ri = [F.cols for F in Fs]
    m = max(ri, default=0)
    if m == 0:
        return [], [sp.zeros(0, 0) for _ in Fs]
    for _ in range(300):
        points = [[[sp.Integer(RNG.randrange(-3, 4)) for _ in range(N)]
                   for _ in range(t)] for _ in range(m)]
        evs = [source_eval(N, Fs, p) for p in points]
        Es = [sp.Matrix.vstack(*(evs[q][i] for q in range(m)))
              for i in range(t)]
        if all(r == 0 or E[:r, :].det() != 0 for r, E in zip(ri, Es)):
            return points, Es
    raise AssertionError('No full-rank evaluation library found')


def verify_kernel_case(name, N, Fs, expected_kernel=None):
    t = len(Fs)
    ri = [F.cols for F in Fs]
    r = sum(ri)
    m = max(ri, default=0)
    assert all(F.rows == N ** (t - 1) for F in Fs)
    assert all(F.rank() == F.cols for F in Fs)
    A, columns = source_matrix(N, Fs)
    ns = A.nullspace()
    K = sp.Matrix.hstack(*ns) if ns else sp.zeros(A.cols, 0)
    kappa = K.cols
    assert kappa <= m * (r - m)
    if expected_kernel is not None:
        assert kappa == expected_kernel
    if not m:
        return dict(name=name, t=t, N=N, source_dimensions=ri,
                    kernel=kappa, bound=0, observation_injective=True,
                    first_jet_reconstruction=True)
    anchor = ri.index(m)
    points, Es = evaluation_library(N, Fs)
    rows = [(i, q, alpha) for i in range(t) if i != anchor
            for q in range(m) for alpha in range(ri[i])]
    O = sp.zeros(len(rows), len(columns))
    for row, (i, q, alpha) in enumerate(rows):
        for col, (j, a, beta) in enumerate(columns):
            if (i, alpha) == (j, beta):
                O[row, col] = points[q][i][a]
    assert (O * K).rank() == kappa
    J = first_jet_matrix(N, Fs, points, columns)
    jet_ns = J.nullspace()
    jet_kernel = sp.Matrix.hstack(*jet_ns) if jet_ns else sp.zeros(A.cols, 0)
    jet_kappa = jet_kernel.cols
    assert kappa <= jet_kappa <= m * (r-m)
    assert (O * jet_kernel).rank() == jet_kappa
    extra_points = 0
    attempts = 0
    while J.cols - J.rank() > kappa:
        attempts += 1
        assert attempts <= 300
        point = [[sp.Integer(RNG.randrange(-3, 4)) for _ in range(N)]
                 for _ in range(t)]
        candidate = sp.Matrix.vstack(J, first_jet_matrix(N, Fs, [point], columns))
        if candidate.rank() > J.rank():
            J = candidate
            extra_points += 1
    assert extra_points <= m * (r-m) - kappa
    assert J.cols - J.rank() == kappa
    # Recover all coefficients from just the observed rows and one-jets.
    coord = {triple: col for col, triple in enumerate(columns)}
    Y = {}
    for i in range(t):
        if i == anchor:
            continue
        for q in range(m):
            Y[i, q] = sp.Matrix(ri[i], kappa, lambda alpha, c:
                               sum(points[q][i][a] * K[coord[i, a, alpha], c]
                                   for a in range(N)))
    recovered = sp.zeros(len(columns), kappa)
    for i in [anchor] + [j for j in range(t) if j != anchor]:
        if ri[i] == 0:
            continue
        select = sp.zeros(ri[i], m)
        select[:, :ri[i]] = sp.eye(ri[i])
        left_inv = Es[i][:ri[i], :].inv() * select
        jets = {(j, q): derivative_eval(N, Fs, points[q], j, i)
                for j in range(t) if j != i for q in range(m)}
        for a in range(N):
            rhs = sp.zeros(m, kappa)
            for q in range(m):
                for j in range(t):
                    if j != i and ri[j]:
                        rhs[q, :] += jets[j, q][a, :] * Y[j, q]
            coeff = -left_inv * rhs
            for alpha in range(ri[i]):
                recovered[coord[i, a, alpha], :] = coeff[alpha, :]
        if i == anchor:
            for q in range(m):
                Y[i, q] = sp.Matrix(ri[i], kappa, lambda alpha, c:
                                   sum(points[q][i][a] * recovered[coord[i, a, alpha], c]
                                       for a in range(N)))
    assert recovered == K
    for i in range(t):
        pieces = [derivative_eval(N, Fs, points[q], j, i)
                  for j in range(t) if j != i for q in range(m)]
        free_support = sp.Matrix.hstack(*pieces) if pieces else sp.zeros(N, 0)
        components = sp.Matrix(N, ri[i] * kappa, lambda a, c:
                              K[coord[i, a, c // kappa], c % kappa]) if kappa else sp.zeros(N, 0)
        assert sp.Matrix.hstack(free_support, components).rank() == free_support.rank()
    return dict(name=name, t=t, N=N, source_dimensions=ri,
                kernel=kappa, bound=m * (r - m),
                observation_dimension=O.rows, observation_injective=True,
                initial_jet_kernel=jet_kappa, extra_points_for_exact_kernel=extra_points,
                finite_jet_certificate_exact=True,
                first_jet_reconstruction=True, common_free_factor_support=True)


def perm_sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p))
                       for j in range(i + 1, len(p)))


def hilbert_burch_sources(t, N=None):
    r = t - 1
    N = N or r
    assert N >= r
    labels = tuples(N, r)
    lookup = {p: j for j, p in enumerate(labels)}
    Fs = []
    for i in range(t):
        f = sp.zeros(N ** r, 1)
        for p in itertools.permutations(range(r)):
            f[lookup[p], 0] = (-1) ** i * perm_sign(p)
        Fs.append(f)
    return Fs


def verify_hb_gram(t, N=None):
    r = t - 1
    N = N or r
    Fs = hilbert_burch_sources(t, N)
    A, cols = source_matrix(N, Fs)
    G = A.T * A / sp.factorial(r)
    for i, (source, a, _) in enumerate(cols):
        for j, (source2, b, _) in enumerate(cols):
            if i == j:
                expected = 1
            elif a == b and a < r and source != source2:
                expected = -sp.Rational(1, r)
            else:
                expected = 0
            assert G[i, j] == expected
    assert G.rank() == t * N - r
    for size in range(t):
        for subset in itertools.combinations(range(t), size):
            idx = [i for i, (source, _, _) in enumerate(cols) if source in subset]
            assert G.extract(idx, idx).rank() == size * N
    return dict(t=t, N=N, kernel=r, source_rank=t*N-r,
                all_proper_source_families_direct=True, exact_simplex_gram=True)


def verify_hb_abp(t):
    r = t - 1
    E = frozenset(range(t))
    x = {(i, a): sp.Symbol(f'x{i}_{a}') for i in range(t) for a in range(r)}
    variables = list(x.values())
    X = sp.Matrix(r, t, lambda a, i: x[i, a])
    cof = [(-1)**i * X[:, [j for j in range(t) if j != i]].det()
           for i in range(t)]
    types, bases = {}, {}
    for j in range(r + 1):
        ts = [frozenset(range(j))] + [frozenset(set(range(j + 1)) - {i})
                                      for i in range(j)]
        for S in ts:
            types[S] = j
            bases[S] = list(itertools.combinations(range(r), j))
    types[E], bases[E] = t, [()]
    B, weight_count = {}, 0
    for S, j in types.items():
        if j >= r:
            continue
        nexts = [j, j + 1] if S == frozenset(range(j)) else [j + 1]
        for e in nexts:
            T = S | {e}
            mat = sp.zeros(len(bases[T]), len(bases[S]))
            idx = {J: i for i, J in enumerate(bases[T])}
            for c, J in enumerate(bases[S]):
                for a in range(r):
                    if a not in J:
                        K = tuple(sorted(J + (a,)))
                        mat[idx[K], c] = (-1)**sum(b > a for b in J) * x[e, a]
            B[S, e] = mat
            weight_count += sum(v != 0 for v in mat)
    for i in range(t):
        B[E - {i}, i] = sp.Matrix([[(-1)**i * (i+1) * x[i, 0]]])
        weight_count += 1
    u = {frozenset(): sp.Matrix([1])}
    for j in range(1, t + 1):
        for T in [S for S in types if types[S] == j]:
            out = sp.zeros(len(bases[T]), 1)
            for (S, e), mat in B.items():
                if S | {e} == T:
                    out += mat * u[S]
            u[T] = out.applyfunc(sp.expand)
    h = {E: sp.Matrix([[1]])}
    for j in range(r, -1, -1):
        for S in [S for S in types if types[S] == j]:
            out = sp.zeros(1, len(bases[S]))
            for (S0, e), mat in B.items():
                if S0 == S:
                    out += h[S | {e}] * mat
            h[S] = out.applyfunc(sp.expand)
    M = sp.Matrix([[(i+1) * x[i, 0] for i in range(t)]] +
                  [[x[i, a] for i in range(t)] for a in range(r)])
    assert sp.expand(u[E][0] - M.det()) == 0 and u[E][0] != 0
    def row_degree_set(poly):
        out = set()
        for mon, coeff in sp.Poly(poly, *variables).as_dict().items():
            if coeff:
                out.add(tuple(sum(mon[i*r+a] for i in range(t)) for a in range(r)))
        return out
    for S in types:
        for response in [u[S], h[S]]:
            ds = [row_degree_set(poly) for poly in response]
            assert all(len(d) == 1 for d in ds)
            assert len({next(iter(d)) for d in ds}) == len(ds)
    for i in range(t):
        assert sp.expand(u[E - {i}][0] - (-1)**i * cof[i]) == 0
    states = sum(len(v) for v in bases.values())
    assert states == (t+1) * 2**(t-2) + 1
    assert weight_count == t + (t-1)*(t+2)*sp.Rational(2)**(t-3)
    return dict(t=t, states=states, scalar_transitions=weight_count,
                determinant_output=True, forward_saturated=True,
                backward_saturated=True)


def verify_global_budget(k=3, N=2):
    subsets = [frozenset(s) for j in range(k+1)
               for s in itertools.combinations(range(k), j)]
    dims = {S: min(2, N**len(S), N**(k-len(S))) for S in subsets}
    U = {S: random_basis(N**len(S), dims[S]) for S in subsets}
    W = {S: random_basis(N**(k-len(S)), dims[S]) for S in subsets}
    E = frozenset(range(k))
    plus = minus = 0
    for T in subsets:
        if T:
            Fs = [U[T - {e}] for e in sorted(T)]
            A, _ = source_matrix(N, Fs)
            plus += A.cols - A.rank()
        if T != E:
            Fs = [W[T | {e}] for e in sorted(E-T)]
            A, _ = source_matrix(N, Fs)
            minus += A.cols - A.rank()
    J = sum(dims[A]*dims[B] for i, A in enumerate(subsets) for B in subsets[i+1:]
            if len(A) == len(B) and len(A ^ B) == 2)
    R = sum(dims.values())
    assert plus <= J and minus <= J
    assert plus + minus <= 2*J <= R*R - sum(d*d for d in dims.values())
    return dict(k=k, N=N, R=R, forward_kernels=plus,
                backward_kernels=minus, johnson_pair_budget=J,
                double_budget=2*J, R_squared_minus_diagonal=R*R-sum(d*d for d in dims.values()))


def main():
    cases = []
    specifications = [
        ('zero_sources', 3, 2, [0, 0, 0]),
        ('one_group', 1, 3, [1]),
        ('one_active_source', 3, 2, [0, 2, 0]),
        ('two_source_sharp', 2, 3, [2, 3]),
        ('random_rank_one_spurious_jets', 3, 2, [1, 1, 1]),
        ('random_3x2_222', 3, 2, [2, 2, 2]),
        ('random_3x2_123', 3, 2, [1, 2, 3]),
        ('all_full_sources', 3, 2, [4, 4, 4]),
        ('random_4x2_2211', 4, 2, [2, 2, 1, 1]),
    ]
    for name, t, N, rs in specifications:
        Fs = [random_basis(N**(t-1), ri) for ri in rs]
        expected = rs[0]*rs[1] if t == 2 else None
        cases.append(verify_kernel_case(name, N, Fs, expected))
    for t in range(2, 6):
        cases.append(verify_kernel_case(f'hilbert_burch_t{t}', t-1,
                                       hilbert_burch_sources(t), t-1))
    cases.append(verify_kernel_case('hilbert_burch_ambient_embedding', 5,
                                   hilbert_burch_sources(3, 5), 2))
    output = dict(all_checks_passed=True, kernel_cases=cases,
                  gram_cases=[verify_hb_gram(t) for t in range(2, 6)] + [verify_hb_gram(3, 5)],
                  true_abp_cases=[verify_hb_abp(t) for t in range(2, 6)],
                  joint_budget=verify_global_budget())
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

"""Deterministic exact checks; Python 3.9+, standard library only.

These checks verify small polynomial identities, not asymptotic lower bounds.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial


def matchsum(y, h):
    n = len(y)
    if h > n:
        return 0
    total = 0
    for rows in combinations(range(n), h):
        for cols in permutations(range(n), h):
            term = 1
            for i, j in zip(rows, cols):
                term *= y[i][j]
            total += term
    return total


def coefficients(u, h):
    r = len(u[0])
    zero = (0,) * r
    out = {zero: 1}
    for row in u:
        nxt = dict(out)
        for alpha, coeff in out.items():
            if sum(alpha) == h:
                continue
            for b in range(r):
                beta = list(alpha)
                beta[b] += 1
                beta = tuple(beta)
                nxt[beta] = nxt.get(beta, 0) + coeff * row[b]
        out = nxt
    return out


def low_rank_check():
    count = 0
    for n in range(1, 6):
        for r in range(1, 4):
            u = [[(3*i + 2*b + i*b) % 7 - 3 for b in range(r)]
                 for i in range(n)]
            w = [[(i + 5*b + i*b + 1) % 9 - 4 for b in range(r)]
                 for i in range(n)]
            y = [[sum(u[i][b]*w[j][b] for b in range(r))
                  for j in range(n)] for i in range(n)]
            for h in range(n + 1):
                a, b = coefficients(u, h), coefficients(w, h)
                rhs = 0
                for alpha, value in a.items():
                    if sum(alpha) != h:
                        continue
                    factor = 1
                    for x in alpha:
                        factor *= factorial(x)
                    rhs += factor * value * b.get(alpha, 0)
                assert matchsum(y, h) == rhs, ('rank', n, r, h)
                count += 1
    print(f'PASS low-rank factor identity: {count} exact cases')


def small_order_check():
    count = 0
    for n in range(1, 6):
        y = [[(3*i + 5*j + i*j + 1) % 11 - 5 for j in range(n)]
             for i in range(n)]
        rows = list(map(sum, y))
        cols = [sum(y[i][j] for i in range(n)) for j in range(n)]
        total = sum(rows)
        q2 = sum(x*x for row in y for x in row)
        q3 = sum(x*x*x for row in y for x in row)
        rhs2 = total**2 - sum(x*x for x in rows+cols) + q2
        rhs3 = (total**3 - 3*total*sum(x*x for x in rows+cols)
                + 2*sum(x**3 for x in rows+cols) + 3*total*q2
                + 6*sum(y[i][j]*rows[i]*cols[j]
                        for i in range(n) for j in range(n))
                - 6*sum(y[i][j]**2*(rows[i]+cols[j])
                        for i in range(n) for j in range(n)) + 4*q3)
        assert rhs2 == 2*matchsum(y, 2), ('R2', n)
        assert rhs3 == 6*matchsum(y, 3), ('R3', n)
        count += 2
    print(f'PASS R2 and R3 formulas: {count} exact cases')


def pad_matrix(y, t, u):
    n = len(y)
    out = [[0]*(n+t) for _ in range(n+t)]
    for i in range(n):
        out[i][:n] = y[i][:]
    for i in range(t):
        out[n+i][n+i] = u
    return out


def padding_check():
    count = 0
    for n in range(1, 4):
        y = [[1 + 2*i - 3*j + i*j for j in range(n)] for i in range(n)]
        for h in range(n+1):
            for t in range(3):
                values = [matchsum(pad_matrix(y, t, j), h+t)
                          for j in range(t+1)]
                leading = sum(Fraction((-1)**(t-j)*comb(t, j), factorial(t))*v
                              for j, v in enumerate(values))
                assert leading == matchsum(y, h), ('padding', n, h, t)
                count += 1
    print(f'PASS isolated-edge padding with exact interpolation: {count} cases')


def tensor_incidence_check():
    # Compare full symbolic monomial Counters for a triangle with bond dimension 2.
    edges = [(0, 1), (0, 2), (1, 2)]
    incident = [[e for e, uv in enumerate(edges) if v in uv] for v in range(3)]
    direct = Counter()
    for edge_labels in product(range(2), repeat=3):
        mon = tuple((v, tuple(edge_labels[e] for e in incident[v])) for v in range(3))
        direct[mon] += 1
    domain = list(product(range(2), repeat=2))
    via_incidence = Counter()
    for left_labels in product(domain, repeat=3):
        for right_labels in product(range(2), repeat=3):
            if all(left_labels[v][incident[v].index(e)] == right_labels[e]
                   for e, uv in enumerate(edges) for v in uv):
                mon = tuple((v, left_labels[v]) for v in range(3))
                via_incidence[mon] += 1
    assert direct == via_incidence
    assert len(direct) == 8 and all(x == 1 for x in direct.values())
    print('PASS graph-tensor incidence projection: all 8 symbolic monomials, 512 assignments')


def explicit_bound_check():
    # Only checks the arithmetic constants in the geometry inequality on K4.
    d, delta, gamma, edge_count, m = 4, 3, 1, 6, 288
    root_d = 2
    u = Fraction(1, delta*root_d)
    b = Fraction(m*root_d, 4)
    change = -2*m*u*root_d + edge_count*m*u*u + 2*u*b
    assert change == Fraction(-gamma*m, delta) == -96
    selection = 2*edge_count*d
    assert change + selection < 0
    wanted, bad1, bad2 = (1,1,1,1), (2,0,0,2), (0,2,2,0)
    assert all(2*a == b+c for a, b, c in zip(wanted, bad1, bad2))
    # Edge order: (L1,R1),(L1,R2),(L2,R1),(L2,R2).
    def margins(x):
        return (x[0]+x[1], x[2]+x[3], x[0]+x[2], x[1]+x[3])
    assert margins(wanted) == margins(bad1) == margins(bad2)
    print('PASS geometry constant arithmetic and C4 valuation obstruction')


if __name__ == '__main__':
    low_rank_check()
    small_order_check()
    padding_check()
    tensor_incidence_check()
    explicit_bound_check()
    print('All additional checks passed. The asymptotic theorem is not a numerical claim.')

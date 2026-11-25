"""Exact finite checks. These do not replace the general proofs.

Only Python's standard library is used. Main check: several noncommuting,
nonorthogonal row projections admit one common polynomial matching all
retained permanent jets, by projection in a symmetric-power space.
"""
from fractions import Fraction as F
from math import factorial, comb
from itertools import permutations, combinations
import json


def monomials(n, degree):
    if n == 1:
        return [(degree,)]
    return [(k,) + t for k in range(degree + 1)
            for t in monomials(n - 1, degree - k)]


def poly_mul(a, b, z_limit=None, squarefree=False):
    out = {}
    for u, x in a.items():
        for v, y in b.items():
            w = tuple(i + j for i, j in zip(u, v))
            if z_limit is not None and w[-1] >= z_limit:
                continue
            if squarefree and max(w, default=0) > 1:
                continue
            out[w] = out.get(w, F(0)) + x * y
    return {u: x for u, x in out.items() if x}


def matmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(x) for x in zip(*a)]


def matvec(a, v):
    return [sum((x * y for x, y in zip(row, v)), F(0)) for row in a]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def add_matrices(a, b):
    return [[x + y for x, y in zip(u, v)] for u, v in zip(a, b)]


def solve(a, b):
    n = len(a)
    c = [list(row) + [x] for row, x in zip(a, b)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if c[i][j])
        c[j], c[pivot] = c[pivot], c[j]
        z = c[j][j]
        c[j] = [v / z for v in c[j]]
        for i in range(n):
            if i != j and c[i][j]:
                z = c[i][j]
                c[i] = [v - z * w for v, w in zip(c[i], c[j])]
    return [c[i][-1] for i in range(n)]


def independent_columns(columns):
    echelon = {}
    chosen = []
    for original in columns:
        v = list(original)
        for p in sorted(echelon):
            if v[p]:
                z = v[p]
                v = [a - z * b for a, b in zip(v, echelon[p])]
        p = next((i for i, x in enumerate(v) if x), None)
        if p is not None:
            z = v[p]
            echelon[p] = [x / z for x in v]
            chosen.append(list(original))
    return chosen


def rank_one(u, v):
    denominator = sum(x * y for x, y in zip(u, v))
    assert denominator
    return [[F(x * y, denominator) for y in v] for x in u]


def jet_operators(p, degree, length):
    """rho(P+z(I-P)) on homogeneous polynomials of degree 'degree'."""
    n = len(p)
    complement = [[F(i == j) - p[i][j] for j in range(n)] for i in range(n)]
    return curve_jet_operators([p, complement], degree, length)


def curve_jet_operators(curve, degree, length):
    """Coefficient operators of rho(sum z^j A_j), with exact arithmetic."""
    p = curve[0]
    n = len(p)
    basis = monomials(n, degree)
    where = {u: i for i, u in enumerate(basis)}
    d = len(basis)
    operators = [[[F(0) for _ in range(d)] for _ in range(d)]
                 for _ in range(length)]
    forms = []
    for i in range(n):
        form = {}
        for j in range(n):
            for zpower, matrix in enumerate(curve):
                c = matrix[i][j]
                if c:
                    e = [0] * (n + 1)
                    e[j], e[-1] = 1, zpower
                    form[tuple(e)] = c
        forms.append(form)
    for col, alpha in enumerate(basis):
        f = {(0,) * (n + 1): F(1)}
        for i, power in enumerate(alpha):
            for _ in range(power):
                f = poly_mul(f, forms[i], z_limit=length)
        for exponent, coefficient in f.items():
            operators[exponent[-1]][where[exponent[:-1]]][col] = coefficient
    return basis, operators


def fischer_weights(basis):
    result = []
    for alpha in basis:
        v = 1
        for a in alpha:
            v *= factorial(a)
        result.append(F(v))
    return result


def fischer_adjoint(t, weights):
    return [[t[j][i] * weights[j] / weights[i]
             for j in range(len(t))] for i in range(len(t))]


def polar_at(coeffs, basis, x):
    """[t_1...t_n] v(Xt), using squarefree t arithmetic."""
    n = len(x)
    forms = []
    for row in x:
        f = {}
        for j, c in enumerate(row):
            e = tuple(F(i == j) for i in range(n))
            if c:
                f[e] = c
        forms.append(f)
    value = F(0)
    for coefficient, alpha in zip(coeffs, basis):
        if not coefficient:
            continue
        f = {(0,) * n: F(1)}
        for i, power in enumerate(alpha):
            for _ in range(power):
                f = poly_mul(f, forms[i], squarefree=True)
        value += coefficient * f.get((1,) * n, F(0))
    return value


def common_jet_check(n, length, specs):
    projectors = [rank_one(u, v) for u, v in specs]
    for p in projectors:
        assert matmul(p, p) == p
    noncommuting = any(matmul(a, b) != matmul(b, a)
                       for a in projectors for b in projectors)
    assert noncommuting
    all_operators = []
    all_columns = []
    basis = None
    for p in projectors:
        basis, operators = jet_operators(p, n, length)
        weights = fischer_weights(basis)
        t = [[F(0) for _ in basis] for _ in basis]
        for k, e in enumerate(operators):
            t = add_matrices(t, e)
            for ell, f in enumerate(operators):
                product = matmul(e, f)
                expected = e if k == ell else [[F(0) for _ in basis] for _ in basis]
                assert product == expected
        assert matmul(t, t) == t
        tadj = fischer_adjoint(t, weights)
        _, trans_ops = jet_operators(transpose(p), n, length)
        trans_t = [[F(0) for _ in basis] for _ in basis]
        for e in trans_ops:
            trans_t = add_matrices(trans_t, e)
        assert tadj == trans_t
        all_columns.extend(transpose(tadj))
        all_operators.append(operators)
    selected = independent_columns(all_columns)
    target = [F(alpha == (1,) * n) for alpha in basis]
    weights = fischer_weights(basis)
    gram = [[sum((w * a * b for w, a, b in zip(weights, u, v)), F(0))
             for v in selected] for u in selected]
    rhs = [sum((w * a * b for w, a, b in zip(weights, u, target)), F(0))
           for u in selected]
    coefficients = solve(gram, rhs)
    candidate = [sum((c * u[i] for c, u in zip(coefficients, selected)), F(0))
                 for i in range(len(basis))]
    residual = [a - b for a, b in zip(candidate, target)]
    for operators in all_operators:
        for e in operators:
            assert not any(matvec(e, residual))
    # The same candidate works for arbitrary higher curve coefficients,
    # and for different, non-idempotent constant matrices with the same image.
    general_curves_checked = 0
    for index, (u, unused_v) in enumerate(specs):
        row = [F((j + 2) * (index + 1)) for j in range(n)]
        a0 = [[F(u[i]) * row[j] for j in range(n)] for i in range(n)]
        assert matmul(a0, a0) != a0
        a1 = [[F((i + 1) ** 2 - (j + 1) + index) for j in range(n)]
              for i in range(n)]
        a2 = [[F((i + 2) * (j + 3) - (i == j)) for j in range(n)]
              for i in range(n)]
        general_basis, general_ops = curve_jet_operators([a0, a1, a2], n, length)
        assert general_basis == basis
        for e in general_ops:
            assert not any(matvec(e, residual))
        general_curves_checked += 1
    for offset in [0, 2]:
        x = [[F((i + 1) * (j + 2) + (i == j) + offset * (i - j))
              for j in range(n)] for i in range(n)]
        for operators in all_operators:
            for e in operators:
                assert polar_at(matvec(e, candidate), basis, x) == polar_at(
                    matvec(e, target), basis, x)
    changed = any(residual)
    assert changed, "This test is intended to exhibit a distinct interpolant."
    d_one = sum(comb(n - 1 + k - 1, k) for k in range(length))
    return {
        "n": n, "J": length, "Q": len(projectors),
        "ambient_symmetric_dimension": len(basis),
        "measurement_span_dimension": len(selected),
        "one_projection_rank": d_one,
        "projections_noncommuting": noncommuting,
        "some_projections_nonorthogonal": any(p != transpose(p) for p in projectors),
        "interpolant_differs_from_permanent": changed,
        "all_coefficient_constraints_exact": True,
        "arbitrary_higher_coefficient_curves_checked": general_curves_checked,
        "non_idempotent_constant_matrices_checked": True
    }


def elementary_controls():
    result = {}
    for n in [2, 3, 4, 6]:
        # Catalecticant of (sum x_i^2)^2 acts, up to scalar, by
        # U -> 2U + tr(U)I. Off-diagonal eigenvalue 2; diagonal block 2I+11^T.
        diagonal = [[F(2 * (i == j) + 1) for j in range(n)] for i in range(n)]
        assert len(independent_columns(transpose(diagonal))) == n
        result[str(n)] = {
            "one_auxiliary_quartic_catalecticant_rank": n * (n + 1) // 2,
            "product_mixed_coefficient_rank": 2 ** n,
            "permanent_and_determinant_derivative_space": sum(comb(n, k) ** 2 for k in range(n + 1))
        }
        assert result[str(n)]["permanent_and_determinant_derivative_space"] == comb(2*n, n)
    return result


def permutation_marginal_checks():
    """Exact global rank-one jet controls via small permutation designs."""
    cases = []
    # Cyclic shifts are 1-wise uniform. The affine group over F_5 is 2-wise
    # uniform. We only use these explicit small examples, not an existence
    # claim for unweighted designs in general.
    designs = [
        (5, 1, [tuple((i + b) % 5 for i in range(5)) for b in range(5)]),
        (5, 2, [tuple((a * i + b) % 5 for i in range(5))
                for a in range(1, 5) for b in range(5)])
    ]
    for n, k, support in designs:
        weight = F(factorial(n), len(support))
        checked = 0
        for h in range(k + 1):
            for rows in combinations(range(n), h):
                for images in permutations(range(n), h):
                    total = sum((weight for sigma in support
                                 if all(sigma[i] == j for i, j in zip(rows, images))), F(0))
                    assert total == factorial(n - h)
                    checked += 1
        # Independently compare univariate Taylor coefficients on a curve
        # with a rank-one constant matrix and arbitrary first/second terms.
        entries = [[{
            (0,): F((i + 1) * (j + 2)),
            (1,): F(i * i - 2 * j + 1),
            (2,): F((i + 2) * (j + 1) + (i == j))
        } for j in range(n)] for i in range(n)]
        def curve_value(weighted_permutations):
            total = {}
            for sigma, w in weighted_permutations:
                term = {(0,): w}
                for i in range(n):
                    term = poly_mul(term, entries[i][sigma[i]], z_limit=k + 1)
                for exponent, c in term.items():
                    total[exponent] = total.get(exponent, F(0)) + c
            return {exponent: c for exponent, c in total.items() if c}
        candidate = curve_value((sigma, weight) for sigma in support)
        target = curve_value((sigma, F(1)) for sigma in permutations(range(n)))
        assert candidate == target
        assert len(support) < factorial(n)
        cases.append({
            "n": n, "derivative_order": k, "support_size": len(support),
            "all_permutation_monomials": factorial(n),
            "partial_matching_constraints_verified": checked,
            "nonnegative_rational_weights": True,
            "all_curve_coefficients_through_order_k_match": True
        })
    boundaries = []
    for n in [3, 4]:
        k = n - 2
        rows = list(combinations(range(n), k))
        maps = list(permutations(range(n), k))
        columns = [[F(all(sigma[i] == j for i, j in zip(source, image)))
                    for source in rows for image in maps]
                   for sigma in permutations(range(n))]
        nullity = factorial(n) - len(independent_columns(columns))
        assert nullity == 1
        boundaries.append({"n": n, "k": k, "kernel_dimension": nullity})
    return {"explicit_designs": cases, "high_order_boundary": boundaries}


if __name__ == "__main__":
    cases = [
        (3, 1, [([1, 1, 0], [1, 0, 0]), ([0, 1, 1], [0, 1, 0])]),
        (3, 2, [([1, 1, 0], [1, 0, 0]), ([0, 1, 1], [0, 1, 0])]),
        (4, 3, [([1, 1, 0, 0], [1, 0, 0, 0]),
                ([0, 1, 1, 0], [0, 1, 0, 0])]),
        (4, 2, [([1, 1, 0, 0], [1, 0, 0, 0]),
                ([0, 1, 1, 0], [0, 1, 0, 0]),
                ([1, 0, 0, 1], [0, 0, 0, 1])])
    ]
    output = {
        "common_VP_interpolants": [common_jet_check(*case) for case in cases],
        "rank_controls": elementary_controls(),
        "global_rank_one_jets": permutation_marginal_checks(),
        "status": "All exact finite checks passed. General theorems are proved in report.tex."
    }
    print(json.dumps(output, indent=2))

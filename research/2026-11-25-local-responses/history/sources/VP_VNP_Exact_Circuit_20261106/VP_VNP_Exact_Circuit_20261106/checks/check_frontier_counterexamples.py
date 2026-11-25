"""Exact checks for the two C4 identities in consistency_counterexample.md.

These checks verify examples only; they are not a replacement for a general proof.
"""

import sympy as sp


def variables(n):
    table = {}
    reverse = {}
    for group in "ABCD":
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                x = sp.Symbol(f"{group}{i}{j}")
                table[group, i, j] = x
                reverse[x] = (group, i, j)
    return table, reverse


def legal_polynomial(expr, support, reverse):
    endpoints = {"A": (0, 1), "B": (1, 2), "C": (2, 3), "D": (3, 0)}
    expanded = sp.expand(expr)
    assert expanded != 0
    for term in sp.Add.make_args(expanded):
        coefficient, monomial = term.as_coeff_Mul()
        assert coefficient != 0
        labels = {}
        groups = []
        for x in sp.Mul.make_args(monomial):
            group, i, j = reverse[x]
            groups.append(group)
            for vertex, value in zip(endpoints[group], (i, j)):
                if vertex in labels and labels[vertex] != value:
                    return False
                labels[vertex] = value
        if sorted(groups) != sorted(support):
            return False
    return True


def check_semantic_consistency_counterexample():
    x, reverse = variables(3)
    a1, a2, a3 = (x["A", i, 1] for i in range(1, 4))
    b, c, d = x["B", 1, 1], x["C", 1, 1], x["D", 1, 1]
    l12 = a1 + a2
    ell = l12 + a3
    f, p2, p3 = ell * b, a2 * b, a3 * b
    a, t2, t3 = f * c, p2 * c, p3 * c
    n2, n3 = -t2, -t3
    u1, u = a + n2, a + n2 + n3
    out = u * d
    gates = [
        (l12, "A"), (ell, "A"), (f, "AB"), (p2, "AB"),
        (p3, "AB"), (a, "ABC"), (t2, "ABC"), (t3, "ABC"),
        (n2, "ABC"), (u1, "ABC"), (n3, "ABC"), (u, "ABC"),
        (out, "ABCD"),
    ]
    assert len(gates) == 13
    assert all(legal_polynomial(g, s, reverse) for g, s in gates)
    frontier = [f * c * d, -p2 * c * d, -p3 * c * d]
    assert not any(legal_polynomial(term, "ABCD", reverse) for term in frontier)
    assert sp.expand(sum(frontier) - out) == 0
    target = sum(
        x["A", i, j] * x["B", j, ell] * x["C", ell, m] * x["D", m, i]
        for i in range(1, 4) for j in range(1, 4)
        for ell in range(1, 4) for m in range(1, 4)
    )
    remainder = target - a1 * b * c * d
    assert sp.expand(out + remainder - target) == 0
    assert len(sp.Add.make_args(sp.expand(target))) == 81
    print("13 nonzero gates are semantically consistent; all 3 frontier terms are not.")
    print("Frontier cancels the two illegal monomials exactly; full C4,n=3 target verified.")


def check_strassen_c4():
    x, _ = variables(2)
    A, B, C, D = [sp.Matrix(2, 2, lambda i, j: x[g, i+1, j+1]) for g in "ABCD"]
    a11, a12, a21, a22 = list(A)
    b11, b12, b21, b22 = list(B)
    M = [
        (a11+a22)*(b11+b22), (a21+a22)*b11,
        a11*(b12-b22), a22*(b21-b11), (a11+a12)*b22,
        (a21-a11)*(b11+b12), (a12-a22)*(b21+b22),
    ]
    R = C * D
    r11, r12, r21, r22 = list(R)
    h = [r11+r22, r12-r22, r21+r22, r11+r12, r21-r11, r22, r11]
    terms = [sp.expand(m * q) for m, q in zip(M, h)]
    target = sp.trace(A * B * C * D)
    assert sp.expand(sum(terms) - target) == 0
    mu = a11 * b22 * x["C", 1, 1] * x["D", 1, 1]
    coefficients = [sp.Poly(p, *x.values()).coeff_monomial(mu) for p in terms]
    assert coefficients == [1, 0, 0, 0, -1, 0, 0]
    print("Strassen C4 identity verified; selected illegal coefficient vector:", coefficients)


if __name__ == "__main__":
    check_semantic_consistency_counterexample()
    check_strassen_c4()

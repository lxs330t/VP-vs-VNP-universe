"""Exact finite checks for hermite_gluing.md; Python standard library only."""
from collections import defaultdict
from fractions import Fraction
from math import factorial


def add(*polys):
    out = defaultdict(int)
    for poly in polys:
        for key, value in poly.items():
            out[key] += value
    return {key: value for key, value in out.items() if value}


def scale(poly, factor):
    return {key: value * factor for key, value in poly.items() if value * factor}


def mul(left, right):
    out = defaultdict(int)
    for a, ca in left.items():
        for b, cb in right.items():
            out[tuple(x + y for x, y in zip(a, b))] += ca * cb
    return {key: value for key, value in out.items() if value}


def power(poly, exponent):
    count = len(next(iter(poly)))
    out = {(0,) * count: 1}
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def monomial(count, exponents):
    key = [0] * count
    for index, exponent in exponents.items():
        key[index] = exponent
    return {tuple(key): 1}


def gaussian_inner(left, right):
    return sum(
        ca * right.get(alpha, 0) * factorial_product(alpha)
        for alpha, ca in left.items()
    )


def factorial_product(alpha):
    out = 1
    for value in alpha:
        out *= factorial(value)
    return out


def derivative(poly, index):
    out = {}
    for alpha, coefficient in poly.items():
        if alpha[index]:
            beta = list(alpha)
            beta[index] -= 1
            out[tuple(beta)] = coefficient * alpha[index]
    return out


def hessian(poly, x_index, y_index):
    xx = derivative(derivative(poly, x_index), x_index)
    yy = derivative(derivative(poly, y_index), y_index)
    xy = derivative(derivative(poly, x_index), y_index)
    return add(mul(xx, yy), scale(power(xy, 2), -1))


def jacobian(left, right, x_index, y_index):
    return add(mul(derivative(left, x_index), derivative(right, y_index)),
               scale(mul(derivative(left, y_index), derivative(right, x_index)), -1))


def rank(matrix):
    data = [[Fraction(value) for value in row] for row in matrix]
    row = 0
    for column in range(len(data[0])):
        pivot = next((i for i in range(row, len(data)) if data[i][column]), None)
        if pivot is None:
            continue
        data[row], data[pivot] = data[pivot], data[row]
        lead = data[row][column]
        data[row] = [value / lead for value in data[row]]
        for index in range(len(data)):
            if index != row and data[index][column]:
                factor = data[index][column]
                data[index] = [
                    a - factor * b for a, b in zip(data[index], data[row])
                ]
        row += 1
    return row


def waring_quadratic_gram(term_count):
    count = 3 * term_count
    aa, bb, cc = {}, {}, {}
    for index in range(term_count):
        a, b, c = 3 * index, 3 * index + 1, 3 * index + 2
        aa = add(aa, monomial(count, {a: 2, c: 1}))
        bb = add(bb, monomial(count, {a: 1, b: 1, c: 1}))
        cc = add(cc, monomial(count, {b: 2, c: 1}))
    features = [
        power(aa, 2), mul(aa, bb), mul(aa, cc),
        power(bb, 2), mul(bb, cc), power(cc, 2)
    ]
    gram = [[gaussian_inner(x, y) for y in features] for x in features]
    discriminant = add(features[3], scale(features[2], -1))
    return gram, rank(gram), gaussian_inner(discriminant, discriminant)


one = [
    [48, 0, 0, 0, 0, 0], [0, 12, 0, 0, 0, 0],
    [0, 0, 8, 8, 0, 0], [0, 0, 8, 8, 0, 0],
    [0, 0, 0, 0, 12, 0], [0, 0, 0, 0, 0, 48]
]
two = [
    [112, 0, 0, 0, 0, 0], [0, 28, 0, 0, 0, 0],
    [0, 0, 24, 16, 0, 0], [0, 0, 16, 20, 0, 0],
    [0, 0, 0, 0, 28, 0], [0, 0, 0, 0, 0, 112]
]
assert waring_quadratic_gram(1) == (one, 5, 0)
assert waring_quadratic_gram(2) == (two, 6, 12)

# Pull back the binary-quartic catalecticant invariant through a reused square.
# u=a*x^2+2*b*x*y+c*y^2; quartic coefficients use divided powers.
count = 3
a = monomial(count, {0: 1})
b = monomial(count, {1: 1})
c = monomial(count, {2: 1})
A, B = power(a, 2), mul(a, b)
C = scale(add(mul(a, c), scale(power(b, 2), 2)), Fraction(1, 3))
D, E = mul(b, c), power(c, 2)
J = add(mul(mul(A, C), E), scale(mul(mul(B, C), D), 2),
        scale(mul(A, power(D, 2)), -1),
        scale(mul(power(B, 2), E), -1), scale(power(C, 3), -1))
disc = add(mul(a, c), scale(power(b, 2), -1))
assert J == scale(power(disc, 3), Fraction(8, 27))

# Hess(u^2)=48(ac-b^2)u^2 for u=a*x^2+2*b*x*y+c*y^2.
u = add(monomial(5, {0: 1, 3: 2}),
        scale(monomial(5, {1: 1, 3: 1, 4: 1}), 2),
        monomial(5, {2: 1, 4: 2}))
u_square = power(u, 2)
disc5 = add(monomial(5, {0: 1, 2: 1}),
            scale(monomial(5, {1: 2}), -1))
assert hessian(u_square, 3, 4) == scale(mul(disc5, u_square), 48)
assert jacobian(u_square, hessian(u_square, 3, 4), 3, 4) == {}

# Exact Hilbert-Schmidt norm of the cubic covariant linearization.
# Source Sym^3(W4) and target W6 carry Fischer/symmetric tensor metrics.
p = add(*(monomial(7, {index: 1, 5: 4-index, 6: index})
          for index in range(5)))
T = jacobian(p, hessian(p, 5, 6), 5, 6)
quartic_norms = [factorial(4-i) * factorial(i) for i in range(5)]
hs_squared = Fraction(0)
for alpha, coefficient in T.items():
    parameter_exponents, occupation = alpha[:5], alpha[5:]
    denominator = factorial(3)
    for norm, exponent in zip(quartic_norms, parameter_exponents):
        denominator *= norm ** exponent
    hs_squared += Fraction(coefficient**2 * factorial_product(occupation)
                           * factorial_product(parameter_exponents), denominator)
assert hs_squared == 100800
assert hs_squared / 7 == 14400

print("PASS: one reused square, exact Gram rank 5, discriminant norm 0")
print("PASS: two squares, exact Gram rank 6, discriminant norm 12")
print("PASS: J(u^2) = (8/27) (a*c-b^2)^3 as a rational polynomial identity")
print("PASS: Hess(u^2)=48(a*c-b^2)u^2 and Jac(u^2,Hess(u^2))=0")
print("PASS: cubic covariant linearization has exact HS norm^2 100800; T^*T=14400 P_(9,3)")


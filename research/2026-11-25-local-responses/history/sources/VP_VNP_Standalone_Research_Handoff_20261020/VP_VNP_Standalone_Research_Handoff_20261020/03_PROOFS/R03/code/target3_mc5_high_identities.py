"""Exact integer symbolic checks of the three provisional A1 identities.

This certifies the displayed algebra after its stated substitutions. It does
NOT certify that the provisional case split covers every five-product circuit.
No external package or floating-point arithmetic is used.
"""
from collections import defaultdict
from pathlib import Path
import json


class Ring:
    def __init__(self, names, weights):
        self.names = names
        self.weights = weights
        self.zero = (0,) * len(names)

    def poly(self, c):
        if isinstance(c, Poly):
            assert c.ring is self
            return c
        return Poly(self, {self.zero: c} if c else {})

    def variables(self):
        return [Poly(self, {tuple(int(i == j) for i in range(len(self.names))): 1})
                for j in range(len(self.names))]


class Poly:
    def __init__(self, ring, terms):
        self.ring = ring
        self.terms = {e: c for e, c in terms.items() if c}

    def __add__(self, other):
        other = self.ring.poly(other)
        d = dict(self.terms)
        for e, c in other.terms.items():
            d[e] = d.get(e, 0) + c
        return Poly(self.ring, d)

    __radd__ = __add__

    def __neg__(self):
        return Poly(self.ring, {e: -c for e, c in self.terms.items()})

    def __sub__(self, other):
        return self + -self.ring.poly(other)

    def __rsub__(self, other):
        return self.ring.poly(other) + -self

    def __mul__(self, other):
        other = self.ring.poly(other)
        d = defaultdict(int)
        for e, c in self.terms.items():
            for f, a in other.terms.items():
                d[tuple(x + y for x, y in zip(e, f))] += c * a
        return Poly(self.ring, d)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert exponent >= 0
        out = self.ring.poly(1)
        for _ in range(exponent):
            out = out * self
        return out

    def part(self, degree):
        return Poly(self.ring, {e: c for e, c in self.terms.items()
                               if sum(a * w for a, w in zip(e, self.ring.weights)) == degree})

    def degrees(self):
        return sorted({sum(a * w for a, w in zip(e, self.ring.weights)) for e in self.terms})


def assert_zero(p):
    assert not p.terms, p.terms


def main():
    R = Ring(["q", "L", "S", "M", "Q", "B", "C", "C0", "r", "m", "l", "kappa"],
             [2, 1, 1, 1, 2, 0, 0, 0, 2, 1, 1, 0])
    q, L, S, M, Q, B, C, C0, r, m, l, kappa = R.variables()
    checks = []

    # A1 (deg P,deg R,deg U)=(4,6,2): all constraints substituted.
    K = S - L
    rr = L * K + (B + C) * q
    H = C * L - M
    P = q ** 2 + S * q + rr
    high_R = P * (q + L) + C * q ** 2 + q * M + Q
    E = high_R * (q + K) - P ** 2 + B * P * q + P * H + C0 * q ** 2
    expected4 = q * (C * L * S - M * L - C * rr + Q + C0 * q)
    assert_zero(E.part(4) - expected4)
    for degree in range(5, 9):
        assert_zero(E.part(degree))
    checks.append({"case": "A1_P4_R6_U2", "substitutions": ["K=S-L", "r=L*K+(B+C)*q", "H=C*L-M"],
                   "surviving_weighted_degrees": E.degrees(), "quartic_identity": True,
                   "weights5_through8_zero": True})

    # A1 (4,5,1): keep f=LK+Bq as a symbolic relation rather than divide.
    K = R.variables()[10]  # independent linear variable l is used as K.
    P = q ** 2 + S * q + r
    high_R = P * L + C * q ** 2 + q * M + Q
    H = -C * K
    E = high_R * K + B * P * q + P * H + C0 * q ** 2
    f = L * K + B * q
    expected4 = q * (-C * K * S + M * K + C0 * q)
    remainder = -C * K * r + Q * K
    assert_zero(E - P * f - expected4 - remainder)
    assert_zero(E.part(6) - q ** 2 * f)
    assert_zero(E.part(5) - S * q * f)
    assert_zero(E.part(4) - r * f - expected4)
    checks.append({"case": "A1_P4_R5_U1", "relation": "f=L*K+B*q=0", "substitution": "H=-C*K",
                   "exact_identity": "E=P*f+q*(-C*K*S+M*K+C0*q)-C*K*r+Q*K",
                   "weights6_and5_are_relation_multiples": True, "quartic_mod_relation": True})

    # A1 (3,5,1): keep f=m(l-L)-kappa*q as the degree-two relation.
    rr = m * l
    P = m * q + rr
    high_R = P * (q + L) + C * q ** 2 + q * M + Q
    H = S  # independent arbitrary linear form.
    E = -m * high_R + P ** 2 + (C - kappa) * P * q + P * H + C0 * q ** 2
    f = m * (l - L) - kappa * q
    expected4 = q * (C * m * l - m * M + m * H + C0 * q)
    remainder = rr * H - m * Q
    assert_zero(E - P * f - expected4 - remainder)
    assert_zero(E.part(6))
    assert_zero(E.part(5) - m * q * f)
    assert_zero(E.part(4) - rr * f - expected4)
    checks.append({"case": "A1_P3_R5_U1", "relations": ["r=m*l", "f=m*(l-L)-kappa*q=0", "B=C-kappa", "U=-m"],
                   "exact_identity": "E=P*f+q*(C*m*l-m*M+m*H+C0*q)+r*H-m*Q",
                   "weight6_zero": True, "weight5_is_relation_multiple": True,
                   "quartic_mod_relation": True})

    # Six actual products for Fermat4, exact arithmetic modulo i^2+1.
    F = Ring(["x1", "x2", "x3", "x4", "i"], [1, 1, 1, 1, 0])
    x1, x2, x3, x4, imag = F.variables()
    q1, q2, q3, q4 = x1 ** 2, x2 ** 2, x3 ** 2, x4 ** 2  # products 1..4.
    h5 = (q1 + imag * q2) * (q1 - imag * q2)
    h6 = (q3 + imag * q4) * (q3 - imag * q4)
    target = x1 ** 4 + x2 ** 4 + x3 ** 4 + x4 ** 4
    assert_zero(h5 + h6 - target + (imag ** 2 + 1) * (x2 ** 4 + x4 ** 4))
    checks.append({"case": "Fermat4_six_product_upper_bound", "products": 6,
                   "coefficient_field": "Q[i]/(i^2+1)",
                   "exact_difference": "h5+h6-Fermat4=-(i^2+1)*(x2^4+x4^4)",
                   "identity": True})
    result = {"scope": "Exact algebraic identities after the displayed assumptions; no exhaustiveness or MC>=6 theorem is certified by this script",
              "coefficient_arithmetic": "integer sparse polynomials", "checks": checks,
              "all_passed": True}
    path = Path(__file__).resolve().parents[1] / "results/target3_mc5_high_identities.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

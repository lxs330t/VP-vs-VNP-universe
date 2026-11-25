"""Exact checks for the new low-rank determinant-source certificate.

These checks verify identities and small rational instances.  They are not the
proof of the asymptotic theorem; that proof is in EXPANDED_SOURCE_CERTIFICATE.md.
No numerical rank threshold or floating-point determinant is used.
"""

from __future__ import annotations

import itertools
import json
import math
import random
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix


SEED = 330_2026_1125
RNG = random.Random(SEED)


def ext_mul(left: dict[int, int], right: dict[int, int]) -> dict[int, int]:
    """Exterior multiplication in ordered alpha_1..alpha_d,beta_1..beta_d."""
    result: dict[int, int] = {}
    for lm, lc in left.items():
        for rm, rc in right.items():
            if lm & rm:
                continue
            inversions = sum((rm & ((1 << i) - 1)).bit_count()
                             for i in range(lm.bit_length()) if (lm >> i) & 1)
            mask = lm | rm
            result[mask] = result.get(mask, 0) + (-1) ** inversions * lc * rc
    return {mask: value for mask, value in result.items() if value}


def z_pair(u: list[int], v: list[int]) -> dict[int, int]:
    d = len(u)
    return ext_mul({1 << i: x for i, x in enumerate(u) if x},
                   {1 << (d + i): x for i, x in enumerate(v) if x})


def ell(value: dict[int, int], d: int) -> int:
    result = 0
    for mask, coefficient in value.items():
        am = mask & ((1 << d) - 1)
        bm = mask >> d
        if am == bm:
            q = am.bit_count()
            result += (-1) ** (q * (q - 1) // 2) * coefficient
    return result


def wick_checks() -> list[dict]:
    checks = []
    for d in range(5):
        for q in range(d + 2):
            u = [[RNG.randrange(-3, 4) for _ in range(d)] for _ in range(q)]
            v = [[RNG.randrange(-3, 4) for _ in range(d)] for _ in range(q)]
            product = {0: 1}
            for ur, vr in zip(u, v):
                product = ext_mul(product, z_pair(ur, vr))
            actual = ell(product, d)
            gram = sp.Matrix(q, q, lambda i, j: sum(u[i][a] * v[j][a]
                                                    for a in range(d)))
            expected = int(gram.det())
            assert actual == expected, (d, q, actual, expected)
            checks.append({"d": d, "q": q, "exterior_value": actual,
                           "determinant_value": expected})
    return checks


def permutation_sign(sigma: tuple[int, ...] | list[int]) -> int:
    return (-1) ** sum(sigma[i] > sigma[j]
                      for i in range(len(sigma)) for j in range(i + 1, len(sigma)))


def coefficient_identity_checks() -> list[dict]:
    checks = []
    for d in (0, 1, 2, 3):
        n = 5
        w = [[RNG.randrange(-2, 3) for _ in range(n)] for _ in range(n)]
        u = [[[RNG.randrange(-2, 3) for _ in range(d)]
              for _ in range(n)] for _ in range(n)]
        v = [[RNG.randrange(-2, 3) for _ in range(n)] for _ in range(d)]
        permutations = list(itertools.permutations(range(n)))
        RNG.shuffle(permutations)
        for sigma in permutations[:12]:
            coeff_rows = sp.Matrix(n, n, lambda i, j:
                (w[i][sigma[i]] if j == sigma[i] else 0)
                + sum(u[i][sigma[i]][a] * v[a][j] for a in range(d)))
            direct = int(coeff_rows.det())
            lifted = {0: 1}
            for i in range(n):
                factor = z_pair(u[i][sigma[i]], [v[a][sigma[i]] for a in range(d)])
                factor[0] = factor.get(0, 0) + w[i][sigma[i]]
                lifted = ext_mul(lifted, factor)
            grassmann = permutation_sign(sigma) * ell(lifted, d)
            assert direct == grassmann, (n, d, sigma, direct, grassmann)
        checks.append({"n": n, "d": d, "tested_permutations": 12,
                       "includes_zero_weights": True, "passed": True})
    return checks


LOCAL_PERMS = list(itertools.permutations(range(3)))
EVEN = [s for s in LOCAL_PERMS if permutation_sign(s) == 1]
ODD = [s for s in LOCAL_PERMS if permutation_sign(s) == -1]
LOCAL_POS = {s: pos for s, pos in zip(EVEN + ODD,
                                    [(0, 0), (1, 1), (2, 2),
                                     (0, 1), (1, 2), (2, 0)])}


def base3(digits: list[int]) -> int:
    result = 0
    for digit in digits:
        result = 3 * result + digit
    return result


def exact_rank_one_channel_checks() -> list[dict]:
    """One fixed column partition, exact QQ ranks, no inverse or zero assumptions."""
    checks = []
    for k in (2, 3, 4):
        n = 3 * k
        w = [[RNG.randrange(1, 5) for _ in range(n)] for _ in range(n)]
        u = [[RNG.randrange(-3, 4) for _ in range(n)] for _ in range(n)]
        v = [RNG.randrange(-3, 4) for _ in range(n)]
        order = list(range(n))
        RNG.shuffle(order)
        matrix = sp.zeros(3 ** k, 3 ** k)
        for block_perms in itertools.product(LOCAL_PERMS, repeat=k):
            sigma = [order[3 * b + block_perms[b][i]]
                     for b in range(k) for i in range(3)]
            diag_weights = [w[i][sigma[i]] for i in range(n)]
            coefficient = math.prod(diag_weights)
            for i in range(n):
                coefficient += u[i][sigma[i]] * v[sigma[i]] * math.prod(
                    diag_weights[j] for j in range(n) if j != i)
            coefficient *= permutation_sign(sigma)
            positions = [LOCAL_POS[s] for s in block_perms]
            row = base3([p[0] for p in positions])
            column = base3([p[1] for p in positions])
            matrix[row, column] = coefficient
        rank = int(DomainMatrix.from_Matrix(matrix).convert_to(sp.QQ).rank())
        d_bound = sum(math.comb(k, j) * 2 ** (k - j) for j in range(2))
        grassmann_bound = 2 ** (k + 1)
        assert rank <= min(d_bound, grassmann_bound)
        checks.append({"n": n, "k": k, "d": 1, "rank_over_QQ": rank,
                       "D_bound": d_bound, "grassmann_bound": grassmann_bound,
                       "nonconsecutive_column_partition": order})
    return checks


def scalar_constants() -> dict:
    p = [sp.Rational(2, 3), sp.Rational(1, 6), sp.Rational(1, 6)]
    renyi = sp.simplify(sum(x ** sp.Rational(3, 2) for x in p) ** 2)
    assert renyi == sp.Rational(25, 54)
    for k in range(1, 9):
        for d in range(k + 1):
            dim = sum(math.comb(k, j) * 2 ** (k - j) for j in range(d + 1))
            probability = sum(sp.binomial(k, j) * sp.Rational(1, 3) ** j
                              * sp.Rational(2, 3) ** (k - j)
                              for j in range(d + 1))
            assert probability == sp.Rational(dim, 3 ** k)
    entropy = -sum(float(x) * math.log(float(x)) for x in p)
    lo, hi = 0.0, 1.0 / 3.0
    for _ in range(100):
        a = (lo + hi) / 2
        h = -a * math.log(a) - (1 - a) * math.log(1 - a)
        if h + (1 - a) * math.log(2) < entropy:
            lo = a
        else:
            hi = a
    return {"sum_p_3over2_squared": str(renyi),
            "H_p_nats": entropy, "fixed_error_d_over_k_threshold": (lo + hi) / 2,
            "threshold_is_numerical_display_only": True,
            "binomial_identity_checked_k": list(range(1, 9))}


def main() -> None:
    report = {
        "seed": SEED,
        "arithmetic": "integer exterior algebra; exact SymPy QQ matrix ranks",
        "wick_checks": wick_checks(),
        "coefficient_identity_checks": coefficient_identity_checks(),
        "one_channel_rank_checks": exact_rank_one_channel_checks(),
        "constants": scalar_constants(),
        "limitations": "Finite checks verify identities/instances; the general bounds rely on the written proof.",
    }
    output = Path(__file__).with_name("EXPANDED_SOURCE_VERIFICATION.json")
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(output), "wick_cases": len(report["wick_checks"]),
                      "coefficient_permutations": 48,
                      "rational_ranks": report["one_channel_rank_checks"],
                      "constants": report["constants"]}, indent=2))


if __name__ == "__main__":
    main()

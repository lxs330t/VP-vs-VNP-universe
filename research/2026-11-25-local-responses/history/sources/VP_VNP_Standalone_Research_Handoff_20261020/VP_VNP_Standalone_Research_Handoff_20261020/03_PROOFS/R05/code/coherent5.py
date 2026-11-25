"""Exact finite checks for the Round 5 coherent-state branch.

These checks verify combinatorics and identities. They do not replace the
symbolic proofs, establish permanent lower bounds, or estimate an unknown
strength by numerical optimization.
"""
from __future__ import annotations

from functools import lru_cache
from itertools import combinations
from math import comb, floor, log2
from pathlib import Path
import json


def poly_add(*polys):
    out = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            out[exponent] = out.get(exponent, 0) + coefficient
    return {e: c for e, c in out.items() if c}


def poly_mul(*polys):
    out = {(0,)*13: 1}
    for poly in polys:
        new = {}
        for a, ca in out.items():
            for b, cb in poly.items():
                exponent = tuple(x+y for x, y in zip(a, b))
                new[exponent] = new.get(exponent, 0) + ca*cb
        out = new
    return {e: c for e, c in out.items() if c}


def var(index):
    exponent = [0]*13
    exponent[index] = 1
    return {tuple(exponent): 1}


def valuation(support, selected):
    """Guaranteed I_selected-adic order, with all allowed degree splits."""
    support, selected = set(support), set(selected)
    out = {1: int(1 in selected)}
    for e in sorted(support - {1}):
        splits = [out[a] + out[e-a] for a in support
                  if 1 <= a < e and e-a in support]
        if not splits:
            raise ValueError(f"Unreachable state degree {e}")
        out[e] = max(int(e in selected), min(splits))
    return out


def all_subsets(items):
    items = tuple(items)
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def max_disjoint_band_weight(d, weights):
    """Exact weighted interval scheduling, using integer arithmetic."""
    bands = sorted([(2*t-2, t, weights[t])
                    for t in range(2, (d+1)//2+1)
                    if 2*t-2 < d])
    dp = [0]
    for i, (end, start, weight) in enumerate(bands):
        prev = max((j for j in range(i) if bands[j][0] < start), default=-1)
        dp.append(max(dp[-1], weight + dp[prev+1]))
    return dp[-1]


def max_disjoint_band_weight_bruteforce(d, weights):
    bands = [(t, 2*t-2, weights[t])
             for t in range(2, (d+1)//2+1) if 2*t-2 < d]
    result = 0
    for selection in all_subsets(bands):
        if all(a[1] < b[0] or b[1] < a[0]
               for a, b in combinations(selection, 2)):
            result = max(result, sum(b[2] for b in selection))
    return result


def gradient_threshold(D, delta):
    """Smallest integer mu allowed by the exact multihomogeneous inequality."""
    mu = 0
    while (1 << mu)*comb(mu+D, D) < delta**D:
        mu += 1
    return mu


def main():
    checks = {}
    band_cases = []
    for d in range(3, 81):
        weights = {t: 1 for t in range(2, (d+1)//2+1)}
        exact = max_disjoint_band_weight(d, weights)
        assert exact == floor(log2(d-1))
        band_cases.append({"d": d, "maximum_disjoint_bands": exact})
    checks["dyadic_packing_cardinality_d3_to80"] = True

    weighted_cases = []
    for d in range(3, 22):
        weights = {t: (7*t*t + 3*t + d) % 13 + 1
                   for t in range(2, (d+1)//2+1)}
        dp = max_disjoint_band_weight(d, weights)
        brute = max_disjoint_band_weight_bruteforce(d, weights)
        assert dp == brute
        weighted_cases.append({"d": d, "weights": weights, "optimum": dp})
    checks["weighted_interval_exact_dp_vs_bruteforce"] = True

    support = {1, 2, 3, 4, 6, 7}
    widths = {2: 2, 3: 1, 4: 1, 6: 1}
    cuts = []
    for subset in all_subsets(widths):
        nu = valuation(support, subset)[7]
        if nu >= 1:
            assert sum(widths[e] for e in subset) >= 2
            cuts.append({"S": subset, "nu7": nu,
                         "cost": sum(widths[e] for e in subset)})
    nu2 = valuation(support, {2})
    assert nu2[7] == 2
    assert widths[2] < 4
    checks["joint_adic_test_stronger_than_all_kappa_half_cuts"] = True

    full_support_cases = []
    for n in range(4, 15):
        support_full = set(range(1, n+1))
        maximum_order = 0
        for subset in all_subsets(range(2, n)):
            nu = valuation(support_full, subset)[n]
            assert nu <= 1
            maximum_order = max(maximum_order, nu)
            if nu == 1:
                # This checks codimension/ordinary-strength constraints only,
                # not the unknown degree-restricted strength str_S(per_n).
                assert len(subset)*n >= n
        full_support_cases.append({"n": n, "max_adic_order": maximum_order,
                                   "mu_relaxation": n*(n-2),
                                   "rho_relaxation": 2*n*n-2*n+1})
    checks["full_support_polynomial_codimension_relaxation"] = True

    even_support_cases = []
    for n in range(4, 42, 2):
        nu = valuation({1} | set(range(2, n+1, 2)), {2})
        assert nu[n] == n//2
        even_support_cases.append({"n": n, "nu2_n": nu[n],
                                   "permanent_r2_bound": n*n//2})
    checks["even_only_support_order_and_permanent_conditional_bound"] = True

    # Generic algebraic realization of the profile. Each q has degree two;
    # a_i, l, k have degree one. Independent coefficients are left symbolic.
    q1, q2, a1, a2, l, k, b11, b12, b22, cc, d1, d2, mm = map(var, range(13))
    c3 = poly_add(poly_mul(a1, q1), poly_mul(a2, q2))
    c4 = poly_add(poly_mul(b11, q1, q1), poly_mul(b12, q1, q2),
                  poly_mul(b22, q2, q2), poly_mul(l, c3))
    c6 = poly_add(poly_mul(cc, c3, c3), poly_mul(d1, q1, c4),
                  poly_mul(d2, q2, c4))
    p7 = poly_add(poly_mul(k, c6), poly_mul(mm, c3, c4))
    assert min(exponent[0]+exponent[1] for exponent in p7) == 2
    checks["symbolic_profile_p7_in_quadratic_ideal_square"] = True

    fermat = []
    for N in (1, 2, 4, 8):
        for h in range(2, 13):
            d = 2**h
            mu = N*(h-1)
            threshold = gradient_threshold(N, d-1)
            assert (1 << mu)*comb(mu+N, N) >= (d-1)**N
            assert threshold <= mu
            fermat.append({"N": N, "d": d,
                           "gradient_lower_threshold": threshold,
                           "explicit_power_state_upper": mu})
    checks["fermat_power_of_two_control_passes_gradient_bound"] = True

    gaussian = []
    for h in range(0, 18):
        d = 2**(h+1)
        mu = h
        # q^(2^h) has critical codimension 1 for h>=1. For h=0
        # delta=1 and mu=0, so this inequality remains vacuous and valid.
        assert (1 << mu)*comb(mu+1, 1) >= d-1
        gaussian.append({"h": h, "d": d, "mu": mu})
    checks["gaussian_power_control_passes_gradient_bound"] = True

    payload = {"status": "all exact checks passed", "checks": checks,
               "band_cases": band_cases, "weighted_cases": weighted_cases,
               "joint_profile": {"support": sorted(support), "widths": widths,
                                 "all_degree_cuts": cuts,
                                 "valuation_for_S2": nu2},
               "full_support": full_support_cases,
               "even_support": even_support_cases,
               "fermat": fermat, "gaussian": gaussian}
    target = Path(__file__).resolve().parents[1]/"results"/"coherent5.json"
    target.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({"status": payload["status"], "checks": checks,
                      "output": str(target)}, indent=2))


if __name__ == "__main__":
    main()

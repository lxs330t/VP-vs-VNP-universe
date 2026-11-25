#!/usr/bin/env python3
"""Exact finite checks for Round 6, branch D.

All ranks here are exact: on permutation-coordinate monomial tests, each
column is a signed coordinate vector indexed by its exponent matrix. Thus
counting distinct exponent fibers is Gaussian elimination in this basis.
No floating point or modular-rank proxy is used.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial
from pathlib import Path
import json
import time

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tests" / "r6_exact_results.json"


def sign(perm):
    return (-1) ** sum(perm[i] > perm[j]
                       for i in range(len(perm))
                       for j in range(i + 1, len(perm)))


@lru_cache(None)
def weak_compositions(total, length):
    if length == 1:
        return ((total,),)
    return tuple((first,) + tail
                 for first in range(total + 1)
                 for tail in weak_compositions(total - first, length - 1))


def contingency_count(n, k):
    """Count nonnegative n*n integer matrices with every margin k."""
    rows = weak_compositions(k, n)

    @lru_cache(None)
    def rec(left_rows, remaining):
        if left_rows == 1:
            return int(sum(remaining) == k)
        answer = 0
        for row in rows:
            if all(a <= b for a, b in zip(row, remaining)):
                answer += rec(left_rows - 1,
                              tuple(b - a for a, b in zip(row, remaining)))
        return answer

    return rec(n, (k,) * n)


def exponent_fibers(n, k):
    perms = list(permutations(range(n)))
    signs = [sign(p) for p in perms]
    cells = [tuple(i * n + p[i] for i in range(n)) for p in perms]
    fibers = defaultdict(lambda: [0, 0])
    examples = {}
    for factors in combinations_with_replacement(range(len(perms)), k):
        exponent = [0] * (n * n)
        parity = 1
        for factor in factors:
            parity *= signs[factor]
            for cell in cells[factor]:
                exponent[cell] += 1
        key = tuple(exponent)
        fibers[key][parity == -1] += 1
        if n == 3 and k == 3:
            examples.setdefault(key, []).append(list(factors))
    rank = len(fibers)
    mixed = sum(p > 0 and m > 0 for p, m in fibers.values())
    domain_dim = comb(len(perms) + k - 1, k) if k else 1
    assert sum(p + m for p, m in fibers.values()) == domain_dim
    assert rank == contingency_count(n, k)
    answer = {
        "n": n,
        "k": k,
        "permutation_coordinates": len(perms),
        "test_dimension": domain_dim,
        "per_rank": rank,
        "det_rank": rank,
        "kernel_dimension_each": domain_dim - rank,
        "mixed_sign_fibers": mixed,
        "rank_joint_per_det": rank + mixed,
        "common_kernel_dimension": domain_dim - rank - mixed,
        "fiber_size_histogram": dict(sorted(Counter(p + m for p, m
                                                    in fibers.values()).items())),
        "maximum_fiber_size": max((p + m for p, m in fibers.values()), default=0),
    }
    if n == 3 and k == 3:
        nontrivial = [(key, val) for key, val in examples.items() if len(val) > 1]
        assert len(nontrivial) == 1
        key, val = nontrivial[0]
        answer["first_relation"] = {
            "exponent_matrix": [list(key[i * n:(i + 1) * n]) for i in range(n)],
            "factorizations": [[list(perms[j]) for j in fac] for fac in val],
            "det_signs": [product_int(signs[j] for j in fac) for fac in val],
        }
    return answer


def cubic_one_state_check():
    """Exact coherent countermodel, with actual sharing, not just a profile."""
    pairs = [(j, k) for j in range(3) for k in range(3) if j != k]
    perms = list(permutations(range(3)))
    coefficient_map = []
    for perm in perms:
        row = []
        for j, k in pairs:
            # Multiplying this q monomial by ell gives exactly three terms.
            signature = [tuple(int(i == 0 and column == a or
                                   i == 1 and column == j or
                                   i == 2 and column == k)
                               for i in range(3) for column in range(3))
                         for a in range(3)]
            target = tuple(int(perm[i] == column)
                           for i in range(3) for column in range(3))
            row.append(signature.count(target))
        coefficient_map.append(row)
    image = [row.index(1) for row in coefficient_map]
    assert sorted(image) == list(range(6))
    assert all(sum(row) == 1 for row in coefficient_map)
    determinant = sign(image)
    even = [i for i, perm in enumerate(perms) if sign(perm) == 1]
    odd = [i for i, perm in enumerate(perms) if sign(perm) == -1]
    U_indices = [image[i] for i in even]
    V_indices = [image[i] for i in odd]
    assert set(U_indices).isdisjoint(V_indices)
    values = [1] * 6
    plus_at_one = product_int(values[i] for i in U_indices) + product_int(values[i] for i in V_indices)
    values[U_indices[0]] = 2
    minus_at_asym = product_int(values[i] for i in U_indices) - product_int(values[i] for i in V_indices)
    assert plus_at_one == 2 and minus_at_asym == 1
    b = [f"b{j}{k}" for j, k in pairs]
    U = "*".join(b[i] for i in U_indices)
    V = "*".join(b[i] for i in V_indices)
    return {
        "internal_state_count": 1,
        "linear_factor": "x11+x12+x13",
        "shared_quadratic_state": "+".join(f"{bi}*x2{j+1}*x3{k+1}" for bi, (j, k) in zip(b, pairs)),
        "permutations_zero_based": [list(perm) for perm in perms],
        "permutation_coefficient_vector": [b[i] for i in image],
        "coefficient_map": coefficient_map,
        "jacobian_determinant": determinant,
        "F_plus_on_shared_state": U + "+" + V,
        "F_minus_on_shared_state": U + "-" + V,
        "F_plus_at_all_one_b": plus_at_one,
        "F_minus_at_selected_even_b_equals_2": minus_at_asym,
        "consequence": "Permutation-coordinate projection of mu<=1 is surjective C^6; every finite coefficient test space on these coordinates has full pullback rank.",
    }


def quartic_projection_surjectivity():
    """n=4 full permutation-coefficient projection is onto with 5 states.

    q_l = sum_{j,k distinct from each other and l} b_(j,k,l)*x2j*x3k
    q = sum_l x4l*q_l; p = (sum_j x1j)*q.
    There are 4 quadratic states plus one cubic state. The 24 selected
    coefficients are the 24 independent b's, because row 1 is determined
    by the complement of (j,k,l).
    """
    triples = list(permutations(range(4), 3))
    index = {triple: i for i, triple in enumerate(triples)}
    perms = list(permutations(range(4)))
    image = [index[perm[1:]] for perm in perms]
    assert sorted(image) == list(range(24))
    return {
        "n": 4,
        "quadratic_states": 4,
        "cubic_states": 1,
        "total_internal_states": 5,
        "independent_target_coefficients": 24,
        "coefficient_to_parameter_permutation": image,
        "consequence": "For every test space depending only on the 24 permutation coefficients, the full coherent mu<=5 class attains full pullback rank.",
    }


def row_product_mask_check(n):
    """The easy row product exactly matches all selected target functions.

    q(T,X)=prod_i(sum_j t_ij*x_ij). Every row-degree-one coefficient is
    a distinct t-monomial; its permutation coordinates equal weighted per.
    The check records the full coefficient signature by row assignments.
    """
    N = n * n
    joint = {(0,) * (2 * N): Fraction(1)}
    for i in range(n):
        factor = {}
        for j in range(n):
            exponent = [0] * (2 * N)
            exponent[i * n + j] = 1
            exponent[N + i * n + j] = 1
            factor[tuple(exponent)] = Fraction(1)
        joint = pmul(joint, factor)
    target = {}
    for perm in permutations(range(n)):
        exponent = [0] * (2 * N)
        for i, j in enumerate(perm):
            exponent[i * n + j] = 1
            exponent[N + i * n + j] = 1
        target[tuple(exponent)] = Fraction(1)
    selected = {exponent: coefficient for exponent, coefficient in joint.items()
                if all(sum(exponent[N + i * n + j] for i in range(n)) == 1
                       for j in range(n))}
    assert selected == target
    assert len(joint) == n ** n
    collision = [0] * (2 * N)
    for i in range(n):
        collision[i * n] = 1
        collision[N + i * n] = 1
    assert joint[tuple(collision)] == 1
    assert tuple(collision) not in target
    return {
        "n": n,
        "state_profile": {str(e): 1 for e in range(2, n)},
        "internal_states": max(n - 2, 0),
        "full_nonzero_row_product_coefficients": n ** n,
        "selected_permutation_coefficients": factorial(n),
        "off_support_nonzero_coefficients": n ** n - factorial(n),
        "all_selected_coefficient_functions_match_weighted_permanent": True,
        "example_off_support_assignment_zero_based": [0] * n,
        "example_off_support_coefficient": "*".join(f"t{i+1},1" for i in range(n)),
        "consequence": "Any coherent or monomial coefficient test depending only on permutation coordinates has exactly the same pullback along this easy family and the target.",
    }


def row_product_full_space_ranks(n, maxk=6):
    ranks = []
    for k in range(maxk + 1):
        target = contingency_count(n, k)
        row_product_rank = comb(n + k - 1, k) ** n
        assert target <= row_product_rank
        ranks.append({"k": k, "target_rank": target,
                      "row_product_full_coefficient_test_rank": row_product_rank})
    return {
        "n": n,
        "internal_state_budget": max(n - 2, 0),
        "test_space": "Full Sym^k(W_n*) including off-support coordinates",
        "rows": ranks,
        "formula_proof": "Every output parameter exponent matrix with row sums k can be decomposed into k independent row assignments; column sums need not be k.",
        "limitation": "Arbitrary specially selected coherent subspaces involving off-support coordinates can reverse this comparison; the quadratic Segre test is an explicit example.",
    }


def support_conditional_cubic_checks(maxk=8):
    """Exact Hilbert counts for union of the nine common-edge planes."""
    perms = list(permutations(range(3)))
    even = {i for i, perm in enumerate(perms) if sign(perm) == 1}
    odd = set(range(6)) - even
    planes = []
    for i in range(6):
        for j in range(i + 1, 6):
            shared = sum(a == b for a, b in zip(perms[i], perms[j]))
            if shared:
                assert shared == 1 and ((i in even) != (j in even))
                planes.append({i, j})
    assert len(planes) == 9
    forbidden_pairs = [{i, j} for i in range(6) for j in range(i + 1, 6)
                       if (i in even) == (j in even)]
    assert len(forbidden_pairs) == 6
    # Verify the ideal generators against every squarefree support.
    for mask in range(1 << 6):
        support = {i for i in range(6) if mask & (1 << i)}
        vanishes_on_union = not any(support <= plane for plane in planes)
        generated_by_pair = any(pair <= support for pair in forbidden_pairs)
        assert vanishes_on_union == generated_by_pair
    hilbert = []
    hilbert_budget2 = []
    support_costs = []
    for mask in range(1 << 6):
        active = {i for i in range(6) if mask & (1 << i)}
        expected = max(len(active & even), len(active & odd))
        from itertools import combinations
        minimum = None
        for cost in range(4):
            if any(active <= set().union(*chosen) if chosen else not active
                   for chosen in combinations(planes, cost)):
                minimum = cost
                break
        assert minimum == expected
        support_costs.append({"active_mask": mask, "minimum_coordinate_edge_cover": minimum,
                              "max_active_even_odd": expected})
    for k in range(maxk + 1):
        count = 0
        count2 = 0
        for exponent in weak_compositions(k, 6):
            support = {i for i, value in enumerate(exponent) if value}
            if any(support <= plane for plane in planes):
                count += 1
            if len(support & even) <= 2 and len(support & odd) <= 2:
                count2 += 1
        assert count == (1 if k == 0 else 9 * k - 3)
        def safe_binomial(top, bottom):
            return comb(top, bottom) if top >= bottom >= 0 else 0
        assert count2 == comb(k + 5, 5) - 2 * safe_binomial(k + 2, 5) + safe_binomial(k - 1, 5)
        hilbert.append(count)
        hilbert_budget2.append(count2)
    return {
        "qualification": "The computation checks the plane union and its Hilbert function; the theorem identifying the support-conditioned mu<=1 class with this union is separately proved by multigraded factorization.",
        "permutations_zero_based": [list(p) for p in perms],
        "even_coordinate_indices": sorted(even),
        "odd_coordinate_indices": sorted(odd),
        "nine_common_edge_coordinate_planes": [sorted(p) for p in planes],
        "six_quadratic_monomial_ideal_generators": [sorted(p) for p in forbidden_pairs],
        "all_64_squarefree_supports_verified": True,
        "hilbert_degree_k_counts": hilbert,
        "target_degree2_pullback_rank": contingency_count(3, 2),
        "conditional_budget1_degree2_pullback_rank": hilbert[2],
        "gap_degree2": contingency_count(3, 2) - hilbert[2],
        "budget2_ideal_generators": [sorted(even), sorted(odd)],
        "budget2_hilbert_degree_k_counts": hilbert_budget2,
        "budget2_degree3_rank": hilbert_budget2[3],
        "target_degree3_rank": contingency_count(3, 3),
        "budget2_degree3_gap": contingency_count(3, 3) - hilbert_budget2[3],
        "all_64_coordinate_edge_cover_costs": support_costs,
        "limitation": "Without the zero off-support constraints, the same mu<=1 class has surjective selected-coordinate projection and no such rank gap.",
    }


def segre_relation_counterexample(n):
    """The rank-one row-product relation is not a universal cheap-state law."""
    a = tuple(range(n))
    b = (1, 0) + tuple(range(2, n))
    c = (0, 0) + tuple(range(2, n))
    d = (1, 1) + tuple(range(2, n))

    def exponent(assignment):
        return tuple(int(assignment[i] == j) for i in range(n) for j in range(n))

    ea, eb, ec, ed = map(exponent, [a, b, c, d])
    assert tuple(x + y for x, y in zip(ea, eb)) == tuple(x + y for x, y in zip(ec, ed))
    assert sign(a) == 1 and sign(b) == -1
    assert len(set(c)) < n and len(set(d)) < n
    # The actual polynomial p=(x11*x22+x12*x21)*prod_(i>=3)xii.
    # Store its exact coefficient dictionary. Its factor chain uses n-2 states.
    model = {ea: Fraction(1), eb: Fraction(1)}
    model_F2 = model.get(ea, 0) * model.get(eb, 0) - model.get(ec, 0) * model.get(ed, 0)
    assert model_F2 == 1
    return {
        "n": n,
        "assignments_zero_based_a_b_c_d": [list(j) for j in [a, b, c, d]],
        "row_product_F2": "0",
        "weighted_permanent_F2": "+" + "*".join(["t11", "t12", "t21", "t22"] + [f"t{i}{i}^2" for i in range(3, n + 1)]),
        "weighted_determinant_F2": "-" + "*".join(["t11", "t12", "t21", "t22"] + [f"t{i}{i}^2" for i in range(3, n + 1)]),
        "actual_shared_state_countermodel": "*".join(["(x11*x22+x12*x21)"] + [f"x{i}{i}" for i in range(3, n + 1)]),
        "internal_state_budget": max(n - 2, 0),
        "countermodel_is_permutation_supported": True,
        "F2_on_countermodel": int(model_F2),
        "consequence": "F2 detects the row-product family's off-support leakage, but vanishes neither universally on small coherent states nor universally on small permutation-supported states.",
    }


def cubic_laplace_upper_check():
    """Verify actual three-quadratic-state per3/det3 realizations."""
    perms = list(permutations(range(3)))
    per = {}
    det = {}
    for first in range(3):
        remaining = [j for j in range(3) if j != first]
        for j, k in [tuple(remaining), tuple(reversed(remaining))]:
            monomial = tuple(int((first, j, k)[i] == column)
                             for i in range(3) for column in range(3))
            per[monomial] = Fraction(1)
            det[monomial] = Fraction(sign((first, j, k)))
    assert len(per) == len(det) == 6
    assert all(per[tuple(int(perm[i] == j) for i in range(3) for j in range(3))] == 1
               for perm in perms)
    assert all(det[tuple(int(perm[i] == j) for i in range(3) for j in range(3))] == sign(perm)
               for perm in perms)
    return {
        "per3_quadratic_states": ["x22*x33+x23*x32", "x21*x33+x23*x31", "x21*x32+x22*x31"],
        "per3_output": "x11*q1+x12*q2+x13*q3",
        "det3_quadratic_states": ["x22*x33-x23*x32", "x21*x33-x23*x31", "x21*x32-x22*x31"],
        "det3_output": "x11*q1-x12*q2+x13*q3",
        "internal_states_each": 3,
        "all_coefficients_verified_exactly": True,
        "qualification": "This is an exact upper bound; any equality mu=3 requires an independent lower-bound proof.",
    }


def quartic_two_state_support_check():
    """Finite combinatorial check after the algebraic profile classification."""
    from itertools import combinations
    row_splits = list(combinations(range(4), 2))
    supports = []
    for rows in row_splits:
        row_rest = tuple(i for i in range(4) if i not in rows)
        for columns in row_splits:
            col_rest = tuple(j for j in range(4) if j not in columns)
            support = set()
            for order_a in permutations(columns):
                for order_b in permutations(col_rest):
                    assignment = [None] * 4
                    for i, j in zip(rows, order_a):
                        assignment[i] = j
                    for i, j in zip(row_rest, order_b):
                        assignment[i] = j
                    support.add(tuple(assignment))
            assert len(support) == 4
            supports.append(sorted(support))
    assert len(set(tuple(support) for support in supports)) == 18
    return {
        "qualification": "Finite support validation only; equivalence of full coherent mu<=2 quartics to products of two quadratics is separately proved by classifying all profiles.",
        "quadratic_times_quadratic_row_column_block_patterns": 18,
        "maximum_permutation_support_size": 4,
        "permanent4_support_size": 24,
        "all_distinct_patterns": [list(map(list, pattern)) for pattern in sorted(set(tuple(s) for s in supports))],
        "consequence": "After multigraded factorization, no product of two quadratics has full permanent4 support; thus no mu<=2 coherent realization of per4 exists.",
    }


def padd(a, b):
    result = dict(a)
    for monomial, coefficient in b.items():
        result[monomial] = result.get(monomial, 0) + coefficient
        if not result[monomial]:
            del result[monomial]
    return result


def pscale(a, scalar):
    return {monomial: coefficient * scalar for monomial, coefficient in a.items()
            if coefficient * scalar}


def pmul(a, b):
    result = defaultdict(Fraction)
    for ma, ca in a.items():
        for mb, cb in b.items():
            result[tuple(x + y for x, y in zip(ma, mb))] += ca * cb
    return {monomial: coefficient for monomial, coefficient in result.items()
            if coefficient}


def newton_shared_state_check(n):
    """Exact sparse-polynomial Newton recurrence, over Q[a_ij]."""
    N = n * n
    zero_exp = (0,) * N
    one = {zero_exp: Fraction(1)}
    A = []
    for i in range(n):
        row = []
        for j in range(n):
            monomial = [0] * N
            monomial[i * n + j] = 1
            row.append({tuple(monomial): Fraction(1)})
        A.append(row)
    powers = [None, A]
    traces = [None]
    for degree in range(1, n + 1):
        if degree > 1:
            prev = powers[-1]
            current = [[{} for _ in range(n)] for _ in range(n)]
            for i, j in product(range(n), repeat=2):
                for k in range(n):
                    current[i][j] = padd(current[i][j], pmul(A[i][k], prev[k][j]))
            powers.append(current)
        trace = {}
        for i in range(n):
            trace = padd(trace, powers[degree][i][i])
        traces.append(trace)
    e = [one]
    recurrence_term_counts = []
    for degree in range(1, n + 1):
        value = {}
        for i in range(1, degree + 1):
            value = padd(value, pscale(pmul(e[degree - i], traces[i]),
                                      Fraction((-1) ** (i - 1), degree)))
        e.append(value)
        recurrence_term_counts.append(len(value))
    determinant = {}
    for perm in permutations(range(n)):
        monomial = tuple(int(perm[i] == j) for i in range(n) for j in range(n))
        determinant[monomial] = Fraction(sign(perm))
    assert e[n] == determinant
    # Check every e_j against the sum of principal j*j minors independently.
    from itertools import combinations
    for degree in range(1, n + 1):
        principal = {}
        for subset in combinations(range(n), degree):
            for perm in permutations(range(degree)):
                monomial = [0] * N
                for i, target in enumerate(perm):
                    monomial[subset[i] * n + subset[target]] += 1
                principal = padd(principal, {tuple(monomial): Fraction(sign(perm))})
        assert e[degree] == principal
    return {
        "n": n,
        "physical_variables": N,
        "shared_state_budget_upper_bound": (n - 2) * (N + 1),
        "matrix_power_states_each_internal_degree": N,
        "characteristic_coefficient_states_each_internal_degree": 1,
        "e_j_nonzero_monomial_counts": recurrence_term_counts,
        "trace_power_monomial_counts": [len(t) for t in traces[1:]],
        "determinant_verified_exactly": True,
        "all_principal_minor_coefficients_verified_exactly": True,
        "weighted_version": "Substitute a_ij=t_ij*x_ij; every identity remains exact, all t are arbitrary constants for the state realization.",
    }


def product_int(values):
    answer = 1
    for value in values:
        answer *= value
    return answer


def interpolate_coefficients(values):
    """Exact Newton forward-difference interpolation, ascending powers."""
    table = list(map(Fraction, values))
    differences = []
    while table:
        differences.append(table[0])
        table = [b - a for a, b in zip(table, table[1:])]
    answer = [Fraction(0)] * len(values)
    falling = [Fraction(1)]
    for j, coefficient in enumerate(differences):
        if j:
            new = [Fraction(0)] * (len(falling) + 1)
            for i, a in enumerate(falling):
                new[i] -= (j - 1) * a / j
                new[i + 1] += a / j
            falling = new
        for i, a in enumerate(falling):
            answer[i] += coefficient * a
    return answer


def ehrhart_checks():
    result = {}
    for n, maxk in [(2, 10), (3, 10), (4, 10)]:
        values = [contingency_count(n, i) for i in range(maxk + 1)]
        degree = (n - 1) ** 2
        coefficients = interpolate_coefficients(values[:degree + 1])
        assert coefficients[-1] != 0
        assert all(sum(c * i ** j for j, c in enumerate(coefficients)) == values[i]
                   for i in range(degree + 1, maxk + 1))
        result[str(n)] = {
            "margins_k": list(range(maxk + 1)),
            "counts": values,
            "interpolated_polynomial_coefficients_ascending": [str(c) for c in coefficients],
            "expected_ehrhart_degree": degree,
            "additional_exact_check_indices": list(range(degree + 1, maxk + 1)),
            "qualification": "Interpolation and finite validation only; the global Ehrhart theorem requires a separate mathematical proof.",
        }
    return result


def main():
    start = time.time()
    ranks = []
    for n, maxk in [(2, 8), (3, 8), (4, 6)]:
        for k in range(maxk + 1):
            row = exponent_fibers(n, k)
            ranks.append(row)
            print(f"n={n} k={k}: domain={row['test_dimension']} rank={row['per_rank']} mixed={row['mixed_sign_fibers']}", flush=True)
    result = {
        "arithmetic": "Python standard library only; exact integers and Fractions throughout",
        "rank_method": "Each monomial test maps to a single nonzero exponent-basis vector, so rank equals the exact number of nonempty fibers.",
        "pullback_ranks": ranks,
        "ehrhart": ehrhart_checks(),
        "cubic_coherent_countermodel": cubic_one_state_check(),
        "quartic_projection_surjectivity": quartic_projection_surjectivity(),
        "easy_row_product_mask": [row_product_mask_check(n) for n in range(2, 5)],
        "row_product_full_space_ranks": [row_product_full_space_ranks(n) for n in range(2, 5)],
        "support_conditional_cubic": support_conditional_cubic_checks(),
        "segre_relation_counterexamples": [segre_relation_counterexample(n) for n in range(2, 5)],
        "cubic_laplace_upper": cubic_laplace_upper_check(),
        "quartic_two_state_support": quartic_two_state_support_check(),
        "newton_shared_states": [newton_shared_state_check(n) for n in range(2, 5)],
    }
    result["runtime_seconds"] = round(time.time() - start, 3)
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote {OUT}; {result['runtime_seconds']} seconds", flush=True)


if __name__ == "__main__":
    main()

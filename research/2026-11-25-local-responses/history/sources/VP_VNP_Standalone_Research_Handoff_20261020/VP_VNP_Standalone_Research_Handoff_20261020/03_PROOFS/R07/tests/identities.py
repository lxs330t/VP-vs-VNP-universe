#!/usr/bin/env python3
"""Round 7 identities branch: exact apolar checks, standard library only."""
from fractions import Fraction
from itertools import combinations
from math import factorial, comb
import json
from pathlib import Path


def rref(matrix):
    a = [list(map(Fraction, row)) for row in matrix]
    if not a:
        return a, []
    pivots = []
    row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        scale = a[row][col]
        a[row] = [x / scale for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[row])]
        pivots.append(col)
        row += 1
        if row == len(a):
            break
    return a, pivots


def rank(a):
    return len(rref(a)[1])


def nullspace(a):
    reduced, pivots = rref(a)
    n = len(a[0])
    vectors = []
    for col in range(n):
        if col in pivots:
            continue
        v = [Fraction(0)] * n
        v[col] = 1
        for row, p in enumerate(pivots):
            v[p] = -reduced[row][col]
        vectors.append(v)
    return vectors


def exp(*indices, size=8):
    v = [0] * size
    for i in indices:
        v[i] += 1
    return tuple(v)


def exp_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def grade(e):
    return (sum(e[:4]), sum(e[4:])) + tuple(e[i] + e[i + 4] for i in range(4))


def generators(sign):
    # sign=-1: permanent annihilator; +1: determinant annihilator.
    gs = []
    for row in range(2):
        for i, j in combinations(range(4), 2):
            p = {exp(4 * row + i, 4 * row + j): 1}
            gs.append((f"{'A' if row == 0 else 'B'}{i+1}{j+1}", p))
    for i, j in combinations(range(4), 2):
        gs.append((f"C{i+1}{j+1}", {exp(i, 4+j): 1, exp(j, 4+i): sign}))
    return gs


def component(gs, target, coeff_degree):
    coeffs = [exp(*ind) for ind in combinations(range(8), coeff_degree)]
    # All columns of target have degree <=1, so squarefree coefficients suffice.
    basis, images = [], []
    for gi, (_, poly) in enumerate(gs):
        for co in coeffs:
            image = {exp_add(co, mon): c for mon, c in poly.items()}
            if grade(next(iter(image))) == target:
                basis.append((gi, co))
                images.append(image)
    mons = sorted(set().union(*(set(p) for p in images)))
    mat = [[p.get(mon, 0) for p in images] for mon in mons]
    return basis, mat


def block_check(sign):
    gs = generators(sign)
    target = (2, 2, 1, 1, 1, 1)
    basis, d1 = component(gs, target, 2)
    where = {key: i for i, key in enumerate(basis)}
    images = []
    for missing in range(8):
        target3 = list(target)
        target3[missing // 4] -= 1
        target3[2 + missing % 4] -= 1
        small_basis, mat = component(gs, tuple(target3), 1)
        for syz in nullspace(mat):
            v = [Fraction(0)] * len(basis)
            for coefficient, (gi, co) in zip(syz, small_basis):
                if coefficient:
                    v[where[(gi, exp_add(co, exp(missing)))]] += coefficient
            images.append(v)
    linear_generated = list(map(list, zip(*images)))
    rho = [0] * len(basis)
    ga = next(i for i, (name, _) in enumerate(gs) if name == 'A12')
    gb = next(i for i, (name, _) in enumerate(gs) if name == 'B34')
    rho[where[(ga, exp(6, 7))]] = 1
    rho[where[(gb, exp(0, 1))]] = -1
    assert all(sum(a*b for a,b in zip(row, rho)) == 0 for row in d1)
    result = {
        'sign': sign, 'generator_component_dimension': len(basis),
        'image_rank': rank(d1), 'kernel_dimension': len(basis) - rank(d1),
        'linear_generated_rank': rank(linear_generated),
        'rank_after_adjoining_rho': rank([row+[rho[i]] for i,row in enumerate(linear_generated)]),
    }
    if sign == -1:
        functional = [1 if gs[gi][0].startswith('A') else -1 if gs[gi][0].startswith('B') else 0
                      for gi, co in basis]
        assert all(sum(w*x for w,x in zip(functional,col)) == 0 for col in images)
        result['functional_on_rho'] = sum(w*x for w,x in zip(functional,rho))
        assert result['linear_generated_rank'] == 17
        assert result['rank_after_adjoining_rho'] == 18
    else:
        assert result['linear_generated_rank'] == 18
        assert result['rank_after_adjoining_rho'] == 18
    return result


def compositions(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for rest in compositions(total - first, parts - 1):
                yield (first,) + rest


def gaussian_moment(alpha):
    if any(a % 2 for a in alpha):
        return Fraction(0)
    value = Fraction(1)
    for a in alpha:
        value *= Fraction(factorial(a), 2**(a//2) * factorial(a//2))
    return value


def derivative_constant_qpower(alpha, m):
    if any(a % 2 for a in alpha):
        return 0
    value = factorial(m)
    for a in alpha:
        value *= factorial(a)
        value //= factorial(a//2)
    return value


def gaussian_check(n, m):
    mons = list(compositions(m, n))
    gram = []
    for a in mons:
        row = []
        for b in mons:
            exponent = exp_add(a,b)
            actual = derivative_constant_qpower(exponent,m)
            expected = 2**m * factorial(m) * gaussian_moment(exponent)
            assert actual == expected
            row.append(actual)
        gram.append(row)
    result = {'N': n, 'm': m, 'dimension': len(mons), 'middle_rank': rank(gram)}
    assert result['middle_rank'] == len(mons)
    return result


def main():
    result = {
        'apolar_syzygy_block': [block_check(-1), block_check(1)],
        'gaussian_middle_catalecticants': [gaussian_check(n,m) for n,m in [(2,2),(3,2),(3,3),(4,3)]],
        'easy_product_quadrics_vs_permanent': []
    }
    for n in (4,6,8,10,20):
        r, b = n//2, 2*n
        c = comb(b+1,2)-1
        lower = comb(r,2)*c*c
        target = 2*comb(n,2)*comb(n,4)
        assert lower > target
        result['easy_product_quadrics_vs_permanent'].append({
            'n':n, 'N':n*n, 'state_upper':n-2,
            'MC_upper':n*n+n//2-1,
            'easy_beta_2_4_lower':lower,'permanent_beta_2_4':target,
            'ratio':str(Fraction(lower,target))
        })
    out = Path(__file__).with_name('identities_results.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()

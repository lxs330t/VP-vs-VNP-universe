"""Exact finite checks for Local Taylor Jets. Python 3.9+, standard library."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def one_cycle(perm):
    i = perm[0]
    length = 1
    while i != 0:
        i = perm[i]
        length += 1
    return length == len(perm)


def matchings(n, h):
    for rows in combinations(range(n), h):
        for cols in permutations(range(n), h):
            yield tuple(zip(rows, cols))


def ones_jets():
    trials = 0
    for n in range(1, 7):
        perms = list(permutations(range(n)))
        for h in range(1, n + 1):
            full = Counter()
            block = Counter()
            hc_principal = Counter()
            for perm in perms:
                for rows in combinations(range(n), h):
                    mon = tuple((i, perm[i]) for i in rows)
                    full[mon] += 1
                    if all(i < h and j < h for i, j in mon):
                        block[mon] += 1
                        if one_cycle(perm):
                            hc_principal[mon] += 1
            factor = factorial(n - h)
            wanted = Counter({m: factor for m in matchings(n, h)})
            block_target = Counter({tuple(enumerate(p)): factor
                                    for p in permutations(range(h))})
            check(full == wanted and block == block_target, ("ones", n, h))
            if h < n:
                check(not hc_principal, ("HC principal", n, h))
            trials += 1
    print(f"PASS full and block all-ones jets: {trials} (N,h) pairs, all monomials")
    print("PASS HC principal-block zero for every 1 <= h < N <= 6")


def positive_parts(d, cap):
    return [min(cap, d - i) for i in range(0, d, cap)]


def witness(d, p, hc):
    parts = positive_parts(d, p if hc else p - 1)
    r = len(parts)
    if hc:
        arcs = []
        for i, count in enumerate(parts):
            arcs.append((i, (i + 1) % r))
            arcs.extend([(i, i)] * (count - 1))
        mat = [[int(end == start) for start, _ in arcs] for _, end in arcs]
    else:
        labels = [i for i, count in enumerate(parts) for _ in range(count)]
        mat = [[int(i == j) for j in labels] for i in labels]
    scale = 1
    for count in parts:
        scale *= factorial(count - 1 if hc else count)
    return mat, r, scale


def rank_mod(mat, p):
    mat = [row[:] for row in mat]
    rank = 0
    for j in range(len(mat[0])):
        pivot = next((i for i in range(rank, len(mat)) if mat[i][j] % p), None)
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        inverse = pow(mat[rank][j] % p, -1, p)
        for i in range(rank + 1, len(mat)):
            coeff = mat[i][j] * inverse % p
            mat[i] = [(a - coeff*b) % p for a, b in zip(mat[i], mat[rank])]
        rank += 1
    return rank


def check_block(n, h, p, hc, perms, ones_base=False):
    d = n - h
    constant, r, scale = witness(d, p, hc)
    if ones_base:
        constant = [[1] * d for _ in range(d)]
        scale = factorial(d - 1) if hc else factorial(d)
    else:
        check(rank_mod(constant, p) == r, ("witness rank", n, h, p, hc))
        check(scale % p != 0, ("witness scalar", n, h, p, hc))

    # Cells of X are tagged with their LOCAL formal variable (i,j).
    # With ones_base we only collect the h-th coefficient, so any contributing
    # permutation uses every X row. All unused entries must lie in the complement.
    rows = list(range(h))
    cols = [h] + list(range(1, h)) if hc else rows[:]
    other_rows = list(range(h, n))
    other_cols = [0] + list(range(h + 1, n)) if hc else other_rows[:]
    table = [[0] * n for _ in range(n)]
    for i, site in enumerate(rows):
        for j, dest in enumerate(cols):
            table[site][dest] = (i, j)
    for i, site in enumerate(other_rows):
        for j, dest in enumerate(other_cols):
            table[site][dest] = constant[i][j]

    found = Counter()
    for perm in perms:
        mon = []
        coeff = 1
        for i, j in enumerate(perm):
            cell = table[i][j]
            if isinstance(cell, tuple):
                mon.append(cell)
            elif cell:
                coeff *= cell
            else:
                break
        else:
            found[tuple(mon)] += coeff
    expected = Counter({tuple(enumerate(s)): scale for s in permutations(range(h))
                        if not hc or one_cycle(s)})
    check(found == expected, ("split or diagonal block", n, h, p, hc, ones_base))


def witness_checks():
    trials = 0
    zero_char = 0
    for n in range(2, 8):
        perms = list(permutations(range(n)))
        cycles = [s for s in perms if one_cycle(s)]
        for h in range(1, n):
            check_block(n, h, 2, True, cycles, ones_base=True)
            zero_char += 1
            for p in (2, 3, 5):
                check_block(n, h, p, False, perms)
                check_block(n, h, p, True, cycles)
                trials += 2
    print(f"PASS rank and full symbolic block identities: {trials} (N,h,p,family) cases")
    print(f"PASS characteristic-zero HC off-principal response: {zero_char} (N,h) pairs")


def generic_factorizations():
    # In C=UV a term of the expansion selects a colour for each row.
    # The row-colour and column-colour vectors uniquely identify a U,V monomial.
    trials = 0
    for d in range(1, 7):
        perms = list(permutations(range(d)))
        for r in (1, 2):
            per_coeff, hc_coeff = Counter(), Counter()
            for s in perms:
                cycle = one_cycle(s)
                for row_colours in product(range(r), repeat=d):
                    col_colours = [0] * d
                    for i, j in enumerate(s):
                        col_colours[j] = row_colours[i]
                    key = row_colours, tuple(col_colours)
                    per_coeff[key] += 1
                    if cycle:
                        hc_coeff[key] += 1
            for p in (2, 3, 5):
                for coeff, bound in ((per_coeff, r * (p - 1)), (hc_coeff, r * p)):
                    nonzero = any(value % p for value in coeff.values())
                    check(nonzero == (d <= bound), ("generic rank", d, r, p, bound))
                    trials += 1
    print(f"PASS generic rank-r factorization over F_p: {trials} (d,r,p,family) cases")


if __name__ == "__main__":
    ones_jets()
    witness_checks()
    generic_factorizations()
    print("All finite checks passed. The general bounds use the proofs in 01 and 02.")

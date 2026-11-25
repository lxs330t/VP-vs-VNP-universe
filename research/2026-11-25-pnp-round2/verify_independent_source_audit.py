"""Independent finite checks of the source certificate.

Each coefficient is evaluated as an actual determinant of its row coefficient
matrix. The filtration formula is not used to generate the tested matrices.
These finite checks complement, and do not prove, the analytic audit.
"""

from itertools import permutations, product
from math import comb
from pathlib import Path
import json
import random

MODULUS = 1009
SEED = 33020261125


def determinant(matrix):
    a = [row[:] for row in matrix]
    answer = 1
    for col in range(len(a)):
        pivot = next((j for j in range(col, len(a)) if a[j][col] % MODULUS), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[pivot], a[col] = a[col], a[pivot]
            answer = -answer
        value = a[col][col] % MODULUS
        answer = answer * value % MODULUS
        inverse = pow(value, -1, MODULUS)
        for row in range(col + 1, len(a)):
            multiplier = a[row][col] * inverse % MODULUS
            for j in range(col + 1, len(a)):
                a[row][j] = (a[row][j] - multiplier * a[col][j]) % MODULUS
    return answer % MODULUS


def matrix_rank(matrix):
    a = [row[:] for row in matrix]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((j for j in range(rank, len(a)) if a[j][col] % MODULUS), None)
        if pivot is None:
            continue
        a[pivot], a[rank] = a[rank], a[pivot]
        inverse = pow(a[rank][col], -1, MODULUS)
        a[rank] = [value * inverse % MODULUS for value in a[rank]]
        for row in range(rank + 1, len(a)):
            multiplier = a[row][col]
            if multiplier:
                a[row] = [(x - multiplier * y) % MODULUS
                          for x, y in zip(a[row], a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank


LOCAL_COORDINATES = [
    ((0, 1, 2), (0, 0)), ((1, 2, 0), (1, 1)), ((2, 0, 1), (2, 2)),
    ((0, 2, 1), (0, 1)), ((2, 1, 0), (1, 2)), ((1, 0, 2), (2, 0)),
]


def one_trial(rng, n, d, kind):
    k, remainder = divmod(n, 3)
    columns = list(range(n))
    rng.shuffle(columns)
    weights = [[rng.randrange(1, MODULUS) if kind != "zero"
                else (rng.randrange(4) == 0) * rng.randrange(1, MODULUS)
                for _ in range(n)] for _ in range(n)]
    u = [[[rng.randrange(MODULUS) for _ in range(n)] for _ in range(d)]
         for _ in range(n)]
    v = [[rng.randrange(MODULUS) for _ in range(n)] for _ in range(d)]
    residual_orders = list(permutations(range(remainder)))
    a = [[0] * (3 ** k * len(residual_orders)) for _ in range(3 ** k)]
    for choices in product(range(6), repeat=k):
        sigma = []
        row = col = 0
        for block, choice in enumerate(choices):
            permutation, (i, j) = LOCAL_COORDINATES[choice]
            sigma.extend(columns[3 * block + h] for h in permutation)
            row = 3 * row + i
            col = 3 * col + j
        for residual_index, residual_order in enumerate(residual_orders):
            full_sigma = sigma + [columns[3 * k + h] for h in residual_order]
            coefficient_matrix = [
                [(weights[i][full_sigma[i]] if j == full_sigma[i] else 0)
                 + sum(u[i][channel][full_sigma[i]] * v[channel][j]
                       for channel in range(d))
                 for j in range(n)] for i in range(n)
            ]
            a[row][col * len(residual_orders) + residual_index] = determinant(coefficient_matrix)
    actual_rank = matrix_rank(a)
    filtration_bound = sum(comb(k, j) * 2 ** (k - j) for j in range(min(d, k) + 1))
    grassmann_bound = 2 ** k * comb(2 * d, d)
    assert actual_rank <= min(filtration_bound, grassmann_bound)
    return {
        "n": n, "d": d, "kind": kind, "column_order": columns,
        "rank_mod_1009": actual_rank, "D_bound": filtration_bound,
        "grassmann_bound": grassmann_bound, "matrix_shape": [len(a), len(a[0])],
    }


def main():
    rng = random.Random(SEED)
    trials = []
    for n, d in [(6, 1), (7, 1), (8, 1), (9, 1), (9, 2), (10, 2), (11, 2)]:
        for kind in ["generic", "zero"]:
            for _ in range(2):
                trials.append(one_trial(rng, n, d, kind))
    # The first case tests the stronger Grassmann bound beyond the filtration
    # bound. The second checks nontrivial two-channel coupling in a larger block.
    trials.append(one_trial(rng, 12, 1, "generic"))
    trials.append(one_trial(rng, 15, 2, "generic"))
    output = {
        "test": "Direct coefficient determinants; nonconsecutive column groups; zero and generic weights",
        "seed": SEED, "prime": MODULUS, "trials": trials,
        "scope": "Finite checks only. The analytic proof is in INDEPENDENT_SOURCE_AUDIT.md.",
    }
    target = Path(__file__).with_name("INDEPENDENT_SOURCE_AUDIT_CHECKS.json")
    target.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"trials": len(trials), "passed": True, "last_two": trials[-2:]}))


if __name__ == "__main__":
    main()

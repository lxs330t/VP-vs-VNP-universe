"""Reproducible same-degree sparse apolar calibration, using exact integers.

No external packages or absolute paths are required.
The script checks n=6, k=3, q=1 with 36 positively weighted k-blocks.
A full rank modulo a prime certifies full rank over Q, hence over C.
"""

from itertools import combinations, permutations
from pathlib import Path
from math import comb
import json
import random

PRIME = 1000003


def elimination(matrix):
    a = [[entry % PRIME for entry in row] for row in matrix]
    pivots = []
    rank = 0
    for col in range(len(a[0])):
        pivot = next((row for row in range(rank, len(a)) if a[row][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][col], -1, PRIME)
        a[rank] = [(entry * inverse) % PRIME for entry in a[rank]]
        for row in range(rank + 1, len(a)):
            factor = a[row][col]
            if factor:
                a[row] = [(x - factor * y) % PRIME
                          for x, y in zip(a[row], a[rank])]
        pivots.append(col)
        rank += 1
        if rank == len(a):
            break
    return rank, pivots


def determinant_mod(matrix):
    a = [[entry % PRIME for entry in row] for row in matrix]
    value = 1
    for col in range(len(a)):
        pivot = next((row for row in range(col, len(a)) if a[row][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            value = -value
        pivot_value = a[col][col]
        value = value * pivot_value % PRIME
        inverse = pow(pivot_value, -1, PRIME)
        for row in range(col + 1, len(a)):
            factor = a[row][col] * inverse % PRIME
            for j in range(col, len(a)):
                a[row][j] = (a[row][j] - factor * a[col][j]) % PRIME
    return value % PRIME


def main():
    n, k, q = 6, 3, 1
    r = comb(n, q) ** 2
    subsets = list(combinations(range(n), k))
    blocks = [(i, j) for i in subsets for j in subsets]
    rng = random.Random(20261104)
    selected = rng.sample(blocks, r)
    weights = [rng.randint(1, r + 1) for _ in selected]
    polynomial = {}
    for (rows, cols), weight in zip(selected, weights):
        for sigma in permutations(range(k)):
            monomial = tuple(sorted(rows[a] * n + cols[sigma[a]] for a in range(k)))
            polynomial[monomial] = polynomial.get(monomial, 0) + weight

    derivatives = []
    column_set = set()
    for variable in range(n * n):
        derivative = {}
        for monomial, coefficient in polynomial.items():
            if variable in monomial:
                remainder = tuple(x for x in monomial if x != variable)
                derivative[remainder] = derivative.get(remainder, 0) + coefficient
        derivatives.append(derivative)
        column_set.update(derivative)
    columns = sorted(column_set)
    matrix = [[derivative.get(column, 0) for column in columns]
              for derivative in derivatives]
    rank, pivots = elimination(matrix)
    assert rank == r, (rank, r)
    minor = [[row[col] for col in pivots] for row in matrix]
    certificate = determinant_mod(minor)
    assert certificate != 0
    assert len(selected) <= r and all(1 <= c <= r + 1 for c in weights)
    assert all(len(monomial) == k for monomial in polynomial)

    record = {
        "n": n, "k": k, "q": q, "seed": 20261104,
        "prime": PRIME, "rank": rank,
        "nonzero_minor_mod_prime": certificate,
        "indexing": "rows and columns are zero-based",
        "blocks": [{"rows": list(i), "columns": list(j), "coefficient": c}
                   for (i, j), c in zip(selected, weights)],
        "minor_columns_as_edge_lists": [
            [[edge // n, edge % n] for edge in columns[col]] for col in pivots
        ],
    }
    output = Path(__file__).with_name("sparse_apolar_example.json")
    output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"PASS sparse same-degree example: n={n}, k={k}, q={q}, "
          f"blocks={len(selected)} <= {r}.")
    print(f"PASS positive integer weights in [1,{r+1}]; "
          f"first-derivative rank={rank} modulo {PRIME}; "
          f"minor determinant={certificate}.")
    print("The nonzero integer minor modulo the prime certifies rank 36 over Q "
          "and C, hence exactly the same degree <=1 apolar relations as R_6,3.")
    print(f"Reproduction certificate saved to {output.name}.")


if __name__ == "__main__":
    main()

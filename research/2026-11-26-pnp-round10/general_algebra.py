"""Independent finite-field reference evaluator for the corank-one fingerprint.

This implementation is independent of the production evaluator. It uses direct
Gaussian elimination, explicit inverse matrices and exact characteristic-two
arithmetic. The formula is defined at singular coefficient matrices as well.
"""

from itertools import product


class GF2m:
    def __init__(self, degree, modulus):
        self.degree = degree
        self.modulus = modulus
        self.q = 1 << degree
        self.mask = self.q - 1

    def mul(self, a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a <<= 1
            if a & self.q:
                a ^= self.modulus
        return result

    def power(self, a, exponent):
        result = 1
        while exponent:
            if exponent & 1:
                result = self.mul(result, a)
            a = self.mul(a, a)
            exponent >>= 1
        return result

    def inv(self, a):
        if not a:
            raise ZeroDivisionError
        return self.power(a, self.q - 2)

    def dot(self, a, b):
        result = 0
        for x, y in zip(a, b):
            result ^= self.mul(x, y)
        return result


def elimination_pivots(matrix, field):
    """Return original row indices and column indices of an invertible minor."""
    rows = [list(row) for row in matrix]
    labels = list(range(len(rows)))
    width = len(rows[0]) if rows else 0
    rank = 0
    row_indices, columns = [], []
    for col in range(width):
        pivot = next((j for j in range(rank, len(rows)) if rows[j][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        labels[rank], labels[pivot] = labels[pivot], labels[rank]
        scale = field.inv(rows[rank][col])
        rows[rank] = [field.mul(scale, x) for x in rows[rank]]
        for j in range(rank + 1, len(rows)):
            scale = rows[j][col]
            if scale:
                rows[j] = [a ^ field.mul(scale, b) for a, b in zip(rows[j], rows[rank])]
        row_indices.append(labels[rank])
        columns.append(col)
        rank += 1
        if rank == len(rows):
            break
    return row_indices, columns


def inverse_and_determinant(matrix, field):
    n = len(matrix)
    if not n:
        return [], 1
    rows = [list(row) + [int(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    determinant = 1
    for col in range(n):
        pivot = next((j for j in range(col, n) if rows[j][col]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        rows[col], rows[pivot] = rows[pivot], rows[col]
        value = rows[col][col]
        determinant = field.mul(determinant, value)
        scale = field.inv(value)
        rows[col] = [field.mul(scale, x) for x in rows[col]]
        for j in range(n):
            if j != col and rows[j][col]:
                scale = rows[j][col]
                rows[j] = [a ^ field.mul(scale, b) for a, b in zip(rows[j], rows[col])]
    return [row[n:] for row in rows], determinant


def determinant(matrix, field):
    try:
        return inverse_and_determinant(matrix, field)[1]
    except ValueError:
        return 0


def explicit_fingerprint(B, constants, field):
    """Definition: sum over binary inputs, even when coefficients lie in GF(2^m)."""
    r = len(B[0]) if B else 0
    result = 0
    for z in range(1 << r):
        value = 1
        for row, constant in zip(B, constants):
            linear = constant
            for j, coefficient in enumerate(row):
                if (z >> j) & 1:
                    linear ^= coefficient
            value = field.mul(value, linear)
        result ^= value
    return result


def collision_expansion(B, constants, field):
    """Independent division-free minor expansion; intentionally not optimized."""
    m = len(B)
    r = len(B[0]) if B else 0
    assert m == r + 1
    result = 0
    for i in range(m):
        minor = [row for k, row in enumerate(B) if k != i]
        result ^= field.mul(constants[i], determinant(minor, field))
    for j in range(r):
        for i in range(m):
            for k in range(i + 1, m):
                minor = [[x for col, x in enumerate(row) if col != j]
                         for row_id, row in enumerate(B) if row_id not in (i, k)]
                term = field.mul(B[i][j], B[k][j])
                result ^= field.mul(term, determinant(minor, field))
    return result


def singular_safe_fingerprint(B, constants, field, with_details=False):
    """Evaluate the affine-product parity in O(r^3) field operations."""
    m = len(B)
    r = len(B[0]) if B else 0
    assert m == r + 1 and len(constants) == m
    if not r:
        result, info = constants[0], {"rank": 0, "branch": "zero_dimension"}
        return (result, info) if with_details else result
    selected, columns = elimination_pivots(B, field)
    rank = len(selected)
    info = {"rank": rank}
    if rank <= r - 2:
        result = 0
        info["branch"] = "lower_rank"
    elif rank == r:
        omitted = next(i for i in range(m) if i not in selected)
        D = [B[i] for i in selected]
        inv, det = inverse_and_determinant(D, field)
        alpha = [field.dot(B[omitted], [inv[j][i] for j in range(r)]) for i in range(r)]
        value = constants[omitted]
        for i, row_id in enumerate(selected):
            replacement = field.dot([field.mul(x, x) for x in D[i]], [inv[j][i] for j in range(r)])
            value ^= field.mul(alpha[i], constants[row_id] ^ replacement)
        result = field.mul(det, value)
        info["branch"] = "full_rank"
    else:
        a, b = [i for i in range(m) if i not in selected]
        c = next(j for j in range(r) if j not in columns)
        M = [[B[i][j] for j in columns] for i in selected]
        inv, det = inverse_and_determinant(M, field)
        p, q, v = [0] * m, [0] * m, [0] * r
        p[a] = q[b] = v[c] = 1
        for i, original_row in enumerate(selected):
            p[original_row] = field.dot([B[a][j] for j in columns], [inv[j][i] for j in range(rank)])
            q[original_row] = field.dot([B[b][j] for j in columns], [inv[j][i] for j in range(rank)])
        for i, original_col in enumerate(columns):
            v[original_col] = field.dot(inv[i], [B[j][c] for j in selected])
        assert all(field.dot(p, [B[i][j] for i in range(m)]) == 0 for j in range(r))
        assert all(field.dot(q, [B[i][j] for i in range(m)]) == 0 for j in range(r))
        assert all(field.dot(row, v) == 0 for row in B)
        value = 0
        for i in range(m):
            row_square = [field.mul(x, x) for x in B[i]]
            value ^= field.mul(field.mul(p[i], q[i]), field.dot(v, row_square))
        result = field.mul(det, value)
        info.update(branch="corank_one", left_p=p, left_q=q, right_v=v)
    return (result, info) if with_details else result


def complementary_points(A):
    n = len(A)
    return [x for x in range(1 << n)
            if all(not ((x >> i) & 1) or not ((row & x).bit_count() & 1)
                   for i, row in enumerate(A))]


def odd_rainbow_circuit(A, target):
    """Small exhaustive reference for the signed rainbow-circuit reformulation.

    Columns are (A_i, unit_i), ordered in adjacent pairs; A_i means column i
    of the input matrix. The parity label of A_i is target_i and of unit_i is 0.
    """
    n = len(A)
    columns = []
    labels = []
    for i in range(n):
        columns.extend([sum(((A[j] >> i) & 1) << j for j in range(n)), 1 << i])
        labels.extend([(target >> i) & 1, 0])
    for choices in product((-1, 0, 1), repeat=n):
        subset = [2 * i + choice for i, choice in enumerate(choices) if choice >= 0]
        if not subset:
            continue
        xor_value = parity = 0
        for j in subset:
            xor_value ^= columns[j]
            parity ^= labels[j]
        if xor_value or not parity:
            continue
        # Choose a minimal odd dependence, then split off an even proper
        # dependence until it is a circuit. This reference just checks subsets.
        circuit = True
        for mask in range(1, (1 << len(subset)) - 1):
            check = 0
            for k, index in enumerate(subset):
                if (mask >> k) & 1:
                    check ^= columns[index]
            if not check:
                circuit = False
                break
        if circuit:
            source = sum(1 << i for i, choice in enumerate(choices) if choice == 0)
            return {"circuit_columns": subset, "witness": source}
    return None

"""Singular-safe characteristic-two fingerprint and general randomized search.

All returned SAT witnesses are checked over F2. NOT_FOUND is a one-sided
randomized outcome, not a deterministic UNSAT certificate. No SAT oracle is
used. The evaluator itself and extraction after a nonzero value are deterministic.
"""

from dataclasses import dataclass
from random import Random, SystemRandom


def poly_mod(a, b):
    while a and a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def poly_gcd(a, b):
    while b:
        a, b = b, poly_mod(a, b)
    return a


def poly_square_mod(a, modulus):
    square = sum(((a >> i) & 1) << (2*i) for i in range(a.bit_length()))
    return poly_mod(square, modulus)


def irreducible(modulus, degree):
    if modulus.bit_length() != degree+1 or not modulus & 1:
        return False
    x = poly_mod(2, modulus)
    power = x
    for i in range(1, degree+1):
        power = poly_square_mod(power, modulus)
        if i <= degree//2 and poly_gcd(power ^ x, modulus) != 1:
            return False
    return power == x


@dataclass(frozen=True)
class BinaryField:
    degree: int
    modulus: int

    @classmethod
    def create(cls, degree):
        if degree < 1:
            raise ValueError("positive extension degree required")
        for modulus in range((1 << degree) | 1, 1 << (degree+1), 2):
            if irreducible(modulus, degree):
                return cls(degree, modulus)
        raise AssertionError("irreducible polynomial existence")

    @property
    def order(self):
        return 1 << self.degree

    def mul(self, a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a <<= 1
            if a & self.order:
                a ^= self.modulus
        return result

    def pow(self, a, exponent):
        result = 1
        while exponent:
            if exponent & 1:
                result = self.mul(result, a)
            a = self.mul(a, a)
            exponent >>= 1
        return result

    def inv(self, a):
        if not a:
            raise ZeroDivisionError("zero field element")
        return self.pow(a, self.order-2)

    def dot(self, a, b):
        result = 0
        for x, y in zip(a, b):
            result ^= self.mul(x, y)
        return result


def rank_profile(matrix, field):
    """Return original row and column indices of a nonsingular rank minor."""
    work = [list(row) for row in matrix]
    if not work:
        return [], []
    row_ids = list(range(len(work)))
    rows, columns = [], []
    for j in range(len(work[0])):
        k = len(rows)
        pivot = next((i for i in range(k, len(work)) if work[i][j]), None)
        if pivot is None:
            continue
        work[k], work[pivot] = work[pivot], work[k]
        row_ids[k], row_ids[pivot] = row_ids[pivot], row_ids[k]
        rows.append(row_ids[k])
        columns.append(j)
        scale = field.inv(work[k][j])
        work[k] = [field.mul(x, scale) for x in work[k]]
        for i in range(k+1, len(work)):
            scale = work[i][j]
            if scale:
                work[i] = [x ^ field.mul(scale, y) for x, y in zip(work[i], work[k])]
    return rows, columns


def inverse_det(matrix, field):
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("square matrix required")
    work = [list(row) + [int(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    determinant = 1
    for j in range(n):
        pivot = next((i for i in range(j, n) if work[i][j]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        work[j], work[pivot] = work[pivot], work[j]
        determinant = field.mul(determinant, work[j][j])
        scale = field.inv(work[j][j])
        work[j] = [field.mul(x, scale) for x in work[j]]
        for i in range(n):
            if i != j and work[i][j]:
                scale = work[i][j]
                work[i] = [x ^ field.mul(scale, y) for x, y in zip(work[i], work[j])]
    return [row[n:] for row in work], determinant


def fingerprint(normals, constants, field, return_branch=False):
    """Evaluate sum_{z in F2^r} product_{i=0}^r(c_i + B_i z).

    O((r+1)^3) field operations, including singular weighted-normal matrices.
    Inputs may have arbitrary coefficients in the supplied characteristic-two
    field. Squaring is field squaring, not an integer square.
    """
    t = len(normals)
    if t == 0 or len(constants) != t:
        raise ValueError("r+1 factors required")
    r = t-1
    if any(len(row) != r for row in normals):
        raise ValueError("normal matrix must have shape (r+1,r)")
    if r == 0:
        value, branch = constants[0], "zero_variables"
    else:
        selected, columns = rank_profile(normals, field)
        q = len(selected)
        if q < r-1:
            value, branch = 0, "rank_at_most_r_minus_2"
        elif q == r:
            omitted = next(i for i in range(t) if i not in selected)
            block = [normals[i] for i in selected]
            inv, det = inverse_det(block, field)
            alpha = [field.dot(normals[omitted], [inv[j][i] for j in range(r)]) for i in range(r)]
            total = constants[omitted]
            for i in range(r):
                collision = field.dot([field.mul(x, x) for x in block[i]],
                                      [inv[j][i] for j in range(r)])
                total ^= field.mul(alpha[i], constants[selected[i]] ^ collision)
            value, branch = field.mul(det, total), "full_column_rank"
        else:
            omitted_rows = [i for i in range(t) if i not in selected]
            a, b = omitted_rows
            c = next(j for j in range(r) if j not in columns)
            minor = [[normals[i][j] for j in columns] for i in selected]
            inv, det = inverse_det(minor, field)
            p, qvec, v = [0]*t, [0]*t, [0]*r
            p[a], qvec[b], v[c] = 1, 1, 1
            for k, i in enumerate(selected):
                p[i] = field.dot([normals[a][j] for j in columns], [inv[l][k] for l in range(r-1)])
                qvec[i] = field.dot([normals[b][j] for j in columns], [inv[l][k] for l in range(r-1)])
            for k, j in enumerate(columns):
                v[j] = field.dot(inv[k], [normals[i][c] for i in selected])
            total = 0
            for i in range(t):
                collision = field.dot(v, [field.mul(x, x) for x in normals[i]])
                total ^= field.mul(field.mul(p[i], qvec[i]), collision)
            value, branch = field.mul(det, total), "rank_r_minus_1"
    return (value, branch) if return_branch else value


def literal_system(rows, target):
    """Parametrize e*x=1 and return the two affine truth literals per clause."""
    n = len(rows)
    if not 0 < target < 1 << n or any(not 0 <= row < 1 << n for row in rows):
        raise ValueError("valid binary matrix and nonzero target required")
    pivot = (target & -target).bit_length()-1
    free = [i for i in range(n) if i != pivot]
    offset = 1 << pivot
    source_columns = [(1 << i) ^ (((target >> i) & 1) << pivot) for i in free]
    coordinate_normals = [sum(((column >> i) & 1) << j for j, column in enumerate(source_columns))
                          for i in range(n)]
    literals = []
    for i, row in enumerate(rows):
        normal = 0
        for j in range(n):
            if row >> j & 1:
                normal ^= coordinate_normals[j]
        literals.append(((coordinate_normals[i], 1 ^ int(i == pivot)),
                         (normal, 1 ^ ((row >> pivot) & 1))))
    return literals, offset, source_columns


def evaluate_literals(literals, weights, field):
    r = len(literals)-1
    normals, constants = [], []
    for pair, (u, v) in zip(literals, weights):
        (a, c), (b, d) = pair
        normals.append([(u if a >> j & 1 else 0) ^ (v if b >> j & 1 else 0) for j in range(r)])
        constants.append((u if c else 0) ^ (v if d else 0))
    return fingerprint(normals, constants, field)


def binary_unique_solution(equations, dimension):
    pivots = {}
    for normal, rhs in equations:
        row = normal | (rhs << dimension)
        for k in range(dimension-1, -1, -1):
            if row >> k & 1:
                if k in pivots:
                    row ^= pivots[k]
                else:
                    pivots[k] = row
                    break
        else:
            if row >> dimension & 1:
                raise ValueError("inconsistent equations")
    if len(pivots) != dimension:
        raise ValueError("selected system is not unique")
    solution = 0
    for k in range(dimension):
        row = pivots[k]
        bit = ((row >> dimension) & 1) ^ ((row & solution).bit_count() & 1)
        solution |= bit << k
    return solution


def is_witness(rows, target, point):
    return ((target & point).bit_count() & 1) == 1 and all(
        not (point >> i & 1) or not ((row & point).bit_count() & 1)
        for i, row in enumerate(rows))


def extract_witness(rows, target, literals, weights, field):
    """Deterministic extraction from an already nonzero fingerprint value."""
    weights = [tuple(pair) for pair in weights]
    if not evaluate_literals(literals, weights, field):
        raise ValueError("nonzero fingerprint value required")
    selected, evaluations = [], 1
    for i in range(len(rows)):
        weights[i] = (1, 0)
        value = evaluate_literals(literals, weights, field)
        evaluations += 1
        if value:
            selected.append(0)
        else:
            weights[i] = (0, 1)
            value = evaluate_literals(literals, weights, field)
            evaluations += 1
            if not value:
                raise AssertionError("multilinear nonzero extraction invariant")
            selected.append(1)
    if value != 1:
        raise AssertionError("final binary coefficient must be one")
    z = binary_unique_solution([(literals[i][choice][0], 1 ^ literals[i][choice][1])
                                for i, choice in enumerate(selected)], len(rows)-1)
    _, point, columns = literal_system(rows, target)
    for j, column in enumerate(columns):
        if z >> j & 1:
            point ^= column
    if not is_witness(rows, target, point):
        raise AssertionError("original complementarity verification failed")
    return point, selected, evaluations


def solve(rows, target, trials=20, seed=None):
    """General randomized solver; default uses independent SystemRandom draws.

    Under uniform independent trials, a satisfiable instance is missed with
    probability at most (n/q)^trials <= 2^-trials. Seeded mode is for reproducible
    tests and makes no fixed-seed worst-case guarantee. A SAT answer is exact.
    """
    rows = tuple(rows)
    n = len(rows)
    if any(not 0 <= row < 1 << n for row in rows) or not 0 <= target < 1 << n:
        raise ValueError("invalid binary input")
    if target == 0:
        return {"status": "UNSAT", "certificate": "the target functional is zero"}
    if trials < 1:
        raise ValueError("at least one trial required")
    degree = max(1, (2*n-1).bit_length())
    field = BinaryField.create(degree)
    rng = SystemRandom() if seed is None else Random(seed)
    literals, _, _ = literal_system(rows, target)
    for attempt in range(1, trials+1):
        weights = [(rng.randrange(field.order), rng.randrange(field.order)) for _ in rows]
        if evaluate_literals(literals, weights, field):
            point, choices, evaluations = extract_witness(rows, target, literals, weights, field)
            return {"status": "SAT", "witness": point, "selected_literals": choices,
                    "trials_used": attempt, "field_order": field.order,
                    "extraction_evaluations": evaluations, "witness_checked": True}
    return {"status": "NOT_FOUND", "trials_used": trials, "field_order": field.order,
            "false_negative_bound_under_uniform_trials": f"({n}/{field.order})^{trials}",
            "randomness": "system_uniform" if seed is None else "seeded_verification",
            "is_deterministic_unsat_certificate": False}

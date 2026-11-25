"""Exact finite checks for Weighted_Determinant_Sums_20261125.md. General results rely on the written proof."""
from itertools import permutations, product
from math import factorial
import sympy as s


def parity(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))


P3 = list(permutations(range(3)))
EVEN = [p for p in P3 if parity(p) == 1]
ODD = [p for p in P3 if parity(p) == -1]


def coefficients(W):
    return [parity(p) * s.prod(W[i, p[i]] for i in range(3)) for p in EVEN + ODD]


def L(a):
    u1, u2, u3, v1, v2, v3 = a
    return s.Matrix([[u1, v1, 0], [0, u2, v2], [v3, 0, u3]])


W = s.Matrix(3, 3, s.symbols("w0:9"))
a = coefficients(W)
assert s.expand(s.prod(a[:3]) + s.prod(a[3:])) == 0
assert s.expand(L(a).det()) == 0
target = L([1]*6)
assert target.det() == 2
assert target.rank() == 3

embeddings = []
for i in range(6):
    ai = [0]*6
    ai[i] = 1
    embeddings.append(s.Matrix(9, 1, list(L(ai))))
embedding = s.Matrix.hstack(*embeddings)
assert embedding.T * embedding == s.eye(6)
gram = target * target.T / 6
assert gram.eigenvals() == {s.Rational(2, 3): 1, s.Rational(1, 6): 2}
moment = s.Rational(2, 3)**s.Rational(3, 2) + 2*s.Rational(1, 6)**s.Rational(3, 2)
assert s.simplify(moment**2) == s.Rational(25, 54)

# The complex-weight two-term identity, proving local rank exactly two.
omega = (-1 + s.sqrt(3)*s.I)/2
Womega = s.Matrix([[1, 1, 1], [1, omega**2, omega], [1, omega, omega**2]])
aomega = [s.simplify(v) for v in coefficients(Womega)]
aone = coefficients(s.ones(3))
assert all(s.simplify((aone[i]+2*aomega[i])/(omega-omega**2)-1) == 0 for i in range(6))
Ssimple = s.Matrix([[1, 1, 1], [1, -1, 1], [1, 1, -1]])
Emask = s.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
assert all(x-2*y == 1 for x, y in zip(coefficients(Ssimple), coefficients(Emask)))

# Check the block specialization against the full 6x6 Leibniz coefficient list.
W1 = s.Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 10]])
W2 = s.Matrix([[2, 3, 5], [7, 11, 13], [17, 19, 23]])
W6 = s.diag(W1, W2)
c1, c2 = coefficients(W1), coefficients(W2)
idx = {p: i for i, p in enumerate(EVEN+ODD)}
surviving = 0
for p in permutations(range(6)):
    coeff = parity(p) * s.prod(W6[i, p[i]] for i in range(6))
    preserves = all((i < 3) == (p[i] < 3) for i in range(6))
    if preserves:
        surviving += 1
        p1, p2 = tuple(p[:3]), tuple(j-3 for j in p[3:])
        assert coeff == c1[idx[p1]]*c2[idx[p2]]
    else:
        assert coeff == 0
assert surviving == 36
assert s.kronecker_product(target, target).rank() == 9
assert s.kronecker_product(L(c1), L(c2)).rank() == 4

# A counterexample to extending sign-support counting to arbitrary weights.
Wdom = s.ones(3) + 2*s.eye(3)
values = []
for signs in product((-1, 1), repeat=9):
    S = s.Matrix(3, 3, signs)
    values.append(abs(Wdom.multiply_elementwise(S).det()))
assert len(values) == 512 and min(values) == 16

# Joint-column-group map: exact checks for both remainders and for 20 n=6 blocks.
def check_joint_map(n):
    k, rem = divmod(n, 3)
    sizes = [3]*k + ([rem] if rem else [])
    starts = [sum(sizes[:i]) for i in range(len(sizes))]
    groups = {}
    for p in permutations(range(n)):
        key = tuple(tuple(sorted(p[start:start+size])) for start, size in zip(starts, sizes))
        groups.setdefault(key, []).append(p)
    N = factorial(n)//(6**k*factorial(rem))
    assert len(groups) == N
    assert all(len(group) == 6**k*factorial(rem) for group in groups.values())
    Wfull = s.Matrix(n, n, [s.prime(j+1) for j in range(n*n)])
    total_source_rank = 0
    total_target_rank = 0
    image_coordinates = set()
    for group_number, (key, perms) in enumerate(groups.items()):
        tau = tuple(col for cols in key for col in cols)
        eps = parity(tau)
        expected = s.Matrix([[eps]])
        for start, size, cols in zip(starts, sizes, key):
            sub = Wfull.extract(list(range(start, start+size)), list(cols))
            if size == 3:
                expected = s.kronecker_product(expected, L(coefficients(sub)))
            else:
                residual = [parity(q)*s.prod(sub[i, q[i]] for i in range(size))
                            for q in permutations(range(size))]
                expected = s.kronecker_product(expected, s.Matrix([residual]))
        actual = s.zeros(*expected.shape)
        targetblock = s.zeros(*expected.shape)
        for p in perms:
            basis = s.Matrix([[1]])
            for start, size, cols in zip(starts, sizes, key):
                local = tuple(cols.index(p[start+i]) for i in range(size))
                if size == 3:
                    v = [0]*6
                    v[idx[local]] = 1
                    basis = s.kronecker_product(basis, L(v))
                else:
                    choices = list(permutations(range(size)))
                    v = [0]*factorial(size)
                    v[choices.index(local)] = 1
                    basis = s.kronecker_product(basis, s.Matrix([v]))
            occupied = [(i, j) for i in range(basis.rows) for j in range(basis.cols)
                        if basis[i, j] != 0]
            assert len(occupied) == 1 and basis[occupied[0]] == 1
            coordinate = (group_number, *occupied[0])
            assert coordinate not in image_coordinates
            image_coordinates.add(coordinate)
            coefficient = parity(p)*s.prod(Wfull[i, p[i]] for i in range(n))
            actual += coefficient*basis
            targetblock += basis
        assert actual == expected
        rank_source = actual.rank()
        rank_target = targetblock.rank()
        assert rank_source <= 2**k
        assert rank_target == 3**k
        # All groups have the same normalized nonzero singular spectrum.
        eigenvalues = (targetblock*targetblock.T/(6**k*factorial(rem))).eigenvals()
        expected_spectrum = {}
        for labels in product((0, 1, 2), repeat=k):
            val = s.prod((s.Rational(2, 3), s.Rational(1, 6), s.Rational(1, 6))[j]
                         for j in labels)
            expected_spectrum[val] = expected_spectrum.get(val, 0)+1
        assert eigenvalues == expected_spectrum
        total_source_rank += rank_source
        total_target_rank += rank_target
    assert len(image_coordinates) == factorial(n)
    assert total_source_rank <= N*2**k
    assert total_target_rank == N*3**k
    return N, total_source_rank, total_target_rank

joint_results = [(n, *check_joint_map(n)) for n in (4, 5, 6)]

print("PASS: symbolic cubic identity and rank-2 local source bound")
print("PASS: Frobenius isometry and exact normalized spectrum")
print("PASS: Holder moment 25/54, hence robust base 27/25")
print("PASS: exact two-term complex-weight representation of per_3")
print("PASS: exact two-term {-1,0,1}-weight representation of per_3")
print("PASS: all 720 six-dimensional permutation coefficients under block restriction")
print("PASS: source rank 4 vs target rank 9 for two blocks")
print("PASS: 512 sign inputs all nonzero under diagonal-3 weights, min modulus 16")
for n, N, source_rank, target_rank in joint_results:
    print(f"PASS: n={n}, {N} column partitions, injective isometry on all {factorial(n)} coefficients,")
    print(f"      source/target joint ranks {source_rank}/{target_rank}, exact target spectrum")
for k in range(1, 5):
    print(f"retained normalized full-per squared norm, k={k}:", s.Rational(6**k, factorial(3*k)))

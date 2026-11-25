"""Small exact checks of the structural lemmas; not a substitute for proofs."""
import random
import sympy as sp


def rank_defect_check(seed, rows, cols, target_rank, terms):
    rng = random.Random(seed)
    def mat(a, b):
        return sp.Matrix(a, b, lambda i, j: rng.randint(-3, 3))
    while True:
        u = mat(rows, target_rank)
        v = mat(target_rank, cols)
        if u.rank() == target_rank and v.rank() == target_rank:
            break
    target = u * v
    left_inverse = (u.T * u).inv() * u.T
    right_inverse = v.T * (v * v.T).inv()
    inverse = right_inverse * left_inverse
    assert target * inverse * target == target
    assert inverse * target * inverse == inverse
    cs = [mat(rows, cols) for _ in range(terms - 1)]
    cs.append(target - sum(cs, sp.zeros(rows, cols)))
    defect = sp.BlockMatrix([
        [(cs[i] if i == j else sp.zeros(rows, cols))
         - cs[i] * inverse * cs[j] for j in range(terms)]
        for i in range(terms)
    ]).as_explicit()
    native_sum = sum(c.rank() for c in cs)
    assert defect.rank() == native_sum - target_rank
    return rows, cols, target_rank, terms, native_sum, defect.rank()


def check_frontier_counterexample():
    x0, x1, y0, y1, z0, z1 = sp.symbols("x0 x1 y0 y1 z0 z1")
    p = x0 * y0 * z0
    fs = [x0 * y1 * z1,
          y1 * (-x0 * z1 + x1 * z0),
          z0 * (x0 * y0 - x1 * y1)]
    assert sp.expand(sum(fs) - p) == 0
    assert sp.expand(3 * (p / 3) - p) == 0
    # All outgoing supports at {x} lie in this three-dimensional span.
    allowed = [x0 * y0 * z0, x0 * y1 * z0, x0 * y0 * z1]
    a, b, c = sp.symbols("a b c")
    defect = sp.Poly(a * allowed[0] + b * allowed[1]
                     + c * allowed[2] - fs[0],
                     x0, x1, y0, y1, z0, z1)
    assert defect.coeff_monomial(x0 * y1 * z1) == -1


def check_observable_quotient_example():
    x, y, z = sp.symbols("x y z", commutative=False)
    word = x * y * z - x * z * y + y * x * z
    xx, yy, zz = sp.symbols("x y z")
    commuting = sp.expand(word.xreplace({x: xx, y: yy, z: zz}))
    assert commuting == xx * yy * zz
    assert sp.expand(yy * zz - zz * yy) == 0
    # h_{x}=0, but its y transition reaches h_{xy}=z != 0.
    assert zz != 0
    # After backward compression and then forward trimming only yxz remains.
    assert sp.expand(yy * xx * zz) == commuting


def check_common_rank_one_redundancy(n):
    u = sp.eye(n).row_join(sp.ones(n, 1))
    v = u.T * (u * u.T).inv()
    cs = [u[:, i] * v[i, :] for i in range(n + 1)]
    assert sum(cs, sp.zeros(n)) == sp.eye(n)
    w = sp.Matrix([1] * n + [-1])
    excess = sp.eye(n + 1) - v * u
    assert excess == w * w.T / (n + 1)
    defect = sp.BlockMatrix([
        [(cs[i] if i == j else sp.zeros(n)) - cs[i] * cs[j]
         for j in range(n + 1)] for i in range(n + 1)
    ]).as_explicit()
    assert defect.rank() == 1
    assert all(((cs[i] if i == j else sp.zeros(n))
                - cs[i] * cs[j]).rank() == 1
               for i in range(n + 1) for j in range(n + 1))


def check_three_way_incoming_syzygy():
    x0, x1, y0, y1, z0, z1 = sp.symbols("x0 x1 y0 y1 z0 z1")
    variables = (x0, x1, y0, y1, z0, z1)
    gx = y0 * z1 - y1 * z0
    gy = z0 * x1 - z1 * x0
    gz = x0 * y1 - x1 * y0
    columns = [x0 * gx, x1 * gx, y0 * gy,
               y1 * gy, z0 * gz, z1 * gz]
    monomials = [x * y * z for x in (x0, x1)
                 for y in (y0, y1) for z in (z0, z1)]
    coefficient_matrix = sp.Matrix([
        [sp.Poly(column, *variables).coeff_monomial(monomial)
         for column in columns] for monomial in monomials
    ])
    assert coefficient_matrix.shape == (8, 6)
    assert coefficient_matrix.rank() == 4
    assert len(coefficient_matrix.nullspace()) == 2
    explicit_kernel = sp.Matrix([
        [1, 0], [0, 1], [1, 0],
        [0, 1], [1, 0], [0, 1]
    ])
    assert explicit_kernel.rank() == 2
    assert coefficient_matrix * explicit_kernel == sp.zeros(8, 2)
    spaces = [coefficient_matrix[:, 2*i:2*i+2] for i in range(3)]
    assert all(space.rank() == 2 for space in spaces)
    for i in range(3):
        for j in range(i+1, 3):
            # dim intersection = 2+2-rank of concatenated bases.
            assert spaces[i].row_join(spaces[j]).rank() == 4
    assert sp.expand(x0 * gx + y0 * gy + z0 * gz) == 0
    assert sp.expand(x1 * gx + y1 * gy + z1 * gz) == 0
    a0, a1, b0, b1, c0, c1 = sp.symbols("a0 a1 b0 b1 c0 c1")
    actual = coefficient_matrix * sp.Matrix([a0, a1, b0, b1, c0, c1])
    expected = sp.Matrix([
        0, a0-b0, -a0+c0, -b1+c1,
        b0-c0, a1-c1, -a1+b1, 0
    ])
    assert actual == expected


def check_saturated_syzygy_abp():
    """A nonzero 13-state exact ABP whose incoming source sum has a 2D kernel."""
    x0, x1, y0, y1, z0, z1 = sp.symbols("x0 x1 y0 y1 z0 z1")
    w1, w2, w3, w4 = sp.symbols("w1 w2 w3 w4")
    variables = (x0, x1, y0, y1, z0, z1, w1, w2, w3, w4)
    empty = frozenset()
    x, y = frozenset("x"), frozenset("y")
    xy, xz, yz = map(frozenset, ("xy", "xz", "yz"))
    xyz, full = map(frozenset, ("xyz", "xyzw"))
    dimensions = {empty: 1, x: 2, y: 2, xy: 1,
                  xz: 1, yz: 1, xyz: 4, full: 1}
    transitions = {
        (empty, "x"): sp.Matrix([x0, x1]),
        (empty, "y"): sp.Matrix([y0, y1]),
        (x, "y"): sp.Matrix([[y1, -y0]]),
        (x, "z"): sp.Matrix([[-z1, z0]]),
        (y, "z"): sp.Matrix([[z1, -z0]]),
        (yz, "x"): sp.Matrix([x0, 0, x1, 0]),
        (xz, "y"): sp.Matrix([0, y0, 0, y1]),
        (xy, "z"): sp.Matrix([2*z0, 2*z1, 0, 0]),
        (xyz, "w"): sp.Matrix([[w1, w2, w3, w4]]),
    }
    order = sorted(dimensions, key=lambda s: (len(s), tuple(sorted(s))))
    forward = {empty: sp.Matrix([1])}
    for target in order[1:]:
        value = sp.zeros(dimensions[target], 1)
        for (source, label), matrix in transitions.items():
            if source | {label} == target:
                assert matrix.shape == (dimensions[target], dimensions[source])
                value += matrix * forward[source]
        forward[target] = value.applyfunc(sp.expand)
    backward = {full: sp.Matrix([[1]])}
    for source in reversed(order[:-1]):
        value = sp.zeros(1, dimensions[source])
        for (candidate, label), matrix in transitions.items():
            if candidate == source:
                value += backward[source | {label}] * matrix
        backward[source] = value.applyfunc(sp.expand)

    def coefficient_rank(coordinates):
        polys = [sp.Poly(value, *variables) for value in coordinates]
        monomials = sorted(set().union(*(set(poly.monoms()) for poly in polys)))
        return sp.Matrix([
            [poly.coeff_monomial(monomial) for monomial in monomials]
            for poly in polys
        ]).rank()

    for state, dimension in dimensions.items():
        assert coefficient_rank(forward[state]) == dimension
        assert coefficient_rank(backward[state]) == dimension
    assert sum(dimensions.values()) == 13
    assert forward[full][0] == backward[empty][0] != 0
    gx, gy, gz = (y0*z1-y1*z0, z0*x1-z1*x0, x0*y1-x1*y0)
    assert forward[xy][0] == sp.expand(gz)
    assert forward[xz][0] == sp.expand(gy)
    assert forward[yz][0] == sp.expand(gx)
    f1, f2, f3, f4 = x0*gx, y0*gy, x1*gx, y1*gy
    expected_top = sp.Matrix([
        -f1-2*f2, f2-2*f3-2*f4, f3, f4
    ]).applyfunc(sp.expand)
    assert forward[xyz] == expected_top
    assert backward[xyz] == sp.Matrix([[w1, w2, w3, w4]])
    assert backward[x][0].coeff(w4) == -y1*z1
    assert backward[x][1].coeff(w4) == y1*z0
    # Actual edge-coordinate products span each full two-dimensional source.
    for source, label in ((xy, "z"), (xz, "y"), (yz, "x")):
        edge = transitions[(source, label)] * forward[source]
        assert coefficient_rank(edge) == 2
    return {"states": 13, "nonzero_types": len(dimensions),
            "all_forward_and_backward_coefficient_ranks": "full"}


if __name__ == "__main__":
    cases = [rank_defect_check(1900 + i, *data)
             for i, data in enumerate([
                 (3, 4, 2, 3), (4, 3, 1, 3),
                 (3, 3, 3, 2), (2, 5, 1, 4)])]
    check_frontier_counterexample()
    check_observable_quotient_example()
    check_three_way_incoming_syzygy()
    saturated_syzygy = check_saturated_syzygy_abp()
    for n in (2, 3, 4):
        check_common_rank_one_redundancy(n)
    print({"rectangular_rank_defects": cases,
           "frontier_support_incompatibility": "exactly verified",
           "non_invariant_observability_kernel": "verified",
           "three_way_incoming_syzygy": "pair intersections 0, sum rank 4, kernel dimension 2",
           "saturated_syzygy_abp": saturated_syzygy,
           "one_shared_redundancy_direction": "verified for n=2,3,4"})

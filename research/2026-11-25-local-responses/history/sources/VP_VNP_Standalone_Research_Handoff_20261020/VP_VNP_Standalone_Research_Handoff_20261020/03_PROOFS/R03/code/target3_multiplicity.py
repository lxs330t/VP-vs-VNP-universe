"""Exact non-occurrence obstruction calibration for the quartic discriminant.

At coefficient degree 108 the GL4 type (108,108,108,108) has both a nonzero
small-circuit image and a nonzero annihilating multiplicity direction.
"""
from itertools import permutations, product
from math import factorial, prod
from pathlib import Path
import json
from target3_smooth_slice import permanent, derivatives, canonical_macaulay_det, PRIME

PS = list(permutations(range(4)))


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))


SIGNS = {p: sign(p) for p in PS}


def epsilon_invariant_4(p):
    """Contract four fourth-derivative tensors against four epsilon tensors.

    In formulas: sum_(sigma1..sigma4 in S4) prod_b sgn(sigma_b)
    prod_a T_(sigma1(a),...,sigma4(a)), where T=partial^4 p(0).
    Its GL4 character is det^4; its coefficient degree is four.
    """
    T = {}
    for inds in product(range(4), repeat=4):
        alpha = tuple(inds.count(i) for i in range(4))
        T[inds] = p.get(alpha, 0) * prod(factorial(a) for a in alpha)
    out = 0
    nonzero = 0
    signed_terms = {}
    for cols in product(PS, repeat=4):
        a = prod(SIGNS[col] for col in cols)
        for row in range(4):
            a *= T[tuple(col[row] for col in cols)]
            if not a:
                break
        if a:
            nonzero += 1
            signed_terms[a] = signed_terms.get(a, 0) + 1
            out += a
    return out, nonzero, signed_terms


def main():
    easy = {(1, 1, 1, 1): 1}
    fermat = {tuple(4 * int(i == j) for i in range(4)): 1 for j in range(4)}
    weights = [[1, 1, 1, 1], [2, 1, 2, -2], [1, 2, 2, -2], [1, 2, -2, -2]]
    target = permanent([[(i ^ j, weights[i][j]) for j in range(4)] for i in range(4)])
    result = {"degree4_invariant_character": "det^4",
              "degree108_invariant_character": "det^108",
              "degree108_GL4_partition": [108, 108, 108, 108],
              "degree108_invariant": "I4^27",
              "comparison_invariant": "quaternary quartic discriminant, degree108"}
    for name, p in [("xyzw_MC3", easy), ("Fermat4", fermat), ("per4_canonical_slice", target)]:
        value, terms, histogram = epsilon_invariant_4(p)
        result[name] = {"I4": value, "nonzero_tensor_terms": terms,
                        "term_histogram": histogram,
                        "canonical_macaulay_determinant_mod_prime": canonical_macaulay_det(derivatives(p))}
    assert result["xyzw_MC3"]["I4"] == 576
    assert result["xyzw_MC3"]["term_histogram"] == {1: 576}
    assert result["Fermat4"]["I4"] == 24 ** 5
    assert result["per4_canonical_slice"]["canonical_macaulay_determinant_mod_prime"] == 115117
    result["conclusion"] = (
        "Disc vanishes on projectedMC3 and is nonzero on the smooth actual per4 slice. "
        "I4^27 is nonzero on xyzw, an exactMC3 output. Thus the same det^108 "
        "isotypic block has a nonzero image and a nonzero annihilating multiplicity direction.")
    path = Path(__file__).resolve().parents[1] / "results/target3_multiplicity.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

"""Exact checks of the dense local change and its target certificate."""
from fractions import Fraction as F
from itertools import product
import json


def run(edges, n):
    vertices = sorted(set(v for edge in edges for v in edge))
    assert vertices == list(range(len(vertices)))
    assert n >= len(vertices)
    k = len(edges)
    N = n * n
    tau = F(1, 4 * k * N)
    eps = F(1, N * (4 * k - 1))
    assert eps / (1 + N * eps) == tau
    # Verify C applied to the covector e_b - tau*1 gives the one-hot vector.
    for b in range(N):
        z = [F(int(a == b)) - tau for a in range(N)]
        y = [z[a] + eps * sum(z) for a in range(N)]
        assert y == [F(int(a == b)) for a in range(N)]
    phi = tuple(vertices)
    edge_labels = tuple(phi[u] * n + phi[v] for u, v in edges)
    assert len(set(edge_labels)) == k
    direct = F(0)
    for psi in product(range(n), repeat=len(vertices)):
        term = F(1)
        for u, v in edges:
            term *= F(int((psi[u], psi[v]) == (phi[u], phi[v]))) - tau
        direct += term
    subset_expansion = F(0)
    for mask in range(1 << k):
        covered = {v for i, e in enumerate(edges) if mask >> i & 1 for v in e}
        j = k - mask.bit_count()
        assert len(vertices) - len(covered) <= 2 * j
        subset_expansion += (-tau) ** j * n ** (len(vertices) - len(covered))
    bound = (1 + tau * n * n) ** k - 1
    assert direct == subset_expansion
    assert abs(direct - 1) <= bound < F(1, 2)
    assert direct > F(1, 2)
    return {
        "edges": edges, "n": n, "k": k,
        "tau": str(tau), "epsilon": str(eps),
        "target_value": str(direct), "exact_error_bound": str(bound),
        "inverse_identity": True, "subset_formula_matches_direct_sum": True,
        "target_gap_greater_than_one_half": True,
    }


if __name__ == "__main__":
    print(json.dumps({
        "checks": [
            run([(0, 2), (0, 3), (1, 2), (1, 3)], 4),
            run([(0, 1), (0, 2), (0, 3)], 4),
        ],
        "scope": "Exact finite checks; the general proof is in Section 5."
    }, indent=2))

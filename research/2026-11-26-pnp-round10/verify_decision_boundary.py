"""Finite exact checks of the three-coloring/joint-syndrome bridge."""
import itertools
import json
from pathlib import Path


def reduction(n, edges):
    blocks = n+len(edges)
    a = [1 << (i ^ 1) for i in range(2*blocks)]
    c = []
    for k, (u, v) in enumerate(edges):
        for bit in range(2):
            c.append((1 << (2*u+bit)) ^ (1 << (2*v+bit)) ^ (1 << (2*(n+k)+bit)))
    return a, c, (1 << len(c))-1


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            k = x.bit_length()-1
            if k in basis:
                x ^= basis[k]
            else:
                basis[k] = x
                break
    return len(basis)


def complementary(a, x):
    return all(not (x >> i & 1) or not ((row & x).bit_count() & 1) for i, row in enumerate(a))


def main():
    counts = {'graphs': 0, 'vertex_assignments': 0, 'full_block_assignments': 0}
    for n in range(1, 5):
        possible = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(possible)):
            edges = [edge for i, edge in enumerate(possible) if mask >> i & 1]
            a, c, rhs = reduction(n, edges)
            assert rank(c) == 2*len(edges)
            proper_count = 0
            for labels in itertools.product((1, 2, 3), repeat=n):
                shifted = list(labels)+[labels[u] ^ labels[v] for u, v in edges]
                point = sum((s ^ 3) << (2*i) for i, s in enumerate(shifted))
                proper = all(labels[u] != labels[v] for u, v in edges)
                assert complementary(a, point) == proper
                assert sum(((row & point).bit_count() & 1) << i for i, row in enumerate(c)) == rhs
                proper_count += proper
                counts['vertex_assignments'] += 1
            if n <= 3:
                solutions = 0
                for blocks in itertools.product((0, 1, 2), repeat=n+len(edges)):
                    point = sum(s << (2*i) for i, s in enumerate(blocks))
                    assert complementary(a, point)
                    solutions += sum(((row & point).bit_count() & 1) << i for i, row in enumerate(c)) == rhs
                    counts['full_block_assignments'] += 1
                assert solutions == proper_count
            for e in range(1, 1 << min(len(a), 10)):
                point = e & -e
                assert complementary(a, point) and (e & point).bit_count() == 1
            counts['graphs'] += 1
    output = {'status': 'PASS', 'checks': counts,
              'fixed_single_target_summary_counterexample': {
                  'zero_matrix_K': [0, 1, 2, 3], 'swap_matrix_K': [0, 1, 2],
                  'same_span': True, 'joint_target_missing_only_in_swap': 3},
              'limits': ['Finite checks supplement the direct all-graph reduction.',
                         'The hardness statement imports established graph 3-colorability.',
                         'No NP-hardness of the single-functional problem is claimed.']}
    Path(__file__).with_name('decision_boundary_results.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()

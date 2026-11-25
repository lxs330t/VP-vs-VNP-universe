"""Exact coefficient checks for the two local GHZ/EPR maps at m=2.

Only integer sparse coefficients are used.  This verifies all output
coordinates, including zeros, and is a finite check rather than the proof.
"""

from collections import Counter
from itertools import product
import json


def push_forward(tensor, local_maps):
    out = Counter()
    for indices, coefficient in tensor.items():
        mapped = tuple(f(i) for f, i in zip(local_maps, indices))
        if any(i is None for i in mapped):
            continue
        out[mapped] += coefficient
    return Counter({key: value for key, value in out.items() if value})


def check_every_coordinate(actual, expected, local_alphabets):
    checked = 0
    for coordinate in product(*local_alphabets):
        assert actual[coordinate] == expected[coordinate], (
            coordinate, actual[coordinate], expected[coordinate]
        )
        checked += 1
    assert actual == expected
    return checked


def main():
    m = 2
    labels = tuple(range(m))
    pairs = tuple(product(labels, repeat=2))
    triples = tuple(product(labels, repeat=3))

    triangle = Counter(
        {((a, b), (b, c), (c, a)): 1 for a, b, c in triples}
    )
    ghz_m = Counter({(a, a, a): 1 for a in labels})

    def diagonal(pair):
        a, b = pair
        return a if a == b else None

    compressed = push_forward(triangle, (diagonal,) * 3)
    forward_coordinates = check_every_coordinate(
        compressed, ghz_m, (labels,) * 3
    )

    # A label of GHZ_{m^3,3} is represented explicitly by a triple.
    ghz_cube = Counter({(abc, abc, abc): 1 for abc in triples})
    expanded = push_forward(
        ghz_cube,
        (
            lambda abc: (abc[0], abc[1]),
            lambda abc: (abc[1], abc[2]),
            lambda abc: (abc[2], abc[0]),
        ),
    )
    reverse_coordinates = check_every_coordinate(
        expanded, triangle, (pairs,) * 3
    )

    print(json.dumps({
        "m": m,
        "status": "passed",
        "EPR_triangle_to_GHZ": {
            "source_nonzero_coefficients": len(triangle),
            "target_nonzero_coefficients": len(ghz_m),
            "all_output_coordinates_checked": forward_coordinates,
        },
        "GHZ_cube_to_EPR_triangle": {
            "source_nonzero_coefficients": len(ghz_cube),
            "target_nonzero_coefficients": len(triangle),
            "all_output_coordinates_checked": reverse_coordinates,
        },
    }, indent=2))


if __name__ == "__main__":
    main()

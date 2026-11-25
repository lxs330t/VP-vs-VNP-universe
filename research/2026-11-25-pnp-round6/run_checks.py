"""Run the packaged Round 6 finite exact checks using only the standard library.

These tests are implementation checks and finite controls; they are not proofs
of the general theorems or of any complexity-class separation.
"""

import json
from pathlib import Path
import platform
import subprocess
import sys


CHECKS = (
    "verify_semantic_elimination.py",
    "affine_symmetry.py",
    "audit_round6.py",
    "verify_quadratic_fourier.py",
    "test_quadratic_fourier_solver.py",
    "test_quadratic_radical_solver.py",
    "test_orbit_quotient.py",
)


def main():
    root = Path(__file__).resolve().parent
    outcomes = {}
    for filename in CHECKS:
        result = subprocess.run(
            [sys.executable, str(root / filename)],
            cwd=root, text=True, capture_output=True, check=True,
        )
        outcomes[filename] = json.loads(result.stdout)
        print(f"PASS {filename}", flush=True)
    report = {
        "round": 6,
        "date": "2026-11-25",
        "python_version": platform.python_version(),
        "dependencies": "Python standard library only",
        "status": "PASS",
        "scope": "Seeded finite exact checks; general results rely on analytic proofs.",
        "checks": outcomes,
    }
    (root / "VERIFICATION.json").write_text(json.dumps(report, indent=2) + "\n")
    print("All seven packaged check programs passed.")


if __name__ == "__main__":
    main()

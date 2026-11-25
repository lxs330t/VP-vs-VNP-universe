"""Run the four exact Round 7 verification programs and save their output.

Run from any directory. Requires the adjacent programs and the sibling Round 6
quadratic backend, all of which use only Python's standard library.
"""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys


def main() -> None:
    here = Path(__file__).resolve().parent
    programs = [
        'test_actual_gram_solver.py',
        'test_moment_energy_solver.py',
        'verify_operator_rounding.py',
        'audit_correlation_algebra.py',
    ]
    records = []
    for program in programs:
        completed = subprocess.run(
            [sys.executable, str(here / program)],
            cwd=here, text=True, capture_output=True, check=True,
        )
        result = json.loads(completed.stdout)
        if result.get('status') != 'PASS':
            raise RuntimeError(f'{program} did not report PASS')
        records.append({'program': program, 'result': result})
        print(f'{program}: PASS', flush=True)
    report = {
        'date': '2026-11-25',
        'round': 7,
        'status': 'PASS',
        'programs_executed': len(records),
        'arithmetic': 'Exact integers and fractions; Python standard library only.',
        'scope': (
            'Finite implementation checks and structural examples. General claims '
            'rest on the supplied proofs and independent analytic audits. No '
            'complexity-class separation or proof-assistant verification is claimed.'
        ),
        'suites': records,
    }
    (here / 'VERIFICATION.json').write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()

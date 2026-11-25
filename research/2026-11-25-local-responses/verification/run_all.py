"""Run the selected exact checks; do not interpret them as proofs of external theorems."""
from pathlib import Path
import json
import platform
import subprocess
import sys
import time
import sympy

ROOT = Path(__file__).resolve().parent
TESTS = [
    'verify_original_jets.py',
    'verify_clone_reduction.py',
    'verify_additions.py',
    'verify_rank_space.py',
    'verify_r08_root_extraction.py',
    'verify_singular_center.py',
    'verify_weft_membership.py',
]

def main():
    if not __debug__:
        raise RuntimeError('Run without -O or -OO; checks use assert.')
    results = []
    logs = []
    for name in TESTS:
        start = time.monotonic()
        proc = subprocess.run([sys.executable, str(ROOT/name)], cwd=ROOT,
                              capture_output=True, text=True, timeout=180)
        row = {'script': name, 'exit_code': proc.returncode,
               'seconds': round(time.monotonic()-start,3),
               'passed': proc.returncode == 0}
        results.append(row)
        logs.append('### ' + name + '\n' + proc.stdout + proc.stderr)
        print(('PASS' if row['passed'] else 'FAIL'), name, flush=True)
    report = {'python': platform.python_version(), 'sympy': sympy.__version__,
              'all_passed': all(x['passed'] for x in results), 'results':results,
              'scope':'Finite exact identities only; no Lean build or external theorem certification.'}
    (ROOT/'RESULTS.json').write_text(json.dumps(report,indent=2)+'\n')
    (ROOT/'RESULTS.txt').write_text('\n\n'.join(logs))
    return 0 if report['all_passed'] else 1

if __name__ == '__main__':
    raise SystemExit(main())


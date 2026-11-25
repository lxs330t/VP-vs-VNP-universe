"""Run Round 8 exact verification programs from their packaged location."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent
    checks = (
        ('punctured_support', 'verify_punctured_support.py', 'punctured_support_results.json'),
        ('affine_dichotomy', 'verify_affine_dichotomy.py', 'affine_dichotomy_results.json'),
        ('boundary', 'boundary_verify.py', 'boundary_results.json'),
        ('certificate', 'certificate_verify.py', 'certificate_results.json'),
        ('sfo_subdivision_bridge', 'verify_sfo_subdivision.py', 'sfo_subdivision_results.json'),
    )
    records = {}
    for name, script, output in checks:
        completed = subprocess.run([sys.executable, str(root / script)], cwd=root,
                                   capture_output=True, text=True)
        if completed.returncode:
            sys.stdout.write(completed.stdout)
            sys.stderr.write(completed.stderr)
            raise SystemExit(completed.returncode)
        result = json.loads((root / output).read_text())
        if result.get('status') != 'PASS':
            raise RuntimeError(f'{script} did not report PASS')
        records[name] = {'program': script, 'record': output, 'result': result}
        print(f'{name}: PASS', flush=True)
    sources = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
               for p in sorted(root.glob('*.py'))}
    report = {
        'round': 8,
        'date': '2026-11-25',
        'status': 'PASS',
        'python_version': sys.version.split()[0],
        'arithmetic': 'Exact integers, binary linear algebra and rational fractions',
        'checks': records,
        'packaged_python_sha256': sources,
        'scope': [
            'Finite checks validate formulas and implementations; general theorems rely on the written proofs.',
            'Independent mathematical/code audits are recorded separately.',
            'The external FPT layout algorithm and SFO hardness/approximation proofs are not implemented.',
            'No unrestricted P versus NP result or proof-assistant verification is claimed.'
        ]
    }
    (root / 'VERIFICATION.json').write_text(json.dumps(report, indent=2) + '\n')
    print('Round 8 packaged verification: PASS', flush=True)


if __name__ == '__main__':
    main()

"""Run the finite exact consistency checks shipped with the report."""
import ast
import json
from pathlib import Path
import subprocess
import sys


def main():
    folder = Path(__file__).resolve().parent
    scripts = [
        ('support_flows', 'verify_flows.py', json.loads),
        ('rank_defects_and_syzygies', 'verify_dynamics_quotient.py', ast.literal_eval),
        ('partial_projection', 'verify_symmetry.py', json.loads),
        ('local_tensor_maps', 'verify_local_tensor_maps.py', json.loads),
    ]
    results = {}
    for name, script, parse in scripts:
        completed = subprocess.run(
            [sys.executable, str(folder / script)],
            check=True, capture_output=True, text=True,
        )
        results[name] = parse(completed.stdout)
    report = {
        'status': 'all finite exact checks passed',
        'scope': 'Index and formula checks only; no asymptotic lower bound is inferred.',
        'results': results,
    }
    path = folder / 'results.json'
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'status': report['status'], 'result_file': str(path)}, ensure_ascii=False))


if __name__ == '__main__':
    main()

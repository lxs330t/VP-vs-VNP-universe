"""Run every Round 2 exact check and retain complete subprocess logs.

Usage from any directory: python3 /path/to/package/code/run_all.py
Requires Python 3.10+ and NumPy. No network access is needed.
"""
from pathlib import Path
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
CHECKS = [
    "centered_checks.py", "constraint_locality.py",
    "operator_locality_quartic.py", "operator_chow_foulkes.py",
    "operator_chow_hessian.py", "target_slice_hahn.py",
    "target_prefix_ceiling.py", "audit_exact_checks.py",
]


def main():
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    entries = []
    for name in CHECKS:
        start = time.monotonic()
        proc = subprocess.run([sys.executable, str(ROOT / "code" / name)],
                              cwd=ROOT, capture_output=True, text=True)
        (out / (name[:-3] + ".log")).write_text(proc.stdout + proc.stderr)
        if name == "audit_exact_checks.py" and proc.returncode == 0:
            json.loads(proc.stdout)
            (out / "audit_exact_checks.json").write_text(proc.stdout)
        entry = {"script": name, "exit_code": proc.returncode,
                 "seconds": round(time.monotonic()-start, 3)}
        entries.append(entry)
        print(json.dumps(entry), flush=True)
    result = {"all_passed": all(e["exit_code"] == 0 for e in entries),
              "checks": entries, "python": sys.version,
              "meaning": "Exact finite regression checks; general proofs are in the report. No VP/VNP separation asserted."}
    (out / "all_checks_summary.json").write_text(json.dumps(result, indent=2)+"\n")
    if not result["all_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

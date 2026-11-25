#!/usr/bin/env python3
"""Run the exact standard-library checks and preserve an ordered audit record."""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SCRIPTS = [
    "tests/model_checks.py",
    "tests/r6_exact.py",
    "tests/saturation_exact.py",
    "tests/test_toric.py",
    "tests/audit_exact.py",
]

def main():
    logs = ROOT / "verification"
    logs.mkdir(exist_ok=True)
    results = []
    for rel in SCRIPTS:
        completed = subprocess.run(
            [sys.executable, str(ROOT / rel)], cwd=ROOT,
            capture_output=True, text=True, check=False,
        )
        logname = Path(rel).stem + ".txt"
        (logs / logname).write_text(
            completed.stdout + ("\nSTDERR:\n" + completed.stderr if completed.stderr else ""),
            encoding="utf-8",
        )
        result = {"script": rel, "returncode": completed.returncode,
                  "passed": completed.returncode == 0, "log": "verification/" + logname}
        results.append(result)
        print(f"{rel}: {'PASS' if result['passed'] else 'FAIL'}")
    record = {"arithmetic": "Python integer/Fraction; no floating-point rank tests",
              "all_passed": all(r["passed"] for r in results), "results": results}
    (logs / "summary.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return 0 if record["all_passed"] else 1

if __name__ == "__main__":
    raise SystemExit(main())

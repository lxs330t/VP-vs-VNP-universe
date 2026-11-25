#!/usr/bin/env python3
"""Reproduce Round 3 exact certificates. Python standard library only.

The universal mathematical proofs are in the reports; finite checks validate
the displayed symbolic identities, integer Jacobians and modular witnesses.
Run from any working directory. Individual scripts write their own result JSON.
"""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    ("local_elimination3_certificates.py", []),
    ("local_elimination3_cubic_gap.py", []),
    ("local_elimination3_aronhold.py", []),
    ("shared_gluing3_mixed_prefix.py", []),
    ("shared_gluing3_homogeneous_quartics.py", []),
    ("representation3_jacobian.py", ["3"]),
    ("representation3_jacobian.py", ["4"]),
    ("representation3_smooth_projected_witness.py", []),
    ("representation3_permanent_slice.py", []),
    ("target3_smooth_slice.py", []),
    ("target3_multiplicity.py", []),
    ("audit3_exact_checks.py", []),
    ("target3_mc5_high_identities.py", []),
    ("audit3_aronhold_metric.py", []),
]

def main():
    logs = ROOT / "results" / "verification_logs"
    logs.mkdir(parents=True, exist_ok=True)
    records = []
    for filename, arguments in CASES:
        source = ROOT / "code" / filename
        label = source.stem + ("_" + "_".join(arguments) if arguments else "")
        start = time.monotonic()
        completed = subprocess.run(
            [sys.executable, str(source), *arguments],
            cwd=ROOT.parent, capture_output=True, text=True, timeout=600,
        )
        (logs / (label + ".log")).write_text(
            completed.stdout + completed.stderr, encoding="utf-8"
        )
        record = {
            "script": filename, "arguments": arguments,
            "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "exit_code": completed.returncode,
            "seconds": round(time.monotonic() - start, 3),
            "passed": completed.returncode == 0,
            "log": str((logs / (label + ".log")).relative_to(ROOT)),
        }
        records.append(record)
        print(json.dumps(record), flush=True)
    report = {
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "python": sys.version,
        "all_passed": all(item["passed"] for item in records),
        "runs": records,
        "scope": "Exact finite and symbolic verification; not a formal verification of all universal proofs.",
    }
    (ROOT / "results" / "verification_summary.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    raise SystemExit(0 if report["all_passed"] else 1)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Reproduce Round 4 regressions; no third-party Python dependencies."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    "model4_profile.py",
    "model4_state_architecture.py",
    "shared4_interfaces.py",
    "target4_exact_checks.py",
    "target4_state_rank.py",
    "representation4_shared_powers.py",
    "audit4_rank_counterexamples.py",
    "audit4_tree_hankel.py",
    "root_wick_bridge.py",
]


def main():
    records = []
    logs = ROOT / "results" / "verification_logs"
    logs.mkdir(parents=True, exist_ok=True)
    for name in SCRIPTS:
        path = ROOT / "code" / name
        if not path.is_file():
            raise FileNotFoundError(path)
        started = time.monotonic()
        proc = subprocess.run([sys.executable, str(path)], cwd=ROOT.parent,
                              text=True, capture_output=True, timeout=600)
        log_path = logs / (path.stem + ".log")
        log_path.write_text(proc.stdout + proc.stderr)
        record = {"script": name, "exit_code": proc.returncode,
                  "seconds": round(time.monotonic() - started, 4),
                  "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                  "log": str(log_path.relative_to(ROOT))}
        records.append(record)
        print(json.dumps(record), flush=True)
        if proc.returncode:
            break
    passed = len(records) == len(SCRIPTS) and all(r["exit_code"] == 0 for r in records)
    summary = {"round": 4, "date": "2026-10-17", "passed": passed,
               "completed_scripts": len(records), "expected_scripts": len(SCRIPTS),
               "scope": "Exact regressions support proofs; finite-field ranks are labelled in each result.",
               "runs": records}
    (ROOT / "results" / "verification_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

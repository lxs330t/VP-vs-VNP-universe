#!/usr/bin/env python3
"""Run independent exact checks and preserve their JSON output."""
from pathlib import Path
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
CHECKS = [
    ("check_forward_completion.py", "check_forward_completion_result.json"),
    ("check_functor.py", "check_functor_result.json"),
    ("verify_graph_high_order.py", "graph_high_order_result.json"),
    ("literature_check.py", "literature_check_result.json"),
]

def main():
    result_dir = ROOT / "results"
    result_dir.mkdir(exist_ok=True)
    summary = []
    for script, output in CHECKS:
        start = time.monotonic()
        proc = subprocess.run(
            [sys.executable, str(ROOT / "checks" / script)],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        result = json.loads(proc.stdout)
        (result_dir / output).write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        elapsed = round(time.monotonic() - start, 3)
        summary.append({"check": script, "passed": True, "seconds": elapsed})
        print(f"PASS {script} ({elapsed}s)", flush=True)
        if proc.stderr:
            print(proc.stderr, file=sys.stderr)
    (result_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("All exact checks passed. These checks do not prove a general lower bound.")

if __name__ == "__main__":
    main()

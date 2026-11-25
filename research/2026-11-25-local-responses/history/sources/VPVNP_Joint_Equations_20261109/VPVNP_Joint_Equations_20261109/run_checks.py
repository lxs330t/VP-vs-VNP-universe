"""Run the four exact symbolic checks and preserve their JSON results.

Requires Python 3.10+ and SymPy. All checks use exact arithmetic.
"""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TASKS = [
    ("verify_layer_dual.py", "layer_dual_results.json"),
    ("verify_graph_label_obstruction.py", "graph_label_obstruction_results.json"),
    ("verify_cubic_lifts.py", "cubic_lifts_results.json"),
    ("phase_blind_check.py", "phase_blind_check.json"),
]

def main():
    (ROOT / "results").mkdir(exist_ok=True)
    for source, result_name in TASKS:
        completed = subprocess.run(
            [sys.executable, str(ROOT / "checks" / source)],
            check=True, capture_output=True, text=True,
        )
        result = json.loads(completed.stdout)
        (ROOT / "results" / result_name).write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"PASS {source}", flush=True)
    print("All exact checks passed. They verify finite examples, not the universal lower bound.")

if __name__ == "__main__":
    main()

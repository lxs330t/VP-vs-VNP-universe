"""Run all exact checks and write their JSON records to results/."""
import json
from pathlib import Path
import subprocess
import sys
import time

root = Path(__file__).resolve().parent
outdir = root / "results"
outdir.mkdir(exist_ok=True)
checks = [
    ("check_source_quiver.py", "source_quiver_checks.json"),
    ("check_source_graph.py", "source_graph_result.json"),
    ("check_wick_sources.py", "wick_sources_result.json"),
    ("check_balanced_chains.py", "balanced_chains_result.json"),
    ("check_dense_certificate.py", "dense_certificate_result.json"),
]
summary = []
for name, result_name in checks:
    started = time.monotonic()
    result = subprocess.run(
        [sys.executable, str(root / "checks" / name)],
        check=True, capture_output=True, text=True, cwd=root,
    )
    data = json.loads(result.stdout)
    (outdir / result_name).write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    summary.append({"check": name, "passed": True,
                    "seconds": round(time.monotonic() - started, 3)})
(outdir / "run_summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(summary, ensure_ascii=False, indent=2))

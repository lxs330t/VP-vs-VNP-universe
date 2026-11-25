#!/usr/bin/env python3
"""Run all four exact instance checks from any working directory.

The report's general proofs are in report/VP_VNP_R08.pdf. This runner only
reproduces the finite checks described in Section 9. All output paths are
resolved relative to this file, never relative to the caller's directory.
"""

import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone


GROUPS = (
    ("linear_sector_verify.py", "linear_sector_verification.json"),
    ("response_laws_exact.py", "response_laws_verification.json"),
    ("target_audit_checks.py", "target_audit_verification.json"),
    ("root_extraction_verify.py", "root_extraction_verification.json"),
)
SUCCESS_STATUSES = {"pass", "passed", "all exact checks passed"}


def utc_now():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def write_json(path, payload):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary.replace(path)


def main():
    if not __debug__ or sys.flags.optimize:
        print(
            "ERROR: assertions must remain enabled. Run without -O/-OO and "
            "without PYTHONOPTIMIZE.",
            file=sys.stderr,
        )
        return 2

    package_root = Path(__file__).resolve().parents[1]
    code_dir = package_root / "code"
    validation_dir = package_root / "validation"
    validation_dir.mkdir(parents=True, exist_ok=True)
    summary_path = validation_dir / "reproduction_summary.json"
    summary = {
        "status": "running",
        "started_at_utc": utc_now(),
        "scope": (
            "Four groups of exact finite-instance checks; passing these checks "
            "does not establish the report's general proofs or VP/VNP separation."
        ),
        "environment": {
            "python": sys.version,
            "python_version": platform.python_version(),
            "python_implementation": platform.python_implementation(),
            "platform": platform.platform(),
            "assertions_enabled": True,
        },
        "runner_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "groups": [],
    }
    try:
        import sympy
        import mpmath
    except ImportError as error:
        summary.update(
            status="failed",
            dependency_error=str(error),
            finished_at_utc=utc_now(),
        )
        write_json(summary_path, summary)
        print(
            "ERROR: a required package is missing. Install the release's "
            f"requirements.txt with this Python interpreter.\n{error}",
            file=sys.stderr,
        )
        return 2

    summary["environment"].update(
        sympy=sympy.__version__,
        mpmath=mpmath.__version__,
    )
    child_environment = os.environ.copy()
    child_environment["PYTHONIOENCODING"] = "utf-8"
    child_environment["PYTHONDONTWRITEBYTECODE"] = "1"
    # The guard above rejects optimized parent runs. This also makes the
    # assertion requirement explicit for every child interpreter.
    child_environment.pop("PYTHONOPTIMIZE", None)
    started = time.perf_counter()

    for filename, report_name in GROUPS:
        script = code_dir / filename
        report_path = validation_dir / report_name
        stdout_log = validation_dir / (script.stem + ".stdout.txt")
        stderr_log = validation_dir / (script.stem + ".stderr.txt")
        # Do not leave an earlier successful result for a newly failed group.
        for previous in (report_path, stdout_log, stderr_log):
            if previous.exists():
                previous.unlink()
        row = {
            "script": "code/" + filename,
            "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
            "status": "running",
        }
        group_start = time.perf_counter()
        print(f"RUN  {filename}", flush=True)
        process = subprocess.run(
            [sys.executable, str(script)],
            env=child_environment,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        row["return_code"] = process.returncode
        row["elapsed_seconds"] = round(time.perf_counter() - group_start, 6)
        if process.stderr:
            stderr_log.write_text(process.stderr, encoding="utf-8")
            row["stderr_log"] = "validation/" + stderr_log.name
            # In particular, preserve and display assertion tracebacks.
            print(process.stderr, file=sys.stderr, end="")

        error = None
        payload = None
        if process.returncode != 0:
            error = f"Child process exited with status {process.returncode}."
        else:
            try:
                payload = json.loads(process.stdout)
                if not isinstance(payload, dict):
                    raise ValueError("The script did not return a JSON object.")
                if payload.get("status") not in SUCCESS_STATUSES:
                    raise ValueError("The JSON result did not report success.")
                if not isinstance(payload.get("checks"), list) or not payload["checks"]:
                    raise ValueError("The JSON result has no nonempty checks list.")
            except (ValueError, TypeError) as exception:
                error = f"Invalid verification result: {exception}"

        if error is not None:
            row.update(status="failed", error=error)
            if process.stdout:
                stdout_log.write_text(process.stdout, encoding="utf-8")
                row["stdout_log"] = "validation/" + stdout_log.name
                print(process.stdout, end="")
            print(f"FAIL {filename}: {error}", file=sys.stderr, flush=True)
        else:
            write_json(report_path, payload)
            row.update(
                status="passed",
                check_entries=len(payload["checks"]),
                result="validation/" + report_name,
            )
            print(
                f"PASS {filename}: {len(payload['checks'])} recorded check entries",
                flush=True,
            )
        summary["groups"].append(row)
        # A partial summary remains inspectable if a later group is interrupted.
        write_json(summary_path, summary)

    failed = [row for row in summary["groups"] if row["status"] != "passed"]
    summary.update(
        status="failed" if failed else "passed",
        finished_at_utc=utc_now(),
        elapsed_seconds=round(time.perf_counter() - started, 6),
        groups_passed=len(GROUPS) - len(failed),
        groups_total=len(GROUPS),
        check_entries_total=sum(row.get("check_entries", 0) for row in summary["groups"]),
    )
    write_json(summary_path, summary)
    print(f"Summary: {summary_path}", flush=True)
    print(
        f"{summary['groups_passed']}/{summary['groups_total']} groups passed; "
        f"Python {platform.python_version()}, SymPy {sympy.__version__}, "
        f"mpmath {mpmath.__version__}.",
        flush=True,
    )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

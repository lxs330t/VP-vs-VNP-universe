#!/usr/bin/env python3
"""Build the research handoff archive after proofs and verification are frozen."""
from pathlib import Path
import hashlib
import json
import shutil
import zipfile

ROOT = Path(__file__).resolve().parent
WORK = ROOT.parent
OUTPUT = WORK / "output"
STEM = "VP_VNP_FRO_Round3_20261016"

def main():
    summary = json.loads((ROOT / "results/verification_summary.json").read_text())
    assert summary["all_passed"]
    for item in summary["runs"]:
        source = ROOT / "code" / item["script"]
        assert hashlib.sha256(source.read_bytes()).hexdigest() == item["sha256"], source
    OUTPUT.mkdir(exist_ok=True)
    package = OUTPUT / STEM
    package.mkdir(exist_ok=True)
    for name in ["README_CN.txt", "NEXT_ROUND_BRIEF.txt", "CLAIM_LEDGER.tsv", "SOURCES.txt", "SHARED_OBJECTS.txt", "main.tex", "build_package.py"]:
        shutil.copy2(ROOT / name, package / name)
    shutil.copy2(ROOT / "main.pdf", package / "main.pdf")
    for name in ["agents", "code", "results"]:
        dst = package / name
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(ROOT / name, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*_provisional.md"))
    previous = package / "prior_round2"
    previous.mkdir(exist_ok=True)
    shutil.copy2(OUTPUT / "VP_VNP_FRO_Round2_20261016.zip", previous)
    files = sorted(p for p in package.rglob("*") if p.is_file() and p.name != "MANIFEST_SHA256.json")
    manifest = [{"path": str(p.relative_to(package)), "bytes": p.stat().st_size,
                 "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in files]
    (package / "MANIFEST_SHA256.json").write_text(json.dumps(manifest, indent=2) + "\n")
    archive = OUTPUT / (STEM + ".zip")
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(package.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(OUTPUT))
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        count = len(z.namelist())
    pdfdir = OUTPUT / "pdf"
    pdfdir.mkdir(exist_ok=True)
    pdf = pdfdir / (STEM + ".pdf")
    shutil.copy2(ROOT / "main.pdf", pdf)
    print(json.dumps({"archive": str(archive), "archive_bytes": archive.stat().st_size,
                      "archive_files": count, "pdf": str(pdf), "pdf_bytes": pdf.stat().st_size,
                      "verification_runs": len(summary["runs"])}, indent=2))

if __name__ == "__main__":
    main()

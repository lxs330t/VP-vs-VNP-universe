#!/usr/bin/env python3
"""Build the explicit research archive; exclude transfer helpers and transient files."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
STEM = "VP_VNP_FRO_Round6_20261019"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", type=Path, default=ROOT.parent / "output" / "round6")
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    names = ["main.tex", "README_zh.txt", "NEXT_ROUND_CONTRACT.txt", "ROUND6_CONTRACT.md",
             "sources.csv", "proposition_ledger.json", "run_all_checks.py", "build_package.py",
             STEM + ".pdf"]
    for pattern in ["agents/*.md", "agents/*sources.json", "tests/*.py", "tests/*.json",
                    "verification/*.txt", "verification/*.json", "baseline/*.zip"]:
        names.extend(p.relative_to(ROOT).as_posix() for p in ROOT.glob(pattern))
    names = list(dict.fromkeys(names))
    entries = []
    for name in names:
        p = ROOT / name
        if not p.is_file():
            raise FileNotFoundError(p)
        raw = p.read_bytes()
        entries.append({"path": name, "size": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
    manifest = {"name": STEM, "date": "2026-10-19", "files": entries,
                "status": "No VP/VNP separation; no new asymptotic lower bound claimed",
                "historical_baseline": "Round-5 archive retained unchanged; not wholly revalidated"}
    out = args.out_dir / (STEM + ".zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for item in entries:
            archive.write(ROOT / item["path"], STEM + "/" + item["path"])
        archive.writestr(STEM + "/MANIFEST.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    with zipfile.ZipFile(out) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == len(entries) + 1
        for item in entries:
            raw = archive.read(STEM + "/" + item["path"])
            assert hashlib.sha256(raw).hexdigest() == item["sha256"]
    print(json.dumps({"archive": str(out.resolve()), "bytes": out.stat().st_size,
                      "members": len(entries) + 1, "all_hashes_verified": True}, indent=2))

if __name__ == "__main__":
    main()

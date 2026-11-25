#!/usr/bin/env python3
"""Verify source preservation, indexes, frozen sources and package SHA-256.

Run from any directory. --write-report writes a local JSON audit report.
No network access or third-party Python dependencies are required.
"""
from pathlib import Path
import argparse, csv, hashlib, io, json, re, sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / '08_PROVENANCE/PACKAGE_SHA256.json'
REPORT = ROOT / '08_PROVENANCE/INTEGRITY_RESULT.json'
errors = []
checks = {}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ensure(ok, message):
    if not ok:
        errors.append(message)


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-report', action='store_true')
    args = parser.parse_args()
    json_files = list(ROOT.rglob('*.json'))
    for p in json_files:
        try:
            read_json(p)
        except Exception as e:
            errors.append(f'JSON parse: {p.relative_to(ROOT)}: {e}')
    checks['json_files_parseable'] = len(json_files)

    archives = read_json(ROOT/'08_PROVENANCE/SOURCE_ARCHIVES.json')
    known_archive_hashes = {x['archive_sha256'] for x in archives}
    preserved = expanded = 0
    for ar in archives:
        for e in ar['entries']:
            if e['handling'] == 'preserved byte-for-byte':
                p = ROOT/e['path']
                ensure(p.is_file(), 'Missing preserved source: '+e['path'])
                if p.is_file():
                    ensure(digest(p) == e['sha256'], 'Changed source: '+e['path'])
                    ensure(p.stat().st_size == e['size'], 'Changed size: '+e['path'])
                preserved += 1
            else:
                p = ROOT/e['expanded_round']
                ensure(p.is_dir() and any(p.iterdir()), 'Missing expanded archive: '+str(p))
                ensure(e['sha256'] in known_archive_hashes, 'Expanded archive hash not in source set')
                expanded += 1
    checks.update(source_archives=len(archives), source_entries=preserved+expanded,
                  byte_preserved_entries=preserved, expanded_nested_archives=expanded)

    claims = read_json(ROOT/'01_MASTER/UNIFIED_CLAIMS.json')
    ensure(len(claims) == 151, 'Historical claim count differs from 151')
    ensure(len({x['id'] for x in claims}) == len(claims), 'Duplicate unified claim ID')
    for path in sorted({x['source_ledger'] for x in claims}):
        p = ROOT/path
        if p.suffix == '.tsv':
            rows = list(csv.DictReader(io.StringIO(p.read_text()), delimiter='\t'))
        else:
            obj = read_json(p)
            rows = obj if isinstance(obj, list) else obj.get('statements', obj.get('claims', []))
        kept = [x['original_record'] for x in claims if x['source_ledger'] == path]
        ensure(rows == kept, 'Lossy claim ledger merge: '+path)
    checks['lossless_claim_records'] = len(claims)

    proofs = read_json(ROOT/'01_MASTER/PROOF_SOURCE_INDEX.json')
    for e in proofs:
        p = ROOT/e['path']
        ensure(p.is_file() and digest(p) == e['sha256'], 'Proof index mismatch: '+e['path'])
        if 'same_as' in e:
            ensure((ROOT/e['same_as']).is_file(), 'Missing proof alias target: '+e['same_as'])
    checks['unique_proof_documents'] = sum('anchor' in x for x in proofs)

    frozen = ROOT/'04_LITERATURE/FROZEN_SMOOTH_SLICE_SOURCE'
    old = read_json(ROOT/'03_PROOFS/R05/results/smooth_slice5.json')
    for name, h in old['source_sha256'].items():
        p = frozen/name
        ensure(p.is_file() and digest(p) == h, 'Frozen proof mismatch: '+name)
    ensure(digest(frozen/'manuscript.pdf') == old['auxiliary_sha256']['manuscript.pdf'],
           'Frozen manuscript hash mismatch')
    checks['frozen_proof_sources'] = len(old['source_sha256'])
    checks['frozen_manuscript_matches'] = True

    new_docs = [ROOT/'README_FIRST.zh.md']
    for folder in ['00_START', '02_METHODS', '06_OPEN']:
        new_docs += list((ROOT/folder).glob('*.md'))
    new_docs += [ROOT/'01_MASTER/MASTER_RESEARCH_NOTE.zh.md',
                 ROOT/'01_MASTER/CURRENT_CORRECTIONS.md',
                 ROOT/'01_MASTER/UNIFIED_CLAIMS.md',
                 ROOT/'04_LITERATURE/SOURCE_AUDIT_20261020.md',
                 ROOT/'04_LITERATURE/FROZEN_SMOOTH_SLICE_SOURCE/NOTICE.md',
                 ROOT/'05_COMPUTATION/VERIFICATION_SCOPE.zh.md',
                 ROOT/'08_PROVENANCE/CONTEXT_AND_COVERAGE.zh.md']
    checked_links = 0
    for p in new_docs:
        body = p.read_text()
        # Coefficient notation [S^a T^b](2S)^b is mathematics, not a link.
        body = re.sub(r'\\\[.*?\\\]', '', body, flags=re.S)
        body = re.sub(r'\\\(.*?\\\)', '', body, flags=re.S)
        for href in re.findall(r'\[[^\]]*\]\(([^)]+)\)', body):
            if re.match(r'^[a-zA-Z][\w+.-]*:', href) or href.startswith('#'):
                continue
            target = href.split('#', 1)[0]
            ensure((p.parent/target).exists(), f'Broken new link {p.relative_to(ROOT)}: {href}')
            checked_links += 1
    checks['new_document_links_checked'] = checked_links

    reproduced = read_json(ROOT/'05_COMPUTATION/REPRODUCTION_20261020.json')
    ensure(reproduced['all_passed'] and len(reproduced['rounds']) == 7,
           'Incomplete or failed historical regression groups')
    for item in reproduced['rounds']:
        ensure(item['passed'] and item['exit_code'] == 0, 'Regression failed: '+item['round'])
        ensure((ROOT/item['log']).is_file(), 'Regression log missing: '+item['round'])
    checks['regression_groups_passed'] = len(reproduced['rounds'])

    if MANIFEST.exists():
        inventory = read_json(MANIFEST)
        expected = inventory['files']
        actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
                  if p.is_file() and p not in [MANIFEST, REPORT]
                  and '__pycache__' not in p.parts and p.suffix != '.pyc'}
        ensure(set(expected) == actual, 'Package file-set differs from SHA manifest')
        for rel, info in expected.items():
            p = ROOT/rel
            ensure(p.is_file() and digest(p) == info['sha256'], 'Package checksum mismatch: '+rel)
        checks['package_files_checksummed'] = len(expected)
    else:
        errors.append('Missing package SHA manifest')

    result = {'date': '2026-10-20', 'all_passed': not errors,
              'checks': checks, 'errors': errors,
              'scope': 'Content/source integrity plus recorded finite regressions; not theorem verification or a Lean build.'}
    if args.write_report:
        REPORT.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())

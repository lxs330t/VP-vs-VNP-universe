#!/usr/bin/env python3
"""Build a self-contained, hashed research ZIP after verification and PDF QA."""
from pathlib import Path
import hashlib
import json
import shutil
import zipfile

ROOT = Path(__file__).resolve().parent
WORK = ROOT.parent
NAME = 'VP_VNP_FRO_Round4_20261017'


def main():
    summary = json.loads((ROOT/'results/verification_summary.json').read_text())
    if not summary['passed'] or summary['completed_scripts'] != 9:
        raise RuntimeError('Verification is incomplete')
    qa_path = ROOT/'results/pdf_qa.json'
    qa = json.loads(qa_path.read_text())
    if not qa.get('passed'):
        raise RuntimeError('PDF QA is incomplete')
    output = WORK/'output'
    (output/'pdf').mkdir(parents=True,exist_ok=True)
    pdf = output/'pdf'/f'{NAME}.pdf'
    source_pdf = ROOT/'main.pdf'
    if not source_pdf.is_file():
        source_pdf = ROOT/f'{NAME}.pdf'
    if source_pdf.resolve() != pdf.resolve():
        shutil.copyfile(source_pdf,pdf)
    staging = output/'round4_package_stage'/NAME
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True)
    for pattern in ('*.tex','*.txt','*.tsv','*.json','*.bib','build_package.py'):
        for path in ROOT.glob(pattern):
            if path.is_file() and path.name != 'MANIFEST.json':
                shutil.copyfile(path,staging/path.name)
    for directory in ('agents','code','results'):
        shutil.copytree(ROOT/directory,staging/directory,
                        ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    shutil.copyfile(pdf,staging/pdf.name)
    prior_name = 'VP_VNP_FRO_Round3_20261016.zip'
    prior = ROOT/'prior_round3'/prior_name
    if not prior.is_file():
        prior = output/prior_name
    if not zipfile.is_zipfile(prior):
        raise RuntimeError('Prior-round archive missing or invalid')
    prior_dir=staging/'prior_round3'
    prior_dir.mkdir()
    shutil.copyfile(prior,prior_dir/prior.name)
    files={str(p.relative_to(staging)):{'bytes':p.stat().st_size,
           'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
           for p in sorted(staging.rglob('*')) if p.is_file()}
    manifest={'name':NAME,'date':'2026-10-17','status':'No VP/VNP separation claimed',
              'verified_scripts':9,'files':files}
    (staging/'MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
    archive=output/f'{NAME}.zip'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for path in sorted(staging.rglob('*')):
            if path.is_file():
                z.write(path,Path(NAME)/path.relative_to(staging))
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:
            raise RuntimeError('ZIP integrity check failed')
        for name,metadata in files.items():
            data=z.read(f'{NAME}/{name}')
            if hashlib.sha256(data).hexdigest()!=metadata['sha256']:
                raise RuntimeError(f'Checksum mismatch: {name}')
    print(json.dumps({'archive':str(archive),'archive_bytes':archive.stat().st_size,
                      'entries':len(files)+1,'pdf':str(pdf),'pdf_bytes':pdf.stat().st_size,
                      'manifest_checks':'PASS'},indent=2))


if __name__=='__main__':
    main()

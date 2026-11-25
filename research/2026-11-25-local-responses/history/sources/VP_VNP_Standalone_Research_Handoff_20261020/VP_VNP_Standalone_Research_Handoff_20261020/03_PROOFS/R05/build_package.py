"""Assemble the research handoff with reproducible hashes and prior-round history."""
from pathlib import Path
import hashlib
import json
import shutil
import zipfile

ROOT=Path(__file__).resolve().parent
WORK=ROOT.parent
OUT=WORK/'output'
PDF=OUT/'pdf'/'VP_VNP_FRO_Round5_20261017.pdf'
ARCHIVE=OUT/'VP_VNP_FRO_Round5_20261017.zip'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    PDF.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(ROOT/'main.pdf',PDF)
    selected=[]
    for name in ['main.tex','main.pdf','references.bib','requirements.txt','verify_all.py','build_package.py','README_CN.txt','NEXT_ROUND_BRIEF.txt','SHARED_OBJECTS.txt','CLAIM_LEDGER.tsv','SOURCES.tsv','VERIFICATION_NOTES.txt']:
        selected.append((ROOT/name,'VP_VNP_FRO_Round5/'+name))
    for folder,suffixes in [('agents',{'.md','.json'}),('code',{'.py'}),('results',{'.json'})]:
        for path in sorted((ROOT/folder).rglob('*')):
            if path.is_file() and path.suffix in suffixes and '__pycache__' not in path.parts and path.name!='package_verification.json':
                selected.append((path,'VP_VNP_FRO_Round5/'+str(path.relative_to(ROOT))))
    previous=OUT/'VP_VNP_FRO_Round4_20261017.zip'
    if previous.is_file():
        selected.append((previous,'VP_VNP_FRO_Round5/previous/'+previous.name))
    manifest={'files':[{'path':arc,'bytes':path.stat().st_size,'sha256':sha(path)} for path,arc in selected],
              'scope':'Full current report/code/audits; primary third-party sources by URL and pinned fetch/hashes; prior rounds nested.'}
    with zipfile.ZipFile(ARCHIVE,'w',zipfile.ZIP_DEFLATED) as z:
        for path,arc in selected:
            z.write(path,arc)
        z.writestr('VP_VNP_FRO_Round5/MANIFEST.json',json.dumps(manifest,indent=2)+'\n')
    with zipfile.ZipFile(ARCHIVE) as z:
        assert z.testzip() is None
        for item in manifest['files']:
            assert hashlib.sha256(z.read(item['path'])).hexdigest()==item['sha256']
    info={'pdf':str(PDF),'pdf_bytes':PDF.stat().st_size,'zip':str(ARCHIVE),'zip_bytes':ARCHIVE.stat().st_size,'zip_sha256':sha(ARCHIVE),'entries':len(selected)+1,'all_hashes_verified':True}
    (ROOT/'results'/'package_verification.json').write_text(json.dumps(info,indent=2)+'\n')
    print(json.dumps(info,indent=2))
if __name__=='__main__':
    main()

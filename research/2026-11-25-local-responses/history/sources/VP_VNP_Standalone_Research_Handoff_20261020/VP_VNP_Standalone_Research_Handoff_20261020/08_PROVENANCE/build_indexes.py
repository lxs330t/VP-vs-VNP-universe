#!/usr/bin/env python3
"""Build lossless statement/proof indexes from the preserved research rounds."""
from pathlib import Path
import csv, hashlib, io, json, re
ROOT=Path(__file__).resolve().parents[1]
SOURCES={'R01':'CLAIM_LEDGER.json','R02':'CLAIM_LEDGER.tsv',
         'R03':'CLAIM_LEDGER.tsv','R04':'CLAIM_LEDGER.tsv',
         'R05':'CLAIM_LEDGER.tsv','R06':'proposition_ledger.json','R07':'CLAIM_LEDGER.json'}
rows=[]
for rnd,name in SOURCES.items():
    p=ROOT/'03_PROOFS'/rnd/name
    if p.suffix=='.json':
        obj=json.loads(p.read_text());entries=obj if isinstance(obj,list) else obj.get('statements',obj.get('claims',[]))
    else:entries=list(csv.DictReader(io.StringIO(p.read_text()),delimiter='\t'))
    for i,e in enumerate(entries):
        oldid=e.get('id',e.get('ID',str(i+1)))
        status=e.get('status',e.get('Status','historical statement'))
        r={'id':rnd+'/'+oldid,'round':rnd,'original_id':oldid,
           'original_status':status,'source_ledger':p.relative_to(ROOT).as_posix(),
           'statement':e.get('statement',e.get('Claim',e.get('conclusion',e.get('title','')))),
           'original_record':e,'current_note':'Historical status retained; internal mathematical work is not external peer review or formal verification.'}
        if rnd=='R01' and oldid=='M2':r['current_note']='Valid coarse normal form. R02 later gives same-budget centered parameter degree 2d-1.'
        if rnd=='R01' and oldid=='D1':r['current_note']='This row counts binary internal gates including additions; do not substitute its threshold into MC or mu without conversion.'
        if rnd=='R05' and oldid in ['R5-09','R5-10']:r['current_note']='Internally reconstructed polynomial lower-bound consequence using explicitly cited matching-minor geometry. No new order-of-growth or VP/VNP separation claim.'
        if rnd=='R05' and oldid in ['R5-16','R5-17']:r['current_note']='Conditional/theorem-dependent: imported frozen smooth-slice theorem or separate printed larger proposition. No Lean build is claimed. See 04_LITERATURE/SOURCE_AUDIT_20261020.md.'
        if rnd=='R03' and oldid=='R3-19':r['current_note']='Main report additionally applies the same F220 certificate to exact cost-five quartics, giving a cost-six slice bound, still weaker than per4 Hessian lower bound eight.'
        if rnd=='R07' and oldid=='R7-07':r['current_note']='Finite-jet image Gamma and complete-value nu at the same M are not identified. Compare centered Psi from R02.'
        rows.append(r)
(ROOT/'01_MASTER/UNIFIED_CLAIMS.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
out=['# Unified historical claim register','',
     'Read CURRENT_CORRECTIONS.md before treating a historical status as a current theorem. All original rows and fields are preserved in UNIFIED_CLAIMS.json.','',
     '| ID | Original status | Statement | Source |','|---|---|---|---|']
for r in rows:
    clean=lambda s:str(s).replace('|',' / ').replace('\n',' ')
    out.append('| '+r['id']+' | '+clean(r['original_status'])+' | '+clean(r['statement'])+' | ['+r['round']+'](../'+r['source_ledger']+') |')
(ROOT/'01_MASTER/UNIFIED_CLAIMS.md').write_text('\n'.join(out)+'\n')

seen={};parts=['# Complete research proof archive, R01–R07','',
 'This is a lossless compilation of historical mathematical reports, not a blanket certification of every sentence. Open proposals and superseded interpretations remain historically visible. The current master and correction ledger govern their scope. Executable checks and raw JSON remain at the linked source paths.','']
index=[];statements=[]
for p in sorted((ROOT/'03_PROOFS').rglob('*')):
    if not p.is_file() or p.suffix not in ['.md','.tex','.txt']:continue
    rel=p.relative_to(ROOT).as_posix()
    if any(x in p.parts for x in ['results','verification','verification_logs','code','tests']):continue
    if p.name in ['SHA256SUMS.txt','requirements.txt']:continue
    raw=p.read_bytes();h=hashlib.sha256(raw).hexdigest()
    if h in seen:
        index.append({'path':rel,'same_as':seen[h],'sha256':h});continue
    seen[h]=rel;body=raw.decode('utf-8',errors='replace')
    anchor='source-'+str(len(seen)).zfill(3)
    index.append({'path':rel,'anchor':anchor,'sha256':h,'bytes':len(raw)})
    parts.extend(['---','',f'<a id="{anchor}"></a>',f'## Source {len(seen)} · {rel}',
                  '',f'[Preserved original](../{rel}) · SHA-256 `{h}`',''])
    if p.suffix=='.tex':parts.extend(['````latex',body,'````',''])
    else:parts.extend([body,''])
    if p.suffix=='.tex':
        for j,m in enumerate(re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}',body,re.S),1):
            statements.append({'source':rel,'local_index':j,'kind':m.group(1),'title':m.group(2),'latex':m.group(3).strip(),'status':'Source theorem statement; see original proof and current scope ledger.'})
(ROOT/'01_MASTER/ALL_PROOFS_COMPILED.md').write_text('\n'.join(parts)+'\n')
(ROOT/'01_MASTER/PROOF_SOURCE_INDEX.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n')
(ROOT/'01_MASTER/THEOREM_STATEMENT_INDEX.json').write_text(json.dumps(statements,ensure_ascii=False,indent=2)+'\n')

sourcefiles=[]
for p in sorted((ROOT/'03_PROOFS').rglob('*')):
    if p.is_file() and (p.name.lower().startswith('source') or p.suffix=='.bib' or p.name=='model_sources.json' or p.name=='target5_sources.json'):
        sourcefiles.append(p.relative_to(ROOT).as_posix())
(ROOT/'04_LITERATURE/INHERITED_SOURCE_INDEX.json').write_text(json.dumps(sourcefiles,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'claims':len(rows),'unique_proof_documents':len(seen),'theorem_statements':len(statements),'source_ledgers':len(sourcefiles),'compiled_bytes':(ROOT/'01_MASTER/ALL_PROOFS_COMPILED.md').stat().st_size},indent=2))

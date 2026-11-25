"""Run the six exact research regressions; this does not execute Lean."""
from pathlib import Path
import json
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
JOBS=[('coherent5',[]),('cost5',[]),('target5',[]),('representation5',[]),('adversarial5',[]),('smooth_slice5',['--parameters-only'])]
def main():
    rows=[]
    for name,flags in JOBS:
        start=time.monotonic()
        result=subprocess.run([sys.executable,str(ROOT/'code'/f'{name}.py'),*flags],cwd=ROOT,text=True,capture_output=True)
        rows.append({'script':name,'flags':flags,'exit_code':result.returncode,'elapsed_seconds':round(time.monotonic()-start,3),'stdout_tail':result.stdout[-1500:],'stderr':result.stderr[-3000:]})
        print(name,'PASS' if result.returncode==0 else 'FAIL',flush=True)
        if result.returncode:
            print(result.stderr,flush=True)
    payload={'all_passed':all(r['exit_code']==0 for r in rows),'jobs':rows,'scope':'Exact finite regressions supplement proofs; no Lean executable or proof-closure check.'}
    (ROOT/'results'/'verification_summary.json').write_text(json.dumps(payload,indent=2)+'\n')
    if not payload['all_passed']:
        raise SystemExit(1)
if __name__=='__main__':
    main()

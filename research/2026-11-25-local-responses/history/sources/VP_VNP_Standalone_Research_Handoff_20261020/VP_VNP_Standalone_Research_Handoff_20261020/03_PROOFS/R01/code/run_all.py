"""Run the finite exact checks distributed in this research package."""
from pathlib import Path
import subprocess
import sys
import json

here=Path(__file__).resolve().parent
result_dir=here.parent/'results'
result_dir.mkdir(exist_ok=True)
names=['verify_core.py','repr_binary_quartic.py','model_chain_quartic_audit.py',
       'repr_cost2.py','model_cost2_audit.py','hermite_gluing_check.py',
       'target_wick_moments.py','target_cubic_projectors.py','audit_three_color.py']
records=[]
for name in names:
    result=subprocess.run([sys.executable,str(here/name)],capture_output=True,text=True,cwd=here.parent)
    (result_dir/(Path(name).stem+'.log')).write_text(result.stdout+result.stderr)
    records.append({'script':name,'exit_code':result.returncode,'passed':result.returncode==0})
    print(('PASS ' if result.returncode==0 else 'FAIL ')+name,flush=True)
    if result.returncode:
        print(result.stdout+result.stderr)
        break
summary={'arithmetic':'Python integers and fractions.Fraction; no floating-point tolerances',
         'checks':records,'all_passed':len(records)==len(names) and all(x['passed'] for x in records),
         'scope':'Finite identity checks plus separately supplied mathematical proofs; not a VP/VNP proof.'}
(result_dir/'VALIDATION.json').write_text(json.dumps(summary,indent=2)+'\n')
sys.exit(0 if summary['all_passed'] else 1)

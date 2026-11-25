#!/usr/bin/env python3
"""Offline finite regressions in isolated copies; historical files stay unchanged.

Requires Python 3.10+, NumPy and SymPy. Does not fetch sources or execute Lean.
Run from any directory: python3 reproduce_all.py [--round R07] [--jobs 3].
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse, datetime, hashlib, importlib.util, json, os, shutil
import subprocess, sys, tempfile, time

ROOT=Path(__file__).resolve().parents[1]
CASES={'R01':'code/run_all.py','R02':'code/run_all.py',
       'R03':'code/run_all.py','R04':'code/run_all.py',
       'R05':'verify_all.py','R06':'run_all_checks.py','R07':'reproduce.py'}


def execute_round(label, folder):
    src=ROOT/'03_PROOFS'/label
    # Three historical R03 scripts use a relative 'vp_round3/results' path.
    # Recreate that directory name in the isolated work tree, without editing
    # the preserved source or changing the mathematical calculation.
    dst=folder/('vp_round3' if label=='R03' else label)
    shutil.copytree(src,dst,ignore=shutil.ignore_patterns('__pycache__','*.pdf'))
    start=time.perf_counter()
    p=subprocess.run([sys.executable,str(dst/CASES[label])],cwd=dst,
                     capture_output=True,text=True,timeout=1800)
    logs=ROOT/'05_COMPUTATION'/'LATEST_RUN';logs.mkdir(exist_ok=True)
    (logs/(label+'.log')).write_text(p.stdout+'\nSTDERR\n'+p.stderr)
    return {'round':label,'entry_point':CASES[label],'exit_code':p.returncode,
            'passed':p.returncode==0,'seconds':round(time.perf_counter()-start,3),
            'log':'05_COMPUTATION/LATEST_RUN/'+label+'.log'}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--round',choices=list(CASES),action='append')
    ap.add_argument('--jobs',type=int,default=3)
    args=ap.parse_args();selected=args.round or list(CASES)
    needed={'numpy'} if 'R02' in selected else set()
    if 'R05' in selected:needed.add('sympy')
    missing=[x for x in needed if importlib.util.find_spec(x) is None]
    if missing:raise SystemExit('Missing '+', '.join(missing)+'. Install 05_COMPUTATION/requirements.txt first.')
    rows=[]
    with tempfile.TemporaryDirectory(prefix='vp_vnp_fro_checks_') as td:
        with ThreadPoolExecutor(max_workers=max(1,args.jobs)) as pool:
            futures={pool.submit(execute_round,label,Path(td)):label for label in selected}
            for f in as_completed(futures):
                try:row=f.result()
                except Exception as e:row={'round':futures[f],'passed':False,'error':repr(e)}
                rows.append(row);print(json.dumps(row),flush=True)
    previous=ROOT/'05_COMPUTATION/REPRODUCTION_20261020.json'
    old=json.loads(previous.read_text()) if previous.exists() else {}
    combined={x['round']:x for x in old.get('rounds',[])}
    combined.update({x['round']:x for x in rows})
    result={'date_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'python':sys.version,'all_passed':all(x['passed'] for x in combined.values()),
            'rounds':sorted(combined.values(),key=lambda x:x['round']),
            'scope':'Finite regressions corroborate supplied proofs. Not a proof of general conjectures, not a Lean build.'}
    (ROOT/'05_COMPUTATION/REPRODUCTION_20261020.json').write_text(json.dumps(result,indent=2)+'\n')
    raise SystemExit(0 if result['all_passed'] else 1)


if __name__=='__main__':main()

#!/usr/bin/env python3
"""Run the Round 7 exact checks, with no third-party Python dependencies."""
from pathlib import Path
import json
import subprocess
import sys
import time

root=Path(__file__).resolve().parent
names=['model_exact.py','identities.py','targets.py',
       'representation_exact.py','r7_audit_exact.py','normalized_jet_exact.py']
records=[]
for name in names:
    start=time.perf_counter()
    print('Running '+name,flush=True)
    subprocess.run([sys.executable,str(root/'tests'/name)],check=True,
                   stdout=subprocess.DEVNULL,cwd=root)
    records.append({'script':name,'status':'passed',
                    'seconds':round(time.perf_counter()-start,3)})
print(json.dumps({'status':'all checks passed','records':records},indent=2))

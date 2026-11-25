"""Fetch the frozen primary sources and verify hashes recorded in this round.
Usage: python smooth_slice5_fetch.py [--all] [--destination DIRECTORY]
No Lean execution or toolchain installation is performed.
"""
from pathlib import Path
import argparse,hashlib,json,urllib.request
p=argparse.ArgumentParser();p.add_argument('--all',action='store_true');p.add_argument('--destination',default='/tmp/smooth_slice5_frozen');a=p.parse_args()
root=Path(__file__).resolve().parents[1]
metadata=json.loads((root/'results'/'smooth_slice5.json').read_text())
commit=metadata['upstream_commit'];base=f'https://raw.githubusercontent.com/openai/math/{commit}/'
names=metadata['source_sha256'] if a.all else dict.fromkeys(['Main.lean','ConditionalBound.lean','HomogeneousPadding.lean','AffineSelectors.lean','Transcendence.lean','RankTransfer.lean','Centralizers.lean'])
out=Path(a.destination);out.mkdir(parents=True,exist_ok=True)
for name in names:
 data=urllib.request.urlopen(base+'lean/OAI/Algebra/Determinantal/'+name,timeout=60).read()
 assert hashlib.sha256(data).hexdigest()==metadata['source_sha256'][name],name
 (out/name).write_bytes(data);print('verified',name)
for rel in ['LICENSE','lean/LICENSE','lean/lean-toolchain','lean/lakefile.lean','lean/lake-manifest.json']:
 try:
  data=urllib.request.urlopen(base+rel,timeout=60).read();(out/rel.replace('/','_')).write_bytes(data);print('fetched',rel)
 except Exception as e: print('not fetched',rel,type(e).__name__)

#!/usr/bin/env python3
"""Read-only V44 audit, Python 3.8+."""
import argparse,hashlib,json
from pathlib import Path
FILES=('core.js','jb-g.js','ps4_offsets.js','afterglow-g.js','mem.js','int64.js','hx_kevent.js','sp_hx_krw.js','v44-diagnostics.html')
MARKERS={'core.js':['export function establishPrimitive','ADDROF-FAIL'],'jb-g.js':['establishPrimitive','afterglow-g.js'],'ps4_offsets.js':['PS4["14.04"]','13.52-table'],'afterglow-g.js':['V42-BLOCKED']}
def audit(root):
 r={'version':'V44','files':{},'markers':{},'warning':'Static markers do NOT prove a working exploit, kernel access or HEN.'}
 for n in FILES:
  p=root/n
  r['files'][n]={'status':'PRESENT','bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} if p.is_file() else {'status':'MISSING'}
 for n,terms in MARKERS.items():
  p=root/n;s=p.read_text(encoding='utf-8',errors='replace') if p.is_file() else ''
  r['markers'][n]={t:t in s for t in terms}
 return r
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('repo',nargs='?',default='.');p.add_argument('--output');a=p.parse_args()
 r=audit(Path(a.repo));s=json.dumps(r,indent=2,ensure_ascii=False);print(s)
 if a.output:Path(a.output).write_text(s+'\\n',encoding='utf-8')
 raise SystemExit(int(any(v['status']=='MISSING' for v in r['files'].values())))

#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory
from v44_audit import audit
with TemporaryDirectory() as d:
 p=Path(d)
 assert audit(p)['files']['core.js']['status']=='MISSING'
 (p/'core.js').write_text('export function establishPrimitive(){} ADDROF-FAIL')
 r=audit(p)
 assert r['files']['core.js']['status']=='PRESENT'
 assert all(r['markers']['core.js'].values())
 assert not r['markers']['afterglow-g.js']['V42-BLOCKED']
print('V44 STATIC SELF-TEST PASS — NOT an exploit test')

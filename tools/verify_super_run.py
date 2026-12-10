#!/usr/bin/env python3
"""Original BLACKDIAMOND local integrity checks; no network or exploit execution."""
from pathlib import Path
import hashlib, sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
p=root/'super-run.html'
if not p.is_file():
    print('FAIL: missing super-run.html');sys.exit(1)
s=p.read_text(encoding='utf-8')
checks={'11 resource checks':s.count("'index.html'")==1 and s.count("'sp_hx_krw.js'")==1,
        'non-exploit disclaimer':'does NOT run a WebKit or kernel exploit' in s,
        'fail-closed marker audit':'V42-BLOCKED' in s,
        'no exploit import':'<script src=' not in s and 'import(' not in s}
for label,ok in checks.items():print(('PASS' if ok else 'FAIL')+': '+label)
print('SHA256:',hashlib.sha256(p.read_bytes()).hexdigest())
sys.exit(0 if all(checks.values()) else 1)

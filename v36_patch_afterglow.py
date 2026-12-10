#!/usr/bin/env python3
"""Conservative source-only fixes for the exact BLACKDIAMOND afterglow-g.js."""
from pathlib import Path
import sys
p=Path(sys.argv[1] if len(sys.argv)>1 else "afterglow-g.js")
s=p.read_text(encoding="utf-8")
old='say("Akatsuki KERNEL PORT v4: FW 14.04 — K offsets + PATCHES + BOOTSTRAP from afterglow-web (VERIFIED), swap_rbp=0x0a81418");'
new='say("Akatsuki KERNEL PORT v4: FW 14.04 — EXPERIMENTAL, offsets/patches/bootstrap NOT hardware-verified, swap_rbp=0x0a81418");'
if old not in s:
    if new in s: print("Already patched; no changes");sys.exit(0)
    raise SystemExit("REFUSED: expected source line not found; source differs")
if s.count(old)!=1: raise SystemExit("REFUSED: unexpected duplicate line")
out=s.replace(old,new)
backup=p.with_suffix(p.suffix+".v36.bak")
if backup.exists(): raise SystemExit("REFUSED: backup already exists")
backup.write_text(s,encoding="utf-8")
p.write_text(out,encoding="utf-8")
print("Patched inaccurate VERIFIED status; original backup:",backup)

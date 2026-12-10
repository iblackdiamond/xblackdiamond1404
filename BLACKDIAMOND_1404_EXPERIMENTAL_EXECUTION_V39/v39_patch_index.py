#!/usr/bin/env python3
from pathlib import Path
import sys
p=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html')
s=p.read_text(encoding='utf-8')
marker='<div class="section"><h2>Development status</h2>'
if 'BLACKDIAMOND V39 EXECUTION PANEL' in s:
 print('ALREADY PATCHED');sys.exit(0)
if s.count(marker)!=1:raise SystemExit('REFUSED: expected index.html layout not found')
panel="""<div class="section" id="v39">
<h2>BLACKDIAMOND V39 EXECUTION PANEL</h2>
<p class="muted">Πειραματική εκτέλεση στον πραγματικό PS4 14.04. Μπορεί να παγώσει ή να επανεκκινήσει την κονσόλα. Μην το εκτελέσεις αν δεν αποδέχεσαι αυτόν τον κίνδυνο. Δεν είναι επιβεβαιωμένο jailbreak.</p>
<p><a class="btn secondary" href="launch.html?afterglow=probe&verbose=1">1 · WebKit + Afterglow probe</a></p>
<p><a class="btn warn" href="launch.html?afterglow=run&verbose=1" onclick="return confirm('ΠΡΟΣΟΧΗ: Εκτέλεση πειραματικού Afterglow KERNEL STAGE και πιθανής φόρτωσης HEN στο PS4 14.04. Μπορεί να παγώσει ή να επανεκκινήσει την κονσόλα. Συνέχεια;')">2 · WebKit + kernel attempt + HEN (EXPERIMENTAL)</a></p>
<p class="muted">Τα κουμπιά ανοίγουν τον υπάρχοντα κώδικα του host, όχι mock. Το HEN φορτώνεται μόνο αν φτάσει επιτυχώς το αντίστοιχο στάδιο. Η επιστροφή της kernel συνάρτησης ΔΕΝ αποδεικνύει HEN.</p>
</div>
"""
bak=p.with_name(p.name+'.v39.bak')
if bak.exists():raise SystemExit('REFUSED: backup already exists')
bak.write_text(s,encoding='utf-8')
p.write_text(s.replace(marker,panel+marker),encoding='utf-8')
print('PATCHED',p,'BACKUP',bak)

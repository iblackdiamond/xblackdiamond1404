# BLACKDIAMOND V34 — Kernel interface source audit

Upload ONLY `blackdiamond_v34_interface_audit.html` to the root of
https://github.com/iblackdiamond/xblackdiamond1404 .

Test URL:
https://iblackdiamond.github.io/xblackdiamond1404/blackdiamond_v34_interface_audit.html

Button 3: fetches actual JS and HEN files, scans declared exports, reports
provider status via hxBridgeStatus(), checks HEN size/SHA-256 in the browser,
and detects explicit unverified guards. Static scans are indicative only.
It does NOT import or execute Afterglow or sp_hx_krw.js, nor perform kernel
read/write. It does NOT prove that any kernel primitive works.

Button 2: unchanged WebKit-only experimental carrier test from V33. Can crash
the browser. It restores the carrier. No kernel exploit/HEN execution.

This is a delta-only archive. Keep the 515328-byte verified HEN and all other
files unchanged. Hardware tests have NOT been run by the author.

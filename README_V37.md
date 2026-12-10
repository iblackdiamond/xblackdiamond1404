# BLACKDIAMOND V37 — Consolidated audit

This bundle combines checks in ONE PS4 page:
- fetches core, Afterglow, jb, hx, krw, offsets, mem and int64 JS files
- scans actual `agCtx` object construction in `jb-g.js` and compares 14 required fields
- checks WebKit primitive / window memory adapter / Afterglow call sites / logging
- checks kernel bridge and kernel function presence in source
- optional separate HEN SHA-256 and size verification in the PS4 browser
- exports log via clipboard button

The audit is **static/read-only**: it does not call `establishPrimitive`,
`probeAfterglow`, `runAfterglow`, `kread8`, `kwrite8`, or HEN. It does not prove
that a kernel provider exists or that the exploit works.

Upload ONLY `blackdiamond_v37_consolidated_audit.html` to:
https://github.com/iblackdiamond/xblackdiamond1404
PS4 URL:
https://iblackdiamond.github.io/xblackdiamond1404/blackdiamond_v37_consolidated_audit.html

Click 1 then 2, send the full log or video. Keep the existing 515328-byte HEN.
No kernel writes are enabled; no other repository files are modified.

IMPORTANT: static matches are not runtime verification. An existing `jb-g.js`
already constructs agCtx and invokes Afterglow when its own conditions are met.
Do not infer that a new kernel provider must be registered for this standalone path.

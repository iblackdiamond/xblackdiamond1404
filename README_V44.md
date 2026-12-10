# BLACKDIAMOND V44 — WebKit Readiness Toolkit

Read-only diagnostic upgrade. Does NOT modify the V42 kernel guard, offsets, exploits, timings, or payloads.

## Install
Upload `v44-diagnostics.html` to the repository **root**. Upload `v44_audit.py` and `v44_test.py` to the existing `tools/` folder.

PS4 URL: https://iblackdiamond.github.io/xblackdiamond1404/v44-diagnostics.html

Press **Run V44 checks**, then photograph or copy the report.

Optional PC commands from a local checkout:
`python tools/v44_audit.py . --output v44_report.json`
`python tools/v44_test.py`

## Known source findings
- `core.js` exports `establishPrimitive` and has `ADDROF-FAIL` diagnostics.
- `ps4_offsets.js` has 14.04 entries, but some WebKit stubs are seeded from 13.52.
- `afterglow-g.js` contains `V42-BLOCKED` to prevent unsupported 14.04 pipe fallback.

All V44 PASS results are file/marker/browser checks, **not** proof of addrof, kernel read/write, or HEN.

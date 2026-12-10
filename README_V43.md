# BLACKDIAMOND V43 — diagnostics and reproducible audits

## Purpose
Adds reproducible source checks and an on-console browser resource checker.
It does NOT claim faster exploitation or a working 14.04 kernel primitive.

## Contents
- `jb-g.js`, `afterglow-g.js`: **unchanged copies of V42** from the previous package.
- `diagnostics.html`: new PS4 browser page to check HTTP availability of 10 host files.
- `tools/v43_audit.py`: read-only file hashes, sizes and source-marker checks.
- `tools/v43_test.py`: self-test for the package.
- `manifest_v43.json`: SHA-256 manifest of packaged source/resources.

## Installation
1. Upload `diagnostics.html` and the `tools/` folder to the GitHub repo root.
2. Keep the currently installed V42 `jb-g.js` and `afterglow-g.js` unchanged.
   They are included only as reference copies; no need to re-upload.
3. On PS4 visit:
   https://iblackdiamond.github.io/xblackdiamond1404/diagnostics.html
4. Select **Run file checks**, then **Copy report** (or photograph the report).
5. On PC, from the repository root run:
   `uv run --python 3.15 tools/v43_audit.py . --output v43_report.json`
   Or `python tools/v43_audit.py .`
6. Run `python tools/v43_test.py` if you copied the V42 files as well.

## Important
The console previously showed `anchor=missed`, and V42 blocks unsupported
pipe fallback before spray. This remains an unresolved kernel exploit
compatibility issue. Do not remove that guard or increase spray retries
without a validated vulnerability and console evidence.

Resource availability, a PASS on this diagnostic page, or a hash match
DOES NOT prove WebKit addrof, kernel read/write, or HEN execution.

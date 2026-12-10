# BLACKDIAMOND V46 — Deep Compatibility & Kernel Diagnostics

Original, read-only diagnostic package. Does not include or modify exploit source, payloads, kernel patches, or third-party code.

## Installation
1. Upload `v46-deep.html` to the **repository root**.
2. Upload `tools/v46_audit.py` into the existing **tools/** directory.
3. Upload `README_V46.md` to the repository root.
4. Commit to main, then open `https://iblackdiamond.github.io/xblackdiamond1404/v46-deep.html` on PS4.
5. Press **Run V46 deep audit**, scroll to `SUMMARY`, and photograph or copy the report.

## What this checks
- 12 resource requests (11 previously checked plus `super-run.html`).
- Seven static source-reference markers, including `V42-BLOCKED`.
- Clear separation of static evidence from runtime exploit claims.

## What this does NOT check
- Whether firmware offsets are correct.
- Whether `addrof`, kernel read/write, or Afterglow anchor work.
- Whether HEN is loaded.

Do not infer kernel access from `FILE-OK`, `MARKER-PRESENT`, or preflight `PASS`.

## Optional PC audit
From the repository root:
`python tools/v46_audit.py . --output v46_report.json`

The scripts do not contact the console or execute the jailbreak.

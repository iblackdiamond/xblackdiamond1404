# BLACKDIAMOND V36 — Source-contract fixes and audit

Verified source findings from `iblackdiamond/xblackdiamond1404`:
- `afterglow-g.js` exports `runAfterglow(ctx, opts)` and `probeAfterglow(ctx)`.
- Afterglow uses its own `ctx` interface, not `hxBridge()`; missing hx provider alone does not explain an Afterglow failure.
- Source log wrongly says FW14.04 kernel offsets/patches/bootstrap are `VERIFIED`. The included guarded Python patch corrects **only this misleading message**; it does not change exploit behavior.
- WebKit carrier tests do not prove kernel read/write.

## Install
Upload `blackdiamond_v36_chain_audit.html` to repository root.
PS4: https://iblackdiamond.github.io/xblackdiamond1404/blackdiamond_v36_chain_audit.html
Click '1 · Έλεγχος αλυσίδας' and send complete log.

## Optional source fix (PC)
In the folder containing `afterglow-g.js` run:
`uv run --python 3.15 v36_patch_afterglow.py afterglow-g.js`
(or `python v36_patch_afterglow.py afterglow-g.js`).
The patch refuses unexpected source and creates `.v36.bak`.
Upload patched `afterglow-g.js` only if you choose to correct the status text.
This does not improve exploit success or establish kernel access.

This package does NOT run the exploit, produce a kernel provider, execute kernel writes, or claim a working 14.04 jailbreak.

# BLACKDIAMOND V39 — Opt-in real experimental execution

This package adds an execution panel to the actual `index.html` page.
It uses the repo's **existing** `launch.html` and `jb-g.js` code:
- `launch.html?afterglow=probe&verbose=1`: WebKit + existing Afterglow probe.
- `launch.html?afterglow=run&verbose=1`: WebKit + existing Afterglow
  `runAfterglow(ctx,{tries:8})`, which may attempt kernel operations and
  HEN payload launch if its internal preflight and exploit stages succeed.

This is NOT a new kernel exploit or a guarantee of working HEN. The source
is unverified on firmware 14.04. It may freeze or restart the PS4.
It can attempt writes to kernel memory. Do not run without accepting risk.

Important: `jb-g.js` requires that the attempt launch originate from
`index.html` (same-origin referrer); directly opening the launch URL may
redirect to the homepage. Use the buttons on index.html.

## Install
1. Place `v39_patch_index.py` alongside the repo's exact `index.html`.
2. Run `uv run --python 3.15 v39_patch_index.py index.html`
3. Upload ONLY patched `index.html` to
   https://github.com/iblackdiamond/xblackdiamond1404
4. Open https://iblackdiamond.github.io/xblackdiamond1404/index.html
5. Scroll to `BLACKDIAMOND V39 EXECUTION PANEL`.
6. First test probe. If you choose the kernel attempt, confirm the warning.
7. Send photos of the **last** lines: `ADDROF-FAIL`, `JB-THREW`,
   `AG-FAIL`, `AG-RESULT`, or Afterglow `[preflight]` messages.

The panel intentionally does not auto-run. Existing source and payload files
are not replaced. Backup: `index.html.v39.bak` on your PC.

Caution: the current `launch.html` is PhantomHEN-branded; that is the
actual launch page in this repository. V39 does not pretend otherwise.

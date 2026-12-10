# BLACKDIAMOND V41 — source-grounded fixes

Source: user-provided `xblackdiamond1404-main (1).zip`. The included files are
**full replacement files** for repository root. Do not upload the V41 folder itself.

## Verified static findings / changes
- V39 links used `verbose=1` while `jb-g.js` only enabled visible logs for `log=1`.
  Both links now set `log=1&retry=1`, and verbose also shows logs.
- The V40 string-based reload patch failed because it expected different
  whitespace. The actual `jb-g.js` contains `}, 400);` and is now patched to
  `}, 75);` *inside `retryBenign` only*.
- The `retryBenign` function is defined but not called in the current `jb-g.js`.
  Changing that delay will NOT speed up the exploit or trigger reloads.
- Renamed retry storage key `jb1352-read-retry` -> `jb1404-read-retry`.
- Clamped WebKit attempts to 1..25 to avoid unbounded user-supplied values.
- `AG-PROBE-RESULT` now prints the actual probe verdict and failure reasons.
- 14.04 Afterglow probe used to claim `multiOpen=4` without opening anything.
  It now says `not tested` rather than a fabricated measurement.
- Replaced `VERIFIED` in 14.04 kernel banner with experimental status.
- Afterglow's inter-attempt wait 400ms -> 200ms. This is NOT a kernel
  exploit timing or a firmware compatibility fix.
- `launch.html` title/firmware label corrected; upstream credit retained.

## NOT fixed or demonstrated
- `core.js` WebKit addrof coverage and 14.04 gadget offsets remain unverified.
  Capture/composition delays remain at 50ms/100ms. Blindly minimizing these
  can increase race failures and console instability.
- `afterglow-g.js` kernel exploit, ROP and read/write operations are still
  experimental and unverified on hardware. No kernel writes were executed
  in this review.
- `hx_kevent.js` is only an interface adapter, not a kernel provider.
  `sp_hx_krw.js` explicitly blocks kernel stages; do not mislabel it as working.
- No successful HEN load is claimed. Payload SHA integrity is not exploit proof.

## Install
1. In GitHub repo `iblackdiamond/xblackdiamond1404`, replace the four files
   at ROOT: `index.html`, `jb-g.js`, `afterglow-g.js`, `launch.html`.
2. Leave `core.js`, binaries and all other files unchanged.
3. On PS4 open `https://iblackdiamond.github.io/xblackdiamond1404/index.html`.
4. First choose **WebKit + Afterglow probe**. Save the full visible log,
   especially `ADDROF-FAIL`, `JB-THREW`, `AG-PROBE-RESULT`.
5. Do not treat HTTP 200, preflight PASS, or thread creation as jailbreak proof.

WARNING: Both paths can freeze the PS4 browser; kernel attempt can cause
kernel memory corruption/reboot. No hardware testing performed.

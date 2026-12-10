# BLACKDIAMOND V48 — source correction, not a jailbreak

## Actual changes
- In `jb-g.js`, only `afterglow=probe` or `afterglow=run` are accepted. Previously any other nonempty `afterglow` parameter fell into the run branch.
- `AG-MODE` and `KERNEL-ACCESS` diagnostic markers are emitted explicitly.
- `AG-RESULT` no longer implies that a returned stage establishes kernel read/write.
- Existing `finishUI(false)` remains; success is not asserted.

## Install
Replace ONLY the repository-root `jb-g.js` with the file in this package. Commit to main. Do not overwrite `afterglow-g.js`, `core.js`, or `ps4_offsets.js`.

## Testing
- Probe: `https://iblackdiamond.github.io/xblackdiamond1404/launch.html?afterglow=probe&verbose=1&log=1`
- Invalid mode (should say AG-MODE-INVALID, no kernel run): `https://iblackdiamond.github.io/xblackdiamond1404/launch.html?afterglow=invalid&verbose=1&log=1`
- The 14.04 kernel entry remains unverified. Do not bypass V42-BLOCKED or interpret a successful probe as kernel access.

## Validation
`node --check jb-g.js` passed on the packaged source.

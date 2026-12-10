# BLACKDIAMOND V30 — isolated WebKit primitive validation

This is a **delta-only** package: copy `blackdiamond_v30_primitive_test.html` into the ROOT of your existing `iblackdiamond/xblackdiamond1404` repository. Do not overwrite `hen1404.bin` (the GitHub version has already been SHA-256 verified).

Open `https://iblackdiamond.github.io/xblackdiamond1404/blackdiamond_v30_primitive_test.html` and run preflight then WebKit-only test. The page imports the existing `core.js`, calls `establishPrimitive` with a ceiling of 5 attempts, captures events and verifies the returned carrier's `assertHome()` and view presence. It deliberately does not call `afterglow-g.js`, kernel code, or HEN. Logs persist in localStorage when supported.

This test does NOT prove arbitrary kernel read/write, firmware offsets, exploit reliability, or successful jailbreak. Existing WebKit exploit can crash the browser. The `core.js` module is unchanged.

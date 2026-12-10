# BLACKDIAMOND V31 — carrier repeatability test

Delta-only: upload ONLY `blackdiamond_v31_carrier_test.html` to the root of `iblackdiamond/xblackdiamond1404`.
Do not replace `hen1404.bin`, `core.js`, or other exploit files.

PS4 URL: https://iblackdiamond.github.io/xblackdiamond1404/blackdiamond_v31_carrier_test.html

The test invokes the existing WebKit-only `core.establishPrimitive({maxAttempts:5})`.
After resolution it checks `assertHome()`, reads 10 positions in the carrier's home
view for 32 rounds, compares each with a baseline, rechecks `assertHome()`,
and records the address-validator's boolean outputs for two carrier addresses.
It never calls `aim()`, never writes memory, never loads Afterglow/kernel/HEN.
It calls `restore()` on completion.

PASS means only repeatable reads of the local home buffer. It does NOT prove
arbitrary read, arbitrary write, valid firmware offsets, kernel access or jailbreak.
The existing WebKit primitive may crash/restart the PS4 browser.

Local tests: archive integrity, HTML source assertions. Hardware execution not tested.

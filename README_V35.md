# BLACKDIAMOND V35 — kernel contract verification (NO kernel exploitation)

This release fixes the V34 false-negative source regex: escaped word boundaries
matched literal backslashes rather than identifiers. V35 additionally imports
the actual `sp_hx_krw.js` module and verifies runtime exports instead of guessing.

It runs 4 deterministic 64-bit arithmetic tests (carry, borrow, wrap, roundtrip)
and reads the bridge's real status. With no provider registered it verifies that
kread8() and kwrite8() fail closed without passing addresses or values.

These tests do NOT create a provider, perform kernel read/write, exploit the
kernel, or establish that 14.04 is jailbreakable. A passing guard means
operations were BLOCKED, not that they worked.

Upload ONLY `blackdiamond_v35_kernel_contract.html` to the repo root:
https://github.com/iblackdiamond/xblackdiamond1404

PS4 URL:
https://iblackdiamond.github.io/xblackdiamond1404/blackdiamond_v35_kernel_contract.html

Press button 3 first; send the complete log. Button 2 runs the existing
experimental WebKit test and may freeze the browser; it is optional.
Leave the verified HEN and other JS files unchanged.

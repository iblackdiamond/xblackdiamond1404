# BLACKDIAMOND V32 — WebKit validation + kernel readiness (no writes)

Upload only `blackdiamond_v32_kernel_readiness.html` to the root of `iblackdiamond/xblackdiamond1404`.
Do not overwrite the verified `hen1404.bin`, `core.js` or `afterglow-g.js`.

PS4 URL: https://iblackdiamond.github.io/xblackdiamond1404/blackdiamond_v32_kernel_readiness.html

Button 1: browser feature check.
Button 2: existing WebKit-only primitive (max 5 attempts), 32 x 10 local carrier reads, and independent ordinary JS buffer control. This can crash the browser.
Button 3: kernel write readiness WITHOUT kernel execution. Checks HTTP status of source/payload files and imports `hxBridgeStatus()` from hx_kevent.js to report provider availability. It does NOT run the kernel exploit, write memory, or load HEN.

Do NOT interpret HTTP 200, local carrier stability, or provider registered as verified kernel access.
Actual kernel writes are intentionally excluded: no confirmed 14.04 kernel primitive or safe address validation exists in this package.

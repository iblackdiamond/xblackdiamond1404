# BLACKDIAMOND V28 — PS4 14.04 payload integrity diagnostics

- Found a confirmed size mismatch: bundled hen1404.bin is 293532 bytes, while afterglow-g.js expects 515328.
- Bundled SHA-256: 0aaccf0b5c605cfd8ae346245ce52c02569bcc8aead9f68aced240bd1e2883ac
- Expected SHA-256: 345f559871cde914b8d95c99f823708e9d86f792dcb8141424b14a09911e4d46
- Added `blackdiamond_v28_integrity_test.html` for a PS4 browser size/hash/WebCrypto check.
- Improved the Afterglow preflight error logging; it remains fail-closed.
- No WebKit exploit fix or verified kernel exploit is claimed.
- The kernel probe button links to V27 for separate testing, and does not automatically execute it.

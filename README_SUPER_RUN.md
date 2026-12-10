# BLACKDIAMOND SUPER RUN — Safe Diagnostic Release

New original `super-run.html` provides a single PS4-compatible, read-only resource audit. It checks eleven files, source markers, and generates a plain-text report. No WebKit exploit, kernel primitive, or HEN payload is executed by this page.

## Install

Upload `super-run.html` to the root of `iblackdiamond/xblackdiamond1404` on the `main` branch. Do not overwrite any existing file. Open:

https://iblackdiamond.github.io/xblackdiamond1404/super-run.html

Press **Run full safe audit** and photograph or copy the output. `FILE-OK` means a resource was retrieved, **not** that it works as an exploit. An absent marker is a diagnostic hint, not necessarily a failure.

## Safety and source ownership

This package contains original diagnostics only. It does not contain, modify, or relicense any upstream exploit or HEN payload. Preserve original author credits and license notices for existing third-party components. Do not claim that firmware 14.04 kernel access is confirmed.

## Expected output

`RESULT: 11/11 resources accessible; 0 failed` if all resources are served. `HEN loaded: NOT VERIFIED` is intentional.

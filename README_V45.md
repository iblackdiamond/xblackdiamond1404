# BLACKDIAMOND V45 — Original Research & Provenance Toolkit

This toolkit was written independently for this project. It does **not** contain copied exploit source or kernel payloads, and does not claim a working 14.04 jailbreak.

## Findings (research snapshot, 2026-12-10)

- Public Afterglow upstream lists supported firmware through **14.02**, not 14.04.
- Public exploit trackers list **14.04 without a verified public kernel exploit**.
- A third-party repository describes a **14.04 port in progress**, but its own README says the dipsw/UAF stage is in progress; this is **not hardware verification**.
- Existing host markers such as `PRIMITIVE-OK`, `AG-PROBE-RESULT PASS`, or a matching payload hash do not independently establish kernel read/write.
- The V42 `V42-BLOCKED` guard is worth retaining until a viable 14.04 kernel entry path is demonstrated.

## Important licensing finding

The repository inventory inspected on 2026-12-10 did not show a root `LICENSE`, `NOTICE`, or `THIRD_PARTY` file. Some filenames and upstream histories indicate third-party code may be present. **Do not relabel or minimally rewrite third-party code as original.** Determine each component's origin and license, retain notices, and comply with license requirements. In particular, Afterglow upstream declares AGPL-3.0; if you redistribute derived code, review its obligations.

## Run

Copy `tools/v45_audit.py` into your repository and from the repository root run:

    python tools/v45_audit.py . --output v45_audit_report.json

This only reads local files. It does not execute exploits or connect to a PS4.

## Sources

- https://github.com/well0nez/afterglow-web
- https://consolemods.org/wiki/PS4:Exploit_Chart
- https://scenegaming.com/en/firmware/ps4/14-04
- https://github.com/hit2345/Peabl
- https://github.com/odiecay/pwn

Research references are not permission to copy source. Confirm current status and licenses before redistribution.

# BLACKDIAMOND V42 — Kernel guard fix (PS4 14.04)

Source: V41 files from user-provided repository. This patch is grounded in
the console log: /dev/dipsw refused; no alternative kqfilter device selected;
pipe fallback kevent arm returned 0; spray=256; anchor=missed; 8 retries.

## Root cause established by static review
- The 14.04 code selects pipe fallback when `_kqDevice` is empty.
- Successful `kevent` registration on a pipe does NOT establish a use-after-free.
- The previous code treated this as permission to spray, then logged repeated
  anchor misses. It did not prove any kernel read/write.
- The underlying kernel exploit for FW 14.04 remains unverified; this package
  does NOT supply a newly discovered kernel vulnerability.

## V42 behavior
- On FW 14.04, if no compatible kqfilter device is selected, exit before
  shooter/spray with a clear `[V42-BLOCKED]` message.
- No eight futile spray attempts, no misleading `anchor=missed` on a path
  that never established a viable UAF source.
- On a selected kqfilter device, the original experimental path is unchanged.
- WebKit, offsets, ROP and payload bytes are unchanged.
- This is a fail-closed correctness and stability fix, NOT a jailbreak fix.

## Installation
Upload the two files at repo root, replacing existing versions:
`afterglow-g.js` and `jb-g.js`. Do not upload the ZIP itself.
On the PS4, reload the host and use the Afterglow probe.
If you see `[V42-BLOCKED]`, this is an accurate prerequisite failure.
Do not interpret it as a kernel exploit success.

No hardware test performed. Node.js syntax checks were performed.

# BLACKDIAMOND V47 — Kernel Compatibility Investigation

This package was built from a **static review of your uploaded repository ZIP**.
It contains new original audit code, not copied kernel exploit code or a modified PS4 kernel.

## Findings
- The `afterglow-g.js` V42 guard explicitly blocks the kernel spray on 14.04 if a validated UAF device is absent.
- The existing pipe fallback does not prove a viable kernel UAF.
- `ps4_offsets.js` has a 14.04 entry, but entries carry unverified warnings.
- `hx_kevent.js` is an adapter, and `sp_hx_krw.js` explicitly refuses to claim 14.04 kernel access.

## Install / Run
Upload `tools/v47_kernel_audit.py` into `tools/`, `README_V47.md` and `V47_KERNEL_FINDINGS.json` into the repository root.
From a PC after downloading the repository ZIP:

    python tools/v47_kernel_audit.py . --output v47_kernel_report.json

**No new PS4 browser link is required.** Keep using V46 for PS4 resource checks.
The audit reads source files only. It never performs kernel operations or HEN loading.

## Next engineering requirements
1. Establish independently verifiable evidence of a firmware 14.04-compatible kernel entry.
2. Validate the offsets on hardware with safe tests, rather than relying on copied tables.
3. Only after a verified kernel primitive exists, assess payload compatibility.

Do not remove the V42 fail-closed guard or interpret static PASS as kernel success.

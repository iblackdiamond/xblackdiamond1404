#!/usr/bin/env python3
"""Self-test of V43 resources without running any exploit."""
from pathlib import Path
import importlib.util
root=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("v43_audit",Path(__file__).with_name("v43_audit.py"))
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
r=mod.audit(root)
assert (root/"diagnostics.html").is_file()
assert r["checks"]["v42_guard_present"],"V42 guard missing"
assert r["checks"]["afterglow_import_present"],"Afterglow import missing"
assert "not runtime proof" in (root/"diagnostics.html").read_text().lower() or "NOT exploit success" in (root/"diagnostics.html").read_text()
print("V43 STATIC SELF-TEST PASS (NOT an exploit test)")

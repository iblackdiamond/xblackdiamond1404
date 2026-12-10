#!/usr/bin/env python3
"""BLACKDIAMOND original, read-only host and provenance audit. Python 3.8+."""
from pathlib import Path
import argparse, hashlib, json, re, sys

REQUIRED = ["index.html","launch.html","diagnostics.html","jb-g.js","core.js",
            "mem.js","int64.js","ps4_offsets.js","afterglow-g.js",
            "hx_kevent.js","sp_hx_krw.js"]
THIRD_PARTY_CANDIDATES = ["core.js","mem.js","int64.js","ps4_offsets.js",
                          "afterglow-g.js","hen1404.bin","nexHEN-PS4.bin",
                          "nexHEN-PS4.elf"]
def audit(base):
    files = []
    for name in REQUIRED + [n for n in THIRD_PARTY_CANDIDATES if n not in REQUIRED]:
        p = base / name
        entry = {"path":name,"present":p.is_file()}
        if p.is_file():
            b = p.read_bytes()
            entry.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
        files.append(entry)
    def read(name):
        p=base/name
        return p.read_text(encoding="utf-8",errors="replace") if p.is_file() else ""
    ag, jb, index = read("afterglow-g.js"),read("jb-g.js"),read("index.html")
    markers = {
        "v42_block_guard_present": "V42-BLOCKED" in ag,
        "webkit_primitive_reference_present": "establishPrimitive" in jb,
        "firmware_1404_reference_present": "14.04" in ag,
        "probe_link_present": "afterglow=probe" in index,
        "diagnostics_page_present": (base/"diagnostics.html").is_file()
    }
    licenses = [x.name for x in base.iterdir() if x.is_file()
                and re.match(r"^(LICENSE|COPYING|NOTICE|THIRD_PARTY)",x.name,re.I)]
    warnings=[]
    if not licenses:
        warnings.append("No top-level LICENSE/COPYING/NOTICE/THIRD_PARTY file found; review upstream licenses.")
    if not markers["v42_block_guard_present"]:
        warnings.append("V42 fail-closed marker absent; inspect before console testing.")
    warnings.append("Static source markers are NOT evidence of kernel access, payload execution, or exploit compatibility.")
    warnings.append("Do not assert ownership of third-party source; preserve attribution and license notices.")
    return {"tool":"BLACKDIAMOND V45 original static audit","files":files,
            "markers":markers,"top_level_license_files":licenses,
            "third_party_provenance_review":THIRD_PARTY_CANDIDATES,
            "warnings":warnings}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo",nargs="?",default=".")
    parser.add_argument("--output",default="v45_audit_report.json")
    args=parser.parse_args()
    base=Path(args.repo)
    if not base.is_dir():
        parser.error("Repository directory does not exist")
    report=audit(base)
    Path(args.output).write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({"markers":report["markers"],"warnings":report["warnings"]},indent=2))
    print("Saved:",args.output)
    return 1 if any(not x["present"] for x in report["files"] if x["path"] in REQUIRED) else 0
if __name__=="__main__":
    sys.exit(main())

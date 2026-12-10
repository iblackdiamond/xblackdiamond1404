#!/usr/bin/env python3
"""Read-only BLACKDIAMOND source audit; Python 3.8+; no third-party deps."""
from pathlib import Path
import argparse,hashlib,json,re,sys
FILES=["index.html","launch.html","jb-g.js","core.js","mem.js","int64.js","ps4_offsets.js","afterglow-g.js","hx_kevent.js","sp_hx_krw.js"]
def audit(root):
    checks=[]
    for name in FILES:
        p=root/name
        if not p.is_file():
            checks.append({"file":name,"status":"MISSING"});continue
        b=p.read_bytes()
        checks.append({"file":name,"status":"PRESENT","bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()})
    def source(name):return (root/name).read_text(encoding="utf-8",errors="replace") if (root/name).is_file() else ""
    jb=source("jb-g.js");ag=source("afterglow-g.js");idx=source("index.html")
    flags={
      "log_enabled_on_links": bool(re.search(r"afterglow=probe[^\"']*log=1",idx)),
      "v42_guard_present": "V42-BLOCKED" in ag,
      "afterglow_import_present": "afterglow-g.js" in jb,
      "webkit_primitive_import_present": "establishPrimitive" in jb,
      "v43_diagnostics_present": (root/"diagnostics.html").is_file(),
    }
    return {"tool":"BLACKDIAMOND V43 static audit","root":str(root.resolve()),"files":checks,"checks":flags,
      "warning":"File presence/source markers are not evidence of working WebKit or kernel exploit."}
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("repo",nargs="?",default=".",help="path to repository root")
    parser.add_argument("--output",help="write JSON report to path")
    args=parser.parse_args();r=audit(Path(args.repo))
    print(json.dumps(r,indent=2,ensure_ascii=False))
    if args.output:Path(args.output).write_text(json.dumps(r,indent=2),encoding="utf-8")
    return 1 if any(x["status"]=="MISSING" for x in r["files"]) else 0
if __name__=="__main__":sys.exit(main())

#!/usr/bin/env python3
"""Original BLACKDIAMOND V46 read-only source audit. No exploit execution."""
import argparse, hashlib, json
from pathlib import Path
FILES = ("index.html","launch.html","diagnostics.html","super-run.html",
         "jb-g.js","core.js","mem.js","int64.js","ps4_offsets.js",
         "afterglow-g.js","hx_kevent.js","sp_hx_krw.js")
MARKERS = {
 "jb_primitive_reference": ("jb-g.js","establishPrimitive"),
 "core_primitive_reference": ("core.js","establishPrimitive"),
 "jb_afterglow_probe_reference": ("jb-g.js","probeAfterglow"),
 "jb_afterglow_run_reference": ("jb-g.js","runAfterglow"),
 "afterglow_v42_guard": ("afterglow-g.js","V42-BLOCKED"),
 "afterglow_1404_reference": ("afterglow-g.js","14.04"),
 "offsets_1404_reference": ("ps4_offsets.js","14.04"),
}
def audit(root):
    contents={}; inventory={}
    for name in FILES:
        path=root/name
        if path.is_file():
            data=path.read_bytes()
            inventory[name]={"present":True,"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}
            contents[name]=data.decode("utf-8","replace")
        else: inventory[name]={"present":False}
    markers={key: token in contents.get(name,"") for key,(name,token) in MARKERS.items()}
    return {"tool":"BLACKDIAMOND V46 original read-only static audit",
            "files":inventory,"markers":markers,
            "kernel_read_write":"UNVERIFIED","hen_execution":"UNVERIFIED",
            "notice":"Static source references and hashes cannot prove exploit compatibility."}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("repo",nargs="?",default=".")
    p.add_argument("--output",default="v46_report.json")
    args=p.parse_args()
    root=Path(args.repo)
    if not root.is_dir(): p.error("Repository directory not found")
    result=audit(root)
    Path(args.output).write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("V46 report saved:",args.output)
    print("Files present:",sum(v["present"] for v in result["files"].values()),"/",len(FILES))
    print("Kernel/HEN:",result["kernel_read_write"],"/",result["hen_execution"])
if __name__=="__main__": main()

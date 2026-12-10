#!/usr/bin/env python3
"""BLACKDIAMOND original read-only V47 kernel compatibility audit."""
import argparse,hashlib,json
from pathlib import Path
CHECKS={
"afterglow-g.js":["V42-BLOCKED","no validated 14.04 UAF device","pipe fallback"],
"ps4_offsets.js":['PS4["14.04"]',"UNVERIFIED"],
"sp_hx_krw.js":["kernel chain for 14.04 has not been validated"],
"hx_kevent.js":["PROVIDER_REGISTERED_UNVERIFIED"],
}
def audit(root):
    result={}
    for name,tokens in CHECKS.items():
        p=root/name
        if not p.is_file():result[name]={"present":False};continue
        b=p.read_bytes();s=b.decode("utf-8","replace")
        result[name]={"present":True,"sha256":hashlib.sha256(b).hexdigest(),
                      "markers":{token:token in s for token in tokens}}
    return {"tool":"BLACKDIAMOND V47 static kernel compatibility audit",
            "results":result,"kernel_access":"UNVERIFIED",
            "note":"Markers are not proof of an exploit or kernel read/write."}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("repo",nargs="?",default=".")
    p.add_argument("--output",default="v47_kernel_report.json")
    a=p.parse_args()
    result=audit(Path(a.repo))
    Path(a.output).write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))

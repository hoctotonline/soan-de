"""Vẽ mọi hình ra PNG (nét gấp đôi). Chạy: python3 xem.py thư_mục"""
import json, subprocess, sys
from pathlib import Path
from kiem import nap
def ve(ra, dich):
    dich = Path(dich); dich.mkdir(parents=True, exist_ok=True); viec = []
    for k in ra:
        if k["hinh"]:
            w, h, s = k["hinh"]().svg(); k["co"] = (w, h); viec.append(dict(tep=str((dich/(k["ma"]+".png")).resolve()), w=round(w), h=round(h), svg=s))
    js = """const {chromium}=require('playwright');(async()=>{const v=JSON.parse(require('fs').readFileSync(0));const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});
for(const x of v){await p.setViewportSize({width:x.w,height:x.h});await p.setContent('<body style="margin:0">'+x.svg.replace('<svg ','<svg style="display:block" '));await p.screenshot({path:x.tep})}await b.close()})()"""
    subprocess.run(["node", "-e", js], input=json.dumps(viec).encode(), check=True); return viec
if __name__ == "__main__":
    print(len(ve(nap()[0], sys.argv[1])), "hình")

"""Xuất hình vẽ lại của các câu có hình: mỗi bộ một tệp hinh-ve-lai.json. Chạy: python3 xuat_hinh.py [đường dẫn gst-learning]  (cần numpy, shapely)

Mỗi câu có `lines` (dữ kiện, mỗi dòng một ý) và `drawing` đúng khuôn StillFigure của gst-core. Tệp không chép đề và lời giải để khỏi lệch khi sửa."""
import json, sys
from pathlib import Path
from hinh_ve_lai import ve_lai
from kiem import SO_DE, nap
from mo_ta_hinh import DONG, MO_TA, NHAN
RA = Path(__file__).parent.parent.parent/"cau-hoi"/"toan-9"
def cau(k, doc):
    ma = k["ma"]; d = ve_lai(k["hinh"], MO_TA[ma], k["de"]); dat = NHAN.get(ma, {})
    for i in d["items"]:
        if i["kind"] == "polygon" and i.get("label") in dat: i["points"] = [[f"{v:g}" for v in dat[i["label"]]]]*3
    lines = DONG[ma] if ma in DONG else list(dict.fromkeys(map(str, doc(k["de"])[0])))
    return dict(cau=k["so"], ma=ma, lines=lines, drawing=d)
def main(repo):
    sys.path.insert(0, repo)
    from algorithms.solver.facts import from_text
    ra, loi, _ = nap()
    if loi: sys.exit("LỖI\n"+"\n".join(loi))
    co = [k for k in ra if k["hinh"]]
    if {k["ma"] for k in co} != set(MO_TA): sys.exit(f"Lệch lời tả: {sorted({k['ma'] for k in co} ^ set(MO_TA))}")
    for b in SO_DE:
        ks = [cau(k, from_text) for k in co if k["bo"] == b]
        for c in ks:
            if len(c["drawing"]["items"]) > 40 or len(json.dumps(c["drawing"], ensure_ascii=False).encode()) > 6000: sys.exit(f"{c['ma']}: hình quá lớn")
        dong = ",\n".join(json.dumps(c, ensure_ascii=False) for c in ks)
        (RA/f"bo-{b.lower()}"/"hinh-ve-lai.json").write_text(f'{{"boDe": {SO_DE[b]}, "cau": [\n{dong}\n]}}\n'); print(b, len(ks), "hình")
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else "/home/user/gst-learning")

"""Đếm số câu theo bài học của từng bộ đề rồi ghi vào bảng trong README. Chạy sau mỗi lần xuất: python3 cong-cu/bang_bai.py"""
import json, re, sys
from collections import Counter
from pathlib import Path
GOC = Path(__file__).parent.parent; RA = GOC/"cau-hoi"/"toan-9"
sys.path.insert(0, str(GOC/"cong-cu"/"hk"))
from thuoc_tinh import HO, BAI, CHUONG, chuong
from ho_moi import HO_MOI
def main():
    ho = {(h["kn"], h["ho"]): h["bai"] for h in [*HO.values(), *HO_MOI]}
    bo = {"901 đến 904": Counter(ho[k["Kỹ năng"], k["Họ câu"]] for k in json.loads((RA/"toan9-100-cau.json").read_text()))}
    for f in sorted(RA.glob("bo-hk*/toan9-hk*.json")):
        ks = json.loads(f.read_text()); bo[str(ks[0]["Bộ đề"])] = Counter(k["Bài"] for k in ks)
    bo = dict(sorted(bo.items()))
    ra = ["| Bài | Tên bài | "+" | ".join(bo)+" | Tổng |", "| --- | --- |"+" ---: |"*(len(bo)+1)]; ch = None
    for b in sorted(BAI):
        if chuong(b) != ch: ch = chuong(b); so = [c for c, _ in CHUONG].index(ch); ra.append(f"| | **Chương {'I II III IV V VI VII VIII IX X'.split()[so]}. {ch}** |"+" |"*(len(bo)+1))
        ra.append(f"| {b} | {BAI[b]} | "+" | ".join(str(c[b] or "") for c in bo.values())+f" | {sum(c[b] for c in bo.values())} |")
    ra.append("| | **Tổng** | "+" | ".join(str(sum(c.values())) for c in bo.values())+f" | {sum(sum(c.values()) for c in bo.values())} |")
    thieu = [b for b in BAI if not any(c[b] for c in bo.values())]
    if thieu: sys.exit(f"Bài chưa có câu nào: {thieu}")
    f = GOC/"README.md"; t, n = re.subn(r"(<!-- bang-bai -->\n).*?(<!-- /bang-bai -->)", lambda m: m[1]+"\n".join(ra)+"\n"+m[2], f.read_text(), flags=re.S)
    if n != 1: sys.exit("README thiếu dấu <!-- bang-bai -->")
    f.write_text(t); print("\n".join(ra))
if __name__ == "__main__": main()

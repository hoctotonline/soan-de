"""Kiểm lại đáp án, công thức, thuộc tính, số kiểu đề của mỗi dạng; xếp thứ tự câu và trộn phương án. Chạy: python3 kiem.py"""
import json, random, sys
from pathlib import Path
from sympy import *
import re, math
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication
sys.path.insert(0, str(Path(__file__).parent))
from khung import CAU
import hk1, hk2, hk1b, hk2b
from thuoc_tinh import HO, CHUONG, DM, tt
sys.path.append(str(Path(__file__).resolve().parents[1]))
from ho_moi import ho_cua
from kieu_de import thieu_kieu
x, y, m = symbols("x y m")
def rad(d): return d*pi/180
ENV = {**{k: v for k, v in globals().items() if not k.startswith("_")}, "rad": rad}
SO_DE = {"HK1": 911, "HK2": 912, "HK1B": 913, "HK2B": 914}  # chữ số thứ ba là học kì; thêm bộ mới vào cuối để thứ tự phương án của bộ cũ không đổi
def so(t):
    """Giá trị số của một phương án; None nếu không phải một số."""
    g = re.match(r"^\$([^$]+)\$( [^$]*)?$", t)
    if not g: return None
    s = re.sub(r"^[a-z] = ", "", g[1]).replace("{,}", ".").replace(r"\,", "").replace(r"^\circ", ""); pct = r"\%" in s; s = s.replace(r"\%", "")
    for _ in range(3):
        s = re.sub(r"\\sqrt\{([^{}]*)\}", r" sqrt(\1)", s); s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = s.replace(r"\pi", " pi")
    if re.search(r"[\\;=<>a-oq-zA-Z]", re.sub(r"sqrt|pi", "", s)): return None
    try: return float(N(parse_expr(s, transformations=standard_transformations+(implicit_multiplication,))))/(100 if pct else 1)
    except Exception: return None
_DUNG = {}
def _xep(k, r):
    """Hình 1..4, Bước 1..4 và số đếm giữ thứ tự tăng; còn lại trộn, câu "Không..." để cuối."""
    ds = [(k["dung"], "")]+k["sai"]; t = [d for d, _ in ds]
    if all(re.match(r"(Hình|Bước) \d$", d) for d in t) or all(re.fullmatch(r"\$\d+\$", d) for d in t): return sorted(ds, key=lambda d: int(re.search(r"\d+", d[0])[0]))
    dem = _DUNG.setdefault(k["bo"], dict.fromkeys("ABCD", 0)); lan = []
    for _ in range(24):  # chọn cách trộn đưa đáp án vào chữ đang ít nhất
        r.shuffle(ds); q = sorted(ds, key=lambda d: d[0].startswith(("Không", "Vô số"))); lan.append((dem["ABCD"[[d for d, _ in q].index(k["dung"])]], len(lan), q))
    return min(lan)[2]
def nap():
    loi, dem, r = [], dict(tinh=0, dieu_kien=0, doc=0), random.Random(911912)
    # web nhận câu theo đề bài, nên đề bài không được trùng cả với bộ đầu tiên (901 đến 904)
    chuan = lambda s: re.sub(r"\s+", " ", s).strip().lower()
    thay = {chuan(k["Đề bài"]) for k in json.loads((Path(__file__).resolve().parents[2]/"cau-hoi/toan-9/toan9-100-cau.json").read_text())}; thu = [c for c, _ in CHUONG]
    ra = []
    for k in CAU:
        ma = f"{k['bo']} {k['ho']}: {k['de'][:55]}"; t = [k["dung"], *(d for d, _ in k["sai"])]
        if len(set(t)) != 4: loi.append(ma+" | phương án trùng")
        if chuan(k["de"]) in thay: loi.append(ma+" | trùng đề")
        thay.add(chuan(k["de"]))
        for s in [k["de"], *t, *k["giai"]]:
            if s.count("$") % 2 or "\\\\cdot" in s: loi.append(ma+" | công thức hỏng: "+s[:40])
        if not 1 <= k["kho"] <= 5 or k["ho"] not in HO or any(p not in DM for p in k["phu"]): loi.append(ma+" | thuộc tính sai")
        if len(k["giai"]) < 2: loi.append(ma+" | lời giải một dòng, học sinh sẽ không có gợi ý")
        gs = [so(d) for d in t]
        if gs[0] is not None and any(g is not None and abs(g-gs[0]) < 1e-9 for g in gs[1:]): loi.append(ma+" | phương án sai bằng đáp án")
        if k["v"]:
            dem["tinh"] += 1; g = float(N(eval(k["v"], dict(ENV))))
            if gs[0] is None or abs(gs[0]-g) > 1e-6: loi.append(f"{ma} | đáp án {t[0]} đọc {gs[0]}, tính {g}")
        elif k["c"]:
            dem["dieu_kien"] += 1
            if not eval(k["c"], dict(ENV)): loi.append(ma+" | điều kiện kiểm không đúng")
        else: dem["doc"] += 1
        k["h"] = tt(k); ra.append(k)
    ra.sort(key=lambda k: (list(SO_DE).index(k["bo"]), thu.index(k["h"]["chuong"]), k["h"]["bai"], "BHV".index(k["muc"]), k["kho"]))
    n = {}
    for k in ra:
        n[k["bo"]] = n.get(k["bo"], 0)+1; k["so"] = n[k["bo"]]; k["ma"] = f"T9-{k['bo']}-{k['so']:03d}"; k["h"]["ho"] = ho_cua(k["ma"][3:], k["h"]["kn"], k["h"]["ho"]); k["pa"] = _xep(k, r); k["chu"] = "ABCD"[[d for d, _ in k["pa"]].index(k["dung"])]; _DUNG.setdefault(k["bo"], dict.fromkeys("ABCD", 0))[k["chu"]] += 1
    loi += thieu_kieu((k["h"]["kn"], k["h"]["ho"], k["de"]) for k in ra)
    return ra, loi, dem
if __name__ == "__main__":
    ra, loi, dem = nap(); print(len(ra), "câu", dem, *loi, sep="\n")
    from collections import Counter
    for b in SO_DE: print(b, Counter(k["chu"] for k in ra if k["bo"] == b), Counter(k["muc"] for k in ra if k["bo"] == b), Counter(k["kho"] for k in ra if k["bo"] == b))
    print("Chỉ đọc lại bằng mắt:", *[f"{k['ma']} {k['de'][:70]}" for k in ra if not (k["v"] or k["c"])], sep="\n")
    sys.exit(bool(loi))

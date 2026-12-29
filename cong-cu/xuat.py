"""Kiểm lại đáp án rồi xuất tệp Excel đúng mẫu "Nhập tệp" của trang Kho câu hỏi. Chạy: python3 xuat.py"""
import json, random, sys
from pathlib import Path
from sympy import *
import re  # sympy cũng có tên `re`, nạp lại sau nó
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
sys.path.insert(0, str(Path(__file__).parent))
from ho_moi import ho_cua
from khung import CAU
from kieu_de import thieu_kieu
import toan9_de1_de2, toan9_de3_de4
RA = Path(__file__).parent.parent / "cau-hoi" / "toan-9"
# Tên chương đang có trên Gia sư tốt, theo kỹ năng. Trùng tên thì web dùng lại chương cũ.
_CH = {"Hàm số y = ax² và phương trình bậc hai":"PARAB QUAD VIET QUAD-WORD","Căn bậc hai và căn bậc ba":"SQRT SQRT-SIMP CBRT",
 "Hệ phương trình và phương trình quy về bậc nhất":"SYS SYS-WORD EQ-RED","Bất đẳng thức và bất phương trình bậc nhất":"INEQ",
 "Hệ thức lượng trong tam giác vuông":"TRIG RTRI","Đường tròn":"CIRC ARC TANG",
 "Góc nội tiếp, tứ giác nội tiếp và đa giác đều":"ANGLE CIRC-TRI CYCLIC POLY","Hình trụ, hình nón và hình cầu":"SOLID",
 "Thống kê":"DATA FREQ GROUP","Xác suất":"PROB"}
CHUONG = {"M9-"+k: ten for ten, ks in _CH.items() for k in ks.split()}
BO_DE = {1:901, 2:902, 3:903, 4:904}
x, y, m = symbols("x y m")
def rad(d): return d*pi/180
ENV = {**{k:v for k,v in globals().items() if not k.startswith("_")}, "rad":rad}
def so(t):
    """Đọc giá trị số của một phương án; None nếu không phải một số."""
    g = re.match(r"^\$(?:m = )?(.+?)\$( [^$]*)?$", t)
    if not g: return None
    s = g.group(1).replace("{,}", ".").replace(r"\,", "").replace(r"^\circ", "")
    pct = s.endswith(r"\%"); s = s.replace(r"\%", "")
    s = re.sub(r"\\sqrt\[3\]\{([^{}]*)\}", r"cbrt(\1)", s)
    for _ in range(3):
        s = re.sub(r"\\sqrt\{([^{}]*)\}", r" sqrt(\1)", s)
        s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = s.replace(r"\pi", " pi")
    if re.search(r"[\\;x=<>]", s): return None
    try: e = parse_expr(s, transformations=standard_transformations+(implicit_multiplication,))
    except Exception: return None
    return float(N(e))/(100 if pct else 1)
loi, dem = [], dict(v=0, c=0, doc=0)
hang, thay = [], set()
rnd = random.Random(20261226)
for i, k in enumerate(CAU, 1):
    ma = f"câu {i} (đề {k['de']}): {k['de_bai'][:60]}"
    ds = [k["dung"], *k["sai"]]
    if len(set(ds)) != 4: loi.append(ma+" phương án trùng")
    if k["de_bai"] in thay and "Khẳng định nào" not in k["de_bai"]: loi.append(ma+" trùng đề bài")
    thay.add(k["de_bai"])
    for t in [k["de_bai"], *ds, *k["loi_giai"]]:
        if t.count("$") % 2: loi.append(ma+" lẻ dấu $")
    if len(k["loi_giai"]) < 2: loi.append(ma+" lời giải một dòng, học sinh sẽ không có gợi ý")
    if k["v"]:
        dem["v"] += 1; gt = float(N(eval(k["v"], dict(ENV)))); d = so(k["dung"])
        if d is None or abs(d-gt) > 1e-6: loi.append(f"{ma} đáp án {k['dung']} đọc {d}, tính {gt}")
        for w in k["sai"]:
            s = so(w)
            if s is None: loi.append(f"{ma} không đọc được {w}")
            elif abs(s-gt) < 1e-6: loi.append(f"{ma} phương án sai {w} lại đúng")
    elif k["c"]:
        dem["c"] += 1
        if not eval(k["c"], dict(ENV)): loi.append(ma+" điều kiện kiểm không đúng")
    else: dem["doc"] += 1; print("Chỉ đọc lại bằng mắt:", ma)
    rnd.shuffle(ds)
    hang.append(["", k["de_bai"], *ds, "", "", "ABCD"[ds.index(k["dung"])], k["ky_nang"], ho_cua(f"DAU-{i:03d}", k["ky_nang"], k["ho"]), "Đường tròn" if k["ho"] == "Tính số đo cung" else CHUONG[k["ky_nang"]], 1 if k["chuong"]<=5 else 2,
                 BO_DE[k["de"]], k["kho"], k["giay"], "\n\n".join(k["loi_giai"]), ""])
print(len(CAU), "câu;", dem, "; mỗi đề:", [sum(k["de"]==d for k in CAU) for d in (1,2,3,4)], "; khóa:", {c:sum(h[8]==c for h in hang) for c in "ABCD"})
loi += thieu_kieu((h[9], h[10], h[1]) for h in hang)
if loi: print("LỖI", *loi, sep="\n"); sys.exit(1)
COT = ["Mã câu","Đề bài",*["Đáp án "+c for c in "ABCDEF"],"Đáp án đúng","Kỹ năng","Họ câu","Chương","Học kì","Bộ đề","Độ khó","Thời gian (giây)","Lời giải","Mẹo tính"]
wb = Workbook(); ws = wb.active; ws.title = "Câu hỏi"; ws.append(COT)
for h in hang: ws.append([str(v) if v != "" else None for v in h])
for c, w in zip("ABCDEFGHIJKLMNOPQR", [10,60,22,22,22,22,10,10,13,18,34,40,9,9,9,14,70,14]): ws.column_dimensions[c].width = w
for r in ws.iter_rows():
    for c in r: c.alignment = Alignment(wrap_text=True, vertical="top"); c.font = Font(bold=c.row==1)
ws.freeze_panes = "A2"
RA.mkdir(parents=True, exist_ok=True); wb.save(RA/"toan9-100-cau.xlsx")
(RA/"toan9-100-cau.json").write_text(json.dumps([dict(zip(COT,h)) for h in hang], ensure_ascii=False, indent=1)+"\n")

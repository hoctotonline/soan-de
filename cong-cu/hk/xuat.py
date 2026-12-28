"""Xuất hai bộ đề học kì: PDF để in, tệp nhập web, bảng thuộc tính. Chạy: python3 xuat.py  (cần Node, Playwright, pandoc; `npm ci` một lần)"""
import hashlib, html, json, re, subprocess, sys
from collections import Counter
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from kiem import nap, SO_DE
from thuoc_tinh import HO, DM, MUC, NL, DANG, CHUONG, BAI
from xem import ve
DAY = Path(__file__).parent; RA = DAY.parent.parent/"cau-hoi"/"toan-9"
TEN = {"HK1": "Bộ đề 100 câu Toán 9, học kì I", "HK2": "Bộ đề 100 câu Toán 9, học kì II", "HK1B": "Bộ đề 100 câu Toán 9, học kì I, bộ thứ hai", "HK2B": "Bộ đề 100 câu Toán 9, học kì II, bộ thứ hai"}
PHAM_VI = {b: "Chương I đến V, sách Kết nối tri thức" if b[2] == "1" else "Chương VI đến X, sách Kết nối tri thức" for b in SO_DE}
CSS = """@page{size:A4;margin:15mm 14mm 16mm}body{font:12pt/1.45 'Liberation Serif',serif;margin:0;color:#111}h1{font-size:17pt;text-align:center;margin:0}
.p{text-align:center;margin:2pt 0 12pt;color:#333}h2{font-size:12.5pt;margin:14pt 0 4pt;border-bottom:1px solid #555;padding-bottom:2pt;break-after:avoid}
.c{break-inside:avoid;margin:0 0 9pt}.c>img{display:block;margin:5pt auto}.a{display:grid;gap:2pt 10pt;margin:2pt 0 0 14pt}
.g{margin:0 0 8pt;break-inside:avoid}.g div{margin-left:14pt}.e{color:#555;font-size:10.5pt}table{border-collapse:collapse;width:100%;margin:4pt 0 12pt}td{border:1px solid #777;text-align:center;padding:2pt;font-size:11pt}"""
def cong_thuc(ds):
    """Đổi từng công thức LaTeX sang HTML bằng KaTeX."""
    js = "const k=require('katex');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(s=>k.renderToString(s,{throwOnError:true,strict:'error'}))))"
    return dict(zip(ds, json.loads(subprocess.run(["node", "-e", js], input=json.dumps(ds), text=True, capture_output=True, check=True, cwd=DAY).stdout)))
def tach(t): return re.split(r"\$([^$]+)\$", t)
def dai(t): return len(re.sub(r"\\[a-z]+|[{}\\$]", "", t))
def trang(k, KT, hinh):
    f = lambda t: "".join(KT[x] if i % 2 else html.escape(x, quote=False).replace("&lt;br&gt;", "<br>") for i, x in enumerate(tach(t)))
    n = max(dai(d) for d, _ in k["pa"]); cot = 4 if n <= 14 else 2 if n <= 40 else 1
    img = ""
    if k["hinh"]: w, h = k["co"]; z = min(1, 560/w, 260/h); img = f'<img src="{(hinh/(k["ma"]+".png")).as_uri()}" width="{w*z:.0f}">'
    de = f'<div class="c"><b>Câu {k["so"]}.</b> {f(k["de"])}{img}<div class="a" style="grid-template-columns:repeat({cot},1fr)">'+"".join(f'<div><b>{c}.</b> {f(d)}</div>' for c, (d, _) in zip("ABCD", k["pa"]))+"</div></div>"
    giai = f'<div class="g"><b>Câu {k["so"]}. Chọn {k["chu"]}.</b> <span class="e">{MUC[k["muc"]]}, bài {k["h"]["bai"]}</span>'+"".join(f"<div>{f(b)}</div>" for b in k["giai"])+"</div>"
    return de, giai
def pdf(ds):
    js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const [h,p] of JSON.parse(require('fs').readFileSync(0))){const g=await b.newPage();await g.goto('file://'+h,{waitUntil:'networkidle'});
await g.pdf({path:p,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span>/<span class="totalPages"></span></div>'})}await b.close()})()"""
    subprocess.run(["node", "-e", js], input=json.dumps(ds), text=True, check=True)
def docx(ks, hinh, tep):
    """Đề Word cho trang Nhập đề: công thức là công thức Word, hình nằm ngay dưới lời đề, đáp án và lời giải dưới từng câu."""
    def dong(t): return [x for i, s in enumerate(tach(t)) if s for x in [{"t": "Math", "c": [{"t": "InlineMath"}, s]} if i % 2 else {"t": "Str", "c": s}]]
    P = lambda *x: {"t": "Para", "c": list(x)}; khoi = []
    for k in ks:
        d, *them = k["de"].split("<br>"); khoi.append(P({"t": "Strong", "c": [{"t": "Str", "c": f"Câu {k['so']}."}]}, {"t": "Str", "c": " "}, *dong(d))); khoi += [P(*dong(t)) for t in them]
        w = min(k["co"][0], 560, 300*k["co"][0]/k["co"][1])
        khoi.append(P({"t": "Image", "c": [["", [], [["width", f"{w/96:.2f}in"]]], [], [str(hinh/(k["ma"]+".png")), ""]]}))
        khoi += [P({"t": "Str", "c": f"{c}. "}, *dong(x)) for c, (x, _) in zip("ABCD", k["pa"])]
        khoi.append(P({"t": "Str", "c": f"Đáp án: {k['chu']}"})); khoi.append(P({"t": "Str", "c": "Lời giải:"})); khoi += [P(*dong(b)) for b in k["giai"]]
    subprocess.run(["pandoc", "-f", "json", "-o", str(tep)], input=json.dumps({**json.loads(subprocess.run(["pandoc", "-t", "json"], input="", text=True, capture_output=True).stdout), "blocks": khoi}), text=True, check=True)
def bang(ws, cot, hang, rong):
    ws.append(cot); [ws.append([v if v != "" else None for v in h]) for h in hang]
    for i, w in enumerate(rong): ws.column_dimensions[get_column_letter(i+1)].width = w
    for r in ws.iter_rows():
        for c in r: c.alignment = Alignment(wrap_text=True, vertical="top"); c.font = Font(bold=c.row == 1)
    for c in ws[1]: c.fill = PatternFill("solid", fgColor="DDE8F4")
    ws.freeze_panes = "A2"
COT = ["Mã câu","Đề bài",*["Đáp án "+c for c in "ABCDEF"],"Đáp án đúng","Kỹ năng","Họ câu","Chương","Học kì","Bộ đề","Độ khó","Thời gian (giây)","Lời giải","Mẹo tính",*["Lỗi khi chọn "+c for c in "ABCD"]]
RONG = [10,60,22,22,22,22,8,8,10,16,34,40,8,8,8,12,70,12,30,30,30,30]
def dong_web(k, de=None, pa=None):
    h = k["h"]; return ["", de or k["de"].replace("<br>", "\n"), *(pa or [d for d, _ in k["pa"]]), "", "", k["chu"], h["kn"], h["ho"], h["chuong"], k["bo"][2], str(SO_DE[k["bo"]]), str(k["kho"]), str(k["giay"]), "\n\n".join(k["giai"]), "", *(loi for _, loi in k["pa"])]
def web(tep, hang):
    wb = Workbook(); wb.active.title = "Câu hỏi"; bang(wb.active, COT, hang, RONG); wb.save(tep)
def doc_lai(tep, repo):
    """Đọc lại tệp Word bằng chính bộ đọc đề của gst-learning."""
    js = """import sys,json;sys.path.insert(0,sys.argv[1])
from adapters.documents.docx import read_docx
from features.ingest.stages import lines_for
from algorithms.ingest import segment,drop_page_lines
ps=read_docx(open(sys.argv[2],'rb').read(),50_000_000)
ls,_=drop_page_lines([l for p in ps for l in p.lines if l.text.strip()]);s=segment(ls)
print(json.dumps([dict(so=i.ordinal,de=i.stem,pa=[t for _,t in i.choices],khoa=list(i.keys),giai=i.solution) for i in s.items]))""".replace("from features.ingest.stages import lines_for\n", "")
    return json.loads(subprocess.run([sys.executable, "-c", js, str(repo), str(tep)], text=True, capture_output=True, check=True).stdout)
def main(repo):
    ra, loi, dem = nap()
    if loi: sys.exit("LỖI\n"+"\n".join(loi))
    RA.mkdir(parents=True, exist_ok=True); hinh = (RA/"hinh").resolve(); ve(ra, hinh)
    for k in ra: k["dau"] = hashlib.sha256((hinh/(k["ma"]+".png")).read_bytes()).hexdigest()[:12] if k["hinh"] else ""
    KT = cong_thuc(sorted({x for k in ra for t in [k["de"], *(d for d, _ in k["pa"]), *k["giai"]] for x in tach(t)[1::2]})); viec = []
    tam = DAY/"node_modules"/".tam"; tam.mkdir(exist_ok=True); dau = f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="{(DAY/"node_modules/katex/dist/katex.min.css").as_uri()}"><style>{CSS}</style>'
    for b in SO_DE:
        ks = [k for k in ra if k["bo"] == b]; thu = RA/f"bo-{b.lower()}"; thu.mkdir(exist_ok=True); de = f"<h1>{TEN[b]}</h1><p class=p>{PHAM_VI[b]}. Mỗi câu chọn một đáp án.</p>"; gi = f"<h1>Đáp án và lời giải</h1><p class=p>{TEN[b]}</p><table>"
        for i in range(0, 100, 20): gi += "<tr>"+"".join(f"<td>{k['so']}<br><b>{k['chu']}</b></td>" for k in ks[i:i+20])+"</tr>"
        gi += "</table>"; ch = None
        for k in ks:
            d, g = trang(k, KT, hinh); c = k["h"]["chuong"]
            if c != ch: de += f"<h2>{c}</h2>"; gi += f"<h2>{c}</h2>"; ch = c
            de += d; gi += g
        for ten, noi in (("de", de), ("loi-giai", gi)): (tam/f"{b}-{ten}.html").write_text(dau+noi); viec.append([str(tam/f"{b}-{ten}.html"), str(thu/f"toan9-{b.lower()}-{ten}.pdf")])
        co = [k for k in ks if k["hinh"]]; web(thu/"nhap-1-cau-khong-hinh.xlsx", [dong_web(k) for k in ks if not k["hinh"]]); docx(co, hinh, thu/"nhap-2-cau-co-hinh.docx")
        doc = doc_lai(thu/"nhap-2-cau-co-hinh.docx", repo); sai = []
        if [int(d["so"]) for d in doc] != [k["so"] for k in co]: sai.append("thiếu hoặc lệch câu")
        for k, d in zip(co, doc):
            if d["khoa"] != [k["chu"]] or len(d["pa"]) != 4 or d["de"].count(f"⟦hình:{k['dau']}⟧") != 1 or not d["giai"] or "⟦công" in json.dumps(d, ensure_ascii=False): sai.append(f"{k['ma']}: {d}")
        cong_thuc([x for d in doc for t in [d["de"], *d["pa"], d["giai"]] for x in tach(t)[1::2]]); print(b, "bộ đọc đề của web nhận", len(doc), "câu có hình,", len(sai), "câu lỗi", *sai[:3])
        web(thu/"nhap-3-bo-sung-cho-cau-co-hinh.xlsx", [dong_web(k, d["de"], d["pa"]) for k, d in zip(co, doc)])
        k0 = ["Mã","Câu","Bộ đề","Học kì","Chương","Bài","Tên bài","Yêu cầu cần đạt","Mã kỹ năng chính","Kỹ năng chính","Kỹ năng phụ","Kỹ năng cần có trước","Họ câu","Mức độ","Độ khó (1-5)","Thời gian (giây)","Năng lực","Dạng câu gốc trong đề thật","Có hình","Mã hình","Đáp án đúng",*[f"Lỗi khi chọn {c}" for c in "ABCD"],"Đề bài"]
        hang = []
        for k in ks:
            h = k["h"]; k["tt"] = dict(zip(k0, [k["ma"], k["so"], SO_DE[b], int(b[2]), h["chuong"], h["bai"], h["ten_bai"], h["yccd"], h["kn"], h["ten_kn"], ", ".join(k["phu"]), ", ".join(h["tien_de"]), h["ho"], MUC[k["muc"]], k["kho"], k["giay"], NL[k["nl"]], DANG[k["dang"]], "Có" if k["hinh"] else "Không", k["dau"], k["chu"], *(e for _, e in k["pa"]), k["de"].replace("<br>", "\n")])); hang.append(list(k["tt"].values()))
        wb = Workbook(); wb.active.title = "Thuộc tính câu"; bang(wb.active, k0, hang, [13,6,7,7,30,6,34,44,15,26,14,16,34,11,8,9,20,16,8,15,8,30,30,30,30,60]); wb.active.auto_filter.ref = wb.active.dimensions
        mt = wb.create_sheet("Ma trận"); dong = []
        for c, _ in CHUONG:
            m = [k for k in ks if k["h"]["chuong"] == c]
            if m: n = Counter(k["muc"] for k in m); g = Counter(k["dang"] for k in m); dong.append([c, *(n[x] for x in "BHV"), len(m), *(g[x] for x in DANG), sum(1 for k in m if k["hinh"])])
        dong.append(["Tổng", *(sum(d[i] for d in dong) for i in range(1, 10))]); bang(mt, ["Chương", *MUC.values(), "Số câu", *DANG.values(), "Câu có hình"], dong, [46]+[12]*9)
        wb.save(thu/f"thuoc-tinh-{b.lower()}.xlsx"); print(*dong, sep="\n")
        (thu/f"toan9-{b.lower()}.json").write_text(json.dumps([k["tt"] | dict(phuongAn=[d for d, _ in k["pa"]], loiGiai=k["giai"]) for k in ks], ensure_ascii=False, indent=1)+"\n")
    pdf(viec); print("Kiểm:", dem, "; công thức:", len(KT))
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else "/home/user/gst-learning")

"""Đóng gói câu có hình của bốn bộ 911 đến 914, mỗi bộ một tệp .zip để chọn ở Kho câu hỏi, thẻ Nhập tệp.

    python3 cong-cu/goi_cau_co_hinh.py <thư mục ra>

Trong mỗi tệp: bảng câu (từ nhap-3), ảnh, hinh-ve-lai.json. Đề và phương án lấy lại đúng chữ của tệp nguồn, vì bản
trong nhap-3 viết công thức theo cách trang quản trị đọc từ Word. Đóng xong thì đọc lại từ chính tệp .zip rồi so với nguồn.
"""
import hashlib, io, json, re, sys, zipfile
from pathlib import Path

import openpyxl

GOC = Path(__file__).resolve().parent.parent / "cau-hoi/toan-9"
BO = [("hk1b", 913), ("hk2b", 914), ("hk1", 911), ("hk2", 912)]  # ít câu trước
DAU = re.compile(r"⟦hình:([^⟧]*)⟧")
ma_anh = lambda b: hashlib.sha256(b).hexdigest()[:12]


def trang(tep):
    """Trang câu hỏi, cột của từng tên, số dòng tên cột."""
    wb = openpyxl.load_workbook(tep)
    ws = wb.worksheets[0]
    dau = next(r for r in ws.iter_rows() if any(str(c.value or "").startswith("Đề bài") for c in r))
    return wb, ws, {re.sub(r"\s*\*$", "", str(c.value or "")).strip(): c.column for c in dau}, dau[0].row


def cua_nguon(q, anh):
    return {"Đề bài": f'{q["Đề bài"]} ⟦hình:{anh}⟧', **{f"Đáp án {'ABCDEF'[i]}": v for i, v in enumerate(q["phuongAn"])}}


def dong_goi(bo, so, ra):
    d = GOC / f"bo-{bo}"
    nguon = json.loads((d / f"toan9-{bo}.json").read_text("utf8"))
    nguon = nguon if isinstance(nguon, list) else nguon.get("cau") or nguon["questions"]
    cau = {}
    for q in nguon:
        if q["Có hình"] != "Không":
            q["anh"] = (GOC / "hinh" / f'{q["Mã"]}.png').read_bytes()
            cau[ma_anh(q["anh"])] = q
    wb, ws, cot, dau = trang(d / "nhap-3-bo-sung-cho-cau-co-hinh.xlsx")
    for r in range(dau + 1, ws.max_row + 1):
        de = ws.cell(r, cot["Đề bài"]).value
        if de:
            anh = DAU.findall(de)[0]
            for ten, chu in cua_nguon(cau[anh], anh).items():
                ws.cell(r, cot[ten]).value = chu
    bang = io.BytesIO()
    wb.save(bang)
    tep = ra / f"bo-{so}-{len(cau)}-cau-co-hinh.zip"
    with zipfile.ZipFile(tep, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"bo-{so}.xlsx", bang.getvalue())
        z.write(d / "hinh-ve-lai.json", "hinh-ve-lai.json")
        for q in cau.values():
            z.writestr(f'hinh/{q["Mã"]}.png', q["anh"])
    return tep, cau


def kiem(tep, so, cau):
    """Số câu và những chỗ tệp .zip khác nguồn."""
    z, sai, thay = zipfile.ZipFile(tep), [], set()
    anh = {ma_anh(z.read(n)): Path(n).stem for n in z.namelist() if n.endswith(".png")}
    ve = {c["ma"] for c in json.loads(z.read("hinh-ve-lai.json"))["cau"]}
    _, ws, cot, dau = trang(io.BytesIO(z.read(f"bo-{so}.xlsx")))
    for dong in ws.iter_rows(min_row=dau + 1, values_only=True):
        r = {ten: dong[c - 1] for ten, c in cot.items()}
        if not r["Đề bài"]:
            continue
        a = DAU.findall(r["Đề bài"])
        q = cau[a[0]]
        dung = {**cua_nguon(q, a[0]), "Đáp án đúng": q["Đáp án đúng"], "Lời giải": "\n\n".join(q["loiGiai"]), "Kỹ năng": q["Mã kỹ năng chính"], "Họ câu": q["Họ câu"], "Bộ đề": str(so)}
        dung.update({f"Lỗi khi chọn {c}": q[f"Lỗi khi chọn {c}"] for c in "ABCD"})
        sai += [f'{q["Mã"]}: {ten}' for ten, chu in dung.items() if str(r[ten] or "") != str(chu or "")]
        if len(a) != 1 or anh.get(a[0]) != q["Mã"] or q["Mã"] not in ve:
            sai.append(f'{q["Mã"]}: ảnh hoặc hình vẽ lại')
        thay.add(q["Mã"])
    if not thay == ve == set(anh.values()) == {q["Mã"] for q in cau.values()}:
        sai.append(f"bộ {so}: số câu, ảnh và hình vẽ lại không bằng nhau")
    return len(thay), sai


if __name__ == "__main__":
    ra = Path(sys.argv[1])
    ra.mkdir(parents=True, exist_ok=True)
    tong, hong = 0, []
    for bo, so in BO:
        tep, cau = dong_goi(bo, so, ra)
        n, sai = kiem(tep, so, cau)
        tong, hong = tong + n, hong + sai
        print(f"{tep.name}: {n} câu, {n} ảnh, {n} hình vẽ lại, {tep.stat().st_size // 1024} KB")
    print(f"Tổng {tong} câu. " + (f"SAI {len(hong)} chỗ: " + "; ".join(hong[:20]) if hong else "Khớp nguồn hết."))
    sys.exit(bool(hong))

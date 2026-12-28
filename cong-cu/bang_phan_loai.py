"""Ghi cau-hoi/toan-9/phan-loai-cau-co-hinh.md: kỹ năng, họ, độ khó và thời gian của từng câu có hình, để chọn khi phân loại trên web."""
import json
from pathlib import Path

import openpyxl

GOC = Path(__file__).resolve().parents[1] / "cau-hoi" / "toan-9"
BO = [("hk1", 911), ("hk1b", 913), ("hk2", 912), ("hk2b", 914)]


def ho_trong_excel(tep):
    dau, *hang = openpyxl.load_workbook(tep, read_only=True).worksheets[0].iter_rows(values_only=True)
    return {h[dau.index("Họ câu")] for h in hang if h[0] or h[1]}


da_co = ho_trong_excel(GOC / "toan9-100-cau.xlsx")
for bo, _ in BO:
    da_co |= ho_trong_excel(GOC / f"bo-{bo}" / "nhap-1-cau-khong-hinh.xlsx")

ra = [
    "# Phân loại các câu có hình", "",
    "Bảng tra cứu. Nhập bằng tệp .zip theo [huong-dan-nhap-kho.md](huong-dan-nhap-kho.md) thì không phải phân loại bằng tay. Số câu là số in trong `.docx` và trong PDF của bộ.",
    "Cột Họ câu ghi **(tạo mới)** ở câu đầu tiên dùng một họ mà các tệp Excel chưa tạo; các câu sau chọn lại đúng họ đó.",
    "Tệp này do `cong-cu/bang_phan_loai.py` ghi ra, đừng sửa tay.",
]
du_lieu = {bo: json.loads((GOC / f"bo-{bo}" / f"toan9-{bo}.json").read_text()) for bo, _ in BO}
ten = {c["Mã kỹ năng chính"]: c["Kỹ năng chính"] for cau in du_lieu.values() for c in cau}
tong = moi = 0
for bo, ma in BO:
    cau = [c for c in du_lieu[bo] if c["Có hình"] == "Có"]
    ra += ["", f"## Bộ {ma}, `bo-{bo}/nhap-2-cau-co-hinh.docx`, {len(cau)} câu", "",
           "| Câu | Đáp án | Kỹ năng chính | Kỹ năng phụ | Họ câu | Độ khó | Giây |", "| ---: | --- | --- | --- | --- | ---: | ---: |"]
    for c in cau:
        ho = c["Họ câu"]
        phu = "; ".join(ten[m] for m in c["Kỹ năng phụ"].split(", ") if m)
        if ho not in da_co:
            da_co.add(ho)
            moi += 1
            ho += " **(tạo mới)**"
        tong += 1
        ra.append(f"| {c['Câu']} | {c['Đáp án đúng']} | {c['Kỹ năng chính']} | {phu or 'không'} | {ho} | {c['Độ khó (1-5)']} | {c['Thời gian (giây)']} |")
(GOC / "phan-loai-cau-co-hinh.md").write_text("\n".join(ra) + "\n")
print(tong, "câu có hình;", moi, "họ phải tạo mới")

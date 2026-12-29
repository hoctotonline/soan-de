"""Đếm kiểu đề của từng dạng (họ câu), để không soạn ra những câu chỉ khác nhau con số.

Kiểu đề là đề bài sau khi bỏ mọi con số, dấu cộng trừ và hệ số. Hai câu ra cùng một kiểu là một câu đổi số.
`thieu_kieu` được `hk/kiem.py` và `xuat.py` gọi; thiếu thì hai chương trình đó báo lỗi và dừng.
Xem một dạng đang có những kiểu nào trước khi soạn thêm: python3 cong-cu/kieu_de.py "tên dạng"
Không ghi tên dạng thì in bảng đếm của mọi dạng, dạng ít kiểu nằm trên."""
import json, re, sys
from pathlib import Path
_SO = re.compile(r"\d+(?:(?:[.,]|\{,\})\d+)*")
def kieu(de):
    s = _SO.sub("#", de.lower().replace("−", "-").replace(r"\dfrac", r"\frac").replace(r"\,", ""))
    s = re.sub(r"(?<![\w#}])\\frac\{#\}\{#\}", "#", s)
    s = s.replace("^{#}", "^#")
    s = re.sub(r"\s*[-+]\s*", "+", re.sub(r"\s+", " ", s))
    s = re.sub(r"(^|[^\w#)}])\+(?=[#a-z\\(])", r"\1", s)
    return re.sub(r"\s+", "", re.sub(r"#(?=[a-z(\\])", "", s))
def can(n):
    """Số kiểu đề ít nhất của một dạng có n câu."""
    return 1 if n < 4 else 2 if n < 6 else 3
def gom(cau):
    """{(kỹ năng, họ câu): {kiểu: [đề, ...]}} từ danh sách (kỹ năng, họ câu, đề)."""
    ra = {}
    for kn, ho, de in cau: ra.setdefault((kn, ho), {}).setdefault(kieu(de), []).append(de)
    return ra
def thieu_kieu(cau):
    loi = []
    for (kn, ho), ks in gom(cau).items():
        n = sum(map(len, ks.values()))
        if len(ks) < can(n): loi.append(f"{kn} | {ho} | {n} câu mà chỉ có {len(ks)} kiểu đề, cần ít nhất {can(n)}: các câu chỉ khác con số. Soạn thêm câu hỏi ngược hoặc bài thực tế")
    return loi
def _da_soan():
    goc = Path(__file__).resolve().parents[1]/"cau-hoi/toan-9"
    for t in sorted(goc.glob("**/toan9-*.json")):
        for k in json.loads(t.read_text()):
            yield k.get("Mã kỹ năng chính") or k["Kỹ năng"], k["Họ câu"], k["Đề bài"]
if __name__ == "__main__":
    g = gom(_da_soan()); tim = " ".join(sys.argv[1:]).lower()
    if tim:
        for (kn, ho), ks in g.items():
            if tim in ho.lower(): print(f"\n{kn} | {ho}: {len(ks)} kiểu", *[f"  {len(v)} câu: {v[0]}" for v in ks.values()], sep="\n")
    else:
        for (kn, ho), ks in sorted(g.items(), key=lambda t: len(t[1])): print(f"{len(ks):3} kiểu / {sum(map(len, ks.values())):3} câu  {kn} | {ho}")

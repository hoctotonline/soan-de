"""Xuất lại mọi tệp sau khi chỉ sửa lời giải, giữ nguyên hình. Chạy: python3 cong-cu/xuat_lai.py ../gst-learning

Kiểm trước, xuất sau, rồi so với bản đã commit: đề, phương án, đáp án, thuộc tính phải y nguyên. Chỉ in tóm tắt, nhật ký đầy đủ ở cong-cu/hk/node_modules/xuat-lai.log.
Máy không có Chromium thì thêm --khong-pdf: tệp nhập web vẫn đủ, chỉ các tệp PDF giữ bản cũ.
Máy không có pandoc thì thêm --khong-word: chỉ lấy các tệp PDF lời giải, tệp Word và Excel giữ bản đã commit.
Sửa đề, phương án hoặc hình thì chạy theo README, không dùng tệp này."""
import json, subprocess, sys
from pathlib import Path
GOC = Path(__file__).resolve().parent.parent; HK = GOC/"cong-cu"/"hk"; TOAN = "cau-hoi/toan-9"
NHAT_KY = HK/"node_modules"/"xuat-lai.log"
# vẽ lại ở máy khác phông thì ảnh đổi, dấu ⟦hình⟧ không còn khớp câu đã nhập, nên chỉ lấy khổ hình
GIU_HINH = """import sys, xuat
def khong_ve(ra, _):
    for k in ra:
        if k["hinh"]: k["co"] = k["hinh"]().svg()[:2]
xuat.ve = khong_ve
if "--khong-pdf" in sys.argv: xuat.pdf = lambda ds: None
if "--khong-word" in sys.argv: xuat.docx = lambda *a: None
xuat.main(sys.argv[1])"""
def git(*a): return subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=GOC, capture_output=True, check=True).stdout.decode()
def chay(ten, lenh, cho):
    k = subprocess.run(lenh, cwd=cho, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    with NHAT_KY.open("a") as f: f.write(f"== {ten}\n{k.stdout}\n")
    print(("ĐẠT" if not k.returncode else "HỎNG"), ten)
    if k.returncode: sys.exit("\n".join(k.stdout.splitlines()[-15:]))
def so_sanh(tep):
    """Số câu và số lời giải đã đổi; dừng nếu có gì khác ngoài lời giải."""
    cu, moi = json.loads(git("show", f"HEAD:{tep}")), json.loads((GOC/tep).read_text())
    gi = "loiGiai" if "loiGiai" in moi[0] else "Lời giải"
    bo = lambda ks: [{c: v for c, v in k.items() if c != gi} for k in ks]
    if bo(cu) != bo(moi): sys.exit(f"HỎNG {tep}: có chỗ khác ngoài lời giải")
    ngan = [i for i, k in enumerate(moi, 1) if len(k[gi] if isinstance(k[gi], list) else k[gi].split("\n\n")) < 2]
    if ngan: sys.exit(f"HỎNG {tep}: lời giải một dòng ở câu {ngan}")
    return len(moi), sum(a[gi] != b[gi] for a, b in zip(cu, moi))
def main(learning, *bo):
    NHAT_KY.parent.mkdir(exist_ok=True); NHAT_KY.write_text(""); py = sys.executable
    chay("kiểm 400 câu của bốn bộ học kì", [py, "kiem.py"], HK)
    chay("xuất bốn bộ học kì, đọc thử tệp Word", [py, "-c", GIU_HINH, str(Path(learning).resolve()), *bo], HK)
    if NHAT_KY.read_text().count("câu có hình, 0 câu lỗi") != 4: sys.exit("HỎNG: bộ đọc đề báo câu lỗi, xem nhật ký")
    chay("kiểm và xuất 100 câu đầu", [py, "cong-cu/xuat.py"], GOC)
    chay("bảng bài học", [py, "cong-cu/bang_bai.py"], GOC); chay("bảng phân loại", [py, "cong-cu/bang_phan_loai.py"], GOC)
    for t in [f"{TOAN}/toan9-100-cau.json", *(f"{TOAN}/{d.name}/toan9-{d.name[3:]}.json" for d in sorted((GOC/TOAN).glob("bo-hk*")))]:
        n, doi = so_sanh(t); print(f"ĐẠT {t}: {n} câu, đổi {doi} lời giải, phần khác y nguyên")
    # các tệp không chứa lời giải: nội dung như cũ, trả về bản đã commit để lần sửa chỉ còn tệp thật sự đổi
    git("checkout", "--", *(t for t in git("ls-files", TOAN).splitlines() if t.endswith("-de.pdf") or "/thuoc-tinh-" in t or ("--khong-word" in bo and not t.endswith("-loi-giai.pdf"))))
    print("Tệp đã đổi:", *git("status", "--short").splitlines(), sep="\n")
if __name__ == "__main__":
    if len(sys.argv) < 2 or set(sys.argv[2:]) - {"--khong-pdf", "--khong-word"}: sys.exit(__doc__)
    main(*sys.argv[1:])

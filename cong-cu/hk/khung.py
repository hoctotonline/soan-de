"""Khung khai báo câu hỏi có thuộc tính.
q(họ, mức, độ khó, giây, đề, đáp án đúng, [(đáp án sai, lỗi dẫn tới nó)] * 3, [bước giải], v=, c=, hinh=, nl=, dang=, phu=)
v: phép tính lại đáp số. c: điều kiện phải đúng. hinh: hàm trả về hình. nl: năng lực. dang: dạng thức gốc trong đề thật.
bai, yc: bài học và yêu cầu cần đạt, khi khác với mặc định của họ câu.
Các câu cùng một họ phải khác cách hỏi, không chỉ khác con số: xem mục "Mỗi dạng phải có nhiều kiểu đề" ở README. kiem.py đếm và chặn."""
CAU = []
_BO = [None]
def bo(ten): _BO[0] = ten
def q(ho, muc, kho, giay, de, dung, sai, giai, v=None, c=None, hinh=None, nl="TD", dang="TN", phu=(), bai=None, yc=None):
    assert muc in "BHV" and nl in ("TD", "GQ", "MH", "CC") and dang in ("TN", "DS", "TLN", "TL") and len(sai) == 3, de
    CAU.append(dict(bo=_BO[0], ho=ho, muc=muc, kho=kho, giay=giay, de=de, dung=dung, sai=sai, giai=giai, v=v, c=c, hinh=hinh, nl=nl, dang=dang, phu=list(phu), bai=bai, yc=yc))

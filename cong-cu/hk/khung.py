"""Khung khai báo câu hỏi có thuộc tính.
q(họ, mức, độ khó, giây, đề, đáp án đúng, [(đáp án sai, lỗi dẫn tới nó)] * 3, [bước giải], v=, c=, hinh=, nl=, dang=, phu=)
v: phép tính lại đáp số. c: điều kiện phải đúng. hinh: hàm trả về hình. nl: năng lực. dang: dạng thức gốc trong đề thật."""
CAU = []
_BO = [None]
def bo(ten): _BO[0] = ten
def q(ho, muc, kho, giay, de, dung, sai, giai, v=None, c=None, hinh=None, nl="TD", dang="TN", phu=()):
    assert muc in "BHV" and nl in ("TD", "GQ", "MH", "CC") and dang in ("TN", "DS", "TLN", "TL") and len(sai) == 3, de
    CAU.append(dict(bo=_BO[0], ho=ho, muc=muc, kho=kho, giay=giay, de=de, dung=dung, sai=sai, giai=giai, v=v, c=c, hinh=hinh, nl=nl, dang=dang, phu=list(phu)))

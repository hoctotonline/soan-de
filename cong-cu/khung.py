"""Khung khai báo câu hỏi. `v` là phép tính lại đáp số, `c` là điều kiện phải đúng.
Các câu cùng một họ phải khác cách hỏi, không chỉ khác con số: xem mục "Mỗi dạng phải có nhiều kiểu đề" ở README. xuat.py đếm và chặn."""
CAU = []
def q(de, chuong, ky_nang, ho, kho, giay, de_bai, dung, sai, loi_giai, v=None, c=None):
    CAU.append(dict(de=de, chuong=chuong, ky_nang=ky_nang, ho=ho, kho=kho, giay=giay, de_bai=de_bai,
                    dung=dung, sai=sai, loi_giai=loi_giai, v=v, c=c))

"""Bài học trong sách và yêu cầu cần đạt của từng họ câu. Yêu cầu cần đạt viết gọn theo Chương trình môn Toán (Thông tư 32/2018/TT-BGDĐT)."""
import json
from pathlib import Path
DM = json.loads((Path(__file__).parent/"danh-muc.json").read_text())
CHUONG = [("Hệ phương trình và phương trình quy về bậc nhất","SYS SYS-WORD EQ-RED"),("Bất đẳng thức và bất phương trình bậc nhất","INEQ"),
 ("Căn bậc hai và căn bậc ba","SQRT SQRT-SIMP CBRT"),("Hệ thức lượng trong tam giác vuông","TRIG RTRI"),("Đường tròn","CIRC ARC TANG"),
 ("Hàm số y = ax² và phương trình bậc hai","PARAB QUAD VIET QUAD-WORD"),("Thống kê","DATA FREQ GROUP"),("Xác suất","PROB"),
 ("Góc nội tiếp, tứ giác nội tiếp và đa giác đều","ANGLE CIRC-TRI CYCLIC POLY"),("Hình trụ, hình nón và hình cầu","SOLID")]
BAI = {1:"Khái niệm phương trình và hệ hai phương trình bậc nhất hai ẩn",2:"Giải hệ hai phương trình bậc nhất hai ẩn",3:"Giải bài toán bằng cách lập hệ phương trình",4:"Phương trình quy về phương trình bậc nhất một ẩn",5:"Bất đẳng thức và tính chất",6:"Bất phương trình bậc nhất một ẩn",7:"Căn bậc hai và căn thức bậc hai",8:"Khai căn bậc hai với phép nhân và phép chia",9:"Biến đổi đơn giản và rút gọn biểu thức chứa căn thức bậc hai",10:"Căn bậc ba và căn thức bậc ba",11:"Tỉ số lượng giác của góc nhọn",12:"Một số hệ thức giữa cạnh, góc trong tam giác vuông và ứng dụng",13:"Mở đầu về đường tròn",14:"Cung và dây của một đường tròn",15:"Độ dài của cung tròn. Diện tích hình quạt tròn và hình vành khuyên",16:"Vị trí tương đối của đường thẳng và đường tròn",17:"Vị trí tương đối của hai đường tròn",18:"Hàm số y = ax² (a ≠ 0)",19:"Phương trình bậc hai một ẩn",20:"Định lí Viète và ứng dụng",21:"Giải bài toán bằng cách lập phương trình",22:"Bảng tần số và biểu đồ tần số",23:"Bảng tần số tương đối và biểu đồ tần số tương đối",24:"Bảng tần số, tần số tương đối ghép nhóm và biểu đồ",25:"Phép thử ngẫu nhiên và không gian mẫu",26:"Xác suất của biến cố liên quan tới phép thử",27:"Góc nội tiếp",28:"Đường tròn ngoại tiếp và đường tròn nội tiếp của một tam giác",29:"Tứ giác nội tiếp",30:"Đa giác đều",31:"Hình trụ và hình nón",32:"Hình cầu"}
_H = """SYS.1|2|Giải được hệ hai phương trình bậc nhất hai ẩn
SYS.2|1|Nhận biết phương trình bậc nhất hai ẩn và nghiệm của phương trình, hệ phương trình
SYS.3|2|Vận dụng nghiệm của hệ để tìm hệ số, tham số
SYS-WORD.1|3|Giải bài toán thực tiễn về giá cả, số lượng bằng hệ phương trình
SYS-WORD.2|3|Giải bài toán tìm số, tìm kích thước bằng hệ phương trình
SYS-WORD.3|3|Giải bài toán chuyển động bằng hệ phương trình
SYS-WORD.4|3|Cân bằng phản ứng hoá học bằng hệ phương trình
EQ-RED.1|4|Giải được phương trình tích dạng (ax + b)(cx + d) = 0
EQ-RED.2|4|Tìm được điều kiện xác định của phương trình chứa ẩn ở mẫu
EQ-RED.3|4|Giải được phương trình chứa ẩn ở mẫu quy về phương trình bậc nhất
INEQ.1|5|Nhận biết bất đẳng thức và dùng được các tính chất của bất đẳng thức
INEQ.2|6|Giải được bất phương trình bậc nhất một ẩn
INEQ.3|6|Vận dụng bất phương trình bậc nhất vào bài toán thực tiễn
SQRT.1|7|Nhận biết và tính được căn bậc hai của số thực không âm
SQRT.2|7|Tìm được điều kiện xác định của căn thức bậc hai
SQRT.3|7|So sánh được các số có chứa căn bậc hai
SQRT.4|7|Tìm được ẩn từ đẳng thức có căn bậc hai
SQRT-SIMP.1|8|Thực hiện được phép tính cộng, trừ, nhân, chia căn bậc hai
SQRT-SIMP.2|7|Rút gọn được căn thức bậc hai của một bình phương
SQRT-SIMP.3|9|Trục được căn thức ở mẫu
SQRT-SIMP.4|9|Rút gọn được biểu thức chứa căn thức bậc hai có biến
CBRT.1|10|Nhận biết và tính được căn bậc ba của số thực
CBRT.2|10|Tính được giá trị biểu thức chứa căn bậc ba
CBRT.3|10|Vận dụng căn bậc ba vào bài toán thể tích
TRIG.1|11|Nhận biết và tính được sin, côsin, tang, côtang của góc nhọn
TRIG.2|11|Tính được giá trị lượng giác của các góc 30°, 45°, 60°
TRIG.3|11|Dùng được quan hệ tỉ số lượng giác của hai góc phụ nhau
RTRI.1|12|Giải thích và dùng được hệ thức giữa cạnh và góc trong tam giác vuông
RTRI.2|12|Tính được góc nhọn của tam giác vuông khi biết hai cạnh
RTRI.3|12|Vận dụng tỉ số lượng giác để đo chiều cao, khoảng cách
CIRC.1|16|Xác định được vị trí tương đối của đường thẳng và đường tròn, tính đối xứng của đường tròn
CIRC.2|17|Xác định được vị trí tương đối của hai đường tròn
CIRC.3|14|So sánh được đường kính và dây, tính được độ dài dây và khoảng cách từ tâm đến dây
TANG.1|16|Tính được độ dài đoạn tiếp tuyến
TANG.2|16|Vận dụng được tính chất hai tiếp tuyến cắt nhau
TANG.3|16|Nhận biết được tiếp tuyến của đường tròn
ANGLE.1|27|Dùng được liên hệ giữa góc nội tiếp và góc ở tâm cùng chắn một cung
ANGLE.2|27|Dùng được tính chất góc nội tiếp chắn nửa đường tròn
ANGLE.3|14|Nhận biết góc ở tâm và tính được số đo cung
ANGLE.4|27|Dùng được tính chất các góc nội tiếp cùng chắn một cung hoặc chắn hai cung bằng nhau
ARC.1|15|Tính được độ dài cung tròn
ARC.2|15|Tính được diện tích hình quạt tròn
ARC.3|15|Tính được diện tích hình vành khuyên
ARC.4|15|Vận dụng diện tích hình quạt, hình tròn để tính diện tích phần hình ghép
PARAB.1|18|Tính được giá trị và nhận biết tính đối xứng của đồ thị hàm số y = ax²
PARAB.2|18|Tìm được hệ số a khi biết điểm thuộc đồ thị
PARAB.3|18|Nhận biết được hàm số y = ax² từ đồ thị
PARAB.4|18|Vận dụng hàm số y = ax² vào bài toán thực tiễn
PARAB.5|18|Tìm được giao điểm của parabol và đường thẳng
QUAD.1|19|Nhận biết và giải được phương trình bậc hai bằng công thức nghiệm
QUAD.2|19|Giải được phương trình bậc hai khuyết
QUAD.3|19|Xét được số nghiệm của phương trình bậc hai theo tham số
VIET.1|20|Tính được tổng và tích hai nghiệm bằng định lí Viète
VIET.2|20|Nhẩm được nghiệm của phương trình bậc hai
VIET.3|20|Tìm được hai số khi biết tổng và tích
VIET.4|20|Tính được giá trị biểu thức của hai nghiệm
QUAD-WORD.1|21|Giải bài toán diện tích, kích thước bằng phương trình bậc hai
QUAD-WORD.2|21|Giải bài toán tăng trưởng bằng phương trình bậc hai
QUAD-WORD.3|21|Giải bài toán chuyển động bằng phương trình bậc hai
DATA.1|22|Đọc và phân tích được dữ liệu từ bảng, biểu đồ
DATA.2|23|Lựa chọn được biểu đồ phù hợp để biểu diễn dữ liệu
DATA.3|23|Phát hiện được số liệu không chính xác trong biểu đồ
FREQ.1|22|Xác định được tần số của một giá trị
FREQ.2|23|Xác định được tần số tương đối của một giá trị
FREQ.3|22|Đọc và dùng được bảng tần số, biểu đồ tần số
GROUP.1|24|Xác định được tần số của một nhóm
GROUP.2|24|Tính được tần số tương đối của một nhóm
GROUP.3|24|Đọc và phân tích được biểu đồ tần số ghép nhóm
PROB.1|25|Xác định được không gian mẫu của phép thử ngẫu nhiên
PROB.2|26|Tính được xác suất khi gieo xúc xắc, đồng xu, quay vòng quay
PROB.3|26|Tính được xác suất khi rút thẻ, lấy bóng
CIRC-TRI.1|28|Xác định được tâm, bán kính đường tròn ngoại tiếp tam giác vuông
CIRC-TRI.2|28|Tính được bán kính đường tròn ngoại tiếp, nội tiếp tam giác đều
CIRC-TRI.3|28|Vận dụng được đường tròn nội tiếp tam giác
CIRC-TRI.4|28|Nhận biết đường tròn ngoại tiếp, nội tiếp tam giác và tâm của chúng
CYCLIC.1|29|Dùng được định lí về tổng hai góc đối của tứ giác nội tiếp
CYCLIC.2|29|Nhận biết được tứ giác nội tiếp đường tròn
CYCLIC.3|29|Xác định được tâm, bán kính đường tròn ngoại tiếp hình chữ nhật, hình vuông
POLY.1|30|Nhận biết đa giác đều và tính được góc của đa giác đều
POLY.2|30|Nhận biết phép quay và mô tả được phép quay giữ nguyên đa giác đều
POLY.3|30|Vận dụng đa giác đều nội tiếp đường tròn
SOLID.1|31|Tính được diện tích xung quanh, thể tích hình trụ
SOLID.2|31|Tính được diện tích xung quanh, thể tích hình nón
SOLID.3|32|Tính được diện tích mặt cầu, thể tích hình cầu
SOLID.4|32|Giải bài toán thực tiễn về vật thể ghép và mực nước"""
BAI_CHUONG = [(4,0),(6,1),(10,2),(12,3),(17,4),(21,5),(24,6),(26,7),(30,8),(32,9)]
def chuong(bai): return CHUONG[next(c for b, c in BAI_CHUONG if bai <= b)][0]
HO = {}
for d in _H.split("\n"):
    ma, bai, yc = d.split("|"); k, i = ma.rsplit(".", 1); s = DM["M9-"+k]
    HO[ma] = dict(kn="M9-"+k, ten_kn=s["ten"], tien_de=s["tienDe"], ho=s["ho"][int(i)-1], chuong=chuong(int(bai)), bai=int(bai), ten_bai=BAI[int(bai)], yccd=yc)
def tt(k):
    """Thuộc tính của một câu: lấy theo họ câu, trừ khi câu khai bài học riêng."""
    h = dict(HO[k["ho"]])
    if k["bai"]: h.update(bai=k["bai"], ten_bai=BAI[k["bai"]], chuong=chuong(k["bai"]))
    if k["yc"]: h["yccd"] = k["yc"]
    return h
MUC = dict(B="Biết", H="Hiểu", V="Vận dụng")
NL = dict(TD="Tư duy và lập luận", GQ="Giải quyết vấn đề", MH="Mô hình hoá", CC="Dùng công cụ tính")
DANG = dict(TN="Nhiều lựa chọn", DS="Đúng, sai", TLN="Trả lời ngắn", TL="Tự luận")

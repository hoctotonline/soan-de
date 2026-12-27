"""Họ câu tách thêm để mỗi kỹ năng có ít nhất 5 họ.

Lộ trình học của gst-learning lấy cho mỗi kỹ năng 4 câu luyện và 1 câu kiểm chứng thuộc 5 họ khác nhau.
Danh mục trên web chỉ có 3 đến 5 họ mỗi kỹ năng, nên các câu dưới đây được xếp sang họ mới.
Mỗi dòng: kỹ năng | bài học | tên họ | mã câu. Mã `HK1-037` là câu 37 bộ HK1; `DAU-018` là câu thứ 18 trong toan9-100-cau.xlsx.
Tệp này chỉ đổi họ câu, không đổi số thứ tự, đề, đáp án hay lời giải."""
_BANG = """
SQRT|7|Bài toán thực tế dùng căn bậc hai|HK1-037 HK1-041 HK1B-040
SQRT-SIMP|8|Nhân, chia và khai phương một tích, một thương|HK1B-045 HK1B-046 HK1B-047 HK1B-048 HK1B-049
SQRT-SIMP|9|Đưa thừa số ra ngoài hoặc vào trong dấu căn|HK1B-050 HK1B-051
CBRT|10|Tìm x từ đẳng thức có căn bậc ba|HK1B-058
CBRT|10|Bài toán nhiều bước với hình lập phương|HK1-051 HK1B-059
EQ-RED|4|Đưa phương trình về phương trình tích|DAU-010 HK1-021 HK1B-023
EQ-RED|4|Lập phương trình tích hoặc phương trình chứa ẩn ở mẫu từ bài toán|HK1-022 HK1-024 HK1B-025
SYS|1|Nhận biết phương trình và hệ phương trình bậc nhất hai ẩn|HK1-001 HK1B-001
SYS|1|Đường thẳng biểu diễn nghiệm và số nghiệm của hệ|HK1-005 HK1-009 HK1B-003 HK1B-006
SYS-WORD|3|Bài toán phần trăm và nồng độ|HK1-015 HK1B-017 HK1B-018
INEQ|5|Diễn đạt tình huống bằng bất đẳng thức|HK1-026 HK1B-027 HK1B-030
INEQ|6|Tìm nghiệm nguyên của bất phương trình|DAU-015 HK1-031 HK1B-035
QUAD|19|Nhận biết phương trình bậc hai và các hệ số|HK2-010 HK2B-010 HK2B-012
QUAD|19|Tính biệt thức và xét số nghiệm|DAU-059 DAU-077 HK2-012
VIET|20|Tìm tham số từ điều kiện của hai nghiệm|HK2-021 HK2B-023 HK2B-025
QUAD-WORD|21|Bài toán năng suất và làm chung công việc|HK2B-032 HK2B-033 HK2B-034
QUAD-WORD|21|Bài toán dùng định lí Pythagore|HK2-026 HK2B-030
TRIG|11|Từ một tỉ số lượng giác tính tỉ số khác|DAU-018 HK1B-063
TRIG|11|Định nghĩa và tính chất của tỉ số lượng giác|HK1-052 HK1-059
RTRI|12|Bài toán mặt nghiêng: thang, dốc, đường bay|DAU-023 HK1-064 HK1-066 HK1B-067 HK1B-071
RTRI|12|Hình chia được thành các tam giác vuông|HK1-069 HK1-070 HK1B-068 HK1B-069
CIRC|13|Vị trí của điểm đối với đường tròn|HK1-071 HK1B-073 HK1B-075 HK1B-076 HK1B-077 HK1B-078
CIRC|13|Tính đối xứng của đường tròn|HK1-072 HK1-073 HK1-074 HK1B-074
TANG|16|Tính độ dài nhờ hai đoạn tiếp tuyến bằng nhau|HK1-097 HK1B-094 HK1B-095
TANG|16|Chỉ ra tiếp tuyến khi biết độ dài các cạnh|HK1-095
ANGLE|14|Số đo cung trên mặt đồng hồ|HK1-078 HK1B-080
ARC|15|Quãng đường đi theo đường tròn|HK1-085 HK1B-087
CIRC-TRI|28|So sánh bán kính, diện tích với tam giác đều|HK2B-076 HK2B-077
CYCLIC|29|Tìm góc từ tỉ số hoặc hiệu các góc của tứ giác nội tiếp|DAU-073 HK2-076 HK2B-084
CYCLIC|29|Dùng tứ giác nội tiếp trong hình có hai góc vuông|HK2-079 HK2B-082 HK2B-085
POLY|30|Nhận biết đa giác đều|HK2-081 HK2B-086
POLY|30|Tìm ảnh của một điểm qua phép quay|HK2-083 HK2-086 HK2B-087 HK2B-088
SOLID|31|Khối tạo thành khi quay một hình phẳng|HK2-093 HK2B-093
DATA|22|Tính toán từ số liệu trên biểu đồ|HK2B-040 HK2B-046
DATA|23|Kiểm tổng của bảng số liệu|DAU-086 HK2B-039
FREQ|22|Tìm số chưa biết trong bảng tần số|HK2-032 HK2B-038 HK2B-041 HK2B-042
FREQ|23|Tìm số lượng khi biết tần số tương đối|HK2-036 HK2B-045
GROUP|24|Chọn nhóm và cách ghép nhóm số liệu|HK2B-048 HK2B-052
GROUP|24|Tìm số lượng hoặc cỡ mẫu từ tần số tương đối của nhóm|HK2-040 HK2-041 HK2B-053
PROB|26|Đếm kết quả thuận lợi và phân biệt các kết quả|HK2B-060 HK2B-062
PROB|26|Tìm số lượng khi biết xác suất|DAU-091 HK2-051 HK2-052 HK2B-068
"""
HO_MOI = [dict(kn="M9-"+k, bai=int(b), ho=h, cau=c.split()) for k, b, h, c in (d.split("|") for d in _BANG.strip().splitlines())]
THEO_CAU = {c: m for m in HO_MOI for c in m["cau"]}
if len(THEO_CAU) != sum(len(m["cau"]) for m in HO_MOI) or len({m["ho"] for m in HO_MOI}) != len(HO_MOI): raise SystemExit("ho_moi.py: một câu ở hai họ hoặc trùng tên họ")
def ho_cua(ma, kn, ho):
    """Tên họ của câu `ma`; `ho` là họ gốc. Kỹ năng phải khớp để không xếp nhầm khi số câu bị lệch."""
    m = THEO_CAU.get(ma)
    if m and m["kn"] != kn: raise SystemExit(f"ho_moi.py: {ma} thuộc {kn}, không phải {m['kn']}")
    return m["ho"] if m else ho

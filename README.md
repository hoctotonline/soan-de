# soan-de

Tài liệu và câu hỏi soạn đề Toán cho Gia sư tốt. Repo riêng tư vì `tai-lieu/` có sách, giáo án và đề của người khác.

| Thư mục | Nội dung |
| --- | --- |
| `tai-lieu/toan-9-kntt/` | Tài liệu gốc Toán 9 Kết nối tri thức: sách bài tập, phụ lục, giáo án, đề theo công văn 7991 |
| `cau-hoi/toan-9/` | 100 câu trắc nghiệm tự soạn, dạng `.xlsx` để nhập web và `.json` để so sánh thay đổi |
| `cong-cu/` | Nơi viết câu hỏi và chương trình kiểm đáp án, xuất tệp |

## Bốn đề Toán 9

| Bộ đề | Phạm vi theo sách | Số câu |
| --- | --- | --- |
| 901 | Giữa kì I: chương I, II, IV | 25 |
| 902 | Cuối kì I: chương I đến V | 25 |
| 903 | Giữa kì II: chương VI, IX | 25 |
| 904 | Cuối kì II: chương VI đến X | 25 |

Phạm vi dựa trên phân phối chương trình và ma trận đề trong `tai-lieu/`. Câu hỏi là câu mới, không chép từ tài liệu.

## Sửa và xuất lại

```sh
pip install sympy openpyxl
python3 cong-cu/xuat.py
```

Chương trình tính lại đáp số và dừng nếu đáp án sai, phương án trùng hoặc phương án nhiễu cũng đúng. Câu lí thuyết không tính được thì in ra để người đọc lại.

Nhập web: Kho câu hỏi → Lớp 9 → Nhập tệp → Câu hỏi, chọn `toan9-100-cau.xlsx`, bấm Kiểm tệp rồi Nhập. Câu mới chờ duyệt trước khi tới học sinh.

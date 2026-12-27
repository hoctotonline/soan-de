# soan-de

Tài liệu và câu hỏi soạn đề Toán cho Gia sư tốt. Repo riêng tư vì `tai-lieu/` có sách, giáo án và đề của người khác.

| Thư mục | Nội dung |
| --- | --- |
| `tai-lieu/toan-9-kntt/` | Tài liệu gốc Toán 9 Kết nối tri thức: sách bài tập, phụ lục, giáo án, đề theo công văn 7991 |
| `cau-hoi/toan-9/bo-hk1/`, `bo-hk2/` | Hai bộ 100 câu theo học kì, có hình: PDF đề, PDF lời giải, ba tệp nhập web, bảng thuộc tính |
| `cau-hoi/toan-9/toan9-100-cau.*` | Bộ 100 câu đầu tiên, không có hình |
| `cong-cu/hk/` | Câu hỏi và công cụ của hai bộ học kì |
| `cong-cu/*.py` | Câu hỏi và công cụ của bộ đầu tiên |

## Bộ nào đã sẵn sàng nhập

Rà lại ngày 27/12/2026: giải lại từng câu, đối chiếu đáp án, lời giải, hình và bài học; không còn câu trùng giữa các bộ.

| Bộ | Mã trên web | Số câu | Tệp nhập | Tình trạng |
| --- | --- | --- | --- | --- |
| Bốn đề giữa kì, cuối kì | 901 đến 904 | 4 × 25 | `cau-hoi/toan-9/toan9-100-cau.xlsx` | Sẵn sàng, không có hình |
| Học kì I | 911 | 100 | `cau-hoi/toan-9/bo-hk1/nhap-1`, `nhap-2`, `nhap-3` | Sẵn sàng, 46 câu có hình |
| Học kì II | 912 | 100 | `cau-hoi/toan-9/bo-hk2/nhap-1`, `nhap-2`, `nhap-3` | Sẵn sàng, 59 câu có hình |

"Sẵn sàng" nghĩa là tệp đã qua bộ đọc tệp trong mã nguồn của web. Chưa có bộ nào được nhập lên web thật.

### Người làm tiếp cần biết

- Mọi câu có bốn phương án và đúng một đáp án đúng. Câu nhập vào ở trạng thái chờ duyệt, người có quyền mới được duyệt.
- Không sửa trực tiếp tệp `.xlsx`, `.docx`, `.pdf`. Sửa câu trong `cong-cu/`, chạy lại chương trình xuất rồi nhập tệp mới.
- Web nhận ra câu đã có theo nội dung đề bài. Sửa đề bài của câu đã nhập rồi nhập lại thì thành câu mới, phải ngừng dùng câu cũ.
- Hai bộ học kì phủ đủ 32 bài trong sách Kết nối tri thức. Bài học của từng câu ghi trong `thuoc-tinh-*.xlsx`.

## Hai bộ học kì

| Bộ | Mã trên web | Phạm vi | Câu có hình | Biết / Hiểu / Vận dụng |
| --- | --- | --- | --- | --- |
| HK1 | 911 | Chương I đến V | 46 | 26 / 39 / 35 |
| HK2 | 912 | Chương VI đến X | 59 | 38 / 33 / 29 |

### Nhập một bộ lên web, đúng thứ tự

1. `nhap-1-cau-khong-hinh.xlsx`: Kho câu hỏi → Lớp 9 → Nhập tệp.
2. `nhap-2-cau-co-hinh.docx`: Nhập đề, chọn đúng mã bộ và học kì. Web tự tách hình. Khi phân loại, chọn kỹ năng và họ câu theo `thuoc-tinh-*.xlsx`, vì bước 3 không sửa được họ câu.
3. Sau khi duyệt các câu có hình, nhập `nhap-3-bo-sung-cho-cau-co-hinh.xlsx` ở Nhập tệp và chọn ghi đè. Tệp này bổ sung kỹ năng, độ khó, thời gian, lời giải từng bước, chương, học kì và mã bộ.

Quy trình này mới được kiểm bằng mã nguồn của web, chưa chạy trên web thật.

### Thuộc tính của câu

Web lưu: kỹ năng chính và phụ, họ câu, độ khó 1 đến 5, thời gian, chương, học kì, mã bộ, lời giải, hình.
Web chưa có chỗ lưu: mức Biết/Hiểu/Vận dụng, bài học, yêu cầu cần đạt, năng lực toán học, dạng câu, lỗi sai ứng với từng phương án. Các mục này nằm trong `thuoc-tinh-*.xlsx` và `.json`, khóa theo mã câu.

### Sửa và xuất lại

```sh
cd cong-cu/hk
npm ci
python3 kiem.py                       # kiểm đáp án, phương án, phân bố
python3 xuat.py ../../../gst-learning  # vẽ hình, xuất tệp, đọc thử bằng bộ đọc của gst-learning
```

Cần thêm `openpyxl`, Playwright và `pandoc`.

## Bộ đầu tiên: bốn đề, 100 câu

| Bộ đề | Phạm vi theo sách | Số câu |
| --- | --- | --- |
| 901 | Giữa kì I: chương I, II, IV | 25 |
| 902 | Cuối kì I: chương I đến V | 25 |
| 903 | Giữa kì II: chương VI, IX | 25 |
| 904 | Cuối kì II: chương VI đến X | 25 |

Phạm vi dựa trên phân phối chương trình và ma trận đề trong `tai-lieu/`. Câu hỏi là câu mới, không chép từ tài liệu.

### Sửa và xuất lại bộ đầu tiên

```sh
pip install sympy openpyxl
python3 cong-cu/xuat.py
```

Chương trình tính lại đáp số và dừng nếu đáp án sai, phương án trùng hoặc phương án nhiễu cũng đúng. Câu lí thuyết không tính được thì in ra để người đọc lại.

Nhập web: Kho câu hỏi → Lớp 9 → Nhập tệp → Câu hỏi, chọn `toan9-100-cau.xlsx`, bấm Kiểm tệp rồi Nhập. Câu mới chờ duyệt trước khi tới học sinh.

# soan-de

Tài liệu và câu hỏi soạn đề Toán cho Gia sư tốt. Repo riêng tư vì `tai-lieu/` có sách, giáo án và đề của người khác.

| Thư mục | Nội dung |
| --- | --- |
| `tai-lieu/toan-9-kntt/` | Tài liệu gốc Toán 9 Kết nối tri thức: sách bài tập, phụ lục, giáo án, đề theo công văn 7991 |
| `cau-hoi/toan-9/bo-hk1/`, `bo-hk2/` | Hai bộ 100 câu theo học kì, có hình: PDF đề, PDF lời giải, ba tệp nhập web, bảng thuộc tính |
| `cau-hoi/toan-9/toan9-100-cau.*` | Bộ 100 câu đầu tiên, không có hình |
| `cong-cu/hk/` | Câu hỏi và công cụ của hai bộ học kì |
| `cong-cu/*.py` | Câu hỏi và công cụ của bộ đầu tiên |

## Đề nằm ở đâu

Vào thư mục `cau-hoi/toan-9/`. Hai bộ phủ đủ 32 bài của sách Toán 9 Kết nối tri thức là `bo-hk1/` (bài 1 đến 17) và `bo-hk2/` (bài 18 đến 32).

Muốn đọc đề thì mở hai tệp PDF. Muốn đưa lên web thì dùng ba tệp `nhap-1`, `nhap-2`, `nhap-3`.

| Tệp trong mỗi thư mục bộ | Dùng để làm gì |
| --- | --- |
| `toan9-*-de.pdf` | Đề 100 câu, có hình, để đọc hoặc in cho học sinh |
| `toan9-*-loi-giai.pdf` | Bảng đáp án và lời giải từng câu |
| `nhap-1-cau-khong-hinh.xlsx` | Nhập lên web: các câu không có hình |
| `nhap-2-cau-co-hinh.docx` | Nhập lên web: các câu có hình |
| `nhap-3-bo-sung-cho-cau-co-hinh.xlsx` | Nhập sau cùng: bổ sung thuộc tính và lời giải cho các câu có hình |
| `thuoc-tinh-*.xlsx` | Bài học, yêu cầu cần đạt, mức độ, độ khó, năng lực, lỗi sai ứng với từng phương án; sheet "Ma trận" đếm câu theo chương |
| `toan9-*.json` | Cùng nội dung, để chương trình khác đọc |

Bộ 100 câu đầu tiên (mã 901 đến 904, không có hình) là một tệp riêng: `cau-hoi/toan-9/toan9-100-cau.xlsx`. Thư mục `hinh/` chứa hình rời, đã có sẵn trong PDF và `.docx`.

### Mỗi bài có bao nhiêu câu

Tên cột là mã bộ đề. Bảng do `cong-cu/bang_bai.py` đếm từ tệp câu hỏi, chạy lại sau mỗi lần thêm hoặc sửa bộ. Câu của bộ 901 đến 904 được xếp bài theo họ câu.

<!-- bang-bai -->
| Bài | Tên bài | 901 đến 904 | 911 | 912 | Tổng |
| --- | --- | ---: | ---: | ---: | ---: |
| | **Chương I. Hệ phương trình và phương trình quy về bậc nhất** | | | | |
| 1 | Khái niệm phương trình và hệ hai phương trình bậc nhất hai ẩn | 2 | 2 |  | 4 |
| 2 | Giải hệ hai phương trình bậc nhất hai ẩn | 4 | 7 |  | 11 |
| 3 | Giải bài toán bằng cách lập hệ phương trình | 5 | 8 |  | 13 |
| 4 | Phương trình quy về phương trình bậc nhất một ẩn | 5 | 7 |  | 12 |
| | **Chương II. Bất đẳng thức và bất phương trình bậc nhất** | | | | |
| 5 | Bất đẳng thức và tính chất | 1 | 3 |  | 4 |
| 6 | Bất phương trình bậc nhất một ẩn | 4 | 6 |  | 10 |
| | **Chương III. Căn bậc hai và căn bậc ba** | | | | |
| 7 | Căn bậc hai và căn thức bậc hai | 5 | 8 |  | 13 |
| 8 | Khai căn bậc hai với phép nhân và phép chia | 1 | 2 |  | 3 |
| 9 | Biến đổi đơn giản và rút gọn biểu thức chứa căn thức bậc hai | 2 | 4 |  | 6 |
| 10 | Căn bậc ba và căn thức bậc ba | 2 | 4 |  | 6 |
| | **Chương IV. Hệ thức lượng trong tam giác vuông** | | | | |
| 11 | Tỉ số lượng giác của góc nhọn | 5 | 8 |  | 13 |
| 12 | Một số hệ thức giữa cạnh, góc trong tam giác vuông và ứng dụng | 5 | 11 |  | 16 |
| | **Chương V. Đường tròn** | | | | |
| 13 | Mở đầu về đường tròn |  | 4 |  | 4 |
| 14 | Cung và dây của một đường tròn | 2 | 6 |  | 8 |
| 15 | Độ dài của cung tròn. Diện tích hình quạt tròn và hình vành khuyên | 3 | 9 |  | 12 |
| 16 | Vị trí tương đối của đường thẳng và đường tròn | 3 | 8 |  | 11 |
| 17 | Vị trí tương đối của hai đường tròn | 1 | 3 |  | 4 |
| | **Chương VI. Hàm số y = ax² và phương trình bậc hai** | | | | |
| 18 | Hàm số y = ax² (a ≠ 0) | 7 |  | 9 | 16 |
| 19 | Phương trình bậc hai một ẩn | 5 |  | 6 | 11 |
| 20 | Định lí Viète và ứng dụng | 5 |  | 6 | 11 |
| 21 | Giải bài toán bằng cách lập phương trình | 3 |  | 5 | 8 |
| | **Chương VII. Thống kê** | | | | |
| 22 | Bảng tần số và biểu đồ tần số | 2 |  | 6 | 8 |
| 23 | Bảng tần số tương đối và biểu đồ tần số tương đối | 3 |  | 4 | 7 |
| 24 | Bảng tần số, tần số tương đối ghép nhóm và biểu đồ | 2 |  | 6 | 8 |
| | **Chương VIII. Xác suất** | | | | |
| 25 | Phép thử ngẫu nhiên và không gian mẫu | 1 |  | 2 | 3 |
| 26 | Xác suất của biến cố liên quan tới phép thử | 4 |  | 8 | 12 |
| | **Chương IX. Góc nội tiếp, tứ giác nội tiếp và đa giác đều** | | | | |
| 27 | Góc nội tiếp | 3 |  | 10 | 13 |
| 28 | Đường tròn ngoại tiếp và đường tròn nội tiếp của một tam giác | 4 |  | 9 | 13 |
| 29 | Tứ giác nội tiếp | 3 |  | 9 | 12 |
| 30 | Đa giác đều | 3 |  | 8 | 11 |
| | **Chương X. Hình trụ, hình nón và hình cầu** | | | | |
| 31 | Hình trụ và hình nón | 3 |  | 6 | 9 |
| 32 | Hình cầu | 2 |  | 6 | 8 |
| | **Tổng** | 100 | 100 | 100 | 300 |
<!-- /bang-bai -->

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

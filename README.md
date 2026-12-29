# soan-de

Tài liệu và câu hỏi soạn đề Toán cho Gia sư tốt. `tai-lieu/` là sách, giáo án và đề của người khác, chỉ dùng để biết dạng bài, không chép câu. Repo đang để công khai, nên ai cũng đọc được đề và đáp án ở đây.

**Cần nhập đề vào kho Gia sư tốt?** Làm theo [cau-hoi/toan-9/huong-dan-nhap-kho.md](cau-hoi/toan-9/huong-dan-nhap-kho.md), từng bước từ đầu đến khi kiểm đủ 500 câu.

| Thư mục | Nội dung |
| --- | --- |
| `tai-lieu/toan-9-kntt/` | Tài liệu gốc Toán 9 Kết nối tri thức: sách bài tập, phụ lục, giáo án, đề theo công văn 7991 |
| `cau-hoi/toan-9/bo-hk1/`, `bo-hk2/`, `bo-hk1b/`, `bo-hk2b/` | Bốn bộ 100 câu theo học kì, có hình: PDF đề, PDF lời giải, ba tệp nhập web, bảng thuộc tính |
| `cau-hoi/toan-9/huong-dan-nhap-kho.md` | Hướng dẫn nhập từng bộ vào kho câu hỏi trên web |
| `cau-hoi/toan-9/phan-loai-cau-co-hinh.md` | Kỹ năng, họ câu, độ khó của 172 câu có hình, để chọn khi phân loại trên web |
| `cau-hoi/toan-9/dang-bai.md` | Danh sách dạng bài theo từng bài học: dạng nào đã có câu, dạng nào còn soạn thêm được |
| `cau-hoi/toan-9/toan9-100-cau.*` | Bộ 100 câu đầu tiên, không có hình |
| `cong-cu/hk/` | Câu hỏi và công cụ của bốn bộ học kì |
| `cong-cu/*.py` | Câu hỏi và công cụ của bộ đầu tiên; `ho_moi.py` là bảng xếp câu vào các họ tách thêm; `kieu_de.py` đếm kiểu đề của từng dạng |

## Đề nằm ở đâu

Vào thư mục `cau-hoi/toan-9/`. Có hai cặp bộ đề, mỗi cặp phủ đủ 32 bài của sách Toán 9 Kết nối tri thức:

| Cặp | Bài 1 đến 17 (học kì I) | Bài 18 đến 32 (học kì II) |
| --- | --- | --- |
| Thứ nhất | `bo-hk1/`, mã 911 | `bo-hk2/`, mã 912 |
| Thứ hai, dạng bài khác cặp thứ nhất | `bo-hk1b/`, mã 913 | `bo-hk2b/`, mã 914 |

Muốn đọc đề thì mở hai tệp PDF. Muốn đưa lên web thì dùng ba tệp `nhap-1`, `nhap-2`, `nhap-3`.

| Tệp trong mỗi thư mục bộ | Dùng để làm gì |
| --- | --- |
| `toan9-*-de.pdf` | Đề 100 câu, có hình, để đọc hoặc in cho học sinh |
| `toan9-*-loi-giai.pdf` | Bảng đáp án và lời giải từng câu |
| `nhap-1-cau-khong-hinh.xlsx` | Nhập lên web: các câu không có hình, kèm lí do sai của từng đáp án |
| `nhap-2-cau-co-hinh.docx` | Nhập lên web: các câu có hình |
| `nhap-3-bo-sung-cho-cau-co-hinh.xlsx` | Nhập sau cùng: bổ sung thuộc tính và lời giải cho các câu có hình |
| `thuoc-tinh-*.xlsx` | Bài học, yêu cầu cần đạt, mức độ, độ khó, năng lực, lỗi sai ứng với từng phương án; sheet "Ma trận" đếm câu theo chương |
| `hinh-ve-lai.json` | Hình vẽ lại của các câu có hình, để web vẽ được trong bài tương tác và video |
| `toan9-*.json` | Cùng nội dung, để chương trình khác đọc |

Bộ 100 câu đầu tiên (mã 901 đến 904, không có hình) là một tệp riêng: `cau-hoi/toan-9/toan9-100-cau.xlsx`. Thư mục `hinh/` chứa hình rời, đã có sẵn trong PDF và `.docx`.

### Mỗi bài có bao nhiêu câu

Tên cột là mã bộ đề. Bảng do `cong-cu/bang_bai.py` đếm từ tệp câu hỏi, chạy lại sau mỗi lần thêm hoặc sửa bộ. Câu của bộ 901 đến 904 được xếp bài theo họ câu.

<!-- bang-bai -->
| Bài | Tên bài | 901 đến 904 | 911 | 912 | 913 | 914 | Tổng |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| | **Chương I. Hệ phương trình và phương trình quy về bậc nhất** | | | | | | |
| 1 | Khái niệm phương trình và hệ hai phương trình bậc nhất hai ẩn | 2 | 2 |  | 5 |  | 9 |
| 2 | Giải hệ hai phương trình bậc nhất hai ẩn | 4 | 7 |  | 6 |  | 17 |
| 3 | Giải bài toán bằng cách lập hệ phương trình | 5 | 8 |  | 9 |  | 22 |
| 4 | Phương trình quy về phương trình bậc nhất một ẩn | 5 | 7 |  | 6 |  | 18 |
| | **Chương II. Bất đẳng thức và bất phương trình bậc nhất** | | | | | | |
| 5 | Bất đẳng thức và tính chất | 1 | 3 |  | 5 |  | 9 |
| 6 | Bất phương trình bậc nhất một ẩn | 4 | 6 |  | 6 |  | 16 |
| | **Chương III. Căn bậc hai và căn bậc ba** | | | | | | |
| 7 | Căn bậc hai và căn thức bậc hai | 5 | 8 |  | 7 |  | 20 |
| 8 | Khai căn bậc hai với phép nhân và phép chia | 1 | 2 |  | 5 |  | 8 |
| 9 | Biến đổi đơn giản và rút gọn biểu thức chứa căn thức bậc hai | 2 | 4 |  | 7 |  | 13 |
| 10 | Căn bậc ba và căn thức bậc ba | 2 | 4 |  | 3 |  | 9 |
| | **Chương IV. Hệ thức lượng trong tam giác vuông** | | | | | | |
| 11 | Tỉ số lượng giác của góc nhọn | 5 | 8 |  | 4 |  | 17 |
| 12 | Một số hệ thức giữa cạnh, góc trong tam giác vuông và ứng dụng | 5 | 11 |  | 9 |  | 25 |
| | **Chương V. Đường tròn** | | | | | | |
| 13 | Mở đầu về đường tròn |  | 4 |  | 6 |  | 10 |
| 14 | Cung và dây của một đường tròn | 2 | 6 |  | 5 |  | 13 |
| 15 | Độ dài của cung tròn. Diện tích hình quạt tròn và hình vành khuyên | 3 | 9 |  | 6 |  | 18 |
| 16 | Vị trí tương đối của đường thẳng và đường tròn | 3 | 8 |  | 6 |  | 17 |
| 17 | Vị trí tương đối của hai đường tròn | 1 | 3 |  | 5 |  | 9 |
| | **Chương VI. Hàm số y = ax² và phương trình bậc hai** | | | | | | |
| 18 | Hàm số y = ax² (a ≠ 0) | 7 |  | 9 |  | 9 | 25 |
| 19 | Phương trình bậc hai một ẩn | 5 |  | 6 |  | 8 | 19 |
| 20 | Định lí Viète và ứng dụng | 5 |  | 6 |  | 8 | 19 |
| 21 | Giải bài toán bằng cách lập phương trình | 3 |  | 5 |  | 10 | 18 |
| | **Chương VII. Thống kê** | | | | | | |
| 22 | Bảng tần số và biểu đồ tần số | 2 |  | 6 |  | 6 | 14 |
| 23 | Bảng tần số tương đối và biểu đồ tần số tương đối | 3 |  | 4 |  | 6 | 13 |
| 24 | Bảng tần số, tần số tương đối ghép nhóm và biểu đồ | 2 |  | 6 |  | 6 | 14 |
| | **Chương VIII. Xác suất** | | | | | | |
| 25 | Phép thử ngẫu nhiên và không gian mẫu | 1 |  | 2 |  | 7 | 10 |
| 26 | Xác suất của biến cố liên quan tới phép thử | 4 |  | 8 |  | 9 | 21 |
| | **Chương IX. Góc nội tiếp, tứ giác nội tiếp và đa giác đều** | | | | | | |
| 27 | Góc nội tiếp | 3 |  | 10 |  | 5 | 18 |
| 28 | Đường tròn ngoại tiếp và đường tròn nội tiếp của một tam giác | 4 |  | 9 |  | 5 | 18 |
| 29 | Tứ giác nội tiếp | 3 |  | 9 |  | 6 | 18 |
| 30 | Đa giác đều | 3 |  | 8 |  | 6 | 17 |
| | **Chương X. Hình trụ, hình nón và hình cầu** | | | | | | |
| 31 | Hình trụ và hình nón | 3 |  | 6 |  | 5 | 14 |
| 32 | Hình cầu | 2 |  | 6 |  | 4 | 12 |
| | **Tổng** | 100 | 100 | 100 | 100 | 100 | 500 |
<!-- /bang-bai -->

## Bộ nào đã sẵn sàng nhập

Ngày 27/12/2026: đọc và giải lại cả 500 câu, đối chiếu đáp án, lời giải và 172 hình. Câu 15 bộ 913 được viết lại cho rõ, đáp án giữ nguyên. Không câu nào phải bỏ. Không có câu trùng giữa các bộ.

| Bộ | Mã trên web | Số câu | Tệp nhập | Tình trạng |
| --- | --- | --- | --- | --- |
| Bốn đề giữa kì, cuối kì | 901 đến 904 | 4 × 25 | `cau-hoi/toan-9/toan9-100-cau.xlsx` | Sẵn sàng, không có hình |
| Học kì I | 911 | 100 | `cau-hoi/toan-9/bo-hk1/nhap-1`, `nhap-2`, `nhap-3` | Sẵn sàng, 46 câu có hình |
| Học kì II | 912 | 100 | `cau-hoi/toan-9/bo-hk2/nhap-1`, `nhap-2`, `nhap-3` | Sẵn sàng, 59 câu có hình |
| Học kì I, bộ thứ hai | 913 | 100 | `cau-hoi/toan-9/bo-hk1b/nhap-1`, `nhap-2`, `nhap-3` | Sẵn sàng, 29 câu có hình |
| Học kì II, bộ thứ hai | 914 | 100 | `cau-hoi/toan-9/bo-hk2b/nhap-1`, `nhap-2`, `nhap-3` | Sẵn sàng, 38 câu có hình |

"Sẵn sàng" nghĩa là tệp đã qua bộ đọc tệp trong mã nguồn của web. Cả 500 câu đã vào kho thật và được duyệt ngày 28/12/2026.

### Mỗi dạng phải có nhiều kiểu đề

Áp dụng cho mọi câu soạn thêm, người soạn hay AI soạn. Chủ dự án yêu cầu ngày 29/12/2026, sau khi thấy 34 dạng trong kho có nhiều câu nhưng câu nào cũng chỉ đổi con số.

**Kiểu đề** là đề bài sau khi bỏ mọi con số. "Tính √49" và "Tính √169" là một kiểu. "Số nào có căn bậc hai số học bằng 7?" là kiểu khác. Đếm một dạng đã đủ chưa thì đếm kiểu đề, không đếm câu.

1. Trước khi soạn, xem dạng đó đang có kiểu nào: `python3 cong-cu/kieu_de.py "tên dạng"`. Không ghi tên thì in mọi dạng, dạng ít kiểu nằm trên. Kho trên web có thể có thêm câu mà repo này không có.
2. Trong khoảng 10 câu của một dạng, dùng ít nhất 3 cách hỏi, trong đó có ít nhất một câu hỏi ngược và một bài thực tế.
3. Dạng không có bài thực tế tự nhiên thì ghi lí do ở lời chú trên câu, rồi dùng cách hỏi khác. Đừng gắn bối cảnh gượng ép, ví dụ "bạn An có √50 cái kẹo".
4. Câu cần thêm số thì để nút "Tạo biến thể" trên web làm. Người soạn viết kiểu mới.

| Cách hỏi | Ví dụ với dạng "Tính căn bậc hai của một số" |
| --- | --- |
| Tính thẳng | Tính √49 |
| Hỏi ngược: cho kết quả, tìm dữ kiện | Số nào có căn bậc hai số học bằng 7? |
| Bài thực tế | Sân hình vuông rộng 49 m². Cạnh sân dài bao nhiêu? |
| So sánh, đúng sai | Khẳng định nào sau đây đúng? |
| Tìm lỗi sai | Bạn Lan viết √49 = ±7. Bạn sai ở đâu? |
| Nhiều bước, có tham số | Tìm m để √(m + 1) = 7 |

`kiem.py` và `xuat.py` báo lỗi và không xuất tệp khi một dạng có quá ít kiểu: 4 đến 5 câu cần 2 kiểu, từ 6 câu cần 3 kiểu. Máy chỉ đếm được kiểu đề. Có đủ câu hỏi ngược, bài thực tế hay chưa thì người soạn phải tự đọc lại.

### Người làm tiếp cần biết

- Mọi câu có bốn phương án và đúng một đáp án đúng. Câu nhập vào ở trạng thái chờ duyệt, người có quyền mới được duyệt.
- Không sửa trực tiếp tệp `.xlsx`, `.docx`, `.pdf`. Sửa câu trong `cong-cu/`, chạy lại chương trình xuất rồi nhập tệp mới.
- Web nhận ra câu đã có theo nội dung đề bài. Sửa đề bài của câu đã nhập rồi nhập lại thì thành câu mới, phải ngừng dùng câu cũ.
- Bài học của từng câu ghi trong `thuoc-tinh-*.xlsx`.
- Lời giải có ít nhất hai dòng, mỗi dòng suy ra từ dòng trước, kết quả chỉ nằm ở dòng cuối. Nút Gợi ý của web mở mọi dòng trừ dòng cuối, nên lời giải một dòng thì học sinh không có gợi ý.
- Câu có hình phải có hình vẽ lại được duyệt **trước** khi duyệt câu, nếu không sẽ không tạo được video và bài tương tác. Xem bước B2 của [hướng dẫn nhập kho](cau-hoi/toan-9/huong-dan-nhap-kho.md).
- Soạn bộ mới: xem cột cuối của `cau-hoi/toan-9/dang-bai.md` để biết dạng chưa có, và làm theo mục [Mỗi dạng phải có nhiều kiểu đề](#mỗi-dạng-phải-có-nhiều-kiểu-đề). Viết câu trong một tệp như `cong-cu/hk/hk1b.py`, khai mã bộ ở cuối `SO_DE` trong `kiem.py` và tên bộ trong `xuat.py`. Tên bộ có dạng `HK1…` hoặc `HK2…` vì chữ số thứ ba là học kì.
- Chạy `kiem.py`, `xuat.py` rồi `cong-cu/bang_bai.py` và `cong-cu/bang_phan_loai.py` (khai bộ mới trong `BO`). `xuat.py` xuất lại mọi bộ; nếu bộ cũ không đổi câu thì chỉ commit tệp của bộ mới.

## Hình vẽ lại của 172 câu có hình

Ảnh trong tệp Word chỉ để học sinh xem. Web muốn làm bài tương tác hoặc video thì cần hình ở dạng dữ liệu, gọi là "hình vẽ lại". Câu chưa có thì web báo "Chưa làm được: hình của câu chưa vẽ lại".

Mỗi bộ có một tệp `hinh-ve-lai.json`. Mỗi câu gồm:

- `cau`, `ma`: số câu và mã câu, khớp với PDF và `toan9-*.json`. Đề, đáp án và lời giải lấy ở tệp đó, không chép lại ở đây.
- `lines`: các dữ kiện của đề, mỗi dòng một ý. Danh sách rỗng nghĩa là đề không có dữ kiện hình học để ghi.
- `drawing`: hình theo khuôn `StillFigure` trong `contracts/openapi.yaml` của gst-core, có sẵn lời tả hình cho người khiếm thị.

Cách dùng: gắn vào câu **trước khi duyệt**, vì duyệt rồi web không cho đổi. Trang quản trị chưa có nút nạp tệp này. Hai đường hiện có trong mã nguồn là gọi API lưu lời giải của câu nháp (`PUT /v1/imports/{id}/questions/{sourceItemId}/solution`, trường `lines` và `drawing`) hoặc để máy soạn nháp gửi kèm. Chưa thử đường nào trên web thật.

Cả 172 hình đã qua bộ kiểm hình của gst-core và được xem lại bằng khung hiển thị của gst-client. Sửa hình thì sửa `cong-cu/hk/`, rồi chạy `python3 xuat_hinh.py` (cần `numpy`, `shapely`). Lời tả, dữ kiện và chỗ đặt nhãn sửa ở `mo_ta_hinh.py`.

## Họ câu

Lộ trình học lấy cho mỗi kỹ năng 4 câu luyện và 1 câu kiểm chứng, thuộc 5 họ khác nhau. Danh mục của web chỉ có 3 đến 5 họ mỗi kỹ năng, 25 kỹ năng có 85 họ. `cong-cu/ho_moi.py` tách thêm 41 họ từ các câu đã có, nên cả 25 kỹ năng đều có từ 5 họ trở lên, tổng 126 họ. Đề, đáp án, số câu không đổi.

- Phần lớn họ mới được tạo tự động khi nhập tệp Excel. Tám họ chỉ có câu có hình nên phải tạo bằng tay lúc phân loại, đã đánh dấu **(tạo mới)** trong `phan-loai-cau-co-hinh.md`.
- Họ câu không đổi được sau khi duyệt, nên phải nhập bằng bản tệp có họ mới.
- Hai họ mới chỉ có một câu: "Tìm x từ đẳng thức có căn bậc ba" và "Chỉ ra tiếp tuyến khi biết độ dài các cạnh". Soạn bộ sau nên thêm câu cho hai họ này trước.

## Bốn bộ học kì

| Bộ | Mã trên web | Phạm vi | Câu có hình | Biết / Hiểu / Vận dụng |
| --- | --- | --- | --- | --- |
| HK1 | 911 | Chương I đến V | 46 | 26 / 39 / 35 |
| HK2 | 912 | Chương VI đến X | 59 | 38 / 33 / 29 |
| HK1B | 913 | Chương I đến V | 29 | 25 / 43 / 32 |
| HK2B | 914 | Chương VI đến X | 38 | 21 / 45 / 34 |

### Thuộc tính của câu

Web lưu: kỹ năng chính và phụ, họ câu, độ khó 1 đến 5, thời gian, chương, học kì, mã bộ, lời giải, hình.
Web chưa có chỗ lưu: mức Biết/Hiểu/Vận dụng, bài học, yêu cầu cần đạt, năng lực toán học, dạng câu, lỗi sai ứng với từng phương án. Các mục này nằm trong `thuoc-tinh-*.xlsx` và `.json`, khóa theo mã câu.

### Sửa và xuất lại

```sh
cd cong-cu/hk
npm ci
python3 kiem.py                       # kiểm đáp án, phương án, phân bố, số kiểu đề của mỗi dạng
python3 xuat.py ../../../gst-learning  # vẽ hình, xuất tệp, đọc thử bằng bộ đọc của gst-learning
```

Cần thêm `openpyxl`, Playwright và `pandoc`. Đổi câu có hình thì chạy thêm `python3 xuat_hinh.py`.

Chỉ sửa lời giải thì chạy một lệnh, làm trọn cả năm nhóm tệp và giữ nguyên hình: `python3 cong-cu/xuat_lai.py ../gst-learning`. Máy không có Chromium thì thêm `--khong-pdf` (bỏ qua các tệp PDF); máy không có `pandoc` thì thêm `--khong-word` (chỉ xuất PDF lời giải). Có sửa đề, phương án hoặc lí do sai mà giữ nguyên bài, mức và độ khó thì thêm `--doi=` và mã các câu đó, ví dụ `--doi=T9-HK1-032,DAU-093` (`DAU-093` là câu 93 của bộ 100 câu đầu).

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

Chương trình tính lại đáp số và dừng nếu đáp án sai, phương án trùng, phương án nhiễu cũng đúng, hoặc một dạng có quá ít kiểu đề. Câu lí thuyết không tính được thì in ra để người đọc lại.

Cách nhập lên web: xem [hướng dẫn nhập kho](cau-hoi/toan-9/huong-dan-nhap-kho.md).

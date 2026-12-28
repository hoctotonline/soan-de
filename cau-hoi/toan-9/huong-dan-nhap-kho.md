# Hướng dẫn nhập đề Toán 9 vào kho Gia sư tốt

Tệp này dành cho người nhận việc nhập đề, kể cả khi chưa biết gì về repo. Làm lần lượt từ trên xuống.

**Việc cần làm:** đưa 500 câu trắc nghiệm Toán 9 trong thư mục này vào "Kho câu hỏi" của trang quản trị <https://admin.hoctot.online/staff>, đủ kỹ năng, họ câu, độ khó, lời giải, hình và mã bộ đề.

**Tình trạng ngày 28/12/2026:** cả 500 câu đã ở trong kho. 328 câu không hình đã được duyệt. 172 câu có hình nhập chiều 28/12, được duyệt tối cùng ngày. Kho Toán 9 có 1.290 câu, gồm 500 câu này và 790 câu biến thể đang chờ duyệt. Chỉ làm theo các bước dưới đây khi phải nhập lại, hoặc khi nhập bộ mới soạn theo cùng cách.

## 1. Những điều không được làm

- **Không tự duyệt câu.** Câu vừa nhập ở trạng thái "Chờ duyệt". Duyệt xong thì học sinh nhận câu ngay, nên bước duyệt do người dùng làm.
- **Không nhập mật khẩu hay mã đăng nhập thay người dùng.** Người dùng tự đăng nhập. Không in, chép hay gửi mã ghép máy và tệp `~/.gst-nhap/khoa.json`.
- **Không gỡ, không ghi đè câu có sẵn trong kho.** Ngoài các bộ 901 đến 914, kho còn 790 câu biến thể và có thể có câu người dùng tự thêm. Tất cả để nguyên.
- **Không sửa tay** tệp `.xlsx`, `.zip`, và không sửa chữ của đề trên web. Thấy câu sai thì để riêng câu đó và báo lại.
- **Không nhập khi máy chủ đang cập nhật bản mới.** Hỏi người dùng nếu không chắc.

## 2. Có những tệp nào

Mã khối môn là `MATH-9`. Mọi câu có bốn phương án và đúng một đáp án đúng.

| Bộ đề số | Học kì | Câu không hình, tệp Excel | Câu có hình, tệp .zip | Tổng |
| --- | --- | --- | --- | ---: |
| 901, 902, 903, 904 | có sẵn trong tệp | `toan9-100-cau.xlsx`: 100 câu | không có | 100 |
| 911 | 1 | `bo-hk1/nhap-1-cau-khong-hinh.xlsx`: 54 câu | `bo-911-46-cau-co-hinh.zip` | 100 |
| 912 | 2 | `bo-hk2/nhap-1-cau-khong-hinh.xlsx`: 41 câu | `bo-912-59-cau-co-hinh.zip` | 100 |
| 913 | 1 | `bo-hk1b/nhap-1-cau-khong-hinh.xlsx`: 71 câu | `bo-913-29-cau-co-hinh.zip` | 100 |
| 914 | 2 | `bo-hk2b/nhap-1-cau-khong-hinh.xlsx`: 62 câu | `bo-914-38-cau-co-hinh.zip` | 100 |

Bốn tệp .zip không nằm trong repo, tạo bằng một lệnh ở mục 4. Mỗi tệp chứa bảng câu, ảnh và hình vẽ lại dùng cho video, bài tương tác. Kỹ năng, họ câu, độ khó, lời giải, lí do sai đều có sẵn, nên nhập một lần là đủ.

| Bước | Việc | Ai làm |
| --- | --- | --- |
| A | Nhập năm tệp Excel câu không hình | Người nhập |
| B | Đóng gói rồi nhập bốn tệp .zip câu có hình | Người nhập |
| C | Đếm lại theo bộ đề, mở xem hình | Người nhập |
| D | Duyệt câu | Người dùng |

Không cần đưa tệp Word `nhap-2` lên web, không cần phân loại bằng tay và không cần duyệt hai lần như cách cũ. Tệp Word vẫn giữ để in hoặc sửa đề. Đừng nhập thẳng `nhap-3`, tệp này chỉ là nguồn để đóng gói.

**Chỉ dùng bản tệp mới nhất trong repo.** Họ câu không đổi được sau khi duyệt, nên chạy `git pull` trước khi nhập hoặc đóng gói.

## 3. Bước A: nhập câu không hình

Nên dùng lệnh. Trước đây Claude điều khiển Chrome không chọn được tệp Excel trên máy người dùng, còn cách dùng lệnh thì không cần chọn tệp trong trình duyệt.

### Chuẩn bị, một lần

1. Máy cần Node.js 20 trở lên (`node --version`).
2. Người dùng đăng nhập trang quản trị, mở **Kho câu hỏi**, chọn **Khối lớp 9**, **Môn Toán**, mở thẻ **Nhập tệp**. Dưới cùng có mục **Nhập và duyệt bằng lệnh, không cần trình duyệt**.
3. Tải `gst-nhap.mjs` ở mục đó, để vào thư mục `cau-hoi/toan-9/`.
4. Người dùng đặt **Tên máy**, để trống ô **Cho phép duyệt câu**, bấm **Lấy mã ghép máy**. Mã dùng một lần, hết hạn sau 10 phút.
5. Người dùng chạy `node gst-nhap.mjs ghep` rồi tự dán mã. Máy dùng được 30 ngày.
6. Chạy `node gst-nhap.mjs mon` và xác nhận có `MATH-9`.

### Nhập thử tệp đầu tiên

```sh
node gst-nhap.mjs xem  toan9-100-cau.xlsx --mon MATH-9
```

`xem` chỉ kiểm, không ghi gì. Kết quả đúng là 100 dòng, 0 lỗi, hầu hết là "mới". Đúng thì nhập:

```sh
node gst-nhap.mjs nhap toan9-100-cau.xlsx --mon MATH-9
```

Lệnh hỏi lại trước khi ghi. Nhập xong, mở **Kho câu hỏi → Bộ đề** và xem các bộ 901, 902, 903, 904, mỗi bộ có 25 câu. Mở vài câu xem công thức, đáp án và lời giải hiện đúng. **Nếu khác thì dừng lại và báo, chưa nhập tiếp.**

### Nhập bốn tệp còn lại

Với từng tệp, chạy `xem` trước, thấy đúng số dòng và 0 lỗi thì chạy `nhap`:

```sh
node gst-nhap.mjs xem  bo-hk1/nhap-1-cau-khong-hinh.xlsx  --mon MATH-9   # 54 dòng
node gst-nhap.mjs nhap bo-hk1/nhap-1-cau-khong-hinh.xlsx  --mon MATH-9
node gst-nhap.mjs xem  bo-hk1b/nhap-1-cau-khong-hinh.xlsx --mon MATH-9   # 71 dòng
node gst-nhap.mjs nhap bo-hk1b/nhap-1-cau-khong-hinh.xlsx --mon MATH-9
node gst-nhap.mjs xem  bo-hk2/nhap-1-cau-khong-hinh.xlsx  --mon MATH-9   # 41 dòng
node gst-nhap.mjs nhap bo-hk2/nhap-1-cau-khong-hinh.xlsx  --mon MATH-9
node gst-nhap.mjs xem  bo-hk2b/nhap-1-cau-khong-hinh.xlsx --mon MATH-9   # 62 dòng
node gst-nhap.mjs nhap bo-hk2b/nhap-1-cau-khong-hinh.xlsx --mon MATH-9
```

Bộ đề số, học kì, chương, kỹ năng, họ câu đã có trong tệp, không cần thêm lựa chọn nào.

### Các cột "Lỗi khi chọn A" đến "Lỗi khi chọn D"

Tệp `nhap-1` và bảng trong tệp .zip của bốn bộ học kì có thêm bốn cột ở cuối, ghi vì sao học sinh chọn nhầm từng đáp án sai. Ô của đáp án đúng để trống. Tệp 100 câu đầu tiên chưa có các cột này.

- Web chưa cập nhật thì lệnh báo "Không đọc cột: Lỗi khi chọn A, …" rồi vẫn nhập đủ phần còn lại. Không phải lỗi, cứ nhập tiếp.
- Web cập nhật rồi thì tải lại `gst-nhap.mjs` (từ bản 1.2.0). Câu đã nhập từ trước, muốn thêm lí do sai thì chạy lại `nhap` với đúng tệp đó và `--trung ghi-de`. Xem trước bằng `xem`: các dòng phải là "trùng". Câu không đổi bản nên không phải duyệt lại.
- Chưa có giáo viên đọc các lí do này. Sửa từng câu ở trang câu, mục "Lí do sai của từng đáp án".

### Gặp dòng "trùng"

Mặc định lệnh bỏ qua dòng trùng. Tìm câu đó trong **Kho câu hỏi** và xem mã bộ đề:

- Bộ đề từ 901 đến 914: câu đã nhập từ lần trước. Bỏ qua là đúng.
- Không thuộc các bộ này: đó là một câu có sẵn trong kho. Đừng ghi đè. Thêm câu của ta thành câu mới bằng cách nhập tệp trên trình duyệt và chọn **Thêm thành câu mới** cho riêng dòng đó. Chỉ làm một lần.

### Nếu không dùng được lệnh

Vẫn ở thẻ **Nhập tệp**, chọn **Câu hỏi**, nhờ người dùng chọn tệp, để trống Bộ đề số, Chương, Học kì, bấm **Kiểm tệp**, xem các nhóm "Mới", "Trùng", "Có lỗi", rồi bấm **Nhập N câu hỏi**. Kết quả giống như dùng lệnh.

## 4. Bước B: nhập câu có hình

### Đóng gói

Máy cần Python 3 và gói `openpyxl`. Ở thư mục gốc của repo:

```sh
python3 cong-cu/goi_cau_co_hinh.py ~/goi-toan-9
```

Lệnh tạo bốn tệp .zip rồi tự đọc lại từng tệp và so với nguồn. Dòng cuối phải là `Tổng 172 câu. Khớp nguồn hết.` Khác thế thì dừng và báo lại. Không mở tệp .zip ra sửa tay.

### Nhập trên trình duyệt, nên dùng

1. Mở **Kho câu hỏi**, chọn **Khối lớp 9**, **Môn Toán**, thẻ **Nhập tệp**, chọn **Câu hỏi**.
2. Chọn **một** tệp .zip, bắt đầu bằng bộ 913 vì ít câu nhất. Mỗi tệp tối đa 20 MB. Để trống Bộ đề số, Chương, Học kì.
3. Bấm **Kiểm tệp**. Số câu mới phải đúng bảng dưới, 0 trùng, 0 lỗi.
4. Bấm **Nhập N câu hỏi**, chờ báo xong rồi mới chọn tệp kế tiếp.

| Bộ đề | 913 | 914 | 911 | 912 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| Số câu mới | 29 | 38 | 46 | 59 | 172 |

Xong bộ 913 thì mở một câu, xem hình có hiện không, rồi mới nhập ba bộ còn lại.

### Nhập bằng lệnh

Dùng khi máy đã ghép ở mục 3. Tải lại `gst-nhap.mjs` bản mới nhất, giải nén từng tệp .zip vào một thư mục riêng rồi chạy trong thư mục đó:

```sh
node gst-nhap.mjs xem  bo-913.xlsx --mon MATH-9 --hinh hinh --hinh-ve hinh-ve-lai.json
node gst-nhap.mjs nhap bo-913.xlsx --mon MATH-9 --hinh hinh --hinh-ve hinh-ve-lai.json
```

### Nếu có câu "trùng"

Câu đó đã được nhập từ trước. Bỏ qua, không ghi đè.

## 5. Bước C: kiểm đã vào đủ

Mở **Kho câu hỏi → Lớp 9, Toán → Bộ đề**:

| Bộ đề | 901 | 902 | 903 | 904 | 911 | 912 | 913 | 914 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Số câu phải có | 25 | 25 | 25 | 25 | 100 | 100 | 100 | 100 | 500 |

- Kiểm lại từng tệp đã nhập, bằng **Kiểm tệp** hoặc `xem`: không còn dòng mới, không có lỗi. Kiểm xong thì thôi, đừng bấm nhập lại.
- Trong thẻ **Câu hỏi**, lọc **Có hình**: phải thấy 172 câu của bốn bộ 911 đến 914.
- Trong thẻ **Câu hỏi**, lọc **Chờ duyệt** và **Bị trả lại** để biết còn câu nào chưa xong.
- Mở mỗi bộ ít nhất năm câu, trong đó có câu có hình: hình hiện rõ, công thức đúng, đáp án khớp bảng đáp án trong `toan9-…-loi-giai.pdf`.

## 6. Bước D: người dùng duyệt

Báo cho người dùng biết đã nhập bao nhiêu câu, câu nào cần để lại, rồi chờ. Người dùng duyệt ở **Kho câu hỏi**, trạng thái **Chờ duyệt**. Câu có hình thì bấm **Xem và sửa** để thấy hình, lời giải và lí do sai trước khi duyệt.

Duyệt xong thì học sinh nhận câu ngay, và lúc đó mới tạo được video. Chưa ai tạo thử video hay bài tương tác từ câu nhập bằng .zip, nên hãy thử một câu trước khi làm cả loạt.

## 7. Khi gặp lỗi

| Hiện tượng | Cách xử lý |
| --- | --- |
| Mất mạng giữa chừng khi `nhap` | Chạy lại đúng lệnh cũ. Dòng đã nhập không bị thêm lần nữa. |
| Mã ghép hết hạn, khóa bị thu hồi hoặc quá 30 ngày | Nhờ người dùng lấy mã mới rồi `ghep` lại. |
| Lệnh báo không nhận kỹ năng `M9-…` | Danh mục trên web khác với tệp. Dừng, chép nguyên văn lỗi và báo lại. Không tự đổi mã. |
| Mất mạng khi nhập trên trình duyệt | Chọn lại đúng tệp đó và **Kiểm tệp**. Câu đã vào kho hiện là "trùng", nhập tiếp phần còn lại. |
| Nhập nhầm tệp | Dừng lại, báo người dùng. Không tự gỡ câu khỏi kho. |
| Báo lỗi ở ảnh hoặc hình vẽ lại | Chép nguyên văn lỗi, ghi số câu và báo lại. Không sửa tay `hinh-ve-lai.json`. |
| Mở câu có hình mà ảnh không hiện | Tải lại trang một lần. Vẫn không hiện thì ghi số câu và báo lại, chưa duyệt câu đó. |
| Thấy câu sai | Không duyệt câu đó. Ghi bộ, số câu, chỗ sai. Sửa ở `cong-cu/` theo README rồi xuất tệp mới. |

Lệnh kết thúc với mã 0 khi mọi dòng xong, mã 1 khi còn dòng cần xem.

## 8. Báo lại khi xong

Ghi số câu đã nhập theo từng bộ, số câu đang chờ duyệt, số câu có hình đã mở xem, các câu để lại kèm lý do, và chỗ nào trên web khác với hướng dẫn này. Sửa luôn tệp này nếu có bước không đúng thực tế.

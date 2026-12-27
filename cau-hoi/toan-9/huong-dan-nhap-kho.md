# Hướng dẫn nhập đề Toán 9 vào kho Gia sư tốt

Tệp này dành cho người nhận việc nhập đề, kể cả khi chưa biết gì về repo. Làm lần lượt từ trên xuống.

**Việc cần làm:** đưa 500 câu trắc nghiệm Toán 9 trong thư mục này vào "Kho câu hỏi" của trang quản trị <https://admin.hoctot.online/staff>, đủ kỹ năng, họ câu, độ khó, lời giải, hình và mã bộ đề.

**Tình trạng ngày 27/12/2026:** đã đọc và giải lại cả 500 câu. Một câu được viết lại cho rõ (câu 15 bộ 913), không câu nào phải bỏ. Chưa có câu nào được nhập lên web. Các bước dưới đây viết theo mã nguồn của web, chưa chạy thử trên web thật, vì vậy phải nhập thử một tệp trước (mục 3).

## 1. Những điều không được làm

- **Không tự duyệt câu.** Câu vừa nhập ở trạng thái "Chờ duyệt". Duyệt xong thì học sinh nhận câu ngay, nên bước duyệt do người dùng làm.
- **Không nhập mật khẩu hay mã đăng nhập thay người dùng.** Người dùng tự đăng nhập. Không in, chép hay gửi mã ghép máy và tệp `~/.gst-nhap/khoa.json`.
- **Không gỡ, không ghi đè câu cũ trong kho.** Kho đã được dọn tối 26/12/2026, chỉ còn 15 câu đã ngừng dùng, để nguyên. Nếu thấy câu khác không thuộc các bộ 901 đến 914 thì đó là câu người dùng tự thêm, cũng để nguyên.
- **Không sửa tay** tệp `.xlsx`, `.docx`, và không sửa chữ của đề trên web. Thấy câu sai thì để riêng câu đó và báo lại.

## 2. Có những tệp nào

Mã khối môn là `MATH-9`. Mọi câu có bốn phương án và đúng một đáp án đúng.

| Bộ đề số | Học kì | Tệp Excel, câu không hình | Tệp Word, câu có hình | Tệp Excel bổ sung | Tổng |
| --- | --- | --- | --- | --- | ---: |
| 901, 902, 903, 904 | có sẵn trong tệp | `toan9-100-cau.xlsx`: 100 câu | không có | không có | 100 |
| 911 | 1 | `bo-hk1/nhap-1-…xlsx`: 54 câu | `bo-hk1/nhap-2-…docx`: 46 câu | `bo-hk1/nhap-3-…xlsx`: 46 dòng | 100 |
| 912 | 2 | `bo-hk2/nhap-1-…xlsx`: 41 câu | `bo-hk2/nhap-2-…docx`: 59 câu | `bo-hk2/nhap-3-…xlsx`: 59 dòng | 100 |
| 913 | 1 | `bo-hk1b/nhap-1-…xlsx`: 71 câu | `bo-hk1b/nhap-2-…docx`: 29 câu | `bo-hk1b/nhap-3-…xlsx`: 29 dòng | 100 |
| 914 | 2 | `bo-hk2b/nhap-1-…xlsx`: 62 câu | `bo-hk2b/nhap-2-…docx`: 38 câu | `bo-hk2b/nhap-3-…xlsx`: 38 dòng | 100 |

Tên đầy đủ: `nhap-1-cau-khong-hinh.xlsx`, `nhap-2-cau-co-hinh.docx`, `nhap-3-bo-sung-cho-cau-co-hinh.xlsx`. Mỗi bộ có hình còn một tệp `hinh-ve-lai.json`, là hình vẽ lại của đúng các câu trong `nhap-2`, dùng ở bước B2.

Vì sao có ba tệp: tệp Excel không đưa được hình lên web, nên câu có hình phải đi bằng Word. Tệp Word lại không chở được độ khó, thời gian, chương, nên cần tệp Excel thứ ba để bổ sung.

**Thứ tự chung.** Phải theo đúng thứ tự này, vì bước B dùng các họ câu do bước A tạo ra, bước D chỉ chạy được sau khi câu có hình đã được duyệt, còn hình vẽ lại phải xong ở bước B2, **trước** bước C.

| Bước | Việc | Ai làm |
| --- | --- | --- |
| A | Nhập năm tệp Excel câu không hình | Người nhập |
| B | Tải bốn tệp Word, kiểm nội dung, phân loại | Người nhập |
| B2 | Gắn hình vẽ lại vào câu có hình, so với đề | Người nhập; người dùng chọn cách gắn và duyệt lời giải kèm hình |
| C | Duyệt câu của bước A và B | Người dùng |
| D | Nhập bốn tệp `nhap-3`, chọn ghi đè | Người nhập |
| E | Duyệt lần nữa các câu vừa bổ sung, xem hình vẽ lại còn không | Người dùng |
| F | Đếm lại theo bộ đề | Người nhập |

**Chỉ dùng bản tệp mới nhất trong repo.** Bản tải về trước đó thì bỏ, kể cả bản sáng 27/12/2026: các tệp Excel đã được xuất lại với 41 họ câu mới, mà họ câu thì không đổi được sau khi duyệt. Trước khi nhập, chạy `git pull` rồi thử `ls bo-*/hinh-ve-lai.json`, phải thấy đủ bốn tệp.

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

Tám tệp `nhap-1` và `nhap-3` của bốn bộ học kì có thêm bốn cột ở cuối, ghi vì sao học sinh chọn nhầm từng đáp án sai. Ô của đáp án đúng để trống. Tệp 100 câu đầu tiên chưa có các cột này.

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

Lệnh `gst-nhap.mjs` không nhận tệp Word. Phần này làm trên trình duyệt. Nếu không tự chọn được tệp, nhờ người dùng kéo tệp vào ô.

### Tải tệp

Mở **Nhập đề** (`/staff/imports`). Học kì chọn chung cho cả lần gửi, nên gửi hai lần:

| Lần gửi | Tệp | Mã chương trình | Học kì | Bộ đề số, đặt cho từng tệp |
| --- | --- | --- | --- | --- |
| 1 | `bo-hk1/nhap-2-…docx`, `bo-hk1b/nhap-2-…docx` | `MATH-9` | 1 | 911 và 913 |
| 2 | `bo-hk2/nhap-2-…docx`, `bo-hk2b/nhap-2-…docx` | `MATH-9` | 2 | 912 và 914 |

Các tệp Word trùng tên nhau, nên kéo từng tệp một và đặt số bộ ngay. Ô **Nguồn quyền sử dụng** ghi "đề tự soạn". Bấm **Tải lên**.

Nên gửi thử riêng tệp nhỏ nhất, `bo-hk1b/nhap-2-cau-co-hinh.docx` (29 câu), làm hết bước B cho tệp đó, thấy ổn rồi mới gửi ba tệp kia.

Chờ trạng thái **Chờ kiểm nội dung**. Số câu đọc được phải là 46, 29, 59, 38 cho 911, 913, 912, 914. Thiếu câu thì báo lại, đừng nhập câu đó bằng tay.

### Kiểm nội dung

Mở **Kiểm nội dung** (`/staff/check`). So từng câu với tệp gốc hoặc với `toan9-…-de.pdf` cùng thư mục: đủ hình, hình đúng câu, bốn phương án, đáp án đúng.

- Câu đúng: bấm xác nhận. Câu không có cờ có thể xác nhận cả loạt sau khi đã xem. Xác nhận rồi thì không sửa ở đây được nữa.
- **Không sửa chữ của đề hay phương án.** Tệp `nhap-3` nhận ra câu theo đúng nội dung đề, sửa một chữ là không khớp nữa.
- Câu hiện sai: chưa xác nhận, ghi số câu và báo lại.

### Phân loại

Sau khi xác nhận, máy tự phân loại từng câu. Mở **Câu hỏi đã nhập** (`/staff/questions`) và lọc `MATH-9`.

- Thẻ **Chưa phân loại**: câu nào máy giữ lại thì bấm **Phân loại**, chọn theo bảng [phan-loai-cau-co-hinh.md](phan-loai-cau-co-hinh.md) (kỹ năng chính, kỹ năng phụ, độ khó, thời gian, họ câu), rồi bấm **Lưu phân loại**.
- Tìm họ câu bằng đúng tên trong bảng. Có **8 họ** phải chọn **Tạo họ mới**, đã đánh dấu **(tạo mới)** trong bảng ở câu đầu tiên dùng họ đó; các câu sau chọn lại đúng họ vừa tạo. Chép đúng từng chữ, vì tên họ tạo xong thì chưa sửa được.
- Bỏ đánh dấu ô "Dùng họ này cho cả các câu cùng dạng", trừ khi mọi câu cùng dạng đều có họ đó trong bảng.
- Thẻ **Đã phân loại**: so họ câu do máy chọn với bảng. **Họ câu không đổi được sau khi duyệt.** Câu nào sai họ thì ghi lại cho người dùng để chưa duyệt câu đó. Kỹ năng chính, độ khó và thời gian sai thì không sao, bước D sẽ sửa.

### Bước B2: vẽ lại hình, làm trước khi duyệt câu

Video và bài tương tác không dùng được ảnh trong tệp Word. Chúng cần **hình vẽ lại** đã được duyệt cùng lời giải. Câu có ảnh mà vào kho khi chưa có hình vẽ lại thì không tạo được video hay bài tương tác, và trong kho không gắn thêm được cho loại câu này. Vì vậy phải làm xong bước này rồi mới sang bước C.

Hình vẽ lại của cả 172 câu **đã có sẵn** trong `hinh-ve-lai.json` của từng bộ, kể cả câu thống kê và câu chọn "Hình 1" đến "Hình 4". Trang quản trị chưa có nút nạp tệp này, và hai cách dưới đây đều chưa thử trên web thật. Hỏi người dùng muốn dùng cách nào.

**Cách 1: gắn hình có sẵn qua API.** Nên dùng, vì hình đã được kiểm và không tốn lượt Claude hay Codex.

1. Cần phiên đăng nhập Staff của người dùng. Người dùng tự đăng nhập. Không xin, chép hay lưu mật khẩu và mã phiên.
2. Với từng câu, gọi `GET /v1/imports/{id}/questions/{sourceItemId}/solution`, so đề trả về với câu có cùng mã trong `toan9-….json` (`Mã` ở tệp này là `ma` ở `hinh-ve-lai.json`) để chắc là đúng câu, và lấy `version`.
3. Gọi `PUT` cùng đường dẫn, gửi `version` vừa lấy, `lines` và `drawing` của câu trong `hinh-ve-lai.json`, và `steps` là `loiGiai` của câu trong `toan9-….json`. Phải gửi kèm `steps`, nếu không lời giải đang có sẽ mất. Không gửi `approve`, việc duyệt để người dùng làm.
4. Làm một câu trước, mở câu đó trên web xem hình hiện đúng rồi mới làm tiếp.

**Cách 2: nhờ máy của Staff vẽ lại từ ảnh.** Dùng khi cách 1 không chạy được. Cần một máy đã nối ở trang **Video lời giải** (`/staff/videos`), đang mở công cụ và đã đăng nhập Claude hoặc Codex. Mỗi câu tốn một lượt dùng của người dùng, nên hỏi trước khi gửi cả loạt.

1. Mở **Câu hỏi đã nhập** (`/staff/questions`), lọc `MATH-9`, xem câu của tệp vừa phân loại.
2. Bấm **Nhờ máy soạn nháp cả trang**, chọn máy, bấm **Soạn nháp N câu**. Muốn thử một câu thì mở **Mô tả hình và lời giải** ở câu đó rồi bấm **Nhờ máy đọc đề, soạn nháp**.
3. Hình sai thì bấm **Nhờ máy soạn lại** một lần. Cách này không vẽ được 19 câu có hình là bảng hoặc biểu đồ thống kê, các câu đó chỉ gắn được bằng cách 1.

**Xem và duyệt hình, cả hai cách**

1. Mở **Mô tả hình và lời giải** ở từng câu, xem mục **Hình vẽ lại, dùng trong video và bài tương tác**. So với hình của đề: tên điểm, số đo, chỗ vuông góc, song song, nét khuất.
2. Hình đúng thì người dùng bấm **Duyệt lời giải**. Nút này duyệt luôn hình vẽ lại, và **không** đưa câu tới học sinh.
3. Hình sai hoặc trống thì ghi số câu và để câu đó lại, chưa duyệt ở bước C. Duyệt câu khi không có hình vẽ lại thì học sinh vẫn làm được nhưng câu sẽ không có video, nên hỏi người dùng trước.

**Thử trước với bộ 913.** Làm trọn 29 câu của bộ này đến hết bước E, rồi tạo thử một video và một bài tương tác từ một câu có hình. Được cả hai thì mới làm ba bộ còn lại.

## 5. Bước C: người dùng duyệt

Chỉ duyệt câu có hình khi đã xong bước B2.

Báo cho người dùng biết đã nhập bao nhiêu câu, câu nào cần để lại, rồi chờ. Người dùng duyệt câu của bước A ở **Kho câu hỏi**, trạng thái **Chờ duyệt**, và câu có hình ở **Nhập đề → tên tệp → Câu nháp**. Nếu web báo "Bấm Tải hình trước" thì mở câu, tải hình cho hiện ra rồi duyệt lại.

## 6. Bước D: bổ sung cho câu có hình

Chỉ làm khi câu có hình của bộ đó đã được duyệt. Lần này các dòng phải hiện là **trùng**, vì câu đã có trong kho, và phải chọn ghi đè:

```sh
node gst-nhap.mjs xem  bo-hk1b/nhap-3-bo-sung-cho-cau-co-hinh.xlsx --mon MATH-9
node gst-nhap.mjs nhap bo-hk1b/nhap-3-bo-sung-cho-cau-co-hinh.xlsx --mon MATH-9 --trung ghi-de
```

`xem` phải báo 29 dòng trùng (có thể có vài dòng "không đổi gì"), 0 dòng mới, 0 lỗi. Làm tương tự với `bo-hk1` (46), `bo-hk2` (59), `bo-hk2b` (38).

- Dòng báo lỗi "Đề có dấu ⟦hình:…⟧ của một hình mà câu này không có": câu đó chưa được duyệt, hoặc chữ của đề đã bị sửa. Tìm câu đó và xử lý trước, rồi chạy lại `xem`.
- Ghi đè giữ nguyên hình, họ câu và kỹ năng phụ. Hình vẽ lại chỉ được giữ khi đề trong `nhap-3` giống hệt đề trong kho từng chữ, đây là lý do không được sửa đề ở bước B. Tệp bổ sung kỹ năng chính, độ khó, thời gian, chương, học kì, bộ đề và lời giải.
- `--trung ghi-de` chỉ dùng cho các tệp `nhap-3`. Không dùng cho tệp nào khác.

**Bước E:** ghi đè tạo ra bản mới chờ duyệt. Học sinh vẫn thấy bản cũ cho đến khi người dùng duyệt lần nữa. Trước khi duyệt cả bộ, mở thử hai câu có hình và xem còn tạo được video không. Nếu web báo câu có hình chưa dùng được thì hình vẽ lại đã mất: dừng và báo lại, chưa duyệt tiếp.

## 7. Bước F: kiểm đã vào đủ

Mở **Kho câu hỏi → Lớp 9, Toán → Bộ đề**:

| Bộ đề | 901 | 902 | 903 | 904 | 911 | 912 | 913 | 914 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Số câu phải có | 25 | 25 | 25 | 25 | 100 | 100 | 100 | 100 | 500 |

- Chạy lại `xem` với từng tệp `nhap-1`, `nhap-3` và `toan9-100-cau.xlsx`: không còn dòng mới, không có lỗi.
- Trong thẻ **Câu hỏi**, lọc **Chờ duyệt** và **Bị trả lại** để biết còn câu nào chưa xong.
- Mở mỗi bộ ít nhất năm câu, trong đó có câu có hình: hình hiện rõ, công thức đúng, đáp án khớp bảng đáp án trong `toan9-…-loi-giai.pdf`.

## 8. Khi gặp lỗi

| Hiện tượng | Cách xử lý |
| --- | --- |
| Mất mạng giữa chừng khi `nhap` | Chạy lại đúng lệnh cũ. Dòng đã nhập không bị thêm lần nữa. |
| Mã ghép hết hạn, khóa bị thu hồi hoặc quá 30 ngày | Nhờ người dùng lấy mã mới rồi `ghep` lại. |
| Lệnh báo không nhận kỹ năng `M9-…` | Danh mục trên web khác với tệp. Dừng, chép nguyên văn lỗi và báo lại. Không tự đổi mã. |
| Tệp Word đứng quá 30 phút ở **Đang đọc tệp** | Bấm **Đọc lại** một lần. Vẫn đứng thì báo lại. |
| Tải nhầm tệp hoặc nhầm số bộ | Bộ đề số và học kì sửa được ở trang của lần nhập đó. **Xoá lần nhập** là xoá hẳn, nên hỏi người dùng trước. |
| Máy soạn nháp báo lỗi hoặc đứng lâu | Xem máy còn mở công cụ và còn lượt dùng Claude hoặc Codex không, rồi nhờ lại. Bấm **Thôi nhờ máy** nếu muốn hủy. |
| Câu đã duyệt mà chưa có hình vẽ lại | Trong kho không thêm được. Ghi số câu và báo lại, đừng xoá hay nhập lại câu. |
| Thấy câu sai | Không duyệt câu đó. Ghi bộ, số câu, chỗ sai. Sửa ở `cong-cu/` theo README rồi xuất tệp mới. |
| Gửi hình vẽ lại bị báo `DRAWING_INVALID` | Đừng sửa tay `hinh-ve-lai.json`. Ghi số câu và lý do web trả về rồi báo lại. |

Lệnh kết thúc với mã 0 khi mọi dòng xong, mã 1 khi còn dòng cần xem.

## 9. Báo lại khi xong

Ghi số câu đã nhập theo từng bộ, số câu đang chờ duyệt, số câu đã có hình vẽ lại, các câu để lại kèm lý do, và chỗ nào trên web khác với hướng dẫn này. Sửa luôn tệp này nếu có bước không đúng thực tế.

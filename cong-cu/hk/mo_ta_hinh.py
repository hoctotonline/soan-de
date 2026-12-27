"""Lời tả hình (người khiếm thị nghe thay cho hình), dòng dữ kiện và vị trí nhãn sửa tay của 172 hình vẽ lại.
Lời tả chỉ nói điều nhìn thấy trên hình, không nói đáp án."""
def _doc(bo, chu): return {f"T9-{bo}-{d[:3]}": d[4:].strip() for d in chu.strip().splitlines()}
MO_TA = {
**_doc("HK1", """
005 Mặt phẳng toạ độ có hai đường thẳng d₁ và d₂ cắt nhau; d₁ đi xuống từ trái sang phải, d₂ đi lên.
016 Đoạn đường AB dài 210 km; xe thứ nhất đi từ A, xe thứ hai đi từ B, hai mũi tên hướng vào nhau.
017 Mảnh vườn hình chữ nhật chiều dài x (m), chiều rộng y (m); nét đứt là mảnh vườn sau khi đổi kích thước.
022 Sân hình chữ nhật 20 m và 14 m, lối đi rộng x chạy quanh bên trong, phần còn lại ở giữa ghi 160 m².
026 Biển báo giao thông hình tròn viền đậm, ở giữa ghi số 50.
033 Tam giác có ba cạnh ghi x, x + 3 và 11.
037 Hình vuông ABCD chia thành ba hình chữ nhật đứng, mỗi hình ghi 12 cm².
043 Hai hình vuông đặt cạnh nhau trên đoạn AB, hình bên trái ghi 12 m², hình bên phải ghi 27 m².
050 Hình lập phương có cạnh ghi a.
052 Tam giác ABC có dấu góc vuông tại A.
054 Tam giác MNP vuông tại M, cạnh MN ghi 5, MP ghi 12, NP ghi 13.
056 Lưới ô vuông có một tam giác vuông: cạnh ngang 4 ô, cạnh đứng 3 ô; góc α nằm giữa cạnh ngang và cạnh huyền.
058 Tam giác ABC vuông tại A, đường cao AH ghi 12 cm, đoạn BH ghi 9 cm.
060 Tam giác ABC vuông tại A, cạnh BC ghi a, AC ghi b, AB ghi c.
061 Tam giác ABC vuông tại A, cạnh AB ghi 5 cm, BC ghi 10 cm.
062 Tam giác ABC vuông tại A, góc B ghi 60°, cạnh BC ghi 14 cm.
063 Tam giác DEF vuông tại D, cạnh DE ghi 6 cm, góc F ghi 30°.
064 Thang dài 5 m dựa vào bức tường thẳng đứng, góc giữa thang và mặt đất ghi 65°.
065 Tam giác ABC vuông tại A, cạnh AB ghi 7 cm, AC ghi 9 cm.
066 Con dốc là tam giác vuông: mặt dốc dài 50 m, đỉnh cao 4 m, góc giữa mặt dốc và mặt đất ghi α.
067 Người đứng cách gốc cây 20 m, mắt cao 1,6 m; tia nhìn tới ngọn cây tạo với phương ngang góc 35°.
068 Ngọn hải đăng cao 60 m, đỉnh A; hai thuyền B và C ở cùng một phía trên mặt biển, B gần hơn. Góc hạ từ A tới B ghi 50°, tới C ghi 30°.
069 Tam giác ABC có góc B 45°, góc C 30°, đường cao AH ghi 6 cm.
070 Hình thang ABCD vuông tại A và D, đáy AB ghi 4 cm, đáy CD ghi 9 cm, cạnh AD ghi 5 cm.
071 Hệ trục Oxy và đường tròn tâm O bán kính 5; bốn điểm M, N, P, Q nằm quanh đường tròn.
075 Đường tròn tâm O có ba dây AB, CD, EF; dây AB đi qua O.
076 Đường tròn tâm O có hai bán kính OA, OB, góc AOB ghi 100°.
077 Đường tròn tâm O, dây AB, bán kính OA ghi 10 cm, OH vuông góc với AB tại H.
078 Mặt đồng hồ chỉ 4 giờ: kim phút chỉ số 12, kim giờ chỉ số 4.
079 Đường tròn tâm O có dây AB và hai bán kính OA, OB.
080 Vòm cầu là một cung tròn, nhịp AB ghi 24 m, đoạn CH từ đỉnh vòm C xuống AB ghi 8 m.
082 Đường tròn tâm O, bán kính OA ghi 10 cm, góc AOB ghi 72°, cung AB được tô đậm.
083 Đường tròn tâm O, hình quạt AOB được tô màu, bán kính OA ghi 9 cm, góc AOB ghi 40°.
084 Hai đường tròn cùng tâm O bán kính 7 cm và 4 cm, phần giữa hai đường tròn được gạch chéo.
086 Quạt giấy xoè góc 140°, bán kính ngoài 24 cm, phần nan không dán giấy có bán kính 9 cm; phần giấy được gạch chéo.
087 Khu vườn hình chữ nhật 12 m và 8 m; vòi nước ở góc A phun một phần tư hình tròn bán kính 6 m.
088 Hình vuông ABCD cạnh 8 cm, cung tròn tâm A nối B với D và nửa đường tròn đường kính AB; phần giữa hai đường cong được gạch chéo.
089 Hai đường tròn cùng tâm O; dây AB của đường tròn lớn chạm đường tròn nhỏ tại H; phần giữa hai đường tròn được gạch chéo.
090 Bốn hình, mỗi hình có đường tròn tâm O và đường thẳng a ở một vị trí khác nhau.
091 Từ điểm M kẻ hai tiếp tuyến MA, MB tới đường tròn tâm O; có các đoạn OA, OB, OM.
092 Đường tròn tâm O, tiếp tuyến MA tại A, OA ghi 8 cm, OM ghi 17 cm.
094 Từ điểm M kẻ hai tiếp tuyến MA, MB tới đường tròn tâm O, góc AMB ghi 56°.
096 Trái Đất là đường tròn tâm O bán kính 6 370 km; vệ tinh ở điểm M bên ngoài, MA là tiếp tuyến tại A.
097 Đường tròn tâm I nằm trong tam giác ABC, chạm AB tại D, BC tại E, CA tại F.
098 Bốn hình, mỗi hình có hai đường tròn ở một vị trí tương đối khác nhau.
100 Ba đường tròn tâm A, B, C đôi một chạm nhau; ba tâm nối thành tam giác ABC.
"""),
**_doc("HK2", """
003 Parabol đỉnh O, bề lõm quay lên, đi qua điểm (−1; 1) và điểm (2; 4).
005 Parabol đỉnh O, bề lõm quay xuống, đi qua điểm M có hoành độ 2 và tung độ −2.
006 Parabol y = x² và đường thẳng d đi lên từ trái sang phải, hai đường cắt nhau tại hai điểm.
009 Cổng parabol đỉnh O, bề lõm quay xuống, cao 8 m, chân cổng rộng 8 m; đoạn ngang ở độ cao 6 m ghi dấu hỏi.
022 Hình chữ nhật chiều rộng x (cm), chiều dài x + 5 (cm), bên trong ghi 84 cm².
025 Tấm tôn hình vuông cạnh x (dm), ở bốn góc có bốn hình vuông cạnh 3 dm được tô màu, nét đứt là đường gấp.
026 Tam giác vuông có hai cạnh góc vuông ghi x và x + 7 (cm), cạnh huyền ghi 17 cm.
027 Biểu đồ quạt về các loại sách: Truyện 40%, Khoa học 30%, Lịch sử 20%, Ngoại ngữ 10%.
028 Biểu đồ đoạn thẳng số cây trồng: tháng 1 là 15, tháng 2 là 25, tháng 3 là 20, tháng 4 là 40, tháng 5 là 45.
030 Bảng tần số: số con 0, 1, 2, 3, 4 ứng với số gia đình 2, 9, 14, 4, 1.
031 Biểu đồ cột: 0 bàn có 3 trận, 1 bàn có 5 trận, 2 bàn có 7 trận, 3 bàn có 3 trận, 4 bàn có 2 trận.
032 Bảng tần số: điểm 5, 6, 7, 8, 9 ứng với số học sinh 4, 6, x, y, 12.
038 Biểu đồ cột ghép nhóm cân nặng: 40 đến 45 có 7 học sinh, 45 đến 50 có 13, 50 đến 55 có 9, 55 đến 60 có 5.
039 Bảng ghép nhóm chiều cao: [150; 155) có 6 học sinh, [155; 160) có 14, [160; 165) có 12, [165; 170) có 8.
040 Biểu đồ tần số tương đối thời gian tự học: 0 đến 30 phút 15%, 30 đến 60 phút 30%, 60 đến 90 phút 35%, 90 đến 120 phút 20%.
042 Biểu đồ cột ghép nhóm điểm thi: 2 đến 4 có 4 học sinh, 4 đến 6 có 11, 6 đến 8 có 20, 8 đến 10 có 15.
047 Vòng quay chia thành 8 hình quạt bằng nhau đánh số từ 1 đến 8, có một mũi tên ở tâm.
052 Bảng ô vuông 4 hàng 4 cột. Ô tô màu: hàng một cột 1 và 4, hàng hai cột 3, hàng ba cột 2, hàng bốn cột 4.
053 Bốn hình, mỗi hình có đường tròn tâm O và một góc có đỉnh ở một vị trí khác nhau.
054 Đường tròn tâm O đường kính AB, điểm C trên đường tròn, góc CAB ghi 28°.
055 Bốn điểm A, B, C, D trên một đường tròn, có các đoạn AB, AC, BC, BD, CD.
056 Đường tròn tâm O, góc BOC ghi 130°, điểm A trên cung lớn BC, có hai đoạn AB, AC.
057 Bốn điểm A, B, C, D trên đường tròn, AC và BD cắt nhau tại I, góc ADB ghi 35°, góc CBD ghi 40°.
058 Tam giác ABC có ba đỉnh trên đường tròn tâm O, có hai bán kính OB, OC, góc OBC ghi 32°.
059 Đường tròn tâm O đường kính AB, C và D ở hai phía của AB, góc ADC ghi 55°.
060 Khung thành AB là một dây của đường tròn; M và N nằm trên đường tròn, K nằm bên trong; góc AMB ghi 36°.
061 Tam giác ABC có ba đỉnh trên đường tròn tâm O, tia phân giác góc A cắt đường tròn tại D; có các đoạn DB, DC, OD.
062 Nửa đường tròn đường kính AB, điểm C trên nửa đường tròn, AC ghi 6 cm, CH vuông góc với AB tại H.
063 Bốn hình, mỗi hình có một tam giác và đường tròn tâm O ở một vị trí khác nhau.
065 Tam giác ABC có ba đỉnh trên đường tròn tâm O, cạnh BC đi qua O.
067 Tam giác đều ABC có ba đỉnh trên đường tròn tâm O, cạnh BC ghi 12 cm, đoạn OA vẽ nét đứt.
068 Tam giác ABC vuông tại A, AB ghi 8 cm, AC ghi 15 cm; đường tròn tâm I nằm trong và chạm ba cạnh.
069 Khung gỗ hình tam giác đều, bên trong có đồng hồ tròn chạm cả ba cạnh; cạnh viền trong ghi dấu hỏi.
070 Đường tròn tâm I bán kính 2 cm nằm trong tam giác ABC và chạm ba cạnh; I nối với ba đỉnh bằng nét đứt.
071 Tam giác ABC vuông tại A, AB ghi 60 m, AC ghi 80 m.
072 Bốn hình, mỗi hình có đường tròn tâm O và một tứ giác ở một vị trí khác nhau.
073 Tứ giác ABCD có bốn đỉnh trên đường tròn tâm O, góc B ghi 112°.
074 Hình chữ nhật ABCD có bốn đỉnh trên đường tròn tâm O.
075 Hình vuông cạnh 6 cm có bốn đỉnh trên đường tròn tâm O.
077 Tứ giác ABCD có bốn đỉnh trên đường tròn tâm O, tia AB và tia DC cắt nhau tại M, góc BAD ghi 62°.
079 Tam giác ABC có hai đường cao BE, CF cắt nhau tại H, góc A ghi 64°.
080 Mặt bàn tròn đường kính 1,3 m, khăn trải hình chữ nhật có bốn đỉnh trên mép bàn, chiều dài khăn ghi 1,2 m.
081 Bốn hình: hình 1 là hình thoi, hình 2 là hình chữ nhật, hình 3 là hình lục giác, hình 4 là ngôi sao năm cánh.
082 Hình bát giác đều.
083 Tam giác ABC có ba đỉnh trên đường tròn tâm O; các đỉnh A, B, C theo chiều kim đồng hồ; mũi tên cong đi từ OA tới OB.
084 Lục giác đều ABCDEF có sáu đỉnh trên đường tròn tâm O, hai đoạn OA, OB vẽ nét đứt.
086 Cánh quạt có ba cánh giống nhau đặt đều quanh trục O.
087 Lục giác đều và ngũ giác đều chung cạnh AD; góc BDC ở ngoài hai hình ghi dấu hỏi.
088 Lục giác đều cạnh 10 cm, ba đường chéo qua tâm chia thành sáu tam giác.
089 Hình trụ có bán kính đáy r và chiều cao h.
090 Hình nón đỉnh S, tâm đáy O, đường kính đáy AB; có các đoạn SO, SA, SB, OA.
091 Hình trụ bán kính đáy 4 cm, chiều cao 11 cm.
092 Hình nón đỉnh S, bán kính đáy 6 cm, chiều cao 8 cm, đường sinh ghi l.
094 Đống cát hình nón chiều cao 1,5 m, bán kính đáy ghi r.
095 Hình cầu bán kính 5 cm.
097 Chụp đèn: phần dưới là hình trụ bán kính đáy 6 cm, cao 5 cm; phần trên là nửa hình cầu cùng bán kính.
098 Cây kem: vỏ hình nón cao 10 cm, bán kính miệng 3 cm, phía trên là nửa hình cầu cùng bán kính.
099 Cốc hình trụ đường kính trong 10 cm chứa nước, có 4 viên bi hình cầu chìm trong nước.
100 Hai hình trụ xếp chồng: (H₁) ở dưới, thấp và rộng; (H₂) ở trên, cao và hẹp.
"""),
**_doc("HK1B", """
003 Đường thẳng d đi qua điểm 2 trên trục tung và điểm 4 trên trục hoành.
016 Năm viên gạch chữ nhật ghép thành hình chữ nhật lớn cao 25 cm: hàng trên 2 viên nằm ngang, hàng dưới 3 viên dựng đứng.
059 Thùng hình lập phương có cạnh ghi a.
062 Hình chữ nhật ABCD, AB ghi 8 cm, BC ghi 6 cm, có đường chéo AC.
064 Tam giác MNP có dấu góc vuông tại M.
065 Tam giác ABC vuông tại A, góc B ghi 35°, cạnh BC ghi 20 cm.
066 Cột cờ thẳng đứng, bóng trên mặt đất dài 12 m, tia nắng tạo với mặt đất góc 40°.
067 Máy bay bay từ A theo đường thẳng dài 8 km tạo với mặt đất góc 25°; đoạn thẳng đứng ghi độ cao.
068 Hình thoi ABCD, cạnh AD ghi 6 cm, góc B ghi 120°, đường chéo AC vẽ nét đứt.
069 Hình chữ nhật ABCD, AB ghi 12 cm, BC ghi 5 cm, hai đường chéo cắt nhau tại O, góc BOC ghi dấu hỏi.
070 Cây gãy ở B: phần còn đứng AB vuông góc với mặt đất, ngọn cây chạm đất tại C, AC ghi 5 m, góc C ghi 30°.
071 Con dốc ABC: đoạn lên AB dài 450 m nghiêng 4°, đoạn xuống BC nghiêng 5° ghi dấu hỏi.
072 Tháp AH; hai điểm B, C trên mặt đất cùng phía với tháp cách nhau 30 m; góc nhìn đỉnh tháp tại B là 45°, tại C là 30°.
076 Hình chữ nhật ABCD có bốn đỉnh trên đường tròn, hai đường chéo cắt nhau tại O, hai cạnh ghi 8 cm và 6 cm.
078 Tam giác ABC có BD vuông góc với AC tại D, CE vuông góc với AB tại E, đoạn DE vẽ nét đứt.
079 Đường tròn tâm O, ba bán kính OA, OC, OB; điểm C nằm trên cung nhỏ AB.
081 Đường tròn tâm O đường kính AB, điểm C trên đường tròn, góc AOC ghi 80°, góc OCB ghi dấu hỏi.
082 Đường tròn tâm O, bán kính OC vuông góc với dây AB tại M, OA ghi 6 cm.
083 Mặt cắt ống nước là đường tròn tâm O bán kính 50 cm; mặt nước AB rộng 80 cm nằm dưới O, H là trung điểm của AB.
084 Bánh pizza hình tròn đường kính 32 cm chia thành 8 miếng bằng nhau, một miếng tô khác màu.
087 Con lắc dài 40 cm ở hai vị trí xa nhất hai bên, góc giữa hai vị trí ghi 36°, quả nặng vạch một cung.
088 Hình vuông cạnh 10 cm, bốn cung tròn tâm ở bốn đỉnh; phần ở giữa ngoài bốn cung được gạch chéo.
089 Đường tròn tâm O, hai bán kính OA, OB vuông góc, OB ghi 6 cm; phần giữa dây AB và cung nhỏ AB được gạch chéo.
092 Hệ trục Oxy và đường tròn tâm A, hoành độ của A là 3, tung độ là 4.
093 Từ điểm M kẻ hai tiếp tuyến MA, MB tới đường tròn tâm O; có các đoạn OA, OB, OM.
094 Hai tiếp tuyến MA, MB của đường tròn tâm O; tiếp tuyến tại I của cung nhỏ AB cắt MA tại D, MB tại E.
095 Nửa đường tròn tâm O đường kính AB; tiếp tuyến tại M cắt hai tiếp tuyến tại A, B lần lượt ở C, D; AC ghi 4 cm, BD ghi 9 cm.
099 Hai bánh răng là hai đường tròn chạm nhau, tâm O và O′, khoảng cách hai tâm ghi 12 cm.
100 Hai đường tròn tâm O và O′ cắt nhau tại A và B; OA ghi 15 cm, O′A ghi 13 cm; OO′ cắt AB tại H.
"""),
**_doc("HK2B", """
003 Bốn hình, mỗi hình vẽ một parabol đỉnh ở gốc toạ độ: hình 1 và 4 quay lên, hình 2 và 3 quay xuống, độ rộng khác nhau.
008 Parabol y = x² và đường thẳng y = 4 cắt nhau tại A và B; A và B nối với gốc O.
029 Khu vườn hình vuông cạnh x (m) được mở rộng về bên phải thêm một dải rộng 4 m.
031 Khu vườn chữ nhật 30 m và 20 m có hai lối đi cùng rộng x cắt nhau, một dọc và một ngang.
037 Biểu đồ tranh: Bóng đá 4 dấu chấm, Cầu lông 3 dấu chấm, Bơi 2 dấu chấm.
038 Bảng tần số: số con 0, 1, 2, 3, 4 ứng với tần số 5, 12, x, 9, 4.
039 Bảng tần số loại nước: Lọc 9, Cam 12, Chanh 5, Sữa 6.
040 Biểu đồ đoạn thẳng số quyển sách đã đọc: 0 quyển có 4 học sinh, 1 quyển có 9, 2 quyển có 12, 3 quyển có 5.
041 Bảng tần số: số lỗi 0, 1, 2, 3 ứng với tần số 6, 9, x, 3.
044 Bảng tần số màu áo: Trắng 8, Vàng 12, Xanh 16, Đỏ 4.
046 Biểu đồ quạt tủ sách: Truyện tranh 40%, Khoa học 25%, Lịch sử 20%, Loại khác 15%.
047 Biểu đồ cột có trục đứng bắt đầu từ 80: Tổ A 90 sản phẩm, Tổ B 100 sản phẩm.
051 Biểu đồ tần số tương đối thời gian đến trường: 0 đến 10 phút 10%, 10 đến 20 phút 25%, 20 đến 30 phút 40%, 30 đến 40 phút 20%, 40 đến 50 phút 5%.
053 Bảng: lớp 9A sĩ số 40, nhóm [8; 10] chiếm 30%; lớp 9B sĩ số 50, nhóm [8; 10] chiếm 26%.
058 Sơ đồ cây ba tầng: con đầu, con thứ hai, con út; mỗi tầng rẽ hai nhánh T và G.
066 Bảng cộng: hàng 1, 2, 3 và cột 4, 5, 6; mỗi ô ghi tổng của hai số.
071 Tấm gỗ hình tròn, ê ke có góc vuông C trên mép gỗ, hai cạnh ê ke cắt mép gỗ tại A và B.
072 Đường tròn tâm O, dây AB, điểm M trên cung lớn AB, góc AMB ghi dấu hỏi.
073 Tam giác ABC có ba đỉnh trên đường tròn tâm O, góc A ghi 40°.
074 Đường tròn tâm O có hai dây AB, CD song song và đoạn BC, góc BCD ghi 35°.
076 Tam giác đều ABC, đường tròn đi qua ba đỉnh và đường tròn bên trong chạm ba cạnh, cùng tâm O.
078 Đường tròn tâm I nằm trong tam giác ABC và chạm ba cạnh, góc A ghi 70°, góc BIC ghi dấu hỏi.
079 Tam giác ABC có ba đỉnh trên đường tròn tâm O, AB ghi 10 cm, đường kính AD vuông góc với BC tại H.
081 Hình thang ABCD có bốn đỉnh trên một đường tròn, AB song song với CD, góc D ghi 70°.
082 Hai tiếp tuyến MA, MB của đường tròn tâm O; có các đoạn OA, OB, OM, AB.
083 Mặt cắt khúc gỗ hình tròn đường kính 40 cm, bên trong có hình vuông với bốn đỉnh trên đường tròn.
085 Tam giác ABC vuông tại A, M trên AB, MN vuông góc với BC tại N, góc ACM ghi 25°, góc ANM ghi dấu hỏi.
087 Hệ trục Oxy, điểm A ở vị trí 3 trên trục hoành, cung nét đứt tâm O đi từ A ngược chiều kim đồng hồ.
088 Vòng đu quay tâm O có 8 cabin ở các đỉnh của bát giác đều; bốn cabin 1, 2, 3, 4 theo chiều kim đồng hồ, cabin 1 ở trên cùng.
090 Ngũ giác đều ABCDE có năm đỉnh trên đường tròn tâm O, góc CAD ghi dấu hỏi.
091 Lục giác đều có sáu đỉnh trên đường tròn tâm O bán kính 4 cm, tâm nối với sáu đỉnh.
092 Hộp hình trụ có nắp, bán kính đáy 3 dm, chiều cao 7 dm.
093 Tam giác ABC vuông tại A, AB ghi 4 cm, AC ghi 3 cm, trục quay nét đứt đi qua A và B.
094 Nón lá hình nón, đường kính vành 40 cm, đường sinh 30 cm.
095 Phễu hình nón và bình hình trụ có cùng bán kính đáy, cùng cao 12 cm.
097 Bát hình nửa hình cầu bán kính 9 cm.
099 Quả tạ gồm hai quả cầu bán kính 3 cm nối bằng thanh hình trụ dài 10 cm.
100 Quả bóng hình cầu nằm vừa khít trong hộp hình trụ.
""")}
# Dòng dữ kiện đọc tự động từ đề bị sai hoặc nhắc tới điểm không có trên hình thì ghi lại ở đây.
DONG = {"T9-HK1-086": [], "T9-HK1-088": [], "T9-HK1-090": [], "T9-HK1-096": ["MA là tiếp tuyến của (O) tại A"], "T9-HK1-100": ["AB = 9", "BC = 11", "CA = 10"],
 "T9-HK2-053": [], "T9-HK2-055": [], "T9-HK2-060": ["góc AMB = 36°"], "T9-HK2-061": ["tam giác ABC", "đường tròn (O)"], "T9-HK2-062": ["tìm CH", "CH ⊥ AB", "AB = 10", "AC = 6"], "T9-HK2-063": [], "T9-HK2-069": [], "T9-HK2-072": [],
 "T9-HK2-097": [], "T9-HK2-098": [], "T9-HK2-099": [], "T9-HK1B-088": [], "T9-HK1B-092": ["đường tròn (A; 3)"], "T9-HK1B-100": ["AB = 24", "đường tròn (O; 15)"], "T9-HK2B-097": [], "T9-HK2B-099": []}
# Chỗ đặt nhãn sửa tay: {mã: {chữ: toạ độ}}.
NHAN = {"T9-HK1-068": {"50°": (18.7, 55), "30°": (37, 50.2)}, "T9-HK2-009": {"x": (5.65, 0)}, "T9-HK2-094": {"1,5 m": (-.62, .32)}}

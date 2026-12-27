"""Đề 3 (giữa kì II: chương VI, IX) và đề 4 (cuối kì II: chương VI-X). Câu tự soạn."""
from khung import q

# ---------- ĐỀ 3 · GIỮA HỌC KÌ II ----------
D = 3
q(D,6,"M9-PARAB","Tính giá trị của hàm số y = ax²",1,45,r"Cho hàm số $y = \frac{2}{3}x^2$. Giá trị của $y$ khi $x = -3$ là",r"$6$",[r"$-6$",r"$4$",r"$-2$"],
  [r"Thay $x = -3$ vào hàm số: $y = \frac{2}{3} \cdot (-3)^2$.",r"Tính bình phương trước: $(-3)^2 = 9$.",r"Vậy $y = \frac{2}{3} \cdot 9 = 6$."],v="Rational(2,3)*(-3)**2")
q(D,6,"M9-PARAB","Tìm a khi biết điểm thuộc đồ thị",2,60,r"Đồ thị hàm số $y = ax^2$ ($a \ne 0$) đi qua điểm $M(-3; 18)$. Giá trị của $a$ là",r"$2$",[r"$-2$",r"$-6$",r"$6$"],
  [r"Thay tọa độ điểm $M$ vào hàm số: $18 = a \cdot (-3)^2 = 9a$.",r"Suy ra $a = 2$."],v="Rational(18,9)")
q(D,6,"M9-PARAB","Nhận ra hàm số từ đồ thị",2,60,r"Một parabol có đỉnh là gốc tọa độ $O$, nằm phía trên trục hoành và đi qua điểm $(2; 1)$. Đó là đồ thị của hàm số nào?",r"$y = \frac{1}{4}x^2$",[r"$y = -\frac{1}{4}x^2$",r"$y = 4x^2$",r"$y = \frac{1}{2}x^2$"],
  [r"Parabol có dạng $y = ax^2$, nằm phía trên trục hoành nên $a > 0$.",r"Đi qua $(2; 1)$ nên $1 = 4a$, suy ra $a = \frac{1}{4}$."],c="Rational(1,4)*4==1 and 4*4!=1 and Rational(1,2)*4!=1")
q(D,6,"M9-PARAB","Tính giá trị của hàm số y = ax²",2,60,r"Điểm $A(-3; 9)$ thuộc đồ thị hàm số $y = x^2$. Điểm đối xứng với $A$ qua trục $Oy$ có tọa độ là",r"$(3; 9)$",[r"$(-3; -9)$",r"$(3; -9)$",r"$(9; -3)$"],
  [r"Đồ thị hàm số $y = x^2$ nhận trục $Oy$ làm trục đối xứng.",r"Đối xứng qua $Oy$ thì hoành độ đổi dấu, tung độ giữ nguyên: $(3; 9)$."],c="3**2==9")
q(D,6,"M9-PARAB","Bài toán thực tế với y = ax²",3,90,r"Quãng đường chuyển động của một vật rơi tự do được cho bởi $s = 5t^2$ ($s$ tính bằng mét, $t$ tính bằng giây). Vật được thả từ độ cao 125 m thì sau bao lâu chạm đất?",r"$5$ giây",[r"$25$ giây",r"$2{,}5$ giây",r"$12{,}5$ giây"],
  [r"Vật chạm đất khi $s = 125$: $5t^2 = 125$.",r"$t^2 = 25$, vì $t > 0$ nên $t = 5$ (giây)."],v="sqrt(Rational(125,5))")
q(D,6,"M9-PARAB","Giao điểm của parabol và đường thẳng",3,100,r"Hoành độ các giao điểm của parabol $y = x^2$ và đường thẳng $y = 2x + 8$ là",r"$-2$ và $4$",[r"$2$ và $-4$",r"$-2$ và $-4$",r"$2$ và $4$"],
  [r"Hoành độ giao điểm là nghiệm của $x^2 = 2x + 8$, hay $x^2 - 2x - 8 = 0$.",r"$\Delta' = 1 + 8 = 9$, nên $x_1 = 1 + 3 = 4$ và $x_2 = 1 - 3 = -2$."],c="set(solve(x**2-2*x-8,x))=={-2,4}")
q(D,6,"M9-QUAD","Giải phương trình bậc hai đủ hệ số",2,75,r"Tập nghiệm của phương trình $2x^2 - 5x - 3 = 0$ là",r"$\left\{ 3; -\frac{1}{2} \right\}$",[r"$\left\{ -3; \frac{1}{2} \right\}$",r"$\left\{ 3; \frac{1}{2} \right\}$",r"$\left\{ 6; -1 \right\}$"],
  [r"$\Delta = (-5)^2 - 4 \cdot 2 \cdot (-3) = 49$, $\sqrt{\Delta} = 7$.",r"$x_1 = \frac{5 + 7}{4} = 3$; $x_2 = \frac{5 - 7}{4} = -\frac{1}{2}$."],c="set(solve(2*x**2-5*x-3,x))=={3,-Rational(1,2)}")
q(D,6,"M9-QUAD","Giải phương trình bậc hai khuyết",2,60,r"Phương trình $5x^2 - 20x = 0$ có các nghiệm là",r"$x = 0$ và $x = 4$",[r"$x = 4$",r"$x = 0$ và $x = -4$",r"$x = 2$ và $x = -2$"],
  [r"Đặt nhân tử chung: $5x(x - 4) = 0$.",r"Suy ra $x = 0$ hoặc $x = 4$."],c="set(solve(5*x**2-20*x,x))=={0,4}")
q(D,6,"M9-QUAD","Giải phương trình bậc hai đủ hệ số",1,45,r"Biệt thức $\Delta$ của phương trình $3x^2 - 4x - 1 = 0$ bằng",r"$28$",[r"$4$",r"$16$",r"$-28$"],
  [r"Xác định các hệ số: $a = 3$, $b = -4$, $c = -1$.",r"Thay vào $\Delta = b^2 - 4ac$: $\Delta = (-4)^2 - 4 \cdot 3 \cdot (-1)$.",r"Tính: $\Delta = 16 + 12 = 28$."],v="discriminant(3*x**2-4*x-1,x)")
q(D,6,"M9-QUAD","Tìm tham số theo số nghiệm",3,90,r"Tìm $m$ để phương trình $x^2 - 4x + m - 1 = 0$ có nghiệm kép.",r"$m = 5$",[r"$m = 4$",r"$m = 3$",r"$m = -5$"],
  [r"$\Delta' = (-2)^2 - (m - 1) = 5 - m$.",r"Phương trình có nghiệm kép khi $\Delta' = 0$, tức là $m = 5$."],c="solve(discriminant(x**2-4*x+m-1,x),m)==[5]")
q(D,6,"M9-VIET","Tính tổng và tích hai nghiệm",2,60,r"Phương trình $3x^2 - 12x + 5 = 0$ có hai nghiệm $x_1$, $x_2$. Tổng $x_1 + x_2$ bằng",r"$4$",[r"$-4$",r"$\frac{5}{3}$",r"$12$"],
  [r"$\Delta' = 36 - 15 = 21 > 0$ nên phương trình có hai nghiệm.",r"Theo định lí Viète, $x_1 + x_2 = -\frac{b}{a} = \frac{12}{3} = 4$."],v="simplify(sum(solve(3*x**2-12*x+5,x)))")
q(D,6,"M9-VIET","Nhẩm nghiệm",2,60,r"Phương trình $5x^2 - 8x + 3 = 0$ có hai nghiệm là",r"$1$ và $\frac{3}{5}$",[r"$-1$ và $-\frac{3}{5}$",r"$1$ và $-\frac{3}{5}$",r"$-1$ và $\frac{3}{5}$"],
  [r"Ta có $a + b + c = 5 - 8 + 3 = 0$.",r"Vậy $x_1 = 1$ và $x_2 = \frac{c}{a} = \frac{3}{5}$."],c="set(solve(5*x**2-8*x+3,x))=={1,Rational(3,5)}")
q(D,6,"M9-VIET","Tìm hai số khi biết tổng và tích",2,75,r"Hai số có tổng bằng $-2$ và tích bằng $-35$ là nghiệm của phương trình nào sau đây?",r"$x^2 + 2x - 35 = 0$",[r"$x^2 - 2x - 35 = 0$",r"$x^2 + 2x + 35 = 0$",r"$x^2 - 35x - 2 = 0$"],
  [r"Hai số có tổng $S$ và tích $P$ là nghiệm của $x^2 - Sx + P = 0$.",r"Với $S = -2$, $P = -35$: $x^2 + 2x - 35 = 0$ (hai số đó là 5 và $-7$)."],c="set(solve(x**2+2*x-35,x))=={5,-7} and 5-7==-2 and 5*-7==-35")
q(D,6,"M9-VIET","Tính biểu thức của hai nghiệm",4,110,r"Gọi $x_1$, $x_2$ là hai nghiệm của phương trình $x^2 - 6x + 2 = 0$. Giá trị của $x_1^2 + x_2^2$ bằng",r"$32$",[r"$36$",r"$40$",r"$34$"],
  [r"Theo định lí Viète: $x_1 + x_2 = 6$, $x_1x_2 = 2$.",r"$x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1x_2 = 36 - 4 = 32$."],v="simplify(sum(r**2 for r in solve(x**2-6*x+2,x)))")
q(D,6,"M9-QUAD-WORD","Bài toán diện tích và kích thước",3,120,r"Một mảnh đất hình chữ nhật có chiều dài hơn chiều rộng 7 m và diện tích 120 m². Chiều rộng của mảnh đất là",r"$8$ m",[r"$15$ m",r"$10$ m",r"$12$ m"],
  [r"Gọi chiều rộng là $x$ (m), $x > 0$. Chiều dài là $x + 7$.",r"$x(x + 7) = 120$, hay $x^2 + 7x - 120 = 0$.",r"$\Delta = 49 + 480 = 529 = 23^2$; $x = \frac{-7 + 23}{2} = 8$ (nhận), nghiệm $-15$ loại."],v="[r for r in solve(x*(x+7)-120,x) if r>0][0]")
q(D,6,"M9-QUAD-WORD","Bài toán chuyển động dẫn tới phương trình bậc hai",4,150,r"Một xe đạp đi quãng đường 60 km. Nếu mỗi giờ đi nhanh hơn 3 km thì đến nơi sớm hơn 1 giờ. Tốc độ dự định của xe là",r"$12$ km/h",[r"$15$ km/h",r"$10$ km/h",r"$20$ km/h"],
  [r"Gọi tốc độ dự định là $x$ (km/h), $x > 0$. Ta có $\frac{60}{x} - \frac{60}{x + 3} = 1$.",r"Khử mẫu: $60(x + 3) - 60x = x(x + 3)$, hay $x^2 + 3x - 180 = 0$.",r"$\Delta = 9 + 720 = 729 = 27^2$; $x = \frac{-3 + 27}{2} = 12$ (nhận), nghiệm $-15$ loại."],v="[r for r in solve(60/x-60/(x+3)-1,x) if r>0][0]")
q(D,9,"M9-ANGLE","Góc nội tiếp và góc ở tâm cùng chắn một cung",1,60,r"Trong đường tròn $(O)$, góc nội tiếp $ACB$ và góc ở tâm $AOB$ cùng chắn cung nhỏ $AB$. Biết $\widehat{AOB} = 96^\circ$. Số đo góc $ACB$ là",r"$48^\circ$",[r"$96^\circ$",r"$192^\circ$",r"$84^\circ$"],
  [r"Góc nội tiếp bằng nửa số đo góc ở tâm cùng chắn một cung.",r"$\widehat{ACB} = \frac{96^\circ}{2} = 48^\circ$."],v="Rational(96,2)")
q(D,9,"M9-ANGLE","Góc nội tiếp chắn nửa đường tròn",2,60,r"Cho đường tròn đường kính $AB$ và điểm $C$ thuộc đường tròn ($C$ khác $A$ và $B$). Biết $\widehat{BAC} = 37^\circ$. Số đo góc $ABC$ là",r"$53^\circ$",[r"$37^\circ$",r"$74^\circ$",r"$90^\circ$"],
  [r"Góc $ACB$ là góc nội tiếp chắn nửa đường tròn nên $\widehat{ACB} = 90^\circ$.",r"$\widehat{ABC} = 90^\circ - 37^\circ = 53^\circ$."],v="90-37")
q(D,9,"M9-ANGLE","Các góc nội tiếp cùng chắn một cung",2,60,r"Bốn điểm $M$, $N$, $P$, $Q$ cùng thuộc một đường tròn, $P$ và $Q$ nằm cùng phía đối với $MN$. Biết $\widehat{MPN} = 37^\circ$. Số đo góc $MQN$ là",r"$37^\circ$",[r"$74^\circ$",r"$143^\circ$",r"$53^\circ$"],
  [r"Vì $P$, $Q$ cùng phía với $MN$ nên hai góc nội tiếp $MPN$, $MQN$ cùng chắn cung $MN$.",r"Suy ra $\widehat{MQN} = \widehat{MPN} = 37^\circ$."])
q(D,9,"M9-CIRC-TRI","Đường tròn ngoại tiếp tam giác vuông",2,60,r"Tam giác $ABC$ vuông tại $A$ có $AB = 7$ cm, $AC = 24$ cm. Bán kính đường tròn ngoại tiếp tam giác là",r"$12{,}5$ cm",[r"$25$ cm",r"$12$ cm",r"$15{,}5$ cm"],
  [r"$BC = \sqrt{7^2 + 24^2} = 25$ (cm).",r"Đường tròn ngoại tiếp tam giác vuông có đường kính là cạnh huyền nên $R = 25 : 2 = 12{,}5$ (cm)."],v="sqrt(49+576)/2")
q(D,9,"M9-CIRC-TRI","Đường tròn ngoại tiếp hoặc nội tiếp tam giác đều",3,90,r"Tam giác đều có cạnh 12 cm. Bán kính đường tròn nội tiếp tam giác là",r"$2\sqrt{3}$ cm",[r"$4\sqrt{3}$ cm",r"$6\sqrt{3}$ cm",r"$6$ cm"],
  [r"Tam giác đều cạnh $a$ có bán kính đường tròn nội tiếp $r = \frac{a\sqrt{3}}{6}$.",r"$r = \frac{12\sqrt{3}}{6} = 2\sqrt{3}$ (cm)."],v="12*sqrt(3)/6")
q(D,9,"M9-CIRC-TRI","Xác định tâm đường tròn",1,40,r"Tâm đường tròn nội tiếp một tam giác là giao điểm của",r"ba đường phân giác",[r"ba đường trung trực",r"ba đường trung tuyến",r"ba đường cao"],
  [r"Tâm đường tròn nội tiếp cách đều ba cạnh của tam giác.",r"Điểm cách đều ba cạnh là giao điểm của ba đường phân giác."])
q(D,9,"M9-CYCLIC","Tính góc của tứ giác nội tiếp",2,75,r"Tứ giác $ABCD$ nội tiếp đường tròn có $\widehat{B} - \widehat{D} = 40^\circ$. Số đo góc $B$ là",r"$110^\circ$",[r"$70^\circ$",r"$140^\circ$",r"$200^\circ$"],
  [r"Trong tứ giác nội tiếp, tổng hai góc đối bằng $180^\circ$: $\widehat{B} + \widehat{D} = 180^\circ$.",r"Cộng với $\widehat{B} - \widehat{D} = 40^\circ$: $2\widehat{B} = 220^\circ$, suy ra $\widehat{B} = 110^\circ$."],v="Rational(180+40,2)")
q(D,9,"M9-CYCLIC","Đường tròn ngoại tiếp hình chữ nhật, hình vuông",2,75,r"Hình vuông nội tiếp đường tròn bán kính 5 cm có độ dài cạnh là",r"$5\sqrt{2}$ cm",[r"$10$ cm",r"$5$ cm",r"$10\sqrt{2}$ cm"],
  [r"Đường chéo hình vuông là đường kính: $10$ cm.",r"Cạnh hình vuông: $\frac{10}{\sqrt{2}} = 5\sqrt{2}$ (cm)."],v="10/sqrt(2)")
q(D,9,"M9-POLY","Tính góc của đa giác đều",2,60,r"Mỗi góc của đa giác đều 12 cạnh có số đo là",r"$150^\circ$",[r"$30^\circ$",r"$144^\circ$",r"$165^\circ$"],
  [r"Tổng các góc của đa giác 12 cạnh: $(12 - 2) \cdot 180^\circ = 1\,800^\circ$.",r"Mỗi góc: $1\,800^\circ : 12 = 150^\circ$."],v="Rational(10*180,12)")

# ---------- ĐỀ 4 · CUỐI HỌC KÌ II ----------
D = 4
q(D,6,"M9-PARAB","Tìm a khi biết điểm thuộc đồ thị",2,60,r"Điểm nào sau đây thuộc đồ thị hàm số $y = -2x^2$?",r"$(-1; -2)$",[r"$(-1; 2)$",r"$(2; 8)$",r"$(1; -4)$"],
  [r"Thay hoành độ vào hàm số rồi so với tung độ.",r"Với $x = -1$: $y = -2 \cdot (-1)^2 = -2$ nên điểm $(-1; -2)$ thuộc đồ thị."],c="-2*(-1)**2==-2 and -2*4!=8 and -2!=-4")
q(D,6,"M9-QUAD","Giải phương trình bậc hai đủ hệ số",2,60,r"Phương trình nào sau đây vô nghiệm?",r"$x^2 - 2x + 5 = 0$",[r"$x^2 - 5x + 2 = 0$",r"$x^2 + 4x + 4 = 0$",r"$x^2 - 3x - 1 = 0$"],
  [r"Tính biệt thức từng phương trình.",r"Với $x^2 - 2x + 5 = 0$: $\Delta = 4 - 20 = -16 < 0$ nên phương trình vô nghiệm.",r"Các phương trình còn lại có $\Delta$ bằng $17$; $0$; $13$ nên đều có nghiệm."],c="[discriminant(p,x)<0 for p in [x**2-2*x+5,x**2-5*x+2,x**2+4*x+4,x**2-3*x-1]]==[True,False,False,False]")
q(D,6,"M9-VIET","Tính biểu thức của hai nghiệm",4,120,r"Phương trình $x^2 - 7x + 5 = 0$ có hai nghiệm $x_1$, $x_2$. Giá trị của $\frac{1}{x_1} + \frac{1}{x_2}$ bằng",r"$\frac{7}{5}$",[r"$\frac{5}{7}$",r"$-\frac{7}{5}$",r"$\frac{1}{7}$"],
  [r"Theo định lí Viète: $x_1 + x_2 = 7$, $x_1x_2 = 5$.",r"$\frac{1}{x_1} + \frac{1}{x_2} = \frac{x_1 + x_2}{x_1x_2} = \frac{7}{5}$."],v="radsimp(sum(1/r for r in solve(x**2-7*x+5,x)))")
q(D,6,"M9-QUAD-WORD","Bài toán tăng trưởng hai kì liên tiếp",3,120,r"Một cửa hàng bán được 200 sản phẩm trong tháng 1. Số sản phẩm bán được tăng cùng một tỉ lệ trong hai tháng tiếp theo và đạt 288 sản phẩm ở tháng 3. Tỉ lệ tăng mỗi tháng là",r"$20\%$",[r"$44\%$",r"$22\%$",r"$12\%$"],
  [r"Gọi tỉ lệ tăng mỗi tháng là $x$ ($x > 0$): $200(1 + x)^2 = 288$.",r"$(1 + x)^2 = 1{,}44$, suy ra $1 + x = 1{,}2$ (vì $1 + x > 0$).",r"$x = 0{,}2 = 20\%$."],v="[r for r in solve(200*(1+x)**2-288,x) if r>0][0]")
q(D,7,"M9-FREQ","Tìm tần số của một giá trị",1,50,r"Số anh chị em ruột của 12 học sinh là: 1; 0; 2; 1; 1; 3; 0; 1; 2; 1; 0; 2. Tần số của giá trị 1 là",r"$5$",[r"$3$",r"$4$",r"$12$"],
  [r"Tần số của một giá trị là số lần giá trị đó xuất hiện.",r"Giá trị 1 xuất hiện 5 lần nên tần số là 5."],v="[1,0,2,1,1,3,0,1,2,1,0,2].count(1)")
q(D,7,"M9-FREQ","Tính tần số tương đối",2,60,r"Khảo sát 50 học sinh, có 18 em thích môn bơi. Tần số tương đối của số học sinh thích môn bơi là",r"$36\%$",[r"$18\%$",r"$32\%$",r"$9\%$"],
  [r"Tần số tương đối bằng số học sinh thích môn bơi chia cho tổng số học sinh, viết dưới dạng phần trăm.",r"Thay số: $\frac{18}{50} \cdot 100\%$.",r"Tính: $\frac{1\,800}{50}\% = 36\%$."],v="Rational(18,50)")
q(D,7,"M9-FREQ","Đọc bảng hoặc biểu đồ tần số",2,75,r"Bảng tần số về số sách đọc trong tháng của một nhóm học sinh: 1 cuốn có 6 bạn, 2 cuốn có 9 bạn, 3 cuốn có 4 bạn, 4 cuốn có 1 bạn. Trung bình mỗi bạn đọc bao nhiêu cuốn?",r"$2$ cuốn",[r"$2{,}5$ cuốn",r"$1{,}8$ cuốn",r"$5$ cuốn"],
  [r"Số bạn: $6 + 9 + 4 + 1 = 20$.",r"Tổng số sách: $1 \cdot 6 + 2 \cdot 9 + 3 \cdot 4 + 4 \cdot 1 = 40$ (cuốn).",r"Trung bình: $40 : 20 = 2$ (cuốn)."],v="Rational(6+18+12+4,20)")
q(D,7,"M9-GROUP","Đếm tần số của một nhóm",2,60,r"Thời gian (phút) đi từ nhà đến trường của 10 học sinh là: 8; 12; 15; 20; 10; 14; 5; 17; 11; 9. Tần số của nhóm $[10; 15)$ là",r"$4$",[r"$5$",r"$3$",r"$6$"],
  [r"Nhóm $[10; 15)$ gồm các giá trị từ 10 đến nhỏ hơn 15.",r"Các giá trị đó là 12; 10; 14; 11 nên tần số là 4 (không tính 15)."],v="len([t for t in [8,12,15,20,10,14,5,17,11,9] if 10<=t<15])")
q(D,7,"M9-GROUP","Tính tần số tương đối của một nhóm",3,75,r"Chiều cao của 40 học sinh được chia thành bốn nhóm $[150; 155)$, $[155; 160)$, $[160; 165)$, $[165; 170)$ với tần số lần lượt là 6; 14; 12; 8. Tần số tương đối của nhóm $[160; 165)$ là",r"$30\%$",[r"$12\%$",r"$35\%$",r"$20\%$"],
  [r"Tần số của nhóm $[160; 165)$ là 12, tổng số học sinh là 40.",r"Tần số tương đối: $\frac{12}{40} \cdot 100\% = 30\%$."],v="Rational(12,6+14+12+8)")
q(D,7,"M9-DATA","Chọn biểu đồ phù hợp",1,45,r"Muốn thể hiện sự thay đổi nhiệt độ của một thành phố theo từng giờ trong ngày, loại biểu đồ nào phù hợp nhất?",r"Biểu đồ đoạn thẳng",[r"Biểu đồ hình quạt tròn",r"Biểu đồ tranh",r"Biểu đồ cột kép"],
  [r"Số liệu là nhiệt độ ghi theo từng giờ, cần thấy lúc nào tăng, lúc nào giảm.",r"Biểu đồ hình quạt tròn thể hiện tỉ lệ các phần; biểu đồ tranh và biểu đồ cột kép dùng để so sánh số lượng.",r"Nối các điểm theo thứ tự thời gian thì thấy rõ sự tăng, giảm, vậy chọn biểu đồ đoạn thẳng."])
q(D,7,"M9-DATA","Phát hiện số liệu không hợp lí",2,60,r"Một bảng tần số tương đối ghi bốn giá trị lần lượt là $25\%$; $40\%$; $20\%$; $25\%$. Nhận xét nào đúng?",r"Bảng sai vì tổng các tần số tương đối bằng $110\%$",[r"Bảng đúng vì mỗi giá trị đều nhỏ hơn $100\%$",r"Bảng sai vì có hai giá trị bằng nhau",r"Bảng đúng vì có đủ bốn giá trị"],
  [r"Tổng các tần số tương đối phải bằng $100\%$.",r"Ở đây $25\% + 40\% + 20\% + 25\% = 110\%$ nên bảng có số liệu không hợp lí."],c="25+40+20+25==110")
q(D,8,"M9-PROB","Đếm số phần tử của không gian mẫu",2,60,r"Một hộp có 4 thẻ ghi các số 1; 2; 3; 4. Rút lần lượt hai thẻ, không trả lại thẻ đầu, và ghi lại hai số theo thứ tự rút. Không gian mẫu có bao nhiêu phần tử?",r"$12$",[r"$16$",r"$6$",r"$8$"],
  [r"Lần đầu có 4 cách rút, lần sau còn 3 cách rút.",r"Số kết quả có thể: $4 \cdot 3 = 12$."],v="4*3")
q(D,8,"M9-PROB","Xác suất khi gieo xúc xắc hoặc đồng xu",3,90,r"Gieo đồng thời hai con xúc xắc cân đối và đồng chất. Xác suất để tổng số chấm bằng 9 là",r"$\frac{1}{9}$",[r"$\frac{1}{12}$",r"$\frac{5}{36}$",r"$\frac{1}{6}$"],
  [r"Không gian mẫu có $6 \cdot 6 = 36$ kết quả đồng khả năng.",r"Các kết quả có tổng bằng 9: $(3; 6)$, $(4; 5)$, $(5; 4)$, $(6; 3)$, gồm 4 kết quả.",r"Xác suất: $\frac{4}{36} = \frac{1}{9}$."],v="Rational(len([1 for a in range(1,7) for b in range(1,7) if a+b==9]),36)")
q(D,8,"M9-PROB","Xác suất khi gieo xúc xắc hoặc đồng xu",2,75,r"Gieo một đồng xu cân đối hai lần liên tiếp. Xác suất để có ít nhất một lần xuất hiện mặt ngửa là",r"$\frac{3}{4}$",[r"$\frac{1}{2}$",r"$\frac{1}{4}$",r"$\frac{2}{3}$"],
  [r"Có 4 kết quả đồng khả năng: NN, NS, SN, SS.",r"Có 3 kết quả xuất hiện ít nhất một mặt ngửa (N): NN, NS, SN.",r"Xác suất là $\frac{3}{4}$."],v="Rational(3,4)")
q(D,8,"M9-PROB","Xác suất khi rút thẻ hoặc lấy bóng",2,75,r"Một hộp có 20 thẻ cùng loại được đánh số từ 1 đến 20. Rút ngẫu nhiên một thẻ. Xác suất rút được thẻ ghi số chia hết cho 3 là",r"$\frac{3}{10}$",[r"$\frac{1}{3}$",r"$\frac{7}{20}$",r"$\frac{1}{4}$"],
  [r"Có 20 kết quả đồng khả năng.",r"Các số chia hết cho 3 là 3; 6; 9; 12; 15; 18, gồm 6 số.",r"Xác suất: $\frac{6}{20} = \frac{3}{10}$."],v="Rational(len([t for t in range(1,21) if t%3==0]),20)")
q(D,8,"M9-PROB","Xác suất khi rút thẻ hoặc lấy bóng",3,90,r"Một hộp chứa một số bóng xanh và 6 bóng đỏ cùng kích thước. Lấy ngẫu nhiên một bóng, xác suất lấy được bóng đỏ là $\frac{2}{5}$. Số bóng xanh trong hộp là",r"$9$",[r"$15$",r"$10$",r"$4$"],
  [r"Gọi tổng số bóng là $n$: $\frac{6}{n} = \frac{2}{5}$, suy ra $n = 15$.",r"Số bóng xanh: $15 - 6 = 9$."],v="solve(6/(x+6)-Rational(2,5),x)[0]")
q(D,9,"M9-CIRC-TRI","Đường tròn nội tiếp tam giác vuông",4,110,r"Tam giác $ABC$ vuông tại $A$ có $AB = 9$ cm, $AC = 12$ cm. Bán kính đường tròn nội tiếp tam giác là",r"$3$ cm",[r"$7{,}5$ cm",r"$6$ cm",r"$4{,}5$ cm"],
  [r"$BC = \sqrt{9^2 + 12^2} = 15$ (cm).",r"Diện tích: $S = \frac{1}{2} \cdot 9 \cdot 12 = 54$ (cm²); nửa chu vi: $p = \frac{9 + 12 + 15}{2} = 18$ (cm).",r"$r = \frac{S}{p} = \frac{54}{18} = 3$ (cm)."],v="Rational(54,18)")
q(D,9,"M9-CYCLIC","Nhận biết tứ giác nội tiếp",2,60,r"Hình nào sau đây luôn nội tiếp được một đường tròn?",r"Hình thang cân",[r"Hình bình hành",r"Hình thoi",r"Hình thang vuông"],
  [r"Hình thang cân: đường trung trực chung của hai đáy cắt đường trung trực của một cạnh bên tại một điểm.",r"Điểm đó cách đều bốn đỉnh nên hình thang cân luôn nội tiếp được một đường tròn.",r"Nếu tứ giác nội tiếp thì tổng hai góc đối bằng $180^\circ$. Hình bình hành, hình thoi, hình thang vuông nói chung không có tính chất này nên không phải lúc nào cũng nội tiếp được."])
q(D,9,"M9-POLY","Phép quay giữ nguyên hình",3,75,r"Phép quay thuận chiều tâm $O$ nào sau đây biến ngũ giác đều tâm $O$ thành chính nó?",r"Phép quay $144^\circ$",[r"Phép quay $90^\circ$",r"Phép quay $108^\circ$",r"Phép quay $120^\circ$"],
  [r"Ngũ giác đều không đổi khi quay quanh tâm một góc là bội của $\frac{360^\circ}{5} = 72^\circ$.",r"Trong các góc đã cho chỉ có $144^\circ = 2 \cdot 72^\circ$ thỏa mãn."],c="[a%72==0 for a in (144,90,108,120)]==[True,False,False,False]")
q(D,9,"M9-POLY","Đa giác đều nội tiếp đường tròn",2,75,r"Tam giác đều $ABC$ nội tiếp đường tròn tâm $O$. Số đo góc $AOB$ là",r"$120^\circ$",[r"$60^\circ$",r"$90^\circ$",r"$150^\circ$"],
  [r"Ba đỉnh chia đường tròn thành ba cung bằng nhau.",r"Mỗi cung có số đo $360^\circ : 3 = 120^\circ$ nên $\widehat{AOB} = 120^\circ$."],v="360/3")
q(D,10,"M9-SOLID","Diện tích và thể tích hình trụ",2,75,r"Một hộp sữa hình trụ có bán kính đáy 4 cm và chiều cao 9 cm. Diện tích xung quanh của hộp là",r"$72\pi$ cm²",[r"$144\pi$ cm²",r"$36\pi$ cm²",r"$104\pi$ cm²"],
  [r"Công thức diện tích xung quanh hình trụ: $S_{xq} = 2\pi rh$.",r"Thay $r = 4$, $h = 9$: $S_{xq} = 2\pi \cdot 4 \cdot 9$.",r"Tính: $S_{xq} = 8\pi \cdot 9 = 72\pi$ (cm²)."],v="2*pi*4*9")
q(D,10,"M9-SOLID","Diện tích và thể tích hình nón",3,90,r"Hình nón có bán kính đáy 6 cm và đường sinh 10 cm. Thể tích hình nón là",r"$96\pi$ cm³",[r"$120\pi$ cm³",r"$288\pi$ cm³",r"$60\pi$ cm³"],
  [r"Chiều cao: $h = \sqrt{10^2 - 6^2} = 8$ (cm).",r"$V = \frac{1}{3}\pi r^2h = \frac{1}{3}\pi \cdot 36 \cdot 8 = 96\pi$ (cm³)."],v="pi*36*sqrt(100-36)/3")
q(D,10,"M9-SOLID","Diện tích mặt cầu và thể tích hình cầu",2,75,r"Một quả bóng hình cầu có đường kính 18 cm. Diện tích bề mặt quả bóng là",r"$324\pi$ cm²",[r"$1\,296\pi$ cm²",r"$81\pi$ cm²",r"$972\pi$ cm²"],
  [r"Bán kính: $R = 18 : 2 = 9$ (cm).",r"$S = 4\pi R^2 = 4\pi \cdot 81 = 324\pi$ (cm²)."],v="4*pi*81")
q(D,10,"M9-SOLID","Bài toán vật thể ghép và mực nước",4,130,r"Một cốc hình trụ có bán kính đáy 4 cm đang chứa nước. Thả vào cốc 3 viên bi sắt hình cầu bán kính 2 cm, các viên bi chìm hẳn và nước không tràn. Mực nước dâng thêm",r"$2$ cm",[r"$\frac{2}{3}$ cm",r"$6$ cm",r"$8$ cm"],
  [r"Thể tích 3 viên bi: $3 \cdot \frac{4}{3}\pi \cdot 2^3 = 32\pi$ (cm³).",r"Phần nước dâng là hình trụ bán kính đáy 4 cm, chiều cao $h$: $\pi \cdot 4^2 \cdot h = 32\pi$.",r"Suy ra $h = 2$ (cm)."],v="Rational(32,16)")
q(D,10,"M9-SOLID","Diện tích và thể tích hình trụ",3,90,r"Một bồn nước hình trụ có đường kính đáy 1,2 m và chiều cao 1,5 m (bỏ qua độ dày của vỏ). Bồn chứa được nhiều nhất khoảng bao nhiêu lít nước (làm tròn đến hàng đơn vị)?",r"$1\,696$ lít",[r"$6\,786$ lít",r"$5\,655$ lít",r"$565$ lít"],
  [r"Bán kính đáy: $1{,}2 : 2 = 0{,}6$ (m).",r"$V = \pi \cdot 0{,}6^2 \cdot 1{,}5 = 0{,}54\pi \approx 1{,}696$ (m³).",r"$1{,}696$ m³ $= 1\,696$ lít."],v="Integer(round(540*N(pi)))")

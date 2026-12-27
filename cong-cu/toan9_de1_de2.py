"""Đề 1 (giữa kì I: chương I, II, IV) và đề 2 (cuối kì I: chương I-V). Câu tự soạn."""
from khung import q

# ---------- ĐỀ 1 · GIỮA HỌC KÌ I ----------
D = 1
q(D,1,"M9-SYS","Kiểm tra một cặp số có là nghiệm",1,45,r"Cặp số nào sau đây là nghiệm của phương trình $3x - 2y = 8$?",r"$(4; 2)$",[r"$(2; 4)$",r"$(0; 4)$",r"$(1; -2)$"],
  [r"Thay từng cặp số vào vế trái $3x - 2y$.",r"Với $(4; 2)$: $3 \cdot 4 - 2 \cdot 2 = 12 - 4 = 8$, đúng.",r"Các cặp còn lại cho $-2$; $-8$; $7$, đều khác 8."],
  c="3*4-2*2==8 and 3*2-2*4!=8 and 0-8!=8 and 3+4!=8")
q(D,1,"M9-SYS","Kiểm tra một cặp số có là nghiệm",2,60,r"Cặp số $(-1; 3)$ là nghiệm của hệ phương trình nào sau đây?",r"$\begin{cases} 2x + y = 1 \\ x + 2y = 5 \end{cases}$",
  [r"$\begin{cases} 2x + y = 1 \\ x - 2y = 7 \end{cases}$",r"$\begin{cases} 2x - y = 1 \\ x + 2y = 5 \end{cases}$",r"$\begin{cases} x + y = 4 \\ x + 2y = 5 \end{cases}$"],
  [r"Cặp số là nghiệm của hệ khi nó là nghiệm của cả hai phương trình.",r"$2 \cdot (-1) + 3 = 1$ và $-1 + 2 \cdot 3 = 5$, đều đúng."],
  c="2*-1+3==1 and -1+6==5 and -1-6!=7 and -2-3!=1 and -1+3!=4")
q(D,1,"M9-SYS","Giải hệ hai phương trình bậc nhất",2,75,r"Nghiệm của hệ phương trình $\begin{cases} 3x + y = 7 \\ x - y = 5 \end{cases}$ là",r"$(3; -2)$",[r"$(-2; 3)$",r"$(3; 2)$",r"$(2; 1)$"],
  [r"Cộng từng vế hai phương trình: $4x = 12$, suy ra $x = 3$.",r"Thay vào $x - y = 5$: $y = 3 - 5 = -2$.",r"Vậy hệ có nghiệm $(3; -2)$."],
  c="solve([3*x+y-7,x-y-5],[x,y])=={x:3,y:-2}")
q(D,1,"M9-SYS","Giải hệ hai phương trình bậc nhất",3,90,r"Biết $(x; y)$ là nghiệm của hệ $\begin{cases} 2x + 3y = 4 \\ 5x - 2y = 29 \end{cases}$. Giá trị của $x + y$ bằng",r"$3$",[r"$7$",r"$-3$",r"$-10$"],
  [r"Nhân phương trình đầu với 2, phương trình sau với 3: $4x + 6y = 8$ và $15x - 6y = 87$.",r"Cộng từng vế: $19x = 95$, suy ra $x = 5$.",r"Thay vào $2x + 3y = 4$: $3y = -6$, $y = -2$.",r"Vậy $x + y = 5 + (-2) = 3$."],
  v="sum(solve([2*x+3*y-4,5*x-2*y-29],[x,y]).values())")
q(D,1,"M9-SYS","Tìm tham số để hệ có nghiệm cho trước",3,75,r"Tìm $m$ để hệ phương trình $\begin{cases} mx + y = 1 \\ x - 2y = 8 \end{cases}$ nhận $(2; -3)$ làm nghiệm.",r"$m = 2$",[r"$m = -1$",r"$m = 1$",r"$m = -2$"],
  [r"Cặp $(2; -3)$ thỏa mãn phương trình thứ hai vì $2 - 2 \cdot (-3) = 8$.",r"Thay vào phương trình đầu: $2m - 3 = 1$, suy ra $m = 2$."],
  c="solve(2*m-3-1,m)==[2] and 2+6==8")
q(D,1,"M9-SYS-WORD","Bài toán mua bán và số lượng",2,120,r"Mua 2 vé người lớn và 3 vé trẻ em vào khu vui chơi hết 360 nghìn đồng. Mua 1 vé người lớn và 2 vé trẻ em hết 210 nghìn đồng. Giá một vé người lớn là",r"$90$ nghìn đồng",[r"$60$ nghìn đồng",r"$80$ nghìn đồng",r"$120$ nghìn đồng"],
  [r"Gọi giá vé người lớn, trẻ em lần lượt là $x$, $y$ (nghìn đồng).",r"Ta có hệ $\begin{cases} 2x + 3y = 360 \\ x + 2y = 210 \end{cases}$.",r"Từ phương trình sau, $x = 210 - 2y$. Thay vào phương trình đầu: $420 - y = 360$, suy ra $y = 60$.",r"Vậy $x = 210 - 120 = 90$."],
  v="solve([2*x+3*y-360,x+2*y-210],[x,y])[x]")
q(D,1,"M9-SYS-WORD","Bài toán tìm hai số",3,120,r"Một số có hai chữ số có tổng hai chữ số bằng 12. Nếu đổi chỗ hai chữ số thì được số mới nhỏ hơn số ban đầu 36 đơn vị. Số ban đầu là",r"$84$",[r"$48$",r"$93$",r"$75$"],
  [r"Gọi chữ số hàng chục, hàng đơn vị lần lượt là $x$, $y$. Ta có $x + y = 12$.",r"Số mới nhỏ hơn số cũ 36: $(10x + y) - (10y + x) = 36$, hay $x - y = 4$.",r"Giải hệ được $x = 8$, $y = 4$. Số ban đầu là 84."],
  c="[n for n in range(10,100) if n//10+n%10==12 and n-(n%10*10+n//10)==36]==[84]")
q(D,1,"M9-SYS-WORD","Bài toán chuyển động",3,120,r"Một ca nô chạy xuôi dòng 72 km hết 3 giờ và chạy ngược dòng 72 km đó hết 4 giờ. Biết tốc độ riêng của ca nô và tốc độ dòng nước không đổi. Tốc độ dòng nước là",r"$3$ km/h",[r"$6$ km/h",r"$21$ km/h",r"$2$ km/h"],
  [r"Tốc độ xuôi dòng: $72 : 3 = 24$ (km/h). Tốc độ ngược dòng: $72 : 4 = 18$ (km/h).",r"Gọi tốc độ riêng của ca nô là $x$, của dòng nước là $y$ (km/h): $\begin{cases} x + y = 24 \\ x - y = 18 \end{cases}$.",r"Trừ từng vế: $2y = 6$, suy ra $y = 3$."],
  v="solve([x+y-24,x-y-18],[x,y])[y]")
q(D,2,"M9-EQ-RED","Giải phương trình tích",1,60,r"Phương trình $(x - 4)(2x + 6) = 0$ có các nghiệm là",r"$x = 4$ và $x = -3$",[r"$x = -4$ và $x = 3$",r"$x = 4$ và $x = 3$",r"$x = 4$ và $x = -6$"],
  [r"$x - 4 = 0$ hoặc $2x + 6 = 0$.",r"Suy ra $x = 4$ hoặc $x = -3$."],
  c="set(solve((x-4)*(2*x+6),x))=={4,-3}")
q(D,2,"M9-EQ-RED","Giải phương trình tích",3,90,r"Tổng các nghiệm của phương trình $x(x - 5) + 2(x - 5) = 0$ bằng",r"$3$",[r"$7$",r"$-3$",r"$5$"],
  [r"Đặt nhân tử chung: $(x - 5)(x + 2) = 0$.",r"Suy ra $x = 5$ hoặc $x = -2$.",r"Tổng các nghiệm là $5 + (-2) = 3$."],
  v="sum(solve(x*(x-5)+2*(x-5),x))")
q(D,2,"M9-EQ-RED","Tìm điều kiện xác định của phương trình",1,45,r"Điều kiện xác định của phương trình $\frac{x}{x - 3} = \frac{4}{x + 2}$ là",r"$x \ne 3$ và $x \ne -2$",[r"$x \ne -3$ và $x \ne 2$",r"$x \ne 3$",r"$x \ne 0$ và $x \ne 3$"],
  [r"Các mẫu phải khác 0: $x - 3 \ne 0$ và $x + 2 \ne 0$.",r"Vậy $x \ne 3$ và $x \ne -2$."],
  c="solve((x-3)*(x+2),x)==[-2,3]")
q(D,2,"M9-EQ-RED","Giải phương trình chứa ẩn ở mẫu",3,100,r"Nghiệm của phương trình $\frac{2}{x - 1} + \frac{1}{x + 1} = \frac{7}{x^2 - 1}$ là",r"$x = 2$",[r"$x = 1$",r"$x = 3$",r"$x = -2$"],
  [r"Điều kiện: $x \ne 1$ và $x \ne -1$.",r"Quy đồng rồi khử mẫu: $2(x + 1) + (x - 1) = 7$.",r"$3x + 1 = 7$, suy ra $x = 2$ (thỏa mãn điều kiện)."],
  c="solve(2/(x-1)+1/(x+1)-7/(x**2-1),x)==[2]")
q(D,2,"M9-INEQ","Dùng tính chất của bất đẳng thức",2,60,r"Cho $a < b$. Khẳng định nào sau đây đúng?",r"$5 - 3a > 5 - 3b$",[r"$3a - 5 > 3b - 5$",r"$-3a < -3b$",r"$a + 5 > b + 5$"],
  [r"Nhân hai vế của $a < b$ với $-3$ thì bất đẳng thức đổi chiều: $-3a > -3b$.",r"Cộng 5 vào hai vế: $5 - 3a > 5 - 3b$."],
  c="all((5-3*a>5-3*b) and not 3*a-5>3*b-5 and not -3*a<-3*b and not a+5>b+5 for a,b in [(1,2),(-3,0),(-5,-4)])")
q(D,2,"M9-INEQ","Giải bất phương trình bậc nhất một ẩn",2,60,r"Nghiệm của bất phương trình $7 - 2x \ge 1$ là",r"$x \le 3$",[r"$x \ge 3$",r"$x \le -3$",r"$x \ge -3$"],
  [r"$-2x \ge 1 - 7$, hay $-2x \ge -6$.",r"Chia hai vế cho $-2$ và đổi chiều: $x \le 3$."],
  c="all((7-2*t>=1)==(t<=3) for t in range(-9,10))")
q(D,2,"M9-INEQ","Giải bất phương trình bậc nhất một ẩn",3,90,r"Số nguyên lớn nhất thỏa mãn bất phương trình $\frac{x + 1}{2} < \frac{10 - x}{3}$ là",r"$3$",[r"$4$",r"$2$",r"$-3$"],
  [r"Nhân hai vế với 6: $3(x + 1) < 2(10 - x)$.",r"$3x + 3 < 20 - 2x$, suy ra $5x < 17$ hay $x < 3{,}4$.",r"Số nguyên lớn nhất nhỏ hơn $3{,}4$ là 3."],
  v="max(t for t in range(-50,50) if 3*(t+1)<2*(10-t))")
q(D,2,"M9-INEQ","Bài toán ít nhất hoặc nhiều nhất",3,110,r"Một hãng taxi tính giá mở cửa 12 nghìn đồng, sau đó mỗi kilômét đi được tính 15 nghìn đồng. Bác Hòa có 150 nghìn đồng. Bác đi được quãng đường dài nhất là bao nhiêu kilômét (tính theo số nguyên kilômét)?",r"$9$ km",[r"$10$ km",r"$8$ km",r"$12$ km"],
  [r"Gọi quãng đường đi được là $x$ (km), $x$ nguyên dương.",r"Số tiền phải trả không quá 150 nghìn đồng: $12 + 15x \le 150$.",r"$15x \le 138$, suy ra $x \le 9{,}2$.",r"Vậy bác đi được nhiều nhất 9 km."],
  v="max(t for t in range(100) if 12+15*t<=150)")
q(D,4,"M9-TRIG","Tính tỉ số lượng giác khi biết các cạnh",1,60,r"Tam giác $ABC$ vuông tại $A$ có $AB = 5$ cm, $AC = 12$ cm. Giá trị của $\sin B$ bằng",r"$\frac{12}{13}$",[r"$\frac{5}{13}$",r"$\frac{12}{5}$",r"$\frac{5}{12}$"],
  [r"$BC = \sqrt{5^2 + 12^2} = 13$ (cm).",r"$\sin B = \frac{AC}{BC} = \frac{12}{13}$ (cạnh đối chia cạnh huyền)."],
  v="Rational(12)/sqrt(25+144)")
q(D,4,"M9-TRIG","Tính tỉ số lượng giác khi biết các cạnh",3,90,r"Tam giác $MNP$ vuông tại $M$ có $\cos N = \frac{3}{5}$. Giá trị của $\tan N$ bằng",r"$\frac{4}{3}$",[r"$\frac{3}{4}$",r"$\frac{4}{5}$",r"$\frac{5}{3}$"],
  [r"$\cos N = \frac{MN}{NP} = \frac{3}{5}$ nên đặt $MN = 3k$, $NP = 5k$ ($k > 0$).",r"Theo định lí Pythagore, $MP = \sqrt{25k^2 - 9k^2} = 4k$.",r"$\tan N = \frac{MP}{MN} = \frac{4}{3}$."],
  v="tan(acos(Rational(3,5)))")
q(D,4,"M9-TRIG","Giá trị lượng giác của góc đặc biệt",2,60,r"Giá trị của biểu thức $2\cos 60^\circ + \tan^2 60^\circ$ bằng",r"$4$",[r"$1 + \sqrt{3}$",r"$2$",r"$\sqrt{3} + 3$"],
  [r"$\cos 60^\circ = \frac{1}{2}$, $\tan 60^\circ = \sqrt{3}$.",r"$2 \cdot \frac{1}{2} + (\sqrt{3})^2 = 1 + 3 = 4$."],
  v="2*cos(pi/3)+tan(pi/3)**2")
q(D,4,"M9-TRIG","Tỉ số lượng giác của hai góc phụ nhau",1,45,r"Khẳng định nào sau đây đúng?",r"$\sin 28^\circ = \cos 62^\circ$",[r"$\sin 28^\circ = \cos 28^\circ$",r"$\tan 28^\circ = \tan 62^\circ$",r"$\sin 28^\circ = \sin 62^\circ$"],
  [r"Hai góc $28^\circ$ và $62^\circ$ phụ nhau vì $28^\circ + 62^\circ = 90^\circ$.",r"Với hai góc phụ nhau, sin góc này bằng côsin góc kia: $\sin 28^\circ = \cos 62^\circ$."],
  c="abs(N(sin(rad(28))-cos(rad(62))))<1e-9 and all(abs(N(e))>0.01 for e in [sin(rad(28))-cos(rad(28)),tan(rad(28))-tan(rad(62)),sin(rad(28))-sin(rad(62))])")
q(D,4,"M9-RTRI","Tính cạnh khi biết một cạnh và một góc",2,75,r"Tam giác $ABC$ vuông tại $A$ có $BC = 10$ cm, $\widehat{B} = 60^\circ$. Độ dài cạnh $AC$ là",r"$5\sqrt{3}$ cm",[r"$5$ cm",r"$10\sqrt{3}$ cm",r"$\frac{10\sqrt{3}}{3}$ cm"],
  [r"$AC$ là cạnh đối của góc $B$, $BC$ là cạnh huyền nên $AC = BC \cdot \sin B$.",r"$AC = 10 \cdot \sin 60^\circ = 10 \cdot \frac{\sqrt{3}}{2} = 5\sqrt{3}$ (cm)."],
  v="10*sin(pi/3)")
q(D,4,"M9-RTRI","Tính góc khi biết hai cạnh",2,75,r"Tam giác $ABC$ vuông tại $A$ có $AB = 4$ cm, $AC = 4\sqrt{3}$ cm. Số đo góc $C$ là",r"$30^\circ$",[r"$60^\circ$",r"$45^\circ$",r"$90^\circ$"],
  [r"$\tan C = \frac{AB}{AC} = \frac{4}{4\sqrt{3}} = \frac{1}{\sqrt{3}}$.",r"Suy ra $\widehat{C} = 30^\circ$."],
  v="atan(4/(4*sqrt(3)))*180/pi")
q(D,4,"M9-RTRI","Đo chiều cao và khoảng cách",3,100,r"Một chiếc thang dài 6 m dựa vào tường, chân thang tạo với mặt đất một góc $65^\circ$. Thang chạm tường ở độ cao khoảng bao nhiêu mét (làm tròn đến hàng phần mười)?",r"$5{,}4$ m",[r"$2{,}5$ m",r"$12{,}9$ m",r"$6{,}6$ m"],
  [r"Tường, mặt đất và thang tạo thành tam giác vuông có cạnh huyền 6 m.",r"Độ cao là cạnh đối của góc $65^\circ$: $h = 6 \cdot \sin 65^\circ \approx 5{,}4$ (m)."],
  v="round(float(N(6*sin(rad(65)))),1)")
q(D,4,"M9-RTRI","Đo chiều cao và khoảng cách",3,110,r"Một người đứng cách gốc cây 15 m, mắt cách mặt đất 1,6 m và nhìn thấy ngọn cây dưới góc nâng $40^\circ$. Chiều cao của cây khoảng (làm tròn đến hàng phần mười của mét)",r"$14{,}2$ m",[r"$12{,}6$ m",r"$11{,}2$ m",r"$19{,}5$ m"],
  [r"Phần cây cao hơn tầm mắt: $15 \cdot \tan 40^\circ \approx 12{,}59$ (m).",r"Chiều cao của cây: $12{,}59 + 1{,}6 \approx 14{,}2$ (m)."],
  v="round(float(N(15*tan(rad(40))+1.6)),1)")
q(D,1,"M9-SYS-WORD","Bài toán tìm hai số",3,120,r"Hai lớp 9A và 9B quyên góp được tất cả 210 quyển sách. Biết số sách của lớp 9A bằng $\frac{3}{4}$ số sách của lớp 9B. Lớp 9A quyên góp được",r"$90$ quyển",[r"$120$ quyển",r"$70$ quyển",r"$105$ quyển"],
  [r"Gọi số sách của lớp 9A, 9B lần lượt là $x$, $y$.",r"Ta có hệ $\begin{cases} x + y = 210 \\ x = \frac{3}{4}y \end{cases}$.",r"Thay vào: $\frac{7}{4}y = 210$, suy ra $y = 120$ và $x = 90$."],
  v="solve([x+y-210,x-Rational(3,4)*y],[x,y])[x]")

# ---------- ĐỀ 2 · CUỐI HỌC KÌ I ----------
D = 2
q(D,1,"M9-SYS","Giải hệ hai phương trình bậc nhất",2,75,r"Hệ phương trình $\begin{cases} x + 2y = 1 \\ 3x - y = 10 \end{cases}$ có nghiệm là",r"$(3; -1)$",[r"$(-1; 3)$",r"$(1; 0)$",r"$(5; -2)$"],
  [r"Từ phương trình đầu: $x = 1 - 2y$.",r"Thay vào phương trình sau: $3(1 - 2y) - y = 10$, hay $-7y = 7$, suy ra $y = -1$.",r"$x = 1 - 2 \cdot (-1) = 3$. Nghiệm là $(3; -1)$."],
  c="solve([x+2*y-1,3*x-y-10],[x,y])=={x:3,y:-1}")
q(D,1,"M9-SYS-WORD","Cân bằng phản ứng hoá học",3,100,r"Tìm $x$, $y$ để phản ứng $x\text{Fe} + y\text{Cl}_2 \rightarrow 2\text{FeCl}_3$ được cân bằng.",r"$x = 2$; $y = 3$",[r"$x = 3$; $y = 2$",r"$x = 2$; $y = 6$",r"$x = 1$; $y = 3$"],
  [r"Số nguyên tử Fe hai vế bằng nhau: $x = 2$.",r"Số nguyên tử Cl hai vế bằng nhau: $2y = 2 \cdot 3 = 6$, suy ra $y = 3$."],
  c="solve([x-2,2*y-6],[x,y])=={x:2,y:3}")
q(D,2,"M9-EQ-RED","Giải phương trình chứa ẩn ở mẫu",3,90,r"Phương trình $\frac{x + 1}{x - 2} = \frac{3}{x - 2}$ có bao nhiêu nghiệm?",r"Không có nghiệm nào",[r"Một nghiệm",r"Hai nghiệm",r"Vô số nghiệm"],
  [r"Điều kiện: $x \ne 2$.",r"Khử mẫu: $x + 1 = 3$, suy ra $x = 2$.",r"Giá trị này không thỏa mãn điều kiện nên phương trình vô nghiệm."],
  c="solve(x+1-3,x)==[2]")
q(D,2,"M9-INEQ","Giải bất phương trình bậc nhất một ẩn",2,60,r"Bất phương trình $4x - 3 > 6x + 5$ có nghiệm là",r"$x < -4$",[r"$x > -4$",r"$x < 4$",r"$x > 4$"],
  [r"$4x - 6x > 5 + 3$, hay $-2x > 8$.",r"Chia hai vế cho $-2$ và đổi chiều: $x < -4$."],
  c="all((4*t-3>6*t+5)==(t<-4) for t in range(-20,20))")
q(D,3,"M9-SQRT","Tính căn bậc hai của một số",1,40,r"Các căn bậc hai của 49 là",r"$7$ và $-7$",[r"$7$",r"$-7$",r"$49$ và $-49$"],
  [r"Số dương 49 có hai căn bậc hai là hai số đối nhau.",r"$7^2 = 49$ và $(-7)^2 = 49$ nên các căn bậc hai của 49 là $7$ và $-7$."],c="set(solve(x**2-49,x))=={7,-7}")
q(D,3,"M9-SQRT","Tìm x để căn thức có nghĩa",2,60,r"Điều kiện của $x$ để căn thức $\sqrt{10 - 2x}$ xác định là",r"$x \le 5$",[r"$x \ge 5$",r"$x < 5$",r"$x \ge -5$"],
  [r"Căn thức xác định khi biểu thức dưới dấu căn không âm: $10 - 2x \ge 0$.",r"$-2x \ge -10$, suy ra $x \le 5$."],c="all((10-2*t>=0)==(t<=5) for t in range(-9,20))")
q(D,3,"M9-SQRT","So sánh hai số có căn",2,60,r"So sánh nào sau đây đúng?",r"$2\sqrt{7} > 3\sqrt{3}$",[r"$2\sqrt{7} < 5$",r"$\sqrt{17} < 4$",r"$3\sqrt{2} > 5$"],
  [r"Đưa thừa số vào trong dấu căn: $2\sqrt{7} = \sqrt{28}$, $3\sqrt{3} = \sqrt{27}$.",r"Vì $28 > 27$ nên $2\sqrt{7} > 3\sqrt{3}$.",r"Các khẳng định còn lại sai vì $28 > 25$; $17 > 16$; $18 < 25$."],
  c="28>27 and not 28<25 and not 17<16 and not 18>25")
q(D,3,"M9-SQRT","Tìm x từ phương trình có một căn",3,75,r"Giá trị của $x$ thỏa mãn $\sqrt{2x + 1} = 5$ là",r"$x = 12$",[r"$x = 2$",r"$x = 13$",r"$x = 24$"],
  [r"Bình phương hai vế (vế phải dương): $2x + 1 = 25$.",r"$2x = 24$, suy ra $x = 12$."],c="solve(sqrt(2*x+1)-5,x)==[12]")
q(D,3,"M9-SQRT-SIMP","Rút gọn tổng các căn đồng dạng",2,75,r"Rút gọn biểu thức $\sqrt{45} + \sqrt{20} - 2\sqrt{5}$ được kết quả",r"$3\sqrt{5}$",[r"$5\sqrt{5}$",r"$7\sqrt{5}$",r"$\sqrt{5}$"],
  [r"$\sqrt{45} = 3\sqrt{5}$, $\sqrt{20} = 2\sqrt{5}$.",r"$3\sqrt{5} + 2\sqrt{5} - 2\sqrt{5} = 3\sqrt{5}$."],v="sqrt(45)+sqrt(20)-2*sqrt(5)")
q(D,3,"M9-SQRT-SIMP","Căn của một bình phương",3,75,r"Giá trị của $\sqrt{(3 - \sqrt{11})^2}$ bằng",r"$\sqrt{11} - 3$",[r"$3 - \sqrt{11}$",r"$3 + \sqrt{11}$",r"$-2$"],
  [r"$\sqrt{A^2} = |A|$ nên biểu thức bằng $|3 - \sqrt{11}|$.",r"Vì $9 < 11$ nên $3 < \sqrt{11}$, suy ra $|3 - \sqrt{11}| = \sqrt{11} - 3$."],v="Abs(3-sqrt(11))")
q(D,3,"M9-SQRT-SIMP","Trục căn thức ở mẫu",3,75,r"Trục căn thức ở mẫu của $\frac{6}{\sqrt{5} + \sqrt{2}}$ được kết quả",r"$2(\sqrt{5} - \sqrt{2})$",[r"$2(\sqrt{5} + \sqrt{2})$",r"$6(\sqrt{5} - \sqrt{2})$",r"$\sqrt{5} - \sqrt{2}$"],
  [r"Nhân tử và mẫu với $\sqrt{5} - \sqrt{2}$: $\frac{6(\sqrt{5} - \sqrt{2})}{5 - 2}$.",r"Rút gọn được $2(\sqrt{5} - \sqrt{2})$."],c="abs(N(6/(sqrt(5)+sqrt(2))-2*(sqrt(5)-sqrt(2))))<1e-9")
q(D,3,"M9-SQRT-SIMP","Rút gọn biểu thức chứa căn có biến",4,120,r"Với $x \ge 0$ và $x \ne 9$, rút gọn biểu thức $\frac{\sqrt{x}}{\sqrt{x} - 3} - \frac{18}{x - 9} - \frac{3}{\sqrt{x} + 3}$ được",r"$1$",[r"$\frac{\sqrt{x} - 3}{\sqrt{x} + 3}$",r"$\frac{\sqrt{x} + 3}{\sqrt{x} - 3}$",r"$\frac{x - 27}{x - 9}$"],
  [r"Mẫu chung là $x - 9 = (\sqrt{x} - 3)(\sqrt{x} + 3)$.",r"Tử thức: $\sqrt{x}(\sqrt{x} + 3) - 18 - 3(\sqrt{x} - 3) = x + 3\sqrt{x} - 18 - 3\sqrt{x} + 9 = x - 9$.",r"Vậy biểu thức bằng $\frac{x - 9}{x - 9} = 1$."],
  c="all(abs(N(sqrt(t)/(sqrt(t)-3)-Rational(18)/(t-9)-3/(sqrt(t)+3)-1))<1e-9 for t in [1,4,7,16,30])")
q(D,3,"M9-CBRT","Tính biểu thức có căn bậc ba",2,60,r"Giá trị của $\sqrt[3]{64} - \sqrt[3]{-27} + \sqrt[3]{1}$ bằng",r"$8$",[r"$2$",r"$0$",r"$6$"],
  [r"$\sqrt[3]{64} = 4$, $\sqrt[3]{-27} = -3$, $\sqrt[3]{1} = 1$.",r"$4 - (-3) + 1 = 8$."],v="4+3+1")
q(D,3,"M9-CBRT","Tìm cạnh hình lập phương khi biết thể tích",2,60,r"Một khối gỗ hình lập phương có thể tích 3 375 cm³. Độ dài cạnh của khối gỗ là",r"$15$ cm",[r"$25$ cm",r"$35$ cm",r"$225$ cm"],
  [r"Gọi cạnh khối gỗ là $a$ (cm): $a^3 = 3\,375$.",r"Suy ra $a = \sqrt[3]{3\,375} = 15$ (cm)."],v="Integer(round(3375**(1/3)))")
q(D,4,"M9-TRIG","Giá trị lượng giác của góc đặc biệt",1,45,r"Giá trị của $\sin 60^\circ$ bằng",r"$\frac{\sqrt{3}}{2}$",[r"$\frac{1}{2}$",r"$\frac{\sqrt{2}}{2}$",r"$\sqrt{3}$"],
  [r"Đường cao chia tam giác đều cạnh $2$ thành hai tam giác vuông có góc nhọn $60^\circ$, cạnh huyền $2$, cạnh kề góc $60^\circ$ là $1$.",r"Theo định lí Pythagore, cạnh đối của góc $60^\circ$ là $\sqrt{2^2 - 1^2} = \sqrt{3}$.",r"$\sin 60^\circ$ bằng cạnh đối chia cạnh huyền, vậy $\sin 60^\circ = \frac{\sqrt{3}}{2}$."],v="sin(pi/3)")
q(D,4,"M9-RTRI","Đo chiều cao và khoảng cách",3,100,r"Từ đỉnh một ngọn hải đăng cao 40 m so với mặt biển, người gác đèn nhìn thấy một con thuyền dưới góc hạ $25^\circ$. Thuyền cách chân hải đăng khoảng bao nhiêu mét (làm tròn đến hàng đơn vị)?",r"$86$ m",[r"$19$ m",r"$95$ m",r"$44$ m"],
  [r"Góc hạ $25^\circ$ bằng góc nhìn từ thuyền lên đỉnh hải đăng (hai góc so le trong).",r"Khoảng cách $d$ thỏa mãn $\tan 25^\circ = \frac{40}{d}$.",r"$d = \frac{40}{\tan 25^\circ} \approx 86$ (m)."],v="Integer(round(40/tan(rad(25))))")
q(D,5,"M9-CIRC","Vị trí của đường thẳng và đường tròn",1,45,r"Đường tròn $(O; 6\text{ cm})$ và đường thẳng $a$ có khoảng cách từ $O$ đến $a$ bằng 6 cm. Số điểm chung của $a$ và $(O)$ là",r"$1$",[r"$0$",r"$2$",r"$3$"],
  [r"Khoảng cách từ tâm đến đường thẳng bằng bán kính ($6 = 6$).",r"Đường thẳng $a$ tiếp xúc với đường tròn, nên có đúng 1 điểm chung."])
q(D,5,"M9-CIRC","Vị trí của hai đường tròn",2,60,r"Hai đường tròn $(O; 8\text{ cm})$ và $(I; 3\text{ cm})$ có $OI = 5$ cm. Vị trí tương đối của hai đường tròn là",r"Tiếp xúc trong",[r"Tiếp xúc ngoài",r"Cắt nhau",r"Đựng nhau"],
  [r"Hiệu hai bán kính: $8 - 3 = 5$ (cm), đúng bằng $OI$.",r"$OI = R - r$ nên hai đường tròn tiếp xúc trong."],c="8-3==5")
q(D,5,"M9-CIRC","Tính độ dài dây hoặc khoảng cách từ tâm đến dây",3,90,r"Đường tròn $(O; 13\text{ cm})$ có dây $CD$ cách tâm $O$ một khoảng 5 cm. Độ dài dây $CD$ là",r"$24$ cm",[r"$12$ cm",r"$2\sqrt{194}$ cm",r"$16$ cm"],
  [r"Kẻ $OH \perp CD$ tại $H$ thì $OH = 5$ cm và $H$ là trung điểm của $CD$.",r"Tam giác $OHC$ vuông tại $H$: $HC = \sqrt{13^2 - 5^2} = 12$ (cm).",r"$CD = 2 \cdot 12 = 24$ (cm)."],v="2*sqrt(169-25)")
q(D,5,"M9-ANGLE","Tính số đo cung",1,45,r"Trên đường tròn $(O)$ lấy hai điểm $A$, $B$ sao cho $\widehat{AOB} = 110^\circ$. Số đo cung lớn $AB$ là",r"$250^\circ$",[r"$110^\circ$",r"$70^\circ$",r"$55^\circ$"],
  [r"Cung nhỏ $AB$ có số đo bằng góc ở tâm: $110^\circ$.",r"Cung lớn $AB$ có số đo $360^\circ - 110^\circ = 250^\circ$."],v="360-110")
q(D,5,"M9-ARC","Tính độ dài cung tròn",2,75,r"Độ dài cung $80^\circ$ của đường tròn bán kính 9 cm là",r"$4\pi$ cm",[r"$18\pi$ cm",r"$8\pi$ cm",r"$2\pi$ cm"],
  [r"Công thức độ dài cung $n^\circ$ của đường tròn bán kính $R$: $l = \frac{n}{180} \pi R$.",r"Thay $n = 80$, $R = 9$: $l = \frac{80}{180} \cdot \pi \cdot 9$.",r"Rút gọn: $l = \frac{720\pi}{180} = 4\pi$ (cm)."],v="pi*9*80/180")
q(D,5,"M9-ARC","Tính diện tích hình quạt tròn",3,90,r"Một chiếc quạt giấy khi xòe hết cỡ có dạng hình quạt tròn bán kính 24 cm, góc ở tâm $150^\circ$. Diện tích hình quạt tròn đó là",r"$240\pi$ cm²",[r"$20\pi$ cm²",r"$480\pi$ cm²",r"$576\pi$ cm²"],
  [r"Công thức diện tích hình quạt tròn bán kính $R$, cung $n^\circ$: $S = \frac{n}{360} \pi R^2$.",r"Thay $n = 150$, $R = 24$: $S = \frac{150}{360} \cdot \pi \cdot 24^2$.",r"Rút gọn: $S = \frac{5}{12} \cdot 576\pi = 240\pi$ (cm²)."],v="pi*576*150/360")
q(D,5,"M9-ARC","Tính diện tích hình vành khuyên",2,75,r"Hình vành khuyên giới hạn bởi hai đường tròn cùng tâm có đường kính 20 cm và 12 cm có diện tích là",r"$64\pi$ cm²",[r"$256\pi$ cm²",r"$16\pi$ cm²",r"$136\pi$ cm²"],
  [r"Hai bán kính là 10 cm và 6 cm.",r"$S = \pi(R^2 - r^2) = \pi(10^2 - 6^2) = 64\pi$ (cm²)."],v="pi*(100-36)")
q(D,5,"M9-TANG","Tính độ dài đoạn tiếp tuyến",3,90,r"Từ điểm $M$ nằm ngoài đường tròn $(O; 5\text{ cm})$ kẻ tiếp tuyến $MA$ với đường tròn ($A$ là tiếp điểm). Biết $OM = 13$ cm. Độ dài $MA$ là",r"$12$ cm",[r"$8$ cm",r"$18$ cm",r"$\sqrt{194}$ cm"],
  [r"$MA$ là tiếp tuyến nên $OA \perp MA$, tam giác $OAM$ vuông tại $A$.",r"$MA = \sqrt{OM^2 - OA^2} = \sqrt{169 - 25} = 12$ (cm)."],v="sqrt(169-25)")
q(D,5,"M9-TANG","Hai tiếp tuyến cắt nhau",3,90,r"Hai tiếp tuyến của đường tròn $(O)$ tại $A$ và $B$ cắt nhau tại $M$. Biết $\widehat{AMB} = 70^\circ$. Số đo góc $AOM$ là",r"$55^\circ$",[r"$35^\circ$",r"$110^\circ$",r"$70^\circ$"],
  [r"$MO$ là tia phân giác của góc $AMB$ nên $\widehat{AMO} = 35^\circ$.",r"Tam giác $OAM$ vuông tại $A$ nên $\widehat{AOM} = 90^\circ - 35^\circ = 55^\circ$."],v="90-Rational(70,2)")

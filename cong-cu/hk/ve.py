"""Vẽ hình cho câu hỏi: toạ độ toán học (trục y hướng lên), xuất SVG. Hình vẽ đúng tỉ lệ với số liệu trong đề."""
from math import cos, sin, pi, atan2, degrees, radians, hypot, ceil, floor
MUC, XANH, TO = "#111", "#1d5fa8", "#cfe0f3"

def P(a, r=1, o=(0, 0)):
    """Điểm ở góc a độ trên đường tròn tâm o bán kính r."""
    return (o[0]+r*cos(radians(a)), o[1]+r*sin(radians(a)))
def giua(a, b, t=.5): return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
def giao(a, b, c, d):
    """Giao điểm hai đường thẳng ab và cd."""
    x1, y1, x2, y2, x3, y3, x4, y4 = *a, *b, *c, *d
    k = (x1-x2)*(y3-y4)-(y1-y2)*(x3-x4); p = x1*y2-y1*x2; q = x3*y4-y3*x4
    return ((p*(x3-x4)-(x1-x2)*q)/k, (p*(y3-y4)-(y1-y2)*q)/k)
def chan(p, a, b):
    """Chân đường vuông góc hạ từ p xuống ab."""
    dx, dy = b[0]-a[0], b[1]-a[1]; t = ((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)
    return (a[0]+t*dx, a[1]+t*dy)
def _x(t): return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

class Hinh:
    def __init__(s, k=40): s.k, s.o, s.bb = k, [], [1e9, 1e9, -1e9, -1e9]
    def _p(s, p, le=0):
        x, y = p[0]*s.k, -p[1]*s.k; b = s.bb
        b[0], b[1], b[2], b[3] = min(b[0], x-le), min(b[1], y-le), max(b[2], x+le), max(b[3], y+le)
        return x, y
    def doan(s, a, b, net=0, day=1.8, mau=MUC, mui=0):
        (x1, y1), (x2, y2) = s._p(a, 2), s._p(b, 2)
        d = ' stroke-dasharray="6 5"' if net else ""
        s.o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{mau}" stroke-width="{day}"{d}/>')
        for q, (u, v) in ((b, (a, b)), (a, (b, a)))[:mui]:
            t = atan2(-(v[1]-u[1]), v[0]-u[0]); x, y = q[0]*s.k, -q[1]*s.k
            s.o.append('<polygon points="%s" fill="%s"/>' % (" ".join(f"{x-9*cos(t+e):.2f},{y-9*sin(t+e):.2f}" if e else f"{x:.2f},{y:.2f}" for e in (0, .38, -.38)), mau))
        return s
    def gap(s, *ps, to=None, kin=1, net=0, day=1.8, mau=MUC):
        q = [s._p(p, 2) for p in ps]; d = "M"+"L".join(f"{x:.2f} {y:.2f}" for x, y in q)+("Z" if kin else "")
        s.o.append(f'<path d="{d}" fill="{to or "none"}" stroke="{mau if day else "none"}" stroke-width="{day}" stroke-linejoin="round"'+(' stroke-dasharray="6 5"' if net else "")+'/>'); return s
    def tron(s, o, r, to=None, net=0, day=1.8, mau=MUC):
        x, y = o[0]*s.k, -o[1]*s.k; s._p((o[0]-r, o[1]-r), 2); s._p((o[0]+r, o[1]+r), 2)
        s.o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r*s.k:.2f}" fill="{to or "none"}" stroke="{mau if day else "none"}" stroke-width="{day}"'+(' stroke-dasharray="6 5"' if net else "")+'/>'); return s
    def cung(s, o, r, a, b, ry=None, net=0, day=1.8, mau=MUC, quat=None):
        """Cung từ góc a đến b (độ), ngược chiều kim đồng hồ; `ry` để vẽ elip; `quat` là màu tô hình quạt."""
        n = max(8, int(abs(b-a)/3)); ps = [(o[0]+r*cos(radians(a+(b-a)*i/n)), o[1]+(ry or r)*sin(radians(a+(b-a)*i/n))) for i in range(n+1)]
        if quat: s.gap(o, *ps, to=quat, day=day, mau=mau)
        else: s.gap(*ps, kin=0, net=net, day=day, mau=mau)
        return s
    def chu(s, t, p, dx=0, dy=0, co=19, ng=1, mau=MUC, neo="middle", dam=0, vien=0):
        x, y = s._p(p); x += dx; y += dy; w = len(str(t))*co*.27; b = s.bb
        l, r = {"middle": (w, w), "start": (0, 2*w), "end": (2*w, 0)}[neo]
        b[0], b[1], b[2], b[3] = min(b[0], x-l), min(b[1], y-co*.6), max(b[2], x+r), max(b[3], y+co*.6)
        s.o.append(f'<text x="{x:.2f}" y="{y+co*.34:.2f}" font-size="{co}" text-anchor="{neo}" fill="{mau}"'+(' font-style="italic"' if ng else "")+(' font-weight="bold"' if dam else "")+(' stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' if vien else "")+f'>{_x(t)}</text>'); return s
    def diem(s, ten, p, huong=90, cham=1, xa=15):
        if cham:
            x, y = s._p(p, 4); s.o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3" fill="{MUC}"/>')
        return s.chu(ten, p, xa*cos(radians(huong)), -xa*sin(radians(huong))) if ten else s
    def canh(s, t, a, b, ben=1, xa=16, tai=.5, co=17):
        """Ghi độ dài cạnh ab; ben=1 là bên trái khi đi từ a đến b."""
        d = hypot(b[0]-a[0], b[1]-a[1]); nx, ny = -(b[1]-a[1])/d*ben, (b[0]-a[0])/d*ben
        w = xa+abs(nx)*len(str(t))*co*.2
        return s.chu(t, giua(a, b, tai), nx*w, -ny*w, co, 0, vien=1)
    def goc(s, a, o, b, t=None, r=22, co=16, xa=None, vong=1, to=None):
        """Dấu góc aob (góc nhỏ hơn 180°), kèm số đo t."""
        u, v = degrees(atan2(a[1]-o[1], a[0]-o[0])), degrees(atan2(b[1]-o[1], b[0]-o[0]))
        d = (v-u) % 360
        if d > 180: u, d = v, 360-d
        for i in range(vong): s.cung(o, (r+4*i)/s.k, u, u+d, day=1.3, quat=to)
        if t: s.chu(t, o, (xa or r+17)*cos(radians(u+d/2)), -(xa or r+17)*sin(radians(u+d/2)), co, 0, vien=1)
        return s
    def vuong(s, a, o, b, c=11):
        c /= s.k; f = lambda p: ((p[0]-o[0])/hypot(p[0]-o[0], p[1]-o[1])*c, (p[1]-o[1])/hypot(p[0]-o[0], p[1]-o[1])*c)
        (x, y), (z, w) = f(a), f(b)
        return s.gap((o[0]+x, o[1]+y), (o[0]+x+z, o[1]+y+w), (o[0]+z, o[1]+w), kin=0, day=1.3)
    def bang_nhau(s, a, b, n=1):
        m = giua(a, b); d = hypot(b[0]-a[0], b[1]-a[1]); ux, uy = (b[0]-a[0])/d/s.k, (b[1]-a[1])/d/s.k
        for i in range(n):
            e = (i-(n-1)/2)*5; c = (m[0]+ux*e, m[1]+uy*e); s.doan((c[0]-uy*6, c[1]+ux*6), (c[0]+uy*6, c[1]-ux*6), day=1.4)
        return s
    def kt(s, t, a, b, ben=1, xa=18):
        """Đường kích thước có hai mũi tên, lệch khỏi ab."""
        d = hypot(b[0]-a[0], b[1]-a[1]); nx, ny = -(b[1]-a[1])/d*ben*xa/s.k, (b[0]-a[0])/d*ben*xa/s.k
        a, b = (a[0]+nx, a[1]+ny), (b[0]+nx, b[1]+ny)
        s.doan(a, b, day=1.1, mau="#555", mui=2); return s.canh(t, a, b, ben, 14)
    def svg_trong(s):
        b = s.bb; return "".join(s.o), (b[0]-8, b[1]-8, b[2]-b[0]+16, b[3]-b[1]+16)
    def svg(s):
        t, (x, y, w, h) = s.svg_trong()
        return w, h, f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" font-family="Liberation Serif"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#fff"/>{t}</svg>'

class Ghep:
    """Nhiều hình nhỏ đặt cạnh nhau, dưới mỗi hình có tên."""
    def __init__(s, hs, ten=None, cot=4, cach=26): s.hs, s.ten, s.cot, s.cach = hs, ten or [f"Hình {i+1}" for i in range(len(hs))], cot, cach
    def svg(s):
        ds = [h.svg_trong() for h in s.hs]; W = max(b[2] for _, b in ds); ra, y, X = [], 0, 0
        for i in range(0, len(ds), s.cot):
            hang = ds[i:i+s.cot]; H = max(b[3] for _, b in hang)
            for j, (t, b) in enumerate(hang):
                x = j*(W+s.cach); ra.append(f'<g transform="translate({x+(W-b[2])/2-b[0]:.1f} {y+(H-b[3])/2-b[1]:.1f})">{t}</g><text x="{x+W/2:.1f}" y="{y+H+18:.1f}" font-size="18" text-anchor="middle">{_x(s.ten[i+j])}</text>'); X = max(X, x+W)
            y += H+38
        return X+10, y, f'<svg xmlns="http://www.w3.org/2000/svg" width="{X+10:.0f}" height="{y:.0f}" viewBox="-5 0 {X+10:.1f} {y:.1f}" font-family="Liberation Serif"><rect x="-5" width="{X+10:.1f}" height="{y:.1f}" fill="#fff"/>{"".join(ra)}</svg>'

# ---- Hình hay gặp ----
def tg(A, B, C, ten="ABC", canh={}, goc={}, vuong=None, k=40, h=None):
    """Tam giác; canh={"AB":"6 cm"}, goc={"B":"30°"}, vuong="A"."""
    h = h or Hinh(k); d = dict(zip(ten, (A, B, C))); g = ((A[0]+B[0]+C[0])/3, (A[1]+B[1]+C[1])/3); h.gap(A, B, C)
    for n, p in d.items(): h.diem(n, p, degrees(atan2(p[1]-g[1], p[0]-g[0])), 0, 13)
    for c, t in canh.items():
        a, b = d[c[0]], d[c[1]]; trai = (b[0]-a[0])*(g[1]-a[1])-(b[1]-a[1])*(g[0]-a[0]) > 0
        h.canh(t, a, b, -1 if trai else 1)
    for n, t in goc.items():
        a, b = [p for m, p in d.items() if m != n]; h.goc(a, d[n], b, t, 24, xa=44)
    if vuong: a, b = [p for m, p in d.items() if m != vuong]; h.vuong(a, d[vuong], b)
    return h
def dtron(R, diem={}, day=(), tam="O", net=(), k=40, huong_tam=-90, ngoai={}, h=None):
    """Đường tròn tâm O; diem={"A":góc}, day=["AB","OA"], ngoai={"M":(x,y)}. Trả về hình và bảng điểm."""
    h = h or Hinh(k); d = {n: P(a, R) for n, a in diem.items()}; d |= ngoai; d[tam] = (0, 0); h.tron((0, 0), R)
    for c in day: h.doan(d[c[0]], d[c[1]])
    for c in net: h.doan(d[c[0]], d[c[1]], 1)
    for n, a in diem.items(): h.diem(n, d[n], a, 1)
    for n, p in ngoai.items(): h.diem(n, p, degrees(atan2(p[1], p[0])), 1)
    if tam: h.diem(tam, (0, 0), huong_tam, 1)
    return h, d
def truc(x0, x1, y0, y1, k=36, kx=None, luoi=1, nx=1, ny=1, so=1, tren=0):
    """Hệ trục Oxy có lưới."""
    h = Hinh(k)
    if luoi:
        for i in range(ceil(x0), floor(x1)+1): h.doan((i, y0), (i, y1), day=.6, mau="#cfcfcf")
        for i in range(ceil(y0), floor(y1)+1): h.doan((x0, i), (x1, i), day=.6, mau="#cfcfcf")
    h.doan((x0, 0), (x1+.45, 0), day=1.4, mui=1).doan((0, y0), (0, y1+.45), day=1.4, mui=1)
    h.chu("x", (x1+.45, 0), 0, 15).chu("y", (0, y1+.45), 13, 0).chu("O", (0, 0), -11, 13, 17)
    if so:
        for i in range(ceil(x0), floor(x1)+1):
            if i and i % nx == 0: h.doan((i, -.08), (i, .08), day=1.2).chu(str(i).replace("-", "−"), (i, 0), 0, -14 if tren else 14, 14, 0)
        for i in range(ceil(y0), floor(y1)+1):
            if i and i % ny == 0: h.doan((-.08, i), (.08, i), day=1.2).chu(str(i).replace("-", "−"), (0, i), -8, 0, 14, 0, neo="end")
    return h
def dothi(h, f, a, b, mau=XANH, n=80): return h.gap(*[(a+(b-a)*i/n, f(a+(b-a)*i/n)) for i in range(n+1)], kin=0, day=2.4, mau=mau)
def bang(hang, rong=None, cao=34, dau=150, k=1):
    """Bảng số liệu; cột đầu là tên hàng."""
    h = Hinh(1); n = max(map(len, hang)); rong = rong or 64; W = dau+rong*(n-1)
    for i, r in enumerate(hang):
        h.gap((0, -i*cao), (dau, -i*cao), (dau, -(i+1)*cao), (0, -(i+1)*cao), to="#eef3f9", day=1.2)
        for j, c in enumerate(r):
            x = dau/2 if j == 0 else dau+rong*(j-.5); h.chu(c, (x, -(i+.5)*cao), co=17, ng=0, dam=j == 0)
            if j: h.gap((dau+rong*(j-1), -i*cao), (dau+rong*j, -i*cao), (dau+rong*j, -(i+1)*cao), (dau+rong*(j-1), -(i+1)*cao), day=1.2)
    return h
def cot(ten, gt, truc_y, truc_x="", buoc=1, cao=190, sat=0, nhan=1, rong=62, kem=""):
    """Biểu đồ cột; sat=1 là cột ghép nhóm liền nhau, khi đó `ten` là các mốc."""
    h = Hinh(1); m = ceil(max(gt)/buoc)*buoc; f = cao/m; W = rong*len(gt)+20
    v = lambda t: f"{t:g}".replace(".", ",")
    for i in range(int(round(m/buoc))+1):
        y = i*buoc*f; h.doan((0, y), (W, y), day=.6, mau="#cfcfcf").chu(v(i*buoc)+kem, (0, y), -7, 0, 14, 0, neo="end")
    for i, g in enumerate(gt):
        a = 10+rong*i+(0 if sat else rong*.2); b = 10+rong*(i+1)-(0 if sat else rong*.2)
        h.gap((a, 0), (b, 0), (b, g*f), (a, g*f), to=TO, day=1.4)
        if nhan: h.chu(v(g)+kem, ((a+b)/2, g*f), 0, -10, 15, 0)
    for i, t in enumerate(ten): h.chu(t, (10+rong*(i if sat else i+.5), 0), 0, 14, 15, 0)
    h.doan((0, 0), (W+14, 0), mui=1).doan((0, 0), (0, cao+24), mui=1).chu(truc_y, (0, cao+24), 0, -12, 15).chu(truc_x, (W+14, 0), 0, 34, 15, neo="end"); return h
def duong(ten, gt, truc_y, truc_x="", buoc=1, cao=180, rong=62, nhan=1, kem=""):
    """Biểu đồ đoạn thẳng."""
    h = Hinh(1); m = ceil(max(gt)/buoc)*buoc; f = cao/m; W = rong*len(gt)+20; q = [(10+rong*(i+.5), g*f) for i, g in enumerate(gt)]
    for i in range(m//buoc+1): h.doan((0, i*buoc*f), (W, i*buoc*f), day=.6, mau="#cfcfcf").chu(str(i*buoc), (0, i*buoc*f), -7, 0, 14, 0, neo="end")
    h.gap(*q, kin=0, day=2.4, mau=XANH)
    for p, g, t in zip(q, gt, ten):
        h.diem("", p).chu(t, (p[0], 0), 0, 14, 15, 0)
        i = q.index(p)
        if nhan: h.chu(str(g).replace(".", ",")+kem, p, 0, 15 if 0 < i < len(gt)-1 and g < min(gt[i-1], gt[i+1]) else -13, 15, 0)
    h.doan((0, 0), (W+14, 0), mui=1).doan((0, 0), (0, cao+24), mui=1).chu(truc_y, (0, cao+24), 0, -12, 15).chu(truc_x, (W+14, 0), 0, 34, 15, neo="end"); return h
def quat(ten, gt, nhan=None, R=95):
    """Biểu đồ hình quạt tròn, góc đúng tỉ lệ."""
    h = Hinh(1); a = 90; T = sum(gt); mau = ["#cfe0f3", "#ffffff", "#9fbfe0", "#e8e8e8", "#f3dfc1", "#d5ead0"]
    for i, g in enumerate(gt):
        d = 360*g/T; h.cung((0, 0), R, a-d, a, quat=mau[i], day=1.4); m = P(a-d/2, R*.62); h.chu((nhan or [f"{x:g}%" for x in gt])[i], m, co=16, ng=0); a -= d
        y = R-20-i*30; h.gap((R+30, y-9), (R+48, y-9), (R+48, y+9), (R+30, y+9), to=mau[i], day=1.2).chu(ten[i], (R+56, y), co=16, ng=0, neo="start")
    return h
def tru(r, H, k=30, ban="r", cao="h", h=None, y=0, day_tren=1, day_duoi=1, to=None):
    h = h or Hinh(k); e = r*.28
    if to: h.gap((-r, y), (-r, y+H), (r, y+H), (r, y), to=to, day=0).cung((0, y), r, 180, 360, e, day=0)
    h.cung((0, y), r, 0, 180, e, net=1, day=1.3).cung((0, y), r, 180, 360, e).doan((-r, y), (-r, y+H)).doan((r, y), (r, y+H))
    if day_tren: h.cung((0, y+H), r, 0, 360, e)
    if ban: h.doan((0, y), (r, y), 1, 1.3).diem("", (0, y)).canh(ban, (0, y), (r, y), 1, 11)
    if cao: h.kt(cao, (r, y), (r, y+H), -1, 16)
    return h
def non(r, H, k=30, ban="r", cao="h", sinh="l", h=None, y=0, nguoc=0, dinh="S"):
    """Hình nón đỉnh ở trên; nguoc=1 thì đỉnh ở dưới (cốc hình nón)."""
    h = h or Hinh(k); e = r*.28; d = (0, y-H if nguoc else y+H)
    if nguoc: h.cung((0, y), r, 0, 360, e)
    else: h.cung((0, y), r, 0, 180, e, net=1, day=1.3).cung((0, y), r, 180, 360, e)
    h.doan((-r, y), d).doan((r, y), d)
    if cao: h.doan((0, y), d, 1, 1.3).vuong((r, y), (0, y), d, 9).canh(cao, (0, y), d, 1 if not nguoc else -1, 12)
    if ban: h.doan((0, y), (r, y), 1, 1.3).canh(ban, (0, y), (r, y), -1 if not nguoc else 1, 11)
    if sinh: h.canh(sinh, (r, y), d, -1 if not nguoc else 1, 13)
    if dinh: h.diem(dinh, d, -90 if nguoc else 90, 0, 12)
    return h
def cau(R, k=30, ban="R", nua=0, h=None, y=0):
    """Hình cầu; nua=1 nửa trên, nua=-1 nửa dưới."""
    h = h or Hinh(k); e = R*.28
    if nua: h.cung((0, y), R, 0 if nua > 0 else 180, 180 if nua > 0 else 360).cung((0, y), R, 0, 180, e, net=nua > 0, day=1.3).cung((0, y), R, 180, 360, e)
    else: h.tron((0, y), R).cung((0, y), R, 0, 180, e, net=1, day=1.3).cung((0, y), R, 180, 360, e)
    if ban: h.doan((0, y), (R, y), 1, 1.3).diem("", (0, y)).canh(ban, (0, y), (R, y), 1, 11)
    return h
def deu(n, R=1.6, k=40, ten="", xoay=None, tam=1, tron=0, to=None, h=None):
    """Đa giác đều n cạnh; đỉnh đầu ở trên. Trả về hình và các đỉnh."""
    h = h or Hinh(k); a0 = 90 if xoay is None else xoay; ds = [P(a0+360*i/n, R) for i in range(n)]
    if tron: h.tron((0, 0), R, day=1.3)
    h.gap(*ds, to=to)
    for t, p, i in zip(ten, ds, range(n)): h.diem(t, p, a0+360*i/n, 0, 13)
    if tam: h.diem("O", (0, 0), -90)
    return h, ds

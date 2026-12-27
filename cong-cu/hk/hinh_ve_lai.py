"""Đổi hình của `ve.py` sang "hình vẽ lại" (StillFigure, gst-core K08-27): điểm, đoạn, đa giác, cung… thay cho ảnh.
Chạy lại đúng hàm vẽ của câu nhưng ghi lại từng nét, nên hình vẽ lại luôn khớp với ảnh trong .docx."""
import re
from math import atan2, ceil, cos, degrees, floor, hypot, radians, sin
import numpy as np
from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union
import ve
import hk1, hk2, hk1b, hk2b

MAX_MUC, RONG = 40, 340  # số phần tử tối đa của Core; bề rộng màn hình hẹp nhất (px)


class Ghi(ve.Hinh):
    """Như Hinh, nhưng ghi thêm các nét vào `net_ve`. Hàm gọi lồng nhau chỉ ghi hàm ngoài cùng."""

    def __init__(s, k=40):
        super().__init__(k)
        s.net_ve, s._sau, s.truc = [], 0, None

    def _ghi(s, *net):
        if not s._sau:
            s.net_ve.append(net)

    def _goi(s, ham, *a, **b):
        s._sau += 1
        try:
            getattr(super(), ham)(*a, **b)
        finally:
            s._sau -= 1
        return s

    def doan(s, a, b, net=0, day=1.8, mau=ve.MUC, mui=0):
        s._ghi("doan", a, b, bool(net), mau, mui, day)
        return s._goi("doan", a, b, net, day, mau, mui)

    def gap(s, *ps, to=None, kin=1, net=0, day=1.8, mau=ve.MUC):
        s._ghi("gap", ps, to, kin, bool(net), day, mau)
        return s._goi("gap", *ps, to=to, kin=kin, net=net, day=day, mau=mau)

    def tron(s, o, r, to=None, net=0, day=1.8, mau=ve.MUC):
        s._ghi("tron", o, r, to, bool(net), day, mau)
        return s._goi("tron", o, r, to, net, day, mau)

    def cung(s, o, r, a, b, ry=None, net=0, day=1.8, mau=ve.MUC, quat=None):
        s._ghi("cung", o, r, a, b, ry or r, bool(net), day, mau, quat)
        return s._goi("cung", o, r, a, b, ry, net, day, mau, quat)

    def chu(s, t, p, dx=0, dy=0, co=19, ng=1, mau=ve.MUC, neo="middle", dam=0, vien=0):
        s._ghi("chu", str(t), p, dx, -dy, {"middle": 0, "start": 1, "end": -1}[neo], 1 / s.k)
        return s._goi("chu", t, p, dx, dy, co, ng, mau, neo, dam, vien)

    def diem(s, ten, p, huong=90, cham=1, xa=15):
        s._ghi("diem", ten, p, huong, cham)
        return s._goi("diem", ten, p, huong, cham, xa)

    def canh(s, t, a, b, ben=1, xa=16, tai=.5, co=17):
        s._ghi("canh", str(t), a, b, ben, xa, tai)
        return s._goi("canh", t, a, b, ben, xa, tai, co)

    def goc(s, a, o, b, t=None, r=22, co=16, xa=None, vong=1, to=None):
        s._ghi("goc", a, o, b, t, r / s.k, (xa or r + 17) / s.k)
        return s._goi("goc", a, o, b, t, r, co, xa, vong, to)

    def vuong(s, a, o, b, c=11):
        s._ghi("goc", a, o, b, None, 0, 0)
        return s._goi("vuong", a, o, b, c)

    def bang_nhau(s, a, b, n=1):
        m, d = ve.giua(a, b), hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = (b[0] - a[0]) / d / s.k, (b[1] - a[1]) / d / s.k
        for i in range(n):
            e = (i - (n - 1) / 2) * 7
            c = (m[0] + ux * e, m[1] + uy * e)
            s._ghi("doan", (c[0] - uy * 6, c[1] + ux * 6), (c[0] + uy * 6, c[1] - ux * 6), False, ve.MUC, 0, 1)
        return s._goi("bang_nhau", a, b, n)

    def kt(s, t, a, b, ben=1, xa=18):
        s._ghi("kt", str(t), a, b, ben, xa, 1 / s.k)
        return s._goi("kt", t, a, b, ben, xa)


# ---- Hình có cách ghi riêng: trục toạ độ, đồ thị, bảng, biểu đồ quạt ----
_truc, _dothi, _bang, _quat = ve.truc, ve.dothi, ve.bang, ve.quat


def _nuot(h):
    h.net_ve = []
    return h


def truc(x0, x1, y0, y1, *a, **b):
    h = _nuot(_truc(x0, x1, y0, y1, *a, **b))
    h.truc = [x0 - .3, x1 + .6, y0 - .3, y1 + .6]
    return h


def dothi(h, f, a, b, mau=ve.XANH, n=80):
    h._ghi("dothi", f, a, b)
    h._sau += 1
    _dothi(h, f, a, b, mau, n)
    h._sau -= 1
    return h


def bang(hang, rong=None, cao=34, dau=150, k=1):
    can = lambda hs: [max(len(str(r[j])) if j < len(r) else 0 for r in hs) * 8.4 + 14 for j in range(max(map(len, hs)))]
    if sum(can(hang)) > 330: hang = [list(c) for c in zip(*hang)]  # màn hình hẹp: xoay bảng cho cột thành hàng
    c = can(hang)
    dau, rong, cao, n = c[0], max(34, *c[1:]), 30, len(c)
    h = _nuot(_bang(hang, rong, cao, dau, k))
    W, H = dau + rong * (n - 1), cao * len(hang)
    for i in range(len(hang) + 1):
        h._ghi("doan", (0, -i * cao), (W, -i * cao), False, ve.MUC, 0, 1)
    for x in [0] + [dau + rong * j for j in range(n)]:
        h._ghi("doan", (x, 0), (x, -H), False, ve.MUC, 0, 1)
    for i, r in enumerate(hang):
        for j, c in enumerate(r):
            h._ghi("chu", str(c), (dau / 2 if j == 0 else dau + rong * (j - .5), -(i + .5) * cao), 0, 0, 0, 1)
    return h


def quat(ten, gt, nhan=None, R=95):
    h = _nuot(_quat(ten, gt, nhan, R))
    le = 8.4 * max(map(len, ten))
    h.bb = [-R - le, -R - 30, R + le, R + 30]
    h._ghi("tron", (0, 0), R, None, False, 1.4, ve.MUC)
    a, T = 90, sum(gt)
    for i, g in enumerate(gt):
        d = 360 * g / T
        h._ghi("doan", (0, 0), ve.P(a, R), False, ve.MUC, 0, 1)
        x, y = ve.P(a - d / 2, R * .62)
        h._ghi("chu", (nhan or [f"{v:g}%" for v in gt])[i], (x, y), 0, 0, 0, 1)
        x, y = ve.P(a - d / 2, R + 16)
        h._ghi("chu", ten[i], (x + (len(ten[i]) * 4.2 * (1 if x > 0 else -1) if abs(x) > R * .3 else 0), y), 0, 0, 0, 1)
        a -= d
    return h


def _bot_luoi(ham):
    """Biểu đồ đã ghi số trên từng cột hoặc điểm thì bỏ các vạch ngang."""
    def f(*a, **b):
        h = ham(*a, **b)
        chu = sum(n[0] == "chu" and n[4] in (10, 13, -15) for n in h.net_ve)
        if chu: h.net_ve = [n for n in h.net_ve if not (n[0] == "doan" and n[4] == NHAT)]
        return h
    return f


NHAT = "#cfcfcf"
cot, duong = _bot_luoi(ve.cot), _bot_luoi(ve.duong)


def _thay():
    """Cho mọi hàm vẽ dùng lớp ghi nét. Trả về hàm trả lại như cũ."""
    moi = dict(Hinh=Ghi, truc=truc, dothi=dothi, bang=bang, quat=quat, cot=cot, duong=duong)
    cu = [(m, t, getattr(m, t)) for m in (ve, hk1, hk2, hk1b, hk2b) for t in moi if hasattr(m, t)]
    for m, t, _ in cu:
        setattr(m, t, moi[t])
    return lambda: [setattr(m, t, v) for m, t, v in cu]


def _doi(net, f, k):
    """Dời và co một nét: f đổi toạ độ điểm, k nhân độ dài."""
    loai, *r = net
    if loai == "doan": return (loai, f(r[0]), f(r[1]), *r[2:])
    if loai == "gap": return (loai, tuple(f(p) for p in r[0]), *r[1:])
    if loai == "tron": return (loai, f(r[0]), r[1] * k, *r[2:])
    if loai == "cung": return (loai, f(r[0]), r[1] * k, r[2], r[3], r[4] * k, *r[5:])
    if loai == "chu": return (loai, r[0], f(r[1]), *r[2:5], r[5] * k)
    if loai == "kt": return (loai, r[0], f(r[1]), f(r[2]), r[3], r[4], r[5] * k)
    if loai == "diem": return (loai, r[0], f(r[1]), *r[2:])
    if loai == "canh": return (loai, r[0], f(r[1]), f(r[2]), *r[3:])
    if loai == "goc": return (loai, f(r[0]), f(r[1]), f(r[2]), r[3], r[4] * k, r[5] * k)
    if loai == "dothi":
        ps = [f((r[1] + (r[2] - r[1]) * i / 24, r[0](r[1] + (r[2] - r[1]) * i / 24))) for i in range(25)]
        return ("quadra", ps)
    raise ValueError(loai)


def net_ghep(g):
    """Các nét của nhiều hình đặt cạnh nhau, theo đúng cách xếp của Ghep.svg, đơn vị px. Hình có trục thì kẻ lại hai trục."""
    ds = [h.svg_trong()[1] for h in g.hs]
    W, ra, y = max(b[2] for b in ds), [], 0
    cot = g.cot if len(g.hs) < 4 or g.cot * (W + g.cach) < 460 else 2
    for i in range(0, len(ds), cot):
        H = max(b[3] for b in ds[i:i + cot])
        for j, b in enumerate(ds[i:i + cot]):
            h, x = g.hs[i + j], j * (W + g.cach)
            tx, ty = x + (W - b[2]) / 2 - b[0], y + (H - b[3]) / 2 - b[1]
            f = lambda p, k=h.k, tx=tx, ty=ty: (p[0] * k + tx, p[1] * k - ty)
            if h.truc:
                x0, x1, y0, y1 = h.truc
                ra += [_doi(("doan", (x0, 0), (x1, 0), False, "#555", 1, 1), f, h.k), _doi(("doan", (0, y0), (0, y1), False, "#555", 1, 1), f, h.k)]
            ra += [_doi(n, f, h.k) for n in h.net_ve]
            ra.append(("chu", g.ten[i + j], (x + W / 2, -(y + H + 18)), 0, 0, 0, 1))
        y += H + 38
    X = min(cot, len(ds)) * (W + g.cach) - g.cach
    return ra, [-6, X + 6, -y - 4, 6]


# ---- Nét → phần tử của hình vẽ lại ----
def _so(v):
    t = f"{v:.4g}" if abs(v) < 1000 else f"{v:.1f}"
    v = float(t)
    return f"{v:.6f}".rstrip("0").rstrip(".") if v else "0"


def _vung(net):
    """Vùng một nét tô kín, và màu."""
    if net[0] == "gap" and net[2]: return Polygon(net[1]).buffer(0), net[2]
    if net[0] == "tron" and net[3]: return Polygon([ve.P(a, net[2], net[1]) for a in range(0, 360, 3)]), net[3]
    if net[0] == "cung" and net[9]:
        _, o, r, a, b, ry, *_ = net
        ps = [(o[0] + r * cos(radians(a + (b - a) * i / 60)), o[1] + ry * sin(radians(a + (b - a) * i / 60))) for i in range(61)]
        return Polygon([o, *ps]).buffer(0), net[9]
    return None


def _trang(mau): return mau.lower() in ("#fff", "#ffffff", "white")


def _gach(vung, so=11):
    """Các đoạn gạch chéo phủ một vùng cong hoặc có lỗ."""
    x0, y0, x1, y1 = vung.bounds
    L, ra = max(x1 - x0, y1 - y0), []
    buoc = ((x1 - x0) + (y1 - y0)) / so
    c = y0 - x1 + buoc / 2
    while c < y1 - x0:
        cat = vung.intersection(LineString([(x0 - L, x0 - L + c), (x1 + L, x1 + L + c)]))
        for d in getattr(cat, "geoms", [cat]):
            if d.geom_type == "LineString" and d.length > L * .04:
                ra.append((d.coords[0], d.coords[-1]))
        c += buoc
    return ra


def phan_tu(net, khung, truc=None):
    """Danh sách `items`; thưa bớt gạch chéo khi quá nhiều. `khung` = [x0, x1, y0, y1]."""
    for so, lech in ((11, 45), (8, 60), (6, 90), (4, 90), (3, 90)):
        ra = _phan_tu(net, khung, truc, so, lech)
        if len(ra) <= MAX_MUC: break
    return ra


def _kich_thuoc(n, px):
    """Đường ghi kích thước thành hai mũi tên và số đo, cách hình đủ xa khi thu nhỏ còn 340 px."""
    if n[0] != "kt": return [n]
    _, t, a, b, ben, xa, k = n
    d, xa = hypot(b[0] - a[0], b[1] - a[1]), xa * max(k, 1 / px) + (8 / px if 1 / px > k * 1.15 else 0)
    nx, ny = -(b[1] - a[1]) / d * ben * xa, (b[0] - a[0]) / d * ben * xa
    a, b = (a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny)
    return [("doan", a, b, False, "#555", 2, 1), ("canh", t, a, b, ben, 14, .5)]


def _it_dinh(vung, sai_max=.002):
    """Đa giác không quá 12 đỉnh gần như trùng với vùng, hoặc None."""
    if vung.geom_type != "Polygon" or vung.interiors: return None
    for sai in (.0005, .001, .002, .006, .01, .015):
        if sai > sai_max: break
        v = vung.simplify(sai * max(vung.bounds[2] - vung.bounds[0], vung.bounds[3] - vung.bounds[1]))
        if len(v.exterior.coords) <= 13: return [tuple(p) for p in v.exterior.coords[:-1]]
    return None


def _phan_tu(net, khung, truc, so_gach, lech_max):
    L = khung[1] - khung[0]
    px, gan = RONG / L, L * 1e-4
    giong = lambda a, b: hypot(a[0] - b[0], a[1] - b[1]) < max(gan, L * .002)
    ten_diem, dau, giua_, chu_, dung = [], [], [], [], {}
    tam = ((khung[0] + khung[1]) / 2, (khung[2] + khung[3]) / 2)
    ten_trung = {t for t in (n[1] for n in net if n[0] == "diem") if [m[1] for m in net if m[0] == "diem"].count(t) > 1}

    def viet(t, p):
        q = [_so(p[0]), _so(p[1])]
        chu_.append(dict(kind="polygon", points=[q, q, q], label=t[:40], tone="gray"))

    for n in net:
        if n[0] != "diem": continue
        _, t, p, huong, cham = n
        t = (t or "").strip()
        if any(giong(p, q) for q, _ in ten_diem) and not t: continue
        i = dict(kind="point", at=[_so(p[0]), _so(p[1])])
        if t:
            goc_web = degrees(atan2(16, 14)) if truc or giong(p, tam) else degrees(atan2(p[1] - tam[1], p[0] - tam[0]))
            lech = abs((goc_web - huong + 180) % 360 - 180)
            la_ten = t[0].isalpha() and len(t) <= 8 and all(c.isalnum() or c in "'_" for c in t)
            if la_ten and t not in ten_trung and t not in dung:
                i["id"] = dung[t] = t
                ten_diem.append((p, t))
            if lech < lech_max and len(t) <= 2 and not truc: i["label"] = t
            else: viet(t, (p[0] + (15 + 3 * (len(t) - 1)) / px * cos(radians(huong)), p[1] + 15 / px * sin(radians(huong))))
        i["tone"] = "gray"
        dau.append(i)

    def cho(p):
        for q, t in ten_diem:
            if giong(p, q): return t
        return [_so(p[0]), _so(p[1])]

    def doan(a, b, dut=False, mau="gray", mui=0):
        if mui == 2:
            m = ve.giua(a, b)
            return [doan(m, b, dut, mau, 1), doan(m, a, dut, mau, 1)]
        i = dict(kind="segment", **{"from": cho(a), "to": cho(b)})
        if dut: i["dash"] = True
        if mui: i["arrow"] = True
        if mau != "gray": i["tone"] = mau
        for j in giua_:
            if j["kind"] == "segment" and {str(j["from"]), str(j["to"])} == {str(i["from"]), str(i["to"])} and "label" not in j: return j
        giua_.append(i)
        return i

    net = [m for n in net for m in _kich_thuoc(n, px)]
    mau = lambda c: "blue" if c in (ve.XANH, "#1d5fa8") else "red" if c.lower() in ("#c00", "#b00", "#c0392b", "red") else "gray"
    vung, da_ve, mau_to = [_vung(n) for n in net], set(), {}
    for k, n in enumerate(net):
        if vung[k] and not _trang(vung[k][1]):
            con = vung[k][0].difference(unary_union([v[0] for v in vung[k + 1:] if v]))
            if con.area < vung[k][0].area * .01: continue
            if n[0] == "tron" and n[2] < L * .1: continue  # chấm nhỏ: chỉ cần viền
            tong = mau_to.setdefault(vung[k][1].lower(), ("blue", "green", "gray", "red")[len(mau_to) % 4])
            nguyen = con.area > vung[k][0].area * (.9 if n[0] == "gap" and len(n[1]) > 12 else .999)
            if nguyen: con = vung[k][0]
            if n[0] == "gap" and nguyen and len(n[1]) <= 12:
                giua_.append(dict(kind="polygon", points=[cho(p) for p in n[1]], tone=tong))
            else:
                for manh in getattr(con, "geoms", [con]):
                    if it := _it_dinh(manh, .015 if n[0] == "gap" and nguyen else .002):
                        if nguyen: da_ve.add(k)
                        giua_.append(dict(kind="polygon", points=[cho(p) for p in it], tone=tong))
                    else:
                        for a, b in _gach(manh, so_gach):
                            giua_.append(dict(kind="segment", **{"from": [_so(a[0]), _so(a[1])], "to": [_so(b[0]), _so(b[1])]}, tone=tong))
    for k, n in enumerate(net):
        if n[0] == "doan": doan(n[1], n[2], n[3], "blue" if n[6] > 2.3 else mau(n[4]), n[5])
        elif n[0] == "gap":
            _, ps, to, kin, dut, day, c = n
            if not day or (k in da_ve and n[0] == "gap") or (to and any(i["kind"] == "polygon" and i["points"] == [cho(p) for p in ps] for i in giua_)): continue
            if len(ps) > 14: quadra(ps, giua_, mau(c)); continue
            for a, b in zip(ps, ps[1:] + (ps[:1] if kin else ())): doan(a, b, dut, "blue" if day > 2.3 else mau(c))
        elif n[0] == "tron" and n[5]:
            _, o, r, to, dut, day, c = n
            if dut:
                for a in range(0, 360, 24): doan(ve.P(a, r, o), ve.P(a + 13, r, o))
            else: giua_.append(dict(kind="circle", center=cho(o), r=_so(r), tone=mau(c)))
        elif n[0] == "cung" and (n[7] or n[9]):
            _, o, r, a, b, ry, dut, day, c, to = n
            if to and day:
                doan(o, (o[0] + r * cos(radians(a)), o[1] + ry * sin(radians(a)))); doan(o, (o[0] + r * cos(radians(b)), o[1] + ry * sin(radians(b))))
            if not day: continue
            if dut:
                so = 5
                for i in range(so):
                    u, w = a + (b - a) * (i + .2) / so, a + (b - a) * (i + .8) / so
                    doan((o[0] + r * cos(radians(u)), o[1] + ry * sin(radians(u))), (o[0] + r * cos(radians(w)), o[1] + ry * sin(radians(w))))
            elif abs(r - ry) < 1e-9: giua_.append(dict(kind="arc", center=cho(o), r=_so(r), **{"from": _so(a), "to": _so(b)}, tone="blue" if day > 2.5 else mau(c)))
            else: giua_.append(dict(kind="trace", at=[f"{_so(o[0])}+{_so(r)}*cos(x)", f"{_so(o[1])}+{_so(ry)}*sin(x)"], **{"from": _so(a), "to": _so(b)}, tone="gray"))
        elif n[0] == "dothi": quadra([(n[2] + (n[3] - n[2]) * i / 24, n[1](n[2] + (n[3] - n[2]) * i / 24)) for i in range(25)], giua_, "blue")
        elif n[0] == "quadra": quadra(n[1], giua_, "blue")
    for n in net:
        if n[0] == "goc" and n[5] and any(m[0] == "goc" and m[5] and giong(m[2], n[2]) and abs(m[5] - n[5]) > 1e-9 for m in net):
            _, a, o, b, t, r, xa = n  # nhiều góc chung đỉnh: giữ bán kính riêng của từng cung
            u, w = (degrees(atan2(q[1] - o[1], q[0] - o[0])) for q in (a, b))
            d = (w - u) % 360
            if d > 180: u, d = w, 360 - d
            giua_.append(dict(kind="arc", center=cho(o), r=_so(r), **{"from": _so(u), "to": _so(u + d)}, tone="blue"))
            if t: viet(str(t), (o[0] + xa * cos(radians(u + d / 2)), o[1] + xa * sin(radians(u + d / 2))))
        elif n[0] == "goc":
            i = dict(kind="angle", at=cho(n[2]), **{"from": cho(n[1]), "to": cho(n[3])})
            if n[4] and str(n[4]).strip(): i["label"] = str(n[4])
            giua_.append(i)
        elif n[0] == "canh" and n[1].strip():
            _, t, a, b, ben, xa, tai = n
            if ben < 0: a, b, tai = b, a, 1 - tai
            u, w = str(cho(a)), str(cho(b))
            j = next((j for j in giua_ if j["kind"] == "segment" and {str(j["from"]), str(j["to"])} == {u, w} and "label" not in j), None)
            if j and abs(tai - .5) < .01 and len(t) <= 3:
                j["from"], j["to"], j["label"] = cho(a), cho(b), t
            else:
                d = hypot(b[0] - a[0], b[1] - a[1])
                nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
                xa_ = (13 + abs(nx) * len(t) * 3.6) / px
                m = ve.giua(a, b, tai)
                viet(t, (m[0] + nx * xa_, m[1] + ny * xa_))
        elif n[0] == "chu" and n[1].strip():
            _, t, p, dx, dy, neo, k = n
            e = max(k, 1 / px)
            viet(t, (p[0] + dx * e + neo * len(t) * 4.2 / px, p[1] + dy * e))
    return dau + giua_ + chu_


def quadra(ps, ra, mau):
    """Đường cong bậc hai hoặc đường thẳng đi qua các điểm lấy mẫu; đường khác thì nối thành vài đoạn."""
    x, y = np.array(ps).T
    if np.ptp(x) > 1e-9:
        c = np.polyfit(x, y, 2)
        if np.abs(np.polyval(c, x) - y).max() < 1e-3 * max(1e-9, np.ptp(y)):
            a, b, d = (float(v) if abs(v) > 1e-9 * max(1, np.ptp(y)) else 0. for v in c)
            if abs(a) * np.ptp(x) ** 2 < 1e-6 * max(1, np.ptp(y)):
                ra.append(dict(kind="segment", **{"from": [_so(x[0]), _so(y[0])], "to": [_so(x[-1]), _so(y[-1])]}, tone=mau)); return
            f = lambda v: np.format_float_positional(v, precision=7, unique=True, fractional=False, trim="-")
            ra.append(dict(kind="trace", at=["x", f"{f(a)}*x^2" + (f"+({f(b)})*x" if b else "") + (f"+({f(d)})" if d else "")], **{"from": _so(min(x[0], x[-1])), "to": _so(max(x[0], x[-1]))}, tone=mau)); return
    q = [ps[round(i * (len(ps) - 1) / 10)] for i in range(11)]
    for a, b in zip(q, q[1:]): ra.append(dict(kind="segment", **{"from": [_so(a[0]), _so(a[1])], "to": [_so(b[0]), _so(b[1])]}, tone=mau))


def _them_tam(net, de):
    """Đề nói đường tròn (O) mà ảnh không ghi tâm: thêm điểm O để hình khớp dữ kiện."""
    tron = {(round(n[1][0], 6), round(n[1][1], 6)) for n in net if n[0] == "tron"}
    ten = re.search(r"\\?\(([A-Z])\\?[);]", de)
    if ten and len(tron) == 1 and ten[1] not in {n[1] for n in net if n[0] == "diem"}:
        net.append(("diem", ten[1], tron.pop(), 50, 1))


def _vua(khung, net, truc=None):
    """Nới khung cho đủ chỗ mọi chữ ở màn hình 340 px."""
    for _ in range(5):
        items, px = phan_tu(net, khung, truc), RONG / (khung[1] - khung[0])
        k = list(khung)
        for i in items:
            if i["kind"] == "polygon" and "label" in i:
                (x, y), w = map(float, i["points"][0]), (len(i["label"]) * 4.2 + 5) / px
                k = [min(k[0], x - w), max(k[1], x + w), min(k[2], y - 13 / px), max(k[3], y + 13 / px)]
        if max(abs(a - b) for a, b in zip(k, khung)) < (khung[1] - khung[0]) * .003 or truc: break
        khung = k
    return khung, items


def ve_lai(ham, alt, de=""):
    """Hình vẽ lại của một câu. `ham` là hàm vẽ trong khai báo câu, `alt` là lời tả hình, `de` là đề bài."""
    tra = _thay()
    try: h = ham()
    finally: tra()
    ghep = isinstance(h, ve.Ghep)
    if not ghep: _them_tam(h.net_ve, de)
    if ghep: net, khung = net_ghep(h)
    elif h.truc:
        net, khung = h.net_ve, list(h.truc)
        if any(n[0] in ("tron", "cung", "goc") for n in net):  # giữ đường tròn tròn: khung hình có trục cao bằng 0,72 bề rộng
            them = max(0, (khung[3] - khung[2]) / .72 - (khung[1] - khung[0])) / 2
            khung[0] -= them; khung[1] += them
    else:
        net, b, k = h.net_ve, h.bb, h.k
        le = (b[2] - b[0]) / k * 16 / RONG
        khung = [b[0] / k - le, b[2] / k + le, -b[3] / k - le, -b[1] / k + le]
        thieu = ((khung[1] - khung[0]) * .3 - (khung[3] - khung[2])) / 2
        if thieu > 0: khung[2] -= thieu; khung[3] += thieu
    truc = None if ghep else h.truc
    khung, items = _vua(khung, net, truc)
    n = 1 if khung[1] - khung[0] > 50 else 2
    f = lambda v, len_: round((floor if len_ < 0 else ceil)(v * 10 ** n) / 10 ** n, n)
    return dict(kind="plane", alt=alt, axes=bool(truc), x=[f(khung[0], -1), f(khung[1], 1)], y=[f(khung[2], -1), f(khung[3], 1)], items=items)

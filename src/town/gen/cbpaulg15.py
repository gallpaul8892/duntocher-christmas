# ================================================= what stands along the main street of Old Kilpatrick: rubble walls, hedges, fences (exec'd after cbpaulg14.py)
def _edge20(a, b, side, gap=.30, wide=8.0, road='Dumbarton Road'):
    """the line just behind the pavement of Dumbarton Road from one point to another, on one side ('W' towards the river, 'E' up the hill); broken where a side road comes in"""
    from shapely.ops import linemerge, substring
    L_ = [r['line'] for r in ROADS if r['name'] == road and r['line'].distance(LineString([a, b])) < 60]; m = linemerge([LineString(np.array(l.coords)[:, :2]) for l in L_]); g = min(getattr(m, 'geoms', [m]), key=lambda l: l.distance(Point(a)) + l.distance(Point(b))); d0, d1 = g.project(Point(a)), g.project(Point(b)); l = substring(g, min(d0, d1), max(d0, d1)); bx = l.buffer(14); G = ground_polys(); hd = prep(unary_union([G['ROAD'].intersection(bx), G['PAVE'].intersection(bx)]).buffer(.02)); out = []; cur = []
    n_ = max(2, int(l.length / 2.2)); P_, T_ = [], []
    c_ = np.array(l.coords)[:, :2]; v_ = np.diff(c_, axis=0); sg_ = 1 if (float(np.sum(-v_[:, 1] * .94 - v_[:, 0] * .34)) > 0) == (side == 'E') else -1      # one side from end to end, however the road bends: asked afresh at every step, a wall would jump over the road where it bends past the test line
    for i in range(n_ + 1):
        d = l.length * i / n_; p = np.array(l.interpolate(d).coords[0]); q0, q1 = np.array(l.interpolate(max(0, d - 2)).coords[0]), np.array(l.interpolate(min(l.length, d + 2)).coords[0]); u = (q1 - q0) / np.linalg.norm(q1 - q0); n = np.array([-u[1], u[0]]) * sg_; t = 1.5
        while t < wide + 1 and hd.contains(Point(p + n * t)): t += .1
        P_.append((p, n)); T_.append(t)
    T = np.array(T_); Tm = np.array([np.median(T[max(0, i - 2):i + 3]) for i in range(len(T))])
    for (p, n), t, t0 in zip(P_, Tm, T):
        if t0 > wide: len(cur) > 1 and out.append(cur); cur = []; continue
        cur.append(p + n * (t + gap))
    len(cur) > 1 and out.append(cur); return [[np.array(p) for p in LineString(q).simplify(.07).coords] for q in out]
RUB, RUC = (.180, .152, .120), (.170, .150, .122)
# (from, to, side, what, height, and a hedge behind)
OKW = [((-1330, 606), (-1716, 240), 'W', 'rub', .85, 0), ((-1534, 515), (-1646, 405), 'E', 'rub', .45, 0), ((-1440, 572), (-1492, 548), 'E', 'rub', 1.5, 0), ((-1664, 378), (-1690, 306), 'E', 'rub', .72, 0), ((-1720, 180), (-1735, 128), 'E', 'rub', 1.7, 0),
       ((-1744, 82), (-1750, 46), 'W', 'rub', 1.15, 0), ((-1743, 80), (-1752, 36), 'E', 'rub', 1.0, 1.9), ((-1757, 19), (-1766, -2), 'E', 'rub', .5, 0), ((-1767, -6), (-1775, -24), 'E', 'hed', 1.15, 0),
       ((-1926, -155), (-1984, -169), 'W', 'rub', 2.1, 0), ((-2030, -186), (-2055, -199), 'E', 'tim', 1.65, 0), ((-1986, -168), (-2024, -183), 'E', 'rub', .7, 0), ((-1806, -80), (-1822, -98), 'W', 'hed', 1.25, 0), ((-1838, -112), (-1852, -124), 'W', 'hed', 1.25, 0),
       ((-2136, -259), (-2182, -290), 'E', 'hrl', .6, 1.25), ((-2062, -205), (-2105, -235), 'W', 'non', 0, 0), ((-2104, -235), (-2132, -256), 'E', 'non', 0, 0), ((-1784, -44), (-1806, -80), 'W', 'non', 0, 0)]
DUW = [((-353, 912), (-328, 868), 'E', 'rra', .75, 0), ((-341, 893), (-322, 858), 'W', 'rub', 1.6, 0), ((-301, 826), (-242, 781), 'W', 'rub', .55, 2.0), ((-231, 776), (-150, 731), 'W', 'rrw', .6, 0), ((-206, 767), (-120, 712), 'E', 'hrl', .7, 1.8), ((-300, 828), (-246, 787), 'E', 'hr2', .75, 0)]
SRW = [((-1741, -63), (-1719, -54), 'E', 'rub', .55, 1.0), ((-1716, -53), (-1707, -54), 'E', 'tim', 1.15, 0), ((-1704, -54), (-1681, -56), 'E', 'rub', .5, 0), ((-1723, -55), (-1700, -54), 'W', 'rub', 1.3, 0), ((-1670, -57), (-1640, -59), 'E', 'rub', 1.05, 1.9), ((-1606, -63), (-1545, -79), 'E', 'con', 3.1, 0), ((-1606, -63), (-1566, -71), 'W', 'rub', 1.15, 2.0)]
MXW = [((737, 1712), (721, 1792), 'E', 'brk', .85, 0, 'Argyll Road'), ((-667, 496), (-657, 552), 'W', 'rub', .9, 0, 'Mountblow Road'), ((473, -374), (452, -470), 'E', 'srl', .5, 0, 'Cochno Road'), ((497, -264), (480, -345), 'E', 'rub', 1.0, 0, 'Cochno Road')]
OKL = cached('okwalls', lambda: [(q, k, h, hh) for a, b, sd, k, h, hh, rn in MXW for q in _edge20(a, b, sd, road=rn)] + [(q, k, h, hh) for a, b, sd, k, h, hh in SRW for q in _edge20(a, b, sd, road='Station Road')] + [(q, k, h, hh) for a, b, sd, k, h, hh in OKW for q in _edge20(a, b, sd)] + [(q, 'hed', 1.25, 0) for sd in 'WE' for q in _edge20((-1826, -93), (-1846, -66), sd, road='Erskine View')] + [(q, k, h, hh) for a, b, sd, k, h, hh in DUW for q in _edge20(a, b, sd, road='Duntocher Road')])
NOWL = NOWL.union(unary_union([LineString(q).buffer(2.2 if k == 'non' else 1.5) for q, k, h, hh in OKL]))
NOWP = unary_union([LineString(q).buffer(2.4) for q, k, h, hh in OKL]); _pan8 = Tile.panels
def _panel8(s, name, pts, *a, **k): return None if len(pts) and NOWP.contains(Point(np.mean([p[:2] for p in pts], 0))) else _pan8(s, name, pts, *a, **k)
Tile.panels = _panel8
OKGATE = [Point(-1962, -163), Point(-1738, 60)]                                        # ways through for cars
def _okgates():
    """a way in to every house that stands behind one of these walls"""
    o = []; T = STRtree([b['poly'] for b in bld.BLD])
    for q, k, h, hh in OKL:
        if k in ('non', 'con') or h > 1.9: continue
        l = LineString(q)
        for i in T.query(l.buffer(15)):
            b = bld.BLD[i]
            if b['kind'] in ('shed', 'garage') or b['L'] < 6 or b['poly'].distance(l) > 14: continue
            n = max(1, round(b['L'] / S / 15))
            for j in range(n):
                c = b['cen'] + b['u'] * b['L'] * ((j + .5) / n - .5); p = l.interpolate(l.project(Point(c)))
                if p.distance(Point(c)) < b['W'] / 2 + 15 and 1.2 < l.project(p) < l.length - 1.2 and not any(p.distance(z) < 5 for z in o): o.append(p)
    return o
OKGATE2 = cached('okgates', _okgates)
OKCAR = Polygon([(-2135.2, -271.8), (-2117.4, -258.6), (-2110.0, -250.0), (-2113.5, -245.4), (-2139.5, -264.6)])      # cars stand in front of the brick row
def offroad(l):
    """a wall stops at both sides of any road or lane that it would cross"""
    return l.difference(ground_polys()['ROAD'].intersection(l.buffer(6)).buffer(.12))
def okthings(s):
    for q, k, h, hh in OKL:
        l = LineString(q)
        if k == 'non' or not l.buffer(4).intersects(s.box): continue
        for z in (lambda g: getattr(g, 'geoms', [g]))(offroad(l).difference(unary_union([p.buffer(2.3) for p in OKGATE] + [p.buffer(.62) for p in OKGATE2]))):
            if z.length < .6: continue
            p = [np.array(v) for v in z.coords]
            if k == 'rub': _wal8(s, p, h, .42, 'rubble2', RUB, RUC)
            elif k in ('rra', 'rrw'): _wal8(s, p, h, .42, 'rubble2', RUB, RUC); _pan8(s, 'rail', p, .8, 2., (.045, .046, .048) if k == 'rra' else (.52, .52, .50), lift=h * S)
            elif k == 'brk': _wal8(s, p, h, .3, 'brick', (.245, .100, .066), (.20, .095, .070))
            elif k == 'srl': _wal8(s, p, h, .32, 'rubble2', (.285, .235, .165), (.32, .28, .21)); _pan8(s, 'rail', p, .75, 2., (.040, .041, .044), lift=h * S); z_ = LineString(p); [_pie8(s, np.array(z_.interpolate(d).coords[0]), (p[-1] - p[0]) / np.linalg.norm(p[-1] - p[0]), 1.25, 'rubble2', (.300, .250, .175), .62) for d in np.arange(.3, z_.length, 3.3)]
            elif k == 'con': _wal8(s, p, h, .5, 'plain', (.300, .290, .265), (.26, .255, .24))
            elif k == 'hr2': _wal8(s, p, h, .3, 'dash', (.300, .270, .220), (.26, .24, .21))
            elif k == 'hrl': _wal8(s, p, h, .3, 'harl', (.43, .41, .37), (.33, .32, .30))
            elif k == 'hed': _hed8(s, p, h, random.Random(int(p[0][0] * 7)))
            elif k == 'tim': _pan8(s, 'tim', p, h, 1.8, (.24, .18, .125))
            if hh: o = [np.array(v) for v in z.parallel_offset(.55, 'right').coords]; _hed8(s, o, hh, random.Random(int(p[0][0] * 7)))
def okpre(s):
    if OKCAR.intersects(s.big): s.clear.append(OKCAR); s.surf.append(('tar', _rest(OKCAR), (.120, .115, .108), -2))
_pre151 = paulpre
def paulpre(s): _pre151(s); okpre(s)
_o8t15 = old8things
def old8things(s): _o8t15(s); okthings(s)                                        # both old and new tiles come through here

# ================================================= the ground round the fire station bend, and along Kilbowie Road as far as Montrose Street (exec'd after cbpaulg.py)
_GL = {'S': [[(1, .82), (.8, .98), (.2, .98), (0, .82), (0, .66), (.2, .52), (.8, .48), (1, .34), (1, .18), (.8, .02), (.2, .02), (0, .18)]], 'L': [[(0, 1), (0, .02), (1, .02)]], 'O': [[(.25, 1), (.75, 1), (1, .8), (1, .2), (.75, 0), (.25, 0), (0, .2), (0, .8), (.25, 1)]], 'W': [[(0, 1), (.22, 0), (.5, .7), (.78, 0), (1, 1)]], 'A': [[(0, 0), (.5, 1), (1, 0)], [(.2, .36), (.8, .36)]], '8': [[(.25, .52), (0, .68), (0, .86), (.25, 1), (.75, 1), (1, .86), (1, .68), (.75, .52), (.25, .52), (0, .36), (0, .14), (.25, 0), (.75, 0), (1, .14), (1, .36), (.75, .52)]], '2': [[(0, .8), (.2, 1), (.8, 1), (1, .8), (1, .62), (0, .02), (1, .02)]], 'B': [[(0, 0), (0, 1), (.75, 1), (.95, .88), (.95, .66), (.75, .54), (0, .54)], [(.75, .54), (1, .4), (1, .14), (.75, 0), (0, 0)]], 'U': [[(0, 1), (0, .2), (.25, 0), (.75, 0), (1, .2), (1, 1)]]}
def roadword(s, p, t, word, h=2.0, w=.62, gap=.30, sw=.115, col=None):
    """long letters painted on the road for whoever is driving along t"""
    t = np.array(t, float) / np.linalg.norm(t); rt = np.array([-t[1], t[0]]); p = np.array(p, float); tot = len(word) * w + (len(word) - 1) * gap
    if not s.big.contains(Point(p)): return
    for i, ch in enumerate(word):
        for pl in _GL.get(ch, []):
            Q = [p + rt * (-tot / 2 + i * (w + gap) + x * w) + t * (y - .5) * h for x, y in pl]
            for a, b in zip(Q, Q[1:]): d = (b - a) / max(1e-6, np.linalg.norm(b - a)); n = np.array([-d[1], d[0]]) * sw / 2; e = d * sw * .35; paint(s, [a - e + n, b + e + n, b + e - n, a - e - n], col or WHT, .42, .015)
def lanetext(s, p, t, word, k=.5):
    """the same, set in the left-hand lane: k = how far out from the middle of the road"""
    z = side_of(p, 8)
    if z is None: return
    t = np.array(t, float); u = z[3] / np.linalg.norm(z[3]); u = u if u @ t > 0 else -u; rt = np.array([-u[1], u[0]]); hw = z[0]['w']; n = len(word); m = hw * .62; roadword(s, z[2] - rt * hw * k, u, word, 2.2, m / (n + .45 * (n - 1)), m / (n + .45 * (n - 1)) * .45, .10)
def boxhatch(s, q, col=None, st=1.5, sw=.11):
    """yellow box junction: an outline and two sets of diagonals"""
    col = col or (.52, .36, .05); g = Polygon(q)
    if not g.intersects(s.box): return
    seg = [list(zip(q, list(q[1:]) + [q[0]]))][0]; c = np.array(g.centroid.coords[0]); u = np.array(q[1], float) - q[0]; u = u / np.linalg.norm(u); v = np.array([-u[1], u[0]]); R = 40
    for dg in ((u + v) / math.sqrt(2), (u - v) / math.sqrt(2)):
        n = np.array([-dg[1], dg[0]])
        for k in range(-20, 21):
            l = LineString([c + n * k * st - dg * R, c + n * k * st + dg * R]).intersection(g)
            if not l.is_empty and l.geom_type == 'LineString' and l.length > .3: seg.append(tuple(l.coords[:]))
    for a, b in seg:
        a, b = np.array(a, float)[:2], np.array(b, float)[:2]; m = max(1, int(np.linalg.norm(b - a) / 1.6)); d = (b - a) / np.linalg.norm(b - a); n = np.array([-d[1], d[0]]) * sw / 2
        for i in range(m): p, r_ = a + (b - a) * i / m, a + (b - a) * (i + 1) / m; paint(s, [p + n, r_ + n, r_ - n, p - n], col, .45, .013)
def closegap(s, box, r=1.35, col=(.125, .121, .114)):
    """a pavement and the footpath the map draws beside it are one and the same: fill the sliver left between them"""
    if not box.intersects(s.big): return
    b = box.intersection(s.big.buffer(6)); g = unary_union([P[k].intersection(b) for k in ('ROAD', 'WALK', 'PATH')]); f = g.buffer(r).buffer(-r - .01).difference(g.buffer(-.02)).difference(P['BL'].intersection(b).buffer(.2)).intersection(s.big); [s.surf.append(('tar', q, col, 1)) for q in parts(f, 'Polygon') if q.area > .05]
FIREZ = sbox(498, 238, 632, 362)
def flagpole(s, p, h, flag=None, U=(.9, -.3)):
    if not s.inside(*p): return
    W = s.w; y = s.gy(*p); at = lambda v, a=0: (p[0] + U[0] * a * S, y + v * S, p[1] + U[1] * a * S); W.cyl('metal', at(-.1), at(h), .055 * S, .035 * S, (.62, .63, .63), 7, dens=4); W.solids.append([[p[0] + a, p[1] + b] for a, b in ((-.05, -.05), (.05, -.05), (.05, .05), (-.05, .05))])
    if flag == 'saltire':
        BL_, WH_ = (.035, .13, .46), (.60, .61, .62); hh, ww, n = 1.15, 1.8, 6; f = lambda i: .10 * math.sin(i * 1.5) * i / n; V_ = np.array([-U[1], U[0]]); q = lambda i, v, o=0.: (p[0] + (U[0] * ww * i / n + V_[0] * (f(i) + o)) * S, y + (h - .15 - hh + v * hh - .10 * i / n) * S, p[1] + (U[1] * ww * i / n + V_[1] * (f(i) + o)) * S)
        for i in range(n):
            W.poly('cloth', [q(i, 0), q(i + 1, 0), q(i + 1, 1), q(i, 1)], BL_, dens=8, two=True); a, b = i / n, (i + 1) / n
            for g in (lambda x: x, lambda x: 1 - x):
                for o in (.012, -.012): W.poly('cloth', [q(i, max(0, g(a) - .11), o), q(i + 1, max(0, g(b) - .11), o), q(i + 1, min(1, g(b) + .11), o), q(i, min(1, g(a) + .11), o)], WH_, dens=8, two=True)
FWALL = [(566.0, 275.6), (583.7, 273.5), (595.0, 270.9), (603.6, 268.3), (610.2, 264.7), (617.9, 260.6)]
def firepre(s):
    W = s.w; closegap(s, sbox(500, 240, 640, 372))
    s.surf += [('tar', Polygon(q), c, o) for q, c, o in (([(505.0, 317), (518.2, 319.3), (523.6, 324), (520.9, 348), (521.2, 354), (503.4, 354), (502.6, 338)], (.112, .108, .102), 2), ([(507.6, 304), (522.5, 305), (520.6, 319.6), (507.0, 317.6)], (.118, .113, .106), 2), ([(505, 251), (511, 249.8), (514.8, 256.4), (518.2, 261.4), (552.2, 259.2), (560.8, 259.2), (561.4, 263.2), (550, 265.1), (527, 268.4), (519.4, 270.6), (516.8, 273.4)], (.130, .125, .118), 2), ([(516.8, 273.4), (519.4, 270.5), (527, 268.3), (550, 265.0), (561.4, 263.4), (562, 267.4), (550, 269.4), (527, 274.6), (518.4, 279)], (.125, .121, .114), 1))]
    s.clear += [Polygon([(505, 317), (523, 320), (521, 354), (503, 354)]), Polygon([(507.6, 304), (522.5, 305), (520.6, 319.6), (507.0, 317.6)]), Polygon([(511, 249), (520, 248.6), (552.6, 254), (561, 259), (561.4, 263.2), (550, 265), (519.4, 270.6)])]
    BW, BC = (.235, .205, .160), (.27, .255, .23); s.wall(FWALL, 1.25, .34, 'brick', BW, BC, dirt=.8); s.pier(FWALL[0], np.array([.99, -.1]), 1.4, 'brick', BW, .45)
    s.panels('rail', [(566.0, 275.6), (553.2, 277.2)], 1.2, 2.); s.panels('rail', [(549.3, 277.6), (540.3, 278.8), (530.4, 280.3), (525.4, 281.9), (521.0, 284.7), (516.3, 290.7), (513.5, 297.3)], 1.2, 2.)
    s.wall([(513.5, 297.3), (512.2, 306.0), (510.9, 314.6)], .55, .26, 'brick', BW, BC, dirt=.8); s.panels('rail', [(513.9, 297.5), (512.6, 306.2), (511.3, 314.8)], 1.75, 2.); s.panels('rail', [(518.0, 319.3), (514.9, 318.9)], 1.75, 2.); s.panels('rail', [(511.3, 314.8), (510.8, 316.4)], 1.75, 1.)
    # in front of the funeral director's: a low rough wall with a clipped hedge behind it, and the high wall holding back the bank
    LW = [(519.6, 270.4), (527.0, 268.3), (538.0, 266.7), (549.6, 265.0)]; s.wall(LW, .72, .26, 'plain', (.22, .21, .19), (.27, .26, .24), dirt=.9); s.hedge([np.array(p) + [0, -.62] for p in LW], 1.35, random.Random(9)); s.wall([(560.6, 258.9), (561.8, 262.6)], 1.0, .3, 'harl', (.36, .355, .335), (.30, .295, .28), dirt=.8); s.hedge([np.array(p) for p in ((553.6, 263.9), (561.6, 263.2))], 1.05, random.Random(10))
    s.wall([(552.2, 258.9), (556.4, 258.9), (560.6, 258.9)], 2.0, .34, 'harl', (.36, .355, .335), (.30, .295, .28), dirt=.8); s.panels('rail', [(516.6, 272.6), (519.3, 270.6)], 1.1, 1.); s.panels('rail', [(549.9, 264.9), (553.3, 264.2)], 1.05, 1.)
def firethings(s):
    yellows(s, 'Kilbowie Road', sbox(498, 240, 625, 352)); 
    for p, t, w, k in (((583.5, 266.4), (-.985, .17), 'SLOW', .5), ((532.0, 272.6), (-.95, .28), 'SLOW', .5), ((503.4, 318.0), (-.13, .99), 'A82', .46), ((502.2, 331.0), (-.13, .99), 'A82', .46)): lanetext(s, p, t, w, k)
    boxhatch(s, [(509.2, 331.6), (518.0, 332.6), (516.7, 345.8), (507.7, 344.6)])
    for k in range(2): p = np.array([518.6 - 2.6 * k, 325.4]); boxhatch(s, [tuple(p), tuple(p + [2.0, .2]), tuple(p + [1.7, 3.4]), tuple(p + [-.3, 3.2])], st=1.0, sw=.08)
    signon(s, (511.0, 304.0), (.1, -1.), 'a82dir', 3.4, 3.1, 1.9, posts=2)
    if s.inside(523.6, 282.0): y = s.gy(523.6, 282.0); f = bframe(s, (523.6, 282.2), (.82, -.57), y, 'trim', (.028, .075, .058), 1.7); obox(s, f, 0, 1.7, 0, 1.25, -.25, .25, 'trim', (.028, .075, .058)); solid(s, f, 0, 1.7, -.25, .25)
    flagpole(s, (529.4, 267.0), 6.2, 'saltire'); r = random.Random(12)
    for i in range(9): x = 531 + i * 2.1; q = (x, 263.6 + .5 * r.random()); s.inside(*q) and i not in (3, 7) and s.bush.append((i % 2, *q, r.uniform(.6, 1.0)))
    for p, u, k in (((512.6, 309.0), (.99, .1), 5), ((513.0, 312.2), (-.99, -.1), 9), ((519.2, 309.4), (.99, .1), 14), ((515.6, 266.6), (.6, .8), 3), ((524.6, 264.6), (.99, .0), 21)): s.car(np.array(p), np.array(u), random.Random(k))
_paulpre, _paulthings = paulpre, paulthings
def paulpre(s): _paulpre(s); FIREZ.intersects(s.big) and firepre(s); 'kilbpre' in globals() and KILZ.intersects(s.big) and kilbpre(s)
def paulthings(s): _paulthings(s); FIREZ.intersects(s.big) and firethings(s); 'kilbthings' in globals() and KILZ.intersects(s.big) and kilbthings(s)
# ---------------------------------------- Kilbowie Road from the canal up to Montrose Street
KILZ = sbox(470, 1238, 640, 1640); _KB = [r for r in ROADS if r['name'] == 'Kilbowie Road' and r['line'].intersects(sbox(500, 1240, 600, 1640)) and r['w'] > 2.8]
def _kbx(z):
    """the middle of Kilbowie Road at a given latitude, and which way it runs (southwards)"""
    l = LineString([(400, z), (700, z)]); q = [r['line'].intersection(l) for r in _KB]; x = [g.x for p in q if not p.is_empty for g in getattr(p, 'geoms', [p]) if g.geom_type == 'Point' and 480 < g.x < 610]; return float(np.mean(x)) if x else None
_KZ = [z for z in np.arange(1244., 1639., 4.) if _kbx(z) is not None]; _KX = [_kbx(z) for z in _KZ]
def kbp(z, o):
    """a point o units east (+) or west (-) of the middle of the road"""
    x = float(np.interp(z, _KZ, _KX)); d = np.array([float(np.interp(z + 3, _KZ, _KX)) - float(np.interp(z - 3, _KZ, _KX)), 6.]); d = d / np.linalg.norm(d); n = np.array([d[1], -d[0]]); return np.array([x, z]) + n * o
kbl = lambda z0, z1, o, st=8.: [kbp(z, o if np.isscalar(o) else np.interp(z, [z0, z1], o)) for z in np.linspace(z0, z1, max(2, int(abs(z1 - z0) / st) + 1))]
def bars(s, pts, h, col, base=0., sp=.155, post=2.4):
    """flat upright bars between two rails, in any colour"""
    pts = [np.array(p, float) for p in pts]
    for a, b in zip(pts, pts[1:]):
        L = np.linalg.norm(b - a); n = max(1, round(L / (post * S))); v = np.array([-(b - a)[1], (b - a)[0]]) / L * .02 * S
        for i in range(n):
            p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; m = (p + q) / 2
            if not s.inside(*m): continue
            y0, y1 = s.gy(*p) + base * S, s.gy(*q) + base * S; w = np.linalg.norm(q - p) / S; u = (q - p) / np.linalg.norm(q - p); v = np.array([-u[1], u[0]]) * .02 * S; at = lambda t, z, o=0.: (p[0] + (q[0] - p[0]) * t + v[0] * o, y0 + (y1 - y0) * t + z * S, p[1] + (q[1] - p[1]) * t + v[1] * o)
            for z in (.10, h - .06):
                for o in (1, -1): e = [at(0, z, o), at(1, z, o), at(1, z + .06, o), at(0, z + .06, o)]; s.w.poly('trim', e if o < 0 else e[::-1], col, dirt=.4, dens=4, two=True)
            e = [at(0, h, 1.6), at(1, h, 1.6), at(1, h, -1.6), at(0, h, -1.6)]; s.w.poly('trim', e if np.cross(np.subtract(e[1], e[0]), np.subtract(e[2], e[0]))[1] > 0 else e[::-1], tuple(min(.6, 1.15 * x) for x in col), dirt=.3, dens=4); k = max(2, round(w / sp)); f = .023 / w
            for j in range(1, k): t = j / k; s.w.poly('trim', [at(t - f, .1), at(t + f, .1), at(t + f, h - .03), at(t - f, h - .03)], col, dirt=.3, dens=3, two=True)
            s.w.cyl('trim', at(0, -base - .1), at(0, h + .04), .045 * S, .045 * S, col, 5, dens=4)
        s.w.solids.append([list(map(float, z)) for z in (a - v * 2, b - v * 2, b + v * 2, a + v * 2)]) if s.big.intersects(LineString([a, b])) else None
def kilbpre(s):
    W = s.w; E0 = 4.75; r = random.Random(s.I * 5 + s.J)
    # the strip between the main road and the service road: rough grass, then the ground falls away behind a wall
    g = Polygon([tuple(p) for p in kbl(1533, 1622, 4.65)] + [tuple(p) for p in kbl(1622, 1533, (8.6, 7.4))]); s.surf.append(('grass', g, (.105, .110, .044), 1)); g2 = Polygon([tuple(p) for p in kbl(1410, 1530, 5.0)] + [tuple(p) for p in kbl(1530, 1410, (7.4, 9.0))]); s.surf.append(('grass', g2, (.085, .092, .040), 1))
    s.panels('guard', kbl(1579.5, 1620, 4.95), 1.15, 2.)
    BW, BC = (.082, .064, .052), (.20, .19, .17); wl = kbl(1533.4, 1577.5, 5.0); s.wall(wl, 1.35, .40, 'brick', BW, BC, dirt=.9); s.pier(wl[0], np.array([.1, 1.]), 1.6, 'brick', BW, .62); s.pier(wl[-1], np.array([.1, 1.]), 1.45, 'brick', BW, .5)
    # a concrete upstand and bronze bars above the lower car park
    BZ = (.135, .120, .100)
    for z0, z1 in ((1418.2, 1474.0), (1479.5, 1528.8), (1337.0, 1409.4)): s.wall(kbl(z0, z1, 5.05), .34, .34, 'plain', (.25, .24, .22), (.28, .27, .25), dirt=.8); bars(s, kbl(z0, z1, 5.05), 1.08, BZ, .34)
    pass
    # west side: brick wall by Spectrum House, blue palisade, the care home's blue railings on a dwarf wall
    s.wall(kbl(1336, 1390, -5.0), 1.75, .36, 'brick', (.265, .095, .060), (.15, .12, .10), dirt=.7); s.panels('palis', kbl(1392.5, 1438, -5.4), 2.1, 2.4, (.10, .20, .55), (.10, .20, .55)); s.panels('guard', kbl(1346, 1388, -3.55), 1.1, 2.); s.panels('guard', kbl(1348, 1395.5, 3.55), 1.1, 2.); s.panels('guard', kbl(1402.5, 1424, 3.55), 1.1, 2.)
    cw = kbl(1508.5, 1531, -5.0); s.wall(cw, .72, .30, 'brick', (.115, .075, .055), (.20, .185, .165), dirt=.8); bars(s, cw, 1.05, (.035, .095, .30), .72)
    for z in (1531.6, 1535.4):
        p = kbp(z, -5.0); s.pier(p, np.array([.1, 1.]), 2.3, 'plain', (.030, .075, .27), .72); y = s.gy(*p); s.inside(*p) and [W.cyl('trim', (p[0], y + a * S, p[1]), (p[0], y + b * S, p[1]), ra * S, rb * S, (.035, .10, .38), 14, dens=5) for a, b, ra, rb in ((2.34, 2.5, .22, .33), (2.5, 2.72, .33, .36), (2.72, 2.94, .36, .26), (2.94, 3.05, .26, .02))]
    for z0, z1, o, h in ((1552, 1562, -7.6, 2.0), (1564, 1572, -7.4, 1.8), (1574.5, 1580, -7.2, 1.9), (1583, 1594, -8.2, 2.3)): s.hedge([np.array(p) for p in kbl(z0, z1, o, 4.)], h, random.Random(int(z0)))
    # the round beds at the business park's gate
    s.surf += [('slab', Polygon([(531.0, 1463.5), (531.0, 1480), (528.0, 1488.4), (510.4, 1483.6), (512.4, 1477.6), (523.6, 1467.6)]), (.175, .170, .155), 2), ('grass', Polygon([(528.4, 1497.0), (526.6, 1515.5), (513.2, 1498.6), (511.2, 1492.2)]), (.074, .102, .034), 2)]
    for c_, rad in (((521.6, 1476.6), 4.4), ((519.0, 1501.4), 4.2)): s.surf += [('slab', Point(c_).buffer(rad + 1.5), (.19, .185, .17), 1), ('grass', Point(c_).buffer(rad), (.070, .098, .032), 0)]; s.clear.append(Point(c_).buffer(rad + 1.5)); [s.bush.append((k % 2, c_[0] + (rad - .9) * math.cos(k * .52), c_[1] + (rad - .9) * math.sin(k * .52), .62 + .22 * (k * 7 % 5) / 5)) for k in range(12) if s.inside(c_[0] + (rad - .9) * math.cos(k * .52), c_[1] + (rad - .9) * math.sin(k * .52))]
    # the office block's front: a low dark wall with bars, lawn behind
    ow = kbl(1259, 1291, -5.1); s.wall(ow, .55, .30, 'brick', (.075, .055, .045), (.15, .14, .125), dirt=.8); s.panels('rail', ow, 1.35, 2.); s.surf.append(('grass', Polygon([tuple(p) for p in kbl(1276, 1291, -5.3)] + [(558.4, 1291), (559.4, 1284), (561, 1276)]), (.074, .102, .034), 1))
def kilbthings(s):
    W = s.w; r = random.Random(s.I * 3 + s.J * 11); WHM = (.60, .61, .59)
    yellows(s, 'Kilbowie Road', sbox(500, 1240, 600, 1342))
    # the Clyde totem: two blue posts, a board of shop names, the oval sign on top
    p = np.array([525.2, 1583.6])
    if s.inside(*p):
        v = np.array([.12, .993]); u = np.array([v[1], -v[0]]); y = s.gy(*p); BLU = (.020, .052, .30)
        for sg in (1, -1): f = Frame(W, p - u * sg * 1.05 * S, p + u * sg * 1.05 * S, y, 1, 'trim', BLU); obox(s, f, 0, 2.1, .2, 10.4, 0, .22, 'trim', BLU) if sg > 0 else f.box('trim', 0, 2.1, .2, 10.4, .0, .001, BLU, .2, 'f', dens=5); [f.box('trim', a, a + .30, 0, 10.7, .0, .34, BLU, .2, 'flrt', dens=5) for a in (0, 1.8)]; sign3(None, f, 'clydn', .32, 1.5, 1.46, 6.2, .24, .8)
        for sg in (1, -1):
            f = Frame(W, p - u * sg * 1.6 * S, p + u * sg * 1.6 * S, y, 1, 'trim', (.62, .64, .66)); A_ = np.linspace(0, 2 * math.pi, 25)[:-1]; e = [(1.6 + 1.62 * math.cos(t), 9.1 + .92 * math.sin(t)) for t in A_]; a_ = SG4['clydh']; mu, mv, ru, rv = (a_[0] + a_[2]) / 2, (a_[1] + a_[3]) / 2, (a_[2] - a_[0]) / 2, (a_[3] - a_[1]) / 2; W.poly('sign4', [f.P(q, h, .52) for q, h in e], (.5,) * 3 if NIGHT else (0, 0, 0), uv=[(mu + ru * .97 * math.cos(t), mv + rv * .505 * math.sin(t)) for t in A_], dens=12)
            for (q, h), (q1, h1) in zip(e, e[1:] + e[:1]): W.poly('trim', [f.P(q, h, 0), f.P(q1, h1, 0), f.P(q1, h1, .52), f.P(q, h, .52)][::-1], (.42, .43, .44), dens=5, two=True)
        W.solids.append([list(map(float, p + u * a + v * b)) for a, b in ((-.75, -.2), (.75, -.2), (.75, .2), (-.75, .2))]); NIGHT and W.pts.append((np.array([p[0], y + 6.4 * S, p[1]]), (.7, .8, 1.), 1.6))
    # cars along the back of the centre and in the lower car park
    for z0, z1, o, st in ((1518, 1589, 5.6, 1.95), (1596, 1622, 5.2, 2.3), (1434, 1470, 6.2, 2.1)):
        z = z0
        while z < z1:
            if random.Random(int(z * 10)).random() < .50:
                wx_ = float(np.interp(z, [1431, 1474.4, 1474.5, 1514, 1514.1, 1593, 1594, 1626], [565.4, 558.5, 553.4, 546.8, 548.9, 535.8, 540.6, 535.3])); q = np.array([wx_ - o * .62, z]); s.inside(*q) and s.car(q, np.array([.987, .16]) * (1 if r.random() < .7 else -1), random.Random(int(z * 31)))
            z += st
    # skips and bins at the doors
    for x, z in ((547.8, 1521), (543.9, 1545), (541.0, 1562.4), (537.3, 1599.0), (536.4, 1604.6), (535.0, 1613.5), (549.4, 1489)):
        if s.inside(x, z): y = s.gy(x, z); f = bframe(s, (x, z), (.16, -.987), y, 'trim', (.03, .12, .06), 1.4); obox(s, f, 0, 1.4, .1, 1.3, -.5, .5, 'trim', (.03, .12, .06) if int(z) % 2 else (.05, .055, .06)); solid(s, f, 0, 1.4, -.5, .5)
    # banners along the fence at the corner of the business park, the judo club's by Spectrum House
    for k in range(3):
        p, q = np.array([507.6, 1492.6]) + np.array([6.4, 1.85]) * k, np.array([507.6, 1492.6]) + np.array([6.4, 1.85]) * (k + .93); m = (p + q) / 2
        if s.inside(*m): y = s.gy(*m); f = Frame(W, q, p, y, 1, 'trim', (.4, .4, .4)); f = f if f.N[2] < 0 else Frame(W, p, q, y, 1, 'trim', (.4, .4, .4)); L_ = f.W; f.box('trim', 0, L_, .45, .45 + L_ / 10, 0, .03, (.5, .5, .5), .2, 'flrtu', dens=6); W.poly('trim', [f.P(L_, .45, -.005), f.P(0, .45, -.005), f.P(0, .45 + L_ / 10, -.005), f.P(L_, .45 + L_ / 10, -.005)], (.45, .45, .44), dens=5); sign3(None, f, 'banns', 0, .45, L_, L_ / 10, .035, .25); [W.cyl('trim', f.P(x, -.1, -.05), f.P(x, 1.5, -.05), .04 * S, .04 * S, (.06, .10, .07), 5, dens=4) for x in np.linspace(.1, L_ - .1, 4)]
    p, q = kbp(1398.6, -5.25), kbp(1402.8, -5.25); m = (p + q) / 2
    if s.inside(*m): f = Frame(W, p, q, s.gy(*m), 1, 'trim', (.5, .5, .5)); f = f if f.N[0] > 0 else Frame(W, q, p, s.gy(*m), 1, 'trim', (.5, .5, .5)); f.box('trim', .1, 3.3, .35, 1.95, .0, .04, (.6, .6, .6), .2, 'flrtu', dens=6); sign3(None, f, 'judo', .12, .37, 3.1, 1.55, .045, .25)
    signon(s, tuple(kbp(1505.4, -6.3)), (.95, -.3), 'cctsig', 2.0, 1.6, 1.2, (.05, .10, .30), posts=2, back=(.05, .10, .34)); [flagpole(s, q, 8.5) for q in ((516.2, 1508.6), (512.4, 1511.6), (508.6, 1514.6))]
    # danger boards on the parapets of the railway bridge
    for z, sg in ((1315.4, 1), (1322.6, 1), (1316.4, -1), (1325.4, -1)):
        p = kbp(z, sg * 4.36); d = kbp(z + 1, sg * 4.36) - p; d = d / np.linalg.norm(d); n = np.array([d[1], -d[0]]) * -sg
        if s.inside(*p): y = float(s.gy(*kbp(z, sg * 2.5))) + .15; f = Frame(W, p + d * .32 * S, p - d * .32 * S, y, 1, 'trim', (.5, .4, .02)); f = f if f.N[[0, 2]] @ n > 0 else Frame(W, p - d * .32 * S, p + d * .32 * S, y, 1, 'trim', (.5, .4, .02)); f.box('trim', 0, .64, .35, 1.31, 0, .03, (.55, .45, .02), .2, 'flrtu', dens=7); sign3(None, f, 'danger', 0, .35, .64, .96, .035, .15)
    # the tan hatched middle of the road above the shops, edged in white zigzag
    for z in np.arange(1352., 1392., 1.6):
        a, b_ = kbp(z, 0), kbp(z + 1.6, 0); m = (a + b_) / 2
        if not s.big.contains(Point(m)): continue
        d = (b_ - a) / np.linalg.norm(b_ - a); n = np.array([d[1], -d[0]]); k = int(round((z - 1352) / 1.6)); w0, w1 = (.62, .92) if k % 2 else (.92, .62); paint(s, [a + n * w0, b_ + n * w1, b_ - n * w1, a - n * w0], (.300, .235, .160), .55, .010); [paint(s, [a + n * e * w0 * 1.0, b_ + n * e * w1, b_ + n * e * (w1 - .11), a + n * e * (w0 - .11)], WHT, .4, .015) for e in (1, -1)]
    # the wood on the east side, taller than the road is high, and the planting round Spectrum House
    rr = random.Random(31)
    for k in range(9): z = 1318 + k * 3.9; q = kbp(z, 8.6 + 3.2 * rr.random()); s.free_tree(tuple(q), rr.choice([0, 0, 1, 3]) if k else 1, 14.5 + 3.5 * rr.random())
    for k in range(9): q = kbp(1340 + k * 5.6, -9.4 - 3. * rr.random()); s.free_tree(tuple(q), rr.choice([0, 1, 2]), 7.5 + 3 * rr.random())
    for k in range(10): q = kbp(1393 + k * 4.6, -8.4 - 2. * rr.random()); s.inside(*q) and s.bush.append((k % 2, float(q[0]), float(q[1]), rr.uniform(1.2, 2.2)))
    for (x, z), k_, h in (((511.2, 1553.8), 0, 10.5), ((509.6, 1562.6), 1, 11.5), ((507.2, 1572.4), 0, 12.), ((503.8, 1585.0), 0, 11.), ((515.8, 1541.5), 0, 11.5), ((513.4, 1546.6), 0, 12.5), ((563.6, 1286.4), 2, 12.0), ((560.2, 1291.6), 2, 9.5)): s.free_tree((x, z), k_, h)
    for k in range(8): z = 1262 + k * 2.6; q = (float(kbp(z, -7.0)[0]), z); s.inside(*q) and not 1266 < z < 1272 and s.bush.append((k % 2, *q, .75 + .3 * rr.random()))

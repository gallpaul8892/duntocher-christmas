# ================================================= the ground round the places reported late on New Year's night: the wall up Farm Road, the Hibs' ground, the garage yard, the forecourt on Cochno Road, the turning place on Mountblow Road, the Titan's deck (exec'd after cbpaulg7.py)
CO_ = airp(495.8, -158.7); HB = airp(7.8, -154.8); MB_ = airp(-804.1, 7.6)
def slab_(s, pts, y0, y1, col, mat='plain', dirt=.4):
    """a block with a level top standing on any outline"""
    W = s.w; c = [np.array(p, float) for p in pts]; c = c if Polygon(c).exterior.is_ccw else c[::-1]; m = sum(c) / len(c)
    for a, b in zip(c, c[1:] + c[:1]):
        n = np.array([(b - a)[1], -(b - a)[0]]); q = [(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])]; W.poly(mat, q[::-1], col, dirt=dirt, dens=6, two=True)
    W.poly(mat, [(p[0], y1, p[1]) for p in c[::-1]], col, dirt=dirt, dens=5, two=True)
def bxs(s, p, u, L, D, H, col, roof=None, mat='trim', lift=0.):
    """a plain box set down square to u: length, depth, height in metres"""
    if not s.inside(*p): return
    p = np.array(p, float); u = np.array(u, float); u /= np.linalg.norm(u); v = np.array([-u[1], u[0]]); c = [p + u * a * L / 2 * S + v * b * D / 2 * S for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; y = min(float(s.yoff(*q)) for q in c); slab_(s, c, y - .15, y + (H + lift) * S, col, mat); s.w.solids.append([list(map(float, q)) for q in c]); return c, y
def twall(s, l, ter, name, back, lift):
    """a retaining wall: brick or stone from the pavement up to the garden behind it, coped, with a railing along the top"""
    W = s.w; n = max(2, int(l.length / 1.1)); q = [np.array(l.interpolate(i / n, normalized=True).coords[0][:2]) for i in range(n + 1)]; BR, CP = ((.120, .088, .066), (.20, .19, .17)) if name == 'farm' else ((.150, .075, .050), (.19, .10, .07)) if name == 'low' else ((.20, .17, .13), (.27, .26, .24))
    for a, b in zip(q, q[1:]):
        m = (a + b) / 2
        if not s.inside(*m): continue
        u = (b - a) / np.linalg.norm(b - a); k = np.array([-u[1], u[0]]); k = k if ter.contains(Point(m + k * .8)) else -k; lo = [float(s.yoff(*(p - k * .2))) for p in (a, b)]; hi = [max(float(s.yoff(*(p + k * 1.0))) + .05, l0 + .3) for p, l0 in zip((a, b), lo)]; A, B = a - k * .02, b - k * .02; C_, D_ = b + k * .30, a + k * .30; Y_ = lambda p, h: (float(p[0]), h, float(p[1]))
        W.poly('brick' if name != 'fal' else 'rubble2', [Y_(A, lo[0] - .2), Y_(B, lo[1] - .2), Y_(B, hi[1]), Y_(A, hi[0])], BR, dirt=.65, dens=8, two=True); A2, B2 = a - k * .07, b - k * .07; W.poly('plain', [Y_(A2, hi[0] + .06), Y_(B2, hi[1] + .06), Y_(C_, hi[1] + .06), Y_(D_, hi[0] + .06)], CP, dirt=.5, dens=6, two=True); W.poly('plain', [Y_(A2, hi[0]), Y_(B2, hi[1]), Y_(B2, hi[1] + .06), Y_(A2, hi[0] + .06)], CP, dirt=.5, dens=6, two=True); W.poly('plain', [Y_(D_, hi[0] - .4), Y_(C_, hi[1] - .4), Y_(C_, hi[1] + .06), Y_(D_, hi[0] + .06)], CP, dirt=.5, dens=5, two=True)
        if name != 'farm': W.solids.append([list(map(float, p)) for p in (A, B, C_, D_)]); continue
        W.solids.append([list(map(float, p)) for p in (A, B, C_, D_)]); WH = (.50, .50, .48); p0, p1 = a + k * .14, b + k * .14
        for h0, h1 in ((.14, .17), (.98, 1.04)): W.poly('trim', [Y_(p0, hi[0] + .06 + h0 * S), Y_(p1, hi[1] + .06 + h0 * S), Y_(p1, hi[1] + .06 + h1 * S), Y_(p0, hi[0] + .06 + h1 * S)], WH, dens=5, two=True)
        m_ = max(1, int(np.linalg.norm(b - a) / .135))
        for i in range(m_): p = p0 + (p1 - p0) * (i + .5) / m_; y = hi[0] + (hi[1] - hi[0]) * (i + .5) / m_ + .06; d = u * (.016 if i else .034); W.poly('trim', [Y_(p - d, y), Y_(p + d, y), Y_(p + d, y + 1.0 * S), Y_(p - d, y + 1.0 * S)], WH, dens=3, two=True)
TWH = [[np.array(p) for p in l.parallel_offset(.75, 'right').coords] for l, t, n, *_ in hgt.TWALL if n == 'fal']
CFC = Polygon(CO_((845, 498), (905, 492), (930, 560), (922, 618), (866, 640), (846, 606))); CVG = Polygon(CO_((868, 640), (905, 636), (888, 720), (862, 775), (845, 770), (862, 700))); CPE = Polygon(CO_((962, 682), (1046, 704), (1040, 752), (1008, 800), (976, 780), (960, 810), (925, 840), (900, 838), (925, 760)))
def _str8(l, a, b): return Polygon(list(l.parallel_offset(a, 'right').coords) + list(l.parallel_offset(b, 'right').coords)[::-1]).buffer(0)
TWG = unary_union([_str8(l, .34, 3.4) for l, *_ in hgt.TWALL]); TWF = unary_union([Polygon(list(l.parallel_offset(.05, 'left').coords) + list(l.parallel_offset(1.3, 'left').coords)[::-1]).buffer(0) for l, *_ in hgt.TWALL])
DFN = [np.array(p) for p in ((240., -102.5), (252., -105.4), (262., -107.8), (278., -111.7), (294., -115.4), (310., -119.), (326., -121.8), (342., -122.8), (352., -122.2))]; NOWL = unary_union([CFC.union(CVG).buffer(2.4), LineString(DFN).buffer(.8)] + [l.buffer(.5) for l, *_ in hgt.TWALL])
_wal8, _hed8, _pie8 = Tile.wall, Tile.hedge, Tile.pier
def _wall8(s, pts, *a, **k): return None if len(pts) and NOWL.contains(Point(np.mean([p[:2] for p in pts], 0))) else _wal8(s, pts, *a, **k)
def _hedge8(s, p, *a, **k): return None if len(p) and NOWL.contains(Point(np.mean(p, 0))) else _hed8(s, p, *a, **k)
def _pier8(s, p, *a, **k): return None if NOWL.contains(Point(p[0], p[1])) else _pie8(s, p, *a, **k)
Tile.wall, Tile.hedge, Tile.pier = _wall8, _hedge8, _pier8
def railp(s, pts, h, col):
    """a plain pedestrian rail in a colour of its own"""
    W = s.w; Y_ = lambda p, v: (float(p[0]), float(s.yoff(*p)) + v * S, float(p[1]))
    for a, b in zip(pts, pts[1:]):
        if not s.inside(*((a + b) / 2)): continue
        L = np.linalg.norm(b - a); u = (b - a) / L; [W.poly('trim', [Y_(a, v), Y_(b, v), Y_(b, v + .05), Y_(a, v + .05)], col, dens=5, two=True) for v in (.14, h - .2, h - .05)]; W.solids.append([list(map(float, a)), list(map(float, b))])
        for i in range(int(L / .11)): p = a + u * (.055 + i * .11); W.poly('trim', [Y_(p - u * .012, .15), Y_(p + u * .012, .15), Y_(p + u * .012, h - .2), Y_(p - u * .012, h - .2)], (.42, .42, .42), dens=3, two=True)
        for p in (a, b): W.cyl('trim', Y_(p, -.1), Y_(p, h), .03 * S, .03 * S, col, 6, dens=4)
# ---- the Hibs' ground: brick wall and painted palisades to Farm Road, containers behind, the long stand along Beeches Road
HGY = Polygon(HB((552, 395), (628, 395), (622, 470), (592, 560), (572, 590), (545, 560), (551, 470))); HST = [np.array(p) for p in HB((580, 582), (868, 632), (852, 668), (574, 606))]
def hibsthings(s):
    W = s.w; rr = random.Random(4); BK, RD, WH, TB = (.030, .032, .036), (.40, .030, .035), (.56, .56, .55), (.082, .046, .032); ed = lambda z: float(np.interp(z, [-196, -184, -172, -160, -148, -136], [-6.75, -6.2, -5.75, -5.2, -4.5, -3.7]))
    line = lambda z0, z1, n=6, o=.25: [np.array([ed(z) + o, z]) for z in np.linspace(z0, z1, n)]
    s.panels('tim', line(-195.5, -168.5, 12), 1.9, 1.9, TB); railp(s, line(-184.5, -174., 6, -1.75), 1.05, (.40, .03, .035))
    s.wall(line(-166.5, -155.6, 5), 1.9, .36, 'brick', (.155, .110, .080), (.22, .21, .19)); s.wall(line(-151., -137.5, 6), 1.95, .36, 'brick', (.155, .110, .080), (.22, .21, .19))
    def pal(pts, h=1.9):
        for a, b in zip(pts, pts[1:]):
            L = np.linalg.norm(b - a); n = max(1, int(L / .95))
            for i in range(n): cl = rr.choice([BK, BK, BK, RD, RD, WH]); s.panels('palis', [a + (b - a) * i / n, a + (b - a) * (i + 1) / n], h, 1.0, cl)
    pal(line(-155.4, -151.1, 3)); cn = [np.array([ed(-137.3) + .25, -137.3]), np.array([-3.0, -133.2]), np.array([-.9, -131.4])]; pal(cn)
    for p, L, D, c_ in (((-2.9, -163.3), 12.2, 2.5, BK), ((-2.0, -146.), 9.4, 2.5, (.045, .05, .055))):
        o = bxs(s, p, (.06, 1.), L, D, 2.55, c_, None, 'vclad')
        if o: q, y = o; u = np.array([.06, 1.]) / np.linalg.norm([.06, 1.]); [W.poly('trim', [(a[0], y + 2.38 * S, a[1]), (b[0], y + 2.38 * S, b[1]), (b[0], y + 2.58 * S, b[1]), (a[0], y + 2.58 * S, a[1])], RD, dens=5, two=True) for a, b in ((m_ * 1.0 + (m_ - np.array(p)) * .01, n_ + (n_ - np.array(p)) * .01) for m_, n_ in zip(q, q[1:] + q[:1]))]
    bxs(s, (6.0, -170.2), (1, .12), 8.4, 11.0, 3.0, (.34, .35, .355), None, 'vclad')
    if s.inside(-.3, -184.3):                                                   # the white marquee
        u, v = np.array([.99, .1]), np.array([-.1, .99]); c = np.array([-.3, -184.3]); hw, hd = 3.3, 2.5; q = [c + u * a * hw + v * b * hd for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; y = min(float(s.yoff(*p)) for p in q); Yy = lambda p, h: (float(p[0]), y + h * S, float(p[1])); WT = (.66, .665, .665); r0, r1 = (q[0] + q[3]) / 2, (q[1] + q[2]) / 2
        for a, b in zip(q, q[1:] + q[:1]): W.poly('cloth', [Yy(a, -.2), Yy(b, -.2), Yy(b, 2.1), Yy(a, 2.1)], WT, dirt=.25, dens=5, two=True)
        W.poly('cloth', [Yy(q[0], 2.1), Yy(q[1], 2.1), Yy(r1, 3.3), Yy(r0, 3.3)], WT, dens=5, two=True); W.poly('cloth', [Yy(q[2], 2.1), Yy(q[3], 2.1), Yy(r0, 3.3), Yy(r1, 3.3)], WT, dens=5, two=True); [W.poly('cloth', [Yy(a, 2.1), Yy(b, 2.1), Yy(r, 3.3)], WT, dens=5, two=True) for a, b, r in ((q[0], q[3], r0), (q[1], q[2], r1))]; W.solids.append([list(map(float, p)) for p in q])
    # the stand
    a, b, e, f = HST; c0 = sum(HST) / 4
    if s.inside(*c0):
        y = float(np.median([s.yoff(*p) for p in HST])); Yy = lambda p, h: (float(p[0]), y + h * S, float(p[1])); u = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a); RF, ST_ = (.46, .47, .475), (.20, .195, .185); v = (f - a) / np.linalg.norm(f - a); D = np.linalg.norm(f - a)
        W.poly('metal', [Yy(a - v * .5, 3.5), Yy(b - v * .5, 3.5), Yy(e + v * .1, 2.9), Yy(f + v * .1, 2.9)], RF, dirt=.4, dens=4, two=True)
        W.poly('vclad', [Yy(f, -1.2), Yy(e, -1.2), Yy(e, 2.9), Yy(f, 2.9)], BK, dirt=.3, dens=5, two=True); [W.poly('vclad', [Yy(p, -1.2), Yy(q, -1.2), Yy(q, 2.9), Yy(p, 3.4)], BK, dirt=.3, dens=5, two=True) for p, q in ((a, f), (b, e))]; W.poly('trim', [Yy(f + v * .03, 2.35), Yy(e + v * .03, 2.35), Yy(e + v * .03, 2.92), Yy(f + v * .03, 2.92)], RD, dens=5, two=True); W.poly('trim', [Yy(a - v * .52, 3.25), Yy(b - v * .52, 3.25), Yy(b - v * .52, 3.55), Yy(a - v * .52, 3.55)], RD, dens=5, two=True)
        for i in range(4): p, q = a + v * (.25 + i * .2) * D, b + v * (.25 + i * .2) * D; slab_(s, [p, q, q + v * D * .22, p + v * D * .22], y - .2, y + (.25 + i * .3) * S, ST_)
        n = 11; [W.cyl('trim', Yy(a + u * L * i / n + v * .3, 0), Yy(a + u * L * i / n + v * .3, 3.4), .05 * S, .05 * S, BK, 6, dens=4) for i in range(n + 1)]; W.solids.append([list(map(float, p)) for p in HST])
    for z in ((-140.5, -4.1),): p = np.array([z[1] + 1.2, z[0]]); s.inside(*p) and W.cyl('trim', (p[0], s.gy(*p), p[1]), (p[0], s.gy(*p) + 6.5 * S, p[1]), .05 * S, .04 * S, (.55, .55, .55), 6, dens=3)
# ---- the garage yard
EYD = Polygon([(419.5, -109.0), (446.8, -106.6), (449.0, -124.5), (450.5, -144.), (420., -146.), (417.2, -128.)])
def essothings(s):
    s.wall([np.array(p) for p in ((441.6, -107.6), (447.0, -106.9), (453.6, -106.2), (460.2, -105.2))], 1.05, .45, 'rubble2', (.135, .120, .100), (.16, .15, .135)); s.wall([np.array(p) for p in ((416.9, -110.6), (413.0, -111.2), (407.5, -112.0))], .9, .32, 'brick', (.18, .09, .06), (.2, .19, .18))
    for p, u, k in (((429.2, -116.2), (.99, .12), 3), ((434.4, -122.3), (.99, .12), 9), ((421.4, -118.4), (.1, -1), 21), ((420.9, -124.6), (.1, -1), 5), ((447.9, -112.6), (.99, .14), 14), ((437.0, -134.2), (.12, -1), 8), ((437.9, -140.), (.12, -1), 17)): s.car(np.array(p), np.array(u) / np.linalg.norm(u), random.Random(k))
# ---- Cochno Road: broken tarmac in front of the shops, cars on the verge, the bottle banks, the car park over the way
def cochthings(s):
    rr = random.Random(8); no = unary_union([CFC, CVG, CPE]).buffer(.8); s.trees[:] = [t for t in s.trees if not no.contains(Point(t[1], t[2]))]; s.bush[:] = [b for b in s.bush if not no.contains(Point(b[1], b[2]))]
    for p, u, k in (((872, 524), (-.15, 1), 5), ((888, 522), (-.1, 1), 12), ((868, 748), (-.28, 1), 4), ((876, 714), (-.18, 1), 9), ((965, 702), (.25, 1), 2), ((980, 704), (.25, 1), 7), ((996, 708), (.25, 1), 13), ((921, 770), (-.45, 1), 15), ((905, 826), (-.5, 1), 20), ((968, 815), (-.5, 1), 31)): s.car(np.array(CO_(p)[0]), np.array(u) / np.linalg.norm(u), random.Random(k))
    for i, (p, c_) in enumerate((((868, 642), (.06, .16, .08)), ((878, 644), (.06, .16, .08)), ((888, 645), (.30, .31, .32)))): bxs(s, CO_(p)[0], (1, .1), 1.3, 1.1, 1.5, c_)
    G_ = [np.array(p) for p in CO_((912, 640), (918, 625), (924, 608))]; s.panels('guard', G_, 1.05, 2.); s.panels('tim', [np.array(p) for p in CO_((846, 496), (885, 489), (903, 484))], 1.15, 1.8, (.20, .075, .045))
# ---- the old end of Mountblow Road: a turning place with vans left in it, a path away to the Great Western Road, a green triangle with two trees
MTA = Polygon(MB_((583, 497), (600, 484), (632, 476), (654, 490), (658, 520), (672, 562), (700, 592), (752, 600), (772, 630), (742, 662), (700, 640), (652, 592), (612, 540))).buffer(.5); MGR = Polygon(MB_((668, 480), (690, 478), (748, 585), (742, 596), (704, 588), (676, 558), (662, 518)))
def mountthings(s):
    s.trees[:] = [t for t in s.trees if not MTA.buffer(.8).contains(Point(t[1], t[2]))]
    for p, u, k in (((645, 487), (.35, 1), 6), ((596, 502), (.7, 1), 11), ((690, 606), (1, .55), 2)): s.car(np.array(MB_(p)[0]), np.array(u) / np.linalg.norm(u), random.Random(k))
    for p, k, h in (((676, 500), 2, 6.5), ((716, 566), 0, 7.)): all(math.hypot(t[1] - MB_(p)[0][0], t[2] - MB_(p)[0][1]) > 3 for t in s.trees) and s.free_tree(MB_(p)[0], k, h)
# ---- the Titan: white slats between dark piers round the deck, and the parking in front
TC = np.array([631., 458.]); TU, TD = np.array([.8, .6]), np.array([-.6, .8]); tp_ = lambda a, t: TC + TU * a * S + TD * t * S; TDK = Polygon([tp_(*q) for q in ((-25.2, 14.6), (-3.4, 14.6), (-3.4, 20.2), (-25.2, 20.2))])
def titanthings(s):
    W = s.w; DK, WH = (.060, .064, .070), (.62, .62, .60); R_ = [tp_(-25.2, 15.0), tp_(-25.2, 20.2), tp_(-3.6, 20.2), tp_(-3.6, 16.6)]
    for a, b in zip(R_, R_[1:]):
        L = np.linalg.norm(b - a) / S; n = max(1, round(L / 3.6))
        for i in range(n):
            p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
            if not s.inside(*((p + q) / 2)): continue
            y0, y1 = float(s.yoff(*p)), float(s.yoff(*q)); u = (q - p) / np.linalg.norm(q - p); slab_(s, [p + u * x + np.array([-u[1], u[0]]) * z for x, z in ((-.16, -.16), (.16, -.16), (.16, .16), (-.16, .16))], y0 - .2, y0 + 1.25 * S, DK)
            for v in np.arange(.22, 1.08, .165): W.poly('trim', [(p[0], y0 + v * S, p[1]), (q[0], y1 + v * S, q[1]), (q[0], y1 + (v + .11) * S, q[1]), (p[0], y0 + (v + .11) * S, p[1])], WH, dens=5, two=True)
            W.solids.append([list(map(float, p)), list(map(float, q))])
    for i in range(4):
        for j, t in enumerate((17.0, 18.9)): p = tp_(-22.5 + i * 5.4, t); s.inside(*p) and s.thing('bench', p, TU)
# ---- PureGym: the sign and doors at the car park end of the shopping centre
def gymsign(s):
    a, b = np.array([654.1, 1437.2]), np.array([652.7, 1444.9]); m = (a + b) / 2
    if not s.inside(*m): return
    W = s.w; y = float(s.yoff(*(m + np.array([2., 0])))); F = Frame(W, a, b, y - .02, 7.5, 'trim', (.02, .05, .065)); F = F if F.N[0] > 0 else Frame(W, b, a, y - .02, 7.5, 'trim', (.02, .05, .065)); c_ = type('Q', (), dict(w=W))(); TL, WH = (.03, .36, .38), (.66, .66, .66); L = F.W
    F.box('trim', 0, L, 0, 6.6, 0, .55, (.022, .045, .06), .2, 'flrt', dens=7); F.box('trim', 0, L, 6.3, 6.62, .5, .6, TL, .1, 'flrtu', dens=6); HM.let8(c_, F, 'PureGym', 'Liberation Sans', L * .5, 4.3, 1.15, .6, WH, maxw=L * .8, thick=.05); HM.let8(c_, F, 'OPEN 24 HOURS', 'Liberation Sans', L * .5, 3.55, .34, .58, TL, maxw=L * .6)
    F.box('trim', L * .28, L * .72, .05, 2.9, .52, .58, (.06, .10, .12), 0, 'f', dens=7); [F.box('trim', L * p - .04, L * p + .04, .05, 2.9, .56, .64, WH, 0, 'flr', dens=5) for p in (.28, .39, .5, .61, .72)]; F.box('trim', L * .28, L * .72, 2.45, 2.55, .56, .64, WH, 0, 'ftu', dens=5); W.solids.append([list(map(float, F.P(u, 0, d)[[0, 2]])) for u, d in ((0, 0), (L, 0), (L, .6), (0, .6))]); NIGHT and W.pts.append((F.P(L * .5, 4.4, 1.4), (.6, .95, 1.), 1.4))
import sys as _sys8; HM = _sys8.modules['homes']
_pre81, _things81 = paulpre, paulthings
def old8pre(s):
    for g, m, c_, o in ((HGY, 'tar', (.20, .19, .17), -2), (EYD, 'tar', (.175, .165, .150), -2), (CFC, 'tar', (.085, .083, .082), -2), (CVG, 'tar', (.13, .115, .095), -2), (CPE, 'tar', (.140, .125, .110), -2), (MTA, 'tar', (.120, .116, .110), -2), (MGR, 'grass', (.090, .120, .040), -3), (TDK, 'slab', (.28, .27, .25), -2)):
        if g.intersects(s.big): s.clear.append(g); s.surf.append((m, _rest(g), c_, o))
    if TWG.intersects(s.big): s.surf.append(('grass', _rest(TWG), (.088, .118, .040), -3)); s.surf.append(('tar', _rest(TWF), (.17, .155, .135), -3))
def old8things(s):
    near = lambda g, k=14: g.buffer(k).intersects(s.box); near(LineString(DFN), 1) and s.panels('tim', DFN, 1.8, 1.9, (.115, .095, .068)); [twall(s, *t) for t in hgt.TWALL if near(t[0], 2)]; [s.hedge(h, 1.05, random.Random(7)) for h in TWH if near(LineString(h), 2)]
    for g, f in ((HGY, hibsthings), (EYD, essothings), (CFC, cochthings), (MTA, mountthings), (TDK, titanthings), (Point(651, 1445), gymsign)): near(g, 30) and f(s)
def paulpre(s): _pre81(s); old8pre(s)
def paulthings(s): _things81(s); old8things(s)

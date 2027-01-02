# ================================================= the ground of Chapel Road: St Mary's school and church, their walls, gates, paths and trees; the bank at Glenhead Park
YEL, IRON, GRST, RBRK = (.60, .42, .04), (.022, .022, .024), (.27, .25, .215), (.235, .10, .07)
BLG = P['BL']
MUGA = Polygon([(-92.4, -76.4), (-75.7, -82.2), (-67.8, -57.3), (-83.6, -53.4)])
CPK = Polygon([(-39.6, -75.8), (-33.4, -78.5), (-31.0, -76.5), (-23.4, -53.8), (-24.5, -51.6), (-36.7, -50.0), (-41.0, -61.0)])
CROAD = max((r for r in ROADS if r['name'] == 'Chapel Road'), key=lambda r: r['line'].length)
def side(l, sg, t, z0, z1, step=2.):
    """points beside a road, t from its centre, between two heights on the map"""
    q = []; d = 0
    while d <= l.length:
        p, u, n = off(l, d); e = p + n * sg * t; d += step
        if z0 <= e[1] <= z1: q.append(e)
    return q
def slat(s, a, b, r0, col, mat='trim', seg=6): s.w.cyl(mat, a, b, r0 * S, r0 * S, col, seg)
def zigzag(s, l, sg, w, z0, z1, col=YEL):
    """SCHOOL KEEP CLEAR: a zigzag beside the kerb with a line along it"""
    D_ = [d for d in np.arange(0, l.length, 1.15) if z0 <= off(l, d)[0][1] <= z1]; at = lambda d, t: (lambda p, u, n: p + n * sg * t)(*off(l, d))
    for i, (d0, d1) in enumerate(zip(D_, D_[1:])):
        A, B_ = (w - .22, w - 1.02) if i % 2 == 0 else (w - 1.02, w - .22); a, b = at(d0, A), at(d1, B_); u = (b - a) / np.linalg.norm(b - a); v = np.array([-u[1], u[0]]) * .045; paint(s, [a - v, b - v, b + v, a + v], col, .3)
        a, b = at(d0, w - .16), at(d1, w - .16); u = (b - a) / np.linalg.norm(b - a); v = np.array([-u[1], u[0]]) * .035; paint(s, [a - v, b - v, b + v, a + v], col, .35)
def bays(s, a, b, d, n, ln=4.8, fill=.6, seed=1, sg=None):
    """a row of parking bays from a to b, cars pointing along d"""
    a, b, d = np.array(a, float), np.array(b, float), np.array(d, float); d /= np.linalg.norm(d); u = (b - a) / np.linalg.norm(b - a); r = random.Random(seed)
    for i in range(n + 1):
        c = a + (b - a) * i / n; paint(s, [c - d * ln / 2 * S - u * .035, c - d * ln / 2 * S + u * .035, c + d * ln / 2 * S + u * .035, c + d * ln / 2 * S - u * .035], WHT, .35)
        if i < n and r.random() < fill: s.car(a + (b - a) * (i + .5) / n, d * (1 if r.random() < .75 else -1), random.Random(seed * 100 + i))
def shrubs(s, pts, lo, hi, step=1.0, jit=.5, seed=3):
    r = random.Random(seed)
    for a, b in zip(pts, pts[1:]):
        a, b = np.array(a, float), np.array(b, float); n = max(1, int(np.linalg.norm(b - a) / step))
        for i in range(n): q = a + (b - a) * (i + r.random()) / n + [r.uniform(-jit, jit), r.uniform(-jit, jit)]; h = r.uniform(lo, hi); k = r.randrange(2); s.inside(*q) and s.bush.append((k, *q, h))
def ironrail(s, pts, base=.35, h=1.55):
    s.wall(pts, base, .28, 'plain', (.30, .295, .28), (.33, .325, .31)); s.panels('rail', pts, h, 2., lift=(base + .03) * S)
def gate2(s, a, b, h, ang=1.25, col=IRON):
    """a pair of iron gates standing open"""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a) / 2 - .06
    for p, d in ((a, u), (b, -u)):
        for sg in ((1 if d is u else -1) * ang,): c, z = math.cos(sg), math.sin(sg); v = np.array([d[0] * c - d[1] * z, d[0] * z + d[1] * c]); q = p + v * L; s.panels('rail', [p + v * .04, q], h, 1.6)
def frontwall(s, pts, h, mat, col, rail=0, pier=None, cope=(.30, .28, .25)):
    s.wall(pts, h, .34, mat, col, cope); rail and s.panels('rail', pts, rail, 2., lift=(h + .04) * S)
    if pier:
        for a, b in zip(pts, pts[1:]): a, b = np.array(a), np.array(b); u = (b - a) / np.linalg.norm(b - a); n = max(1, round(np.linalg.norm(b - a) / pier)); [s.pier(a + (b - a) * i / n, u, h + rail + .25, mat, col, .42) for i in range(n + 1)]
def chapel(s):
    if not s.big.intersects(sbox(-100, -170, 100, -44)): return
    W = s.w; near = lambda p, k=0: s.box.buffer(k).contains(Point(p)); l = CROAD['line']; w = CROAD['w']; back = w + 1.95 * S + .20; TAR, BARK = (.115, .112, .107), (.10, .055, .03); sf = lambda m, g, c, o=0: s.surf.append((m, g, c, o)); s.clear += [SCHP.buffer(1), CHUP]; ws, es = (-1 if off(l, 5)[2][0] > 0 else 1), (1 if off(l, 5)[2][0] > 0 else -1)
    # ---- the school grounds
    if s.big.intersects(SCHP):
        dpath = LineString([(-49.6, -130.6), (-57.5, -124.6), (-68.8, -115.6), (-71.0, -112.5), (-70.5, -103)]); sf('tar', dpath.buffer(1.25, cap_style=2), TAR); sf('tar', Polygon([(-88.0, -98.6), (-86.0, -83.4), (-75.5, -83.0), (-73.2, -80.8), (-66.6, -57.0), (-63.6, -52.0), (-60.5, -53.0), (-60, -86), (-66, -112), (-72.2, -112), (-72.4, -104.4)]), (.125, .118, .110), 1); sf('tar', CPK, TAR); sf('tar', Polygon([(-57.4, -54.0), (-42, -60), (-36.7, -50.2), (-24, -51.8), (-19.2, -51.4), (-18.2, -47.8), (-27, -46.8), (-34, -46.2), (-44.6, -43.8), (-52.5, -42.6), (-55.4, -45.5)]), TAR, 1); sf('tar', Polygon([(-27.8, -86.2), (-33.0, -86.2), (-40.2, -80.8), (-41.2, -76), (-33.4, -78.5), (-29.6, -80.2)]), TAR, .5); sf('tar', Polygon([(-37.8, -89.4), (-41.4, -93.2), (-42.6, -92.6), (-39.2, -82.4), (-37.8, -82.6)]), (.15, .145, .137), .6); sf('mud', Polygon([(-57.6, -53.2), (-53.0, -54.8), (-50.0, -46.6), (-54.6, -45.2)]), BARK, .4); sf('mud', Polygon([(-93.5, -113.5), (-80, -113.5), (-77.4, -106.5), (-86.8, -103.4), (-89.6, -105)]), BARK, .6)
        sf('pitch', MUGA, (.045, .115, .050), .1)
        m, u, L, Wd = mrr(MUGA); v = np.array([-u[1], u[0]]); L -= 1.6; Wd -= 1.6; ln = lambda a, b, k=.045: (lambda d, z: paint(s, [a - z, b - z, b + z, a + z], WHT, .25))(0, np.array([-(b - a)[1], (b - a)[0]]) / np.linalg.norm(b - a) * k); T = lambda a, b: m + u * a * L / 2 + v * b * Wd / 2
        split = lambda a, b, n=8: [ln(a + (b - a) * i / n, a + (b - a) * (i + 1) / n) for i in range(n)]; [split(T(*a), T(*b)) for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1)), ((0, -1), (0, 1)))]; [ln(m + np.array([math.cos(t), math.sin(t)]) * 2.6, m + np.array([math.cos(t + .3), math.sin(t + .3)]) * 2.6) for t in np.arange(0, 6.25, .3)]
        for sg in (1, -1):                                                      # small goals, and a high mesh fence round it all
            c = m + u * sg * (L / 2)
            if s.inside(*c): f = bframe(s, c, v, s.yoff(*c), w=3.0); d = -1.0 if f.N[[0, 2]] @ (u * sg) < 0 else 1.0; k = (.72, .72, .70); [slat(s, f.P(x, 0, 0), f.P(x, 2, 0), .04, k) or slat(s, f.P(x, 2, 0), f.P(x, .02, d), .025, k) for x in (0, 3.)]; slat(s, f.P(0, 2, 0), f.P(3, 2, 0), .04, k); slat(s, f.P(0, .03, d), f.P(3, .03, d), .025, k)
        e = np.array(MUGA.exterior.coords)[:4]; gp = e[1] + (e[2] - e[1]) * .10; g2 = e[1] + (e[2] - e[1]) * .17; [s.panels('rail', z, 2.9, 2.2) for z in ([gp, e[1], e[0], e[3], e[2], g2],)]
        for a, b in zip(e, np.roll(e, -1, 0)): n = max(2, round(np.linalg.norm(b - a) / 2.6)); [(lambda p: s.inside(*p) and slat(s, (p[0], s.yoff(*p) - .1, p[1]), (p[0], s.yoff(*p) + 3.1 * S, p[1]), .04, IRON))(a + (b - a) * i / n) for i in range(n)]
        # playground markings: a snake of numbers' worth of colour, hopscotch and a target
        for i in range(9): c = np.array([-83.5 + i * .75, -96.6 + .28 * i]); paint(s, [c, c + [.62, .22], c + [.40, .86], c + [-.22, .64]], [(.55, .40, .04), (.05, .20, .42), (.45, .04, .04), (.06, .30, .10)][i % 4], .35)
        for k, c in ((1.9, (.55, .40, .04)), (1.3, (.05, .20, .42)), (.7, (.45, .04, .04))): paint(s, [np.array([-79, -89]) + np.array([math.cos(t), math.sin(t)]) * k for t in np.arange(0, 6.2, .42)], c, .35, y=.012 + (2 - k) * .002)
        # rails
        W0 = side(l, ws, back, -131.2, -88.6); W1 = side(l, ws, back, -80.2, -51.8); W2_ = side(l, ws, back, -47.2, -44.0); [len(q) > 1 and ironrail(s, q) for q in (W0[1:], W1, W2_)]
        ex = [p for p in SCHP.exterior.coords]; ironrail(s, [(-51.6, -130.9), (-62, -131.4), (-76.4, -132.1)], .2, 1.3); s.panels('rail', [(-76.4, -132.1), (-72.6, -119.6), (-84.7, -115.1)], 1.5, 2.); s.panels('tim', [(-84.7, -115.1), (-86.1, -117.4), (-96.6, -117.6), (-88.5, -97.0), (-86.4, -83.2), (-92.0, -82.7), (-98.0, -67.3), (-98.3, -51.4), (-89, -43.6), (-84.8, -44.4), (-63.4, -49.5)], 1.75, 1.8, A=(.20, .125, .075)); s.panels('rail', [(-63.4, -49.5), (-56.4, -29.0)], 1.8, 2.2)
        for sg in (1.32, -1.32): q = dpath.parallel_offset(abs(sg), 'left' if sg > 0 else 'right'); c = [np.array(p) for p in q.coords]; c = c if c[0][1] < c[-1][1] else c[::-1]; z = [p for p in c if -129.6 < p[1] < -114.2]; len(z) > 1 and s.panels('rail', z, 1.2, 2.)
        p0, p1 = W0[-1], W1[0]; gate2(s, p0, p1, 1.8); [s.pier(p, np.array([.33, .94]), 1.95, 'brick', (.30, .16, .10), .42) for p in (p0, p1, W1[-1], W2_[0] if W2_ else p1)]
        q = W1[0] + np.array([-1.7, .4]); near(q) and panel(s, W0[-1] + np.array([-1.0, -1.0]), (0, 1) if 0 else (math.sin(-.33), -math.cos(-.33)), 'stmaryps', 2.4, 1.1, .55, (.05, .09, .20), True, .16, True, .04)
        # staff cars
        bays(s, (-40.0, -70.2), (-34.3, -52.4), (.95, -.32), 7, fill=.72, seed=11); bays(s, (-31.6, -73.4), (-25.3, -54.2), (.95, -.32), 8, fill=.72, seed=12); sf('grass', Polygon([(-36.2, -79.5), (-33.2, -80.6), (-31.6, -76.0), (-33.6, -73.6), (-35.6, -75.4)]), GCOL['grass'], -.5)
        # climbing frames, a hexagonal shelter, benches
        TW_, RP_ = (.25, .16, .09), (.45, .42, .34)
        for c, a, k in (((-90.6, -111.6), .3, 0), ((-83.4, -110.0), -.2, 1), ((-86.8, -106.4), 1.1, 2)):
            if not s.inside(*c): continue
            f = bframe(s, c, (math.cos(a), math.sin(a)), s.yoff(*c), w=3.2); P = f.P
            if k != 1: [slat(s, P(x, -.1, z), P(x, 2.0, z), .06, TW_) for x in (0, 1.6, 3.2) for z in (-.8, .8)]; [slat(s, P(0, 2.0, z), P(3.2, 2.0, z), .05, TW_) for z in (-.8, .8)]; [slat(s, P(x, 2.0, -.8), P(x, 2.0, .8), .025, (.35, .35, .36)) for x in np.arange(.2, 3.2, .35)]; [slat(s, P(1.6 + i * .32, 0, .8), P(1.6 + i * .32, 2.0, .8), .015, RP_, seg=5) for i in range(1, 5)]; [slat(s, P(1.6, .3 + i * .33, .8), P(3.2, .3 + i * .33, .8), .015, RP_, seg=5) for i in range(5)]
            else: [slat(s, P(x + e, -.1, z), P(x, 2.1, 0), .06, TW_) for x in (0, 3.2) for e, z in ((0, -1.0), (0, 1.0))]; slat(s, P(0, 2.1, 0), P(3.2, 2.1, 0), .06, TW_); [slat(s, P(x, 2.1, 0), P(x, .5, .05), .012, RP_, seg=5) for x in (.7, 1.2, 2.0, 2.5)]; [obox(s, f, x, x + .5, .45, .51, -.1, .16, 'trim', (.03, .03, .03)) for x in (.7, 2.0)]
            solid(s, f, 0, 3.2, -.8, .8)
        c = (-86.6, -100.6)
        if s.inside(*c): y = s.yoff(*c); H6 = [(c[0] + math.cos(t) * 1.5, c[1] + math.sin(t) * 1.5) for t in np.arange(6) * math.pi / 3]; [slat(s, (a, y - .1, b), (a, y + 2.1 * S, b), .06, TW_) for a, b in H6]; [W.poly('trim', [(a[0] * 1.2 - c[0] * .2, y + 2.05 * S, a[1] * 1.2 - c[1] * .2), (b[0] * 1.2 - c[0] * .2, y + 2.05 * S, b[1] * 1.2 - c[1] * .2), (c[0], y + 3.1 * S, c[1])][::-1], (.11, .10, .10), dens=5, two=True) for a, b in zip(H6, H6[1:] + H6[:1])]; W.solids.append([[a, b] for a, b in H6])
        for k, x, z, h in ((0, -75.6, -116.6, 11), (2, -77.4, -103.2, 8), (3, -66.4, -127.4, 7.5), (1, -57.2, -118.2, 6), (0, -23.6, -45.6, 12), (2, -30.6, -44.2, 11), (0, -36.0, -43.6, 13), (1, -41.6, -40.6, 12), (5, -30.2, -37.0, 14), (0, -36.6, -36.8, 13), (3, -44.6, -36.6, 11), (2, -50.0, -34.0, 12), (0, -44.0, -30.2, 13), (1, -52.6, -28.8, 10), (3, -94.6, -58.0, 9), (0, -92.0, -49.6, 11), (2, -80.6, -47.8, 9), (1, -70.4, -52.6, 8)): near((x, z)) and s.trees.append((k, x, z, h))
        shrubs(s, [(-42.6, -112.5), (-39.4, -103), (-36.2, -94)], .35, .8, 1.7, .5, 5); shrubs(s, [(-23.4, -47.2), (-34, -44.6), (-44, -42.2), (-52, -40.4)], .5, 1.3, 1.0, .7, 6); shrubs(s, [(-65.8, -80), (-64.2, -58)], .3, .7, 1.8, .3, 8)
        s.way((-30.4, -84), (-40.6, -84.6), 1.3); s.tracks_((-28.5, -83.6), (-36.6, -79.6)); s.tracks_((-36.6, -79.6), (-33.6, -62)); s.way((-50.4, -130), (-69.6, -114.6), 1.1)
    # ---- the church's side of the road
    if s.big.intersects(CHUP.buffer(3)):
        MON = GCOL['mono']; E_ = lambda a, b, st=2.: side(l, es, back, a, b, st); sf('mono', Polygon([(-26.4, -86.2), (-25.6, -83.0), (-15.6, -87.0), (-9.6, -88.0), (-11.4, -95.4), (-14.2, -103.0), (-17.0, -102.0), (-14.6, -94.6), (-16.4, -90.0)]), MON, .2); sf('tar', Polygon([(9.0, -121.5), (17.5, -119.5), (18.6, -113.5), (17.0, -108.0), (11.6, -107.4), (8.6, -112.5)]), TAR, .6); sf('tar', Polygon([(15.2, -100), (18.2, -99), (22.6, -93.4), (28.4, -89.4), (32.2, -88.6), (31.4, -85.2), (15.4, -79.0), (13.4, -84.6)]), TAR, .6); sf('tar', Polygon([(-5.4, -72.4), (3, -69), (15.5, -66), (18.6, -62.6), (16.4, -57.4), (3.2, -52.0), (-3.6, -54.6), (-7.4, -66)]), TAR, .8); sf('slab', Polygon([(-6.9, -81.4), (-5.0, -81.9), (-2.4, -72.6), (-4.3, -72.2)]), GCOL['slab'], .5); sf('slab', Polygon([(-9.6, -88.0), (-8.4, -88.6), (-6.2, -83.4), (-6.9, -81.0), (-8.2, -81.4)]), GCOL['slab'], .4); sf('slab', bld_pad('priest', 1.1), GCOL['slab'], .5); sf('slab', LineString([(1.8, -119.5), (3.2, -123.6)]).buffer(.75, cap_style=2), GCOL['slab'], .4)
        # from the corner: old red-brick garden wall, the stone outhouse, stone wall, then low brick with railings and piers
        a = E_(-131.4, -119.4); frontwall(s, a, 2.05, 'brick', RBRK); frontwall(s, E_(-109.6, -97.6), 2.1, 'rubble', GRST, cope=(.25, .235, .21)); b1 = E_(-97.4, -85.9); b2 = E_(-82.6, -67.0); frontwall(s, b1, .62, 'brick', RBRK, 1.12, 4.2); frontwall(s, b2, .62, 'brick', RBRK, 1.12, 4.2); frontwall(s, E_(-67.0, -52.0), .75, 'brick', RBRK)
        gate2(s, b1[-1], b2[0], 1.75, -1.35)
        bs = [q for q in side([r for r in ROADS if r['name'] == 'Beeches Road' and r['line'].distance(Point(-20, -131)) < 3][0]['line'], 1, back, -131.6, -128.2) if -36 < q[0] < -12.5]
        rb = [r['line'] for r in ROADS if r['name'] == 'Beeches Road' and r['line'].distance(Point(0, -126)) < 8]; top = sorted([p + n * sg * back for q in rb for d in np.arange(0, q.length, 2.) for p, u, n in [off(q, d)] for sg in ((1,) if n[1] > 0 else (-1,)) if -39 < p[0] < 9.5], key=lambda p: p[0]); top = [a[0] if len(a) else top[0]] + [p for p in top if p[0] > -39.5]; g = [p for p in top if not (0.6 < p[0] < 3.4)]; [frontwall(s, z, 1.9, 'rubble', (.195, .165, .130), cope=(.14, .125, .105)) for z in ([p for p in g if p[0] <= .6], [p for p in g if p[0] >= 3.4]) if len(z) > 1]
        dt = [r['line'] for r in ROADS if r['name'] == 'Duntiglennan Road' and r['line'].distance(Point(24, -104)) < 14]
        if dt: dw = min((side(dt[0], sg, back, -113.5, -96.5) for sg in (1, -1)), key=lambda q: np.mean([p[0] for p in q]) if len(q) else 1e9); len(dw) > 1 and frontwall(s, dw, 1.35, 'brick', RBRK, cope=(.13, .10, .085)); dl = LineString(dw) if len(dw) > 1 else None      # brick wall and a screen of tall conifers along Duntiglennan Road
        if dt and dl is not None: [near(q) and s.trees.append((5, *q, 7.2 + (i * 7 % 5) * .35)) for i, q in enumerate(np.array(dl.interpolate(d).coords[0]) + np.array([-1.9, 0]) for d in np.arange(1., dl.length - .5, 1.55))]
        # the stone outhouse on the pavement
        c = np.mean([a[-1], E_(-109.6, -97.6)[0]], 0); u = np.array([.335, .942]); c = c + np.array([.942, -.335]) * 1.5
        if s.inside(*c):
            y = min(s.yoff(*(c + u * k * 4 + np.array([.942, -.335]) * j * 1.5)) for k in (-1, 1) for j in (-1, 1)); L_, D_, H_ = 12.6, 4.2, 2.8; f = bframe(s, c - np.array([.942, -.335]) * D_ / 2 * S, u, y, 'rubble', GRST, L_)       # faces the road
            if f.N[0] > 0: f = bframe(s, c - np.array([.942, -.335]) * D_ / 2 * S, -u, y, f.mat, GRST, L_)
            obox(s, f, 0, L_, -.6, H_, -D_, 0, f.mat, GRST, .6, 5); P = f.P; W.poly('slate', [P(-.2, H_ - .05, .22), P(L_ + .2, H_ - .05, .22), P(L_ + .2, H_ + 1.35, -D_ - .1), P(-.2, H_ + 1.35, -D_ - .1)], (.125, .127, .135), dirt=.5, dens=5); W.poly(f.mat, [P(L_, H_, 0), P(L_, H_, -D_), P(L_, H_ + 1.3, -D_)], GRST, dens=5); W.poly(f.mat, [P(0, H_, -D_), P(0, H_, 0), P(0, H_ + 1.3, -D_)], GRST, dens=5); W.poly(f.mat, [P(L_, H_, -D_), P(0, H_, -D_), P(0, H_ + 1.3, -D_), P(L_, H_ + 1.3, -D_)], GRST, dens=5); f.box('trim', 2.2, 3.2, .1, 2.0, 0, .03, (.045, .07, .05), .3, 'flrt', dens=6); f.box('trim', 7.6, 8.6, 1.2, 2.0, 0, .03, (.05, .05, .055), .3, 'flrt', dens=6); solid(s, f, 0, L_, -D_, 0)
        # path lamps, notice board, flower bed with a little statue, hedges across the lawn
        q = E_(-88.6, -87.0, .5); q and near(q[0], 1) and panel(s, q[0] + np.array([1.0, -.3]), (.33, .94), 'bstmary', 1.5, .9, 1.1, (.70, .70, .68), True, .35, False, .05, (.70, .70, .68))
        for p in ((-22.8, -87.2), (-17.4, -88.8), (-15.2, -98.4)):
            if s.inside(*p): y = s.yoff(*p); slat(s, (p[0], y - .1, p[1]), (p[0], y + 2.7 * S, p[1]), .045, IRON, seg=8); W.cyl('glow', (p[0], y + 2.7 * S, p[1]), (p[0], y + 2.98 * S, p[1]), .10 * S, .14 * S, (1, .80, .52) if NIGHT else (.8, .78, .7), 8, occ=False); W.cyl('trim', (p[0], y + 2.98 * S, p[1]), (p[0], y + 3.12 * S, p[1]), .18 * S, .03 * S, IRON, 8, True); NIGHT and W.pts.append((np.array([p[0], y + 2.6 * S, p[1]]), (1, .78, .48), 1.1)); W.solids.append([[p[0] + a, p[1] + b] for a, b in ((-.07, -.07), (.07, -.07), (.07, .07), (-.07, .07))])
        c = (-19.4, -108.8); sf('mud', Point(c).buffer(2.9), GCOL['bed'], .1); r = random.Random(4)
        for i in range(18): t, k = r.random() * 6.28, 1.0 + r.random() * 1.6; q = (c[0] + math.cos(t) * k, c[1] + math.sin(t) * k); near(q) and s.bush.append((r.randrange(2), *q, r.uniform(.25, .5)))
        if s.inside(*c): y = s.yoff(*c); f = bframe(s, c, (0, 1), y, w=.7); obox(s, f, 0, .7, -.1, .9, -.35, .35, 'harl', (.44, .39, .29), .5, 7); [slat(s, f.P(.35, .9 + a, 0), f.P(.35, .9 + b, 0), r0, (.62, .62, .60), 'plain', 10) for a, b, r0 in ((0, .5, .17), (.5, .95, .13), (.95, 1.05, .06), (1.05, 1.22, .085))]; solid(s, f, 0, .7, -.35, .35)
        shrubs(s, [(-32.4, -98.6), (-24, -101), (-15.4, -104.2)], .8, 1.3, .75, .15, 12); shrubs(s, [(-24.8, -88.2), (-17.6, -91.4)], .35, .6, 1.0, .1, 13); shrubs(s, [(-23.8, -82.0), (-13.6, -85.8)], .35, .6, 1.0, .1, 14); shrubs(s, [(15.6, -111.8), (19.2, -106), (22.4, -97)], .8, 1.9, .9, .8, 15); shrubs(s, [(-12.4, -121.4), (-9.4, -110.4)], .5, 1.2, 1.1, .5, 16); shrubs(s, [(-17.0, -76), (-12.6, -64), (-9.6, -54.4)], .4, 1.0, 1.1, .4, 17); shrubs(s, [(4, -53.4), (15.6, -58.0), (19.0, -61.6)], .6, 1.6, .9, .6, 18)
        for k, x, z, h in ((9, -26.3, -115.4, 13), (0, -27.4, -104.4, 11.5), (2, -18.6, -99.8, 8.5), (3, -14.6, -119.4, 9.5), (1, -18.0, -82.0, 6.5), (2, -14.6, -73.6, 7.5), (0, -32.0, -121.6, 10), (1, -32.6, -112.8, 10.5), (3, -30.6, -99.8, 9), (0, -28.4, -92.4, 10), (6, -20.8, -116.8, 9.5), (7, -10.6, -106.4, 5.5), (7, -34.2, -127.2, 6), (0, 9.0, -60.4, 10), (2, 14.4, -55.4, 9.5), (1, 20.6, -56.6, 9), (3, 2.6, -56.8, 7.5)): near((x, z)) and s.trees.append((k, x, z, h))
        NIGHT and near((-21.4, -92.6)) and tree_star(s, (-21.4, -92.6), 4.6, random.Random(9))
        # the car park behind the church, off Duntiglennan Road
        bays(s, (16.6, -80.9), (29.0, -86.0), (.36, .93), 6, fill=.75, seed=21); m = np.array([15.6, -95.2])
        for i in range(-3, 4): paint(s, [m + [i * .55 - 1.4, -1.6], m + [i * .55 - 1.32, -1.6], m + [i * .55 + 1.48, 1.4], m + [i * .55 + 1.40, 1.4]], YEL, .3); paint(s, [m + [i * .55 + 1.4, -1.6], m + [i * .55 + 1.48, -1.6], m + [i * .55 - 1.32, 1.4], m + [i * .55 - 1.40, 1.4]], YEL, .3)
        bays(s, (-3.4, -66.4), (1.6, -55.6), (.93, -.36), 5, fill=.5, seed=22); bays(s, (8.4, -65.0), (15.2, -62.0), (-.36, .93), 3, fill=.7, seed=23); bays(s, (20.8, -57.8), (30.6, -61.8), (.36, .93), 4, fill=.5, seed=24); sf('tar', Polygon([(19.4, -60.6), (32.6, -65.6), (34.6, -59.0), (22.0, -53.6)]), TAR, 1.2); sf('grass', Polygon([(-24.8, -88.0), (-17, -90.6), (-15.0, -95.0), (-17.2, -101.4), (-30.8, -97.0)]), GCOL['grass'], .9)
        s.way((-27.4, -84.5), (-10.4, -89.4), 1.6); s.way((-14.6, -99), (-10.6, -90), .9); s.way((-8, -88), (-5.4, -76), .8); s.tracks_((30.6, -87.2), (17.6, -90.6)); s.way((2.4, -123.4), (1.8, -119.6), .7); s.tracks_((13.2, -121), (13.4, -110))
        if s.inside(14.6, -109.6): f = bframe(s, (14.6, -109.6), (.96, -.28), s.yoff(14.6, -109.6), 'harl', (.52, .48, .40), 3.2); f = f if f.N[2] < 0 else bframe(s, (14.6, -109.6), (-.96, .28), s.yoff(14.6, -109.6), 'harl', (.52, .48, .40), 3.2); obox(s, f, 0, 3.2, -.3, 2.4, -5.4, 0, 'harl', (.52, .48, .40), .5, 5); obox(s, f, -.15, 3.35, 2.4, 2.58, -5.5, .15, 'felt', (.10, .10, .10), .3, 4); f.box('trim', .35, 2.85, 0, 2.1, 0, .03, (.62, .62, .60), .2, 'flrt', dens=7); solid(s, f, 0, 3.2, -5.4, 0)
    # ---- road paint and parked cars
    [zigzag(s, l, sg, w, a, b) for sg in (1, -1) for a, b in ((-108, -87.5), (-58, -48.6))]
    if s.big.intersects(l.buffer(3)):
        for x, z, k, sd in ((-29.5, -87.4, 3, 1), (-27.6, -79.4, 5, 1), (-25.6, -74.0, 8, 1), (-24.0, -68.6, 13, 1), (-43, -116.4, 17, -1), (-41.5, -111.0, 19, -1)): d = l.project(Point(x, z)); p, u, n = off(l, d); e = es if sd > 0 else ws; s.car(p + n * e * (w - .72), u if e > 0 else -u, random.Random(k), road=True)
    # ---- Glenhead Park: the bank down to the road, grown over, and the white boards round the pitch
    for pg in BLEACH:
        if not pg.intersects(s.big): continue
        pc = [p for p, sp in NAT['pitch'] if p.contains(Point(39, -150))][0]; e = pc.buffer(1.9, join_style=2); q = [np.array(p) for p in e.exterior.coords]; k = [(a, b) for a, b in zip(q, q[1:]) if np.linalg.norm(b - a) > 20 and (a + b)[1] / 2 > pc.centroid.y]
        for a, b in k:
            z = LineString([a, b]).difference(unary_union([BLG.intersection(e.buffer(8)).buffer(2.6)])); [s.wall([np.array(t) for t in o.coords], 1.15, .12, 'dash', (.62, .62, .60), (.62, .62, .60)) for o in parts(z) if o.length > 2]
        r = random.Random(77); g = pg.buffer(1.5); gp = prep(g); x0, z0, x1, z1 = g.bounds
        for i in range(150):
            p = (r.uniform(x0, x1), r.uniform(z0, z1))
            if gp.contains(Point(p)) and s.inside(*p) and not s.pp.contains(Point(p)) and not s.rp.contains(Point(p)) and PAVEP.distance(Point(p)) > .5: s.bush.append((r.randrange(2), *p, r.uniform(.4, 1.5)))
        for i in range(5): p = (x0 + (x1 - x0) * (i + .5) / 5, np.interp(x0 + (x1 - x0) * (i + .5) / 5, [47, 75], [-120.5, -113.6])); gp.contains(Point(p)) and s.inside(*p) and PAVEP.distance(Point(p)) > 1 and s.trees.append((r.choice([2, 3, 6]), *p, r.uniform(4.5, 7)))
def bld_pad(k, d): return next(b['poly'] for b in bld.BLD if b['kind'] == 'sp_' + k).buffer(d, join_style=2)


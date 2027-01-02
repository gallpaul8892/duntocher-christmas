# ================================================= the ground along Glasgow Road: the retaining wall, Hillside Park's cars, the hall's steps and gates, the burn bridge
GAREA = sbox(326, -165, 572, -52); HALLB, GHB = SPB['hghall'], SPB['goldenhill']; TARG, COPE = (.115, .112, .107), (.235, .225, .20)
def axes(b): U = np.array([b['d'][1], -b['d'][0]]); return U, (lambda a, t: b['cen'] + U * a * S + b['d'] * t * S)
def pickcar(s, p, d, kind=None, col=None, seed=0):
    """a car of a chosen kind and colour"""
    r = random.Random(seed); ch = r.choice; r.choice = lambda l: (kind or ch(l)) if isinstance(l[0], str) else (col or ch(l)); s.car(p, d, r)
def strut(s, a, b, w, h, col, mat='trim'): beam(s, a, b, w, h, col, mat)
def steprun(s, pts, sb, st, wd, mat, col, cope, seams=4.2, over=.10):
    """a wall between two levels: sb and st give foot and top (units) at a point; coped, with solids. Returns (point, top) down its length"""
    W = s.w; out = []; o = 0.
    for p, q in zip(pts, pts[1:]):
        p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p)
        if L < .05: continue
        k = max(1, round(L / 2.4)); u = (q - p) / L; n = np.array([-u[1], u[0]]) * wd / 2 * S
        for i in range(k):
            a, b = p + (q - p) * i / k, p + (q - p) * (i + 1) / k; m = (a + b) / 2; ta, tb = st(a), st(b); out.append((a, b, ta, tb))
            if not s.inside(*m): continue
            for sg in (1, -1):
                c, d, tc, td = (a, b, ta, tb) if sg > 0 else (b, a, tb, ta); v = n * sg; fc, fd = sb(c, sg), sb(d, sg); hc = .34 * S; P3 = lambda e, y, z=v: (e[0] + z[0], y, e[1] + z[1])
                if tc - hc > fc - .3: W.poly(mat, [P3(c, fc - .3), P3(d, fd - .3), P3(d, td - hc), P3(c, tc - hc)], col, None, .8, dens=7, off=(o + L * i / k, 0))
                w2 = v * 1.10; W.poly('plain', [P3(c, tc - hc, w2), P3(d, td - hc, w2), P3(d, td, w2), P3(c, tc, w2)], cope, None, .95, dens=6); W.poly('plain', [P3(d, td - hc, v), P3(c, tc - hc, v), P3(c, tc - hc, w2), P3(d, td - hc, w2)][::-1], cope, None, .9, dens=4)
            z = n * 1.10; W.poly('plain', [(a[0] + z[0], ta, a[1] + z[1]), (b[0] + z[0], tb, b[1] + z[1]), (b[0] - z[0], tb, b[1] - z[1]), (a[0] - z[0], ta, a[1] - z[1])], cope, None, .8, dens=5)
        o += L; W.solids.append([[float(x) for x in e] for e in (p + n, q + n, q - n, p - n)])
    return out
def toprail(s, runs, h=1.05, A=(.225, .218, .198)):
    """grey uprights on a wall head, with stout posts"""
    W = s.w; d = 0.
    for a, b, ta, tb in runs:
        L = np.linalg.norm(b - a); u = (b - a) / L; m = (a + b) / 2
        if s.inside(*m):
            n = max(2, round(L / (.115 * S))); P3 = lambda t, y: np.array([a[0] + (b[0] - a[0]) * t, ta + (tb - ta) * t + y * S, a[1] + (b[1] - a[1]) * t]); strut(s, P3(0, h), P3(1, h), .06, .05, A); strut(s, P3(0, .10), P3(1, .10), .05, .04, A); strut(s, P3(0, -.05), P3(0, h + .08), .17, .10, A)
            for i in range(1, n): p, q = P3(i / n, .10), P3(i / n, h); W.cyl('trim', p, q, .021 * S, .021 * S, A, 4, dens=4)
def glasgow(s):
    if not s.big.intersects(GAREA): return
    W = s.w; near = lambda p, k=0: s.box.buffer(k).contains(Point(p)); sf = lambda m, g, c, o=0: s.surf.append((m, g, c, o)); H_ = SHELF; hp = H_['hp']
    # ---- Hillside Park: the wall, its railing and the cars behind it
    if s.big.intersects(H_['ter'].buffer(4)):
        s.clear += [H_['ter'].intersection(sbox(418, -112, 504, -72)), H_['wall'].buffer(1.6)]; w = [tuple(p) for p in H_['wall'].segmentize(2.4).coords]; T_ = H_['ter']
        def lv(p, sg):                                                        # the ground on one side of the wall
            q = Point(p); e = 1e-3; a = np.array(p); best = None
            for t in np.arange(0, 6.283, .5236):
                z = a + np.array([math.cos(t), math.sin(t)]) * .5
                if T_.contains(Point(z)) == (sg < 0): y = hgt.h1(*z); best = y if best is None else (max(best, y) if sg < 0 else min(best, y))
            return best if best is not None else hgt.h1(*p)
        inn = lambda p: lv(p, -1); outy = lambda p: lv(p, 1); top = lambda p: max(inn(p) + .15, outy(p) + .42); lin = LineString(w); u0 = np.array(w[1]) - np.array(w[0]); nn = np.array([-u0[1], u0[0]]); sd = 1 if not T_.contains(Point(np.array(w[4]) + nn / np.linalg.norm(nn) * .6)) else -1
        runs = steprun(s, w, lambda p, sg: min(outy(p), inn(p)) if sg == sd else inn(p) - .1, top, .66, 'brick', (.062, .062, .070), COPE); toprail(s, runs)
        # bays in front of the flats
        for i, (k, ex) in enumerate((('L21', 477.6), ('L22', 492.5), ('T19', 446.9), ('T20', 463.7), ('P18', 437.1), ('L17', 427.5))):
            b = min(bld.BLD, key=lambda b: abs(b['cen'][0] - ex) + abs(b['cen'][1] + 78) * .2); U, T = axes(b); v = (np.array(b['poly'].exterior.coords) - b['cen']); am, aM = (v @ U / S).min(), (v @ U / S).max(); tm = (v @ b['d'] / S).max(); q = Polygon([T(am - .3, tm - 1), T(aM + .3, tm - 1), T(aM + .3, tm + 14), T(am - .3, tm + 14)]).intersection(T_).difference(ROADP).difference(PAVEP).difference(P['BL']); L = k[0] == 'L'
            if L: sf('mono', q, (.215, .150, .115), .4)
            else: sf('slab', Polygon([T(-1.3, tm - 1.4), T(1.3, tm - 1.4), T(1.3, tm + 6), T(-1.3, tm + 6)]).difference(ROADP).difference(PAVEP), (.20, .194, .18), .3)
            rr = random.Random(i * 7 + 3)
            if L:
                for a in np.arange(am + 1.6, aM - 1, 2.75):
                    c = T(a + 1.37, tm + 3.6); paint(s, [T(a - .05, tm + 1.2), T(a + .05, tm + 1.2), T(a + .05, tm + 5.9), T(a - .05, tm + 5.9)], (.60, .42, .04), .4)
                    if rr.random() < .66: pickcar(s, c, b['d'] * rr.choice([1, -1]), None, None, int(a * 10) + i * 97)
                for a in (am + 1.0, aM - 1.0): s.put_bin(T(a, tm + .45), U, rr)
            else:                                                            # clipped shrubs against the base
                for a in np.arange(am + .7, aM - .5, .9): abs(a) > 1.9 and s.bush.append((rr.randrange(2), *T(a + rr.uniform(-.2, .2), tm + .85), rr.uniform(.5, 1.05))); 
                [s.bush.append((0, *T(sg * 2.6, tm + 1.6), 1.25)) for sg in (1, -1)]
        L = hp.length; r = random.Random(5)
        for d in np.arange(22, L - 2, 4.05):                                    # parked along the wall
            p, u, n = off(hp, d); n = n if n[1] < 0 else -n
            if r.random() < .62 and 436 < p[0] < 497: pickcar(s, p + n * 1.18, u * r.choice([1, 1, -1]), None, {3: (.62, .42, .03)}.get(int(d - 22) // 4), int(d * 13))
        p, u, n = off(hp, 1.8); q = np.array([417.6, -103.9]); near(q) and panel(s, q, (.97, .22), 'hillplate', 1.5, .24, .5, (.6, .6, .58))
    # ---- the two tenements: a guard rail at the kerb, from the end of No. 11 to half way along its neighbour
    kb = H_['kerb'].parallel_offset(.16, 'left'); c = [np.array(p) for p in kb.coords if 517.2 < p[0] < 526.4]; c = c if c[0][0] < c[-1][0] else c[::-1]; s.panels('guard', [c[0], c[len(c) // 3], c[2 * len(c) // 3], c[-1]], 1.0, 2.)
    # ---- by the Goldenhill: the bridge wall, and the railing and car park on the Cochno Road side
    if s.big.intersects(sbox(516, -116, 572, -62)):
        U, T = axes(GHB); a0 = T(15.1, 6.55); l2 = H_['line2']; q = [a0]
        for d in np.arange(l2.length - 26, l2.length - 2, 2.2): p, u, n = off(l2, d); n = n if n[1] < 0 else -n; e = p + n * (3.09 + 1.95 * S + .35); e[0] > a0[0] + 1.5 and q.append(e)
        STW = (.150, .127, .090); yb = lambda p, sg=0: s.yoff(*p) - .05; steprun(s, q, yb, lambda p: s.yoff(*p) + 1.02 * S, .46, 'rubble', STW, (.165, .143, .108)); s.clear += [LineString(q).buffer(1.2)]; sf('tar', Polygon([tuple(z) for z in q] + [tuple(off(l2, d)[0]) for d in np.arange(l2.length - 2, l2.length - 27, -3)] + [tuple(T(13.0, 9)), tuple(T(13.0, 6.9))]).buffer(0).difference(ROADP).difference(PAVEP), (.13, .126, .12), -.3); s.pier(q[0], U, 1.15, 'rubble', STW, .56)
        cp = Polygon([T(-13.6, -4.2), T(-3.2, -4.2), T(-3.0, -7.2), T(5.9, -7.2), T(6.4, -10.8), T(-1.0, -13.6), T(-12.5, -16.0)]).difference(ROADP).difference(PAVEP).difference(unary_union([LineString(q_).buffer(3.4) for q_, *_ in hgt.BURNS if LineString(q_).intersects(sbox(500, -130, 560, -80))])); sf('tar', cp, TARG, .8); s.clear += [cp.buffer(1)]
        for a, t, dr, k, col, sd in ((-11.0, -8.0, 0, 'hatch', (.46, .06, .02), 1), (-8.0, -8.3, 0, 'suv', (.035, .036, .04), 2), (-5.0, -8.6, 0, 'saloon', (.03, .032, .04), 3), (3.6, -9.6, 1, 'saloon', (.40, .41, .42), 4)): p = T(a, t); cp.contains(Point(p).buffer(.8)) and pickcar(s, p, GHB['d'] if not dr else U, k, col, sd)
        cr = next(r for r in ROADS if r['name'] == 'Cochno Road' and r['line'].distance(Point(530, -103)) < 5); e = []
        for d in np.arange(0, cr['line'].length, 1.2):
            p, u, n = off(cr['line'], d); n = n if n[0] > 0 else -n; z = p + n * (cr['w'] + 1.95 * S + .18); -106.5 < z[1] < -98.6 and not P['BL'].contains(Point(z)) and p[0] < 540 and e.append(z)
        if len(e) > 2: e = sorted(e, key=lambda z: -z[1]); s.wall(e, .28, .26, 'plain', (.20, .195, .18), (.24, .235, .22)); s.panels('rail', e, 1.0, 2., lift=.30 * S)
    # ---- the hall: terrace, steps, path, drive, wall, piers and ironwork
    U, T = axes(HALLB)
    if near(HALLB['cen'], 34):
        cl_ = Polygon([T(-9, 6), T(12.6, 6), T(12.6, 31), T(-9, 31)]); s.clear += [cl_, Polygon([T(5.4, 14), T(12.4, 14), T(12.4, -14), T(5.4, -14)])]; rch = lambda a: next((t for t in np.arange(14, 40, .1) if PAVEP.contains(Point(T(a, t)))), 27.); m = .25; tb = rch(m); SG_, FL = (.150, .127, .095), (.235, .22, .19); yf = HALLB['seg'][0][2] + KH; ys = yf + (.55 + .30 - .12) * S
        f = bframe(s, T(0, 0), U, 0, 'rubble', SG_, w=2.0); X = lambda a: a + 1.0; f.O = np.array([*T(-1.0, 0)[:1], 0., T(-1.0, 0)[1]]); f = Frame(W, T(-10, 13.2), T(10, 13.2), yf, 1, 'rubble', SG_); u_ = lambda a: a + 10
        if s.inside(*T(m, 14.5)):
            obox(s, f, u_(-4.3), u_(4.8), -1.4, .73, 0, 2.3, 'rubble', SG_, .6); obox(s, f, u_(-4.4), u_(4.9), .73, .83, -.0, 2.4, 'plain', FL, .5)              # the terrace at the door
            n = 9
            for i in range(n):
                d0 = 2.4 + .33 * i; tp = .83 - .165 * (i + 1); g_ = (hgt.h1(*T(m, 13.2 + d0 + .33)) + KH - yf) / S
                if tp < g_ + .03: break
                obox(s, f, u_(m - 1.15), u_(m + 1.15), tp - .9, tp, d0, d0 + .33, 'plain', FL, .6); W.decks.append(([list(map(float, f.P(a, 0, b)[[0, 2]])) for a, b in ((u_(m - 1.5), d0), (u_(m + 1.5), d0), (u_(m + 1.5), d0 + .33), (u_(m - 1.5), d0 + .33))], float(yf + tp * S)))
            W.decks.append(([list(map(float, f.P(a, 0, b)[[0, 2]])) for a, b in ((u_(-4.4), 0), (u_(4.9), 0), (u_(4.9), 2.4), (u_(-4.4), 2.4))], float(yf + .83 * S))); dl = 2.4 + .33 * max(1, i); [obox(s, f, u_(m + a), u_(m + a + .34), -1.4, .30, 2.4, dl + .25, 'rubble', SG_, .6) or obox(s, f, u_(m + a - .04), u_(m + a + .38), .30, .42, 2.4, dl + .30, 'plain', FL, .5) for a in (-1.55, 1.21)]
            solid(s, f, u_(-4.4), u_(m - 1.2), 0, 2.4); solid(s, f, u_(m + 1.2), u_(4.9), 0, 2.4); [solid(s, f, u_(m + a), u_(m + a + .34), 2.4, dl + .25) for a in (-1.55, 1.21)]
            [strut(s, f.P(u_(m + a), .83, 2.2), f.P(u_(m + a), 1.75, 2.2), .05, .05, IRON) for a in (-1.4, 1.4)]
        sf('slab', Polygon([T(m - .95, 15.6), T(m + .95, 15.6), T(m + .95, tb + .1), T(m - .95, tb + .1)]), (.27, .26, .235), -.4); sf('tar', Polygon([T(5.7, -10), T(10.0, -10), T(10.0, tb + 1.5), T(5.7, tb + 1.5)]).difference(PAVEP).difference(ROADP), (.085, .084, .083), -.3); [sf('chips', Polygon([T(a, 15.8), T(b, 15.8), T(b, tb - .3), T(a, tb - .3)]), (.40, .30, .16), -.2) for a, b in ((m + 1.1, 5.5), (m - 4.8, m - 1.1))]
        E_ = lambda a: T(a, rch(a) - .28); a_ = [-9.2, -5.6, m - 1.25]; s.wall([E_(a) for a in a_], .62, .36, 'ashlar', (.160, .138, .104), (.19, .168, .130)); s.wall([E_(a) for a in (m + 1.25, 5.35)], .62, .36, 'ashlar', (.160, .138, .104), (.19, .168, .130))
        for a in (-9.2, m - 1.25, m + 1.25): s.pier(E_(a), U, 1.02, 'ashlar', (.160, .138, .104), .56)
        [s.panels('rail', [E_(a) for a in q], 1.15, 1.9, lift=.66 * S) for q in ((-8.82, -5.6, m - 1.68), (m + 1.68, 5.35))]
        for a in (-5.6, -2.6, m - .86, m + .86, 5.45, 10.15): z = E_(a); s.inside(*z) and strut(s, (z[0], s.yoff(*z) - .1, z[1]), (z[0], s.yoff(*z) + (2.35 if a > 5 else 2.0) * S, z[1]), .085 if a < 5 else .12, .085 if a < 5 else .12, IRON)
        gate2(s, E_(m - .80), E_(m + .80), 1.7, 1.5)
        za, zb = E_(5.55), E_(10.05)                                            # the big gates: bars under a sagging rail, with rings and spikes
        if s.inside(*((za + zb) / 2)):
            ya, yb_ = s.yoff(*za), s.yoff(*zb); Q = lambda t, y: np.array([za[0] + (zb[0] - za[0]) * t, ya + (yb_ - ya) * t + y * S, za[1] + (zb[1] - za[1]) * t]); hh2 = lambda t: 1.42 + .75 * abs(2 * t - 1) ** 1.8 + .10 * max(0, 1 - abs(2 * t - 1) * 9); N = 40
            for i in range(N + 1): t = i / N; W.cyl('trim', Q(t, .10), Q(t, hh2(t) + (.10 if i % 2 else 0)), .011 * S, .011 * S, IRON, 5); i < N and (strut(s, Q(t, hh2(t)), Q(t + 1 / N, hh2(t + 1 / N)), .035, .03, IRON), W.cyl('trim', Q(t, hh2(t) - .16), Q(t + 1 / N, hh2(t + 1 / N) - .16), .010 * S, .010 * S, IRON, 4))
            [strut(s, Q(a, y), Q(b, y), .035, .03, IRON) for a, b in ((.0, .497), (.503, 1.)) for y in (.12, .74, .90)]; [strut(s, Q(t, .05), Q(t, hh2(t) + .08), .05, .05, IRON) for t in (.012, .488, .512, .988)]
            for i in range(1, N): t = i / N; W.cyl('trim', Q(t, .79), Q(t, .85), .030 * S, .030 * S, IRON, 6, True)
            for k in (.25, .75):
                for a in range(12): b0, b1 = a * .5236, (a + 1) * .5236; Lw = np.linalg.norm(zb - za) / S; W.cyl('trim', Q(k + .20 * math.cos(b0) / Lw, 1.15 + .20 * math.sin(b0)), Q(k + .20 * math.cos(b1) / Lw, 1.15 + .20 * math.sin(b1)), .012 * S, .012 * S, IRON, 4)
            W.solids.append([[float(v) for v in za], [float(v) for v in zb]])
        q = [T(10.6, t) for t in np.arange(rch(10.6) - .3, 2.0, -2.2)]; steprun(s, q, lambda p, sg: s.yoff(*p) - .05, lambda p: s.yoff(*p) + 1.55 * S, .44, 'rubble', SG_, (.20, .175, .135))
        for a, t, h in ((-7.4, 24.4, 2.3), (-5.6, 24.9, 2.0), (-3.0, 24.6, 1.7), (-8.4, 23.2, 2.5)): p = T(a, min(t, rch(a) - 2.6)); near(p) and s.trees.append((8, p[0], p[1], h)) if 0 else s.bush.append((1, *p, h * .62))
        s.way(T(m, tb), T(m, 15.8), 1.2); s.tracks_(T(7.8, tb), T(7.8, 0))
    # ---- the white building's garden wall, and the lane
    b = SPB.get('exchange')
    if b is not None and near(b['cen'], 34):
        U, T = axes(b); SG2 = (.140, .120, .088); A8 = next(r for r in ROADS if r['id'] == 198645723)['line']; q = []
        for d in np.arange(0, A8.length, 1.2):
            p, u, n = off(A8, d); n = n if n[1] < 0 else -n; 360.5 < p[0] < 395.5 and q.append(p + n * (3.09 + 1.95 * S + .30))
        q = sorted(q, key=lambda e: e[0]); q = [e for e in q if e[0] < 392.4]; wl = next(r for r in ROADS if r['name'] == 'Waulkmill Lane' and r['line'].distance(Point(397, -120)) < 4); lane = []
        for d in np.arange(0, wl['line'].length, 1.5):
            p, u, n = off(wl['line'], d); n = n if n[0] < 0 else -n; e = p + n * (wl['w'] + .55); -136 < e[1] < -122.4 and lane.append(e)
        lane = sorted(lane, key=lambda e: -e[1]); g = T(3.2, 0)[0]; k0 = [e for e in q if e[0] < g + .3]; k1 = [e for e in q if e[0] > g + 2.6] + [np.array([393.4, -121.6])] + lane; s.clear += [LineString(k0).buffer(1.), LineString(k1).buffer(1.)]; [s.wall(z, .98, .42, 'rubble', SG2, (.155, .135, .103)) for z in (k0, k1)]; m = (k0[-1] + k1[0]) / 2
        [s.pier(z, U, 1.2, 'rubble', SG2, .5) for z in (k0[-1], k1[0])]; t = T(3.2, 9.6); v = (m - t) / np.linalg.norm(m - t); w_ = np.array([-v[1], v[0]]) * .72; m = m + v * .7; sf('slab', Polygon([t - w_, t + w_, m + w_, m - w_]).difference(PAVEP).difference(ROADP), (.24, .235, .22), -.2); s.way(t, m, .9)
    # ---- the burn bridge: sandstone parapets
    A8 = next(r for r in ROADS if r['id'] == 198645723); l = A8['line']
    if s.big.intersects(sbox(384, -124, 414, -100)):
        for lo_, hi_, sg in ((388.5, 408.0, 1), (399.6, 410.5, -1)):
            q = []
            for d in np.arange(0, l.length, 1.1):
                p, u, n = off(l, d); n = n if n[1] * sg > 0 else -n; e = p + n * (A8['w'] + 1.95 * S + .16)
                if lo_ < p[0] < hi_: q.append(e)
            q = sorted(q, key=lambda e: e[0]); len(q) > 1 and steprun(s, [q[0], q[len(q) // 2], q[-1]], lambda p, sg_: s.yoff(*p) - .5, lambda p: s.yoff(*p) + 1.10 * S, .44, 'ashlar', (.152, .127, .090), (.155, .133, .098)); [s.pier(z, np.array([1., 0.]), 1.28, 'ashlar', (.152, .127, .090), .60) for z in (q[0], q[-1])]
    # ---- the units: tarmac to the pavement, and cars nose to tail on both sides of the road
    for b in (b for b in bld.BLD if b['kind'] == 'sp_tyres'):
        if near(b['cen'], 34): U, T = axes(b); v = np.array(b['poly'].exterior.coords) - b['cen']; q = Polygon([T((v @ U / S).min() - 1, 0), T((v @ U / S).max() + 1, 0), T((v @ U / S).max() + 1, 26), T((v @ U / S).min() - 1, 26)]).difference(ROADP).difference(PAVEP).difference(P['BL'].buffer(.05)).difference(sbox(389, -130, 420, -90)); sf('tar', q, (.12, .117, .112), 1.0); tm = (v @ b['d'] / S).max(); [pickcar(s, T(a, tm + 3.2), b['d'] * (1 if i % 2 else -1), None, None, i * 31 + int(b['cen'][0])) for i, a in enumerate(np.arange((v @ U / S).min() + 2, (v @ U / S).max() - 1, 3.1)) if i % 3 != 1]
    r = random.Random(77); SPC = {0: ('suv', (.62, .36, .02)), 1: ('hatch', (.035, .065, .055)), 2: ('van', (.62, .63, .64)), 3: ('hatch', (.03, .08, .30))}; k = 0
    for d in np.arange(0, l.length, 4.3):
        p, u, n = off(l, d); u = u if u[0] > 0 else -u
        if not (334 < p[0] < 411): continue
        for sg in (1, -1):
            nn = n if n[1] * sg > 0 else -n; k += 1
            if r.random() < (.72 if sg < 0 else .60) and not any(np.hypot(*(p - z)) < 6.2 for z in ((396.2, -114.6), (414.3, -109.5), (373, -121.5))): kd, cl = ('van', (.62, .63, .64)) if sg < 0 and r.random() < .42 else SPC.get(int((408 - p[0]) // 4.3), (None, None)) if sg > 0 else (None, None); pickcar(s, p + nn * (A8['w'] - .78), u * (1 if sg < 0 else -1) * -1, kd, cl, k * 17)
    # ---- trees: the wooded bank behind Hillside Park, both sides of the burn, behind the units and the hall
    for k, x, z, h in grove(): near((x, z)) and s.trees.append((k, x, z, h))
    for k, (x, z, h) in enumerate(((399.6, -121.4, 1.6), (401.2, -123.6, 2.0), (400.4, -126.2, 1.8), (393.0, -105.6, 1.5), (391.4, -103.8, 1.8), (549.0, -86.4, 1.4), (552.6, -84.6, 1.7), (556.4, -83.0, 1.4))): near((x, z)) and s.bush.append((k % 2, x, z, h))
def grove():
    def f():
        out = []; r = random.Random(810); gb_ = sbox(*GAREA.buffer(40).bounds); hard = unary_union([q.intersection(gb_) for q in (ROADP, PAVEP, PATHP)]).intersection(GAREA.buffer(20)).buffer(1.3).union(P['BL'].intersection(GAREA.buffer(20)).buffer(2.6)).union(SHELF['wall'].buffer(2)); water = unary_union([LineString(q).buffer(1.4) for q, *_ in hgt.BURNS if LineString(q).intersects(GAREA)]); no = prep(hard.union(water))
        for g, n, lo, hi in ((((412, -73), (424, -70.5), (456, -64), (502, -59), (500, -42), (410, -46)), 70, 8, 13.5), (((386.5, -108.5), (399, -104.5), (404, -92), (386, -88)), 13, 8, 13), (((399, -122), (404.6, -121), (404.6, -140), (400.6, -138)), 6, 7, 10), (((345, -105), (386, -98.5), (386, -87), (345, -90)), 24, 8, 13), (((360, -150), (394, -142.5), (397, -158), (360, -163)), 12, 8, 12), (((455, -137), (502, -131), (506, -121), (490, -122), (468, -128), (455, -128.5)), 16, 8, 13), (((535, -107.6), (546, -107), (554, -97), (564, -91), (566, -84), (556, -87), (545, -97.5)), 13, 8, 13)):
            pg = Polygon(g); x0, z0, x1, z1 = pg.bounds; t = 0; here = []
            while len(here) < n and t < n * 40:
                t += 1; p = (r.uniform(x0, x1), r.uniform(z0, z1)); q = Point(p)
                if not pg.contains(q) or no.contains(q) or any((p[0] - a) ** 2 + (p[1] - b) ** 2 < 7.3 for _, a, b, _ in out): continue
                here.append(1); out.append((r.choice([0, 1, 2, 3, 0, 1, 6, 7, 5]), *p, r.uniform(lo, hi)))
        return out
    return once('grove', f)

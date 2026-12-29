# ================================================= the Erskine Bridge, 1971: a slim steel box deck on tall tapered piers, two masts and one line of cables down the middle
import cbmap as _cm
def _erskine():
    q = np.array(_cm.W2(next(e for e in _cm.RAW if e[1] == 530025887)[3]))[:-1]; A = LineString(q[1:25][::-1]); B = LineString(np.vstack([q[25:], q[:1]])); n = 160
    C = np.array([(np.array(A.interpolate(t, normalized=True).coords[0]) + np.array(B.interpolate(t, normalized=True).coords[0])) / 2 for t in np.linspace(0, 1, n)])
    for _ in range(30): C[1:-1] = C[1:-1] * .5 + (C[2:] + C[:-2]) * .25
    l = LineString(C); L = l.length; kn = [(0, 35.2), (60, 38.6), (120, 42.2), (200, 47.6), (300, 53.2), (400, 58.6), (480, 61.6), (590, 63.), (700, 61.4), (800, 56.), (900, 49.), (L, 43.)]      # metres above the sea: measured to the north bank, then the same curve down the other side
    d = np.linspace(0, L, 400); y = np.interp(d, *zip(*kn))
    for _ in range(60): y[1:-1] = (y[2:] + y[:-2]) / 2
    road = ground_polys()['ROAD']; wat = unary_union([w for w, _, _ in CWATER]); at = [26., 64, 112.5, 161, 209.5, 258, 306.5, 355, 404, 482, 698, 776, 825, 873.5, 922, 950]; out = []
    for i, t in enumerate(at):
        for o in ([0] if t in (482, 698) else (0, 3, -3, 6, -6, 9, -9, 12, -12, 15, -15)):
            p = l.interpolate(t + o)
            if not p.buffer(3.4).intersects(road) and not (p.buffer(2.6).intersects(wat)): break
        else: o = 0
        out.append(t + o)
    return l, d, (y - 57.5) * S, out
ERS, _ED, _EY, _EP = cached('erskine', _erskine); ERB = ERS.buffer(13); EL = ERS.length
ey = lambda t: float(np.interp(t, _ED, _EY))
def _ef(t):
    p = np.array(ERS.interpolate(t).coords[0][:2]); a, e = np.array(ERS.interpolate(max(0, t - 2)).coords[0][:2]), np.array(ERS.interpolate(min(EL, t + 2)).coords[0][:2]); u = (e - a) / np.linalg.norm(e - a); return p, u, np.array([-u[1], u[0]])
def erskine(s):
    if not ERB.intersects(s.box): return
    W = s.w; m = S; G = (.40, .42, .42); GD = (.30, .315, .32); CO = (.37, .36, .335); st = 5.05; N = int(EL / st)
    def quad(mat, v, col, want, dens=3, dirt=.5):
        v = [tuple(map(float, q)) for q in v]; f = np.cross(np.subtract(v[1], v[0]), np.subtract(v[2], v[0])) @ np.asarray(want, float); W.poly(mat, v if f > 0 else v[::-1], col, None, dirt, dens=dens)
    X = [(15.6, 0.), (15.6, -.55), (6.6, -3.35)]                       # half the box: out from the middle, down from the road, in metres
    for i in range(N):
        t0, t1 = EL * i / N, EL * (i + 1) / N; p0, u0, n0 = _ef(t0); p1, u1, n1 = _ef(t1); q = (p0 + p1) / 2
        if not s.inside(*q): continue
        y0, y1 = ey(t0), ey(t1); P = lambda o, h: ((p0[0] + n0[0] * o * m, y0 + h * m, p0[1] + n0[1] * o * m), (p1[0] + n1[0] * o * m, y1 + h * m, p1[1] + n1[1] * o * m)); nn = (n0 + n1) / 2; hi = (y0 + y1) / 2 - hgt.h1(*q)
        def slab(a, c, mat, col, dy=0.):
            A, B = P(a, dy); D, C = P(c, dy); v = np.array([A, B, C, D]); _decktop(W, v, mat, col, 2.)
        for g in (1, -1):
            slab(min(g * 2.2, g * 10.6), max(g * 2.2, g * 10.6), 'road', GCOL['road'], .02); slab(min(g * 11.2, g * 15.5), max(g * 11.2, g * 15.5), 'pave2', GCOL['pave'], .10)
            for (o0, h0), (o1, h1) in zip(X, X[1:]):
                A, B = P(o0 * g, h0); D, C = P(o1 * g, h1); quad('trim', (A, B, C, D), G if h0 == 0 else GD, (nn[0] * g, -.4 if h0 else 0, nn[1] * g))
            # crash barrier and the tall mesh that leans in at the top
            for o, h, w_ in ((11.0, .62, .34), (2.0, .62, .34)):
                A, B = P(o * g, h - w_ / 2); D, C = P(o * g, h + w_ / 2); quad('trim', (A, B, C, D), (.44, .45, .45), (nn[0], 0, nn[1])); quad('trim', (A, B, C, D), (.44, .45, .45), (-nn[0], 0, -nn[1]))
            k = max(1, round((t1 - t0) / (2.5 * m)))
            for j in range(k):
                f0, f1 = j / k, (j + 1) / k; e0, e1 = p0 + (p1 - p0) * f0 + nn * 15.3 * m * g, p0 + (p1 - p0) * f1 + nn * 15.3 * m * g; z = (e0 + e1) / 2; LL = float(np.linalg.norm(e1 - e0)); h = y0 + (y1 - y0) * (f0 + f1) / 2
                W.put('rail', (z[0], h, z[1]), u0, LL, 2.1 * m, (.8, .82, .84), .5, sh=(y1 - y0) / k / LL, n=0.)
        slab(-2.2, 2.2, 'pave2', (.2, .2, .2), .06); A, B = P(-6.6, -3.35); D, C = P(6.6, -3.35); quad('trim', (A, B, C, D), GD, (0, -1, 0))
        if i % 9 == 4:                                                       # lamps down the middle
            c = (P(0, 0)[0][0], y0, P(0, 0)[0][2]); W.cyl('trim', c, (c[0], c[1] + 11.5 * m, c[2]), .11 * m, .08 * m, (.33, .34, .34), 6, dirt=.3, dens=2)
            for g in (1, -1): e = (c[0] + n0[0] * g * 2.2 * m, c[1] + 11.9 * m, c[2] + n0[1] * g * 2.2 * m); W.cyl('trim', (c[0], c[1] + 11.4 * m, c[2]), e, .06 * m, .05 * m, (.33, .34, .34), 5, dirt=.3, dens=2); W.cyl('lampn' if False else 'trim', e, (e[0] + n0[0] * g * .8 * m, e[1], e[2] + n0[1] * g * .8 * m), .13 * m, .11 * m, (.5, .5, .46), 6, dirt=.1, dens=2)
            NIGHT and [W.pts.append(((c[0] + n0[0] * g * 2.8 * m, c[1] + 11.6 * m, c[2] + n0[1] * g * 2.8 * m), (1., .86, .66), 7.)) for g in (1, -1)]
    def shaft(p, u, n, y0, y1, a0, a1, b0, b1, mat, col, cap=False, dens=2):  # a tapered box: a across the bridge, b along it, in metres from bottom to top
        k = max(1, int((y1 - y0) / 6)); R = lambda f: [np.array([p[0] + n[0] * sx * a * m + u[0] * sz * b * m, y0 + (y1 - y0) * f, p[1] + n[1] * sx * a * m + u[1] * sz * b * m]) for a, b in ((a0 + (a1 - a0) * f, b0 + (b1 - b0) * f),) for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
        for i in range(k):
            A, B = R(i / k), R((i + 1) / k)
            for j in range(4): c = (A[j] + A[(j + 1) % 4]) / 2 - [p[0], y0 + (y1 - y0) * i / k, p[1]]; quad(mat, (A[j], A[(j + 1) % 4], B[(j + 1) % 4], B[j]), col, (c[0], 0, c[2]), dens)
        cap and quad(mat, R(1), col, (0, 1, 0), dens)
    for t in _EP:
        p, u, n = _ef(t)
        if not s.inside(*p): continue
        g = float(min(hgt.h1(*p), hgt.h1(*(p + n * 3)), hgt.h1(*(p - n * 3)))) - .6; g = max(g, RYL - 1.); y = ey(t) - 3.35 * m; H = (y - g) / m
        if H < 1.2: continue
        big = t in (482, 698); f = min(1., H / 45); shaft(p, u, n, g, y - .5 * m, (3.1 if big else 1.9) + 1.5 * f, 3.3 if big else 2.6, (1.5 if big else .9) + .9 * f, 1.4 if big else .85, 'plain', CO, dens=3); shaft(p, u, n, y - .5 * m, y, 3.6 if big else 2.9, 3.6 if big else 2.9, 1.2, 1.2, 'plain', GD, dens=3)
        a, b = ((3.1 if big else 1.9) + 1.5 * f) * m, ((1.5 if big else .9) + .9 * f) * m; W.solids.append([[float(p[0] + n[0] * sx * a + u[0] * sz * b), float(p[1] + n[1] * sx * a + u[1] * sz * b)] for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1))])
    # the ends, where it reaches solid ground
    for t, sg in ((13., -1), (EL - 9., 1)):
        p, u, n = _ef(t)
        if not s.inside(*p): continue
        y = ey(t) - .3 * m; c = [p + n * o * m + u * z * m for o, z in ((-15, 0), (15, 0), (15, sg * 10), (-15, sg * 10))]; g = [float(hgt.h1(*q)) - .5 for q in c]
        for j in range(4): k = (j + 1) % 4; w = (c[j] + c[k]) / 2 - sum(c) / 4; quad('plain', ((c[j][0], g[j], c[j][1]), (c[k][0], g[k], c[k][1]), (c[k][0], y, c[k][1]), (c[j][0], y, c[j][1])), CO, (w[0], 0, w[1]), 3)
        W.solids.append([list(map(float, q)) for q in c])
    # the masts and their cables, one plane down the middle
    for t in (482., 698.):
        p, u, n = _ef(t); yb = ey(t); top = yb + 38 * m
        if s.inside(*p): shaft(p, u, n, yb - 1, top, 1.25, .95, 1.6, 1.2, 'trim', G, True, 2); shaft(p, u, n, top, top + 1.1 * m, 1.1, 1.1, 1.6, 1.6, 'trim', GD, True, 2); NIGHT and W.pts.append(((p[0], top + 2 * m, p[1]), (1., .12, .06), 5.))
        for e in (t - 78., t + 78.):
            q = _ef(e)[0]; a, b = np.array([p[0], top - 1.4 * m, p[1]]), np.array([q[0], ey(e) + .4 * m, q[1]]); k = 9
            for i in range(k):
                f0, f1 = i / k, (i + 1) / k; c0, c1 = a + (b - a) * f0, a + (b - a) * f1; c = (c0 + c1) / 2
                if s.inside(c[0], c[2]): W.cyl('trim', tuple(map(float, c0)), tuple(map(float, c1)), .38 * m, .38 * m, (.36, .375, .38), 6, dirt=.3, dens=1.5)

def renfrew(s, b):
    """the Renfrew Bridge, 2025: two white leaves that swing, each hung from a pair of leaning masts"""
    W = s.w; m = S; WH = (.68, .69, .70); GY = (.42, .43, .44); BUF = (.42, .33, .21); l = b['l']; LN = l.length; dd, yy = zip(*deck_of(b)); y_ = lambda t: float(np.interp(t, dd, yy)); g0 = (b.get('grown') or [0, 0])[0]; g1 = (b.get('grown') or [0, 0])[1]; Q = _sect(b)
    p_ = lambda t: np.array(l.interpolate(min(max(t, 0), LN)).coords[0][:2]); u = (p_(LN * .6) - p_(LN * .4)); u /= np.linalg.norm(u); n = np.array([-u[1], u[0]]); n = n if n[0] < 0 else -n      # n points downstream, to the west
    def quad(mat, v, col, want, dens=3, dirt=.35):
        v = [tuple(map(float, q)) for q in v]; f = np.cross(np.subtract(v[1], v[0]), np.subtract(v[2], v[0])) @ np.asarray(want, float); W.poly(mat, v if f > 0 else v[::-1], col, None, dirt, dens=dens)
    N = max(1, int(LN / 4.4)); P = lambda t, o, h: (lambda c: (c[0] + n[0] * o * m, y_(t) + h * m, c[1] + n[1] * o * m))(p_(t))
    for i in range(N):
        t0, t1 = LN * i / N, LN * (i + 1) / N
        if not s.inside(*p_((t0 + t1) / 2)): continue
        for a, c, mat, col, h in ((-4.25, 2.95, 'road', (.085, .085, .088), .02), (2.95, 6.6, 'pave2', BUF, .12), (-6.6, -4.25, 'pave2', BUF, .12), (2.8, 2.95, 'plain', (.55, .55, .53), .13), (-4.4, -4.25, 'plain', (.55, .55, .53), .13)): _decktop(W, np.array([P(t0, a, h), P(t1, a, h), P(t1, c, h), P(t0, c, h)]), mat, col, 3.)
        for g in (1, -1):
            A, B, C, D = P(t0, 6.6 * g, .16), P(t1, 6.6 * g, .16), P(t1, 7.5 * g, -.5), P(t0, 7.5 * g, -.5); quad('trim', (A, B, C, D), WH, (n[0] * g, 1.2, n[1] * g)); E, F = P(t1, 6.9 * g, -2.3), P(t0, 6.9 * g, -2.3); quad('trim', (D, C, E, F), WH, (n[0] * g, -.3, n[1] * g)); H, I = P(t1, 4.9 * g, -2.3), P(t0, 4.9 * g, -2.3); quad('trim', (F, E, H, I), GY, (0, -1, 0)); J, K = P(t1, 4.9 * g, -.5), P(t0, 4.9 * g, -.5); quad('trim', (I, H, J, K), GY, (-n[0] * g, 0, -n[1] * g))
            for h in (.35, .62, .89, 1.16, 1.42): A, B = P(t0, 6.45 * g, h), P(t1, 6.45 * g, h); W.cyl('steel' if False else 'trim', A, B, .028 * m, .028 * m, (.46, .47, .48), 5, dirt=.15, dens=2, occ=False)
            for f in (0, .5): A, B = P(t0 + (t1 - t0) * f, 6.5 * g, .1), P(t0 + (t1 - t0) * f, 6.45 * g, 1.46); W.cyl('trim', A, B, .05 * m, .045 * m, (.42, .43, .44), 5, dirt=.2, dens=2)
        A, B, C, D = P(t0, -4.9, -.5), P(t1, -4.9, -.5), P(t1, 4.9, -.5), P(t0, 4.9, -.5); quad('trim', (A, B, C, D), GY, (0, -1, 0))
        A, B, C, D = P(t0, -4.9, -.5), P(t0, 4.9, -.5), P(t0, 4.9, -1.25), P(t0, -4.9, -1.25); quad('trim', (A, B, C, D), GY, (u[0], 0, u[1])); quad('trim', (A, B, C, D), GY, (-u[0], 0, -u[1]))
        if NIGHT and i % 3 == 1:
            for g in (1, -1): q = P((t0 + t1) / 2, 6.3 * g, 1.3); W.pts.append((q, (1., .90, .74), .8))
    mid = g0 + (LN - g0 - g1) / 2; pv = 65 * m
    def tube(a, e, w0, w1, col=WH):                                              # a four-sided tapered box from a to e; w = (across, along) in metres
        a, e = np.array(a, float), np.array(e, float); k = max(1, int(np.linalg.norm(e - a) / 5)); R = lambda f: [a + (e - a) * f + np.array([n[0], 0, n[1]]) * sx * (w0[0] + (w1[0] - w0[0]) * f) / 2 * m + np.array([u[0], 0, u[1]]) * sz * (w0[1] + (w1[1] - w0[1]) * f) / 2 * m for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
        for i in range(k):
            A, B = R(i / k), R((i + 1) / k)
            for j in range(4): c = (A[j] + A[(j + 1) % 4]) / 2 - sum(A) / 4; quad('trim', (A[j], A[(j + 1) % 4], B[(j + 1) % 4], B[j]), col, c, 3)
        T = R(1); quad('trim', T, col, (0, 1, 0), 3)
    for sg in (-1, 1):                                                           # sg: which bank this leaf stands on
        t = mid + sg * pv; c = p_(t)
        if s.inside(*c):                                                         # the round pier it turns on
            y1 = y_(t) - 2.35 * m; y0 = min(float(hgt.h1(*c)), RYL) - 1.2; W.cyl('plain', (c[0], y0, c[1]), (c[0], y1, c[1]), 5.2 * m, 5.2 * m, (.40, .39, .365), 28, dirt=.6, dens=3); W.cyl('plain', (c[0], y1 - .5 * m, c[1]), (c[0], y1, c[1]), 5.6 * m, 5.6 * m, (.44, .43, .40), 28, dirt=.4, dens=3)
        for g in (1, -1):
            base, top = P(t, 7.6 * g, -1.6), P(t + sg * 5.5 * m, 7.9 * g, 28.5); at = lambda f: np.array(base) + (np.array(top) - base) * f
            if s.inside(*c): tube(base, top, (1.15, 2.6), (.55, 1.0)); W.solids.append([[float(base[0] + n[0] * a + u[0] * z), float(base[2] + n[1] * a + u[1] * z)] for a, z in ((.4, .9), (.4, -.9), (-.4, -.9), (-.4, .9))]); NIGHT and W.pts.append((tuple(at(1.) + np.array([0, .4, 0])), (1., .12, .06), 1.6)); NIGHT and [W.pts.append((P(t + z * m, 6.2 * g, .5), (.75, .85, 1.), 3.2)) for z in (-2.5, 2.5)]
            for f, bk, fw in ((.985, 23.5, 57.), (.80, 15.5, 39.), (.60, 8.5, 21.)):
                a = at(f); k0 = np.array(P(t + sg * bk * m, 7.5 * g, 2.3)); q0 = p_(t + sg * bk * m)
                if s.inside(*q0): tube(P(t + sg * (bk + 1.1) * m, 7.45 * g, -1.4), k0, (.85, 2.2), (.75, 1.0))
                for e, r_ in ((k0, .15), (np.array(P(t - sg * fw * m, 7.2 * g, .3)), .065)):
                    K = 6
                    for i in range(K):
                        z0, z1 = a + (e - a) * i / K, a + (e - a) * (i + 1) / K; zc = (z0 + z1) / 2
                        if s.inside(zc[0], zc[2]): W.cyl('trim', tuple(map(float, z0)), tuple(map(float, z1)), r_ * m, r_ * m, WH, 6, dirt=.1, dens=2)
    # the far bank has a bare abutment, and this one meets the road
    for t, sg in ((0.6, -1), (LN - .6, 1)):
        c = p_(t)
        if s.inside(*c):
            y = y_(t) - .5 * m; C = [c + n * o * m + u * z * m for o, z in ((-7.4, 0), (7.4, 0), (7.4, sg * 5), (-7.4, sg * 5))]
            for j in range(4): k = (j + 1) % 4; w = (C[j] + C[k]) / 2 - sum(C) / 4; quad('plain', ((C[j][0], min(float(hgt.h1(*C[j])), y) - .6, C[j][1]), (C[k][0], min(float(hgt.h1(*C[k])), y) - .6, C[k][1]), (C[k][0], y, C[k][1]), (C[j][0], y, C[j][1])), (.40, .39, .365), (w[0], 0, w[1]), 3)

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

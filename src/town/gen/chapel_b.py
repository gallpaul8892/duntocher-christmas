# ================================================= Chapel Road and Beeches Road, rebuilt from the aerial view and the church's own photographs
BRK, VRD, RED2 = (.225, .078, .052), (.27, .50, .43), (.235, .10, .07)      # St Mary's brick, weathered copper, garden-wall brick
GTL = (.085, .087, .092); BUFB = (.42, .315, .20)
def wedge(c, F, mat, pts, col, **k): c.w.poly(mat, [F.P(*q) for q in pts], col, **{**dict(dirt=.35, dens=6), **k})
def solarray(c, P, u0, u1, v0, v1, nu, nv):
    """panels lying on a roof; P(u, v) gives points on it, u along the eaves, v up the slope"""
    for i in range(nu):
        for j in range(nv): a, b, e, g = u0 + (u1 - u0) * (i + .04) / nu, u0 + (u1 - u0) * (i + .96) / nu, v0 + (v1 - v0) * (j + .03) / nv, v0 + (v1 - v0) * (j + .97) / nv; c.w.poly('trim', [P(a, e), P(b, e), P(b, g), P(a, g)], (.018, .026, .060), dens=3)
def lowroof(c, f, e, rise, along, col=(.36, .405, .43), o=.55, lights_=(), pan=()):
    """a broad, shallow ribbed-metal roof on a one-storey building, with small rooflights and solar panels; returns the points function for each slope"""
    F, R_, B, L_ = f; long_ = (F, B) if along == 's' else (L_, R_); W = c.w
    for k, q in enumerate(long_):
        D_ = (R_ if along == 's' else F).W; sl = rise / (D_ / 2); P = lambda u, v, q=q, D_=D_, sl=sl: q.P(u, e + v * rise + .03, -v * D_ / 2) + 0; lo = e - o * sl
        W.poly('metal', [q.P(-o * .6, lo, o), q.P(q.W + o * .6, lo, o), q.P(q.W + o * .6, e + rise, -D_ / 2), q.P(-o * .6, e + rise, -D_ / 2)], col, dirt=.35, dens=4); W.poly('trim', [q.P(-o * .6, lo - .24, o), q.P(q.W + o * .6, lo - .24, o), q.P(q.W + o * .6, lo + .02, o), q.P(-o * .6, lo + .02, o)], (.20, .235, .27), dens=5); W.poly('trim', [q.P(q.W + o * .6, lo - .24, o), q.P(-o * .6, lo - .24, o), q.P(-o * .6, lo - .24, 0), q.P(q.W + o * .6, lo - .24, 0)], (.5, .5, .49), dens=3)
        for kk, u, v in lights_:
            if kk == k: a = [P(u - .5, v - .05), P(u + .5, v - .05), P(u + .5, v + .05), P(u - .5, v + .05)]; m = np.array([0, .07, 0]); W.poly('trim', [z + m * .6 for z in (P(u - .6, v - .065), P(u + .6, v - .065), P(u + .6, v + .065), P(u - .6, v + .065))], (.16, .17, .18), dens=5); W.poly('trim', [z + m for z in a], (.05, .06, .075), dens=5)
        for kk, u0, u1, v0, v1, nu, nv in pan:
            if kk == k: solarray(c, lambda u, v, P=P: P(u, v) + np.array([0, .07, 0]), u0, u1, v0, v1, nu, nv)
    for q in ((R_, L_) if along == 's' else (F, B)):                          # gables and their verges
        gable(c, q, rise); m = q.W / 2; k = o * rise / m
        for s in (0, 1): a, b = (-o, e - k) if not s else (m, e + rise), (m, e + rise) if not s else (q.W + o, e - k); W.poly('trim', [q.P(a[0], a[1] - .26, o * .6), q.P(b[0], b[1] - .26, o * .6), q.P(b[0], b[1] + .03, o * .6), q.P(a[0], a[1] + .03, o * .6)], (.20, .235, .27), dens=5)
def s_stmaryps(c):
    """St Mary's Primary: three low wings under shallow blue-grey metal roofs, stepping down the hill beside Chapel Road"""
    W = c.w; r = c.r; CR, BS = (.62, .58, .47), (.20, .15, .125); FR = (.10, .15, .22); e_ = 3.15
    def wing(a0, a1, t0, t1, along, rise, **k): f, y, lo = c.box4(a0, a1, t0, t1, e_, 'harl', CR, dens=(6, 5, 5, 5)); [q.zone(0, 0, q.W, lo + 1.0, 'brick', BS) for q in f]; return f, y, lo
    def win(q, lo, n, skip=(), p=.40, m=.8): ribbon_(c, q, lo + 1.02, 1.55, n, 'iclass', .38, frame=FR, p=p, skip=skip, m=m)
    f, y, lo = wing(8.9, 32.3, -7.4, 19.7, 's', 3.3); win(f[0], lo, 5); win(f[2], lo, 5); fin(f)
    lowroof(c, f, lo + e_, 3.3, 's', lights_=[(0, 6, .55), (0, 9.5, .55), (0, 13, .55), (0, 7.5, .78), (0, 11, .78), (0, 18, .5), (1, 6, .4), (1, 14, .4)])
    # the north end, stepping in: a cream gable with the school's name
    f, y, lo = wing(32.3, 39.9, -7.4, 15.2, 's', 2.9, y=None); g = f[1]; win(f[0], lo, 1); win(f[2], lo, 1); ribbon_(c, g, lo + 1.02, 1.55, 3, 'iclass', .38, frame=FR, p=.4, skip=(1,), m=1.6); signfit(c, g, 'stmaryps', g.W / 2 - 3.4, lo + 3.55, 6.8, .62, .05, .22); fin(f); lowroof(c, f, lo + e_, 2.85, 's')
    # the middle wing runs across, higher up the slope of the roof, solar panels to the south
    f, y, lo = wing(-13.5, 8.9, -19.7, 19.7, 't', 3.1); L_ = f[3]; win(f[0], lo, 3, (1,)); u = f[0].W / 2; F = f[0]; glaze(c, F, u - 2.5, lo + .12, 5.0, 2.75, 4, 'iclass', .45, FR, door=1, lc=WRM, span=4); canopy(c, F, u, lo + 3.0, 6.4, 2.6, (.20, .24, .28), True, 'metal'); lantern(c, F, u - 3.0, lo + 2.2); lantern(c, F, u + 3.0, lo + 2.2); win(f[2], lo, 4); ribbon_(c, L_, lo + 1.02, 1.55, 6, 'iclass', .38, frame=FR, p=.35, skip=(0, 1, 2)); fin(f)
    lowroof(c, f, lo + e_, 3.1, 't', lights_=[(1, 9, .4), (1, 27, .5), (0, 6, .45), (0, 20, .5), (1, 15, .72)], pan=[(0, 21, 38, .18, .80, 15, 4), (0, 2.5, 17, .14, .80, 13, 4)]); lights(c, f[0], .4, f[0].W - .4, lo + e_ - .2, .6)
    f, y, lo = wing(-39.8, -13.5, -19.7, 5.0, 's', 3.0); win(f[0], lo, 6); win(f[2], lo, 6); win(f[3], lo, 4, (2,)); door(c, f[3], f[3].W * .625 - .6, lo + .12, 1.2, 2.2, (.08, .13, .20), 4); fin(f); lowroof(c, f, lo + e_, 3.0, 's', lights_=[(0, 5, .5), (0, 12, .5), (0, 19, .5), (1, 6, .5)], pan=[(1, 3, 21, .22, .74, 16, 4)])
    f, y, lo = c.box4(-43.4, -39.8, -4.6, 4.4, 2.7, 'harl', CR); [q.zone(0, 0, q.W, lo + 1.0, 'brick', BS) for q in f]; win(f[0], lo, 1, m=.5); over(c, f, lo + 2.7, .3, .22, (.20, .235, .27), (.30, .34, .36)); fin(f)
def copper(c, f, h, o=.32): over(c, f, h, o, .22, (.33, .55, .48), VRD, (.40, .38, .33))
def statue(c, F, u, v, h, col=(.44, .39, .29), blue=None):
    """a robed figure in weathered stone, about 1.7 units of its own height"""
    W = c.w; k = h / 1.72; P = lambda x, y, z=.0: F.P(u + x * k, v + y * k, .42 + z * k); C_ = lambda a, b, r0, r1, cc=col, cap=False: W.cyl('plain', P(*a), P(*b), r0 * k * S, r1 * k * S, cc, 12, cap, .5, 8)
    C_((0, 0, 0), (0, .10, 0), .30, .27, cap=True); C_((0, .10, 0), (0, .62, 0), .25, .19, blue or col); C_((0, .62, 0), (0, 1.12, 0), .19, .215, blue or col); C_((0, 1.12, 0), (0, 1.36, 0), .215, .075); C_((0, 1.34, .01), (0, 1.44, .02), .07, .105); C_((0, 1.44, .02), (0, 1.58, .02), .105, .10); C_((0, 1.58, .02), (0, 1.68, .01), .10, .045, cap=True)
    for s in (-1, 1): C_((s * .20, 1.12, .02), (s * .16, .86, .16), .07, .06); C_((s * .16, .86, .16), (s * .02, 1.0, .24), .055, .04)
def s_stmary(c):
    """St Mary's, 1954: red brick, a tall flat west front with a shallow copper-edged gable, the bell tower off to its left"""
    r = c.r; W = c.w; BK = dict(mat='brick', col=BRK); f, y, lo = c.box4(-18.4, 13.0, -2.3, 8.0, 10.6, **BK, dens=(6, 5, 6, 10)); F, Rr, B, g = f; e = lo + 10.6; rise = 1.55
    for q in (F, B):                                                          # high windows over the aisles
        n = 6
        for i in range(n): u = q.W * (.12 + .82 * (i + .5) / n); [glaze(c, q, u + x - .28, lo + 6.1, .56, 3.1, 1, 'istain', .42, (.12, .10, .09), .22, lc=(1, .86, .66)) for x in (-.95, 0, .95)]; q.box('harl', u - 1.45, u + 1.45, lo + 5.9, lo + 6.08, 0, .10, STN, .4, dens=5)
    m = g.W / 2                                                                # the front: doors, columns, canopy, statue, round window
    for s in (-1, 1): glaze(c, g, m + s * 3.45 - .17, lo + 1.75, .34, 1.15, 1, 'istain', .32, STN, .16, lc=(1, .86, .66)); g.box('harl', m + s * 3.45 - .27, m + s * 3.45 + .27, lo + 1.62, lo + 1.74, 0, .07, STN, .3, dens=7)
    g.holes.append((m - 1.5, lo, m + 1.5, lo + 4.7)); g.q('harl', m - 1.5, lo, m + 1.5, lo + 4.7, -.22, STN, .35, dens=9); [W.poly('harl', [g.P(m + s * 1.5, lo, -.22 if s < 0 else 0), g.P(m + s * 1.5, lo, 0 if s < 0 else -.22), g.P(m + s * 1.5, lo + 4.7, 0 if s < 0 else -.22), g.P(m + s * 1.5, lo + 4.7, -.22 if s < 0 else 0)], STN, dirt=.3, dens=7) for s in (-1, 1)]
    for s in (0, 1):
        a = m - 1.13 + s * 1.14; g.box('trim', a, a + 1.12, lo + .56, lo + 3.4, -.22, -.12, OAK, .15, 'flrt', dens=10)
        for x in (.28, .66): sheet(c, g, 'istain', a + x, lo + 1.35, a + x + .17, lo + 2.55, -.115, 'glass', .35); g.box('trim', a + x - .03, a + x, lo + 1.32, lo + 2.58, -.12, -.10, tuple(v * .7 for v in OAK), .1, dens=6, occ=False)
        g.box('trim', a + (.98 if not s else .08), a + (1.02 if not s else .12), lo + 1.5, lo + 2.1, -.12, -.06, (.5, .42, .2), 0, dens=5, occ=False)
    g.box('harl', m - 1.42, m + 1.42, lo + 3.42, lo + 3.62, -.22, -.08, STN, .3, 'fu', dens=8)
    for s in (-1, 1):                                                          # a stout round column each side
        for i in range(8): W.cyl('harl', g.P(m + s * 1.86, lo + .5 + i * .58, .16), g.P(m + s * 1.86, lo + .5 + (i + .965) * .58, .16), .33 * S, .33 * S, tuple(v * (1 + .10 * ((i * 7 + s) % 3 - 1)) for v in STN), 14, False, .4, 9)
        g.box('harl', m + s * 1.86 - .42, m + s * 1.86 + .42, lo, lo + .5, -.1, .58, STN, .4, dens=8)
    n = 14; ar = [(m + 2.75 * math.cos(math.pi * i / n), .18 + .92 * math.sin(math.pi * i / n) ** .6) for i in range(n + 1)][::-1]   # the bowed canopy
    W.poly('harl', [g.P(u, lo + 5.52, d) for u, d in ar], STN, dirt=.4, dens=8); W.poly('harl', [g.P(u, lo + 5.14, d) for u, d in ar][::-1], STN, dirt=.3, dens=6)
    for (u0, d0), (u1, d1) in zip(ar, ar[1:]): W.poly('harl', [g.P(u0, lo + 5.14, d0), g.P(u1, lo + 5.14, d1), g.P(u1, lo + 5.52, d1), g.P(u0, lo + 5.52, d0)], STN, dirt=.4, dens=8)
    statue(c, g, m, lo + 5.5, 3.1); v = lo + 8.75; ring(c, g, m, v, 1.12, 1.46, .09, 'harl', STN, 28, dep=.09); a = SG['istain']; W.poly('glass', [g.P(m + 1.13 * math.cos(t), v + 1.13 * math.sin(t), .02) for t in np.arange(24) / 24 * 6.2832], tuple(.42 * x for x in (1, .86, .66)) if NIGHT else (0, 0, 0), uv=[(a[0] + (a[2] - a[0]) * (.5 + .48 * math.cos(t)), a[1] + (a[3] - a[1]) * (.5 + .48 * math.sin(t))) for t in np.arange(24) / 24 * 6.2832], dens=9)
    for q in ((-.10, .10, -1.13, 1.13), (-1.13, 1.13, .10, .32)): g.box('harl', m + q[0], m + q[1], v + q[2], v + q[3], .02, .11, STN, .3, 'flrt', dens=8)
    NIGHT and W.pts.extend([(g.P(m, lo + 6.6, 3.0), (1, .80, .55), 1.8), (g.P(m - 5.2, lo + .7, 3.6), (1, .74, .46), 2.6), (g.P(m + 5.2, lo + .7, 3.6), (1, .74, .46), 2.6), (g.P(-1.2, lo + 1.0, 3.6), (1, .74, .46), 2.4)]); lantern(c, g, m - 2.75, lo + 2.9); lantern(c, g, m + 2.75, lo + 2.9); g.box('trim', m + 4.0, m + 4.9, lo + 1.5, lo + 2.1, 0, .05, UP, .1, dens=9); c.doors.append((g.P(m, 0, 1.5)[[0, 2]], g.N[[0, 2]].copy(), True))
    for i in range(4): g.box('plain', m - 2.9, m + 2.9, lo - .9, lo + .5 - i * .125, 0, 1.0 + i * .36, (.30, .29, .27), .5, 'flrt', dens=6)
    [W.cyl('trim', g.P(m + s * 2.8, lo + .4 - i * .11, .9 + i * .36), g.P(m + s * 2.8, lo + 1.35 - i * .11, .9 + i * .36), .022 * S, .022 * S, (.03, .03, .03), 6) for s in (-1, 1) for i in range(4)]; [W.cyl('trim', g.P(m + s * 2.8, lo + 1.35, .9), g.P(m + s * 2.8, lo + 1.02, 1.98), .025 * S, .025 * S, (.03, .03, .03), 6) for s in (-1, 1)]
    fin(f); [gable(c, q, rise) for q in (Rr, g)]; mm = g.W / 2
    for q in (F, B): sl = rise / mm; o = .45; W.poly('metal', [q.P(-.5, e - o * sl, o), q.P(q.W + .3, e - o * sl, o), q.P(q.W + .3, e + rise, -mm), q.P(-.5, e + rise, -mm)], VRD, dirt=.4, dens=4); W.poly('trim', [q.P(-.5, e - o * sl - .24, o), q.P(q.W + .3, e - o * sl - .24, o), q.P(q.W + .3, e - o * sl + .02, o), q.P(-.5, e - o * sl + .02, o)], (.23, .42, .36), dens=5)
    for q, o in ((g, .5), (Rr, .3)):
        for s in (0, 1): a, b = ((-.45, e - .14), (mm, e + rise)) if not s else ((mm, e + rise), (q.W + .45, e - .14)); W.poly('trim', [q.P(a[0], a[1] - .20, o), q.P(b[0], b[1] - .20, o), q.P(b[0], b[1] + .03, o), q.P(a[0], a[1] + .03, o)], (.10, .16, .14), dens=6); W.poly('trim', [q.P(b[0], b[1] - .20, o), q.P(a[0], a[1] - .20, o), q.P(a[0], a[1] - .20, 0), q.P(b[0], b[1] - .20, 0)], (.10, .15, .13), dens=4)
    cross3(c, g.P(mm, e + rise, .1), g.U[[0, 2]], 1.55, .95, .13, (.50, .46, .37))
    # aisles and side rooms under copper
    for R, h, n in (((-16.8, 13.0, 8.0, 10.4), 4.6, 7), ((-12.6, 13.0, -4.3, -2.3), 4.6, 6), ((-13.4, -8.7, 10.4, 12.3), 3.6, 1), ((-5.6, -1.6, 10.4, 12.0), 3.6, 1), ((3.2, 9.3, 10.4, 12.1), 3.6, 1), ((-5.6, -1.8, -5.8, -4.3), 3.6, 1), ((3.4, 9.1, -5.9, -4.3), 3.6, 1), ((13.0, 18.4, -9.8, 7.8), 5.0, 2), ((9.1, 13.0, -9.8, -4.3), 4.4, 1)):
        f, y, lo_ = c.box4(*R, h, **BK, y=y if h > 4.5 else None)
        for q in f:
            if q.W < 2.2: continue
            k = max(1, int(q.W / 4.2)); [glaze(c, q, q.W * (i + .5) / k - .17, lo_ + 1.5, .34, 1.5, 1, 'istain', .3, STN, .14, lc=(1, .86, .66)) for i in range(k) if c.open(q, q.W * (i + .5) / k, 2.2)]
        copper(c, f, lo_ + h); fin(f)
    # the arch between tower and church
    f, y, lo_ = c.box4(-16.9, -12.6, -8.0, -2.3, 4.2, **BK, y=y); q = f[3]; w0, w1 = 1.2, 4.7; q.holes.append((w0, 0, w1, lo_ + 2.45)); q.q('plain', w0, 0, w1, lo_ + 3.0, -2.6, (.03, .028, .026), 0, dens=4); [W.poly('brick', [q.P(x, 0, -2.6 if x == w0 else 0), q.P(x, 0, 0 if x == w0 else -2.6), q.P(x, lo_ + 2.45, 0 if x == w0 else -2.6), q.P(x, lo_ + 2.45, -2.6 if x == w0 else 0)], BRK, dirt=.4, dens=6) for x in (w0, w1)]; W.poly('plain', [q.P(w0, lo_ + 2.45, 0), q.P(w0, lo_ + 2.45, -2.6), q.P(w1, lo_ + 2.45, -2.6), q.P(w1, lo_ + 2.45, 0)], (.30, .28, .24), dens=5)
    [q.box('trim', w0 + .12 + i * .165, w0 + .145 + i * .165, lo_, lo_ + 2.1, -.5, -.47, (.02, .02, .022), 0, 'flr', dens=5, occ=False) for i in range(20)]; [q.box('trim', w0, w1, lo_ + v, lo_ + v + .06, -.51, -.46, (.02, .02, .022), 0, 'ftu', dens=5, occ=False) for v in (.2, 1.95)]; lantern(c, q, w0 + 1.75, lo_ + 2.95); copper(c, f, lo_ + 4.2); fin(f)
    # the bell tower
    f, y, lo_ = c.box4(-17.1, -12.6, -12.4, -8.0, 17.0, **BK, dens=(6, 6, 6, 7), y=y); H_ = lo_ + 17.0
    for i, q in enumerate(f):
        m = q.W / 2; q.box('brick', -.06, q.W + .06, lo_ + 13.0, lo_ + 13.18, 0, .08, BRK, .3, 'flrtu', dens=6)
        for x in (-1.12, 0, 1.12):
            x += m; q.holes.append((x - .33, lo_ + 13.6, x + .33, lo_ + 15.6)); q.q('plain', x - .33, lo_ + 13.6, x + .33, lo_ + 15.6, -.3, (.025, .025, .03), 0, dens=4); [q.box('trim', x - .33, x + .33, lo_ + 13.75 + j * .3, lo_ + 13.80 + j * .3, -.28, -.12, (.05, .05, .055), 0, 'ftu', dens=4, occ=False) for j in range(6)]; hd = [(x + .33 * math.cos(t), lo_ + 15.6 + .42 * math.sin(t)) for t in np.linspace(0, math.pi, 9)]; W.poly('plain', [q.P(a, b, .012) for a, b in hd], (.025, .025, .03), dens=6)
            for (a0, b0), (a1, b1) in zip([(x + .33, lo_ + 13.5)] + hd, hd + [(x - .33, lo_ + 13.5)]): d = nrm(np.array([b1 - b0, a0 - a1])) * .11; W.poly('brick', [q.P(a0, b0, .05), q.P(a0 + d[0], b0 + d[1], .05), q.P(a1 + d[0], b1 + d[1], .05), q.P(a1, b1, .05)], tuple(v * 1.15 for v in BRK), dirt=.2, dens=8)
        [(q.holes.append((m + x - .11, lo_ + z, m + x + .11, lo_ + z + .95)), q.q('plain', m + x - .11, lo_ + z, m + x + .11, lo_ + z + .95, -.2, (.03, .03, .035), 0, dens=4)) for x, z in ((-.5, 3.4), (-.2, 6.2), (.1, 9.1), (.4, 11.6))] if i in (0, 3) else None
    q = f[3]; m = q.W / 2                                                       # the little brick grotto at its foot
    q.box('brick', m - 1.1, m + 1.1, 0, lo_ + 1.05, 0, .75, BRK, .5, 'flrt', dens=8); q.box('brick', m - .95, m - .55, lo_ + 1.05, lo_ + 2.5, 0, .62, BRK, .4, 'flrt', dens=8); q.box('brick', m + .55, m + .95, lo_ + 1.05, lo_ + 2.5, 0, .62, BRK, .4, 'flrt', dens=8); W.poly('metal', [q.P(m - 1.1, lo_ + 2.45, .72), q.P(m, lo_ + 3.15, .72), q.P(m, lo_ + 3.15, 0), q.P(m - 1.1, lo_ + 2.45, 0)], VRD, dens=6, two=True); W.poly('metal', [q.P(m, lo_ + 3.15, .72), q.P(m + 1.1, lo_ + 2.45, .72), q.P(m + 1.1, lo_ + 2.45, 0), q.P(m, lo_ + 3.15, 0)], VRD, dens=6, two=True); W.poly('brick', [q.P(m - .95, lo_ + 2.5, .62), q.P(m + .95, lo_ + 2.5, .62), q.P(m, lo_ + 3.08, .62)], BRK, dens=8); statue(c, q, m, lo_ + 1.05, 1.25, (.66, .66, .64), (.22, .34, .58)); NIGHT and W.pts.append((q.P(m, lo_ + 2.2, .7), (.80, .88, 1), .5))
    [q.box('trim', -.22, q.W + .22, H_, H_ + .2, 0, .24, (.10, .16, .14), .2, 'fut', dens=5) for q in f]; ap = f[0].P(f[0].W / 2, H_ + 1.15, -f[1].W / 2); [W.poly('metal', [q.P(-.24, H_ + .2, .24), q.P(q.W + .24, H_ + .2, .24), ap], VRD, dirt=.3, dens=5) for q in f]; fin(f); cross3(c, ap - Y * .05, g.U[[0, 2]], 1.5, .8, .07, (.05, .05, .055), 'metal')
def hipped(c, f, e, rise, col=GTL, o=.42):
    F, Rr = f[0], f[1]; q, D_ = (F, Rr.W) if F.W >= Rr.W else (f[1], F.W); k = D_ / 2; roof(c, q, D_, e, rise, o, .2, 'tile', col, hip=(k, k)); [gutter(c, z, -.2, z.W + .2, e - o * rise / k, o) for z in f]
def s_stmaryhall(c):
    """the church hall: low, buff brick, white shutters, a big hipped roof of grey tiles"""
    f, y, lo = c.box4(-13.8, 13.8, -6.3, 6.3, 2.85, 'brick', BUFB); F, Rr, B, Lf = f; plinth(f, lo, .15, (.30, .23, .15))
    for q in (F, B): [shutterb(c, q, q.W * (i + .5) / 6 - .6, lo + .95, 1.2, 1.15, (.70, .70, .68)) for i in range(6)]
    for q in (F, B, Lf, Rr): [q.box('brick', a, a + .28, lo + i * .3, lo + i * .3 + .15, 0, .035, tuple(v * .82 for v in BUFB), .3, dens=5, occ=False) for a in (0, q.W - .28) for i in range(9)]
    door(c, Lf, Lf.W * .62, lo + .12, 1.35, 2.1, (.72, .72, .70), 5); u = Lf.W * .62 + .67; canopy(c, Lf, u, lo + 2.32, 2.3, 1.0, (.17, .175, .18), False, 'metal'); [Lf.box('trim', u + s * 1.0 - .04, u + s * 1.0 + .04, lo + 1.75, lo + 2.25, 0, .08, UP, .1, dens=5) for s in (-1, 1)]; lantern(c, Lf, u - 1.4, lo + 2.05); lantern(c, B, .5, lo + 2.05); lantern(c, F, F.W * .5, lo + 2.1); glaze(c, Rr, Rr.W / 2 - 1.2, lo + .12, 2.4, 2.2, 2, 'iclass', .45, UP, door=0, lc=WRM, span=2); fin(f); hipped(c, f, lo + 2.85, 2.95)
def s_hip(c):
    """single-storey surgery-like buildings with hipped grey roofs, beside the church and across Duntiglennan Road"""
    v = np.array(c.b['poly'].exterior.coords) - c.b['cen']; a, t = v @ c.U / S, v @ c.b['d'] / S; f, y, lo = c.box4(a.min(), a.max(), t.min(), t.max(), 2.9, 'brick', (.36, .235, .15)); plinth(f, lo, .15)
    for q in f: n = max(1, int(q.W / 3.4)); [window(c, q, q.W * (i + .5) / n - .85, lo + .95, 1.7, 1.25, 'win3', 'live') if not (q is f[0] and i == n // 2) else door(c, q, q.W * (i + .5) / n - .5, lo + .12, 1.0, 2.1) for i in range(n)]
    fin(f); hipped(c, f, lo + 2.9, min(f[0].W, f[1].W) * .235, V(GTL, c.r, .1))
def s_priest(c):
    """the priest's house: dark red brick, slates, a tall gable with a two-storey bay looking down at the church gate"""
    r = c.r; W = c.w; BK = (.19, .066, .048); h = 5.75; f, y, lo = c.box4(-8.7, 8.7, -7.7, -.2, h, 'brick', BK); F, g, B, L_ = f; plinth(f, lo, .35, (.26, .23, .19)); e = lo + h
    sash = lambda q, u, v, w, hh, n: [(q.box('harl', u - .12, u + w * n + .1 * (n - 1) + .12, v - .16, v, 0, .10, (.38, .34, .27), .3, dens=6), [window(c, q, u + i * (w + .1), v, w, hh, 'wins', 'live' if v < lo + 2.5 else 'bed') for i in range(n)])]
    for k, v in enumerate((lo + .95, lo + 3.6)):
        sash(B, B.W * .16, v, .85, 1.7, 3); sash(B, B.W * .56, v, .85, 1.7, 2); sash(B, B.W * .84, v, .8, 1.6, 1); sash(L_, L_.W * .5 - .9, v, .85, 1.7, 2)
    m = g.W * .5; pts = [(m - 1.75, 0.), (m - 1.05, .95), (m + 1.05, .95), (m + 1.75, 0.)]                      # the bay
    for (u0, d0), (u1, d1) in zip(pts, pts[1:]):
        q = Frame(W, g.P(u0, 0, d0)[[0, 2]], g.P(u1, 0, d1)[[0, 2]], g.P(0, 0, 0)[1], lo + h - .2, 'brick', BK, .4, 9); q.lo = lo; q.zone(0, 0, q.W, lo + .35, 'plain', (.26, .23, .19)); ww = (q.W - .32) if q.W < 1.5 else .92
        for v in (lo + .9, lo + 3.45): [window(c, q, u, v, ww, 1.85, 'wins', 'live') for u in ((.16,) if q.W < 1.5 else (.12, q.W - 1.04))]
        q.box('plain', -.08, q.W + .08, lo + h - .2, lo + h - .02, -.2, .09, (.36, .33, .27), .4, 'flrtu', dens=6); q.finish()
    W.poly('felt', [g.P(u, lo + h - .05, d) for u, d in pts], (.09, .09, .09), dens=5); W.solids.append([list(map(float, g.P(u, 0, d)[[0, 2]])) for u, d in pts]); fin(f); rs = 3.75 * 1.05; [gable(c, q, rs) for q in (g, L_)]; roof(c, F, 7.5, e, rs, .28, -.02, 'slate', SLT); gutter(c, B, -.1, B.W + .1, e - .28 * rs / 3.75, .28)
    for q in (g, L_): [W.poly('plain', [q.P(a, v0 - .05, .12), q.P(b, v1 - .05, .12), q.P(b, v1 + .22, .12), q.P(a, v0 + .22, .12)], (.33, .31, .27), dens=6) for a, b, v0, v1 in ((-.15, q.W / 2, e - .1, e + rs), (q.W / 2, q.W + .15, e + rs, e - .1))]
    f, y, lo = c.box4(-1.3, 8.7, -.2, 7.7, h, 'brick', BK, y=y); F2, R2, B2, L2 = f; plinth(f, lo, .35, (.26, .23, .19))
    for v in (lo + .95, lo + 3.6): sash(R2, 1.0, v, .85, 1.7, 3); sash(R2, R2.W - 2.6, v, .85, 1.7, 2 if v > lo + 2 else 1); sash(F2, 1.2, v, .85, 1.7, 2); sash(F2, F2.W - 3.4, v, .85, 1.7, 2); sash(L2, L2.W * .45, v, .85, 1.6, 1)
    door(c, R2, R2.W - 1.75, lo + .12, 1.05, 2.3, (.05, .07, .05), 2); steps(c, R2, R2.W - 2.1, lo + .12, 1.75); fin(f); rs2 = 5.0 * .62; roof(c, R2, 10.0, e, rs2, .28, .05, 'slate', SLT, hip=(0, 0)); [gable(c, q, rs2) for q in (F2,)]; chimney(c, B, B.W * .42, -3.75, e + rs - .9, 2.4, 1.6, .75, 'brick', BK, 3); chimney(c, F2, F2.W / 2, -.5, e + rs2 - .7, 1.9, 1.5, .7, 'brick', BK, 3)
GLYPH = dict(D=['1110', '1001', '1001', '1001', '1110'], R=['1110', '1001', '1110', '1010', '1001'], U=['1001', '1001', '1001', '1001', '0110'], M=['10001', '11011', '10101', '10001', '10001'], C=['0111', '1000', '1000', '1000', '0111'], H=['1001', '1001', '1111', '1001', '1001'], A=['0110', '1001', '1111', '1001', '1001'], P=['1110', '1001', '1110', '1000', '1000'], E=['1111', '1000', '1110', '1000', '1111'], L=['1000', '1000', '1000', '1000', '1111'], T=['11111', '00100', '00100', '00100', '00100'], S=['0111', '1000', '0110', '0001', '1110'])
def s_stand(c):
    """the covered terrace at Glenhead Park: brick at the road, open steps to the pitch, a mono-pitched tin roof on black posts"""
    W = c.w; y = c.level(0, 0); a0, a1 = -27.6, 27.6; hb, hf = 3.25, 4.55; BK = (.24, .13, .085); BLK = (.022, .022, .024); f, y, lo = c.box4(a0, a1, 2.45, 2.75, hb, 'brick', BK, y=y); F, Rr, B, Lf = f
    F.col = (.285, .270, .238); [F.box('trim', x - .07, x + .07, 0, lo + hb + .05, 0, .14, BLK, .3, 'flrt', dens=6) for x in np.arange(2.3, F.W, 4.6)]; [W.cyl('trim', F.P(x, lo + hb - .75, .10), F.P(x + sg * .75, lo + hb + .02, .42), .05 * S, .05 * S, BLK, 5, dens=4) for x in np.arange(2.3, F.W, 4.6) for sg in (-1, 1)]; B.col = (.70, .70, .68); B.zone(0, 0, B.W, lo + 1.75, 'brick', (.34, .028, .03)); fin(f); x = 9.5; txt = 'DRUMCHAPEL  AMATEURS'; q = .235                            # painted wall, seen from the pitch
    for ch in txt:
        g = GLYPH.get(ch)
        if not g: x += .7; continue
        for j, row in enumerate(g):
            i = 0
            while i < len(row):
                if row[i] == '1':
                    k = i
                    while k < len(row) and row[k] == '1': k += 1
                    B.q('trim', x + i * q, lo + 2.98 - (j + 1) * q, x + k * q, lo + 2.98 - j * q, .012, BLK, .1, dens=5, occ=False); i = k
                else: i += 1
        x += (len(g[0]) + 1.1) * q
    P = lambda a, v, t: (lambda p: np.array([p[0], y + KH + v * S, p[1]]))(c.pt(a, t)); rf = lambda t: hb + .02 + (2.75 - t) / 6.2 * (hf - hb)
    W.poly('metal', [P(a0 - .3, rf(3.0), 3.0), P(a1 + .3, rf(3.0), 3.0), P(a1 + .3, rf(-3.4), -3.4), P(a0 - .3, rf(-3.4), -3.4)], (.46, .47, .46), dirt=.6, dens=4); W.poly('metal', [P(a0 - .3, rf(-3.4) - .05, -3.4), P(a1 + .3, rf(-3.4) - .05, -3.4), P(a1 + .3, rf(3.0) - .05, 3.0), P(a0 - .3, rf(3.0) - .05, 3.0)], (.36, .37, .37), dirt=.4, dens=4); W.poly('trim', [P(a1 + .3, rf(-3.4) - .30, -3.4), P(a0 - .3, rf(-3.4) - .30, -3.4), P(a0 - .3, rf(-3.4) + .02, -3.4), P(a1 + .3, rf(-3.4) + .02, -3.4)], BLK, dens=5); W.poly('trim', [P(a0 - .3, rf(3.0) - .2, 3.0), P(a1 + .3, rf(3.0) - .2, 3.0), P(a1 + .3, rf(3.0) + .02, 3.0), P(a0 - .3, rf(3.0) + .02, 3.0)], BLK, dens=5)
    for a, s in ((a0, -1), (a1, 1)): z = [P(a, -1.4, 2.75), P(a, -1.4, -.4), P(a, rf(-.4) - .04, -.4), P(a, hb, 2.75)]; W.poly('brick', z if s > 0 else z[::-1], BK, dirt=.5, dens=6); z2 = [p - np.array([c.U[0], 0, c.U[1]]) * s * .16 for p in z]; W.poly('brick', z2[::-1] if s > 0 else z2, (.70, .70, .68), dirt=.4, dens=6); W.poly('brick', [z[1], z2[1], z2[2], z[2]] if s < 0 else [z2[1], z[1], z[2], z2[2]], BK, dens=6)
    n = 8
    for i in range(n):                                                         # posts and rafters
        a = a0 + .4 + (a1 - a0 - .8) * i / (n - 1); W.cyl('trim', P(a, -.4, -2.75), P(a, rf(-2.75) - .05, -2.75), .085 * S, .085 * S, BLK, 8); g = Frame(W, c.pt(a - .06, 2.4), c.pt(a + .06, 2.4), y + KH, 1, 'trim', BLK)
        z = [(2.45, rf(2.45)), (-3.3, rf(-3.3))]; [W.poly('trim', (lambda t: t if s > 0 else t[::-1])([P(a + s * .05, z[0][1] - .28, z[0][0]), P(a + s * .05, z[1][1] - .28, z[1][0]), P(a + s * .05, z[1][1] - .05, z[1][0]), P(a + s * .05, z[0][1] - .05, z[0][0])]), BLK, dens=4) for s in (-1, 1)]; W.poly('trim', [P(a - .05, z[0][1] - .28, z[0][0]), P(a + .05, z[0][1] - .28, z[0][0]), P(a + .05, z[1][1] - .28, z[1][0]), P(a - .05, z[1][1] - .28, z[1][0])][::-1], BLK, dens=4)
    for j in range(5): t = 1.5 - j * 1.35; b = Frame(W, c.pt(a1, t), c.pt(a0, t), y + KH, 1, 'trim', BLK); b.box('trim', 0, b.W, rf(t) - .14, rf(t) - .05, -.04, .04, (.10, .10, .105), .2, 'fu', dens=4)
    CO = (.33, .325, .31); b = Frame(W, c.pt(a1 - .16, 0), c.pt(a0 + .16, 0), y + KH, 1, 'plain', CO); Lm = b.W       # b looks at the pitch; d = -t
    for i in range(4): d0, d1 = -2.45, -.85 + (3 - i) * .62 - .62 * 0; b.box('plain', 0, Lm, -1.2, .30 * (i + 1), d0, 1.05 - i * .72, CO, .6, 'ft', dens=5); b.box('plain', 0, Lm, .30 * (i + 1) - .07, .30 * (i + 1) + .005, 1.05 - i * .72, 1.07 - i * .72, (.60, .60, .58), .3, 'ft', dens=6)
    b.box('plain', 0, Lm, -1.2, .04, 1.05, 2.9, (.30, .295, .285), .7, 'ft', dens=5)
    for i in range(9):                                                         # crush barriers, red and black
        u = 4 + i * (Lm - 8) / 8; k = (.36, .02, .03) if i % 2 else BLK; j = i % 3; d = 1.05 - j * .72 - .35; v = .30 * (j + 1); [W.cyl('trim', b.P(u + s * .8, v, d), b.P(u + s * .8, v + 1.0, d), .028 * S, .028 * S, k, 6) for s in (-1, 1)]; W.cyl('trim', b.P(u - .8, v + 1.0, d), b.P(u + .8, v + 1.0, d), .028 * S, .028 * S, k, 6)
    b.box('dash', 0, Lm, -1.2, .72, 2.9, 3.05, (.030, .030, .032), .4, 'flrt', dens=5); b.box('dash', 0, Lm, .72, .80, 2.86, 3.09, (.40, .03, .035), .2, 'flrt', dens=6); b.box('dash', Lm, 0, -1.2, .72, 2.9, 2.9, (.34, .03, .03), .4, '', dens=5); W.poly('dash', [b.P(Lm, -1.2, 2.9), b.P(0, -1.2, 2.9), b.P(0, .72, 2.9), b.P(Lm, .72, 2.9)], (.34, .03, .03), dirt=.4, dens=5)
    NIGHT and [W.pts.append((P(a, 3.4, 1.2), (1, .80, .52), .7)) for a in (-14, 14)]
def s_club(c):
    """the clubhouse: two storeys, white painted, a black band round the top"""
    f, y, lo = c.box4(*c.R[0], 5.7, 'harl', (.68, .68, .65)); BLK = (.022, .022, .025); F = f[0]
    for q in f:
        q.zone(0, 0, q.W, lo + .5, 'plain', (.20, .195, .19)); n = max(2, int(q.W / 3.2)); [window(c, q, q.W * (i + .5) / n - .6, lo + 3.2, 1.2, 1.05, 'win2', 'live', frame=BLK) for i in range(n)]; q.box('trim', -.1, q.W + .1, lo + 5.0, lo + 5.75, 0, .10, BLK, .2, 'flrtu', dens=6)
    n = 4; [door(c, F, F.W * (i + .5) / n - .55, lo + .12, 1.1, 2.1, (.42, .03, .035), 5) if i == 1 else shutterb(c, F, F.W * (i + .5) / n - .55, lo + 1.1, 1.1, 1.15, BLK) for i in range(n)]; lantern(c, F, F.W * 1.5 / n + .95, lo + 2.1); flat(c, f, lo + 5.3, .4, BLK); fin(f); lights(c, F, .2, F.W - .2, lo + 4.95, .12)
def s_west(c):
    """Duntocher West: a plain harled box of 1822 with round-headed windows and a little birdcage belfry"""
    W = c.w; HL = (.52, .47, .37); v = np.array(c.b['poly'].exterior.coords) - c.b['cen']; a, t = v @ c.U / S, v @ c.b['d'] / S; along = 's' if np.ptp(a) >= np.ptp(t) else 't'; f, y, lo = c.box4(a.min(), a.max(), t.min(), t.max(), 5.6, 'harl', HL); plinth(f, lo, .3); lg = (f[0], f[2]) if along == 's' else (f[1], f[3]); en = (f[1], f[3]) if along == 's' else (f[0], f[2])
    for q in lg: [(q.box('harl', q.W * (i + .5) / 3 - .85, q.W * (i + .5) / 3 + .85, lo + 1.5, lo + 1.68, 0, .1, STN, .3, dens=5), glaze(c, q, q.W * (i + .5) / 3 - .6, lo + 1.7, 1.2, 2.9, 2, 'istain', .4, UP, .2, lc=(1, .86, .66), span=2)) for i in range(3)]
    g = en[0]; m = g.W / 2; door(c, g, m - .75, lo + .2, 1.5, 2.4, (.10, .03, .03), 5, light=False); g.box('harl', m - 1.05, m + 1.05, lo + 2.65, lo + 2.9, 0, .15, STN, .3, dens=6); glaze(c, g, m - .6, lo + 3.5, 1.2, 1.9, 2, 'istain', .4, UP, .2, lc=(1, .86, .66), span=2); lantern(c, g, m - 1.3, lo + 2.3); fin(f); rs = min(f[0].W, f[1].W) * .40; pitched(c, f, lo + 5.6, rs, 'slate', SLT, .3, along); p = g.P(m, lo + 5.6 + rs - .1, -.5)
    b = Frame(W, (p - g.U * .55 * S)[[0, 2]], (p + g.U * .55 * S)[[0, 2]], p[1], 1, 'harl', STN); b.box('harl', -.1, 1.2, -.3, .35, -.75, .35, STN, .4, dens=7); [b.box('harl', a_, a_ + .2, .35, 1.5, d - .2, d, STN, .3, 'flr', dens=7) or b.box('harl', a_, a_ + .2, .35, 1.5, d - .2, d - .2, STN, .3, '', dens=7) for a_ in (0, .9) for d in (.25, -.45)]; b.box('harl', -.1, 1.2, 1.5, 1.68, -.75, .35, STN, .3, 'flrtu', dens=7); ap = b.P(.55, 2.5, -.2); q4 = [b.P(-.1, 1.68, .35), b.P(1.2, 1.68, .35), b.P(1.2, 1.68, -.75), b.P(-.1, 1.68, -.75)]; [W.poly('harl', [q4[i], q4[(i + 1) % 4], ap], STN, dens=6) for i in range(4)]; W.cyl('metal', b.P(.55, 1.45, -.2), b.P(.55, .95, -.2), .08 * S, .26 * S, (.16, .12, .06), 10)
SPEC.update(stmary=s_stmary, stmaryhall=s_stmaryhall, stmaryps=s_stmaryps, priest=s_priest, stand=s_stand, hip=s_hip, club=s_club, west=s_west)
def s_library(c):
    """the village library, single storey, joined to the back of the community centre"""
    BK = (.40, .27, .17); NV = (.05, .10, .16); v = np.array(c.b['poly'].exterior.coords) - c.b['cen']; a, t = v @ c.U / S, v @ c.b['d'] / S; f, y, lo = c.box4(a.min(), a.max(), t.min(), t.max(), 3.7, 'brick', BK); F, Rr, B, Lf = f; plinth(f, lo); m = F.W / 2
    door(c, F, m - .7, lo + .12, 1.4, 2.25, NV, 4); [glaze(c, F, x, lo + .7, w, 1.9, n, 'ilib', .5, NV, lc=WRM, span=n) for x, w, n in ((.8, m - 2.6, 4), (m + 1.8, m - 2.6, 4))]; canopy(c, F, m, lo + 2.5, 3.0, 1.1, NV, False, 'metal'); [lantern(c, F, m + s * 1.25, lo + 2.1) for s in (-1, 1)]
    for q in (Rr, B, Lf): ribbon_(c, q, lo + 1.0, 1.4, max(2, int(q.W / 4)), 'ilib', .42, frame=NV, p=.8)
    over(c, f, lo + 3.6, .5, .42, NV); signfit(c, F, 'library', m - 2.8, lo + 2.98, 5.6, .55, .04, .4); fin(f); lights(c, F, .2, F.W - .2, lo + 3.55, .5)
SPEC['library'] = s_library

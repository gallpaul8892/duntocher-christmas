# ================================================= the ground at the foot of Dalgleish Avenue: the shop's forecourt, bank, steps and fence, the footpath, and the car park, hedges and bin store at Antonine Gate
GALV, FGREY, TRED = (.150, .168, .176), (.040, .049, .056), (.230, .078, .046)
def tuberail(s, pts, h=1.05, mid=.55, step=1.9, r=.024):
    """two grey tubes on posts, through 3D points at the level of the ground"""
    W = s.w; pts = [np.array(p, float) for p in pts]; up = lambda p, k: p + Y * k * S
    for a, b in zip(pts, pts[1:]):
        m = (a + b) / 2; n = max(1, round(np.linalg.norm(b - a) / (step * S)))
        for i in range(n):
            p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
            if s.inside(*((p + q) / 2)[[0, 2]]): [W.cyl('metal', up(p, k), up(q, k), r * S, r * S, GALV, 7, dirt=.3, occ=False) for k in (h, mid)]
            s.inside(p[0], p[2]) and W.cyl('metal', up(p, -.25), up(p, h + .01), r * 1.15 * S, r * 1.15 * S, GALV, 7, dirt=.3, occ=False)
        W.solids.append([[float(a[0]), float(a[2])], [float(b[0]), float(b[2])]])
    e = pts[-1]; s.inside(e[0], e[2]) and W.cyl('metal', up(e, -.25), up(e, h + .01), r * 1.15 * S, r * 1.15 * S, GALV, 7, dirt=.3, occ=False)
def edging(s, pts, col, h=.10, wd=.11):
    """a low concrete edging round grass"""
    W = s.w
    for p, q in zip(pts, pts[1:]):
        L = np.linalg.norm(np.array(q) - p); n = max(1, round(L / .7))
        for i in range(n):
            a, b = p + (q - p) * i / n, p + (q - p) * (i + 1) / n; v = np.array([-(b - a)[1], (b - a)[0]]) / np.linalg.norm(b - a) * wd / 2 * S
            if not s.inside(*((a + b) / 2)): continue
            ya, yb = s.yoff(*a), s.yoff(*b); H_ = h * S
            for z in (v, -v): c, d, yc, yd = (a, b, ya, yb) if z is v else (b, a, yb, ya); W.poly('plain', [(c[0] + z[0], yc - .1, c[1] + z[1]), (d[0] + z[0], yd - .1, d[1] + z[1]), (d[0] + z[0], yd + H_, d[1] + z[1]), (c[0] + z[0], yc + H_, c[1] + z[1])], col, None, .6, dens=5, occ=False)
            W.poly('plain', [(a[0] + v[0], ya + H_, a[1] + v[1]), (b[0] + v[0], yb + H_, b[1] + v[1]), (b[0] - v[0], yb + H_, b[1] - v[1]), (a[0] - v[0], ya + H_, a[1] - v[1])], col, None, .6, dens=5, occ=False)
def flightdown(s, top, foot, wd, y1, y0, n, riser=(.27, .10, .055), tread=(.36, .345, .31)):
    """steps from a landing at y1 to the pavement at y0: brick risers, concrete treads"""
    top, foot = np.array(top, float), np.array(foot, float); d = foot - top; L = np.linalg.norm(d) / S; d /= np.linalg.norm(d); u = np.array([-d[1], d[0]]); f = bframe(s, top, u, 0., 'brick', riser, w=wd); f = f if f.N[[0, 2]] @ d > 0 else bframe(s, top, -u, 0., 'brick', riser, w=wd); run = L / n; R_ = (y1 - y0) / n
    for i in range(n):
        y = (y1 - R_ * i) / S; a, b = run * (i - .0), run * (i + 1); lo_ = (y0 - .5) / S
        if s.inside(*top): f.box('brick', 0, wd, lo_, y - .07, a - .05, b, riser, .5, 'flr', dens=8); f.box('plain', -.03, wd + .03, y - .07, y, a - .05, b + .035, tread, .6, 'flrtu', dens=9)
        s.w.decks.append(([list(map(float, f.P(x, 0, z)[[0, 2]])) for x, z in ((-.05, a), (wd + .05, a), (wd + .05, b), (-.05, b))], float(y * S)))
    return f, run, R_
def boardfence(s, pts, ytop, yb, h=1.90, col=FGREY):
    """a grey fence standing on horizontal boards that hold back the ground: ytop = level of the ground behind"""
    W = s.w; pts = [np.array(p, float) for p in pts]
    for a, b in zip(pts, pts[1:]):
        L = np.linalg.norm(b - a); n = max(1, round(L / (1.8 * S))); u = (b - a) / L; v = np.array([-u[1], u[0]]) * .045
        for i in range(n):
            p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; m = (p + q) / 2
            if s.inside(*m):
                t = ytop(m); W.put('tim', (m[0], t - .02, m[1]), u, L / n, h * S, col, s.r.random(), (1, 1, 1), s.r.random(), sh=0., n=0.); fp, fq = yb(p) - .25, yb(q) - .25
                for sg in (1, -1):
                    c, d, fc, fd = (p, q, fp, fq) if sg > 0 else (q, p, fq, fp); w = v * sg; W.poly('clad', [(c[0] + w[0], fc, c[1] + w[1]), (d[0] + w[0], fd, d[1] + w[1]), (d[0] + w[0], t + .02, d[1] + w[1]), (c[0] + w[0], t + .02, c[1] + w[1])], tuple(x * .92 for x in col), None, .6, dens=6)
                W.poly('trim', [(p[0] + v[0], t + .02, p[1] + v[1]), (q[0] + v[0], t + .02, q[1] + v[1]), (q[0] - v[0], t + .02, q[1] - v[1]), (p[0] - v[0], t + .02, p[1] - v[1])], col, None, .5, dens=4)
                f = bframe(s, p, u, yb(p) - .2, 'trim', col, .1); obox(s, f, 0, .1, 0, (t - yb(p) + .2) / S + h - .1, -.12, .02, 'trim', tuple(x * .9 for x in col))
        W.solids.append([[float(x) for x in e] for e in (a + v, b + v, b - v, a - v)])
def cabinet(s, p, d, w=.95, h=1.25, dp=.42, col=(.50, .515, .52), base=(.30, .295, .28)):
    """a steel street cabinet on a concrete foot, doors facing d"""
    if not s.inside(*p): return
    d = np.array(d, float) / np.linalg.norm(d); u = np.array([-d[1], d[0]]); y = s.yoff(*p); f = bframe(s, p, u, y, 'trim', col, w); f = f if f.N[[0, 2]] @ d > 0 else bframe(s, p, -u, y, 'trim', col, w); e = dp / 2
    obox(s, f, -.03, w + .03, -.2, .09, -e - .03, e + .03, 'plain', base, .6); obox(s, f, 0, w, .09, h, -e, e, 'trim', col, .5, 8); obox(s, f, -.03, w + .03, h, h + .05, -e - .03, e + .04, 'trim', tuple(x * .9 for x in col), .4)
    f.box('trim', w / 2 - .008, w / 2 + .008, .14, h - .05, e, e + .006, tuple(x * .45 for x in col), 0, 'f', dens=5, occ=False); f.box('metal', w / 2 + .05, w / 2 + .09, h * .52, h * .66, e, e + .03, (.10, .10, .105), 0, 'flrtu', dens=4, occ=False); f.box('trim', .10, .24, h - .32, h - .14, e, e + .008, (.62, .55, .10), 0, 'f', dens=5, occ=False); solid(s, f, 0, w, -e, e)
def litlamp(s, q, v):
    """a street lamp at q reaching out along v"""
    if not s.inside(*q): return
    v = np.array(v, float) / np.linalg.norm(v); U_ = np.array([v[1], -v[0]]); y = s.yoff(*q); h, arm = KL['lamp6']; s.w.put('lamp6', (q[0], y, q[1]), U_, S, S, n=0.); s.w.lamps.append(np.array([q[0] + v[0] * (arm + .28) * S, y + (h + .16) * S - .10, q[1] + v[1] * (arm + .28) * S])); s.w.solids.append([[float(q[0] + a), float(q[1] + b)] for a, b in ((-.08, -.08), (.08, -.08), (.08, .08), (-.08, .08))])
def dalgleish(s):
    if not s.big.intersects(sbox(-246, -50, -168, 56)): return
    W = s.w; near = lambda p, k=0: s.box.buffer(k).contains(Point(p)); sf = lambda m, g, c, o=0: s.surf.append((m, g, c, o)); q = shq; TARM = (.118, .115, .109); hard = unary_union([s.roadb, s.pavb, PATHP.intersection(s.big)]); land = lambda g: g.buffer(0).difference(hard).difference(near_(g, 1)); back = PAVEP.union(ROADP).intersection(sbox(-215, -12, -170, 20)).buffer(.02)
    dal = next(r for r in ROADS if r['id'] == 60184445); aug = next(r for r in ROADS if r['id'] == 198653838); yg = lambda p, sg=0: s.yoff(*p)
    # ---- the shop's forecourt, and the strip along the front
    s.clear += [SHG, AGG, CARP]; fc = Polygon([q(*p) for p in ((-9.6, 3.6), (-2.9, 1.95), (7.4, 1.95), (12.4, 1.9), (12.4, -.2), (0, -.2), (0, -10), (-7.8, -10.4), (-10.6, -4))]); sf('tar', land(fc), TARM, -.4)
    if s.big.intersects(SHG):
        # the kerb round the grass, where the bank meets the pavement
        ex = back.exterior if back.geom_type == 'Polygon' else max(back.geoms, key=lambda g: g.area).exterior; e = []
        for u in np.arange(-3.6, 8.9, .8):                                      # back of the pavement in front of the shop
            for w in np.arange(1.2, 9, .1):
                if PAVEP.contains(Point(q(u, w))): e.append((u, w - .10)); break
        wb = lambda u: float(np.interp(u, [p[0] for p in e], [p[1] for p in e])); rim = [q(-3.35, 2.15)] + [q(u, w) for u, w in e if u > -2.8 and w > 2.05]; EDG = (.34, .335, .315); edging(s, rim, EDG)
        # steps, tube rail
        st0, sf0 = (6.35, 1.95), (7.75, wb(7.75) - .02); y1, y0 = SHY + KH, s.yoff(*q(*sf0)); f, run, rs_ = flightdown(s, q(*st0), q(*sf0), 1.30, y1, y0, 6); sd = -1 if (f.P(0, 0, 0)[[0, 2]] - q(*st0)) @ SHU < 0 else 1; ed = 0 if sd < 0 else 1.30; x_ = -.09 if ed == 0 else 1.39
        up3 = lambda p, y=None: np.array([p[0], s.yoff(*p) if y is None else y, p[1]]); a = f.P(x_, 0, -.05); b = f.P(x_, 0, run * 6 + .02); T3 = np.array([a[0], y1, a[2]]); B3 = np.array([b[0], y0, b[2]]); R0 = [q(-2.75, 1.88), q(0, 1.86), q(2.7, 1.86), a[[0, 2]]]; tuberail(s, [up3(p) for p in R0[:-1]] + [T3], step=2.6); tuberail(s, [T3, B3], step=6)
        # the fence round the yard, the boards under it, the brick wall down the side of the path
        fl = [(8.75, 4.25), (14.55, 4.25), (14.75, -11.6)]; yt = lambda p: max(SHY + KH, s.yoff(*p) + .10); ff = [np.array(q(*p)) for p in fl]; boardfence(s, [ff[0], ff[1]], yt, yg); boardfence(s, [ff[1], ff[2]], yt, yg); boardfence(s, [q(8.75, 4.25), q(8.75, 1.4)], lambda p: SHY + KH, yg, 1.90)
        wl = [q(15.02, wb(8.8) + .02 if 0 else 4.75), q(15.02, 1.2), q(15.06, -2.6), q(15.1, -6.2)]; wt = lambda p: max(s.yoff(*p) + .16, min(SHY + KH + .16, s.yoff(*q(15, 4.75)) + .40 * S + (4.75 - (np.array(p) - q(0, 0)) @ SHD / S) * .30)); steprun(s, wl, yg, wt, .26, 'brick', (.30, .12, .065), (.22, .085, .05)); s.pier(wl[0], SHU, .60, 'brick', (.30, .12, .065), .46)
        # the holly by the steps, the rough grass at the fence, the bushes across the path
        h = q(10.0, 3.0); W.solids.append([[float(h[0] + x), float(h[1] + z)] for x, z in ((-.12, -.12), (.12, -.12), (.12, .12), (-.12, .12))])
        if s.inside(*h):
            y = s.yoff(*h); W.cyl('bark', (h[0], y - .15, h[1]), (h[0] + .05, y + .95, h[1]), .125 * S, .10 * S, (.16, .13, .10), 9, dirt=.4); s.bush += [(1, h[0] + a, h[1] + b, k, l) for a, b, k, l in ((0, 0, 1.75, .55), (.38, .12, 1.35, .75), (-.36, -.10, 1.40, .70), (.05, .30, 1.35, .62), (0, -.28, 1.35, .72), (.02, 0, 1.05, 1.75), (-.02, .03, .62, 2.55))]
        r = random.Random(12)
        for u, w in ((9.4, 4.75), (10.6, 4.9), (12.1, 4.85), (13.6, 4.95)): p = q(u, min(w, wb(8.8))); near(p) and s.bush.append((0, *p, r.uniform(.16, .30)))
        for i in range(16): u, w = 18.6 + r.uniform(-.5, 1.4), 5.6 - i * .95 + r.uniform(-.3, .3); p = q(u, w); near(p) and not hard.buffer(.25).contains(Point(p)) and s.bush.append((i % 2, *p, r.uniform(.9, 1.75)))
        [near(q(a, b)) and s.bush.append((k, *q(a, b), h)) for a, b, k, h in ((19.5, 2.2, 0, .95), (19.7, .4, 1, .8), (19.4, -1.6, 0, 1.05), (19.8, -3.6, 1, .75))]; s.panels('pal', [q(20.6, 5.2), q(20.4, -9)], .95, 1.8, (.20, .13, .08))
        cabinet(s, q(18.55, 6.35), SHD, .92, 1.22); cabinet(s, off(dal['line'], dal['line'].project(Point(-186.4, 12)))[0] + np.array([.25, 1.]) * (dal['w'] + 1.95 * S - .30), (-.2, -1), 1.05, 1.32, .48, (.17, .185, .185))
        for u, w in ((16.4, 6.3), (16.9, 7.2)): quad(s, q(u, w), SHU, SHD, .42 * S, .30 * S, (.105, .055, .040), 'iron', KH + .012 - .02 if 0 else .012, .4, uv=[(0, 0), (1, 0), (1, 1), (0, 1)]) if s.inside(*q(u, w)) and s.rp.contains(Point(q(u, w))) else None
        # a car on the forecourt, the shop's side fence, bins
        s.car(q(-4.9, -2.2), SHD, random.Random(9)); s.panels('tim', [q(-.1, -8.6), q(-5.2, -8.9)], 1.7, 1.8, FGREY); [s.put_bin(q(-1.0 - i * .62, -7.9), SHU, r) for i in range(3)]; s.way(q(1.9, 1.0), q(-4.2, 2.9), 1.1); s.way(q(2.0, 1.2), q(6.6, 1.3), .8); s.way(q(*sf0), q(8.0, 7.0), 1.1)
    # ---- the green in front of the flats, hedges at their feet, paths to the doors
    b = SPB['agcorner']; U, T = axes(b)
    if s.big.intersects(AGG.union(CARP)):
        dn, de = T(2.85, 9.2), T(-12.2, .55); pv = lambda p, d: next((p + np.array(d) * k for k in np.arange(0, 9, .1) if PAVEP.contains(Point(p + np.array(d) * k))), p + np.array(d) * 3)
        n0 = T(2.43, 2.6); n1_ = pv(n0, b['d'] * .55 + U * .83); sf('tar', land(LineString([n0, n0 + b['d'] * 1.0, n1_]).buffer(.62)), TARM, -.6); s.way(n0, n1_, .9)
        e0 = T(-8.7, .30); e1 = T(-10.6, .30); east = pv(e1, np.array([.62, -.78])); s0 = T(-10.6, -9.2); sf('slab', land(LineString([e0, e1, east]).buffer(.60)), (.20, .195, .18), -.6); sf('slab', land(LineString([e1, s0, T(-10.6, -11.6)]).buffer(.55)), (.20, .195, .18), -.6); s.way(e0, east, .9); s.way(e1, s0, .7)
        r = random.Random(31); HG = [(.66, .72, .70), (.80, .80, .80), (.92, .66, .44)]
        def hg(pts, h):
            pts = [np.array(p) for p in pts]; s.hedge(pts, h, r)
        hg([T(-9.5, 9.0), T(-9.5, 3.0)], 1.0); hg([T(-9.5, -2.0), T(-9.5, -8.6)], 1.15); hg([T(-9.4, -9.7), T(-1.5, -9.8), T(6.0, -9.8)], .95); hg([T(-8.9, 9.6), T(-3.4, 9.6)], .85); hg([T(-1.4, 9.5), T(.8, 9.4)], .6); hg([T(9.4, -7.8), T(9.5, -1.0)], .85); hg([T(6.2, 3.3), T(8.8, 3.1)], .6)
        for a, t, h in ((-10.2, 6.6, .9), (-10.3, 4.4, .7), (-10.2, -4.4, .9), (3.8, 3.2, .7), (4.8, 3.1, .5), (9.9, 1.4, 1.0), (10.6, -9.0, 1.1), (7.6, -9.9, 1.0), (-11.8, 7.8, .8)): p = T(a, t); near(p) and s.bush.append((r.randrange(2), *p, h))
        for p, h, k in (((-200.3, 9.7), 4.6, 6), ((-199.2, 11.2), 3.6, 6), ((-187.5, 13.9), 5.6, 3)): near(p) and s.trees.append((k, *p, h))
        # bin store: three brick sides and timber gates
        c0 = np.array([-199.3, 14.35]); u = np.array([.992, -.124]); f = bframe(s, c0, u, s.yoff(*(c0 + [0, 1.0])), 'brick', AGB, w=6.6); f = f if f.N[1 + 1] > 0 else bframe(s, c0, -u, s.yoff(*(c0 + [0, 1.0])), 'brick', AGB, w=6.6); lo_ = -.5
        if s.inside(*c0):
            for x0, x1, d0, d1 in ((0, 6.6, 1.22, 1.45), (0, .23, -1.3, 1.22), (6.37, 6.6, -1.3, 1.22)): obox(s, f, x0, x1, lo_, 1.75, d0, d1, 'brick', AGB, .5, 7); obox(s, f, x0 - .05, x1 + .05, 1.75, 1.85, d0 - .05, d1 + .05, 'plain', (.17, .165, .16), .6)
            for x in (2.2, 4.2): obox(s, f, x, x + .25, lo_, 1.75, -1.3, -1.05, 'brick', AGB, .5, 7)
            for x0, x1 in ((.25, 2.18), (2.47, 4.18), (4.47, 6.35)): [f.box('trim', x0 + i * .16, x0 + i * .16 + .13, .08, 1.62, -1.22, -1.17, (.20, .15, .09), .6, 'flrt', dens=5) for i in range(int((x1 - x0) / .16))]; [f.box('trim', x0, x1, v, v + .10, -1.17, -1.13, (.17, .125, .075), .5, 'flrtu', dens=5) for v in (.35, 1.25)]
            for x in (.9, 1.7, 3.0, 3.8, 5.1, 5.9): p = f.P(x, 0, .55); W.put('bin', (p[0], f.P(0, 0, 0)[1] + .02, p[2]), f.U[[0, 2]], S * 1.15, S * 1.15, r.choice([(.05, .055, .06), (.018, .042, .115), (.02, .09, .05)]), r.random(), n=0.)
        solid(s, f, 0, 6.6, -1.3, 1.45)
        # block paving, a flush kerb between the lane and the bays, cars nose in on both sides
        sf('mono', land(CARP), (.205, .098, .066), .2); P_ = lambda x, k: (lambda n, m: np.array([x, n + (m - n) * k]))(float(np.interp(x, [-220.4, -217, -205.3, -195, -183.2], [19.2, 18.6, 17.1, 16.3, 14.9])), float(np.interp(x, [-220.4, -212, -205, -189.6, -181.7], [31.0, 29.9, 28.9, 26.6, 25.3])))
        EK = (.30, .295, .28)
        for k in (.31, .69):
            xs = np.arange(-219.5, -183.5, 2.4); [paint(s, [P_(a, k) - [0, .045], P_(b_, k) - [0, .045], P_(b_, k) + [0, .045], P_(a, k) + [0, .045]], EK, .5) for a, b_ in zip(xs, xs[1:])]
        for sd, k in ((1, .155), (-1, .845)):
            for i, x in enumerate(np.arange(-218.4, -184.2, 1.95)):
                z0, z1 = (.02, .31) if sd > 0 else (.69, .98); a, b_ = P_(x, z0), P_(x, z1); paint(s, [a - [.035, 0], a + [.035, 0], b_ + [.035, 0], b_ - [.035, 0]], EK, .5)
                if r.random() < (.30 if sd > 0 else .58) and not (sd > 0 and -206.5 < x < -195): s.car(P_(x + .97, k), np.array([.10, -1.]) * (sd if r.random() < .7 else -sd), random.Random(int(-x * 10) + sd))
        s.tracks_(P_(-220.8, .5), P_(-202, .5)); s.tracks_(P_(-202, .5), P_(-187, .5)); hg([(-182.2, 15.4), (-181.0, 25.0)], 1.0); [near(p) and s.bush.append((i % 2, *p, .9 + .1 * (i % 3))) for i, p in enumerate(((-181.0, 17), (-180.4, 19.4), (-180.2, 22.2), (-184.0, 14.2), (-188.6, 14.7), (-192.6, 15.2)))]
        for d in (-208.6, -196.6):                                               # the avenue's own lamps stand on this side
            l = dal['line']; k = min(np.arange(0, l.length, .5), key=lambda k: abs(l.interpolate(k).x - d)); p, u, n = off(l, k); n = n if n[1] > 0 else -n; litlamp(s, p + n * (dal['w'] + .27), -n)
        litlamp(s, (-212.0, 17.75), (.12, 1)); litlamp(s, (-192.4, 15.6), (.12, 1)); s.panels('tim', [(-181.5, 25.9), (-179.9, 32.4)], 1.7, 1.8, (.24, .145, .08))
    # ---- white lines where the two roads meet: a hatched wedge in the mouth, and give-way dashes on the road up from the village
    if s.big.intersects(sbox(-190, 2, -168, 24)):
        l = aug['line']; d0 = l.project(Point(-176.0, 15.6)); 
        for t0 in np.arange(.15, 1.9, .5):
            for row in (0, .26): p, u, n = off(l, d0 + row); n = n if n[0] < 0 else -n; c = p + n * t0; paint(s, [c, c + n * .32, c + n * .32 + u * .13, c + u * .13], WHT, .3)
        A, B_ = np.array([-175.9, 11.2]), np.array([-173.2, 5.4]); C_ = np.array([-174.6, 11.0]); [paint(s, [a, b_, b_ + [.10, .04], a + [.10, .04]], WHT, .3) for a, b_ in ((A, B_), (C_, B_))]; [paint(s, [A + (B_ - A) * k, C_ + (B_ - C_) * (k + .10), C_ + (B_ - C_) * (k + .16), A + (B_ - A) * (k + .06)], WHT, .3) for k in (.05, .25, .45, .65)]
    # ---- the railing round the grass in front of the low white row
    if s.big.intersects(sbox(-215, -26, -190, -3)):
        g = [np.array(p) for p in ((-199.0, -5.2), (-206.4, -12.6), (-211.2, -16.4))]; s.panels('rail', g, .95, 2.)

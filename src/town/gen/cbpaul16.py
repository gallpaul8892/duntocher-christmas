# ================================================= main roads compared with street pictures on 2 January: Kilbowie Road, Glasgow Road and the rest (exec'd after cbpaul15.py)
def l_rphotel(c):
    """the Radnor Park Hotel: dark red brick, a concrete-framed front of big windows with HOTEL in red along the top, a taller stair tower with a pale strip and a mast, a wing with slots for windows, slated canopies over the ground floor"""
    W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); BR, CO, CD, SL, DK, CH = (.215, .078, .050), (.50, .48, .43), (.175, .165, .145), (.060, .062, .066), (.030, .030, .032), (.46, .29, .16); d_ = -np.array(c.b['d'], float); c.wall = BR; roadf = lambda f: max(f, key=lambda q: dirF(q, d_)); up_end = lambda f: max(f, key=lambda q: dirF(q, -np.array(c.U)))
    def part(a0, a1, t0, t1, h, par=True):
        f, _, lo = c.box4(a0, a1, t0, t1, h, 'brick', BR, dens=(8, 8, 8, 8), y=y)
        if par: [q.box('plain', -.06, q.W + .06, lo + h - .42, lo + h + .04, 0, .07, CD, .6, 'flrtu', dens=6) for q in f]
        return f, lo
    # the block with the big front
    f, lo = part(-3., 15.7, -11.8, 4.2, 9.5); F = roadf(f); L = F.W; F.zone(0, 0, L, lo + 9.0, 'plain', CO); n = 4; bw = L / n
    [F.box('plain', i * bw - .22, i * bw + .22, lo + 2.9, lo + 9.1, 0, .28, CO, .5, 'flrt', dens=7) for i in range(n + 1)]; [F.box('plain', 0, L, lo + v, lo + v + .28, 0, .22, CO, .6, 'flrtu', dens=7) for v in (3.0, 5.85)]
    for i in range(n):
        for j, v in enumerate((3.95, 6.65)):
            u0, u1 = i * bw + .4, (i + 1) * bw - .4
            if (i, j) in ((1, 1), (2, 0)): F.box('trim', u0, u1, lo + v, lo + v + 1.95, -.08, .02, CH, .6, 'f', dens=7); [F.box('trim', u0 + (u1 - u0) * k / 3 - .01, u0 + (u1 - u0) * k / 3 + .01, lo + v, lo + v + 1.95, .0, .03, (.20, .12, .06), .4, 'f', dens=5) for k in (1, 2)]
            else: w = (u1 - u0) / 2; [window(c, F, u0 + w * k + .03, lo + v, w - .06, 1.95, 'win2', r.choice(['bed', 'bed', 'bath']), (.60, .60, .57), CO) for k in range(2)]
    let8(c, F, 'HOTEL', 'Liberation Sans', L * .62, lo + 9.62, .95, .12, (.44, .022, .018), 1, maxw=4.6, thick=.14); N_ = up_end(f)
    def canopy(F, u0, u1, v0, v1, d):                                          # a slated skirt on dark glass
        z = [F.P(u0, v0, d), F.P(u1, v0, d), F.P(u1, v1, 0), F.P(u0, v1, 0)]; W.poly('slate', up_(z), SL, dirt=.5, dens=7); [W.poly('slate', [F.P(u, v0, d), F.P(u, v0, 0), F.P(u, v1, 0)], SL, dens=6, two=True) for u in (u0, u1)]; F.box('trim', u0, u1, v0 - .32, v0, d - .18, d, (.30, .29, .26), .5, 'flrtub', dens=6); m = max(2, round((u1 - u0) / 2.4))
        for k in range(m + 1): x = u0 + (u1 - u0) * k / m; F.box('trim', x - .05, x + .05, 0, v0 - .3, d - .45, d - .35, DK, .4, 'flrb', dens=5)
        F.box('trim', u0, u1, lo + .05, v0 - .3, 0, .06, (.045, .050, .055), .15, 'f', dens=6); F.box('brick', u0, u1, 0, lo + .6, .0, .12, BR, .5, 'flrt', dens=6); W.poly('trim', [F.P(u0, v0 - .31, 0), F.P(u1, v0 - .31, 0), F.P(u1, v0 - .31, d), F.P(u0, v0 - .31, d)][::-1], (.12, .12, .115), dens=4, two=True)
    canopy(F, .2, L - .2, lo + 2.1, lo + 2.95, 2.3)
    O = f[(f.index(F) + 2) % 4]; [window(c, q, q.W * p - .7, lo + v, 1.4, 1.3, 'win2', 'bed', UP, BR) for q in f if q not in (F, O, N_) for p in (.25, .55, .82) for v in (1.0, 4.0, 6.8)]; fin(f); flat(c, f, lo + 9.1, .35, CD, (.155, .15, .145))
    # the stair tower
    f, lo = part(-7., -2.9, -3.4, 4.3, 13.4); F = roadf(f); N_ = up_end(f); S_ = f[(f.index(N_) + 2) % 4]
    for q, p in ((F, .30), (N_, .30)): q.box('plain', q.W * p - .55, q.W * p + .55, lo + 2.9, lo + 12.6, 0, .08, CO, .5, 'flrt', dens=7); [window(c, q, q.W * p - .4, lo + v, .8, 1.1, 'win1', 'bath', (.35, .35, .34), CO) for v in (4.2, 6.9, 9.8)]
    [window(c, S_, S_.W * p - .6, lo + 10.6, 1.2, 1.0, 'win2', 'bath', UP, BR) for p in (.3, .7)]; fin(f); flat(c, f, lo + 13.0, .35, CD, (.155, .15, .145)); m_ = np.array(c.pt(-5., .6)); yt = y + (lo + 13.1) * S
    for a, b in ((-.9, -.9), (.9, -.9), (.9, .9), (-.9, .9), (0, 0)): p = m_ + np.array([a, b]) * .55 * S; W.cyl('trim', np.array([p[0], yt, p[1]]), np.array([p[0], yt + (2.9 if a else 4.6) * S, p[1]]), .05 * S, .045 * S, (.16, .22, .30), 6, dens=5)
    for h in (.9, 1.9, 2.8):
        q = [m_ + np.array([a, b]) * .55 * S for a, b in ((-.9, -.9), (.9, -.9), (.9, .9), (-.9, .9))]; [W.cyl('trim', np.array([g_[0], yt + h * S, g_[1]]), np.array([k_[0], yt + h * S, k_[1]]), .035 * S, .035 * S, (.16, .22, .30), 5, dens=4) for g_, k_ in zip(q, q[1:] + q[:1])]
    for t in range(5): g_ = math.radians(72 * t + 15); p = m_ + np.array([math.cos(g_), math.sin(g_)]) * .78 * S; W.cyl('trim', np.array([p[0], yt + 1.5 * S, p[1]]), np.array([p[0], yt + 3.3 * S, p[1]]), .10 * S, .10 * S, (.50, .51, .52), 8, dens=5)
    # the wing up the hill, with slots for windows, and the long back
    f, lo = part(-22.1, -6.9, 2.0, 7.9, 8.7); F = roadf(f); [F.zone(F.W * p - .28, lo + 5.35, F.W * p + .28, lo + 7.7, 'plain', CO) for p in (.16, .30, .44, .58, .72, .86)]; [window(c, F, F.W * p - .22, lo + 5.4, .44, 2.2, 'win1', 'bed', (.35, .35, .34), CO) for p in (.16, .30, .44, .58, .72, .86)]; [window(c, F, F.W * p - .9, lo + 3.4, 1.8, 1.0, 'win2', 'bed', UP, BR) for p in (.2, .5, .8)]
    N_ = up_end(f); [window(c, N_, N_.W * .5 - .6, lo + v, 1.2, 1.2, 'win2', 'bath', UP, BR) for v in (3.5, 6.0)]; fin(f); flat(c, f, lo + 8.3, .35, CD, (.155, .15, .145))
    f, lo = part(-20.5, -7.1, -3.0, 2.05, 3.1, False); F = roadf(f); canopy(F, .1, F.W - .1, lo + 2.25, lo + 3.05, 1.7); fin(f); flat(c, f, lo + 2.95, .15, CD, (.155, .15, .145))
    f, lo = part(-18.8, 22.1, 4.15, 11.8, 9.5); [window(c, q, u, lo + v, 1.5, 1.3, 'win2', r.choice(['bed', 'bath']), UP, BR) for q in f for u in np.arange(1.3, q.W - 1.8, 3.3) for v in (1.1, 4.0, 6.8) if c.open(q, u + .7, lo + v)]; fin(f); flat(c, f, lo + 9.1, .35, CD, (.155, .15, .145)); return c
LANDM[1368102458] = l_rphotel
# ---- the brick houses standing end-on to Kilbowie Road at Clarence Crescent have pitched roofs, gable to the road
_lclar16 = LANDM[1368175933]
def l_clar16(c):
    kind, col, gap = CLAR[c.b['id']]; a0, a1, t0, t1 = bbox(c); D = t1 - t0
    c = _lclar16(c); W = c.w; w = a1 - a0; RC = (.062, .056, .054); rs = w * .5 * .95
    q = [np.array(c.pt(a, t)) for a, t in ((a0, t1), (a1, t1), (a1, t0), (a0, t0))]; ye = c.level((a0 + a1) / 2, (t0 + t1) / 2) + KH + 6.55 * S; n = (q[0] - q[3]) / np.linalg.norm(q[0] - q[3]); u = (q[1] - q[0]) / np.linalg.norm(q[1] - q[0]); m0, m1 = (q[0] + q[1]) / 2, (q[2] + q[3]) / 2; ho = .28 * S; P = lambda p, h: np.array([p[0], ye + h * S, p[1]])
    for z in (q[0], q[1]), (q[3], q[2]): mm = (z[0] + z[1]) / 2; W.poly('brick', [P(z[0], -.5), P(z[1], -.5), P(z[1], 0), P(mm, rs), P(z[0], 0)], col, dirt=.4, dens=7, two=True)
    for s_, (e0, e1) in ((-1, (q[0], q[3])), (1, (q[1], q[2]))):
        dn = -.95 * .30; a, b = P(e0 + u * s_ * ho + n * ho, dn), P(e1 + u * s_ * ho - n * ho, dn); r0, r1 = P(m0 + n * ho, rs), P(m1 - n * ho, rs); W.poly('tile', up_([a, b, r1, r0]), RC, dirt=.5, dens=6, two=True); W.poly('trim', [a, r0, r0 - Y * .2 * S, a - Y * .2 * S], (.62, .62, .60), dens=5, two=True); W.poly('trim', [a, b, b - Y * .16 * S, a - Y * .16 * S], (.05, .05, .05), dens=5, two=True)
    return c
for _i in (1368175933, 1368175934, 1368175935): LANDM[_i] = l_clar16

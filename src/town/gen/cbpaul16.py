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
# ---- Great Western Road at the Village Tavern: Fosters in charcoal, a gabled shed with flat-roofed fronts; the flats and houses at Oceanfield opposite
def l_foster(c):
    W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); BK, MT, CR, TX, WF = (.046, .046, .050), (.170, .180, .190), (.60, .585, .525), (.075, .075, .08), (.030, .030, .033); c.wall = BK; west = lambda f: max(f, key=lambda q: dirF(q, -np.array(c.b['d'], float)))
    f, _, lo = c.box4(-2.1, 13.2, -8.2, 9.0, 4.3, 'vclad', BK, dens=(7, 6, 7, 6), y=y); F = west(f); k = f.index(F); L_ = f[(k + 1) % 4]; rs = 3.3; [fin([q]) for q in f]; A = (F.P(0, lo + 4.3, 0), F.P(F.W, lo + 4.3, 0)); D_ = L_.W; m = F.W / 2
    [W.poly('vclad', z, BK, dirt=.4, dens=6, two=True) for z in ([F.P(0, lo + 4.25, dd), F.P(F.W, lo + 4.25, dd), F.P(m, lo + 4.3 + rs, dd)] for dd in (0, -D_))]; [W.poly('metal', up_(z), MT, dirt=.45, dens=7, two=True) for z in ([F.P(-.3, lo + 4.17, .3), F.P(-.3, lo + 4.17, -D_ - .3), F.P(m, lo + 4.34 + rs, -D_ - .3), F.P(m, lo + 4.34 + rs, .3)], [F.P(F.W + .3, lo + 4.17, .3), F.P(F.W + .3, lo + 4.17, -D_ - .3), F.P(m, lo + 4.34 + rs, -D_ - .3), F.P(m, lo + 4.34 + rs, .3)])]
    for a, b in ((-.3, lo + 4.17), (F.W + .3, lo + 4.17)): W.poly('trim', [F.P(a, b, .31), F.P(m, lo + 4.34 + rs, .31), F.P(m, lo + 4.10 + rs, .31), F.P(a, b - .24, .31)], WF, dens=6, two=True)
    F.box('trim', m - 3.6, m + 1.9, lo + 4.55, lo + 5.55, 0, .10, CR, .2, 'flrtu', dens=8); let8(c, F, 'FOSTERS', 'Liberation Serif', m - .4, lo + 5.0, .42, .10, TX, 1, maxw=3.6); let8(c, F, 'FUNERAL DIRECTORS', 'Liberation Sans', m - .4, lo + 4.72, .16, .10, TX, 0, maxw=3.8)
    for a0, a1, h, gl in ((-1.7, 3.2, 3.3, 1), (3.2, 7.3, 3.5, 1), (7.1, 12.0, 3.3, 0)):
        g, _, l2 = c.box4(a0, a1, -11.7 if a0 != 3.2 else -10.2, -8.1, h, 'vclad', BK, dens=(6, 6, 7, 6), y=y); G = west(g)
        if gl: glaze(c, G, .5, l2 + .5, G.W - 1.0, 2.0, 4, 'inight', .25, WF, .08, door=None, lc=COOL)
        else: G.box('trim', G.W * .5 - .85, G.W * .5 + .85, l2 + .75, l2 + 2.35, 0, .05, CR, .2, 'flrtu', dens=8); [let8(c, G, t, 'Liberation Sans', G.W * .5 - .1, l2 + v, .21, .05, TX, 1, maxw=1.4) for t, v in (('your change', 1.95), ('has been', 1.67), ('so well', 1.39))] if 0 else [G.box('trim', G.W * .5 - .7, G.W * .5 - .7 + w, l2 + v, l2 + v + .11, .05, .055, TX, .2, 'f', dens=6) for w, v in ((1.25, 2.0), (.95, 1.74), (1.1, 1.48), (.8, 1.22))]
        G.box('trim', -.1, G.W + .1, l2 + h - .32, l2 + h + .06, 0, .18, WF, .3, 'flrtu', dens=6); fin(g); flat(c, g, l2 + h - .1, .06, WF)
    f, _, lo = c.box4(-15.1, -2.0, 1.2, 11.8, 4.1, 'vclad', BK, dens=(7, 6, 8, 6), y=y); F = west(f); L = F.W
    for p0, p1 in ((.06, .46), (.56, .94)):
        u0, u1 = L * p0, L * p1; F.box('trim', u0, u1, lo + 2.95, lo + 3.75, 0, .12, CR, .2, 'flrtu', dens=8); let8(c, F, 'FOSTERS', 'Liberation Serif', (u0 + u1) / 2 + .3, lo + 3.28, .36, .12, TX, 1, maxw=(u1 - u0) * .6); let8(c, F, 'FUNERAL DIRECTORS', 'Liberation Sans', (u0 + u1) / 2 + .3, lo + 3.07, .12, .12, TX, 0, maxw=(u1 - u0) * .62); glaze(c, F, u0 + .1, lo + .35, u1 - u0 - .2, 2.3, 4, 'inight', .25, WF, .1, door=2 if p0 < .2 else None, lc=COOL)
    fin(f); flat(c, f, lo + 3.95, .12, WF, (.50, .51, .52)); return c
LANDM[1364099147] = l_foster
for _b in bld.BLD:
    if _b['id'] == 1364099147: _b['kind'] = 'cretail'                          # no garden round it
def l_ocean(c):
    """four storeys of pale roughcast on a red brick base, thin brick courses at every floor, a dark piended roof"""
    W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); WL, BR, RF = (.50, .485, .445), (.235, .085, .052), (.050, .046, .046); c.wall = WL; P_ = np.array(c.b['poly'].exterior.coords) - c.b['cen']; A, T_ = P_ @ c.U / S, P_ @ np.array(c.b['d']) / S; H = 11.1
    boxes = [(-8.5, 2.1, -9.4, 9.3), (2.0, 8.5, -2.1, 9.35)] if c.b['id'] == 1383834402 else [(-2.3, 9.3, -8.5, 8.5), (-9.3, -2.2, -2.0, 8.45)]
    for n, (a0, a1, t0, t1) in enumerate(boxes):
        f, _, lo = c.box4(a0, a1, t0, t1, H, 'dash', WL, dens=(7, 7, 7, 7), y=y)
        for q in f:
            q.zone(0, 0, q.W, lo + .95, 'brick', BR); [q.zone(0, lo + v, q.W, lo + v + .30, 'brick', BR) for v in (2.75, 5.5, 8.25)]; m = max(1, round(q.W / 3.3))
            for i in range(m):
                u = q.W * (i + .5) / m; w = 1.5 if (i + n) % 2 == 0 else .9
                if c.open(q, u, lo + 4): [window(c, q, u - w / 2, lo + 1.2 + 2.75 * j, w, 1.25, 'win2' if w > 1 else 'win1', r.choice(['live', 'bed', 'kit']), UP, WL) for j in range(4)]
            pipe(c, q, .3, lo, lo + H - .2)
        fin(f); S_ = max(f, key=lambda q: q.W); dp = min(f[0].W, f[1].W); roof(c, S_, dp, lo + H, dp * .26, .45, .12, 'tile', RF, hip=(dp * .46, dp * .46), vcol=UP, fasc=True); O = f[(f.index(S_) + 2) % 4]; gutter(c, O, 0, O.W, lo + H - .05, .45)
    return c
LANDM[1383834402] = LANDM[1383835202] = l_ocean
cbtown.cblooks.TAB['Oceanfield'] = cbtown.cblooks._b('c29d6e', 'bb9262', 'c9a97a', 'd9d2c2', rm='tile', rc=[(.085, .062, .050), (.075, .058, .050)], porch=.3, can=.6)
cbtown.cblooks.TAB['Mountblow Road'] = _d15('7f6f61', '8b7a6a', '756759', '94836f', rm='tile', rc=[(.200, .088, .062), (.165, .078, .057)], base=(.12, .10, .085), porch=.05, can=.5)

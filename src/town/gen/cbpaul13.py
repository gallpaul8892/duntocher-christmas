# ================================================= reported on the night of New Year's Day: the shops on Cochno Road, Fallone's, the Esso garage and the sheds behind it, the Hibs' social club, the Titan, the houses round Farm Road (exec'd after cbpaul12.py)
def wfr(c, a, b, y, mat, col, H=3., dens=7, out=None):
    """a wall between two places in the world, facing away from `out`"""
    a, b = np.array(a, float), np.array(b, float); F = Frame(c.w, a, b, y + KH - 1.1 * S, H + 1.1, mat, col, .4, dens); F.lo = 1.1
    if out is not None and F.N[[0, 2]] @ (np.array(out, float) - (a + b) / 2) < 0: F = Frame(c.w, b, a, y + KH - 1.1 * S, H + 1.1, mat, col, .4, dens); F.lo = 1.1
    return F
def l_cochno(c):
    """the row on Cochno Road: K&C Blinds and Gyro Gyro behind grey shutters, Trimms in black and the Good & Cheap Chinese in yellow and red, flat roofed, on a white rendered block"""
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, BK, BL, RD, YL, TB = (.56, .555, .53), (.030, .031, .034), (.030, .085, .30), (.36, .035, .035), (.62, .44, .045), (.125, .080, .050); H = 3.55; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WT, dens=(8, 7, 5, 6), y=y); F, Rr, B, Lf = f; L = F.W; g = lo + .1; k = L / 17.; X = lambda m: m * k
    [q.zone(0, 0, q.W, lo + .35, 'plain', (.22, .21, .20)) for q in f]; SH = (.37, .38, .385)
    # the blinds shop, half out of use
    board8(c, F, X(.15), X(3.7), lo + 2.55, lo + 3.35, (.60, .61, .60), (('K & C BLINDS LTD', LSF, .44, .46, .34, (.03, .06, .20), dict(max=.74)), ('Shutters  Awnings  Flooring', LS, .44, .14, .20, (.03, .06, .20), dict(max=.74, thick=.012))), .12); W.cyl('trim', F.P(X(3.35), lo + 2.95, .13), F.P(X(3.35), lo + 2.95, .15), .24 * S, .24 * S, (.05, .26, .12), 12, True, dens=6); shutterb(c, F, X(.35), g, X(3.2), 2.4, SH)
    # Gyro Gyro: blue board under a strip of brown timber, red posts
    F.box('wood' if 0 else 'trim', X(3.85), X(9.15), lo + 3.35, lo + 4.25, -.1, .12, TB, .4, 'flrtub', dens=7); [F.box('trim', u, u + .03, lo + 3.37, lo + 4.23, .12, .135, tuple(.6 * v for v in TB), 0, 'f', dens=4, occ=False) for u in np.arange(X(4.0), X(9.1), .17)]
    board8(c, F, X(3.9), X(9.1), lo + 2.42, lo + 3.34, BL, (('GYRO GYRO', 'Tinos' if 0 else LSF, .5, .42, .50, (.66, .67, .68), dict(max=.84)), ('GREEK GYROS      GREEK FOOD', LS, .5, .09, .20, (.66, .67, .68), dict(max=.88, thick=.012))), .16); [F.box('trim', X(u) - .07, X(u) + .07, lo, lo + 2.45, 0, .09, RD, .2, 'flrt', dens=7) for u in (3.92, 6.75, 9.08)]; shutterb(c, F, X(4.05), g, X(2.6), 2.25, SH); shutterb(c, F, X(6.9), g + .75, X(2.05), 1.5, SH); F.box('trim', X(6.85), X(9.0), lo, g + .72, 0, .03, (.14, .07, .05), .3, 'f', dens=7)
    # Trimms: barbers and hairdressers
    board8(c, F, X(9.35), X(13.25), lo + 2.35, lo + 3.38, BK, (('TRIMMS', LSF, .26, .58, .26, (.60, .60, .58), dict(it=1, max=.34)), ('THE BARBER SHOP', LS, .27, .26, .19, (.60, .60, .58), dict(max=.46)), ('HAIR SALON', LS, .77, .30, .22, (.60, .60, .58), dict(max=.36))), .12); [F.box('trim', X(u) - .035, X(u) + .035, lo + .6, lo + 2.3, 0, .05, RD if i % 2 else (.62, .62, .62), .1, 'flr', dens=5) for i, u in enumerate((9.28, 9.33))]; door(c, F, X(9.55), g, X(1.0), 2.15, BK, 3); glaze(c, F, X(10.8), g + .78, X(2.35), 1.42, 2, 'ibarber', .6, BK, lc=COOL); F.box('trim', X(10.75), X(13.2), lo, g + .74, 0, .03, (.60, .60, .58), .2, 'f', dens=6)
    # the Chinese takeaway
    board8(c, F, X(13.45), X(16.85), lo + 2.78, lo + 3.40, YL, (('Good & Cheap', LSF, .45, .26, .40, (.36, .03, .03), dict(max=.66)), ('15', LS, .92, .28, .30, (.03, .24, .07), dict(max=.1))), .14); board8(c, F, X(13.45), X(16.85), lo + 2.42, lo + 2.76, RD, (('Delicious Chinese & European meals to carry out', LS, .5, .30, .15, (.66, .60, .40), dict(max=.92, thick=.012)),), .12); shutterb(c, F, X(13.6), g + .62, X(2.1), 1.6, SH); shutterb(c, F, X(15.85), g, X(.9), 2.2, SH)
    over_ = [q.box('trim', -.05, q.W + .05, lo + H - .12, lo + H + .1, 0, .06, BK, .3, 'flrtu', dens=6) for q in f]; [window(c, B, B.W * p - .5, lo + 1.5, 1.0, .9, 'win1', 'kit', UP) for p in (.2, .45, .7)]; door(c, B, B.W * .88, g, .95, 2.05, (.20, .21, .22), light=False); fin(f); flat(c, f, lo + H, .12, (.10, .10, .105)); W.cyl('metal', F.P(X(13.0), lo + H, -1.5), F.P(X(13.0), lo + H + 1.9, -1.5), .035 * S, .035 * S, (.3, .3, .31), 6, dens=4); NIGHT and [W.pts.append((F.P(X(u), lo + 2.2, 1.0), (1, .9, .74), .7)) for u in (11.9, 15.0)]; return c
def l_cobung(c):
    """3 Cochno Road: a long low bungalow in cream roughcast on a brick foot, brown tiles, the door set back between brick cheeks"""
    a0, a1, t0, t1 = bbox(c); c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); CR, BR, RF = (.52, .455, .37), (.235, .095, .060), (.095, .068, .052); H = 2.9; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', CR, dens=(8, 7, 5, 7), y=y); F, Rr, B, Lf = f; L = F.W; c.wall = CR; [q.zone(0, 0, q.W, lo + .42, 'brick', BR) for q in f]; u = L * .62
    F.zone(u - .35, 0, u + 1.75, lo + 2.5, 'brick', BR); door(c, F, u + .1, lo + .15, 1.0, 2.1, UP, 4); window(c, F, u + 1.15, lo + .2, .4, 2.0, 'win1', 'stair', UP); [window(c, F, L * p - .75, lo + .95, 1.5, 1.4, 'win2', k, UP, CR) for p, k in ((.14, 'bed'), (.40, 'live'), (.88, 'live'))]; [window(c, q, q.W * .5 - .5, lo + 1.1, 1.0, 1.1, 'win1', 'bath', UP, CR) for q in (Rr, Lf)]; [window(c, B, L * p - .7, lo + 1.0, 1.4, 1.2, 'win2', 'kit', UP, CR) for p in (.2, .5, .8)]
    fin(f); roof(c, F, t1 - t0, lo + H, (t1 - t0) * .235, .4, .15, 'tile', RF, vcol=UP, fasc=True); gutter(c, F, 0, L, lo + H - .05, .4); return c
def l_fallone(c):
    """Fallone's chip shop: a low cream roughcast building up on its wall above Dumbarton Road, brown piended roof, black boards, dark red door and shutters, a round sign over the pavement"""
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); CR, DR, BK, RF, WT = (.54, .50, .43), (.20, .025, .030), (.024, .024, .027), (.090, .068, .055), (.62, .61, .58); H = 3.0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', CR, dens=(9, 7, 5, 7), y=y); F, Rr, B, Lf = f; L = F.W; c.wall = CR; [q.zone(0, 0, q.W, lo + .4, 'plain', (.16, .035, .038)) for q in f]; g = lo + .12
    board8(c, F, .25, L * .43, lo + 2.05, lo + 3.0, BK, (('Fallone’s', LSF, .5, .36, .52, (.50, .09, .13), dict(max=.8, it=1)), ('FISH & CHIPS SINCE 1928', LS, .5, .12, .16, WT, dict(max=.86, thick=.012))), .16); board8(c, F, L * .47, L - .2, lo + 2.25, lo + 3.0, BK, (('FALLONE’S', LSF, .5, .44, .36, WT, dict(max=.86)), ('Fish Teas  Suppers  Pizza  Rolls', LS, .5, .14, .17, WT, dict(max=.86, thick=.012))), .16)
    slabdoor(c, F, L * .08, g, 1.25, 1.9, DR, 2, .16, 0); shutterb(c, F, L * .25, g + .7, L * .17, 1.2, DR); glaze(c, F, L * .50, g + .75, L * .30, 1.35, 3, 'icafe', .7, DR, lc=WRM); door(c, F, L * .84, g, 1.0, 2.05, DR, 4)
    for q in (Rr, Lf): board8(c, q, q.W * .5 - 1.5, q.W * .5 + 1.5, lo + 2.2, lo + 2.9, BK, (('FALLONE’S', LSF, .5, .30, .36, WT, dict(max=.84)),), .1); window(c, q, q.W * .22 - .5, lo + 1.0, 1.0, 1.0, 'win1', 'kit', UP, CR)
    [window(c, B, B.W * p - .5, lo + 1.1, 1.0, 1.0, 'win1', 'kit', UP, CR) for p in (.25, .7)]; fin(f); top_ = lo + H; hip8(c, [c.pt(a0, t1), c.pt(a1, t1), c.pt(a1, t0), c.pt(a0, t0)], y + KH + H * S, 2.3, RF, .45, 'tile', (.50, .49, .46)); chimney(c, F, L * .6, -(t1 - t0) * .5, top_ + 1.7, 1.2, .8, .6, 'brick', (.24, .10, .06), 2)
    u = L * .97; W.cyl('trim', F.P(u, lo + 2.55, 0), F.P(u, lo + 2.55, 1.35), .03 * S, .03 * S, BK, 6, dens=4); W.cyl('glow' if NIGHT else 'trim', F.P(u - .05, lo + 2.1, .95), F.P(u + .05, lo + 2.1, .95), .40 * S, .40 * S, (.62, .26, .05), 18, True, dens=6, occ=False); W.cyl('trim', F.P(u - .06, lo + 2.1, .95), F.P(u + .06, lo + 2.1, .95), .25 * S, .25 * S, (.66, .64, .60), 16, True, dens=6, occ=False); NIGHT and [W.pts.append((F.P(x, lo + 2.3, 1.0), (1, .62, .34), 1.0)) for x in (L * .2, L * .65, L * .95)]; return c
def l_esso2(c):
    """the Esso at Hardgate: a wide canopy with a red band over the forecourt, the brick shop with its gable to the road and parcel lockers on it, and the car wash across the back"""
    c.open = lambda *a, **k: True
    W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, RD, BR, NV, CO = (.70, .70, .69), (.50, .025, .035), (.215, .098, .062), (.022, .040, .115), (.40, .39, .37)
    # canopy
    Q = [np.array(p) for p in ((423.1, -112.7), (436.6, -111.2), (438.1, -125.6), (424.6, -127.1))]; mid = sum(Q) / 4; v0, v1 = 4.55, 5.75; yb = y + KH; at = lambda p, h: (float(p[0]), yb + h * S, float(p[1]))
    for i, (a, b) in enumerate(zip(Q, Q[1:] + Q[:1])):
        F = Frame(W, a, b, yb - 1.1 * S, 7., 'trim', WT); F = F if F.N[[0, 2]] @ ((a + b) / 2 - mid) > 0 else Frame(W, b, a, yb - 1.1 * S, 7., 'trim', WT); l0 = 1.1; L = F.W
        F.box('trim', 0, L, l0 + v0, l0 + v0 + .42, -.1, .02, WT, .2, 'flru', dens=8); F.box('trim', 0, L, l0 + v0 + .42, l0 + v1, -.1, .03, RD, .15, 'flrt', dens=8)
        if i in (0, 1, 3):
            w_ = 3.9; u0 = L - w_ if i == 0 else 0.; F.box('trim', u0, u0 + w_, l0 + v0 + .02, l0 + v1 - .02, 0, .05, WT, .1, 'flrtu', dens=8); let8(c, F, 'ESSO', LS, u0 + w_ / 2, l0 + v0 + .28, .86, .07, RD, maxw=w_ * .84, thick=.05); NIGHT and W.pts.append((F.P(u0 + w_ / 2, l0 + v0 + .5, 1.2), (1, .5, .45), 1.1))
    W.poly('felt', [at(p, v1 - .04) for p in (Q if np.cross(np.append(Q[1] - Q[0], 0), np.append(Q[2] - Q[0], 0))[2] < 0 else Q[::-1])], (.50, .50, .49), dens=3, two=True); W.poly('trim', [at(p, v0 + .02) for p in Q], (.52, .52, .51), dens=6, two=True)
    u = (Q[1] - Q[0]) / np.linalg.norm(Q[1] - Q[0]); n = (Q[3] - Q[0]) / np.linalg.norm(Q[3] - Q[0]); pt_ = lambda a, b: Q[0] + u * a * S + n * b * S; hw = np.linalg.norm(Q[1] - Q[0]) / S; dp = np.linalg.norm(Q[3] - Q[0]) / S
    for b in (dp * .28, dp * .74):
        for a in (2.4, hw * .5, hw - 2.0):
            p = pt_(a, b); W.cyl('trim', at(p, -.1), at(p, v0), .15 * S, .15 * S, (.58, .58, .57), 8, dens=6); W.solids.append([[float(p[0] + e), float(p[1] + f)] for e, f in ((-.14, -.14), (.14, -.14), (.14, .14), (-.14, .14))])
        G = Frame(W, pt_(1.2, b), pt_(hw - 1.0, b), yb - .2 * S, 3., 'plain', CO); gl = G.W
        for a, e in ((.0, gl * .44), (gl * .54, gl)):
            G.box('plain', a, e, 0, .36, -.55, .55, CO, .5, 'flrtb', dens=6); W.solids.append([list(map(float, G.P(x, 0, d)[[0, 2]])) for x, d in ((a, -.55), (e, -.55), (e, .55), (a, .55))])
            for x in (a + 1.3, e - 1.3):
                G.box('trim', x - .5, x + .5, .36, 2.0, -.28, .28, (.64, .64, .63), .2, 'flrtb', dens=7); G.box('trim', x - .5, x + .5, 1.72, 2.0, -.30, .30, RD, .1, 'flrtb', dens=6)
                for d0, d1 in ((.28, .30), (-.30, -.28)): G.box('trim', x - .38, x + .38, 1.15, 1.62, d0, d1, (.02, .025, .03), 0, 'fb', dens=6)
                for i, k in enumerate(((.03, .25, .08), (.02, .02, .02), (.03, .25, .08))): [G.box('trim', x - .32 + i * .24, x - .22 + i * .24, .62, 1.08, d0, d0 + .08, k, 0, 'flrtub', dens=4, occ=False) for d0 in (.28, -.36)]
    if NIGHT:
        for a in np.arange(2., hw - 1, 3.6):
            for b in (dp * .2, dp * .5, dp * .8): p = pt_(a, b); W.pts.append((np.array(at(p, v0 - .25)), COOL, 1.15)); W.poly('glow', [at(p + np.array(q) * .3, v0) for q in ((-1, -1), (1, -1), (1, 1), (-1, 1))], (.55, .53, .48), dens=3, occ=False) if 0 else None
    # the shop
    P = [(437.2, -112.9), (444.2, -112.0), (445.6, -122.2), (438.6, -123.2)]; H = 3.3; f = prism8(c, P, H, 'brick', BR, ('felt', (.2, .2, .2)), y, 8); SF = max(f, key=lambda q: q.N[2]); WF = min(f, key=lambda q: q.N[0]); lo = 1.1; L = SF.W; [q.zone(0, 0, q.W, lo + .3, 'plain', (.17, .16, .15)) for q in f]; rise = 2.0; ye = yb + H * S
    for q, sg in ((SF, 1), (min(f, key=lambda q: q.N[2]), 1)):
        a, b, e = q.P(0, lo + H, .01), q.P(q.W, lo + H, .01), q.P(q.W / 2, lo + H + rise, .01); W.poly('brick', [a, b, e], BR, dirt=.4, dens=7, two=True)
        for z0, z1 in ((a, e), (e, b)): W.poly('trim', [z0 - Y * .22, z1 - Y * .22, z1 + Y * .05, z0 + Y * .05], (.34, .20, .10), dens=6, two=True)
    s0, n0 = SF, min(f, key=lambda q: q.N[2]); rg = [s0.P(L / 2, lo + H + rise, .35), n0.P(n0.W / 2, lo + H + rise, .35)]
    for x, x2 in ((0 - .35 * 0, n0.W), (L, 0)): W.poly('tile', up_([s0.P(x + (-.3 if x == 0 else .3), lo + H - .17, .35), rg[0], rg[1], n0.P(x2 + (.3 if x2 else -.3), lo + H - .17, .35)]), (.155, .095, .055), dirt=.5, dens=5, two=True)
    glaze(c, WF, WF.W * .08, lo + .15, WF.W * .84, 2.45, 6, 'imkt', .8, (.16, .17, .18), door=3, lc=COOL, span=3); WF.box('trim', 0, WF.W, lo + 2.62, lo + 3.25, 0, .12, RD, .2, 'flrtu', dens=7); let8(c, WF, 'SHOP', LS, WF.W * .5, lo + 2.76, .36, .13, WT, maxw=3)
    board8(c, SF, L * .30, L * .58, lo + 2.25, lo + 2.95, WT, (('HOT FOOD', LSF, .5, .50, .24, (.58, .20, .03), dict(max=.84)), ('TO GO', LSF, .5, .16, .24, (.58, .20, .03), dict(max=.5))), .05); W.cyl('trim', SF.P(L * .44, lo + 3.7, .25), SF.P(L * .44 + .1, lo + 3.75, .35), .45 * S, .40 * S, (.55, .55, .55), 14, True, dens=6)
    OR, LG = (.66, .25, .008), (.60, .61, .62); SF.box('trim', L * .16, L * .45, lo + .05, lo + 2.15, 0, .7, OR, .15, 'flrt', dens=8); [SF.box('trim', L * .16 + .05 + i * (L * .29 - .1) / 5, L * .16 + .07 + i * (L * .29 - .1) / 5, lo + .1, lo + 2.1, .7, .712, (.30, .14, .01), 0, 'f', dens=4, occ=False) for i in range(6)]; [SF.box('trim', L * .165, L * .445, lo + v, lo + v + .015, .7, .712, (.30, .14, .01), 0, 'f', dens=4, occ=False) for v in np.arange(.4, 2.1, .34)]
    SF.box('trim', L * .48, L * .98, lo + .05, lo + 2.25, 0, .72, LG, .15, 'flrt', dens=8); SF.box('trim', L * .58, L * .75, lo + .07, lo + 2.23, .72, .735, (.03, .03, .033), .1, 'f', dens=7); [let8(c, SF, t_, LS, L * .665, lo + v, .30, .745, LG, maxw=L * .15, thick=.012) for t_, v in (('SCAN', 1.55), ('TAP', 1.15), ('& GO', .75))]; [SF.box('trim', a, a + .015, lo + .1, lo + 2.2, .72, .73, (.3, .3, .31), 0, 'f', dens=4, occ=False) for a in (L * .53, L * .80, L * .86, L * .92)]; [SF.box('trim', L * .485, L * .975, lo + v, lo + v + .012, .72, .729, (.3, .3, .31), 0, 'f', dens=4, occ=False) for v in np.arange(.4, 2.2, .3)]; fin(f); W.solids.append([[float(v) for v in p] for p in P]); z_ = [SF.P(a, 0, d)[[0, 2]] for a, d in ((L * .16, 0), (L * .98, 0), (L * .98, .75), (L * .16, .75))]; W.solids.append([list(map(float, v)) for v in z_])
    # car wash and jet wash, a long low shed under a pale tin roof
    P = [(424.2, -128.6), (432.6, -127.7), (433.6, -139.0), (425.2, -139.9)]; f = prism8(c, P, 3.7, 'vclad', (.36, .37, .375), ('metal', (.44, .45, .455)), y, 7); SF = max(f, key=lambda q: q.N[2]); L = SF.W; board8(c, SF, 0, L, lo + 2.75, lo + 3.72, NV, (('CAR WASH & JET WASH', LS, .5, .30, .46, WT, dict(max=.9)),), .16); [shutterb(c, SF, L * a, lo + .1, L * .27, 2.5, (.10, .16, .30)) if a > .6 else glaze(c, SF, L * a, lo + .1, L * .27, 2.5, 3, 'inight', .3, NV, lc=COOL) for a in (.04, .36, .68)]
    for q in f: q is not SF and q.W > 8 and [shutterb(c, q, q.W * p - 1.5, lo + .1, 3.0, 2.8, (.30, .31, .32)) for p in (.3, .72)]
    fin(f); W.solids.append([[float(v) for v in p] for p in P]); c.nosolid = 1; return c
def l_gshed(c):
    """the tall tin sheds behind the garage"""
    a0, a1, t0, t1 = bbox(c); c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); GR = (.33, .345, .35); H = 6.6; f, _, lo = c.box4(a0, a1, t0, t1, H, 'vclad', GR, dens=(6, 6, 6, 6), y=y); [q.zone(0, 0, q.W, lo + 1.0, 'block' if 0 else 'plain', (.25, .24, .23)) for q in f]
    for q in f: window(c, q, q.W * .5 - .6, lo + 2.4, 1.2, 1.1, 'win1', 'stair', (.12, .12, .125)); q.W > 14 and [shutterb(c, q, q.W * p - 1.9, lo + .1, 3.8, 4.0, (.22, .26, .30)) for p in (.25, .75)]
    fin(f); pitched(c, f, lo + H, min(a1 - a0, t1 - t0) * .12, 'metal', (.36, .37, .375), .25, 's' if f[0].W > f[1].W else 't', vcol=GR); return c
def l_motst(c):
    """Old Mill MOT station: white walls, blue doors, a flat grey roof"""
    a0, a1, t0, t1 = bbox(c); c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, BL = (.56, .56, .55), (.05, .12, .30); H = 4.4; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WT, dens=(7, 6, 6, 6), y=y); [q.zone(0, 0, q.W, lo + .9, 'plain', BL) for q in f]
    for q in f:
        if q.W > 9: n = int(q.W / 5.2); [shutterb(c, q, q.W * (i + .5) / n - 1.8, lo + .1, 3.6, 3.1, (.12, .20, .38) if i % 2 else (.40, .41, .42)) for i in range(n)]
    q = max(f, key=lambda q: q.N[2]); board8(c, q, q.W * .2, q.W * .8, lo + 3.35, lo + 4.15, BL, (('OLD MILL MOT STATION', LS, .5, .30, .36, (.66, .66, .65), dict(max=.9)),), .1); fin(f); flat(c, f, lo + H, .3, (.30, .30, .30)); return c
def l_hibs(c):
    """the Glenhead social club beside the Hibs' ground: a white painted block with a deep black band at the top, black frames and pipes, small barred windows downstairs, a grey tank room on the roof"""
    c.open = lambda *a, **k: True
    W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, BK, GR = (.60, .595, .56), (.022, .024, .030), (.27, .275, .27); P = [(-4.6, -179.2), (3.0, -178.4), (2.6, -167.4), (-4.9, -168.0)]; H = 6.5; f = prism8(c, P, H, 'render' if 0 else 'harl', WT, ('felt', (.16, .16, .16)), y, 8); lo = 1.1; w_ = min(f, key=lambda q: q.N[0]); e_ = max(f, key=lambda q: q.N[0]); s_ = max(f, key=lambda q: q.N[2]); n_ = min(f, key=lambda q: q.N[2]); L = w_.W
    [q.zone(0, 0, q.W, lo + .45, 'plain', BK) for q in f]; [q.box('trim', -.06, q.W + .06, lo + H - .95, lo + H + .25, 0, .10, BK, .35, 'flrtu', dens=7) for q in f]
    for p, w, h, v in ((.30, 1.7, 1.55, 3.25), (.56, 1.0, 1.75, 3.15), (.74, 1.15, 1.75, 3.15), (.92, 1.1, 1.75, 3.15)): u = L * p - w / 2; window(c, w_, u, lo + v, w, h, 'win1' if w < 1.5 else 'win2', 'live', BK, WT); w_.box('trim', u - .1, u + w + .1, lo + v - .14, lo + v - .03, 0, .1, BK, .2, 'flrtu', dens=6)
    for p in (.20, .40, .62, .82): u = L * p - .55; window(c, w_, u, lo + 1.25, 1.1, .62, 'win1', 'stair', BK, WT); [w_.box('trim', u + .1 + i * .2, u + .13 + i * .2, lo + 1.27, lo + 1.85, 0, .04, BK, 0, 'flr', dens=4, occ=False) for i in range(5)]
    [W.cyl('trim', w_.P(u, lo + .2, .09), w_.P(u, lo + H - .95, .09), .06 * S, .06 * S, BK, 6, dens=5) for u in (L * .145, L * .44)]; W.cyl('trim', w_.P(L * .47, lo + 2.35, .07), w_.P(L * .99, lo + 2.35, .07), .05 * S, .05 * S, WT, 6, dens=5); w_.box('trim', L * .05, L * .05 + 1.0, lo + 2.2, lo + 2.95, 0, .45, (.50, .50, .49), .3, 'flrtu', dens=6); w_.box('trim', L * .655, L * .655 + .22, lo + 2.75, lo + 3.35, .05, .25, (.48, .03, .03), .1, 'flrtu', dens=6)
    for q in (s_, n_): slabdoor(c, q, q.W * .5 - .8, lo + .1, 1.6, 2.15, (.34, .03, .03), 2, .2, 0); board8(c, q, q.W * .5 - 2.3, q.W * .5 + 2.3, lo + 2.55, lo + 3.25, WT, (('GLENHEAD SOCIAL CLUB', LSF, .5, .32, .30, (.34, .03, .03), dict(max=.92)),), .08); [window(c, q, q.W * p - .55, lo + 3.6, 1.1, 1.3, 'win1', 'live', BK, WT) for p in (.2, .8)]
    [window(c, e_, e_.W * p - .8, lo + 3.4, 1.6, 1.4, 'win2', 'live', BK, WT) for p in (.2, .5, .8)]; fin(f); g = prism8(c, [(-1.6, -176.0), (2.2, -175.6), (2.0, -172.2), (-1.8, -172.6)], H + 2.1, 'plain', GR, ('felt', (.2, .2, .2)), y, 5) if 0 else None
    yt = y + KH + H * S; R_ = [np.array(p) for p in ((-2.0, -176.2), (1.8, -175.8), (1.6, -172.4), (-2.2, -172.8))]
    for a, b in zip(R_, R_[1:] + R_[:1]): W.poly('plain', [(a[0], yt, a[1]), (b[0], yt, b[1]), (b[0], yt + 2.2 * S, b[1]), (a[0], yt + 2.2 * S, a[1])], GR, dirt=.5, dens=6, two=True)
    W.poly('felt', [(a[0], yt + 2.2 * S, a[1]) for a in R_], GR, dens=4, two=True); W.solids.append([[float(v) for v in p] for p in P]); c.nosolid = 1
    [W.cyl('trim', w_.P(L * p, lo + 3.0, .05), w_.P(L * p + .25, lo + 4.6, 1.0), .03 * S, .03 * S, (.1, .1, .1), 5, dens=4) for p in (.03, .86)]; [W.poly('cloth', [w_.P(L * p + .25, lo + 4.55, .98), w_.P(L * p + .22, lo + 3.75, .9), w_.P(L * p + .85, lo + 3.35, .85), w_.P(L * p + .8, lo + 4.2, .9)], (.58, .46, .05), dens=6, two=True) for p in (.03, .86)]; return c
def l_titanpub(c):
    """the Titan on Great Western Road: a long white thirties front, the middle stepping out under a curved top with a green board, a deck behind white slats, and the tall function suite at the far end"""
    c.open = lambda *a, **k: True
    W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, GN, DK, GY = (.66, .655, .635), (.022, .115, .085), (.045, .05, .055), (.16, .165, .17); a0, a1, t0, t1 = bbox(c)
    def bx(p0, p1, q0, q1, H, mat='harl', col=WT, par=.25, dens=(8, 6, 5, 6)):
        f, _, lo = c.box4(p0, p1, q0, q1, H, mat, col, dens=dens, y=y); [q.zone(0, 0, q.W, lo + .3, 'plain', GY) for q in f]; return f, lo
    def top(f, lo, H, cop=WT, p=.25): fin(f); flat(c, f, lo + H - .25, p, cop, (.12, .12, .125))
    xl, xr = a0 + .3, a1 - .3
    f, lo = bx(a0 + 3, 12.4, t0 + .3, 5.2, 6.0, dens=(5, 6, 6, 6)); [window(c, f[2], f[2].W * (i + .5) / 9 - .6, lo + v, 1.2, 1.3, 'win2', 'kit', UP) for i in range(9) for v in (1.0, 3.9)]; [window(c, q, q.W * (i + .5) / 4 - .6, lo + v, 1.2, 1.3, 'win2', 'bed', UP) for q in (f[3],) for i in range(4) for v in (1.0, 3.9)]; top(f, lo, 6.0)
    # left wing: glass below, a long hood, pairs of windows above
    f, lo = bx(xl, -3.4, 5.2, 14.6, 6.5); F = f[0]; L = F.W; glaze(c, F, .8, lo + .5, L - 1.6, 2.1, 9, 'icafe', .55, UP, lc=WRM, span=9); F.box('trim', -.1, L, lo + 2.9, lo + 3.25, 0, 1.0, WT, .25, 'flrtu', dens=7); [F.box('trim', u - .11, u + .11, lo, lo + 2.9, .0, .12, DK, .2, 'flr', dens=6) for u in np.linspace(.5, L - .4, 7)]; [window(c, F, L * p - 1.1, lo + 3.95, 2.2, 1.35, 'win4', 'bed', UP, WT) for p in (.1, .3, .5, .7, .89)]; [window(c, f[3], f[3].W * p - .9, lo + 3.95, 1.8, 1.35, 'win3', 'bed', UP, WT) for p in (.25, .7)]; glaze(c, f[3], 1., lo + .5, f[3].W - 2, 2.1, 4, 'icafe', .5, UP, lc=WRM, span=4); top(f, lo, 6.5)
    # the middle, its parapet a shallow curve
    f, lo = bx(-3.4, 6.4, 3.0, 15.4, 7.6); F = f[0]; L = F.W; n = 14; cv = lambda u: .95 * (1 - ((u - L / 2) / (L * .40)) ** 2) if abs(u - L / 2) < L * .40 else 0.; us = np.linspace(0, L, n * 2 + 1)
    for a, b in zip(us, us[1:]): F.box('harl', a, b, lo + 7.45, lo + 7.75 + (cv(a) + cv(b)) / 2, -.35, .02, WT, .3, 'fbt', dens=6); F.box('trim', a, b, lo + 7.75 + (cv(a) + cv(b)) / 2, lo + 7.83 + (cv(a) + cv(b)) / 2, -.38, .07, DK, .2, 'fbtu', dens=5)
    board8(c, F, L * .30, L * .80, lo + 6.75, lo + 7.65, GN, (('THE TITAN', LSF, .5, .30, .52, (.66, .66, .62), dict(max=.8)),), .1); [window(c, F, L * p - 1.35, lo + 3.75, 2.7, 2.1, 'win4', 'live', UP, WT) for p in (.19, .52)]; window(c, F, L * .82 - 1.2, lo + 3.75, 2.4, 2.1, 'win4', 'stair', UP, WT)
    F.box('trim', -.1, L + .1, lo + 3.05, lo + 3.42, 0, .35, WT, .2, 'flrtu', dens=7); glaze(c, F, L * .03, lo + .7, L * .34, 1.9, 3, 'icafe', .5, UP, lc=WRM, span=3); F.zone(L * .42, lo, L * .97, lo + 3.0, 'trim', DK); [slabdoor(c, F, L * p, lo + .1, 1.35, 2.3, (.05, .055, .06), 2, .2, 1) for p in (.45, .78)]; glaze(c, F, L * .62, lo + .95, L * .12, 1.45, 1, 'icafe', .6, DK, lc=WRM); board8(c, F, L * .46, L * .74, lo + 2.5, lo + 2.95, GN, (('BAR & KITCHEN', LS, .5, .28, .22, (.66, .66, .62), dict(max=.86)),), .1); [W.cyl('trim', F.P(L * p, lo + 3.25, .3), F.P(L * p, lo + 3.25, .5), .06 * S, .09 * S, DK, 8, True, dens=4) for p in (.4, .6, .8)]; top(f, lo, 7.6)
    for u in (L * .55, L * .74): F.box('plain', u - .6, u + .6, lo - .2, lo + .75, 1.1, 2.3, GY, .3, 'flrtb', dens=6); [W.cyl('trim', F.P(u, lo + .7, 1.7), F.P(u, lo + 1.75, 1.7), .42 * S, .10 * S, (.035, .085, .02), 9, dens=5)]
    # right wing: slim windows in pairs on two floors
    f, lo = bx(6.4, 12.5, 4.0, 13.6, 6.5); F = f[0]; [window(c, F, F.W * p - .38, lo + v, .76, 1.25, 'win1', k, UP, WT) for p in (.14, .32, .55, .73) for v, k in ((1.1, 'kit'), (3.95, 'bed'))]; window(c, F, F.W * .9 - .3, lo + 3.95, .6, 1.25, 'win1', 'stair', UP, WT); top(f, lo, 6.5)
    # the function suite, tall and plain with a stone strip up its corner, and the long porch in front of it
    f, lo = bx(12.5, xr, -6.5, 9.0, 9.6); F = f[0]; L = F.W; F.zone(0, 0, 1.0, lo + 9.6, 'rubble2', (.30, .245, .17)); us = np.linspace(0, L, 13); [F.box('harl', a, b, lo + 9.45, lo + 9.7 + .55 * (1 - ((a + b) / L - 1) ** 2), -.3, .02, WT, .3, 'fbt', dens=5) for a, b in zip(us, us[1:])]; top(f, lo, 9.6)
    f, lo = bx(9.2, xr, 9.0, 13.4, 3.2); F = f[0]; L = F.W; F.box('trim', -.5, L + .6, lo + 2.95, lo + 3.3, -.2, .9, (.20, .17, .15), .2, 'flrtub', dens=7); slabdoor(c, F, L * .08, lo + .1, 1.5, 2.3, DK, 2, .3, 1); [window(c, F, L * p - .95, lo + .95, 1.9, 1.5, 'win3', 'live', UP, WT) for p in (.38, .62, .85)]; [F.box('trim', L * p - .06, L * p + .06, lo, lo + 2.95, .6, .72, DK, .1, 'flrb', dens=5) for p in (.02, .27, .5, .74, .98)]; [F.box('harl', a, b, lo - .2, lo + 1.0, 1.6, 1.85, WT, .4, 'flrtb', dens=7) for a, b in ((L * -.02, L * .30), (L * .55, L * 1.0))]; top(f, lo, 3.2)
    return c
LANDM[1383843487] = l_cochno; LANDM[1334603294] = l_cobung; LANDM[1383835212] = l_fallone; LANDM[1215605243] = l_esso2; LANDM[1383843484] = l_gshed; LANDM[1383843485] = l_motst; LANDM[178839497] = l_hibs; LANDM[1161107527] = l_titanpub
# ---- the houses round Farm Road
def whole_(fn):
    def g(c):
        R = c.R; fn(c, *R[0], True); [lean(c, *q) for q in R[1:]]; return c
    return g
def chal_(col, rc, low=None): return whole_(lambda c, a0, a1, t0, t1, m: k_chal(c, a0, a1, t0, t1, m, 'dash', V(col, c.r, .04), low and low[1], V(rc, c.r, .05), UP))
def l_cragG(c):
    """the pairs on Craigielea Road: one wide shallow gable over two houses, buff brick on one side and dark tiles on the other, the outer strips set back in roughcast with the front doors in them"""
    R = c.R[0]; a0, a1, t0, t1 = R; W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); DS, BK, TL, RF = V((.300, .275, .245), r, .05), V((.300, .190, .115), r, .05), V((.050, .036, .032), r, .1), V((.085, .066, .056), r, .08); L = a1 - a0; D_ = t1 - t0; H = 4.75; fl = r.random() < .5; c.wall = DS
    f, _, lo = c.box4(a0, a1, t0, t1, H, 'dash', DS, dens=(8, 5, 5, 5), y=y); F, Rr, B, Lf = f; k = L * .135; rise = L * .5 * .40; WT, BRN = UP, (.115, .060, .035); g = lo + .15; [q.zone(0, 0, q.W, lo + .3, 'plain', (.2, .19, .18)) for q in f]
    for h in (0, 1):
        X = (lambda u: u) if h == 0 else (lambda u: L - u); z = lambda a, b: (min(X(a), X(b)), max(X(a), X(b))); tl = (h == 1) != fl; x0, x1 = z(k, L / 2); mt, cl = ('tile', TL) if tl else ('brick', BK); F.zone(x0, lo + .3, x1, lo + H, mt, cl); fr = BRN if tl and r.random() < .4 else WT
        # the wall runs on up into the gable
        ht = lambda u: lo + H + rise * (1 - abs(u - L / 2) / (L / 2)); W.poly(mt, [F.P(x0, lo + H, .0), F.P(x1, lo + H, .0), F.P(x1, ht(x1), .0), F.P(x0, ht(x0), .0)], cl, dirt=.4, dens=8, two=True); u0, u1 = z(0, k); W.poly('dash', [F.P(u0, lo + H, .0), F.P(u1, lo + H, .0), F.P(u1, ht(u1), .0), F.P(u0, ht(u0), .0)], DS, dirt=.4, dens=6, two=True)
        a, b = z(L * .5 - 3.1, L * .5 - .45) if L > 10 else z(k + .3, L / 2 - .3); w = b - a; window(c, F, a, lo + 3.35, w, 1.15, 'win3', 'bed', fr, cl); window(c, F, a - (.1 if w > 2.5 else 0), lo + .95, w + (.2 if w > 2.5 else 0), 1.45, 'win4', 'live', fr, cl)
        a, b = z(.28, k - .18); window(c, F, a, lo + 3.45, b - a, 1.0, 'win1', 'bath', fr, DS); door(c, F, (a + b) / 2 - .46, g, .92, 2.05, r.choice([UP, (.05, .05, .055), (.16, .07, .04), (.04, .09, .07)]), wall=DS)
        q = Lf if h == 0 else Rr; window(c, q, q.W * .5 - .5, lo + 3.3, 1.0, 1.0, 'win1', 'bath', UP, DS)
    [window(c, B, L * p - .8, lo + v, 1.6, 1.15, 'win3', u_, UP, DS) for p in (.16, .38, .62, .84) for v, u_ in ((1.0, 'kit'), (3.35, 'bed'))]; W.poly('dash', [B.P(0, lo + H, 0), B.P(L, lo + H, 0), B.P(L / 2, lo + H + rise, 0)], DS, dirt=.4, dens=6, two=True); fin(f); ov = .35; top_ = lo + H + rise; dv = -ov * rise / (L / 2)
    for s_ in (0, 1):
        u = -ov if s_ == 0 else L + ov; ub = L + ov if s_ == 0 else -ov; W.poly('tile', up_([F.P(u, lo + H + dv, ov), F.P(L / 2, top_, ov), B.P(L / 2, top_, ov), B.P(ub, lo + H + dv, ov)]), RF, dirt=.5, dens=6, two=True)
        for Q in (F, B): W.poly('trim', [Q.P(-ov if s_ == 0 else L + ov, lo + H + dv - .22, ov + .01), Q.P(L / 2, top_ - .22, ov + .01), Q.P(L / 2, top_ + .03, ov + .01), Q.P(-ov if s_ == 0 else L + ov, lo + H + dv + .03, ov + .01)], UP if r.random() < .6 else (.10, .055, .035), dens=6, two=True)
    [W.cyl('trim', F.P(L / 2 + e, top_ - .3, -D_ * .35), F.P(L / 2 + e, top_ + .9, -D_ * .35), .11 * S, .11 * S, (.08, .08, .085), 8, dens=4) for e in (-.25, .25)]; return c
_GYT, _BRT, _WHR, _GYR, _BKL = (.060, .058, .052), (.095, .062, .050), (.60, .60, .575), (.40, .375, .34), ('brick', (.235, .110, .070), .75)
for _i in (1383841820, 1383841819, 1383841821, 1383841818, 1383841817, 1383837935, 1383841850, 1383841839, 1383841840, 1383841837, 1383841836, 1383841823, 1383841822, 1383841835, 1383841834, 1383841824, 1383841849, 1383841842, 1383841841): LANDM[_i] = l_cragG
for _i, _c in ((1383837934, (_GYR, _GYT, ('brick', (.30, .185, .11), 2.5))), (1383837936, (_WHR, _GYT, ('brick', (.30, .185, .11), .7))), (1383837937, (_GYR, _BRT, ('brick', (.30, .185, .11), 2.5))), (1383837938, (_GYR, _GYT, None)), (1383837941, (_WHR, _GYT, _BKL)), (1383837604, (_GYR, _BRT, _BKL)), (1383837942, (_GYR, _BRT, None)), (1383837944, (_GYR, _BRT, None)), (1383837943, (_GYR, _BRT, None)), (1378169779, (_GYR, _BRT, _BKL)), (1378169783, (_WHR, _GYT, _BKL)), (1378169782, (_GYR, _GYT, _BKL)), (1378169781, (_WHR, _BRT, _BKL)), (1378169776, (_WHR, _GYT, _BKL)), (1378169777, (_WHR, _GYT, _BKL))): LANDM[_i] = chal_(*_c)
for _b in bld.BLD:
    if _b['kind'] == 'c30' and _b.get('street') in ('Hillend Crescent', 'Farm Road', 'Beeches Terrace', 'Beeches Road') and -330 < _b['cen'][0] < 30: _b['v7'] = [(.57, .545, .48), (.60, .58, .53), (.545, .515, .445), (.62, .61, .58)][_b['id'] % 4]
for _i in (1274516332, 1274516333, 1274516334, 1274516336, 1274516337, 1274516326, 1274516327, 1274516328, 1274516329): LANDM[_i] = whole_(lambda c, a0, a1, t0, t1, m: one_storey(c, a0, a1, t0, t1, m, mat='harl', col=V((.58, .545, .475), c.r, .03), roofmat='tile', roofc=V((.058, .050, .046), c.r, .06), hip=True, pitch=.74, low=('brick', (.24, .15, .10), .5), chcol=(.2, .12, .09)))

# ================================================= things reported from the game and the pictures sent on New Year's Day: Goldenhill Primary, St Eunan's, the SPAR at the roundabout, New Street, Faifley Road, the top of Kilbowie Road (exec'd after cbpaul11.py)
def hip8(c, P4, y, rise, col, ov=.35, mat='tile', fr=(.06, .055, .05), ends=(1, 1)):
    """a roof over four corners p0 p1 p2 p3 (p0-p1 and p2-p3 the long sides), hipped or gabled at each end, with a dark board under the eaves"""
    W = c.w; P = [np.array(p, float) for p in P4]; m = sum(P) / 4; w = np.linalg.norm(P[0] - P[3]); u = (P[1] + P[2] - P[0] - P[3]); u /= np.linalg.norm(u); Q = [p + (p - m) / np.linalg.norm(p - m) * ov * 1.35 * S for p in P]; A, B = (P[0] + P[3]) / 2, (P[1] + P[2]) / 2; A = A + u * w * .46 if ends[0] else A - u * ov * S; B = B - u * w * .46 if ends[1] else B + u * ov * S; g = lambda p, v: np.array([p[0], y + v * S, p[1]]); dv = -ov * rise / (w / S / 2)
    a, b = g(A, rise), g(B, rise); q = [g(p, dv) for p in Q]
    for z in ([q[0], q[1], b, a], [q[2], q[3], a, b]): W.poly(mat, up_(z), col, dirt=.5, dens=6, two=True)
    for z, e in (([q[3], q[0], a], ends[0]), ([q[1], q[2], b], ends[1])): e and W.poly(mat, up_(z), col, dirt=.5, dens=6, two=True)
    for i in range(4):
        if (i == 1 and not ends[1]) or (i == 3 and not ends[0]): continue
        p, r_ = q[i], q[(i + 1) % 4]; W.poly('trim', [p, r_, r_ - Y * .2 * S, p - Y * .2 * S], fr, dens=5, two=True)
    return a, b
def l_spar9(c):
    """the shops at Kilbowie Roundabout: a stone front square to Kilbowie Road with the SPAR, the pizza shop and the cafe, a canted corner with a stepped stone top, more shops round on Briar Drive, one long brown roof bending round"""
    y = min(q[2] for q in c.b['seg']); W = c.w; c.b = dict(c.b, rc=None); ST, WT, BK, RF = (.40, .385, .35), (.66, .66, .65), (.030, .031, .034), (.115, .092, .074); H = 3.5; lo = 1.1; g = lo + .12
    M = [(483.9, 490.5), (485.8, 508.4), (475.3, 509.5), (474.2, 498.9), (468.6, 494.8), (470.7, 485.6), (482.2, 488.4)]; f = prism8(c, M, H, 'ashlar', ST, ('felt', (.10, .10, .105)), y, 8); E = max(f, key=lambda q: dirF(q, (.994, -.11)) * (q.W > 10)); N = max(f, key=lambda q: dirF(q, (.24, -.97)) * (q.W > 10)); K = max(f, key=lambda q: dirF(q, (.77, -.64)) * (q.W < 6)); L = E.W
    [q.zone(0, 0, q.W, lo + .5, 'plain', (.30, .295, .28)) for q in f]; X = lambda p: L * p
    # the SPAR
    E.box('trim', X(.005), X(.565), lo + 2.55, lo + 3.45, 0, .24, WT, .2, 'flrtu', dens=8); sign3(c, E, 'spar3', X(.28) - 2.9, lo + 2.56, 5.8, .86, .25, .8); glaze(c, E, X(.01), g + .5, X(.11), 1.9, 2, 'imkt', .7, (.16, .17, .18), .3, lc=COOL); glaze(c, E, X(.13), g, X(.085), 2.4, 2, 'imkt', .75, (.5, .51, .52), .5, door=1, lc=COOL)
    for a, b, cl, t in ((.235, .33, (.36, .52, .60), 0), (.345, .365, (.60, .12, .10), 1), (.375, .505, (.58, .16, .12), 2), (.515, .555, (.09, .095, .10), 3)):
        E.box('trim', X(a), X(b), g + .75, g + 2.35, 0, .05, cl, .15, 'flrtu', dens=7)
        if t == 0: E.box('trim', X(.29), X(.318), g + .9, g + 2.0, .05, .07, (.10, .30, .42), .1, 'f', dens=6); E.box('trim', X(.286), X(.322), g + 2.0, g + 2.12, .05, .075, (.62, .62, .6), .1, 'f', dens=6); let8(c, E, 'COFFEE', LS, X(.262), g + 1.55, .26, .06, (.02, .10, .16), maxw=X(.045))
        if t == 2: E.box('trim', X(.41), X(.47), g + .95, g + 1.6, .05, .07, (.60, .42, .12), .1, 'f', dens=6); let8(c, E, 'GREAT DEALS', LS, X(.44), g + 1.85, .22, .06, WT, maxw=X(.10))
        if t == 3: E.box('trim', X(.522), X(.548), g + 1.0, g + 1.6, .05, .08, (.45, .46, .47), .1, 'flrtu', dens=6); let8(c, E, 'free cash', LS, X(.535), g + 1.9, .15, .06, WT, maxw=X(.036), thick=.01)
    # Bangin' Pizza, shutters painted green white and red, then the cafe
    board8(c, E, X(.585), X(.865), lo + 2.5, lo + 3.4, BK, (("BANGIN'", LSF, .46, .42, .46, WT, dict(it=1, max=.34)), ('PIZZA', LS, .46, .14, .18, WT, dict(max=.2, thick=.012)), ('PASTA  FRIES', LS, .14, .36, .18, (.55, .40, .06), dict(max=.2, thick=.012)), ('TAKEAWAY &', LS, .82, .55, .17, (.55, .40, .06), dict(max=.26, thick=.012)), ('DELIVERIES', LS, .82, .28, .17, (.55, .40, .06), dict(max=.26, thick=.012))), .2); shutterb(c, E, X(.59), g, X(.10), 2.35, (.045, .046, .05)); shutterb(c, E, X(.70), g, X(.155), 2.35, (.06, .06, .065))
    for a, b, cl in ((.705, .735, (.03, .22, .08)), (.735, .765, (.42, .03, .035)), (.825, .85, (.42, .03, .035))): E.box('trim', X(a), X(b), g + .05, g + 2.2, -.085, -.07, cl, .3, 'f', dens=6)
    board8(c, E, X(.875), X(.985), lo + 2.5, lo + 3.3, (.16, .165, .175), (('KILBOWIE', LSF, .5, .42, .36, WT, dict(max=.9)), ('Cafe', LSF, .5, .10, .26, WT, dict(it=1, max=.5))), .12); glaze(c, E, X(.90), g + .75, X(.07), 1.6, 1, 'icafe', .5, (.62, .62, .6), lc=WRM)
    # the canted corner: the cafe door under a stepped block of stone
    door(c, K, K.W / 2 - .5, g, 1.0, 2.1, (.05, .075, .065)); K.box('ashlar', -.35, K.W + .35, lo + 3.0, lo + 4.6, -1.0, .16, (.42, .405, .37), .5, 'flrtub', dens=7); K.box('ashlar', K.W / 2 - .85, K.W / 2 + .85, lo + 4.6, lo + 5.3, -.8, .1, (.42, .405, .37), .5, 'flrtb', dens=7); K.box('trim', .1, K.W - .1, lo + 2.45, lo + 2.9, .0, .10, BK, .2, 'flrtu', dens=6)
    n = N.W; Z = lambda p: n * p                                               # Briar Drive, from the corner back
    o = 0 if N.P(0, 0, 0)[0] > N.P(n, 0, 0)[0] else 1; q_ = lambda a, b: (Z(a), Z(b)) if o == 0 else (Z(1 - b), Z(1 - a))
    for a, b, cl, tx in ((.02, .28, (.16, .165, .175), 'KILBOWIE Cafe'), (.31, .66, (.035, .045, .075), 'BELLES BUBBLE SPA'), (.69, .97, (.05, .06, .07), 'NAILS & BEAUTY')): u0, u1 = q_(a, b); board8(c, N, u0, u1, lo + 2.5, lo + 3.3, cl, ((tx, LSF, .5, .32, .36, WT, dict(max=.86)),), .14); (glaze(c, N, u0 + .3, g + .7, u1 - u0 - .6, 1.65, 2, 'icafe', .5, (.62, .62, .6), lc=WRM) if a < .1 else shutterb(c, N, u0 + .3, g, u1 - u0 - .6, 2.3, (.13, .14, .155)))
    for q in f:
        q.box('ashlar', -.04, q.W + .04, lo + 3.42, lo + 3.62, 0, .16, (.30, .29, .27), .5, 'flrtu', dens=6)
        if q not in (E, N, K) and q.W > 4: [window(c, q, u, lo + 1.5, 1.0, .9, 'win2', 'kit', UP) for u in np.arange(1.5, q.W - 1.5, 3.4)]; door(c, q, q.W * .62, g, .95, 2.05, (.20, .21, .22), light=False)
    fin(f); ye = y + KH + (H + .05) * S; hip8(c, [(483.6, 489.9), (485.5, 508.1), (475.7, 509.2), (473.8, 491.0)], ye, 3.5, RF); hip8(c, [(483.0, 488.9), (470.9, 485.9), (469.1, 493.2), (481.4, 496.6)], ye - .02, 3.1, tuple(1.06 * v for v in RF)); return c
def l_eunan(c):
    """St Eunan's: a long plain church in brown brick under a shallow tiled roof, a square block at the Gilmour Street end with one tall slot of glass, a white canopy over the steps, and the hall alongside"""
    y = min(q[2] for q in c.b['seg']); W = c.w; c.b = dict(c.b, rc=None); BR, HB, DK, RF, WT = (.235, .160, .098), (.225, .110, .068), (.055, .052, .05), (.120, .088, .068), (.60, .60, .58); wd = (.12, .07, .045)
    def block(a0, a1, t0, t1, H, col, rise=0, al='s', rc=RF, mat='tile', o=.3):
        f, _, lo = c.box4(a0, a1, t0, t1, H, 'brick', col, dens=(6, 6, 6, 6), y=y); [q.zone(0, 0, q.W, lo + .25, 'plain', (.15, .13, .11)) for q in f]
        return f, lo
    def top(f, lo, H, rise, al='s', rc=RF, mat='tile', o=.3): fin(f); pitched(c, f, lo + H, rise, mat, rc, o, al, vcol=DK) if rise else flat(c, f, lo + H - .25, .25, (.20, .185, .165))
    # the nave
    f, lo = block(-15.0, 26.5, -12.6, .6, 7.4, BR); [window(c, f[2], u, lo + 5.9, .8, .8, 'win1', 'hall' if 0 else 'stair', UP) for u in ()]; top(f, lo, 7.4, 1.75); G = max(f, key=lambda q: dirF(q, c.U)); cross3(c, G.P(G.W / 2, lo + 9.2, -.1), G.U[[0, 2]], 2.1, 1.25, .07, (.10, .10, .105), 'trim')
    # the low run down the Kirkoswald side, a row of small square windows
    f, lo = block(-16.6, 16.5, -15.3, -12.6, 5.0, BR); S_ = f[2]; n = 8; [window(c, S_, S_.W * (i + .5) / n - .45, lo + 2.5, .9, 1.1, 'win1', 'stair', (.45, .46, .46)) for i in range(n)]; u = 1.0 if S_.P(0, 0, 0)[0] < S_.P(S_.W, 0, 0)[0] else S_.W - 7.0; let8(c, S_, 'ST EUNANS', LSF, u + 3.0, lo + 4.05, .62, .05, (.50, .47, .40), thick=.06); let8(c, S_, 'church', LSF, u + 3.0, lo + 3.55, .34, .05, (.50, .47, .40), 0, 0, thick=.05); top(f, lo, 5.0, 0)
    # the block at the street end and the lower piece beside it
    f, lo = block(26.5, 34.6, -13.9, -5.2, 7.3, BR); w_ = max(f, key=lambda q: dirF(q, c.U)); m = w_.W * (.30 if w_.P(0, 0, 0)[2] > w_.P(w_.W, 0, 0)[2] else .70); w_.holes.append((m - .3, lo + 1.2, m + .3, lo + 6.6)); w_.q('plain', m - .3, lo + 1.2, m + .3, lo + 6.6, -.14, (.06, .09, .11), .1, dens=7); [w_.box('trim', m - .3, m + .3, lo + v, lo + v + .05, -.13, -.06, (.40, .41, .41), 0, 'ftu', dens=5) for v in np.arange(1.9, 6.4, .72)]; top(f, lo, 7.3, .95)
    f, lo = block(20., 33., -5.2, 3.5, 5.1, BR); top(f, lo, 5.1, 0); K = max(f, key=lambda q: dirF(q, c.U)); W.cyl('trim', K.P(K.W * .18, 0, .1), K.P(K.W * .18, lo + 5.7, .1), .09 * S, .09 * S, (.20, .15, .10), 8, dens=5)
    # the porch: white slab on thin posts, doors in a dark recess, steps down to the path
    f, lo = block(18.5, 26.5, -13.4, -12.6, 4.6, BR); P_ = f[2]; slabdoor(c, P_, P_.W * .5 - 1.2, lo + .9, 2.4, 2.3, wd, 4, .25, 1); glaze(c, P_, .5, lo + 1.5, 2.0, 1.6, 2, 'iclass', .3, WT, lc=WRM); fin(f); P_.box('plain', -.6, P_.W + .9, lo + 3.45, lo + 3.72, 0, 3.0, WT, .3, 'flrtub', dens=6); [P_.box('trim', u - .05, u + .05, lo + .8, lo + 3.45, 2.6, 2.7, (.50, .51, .51), .2, 'flrb', dens=5) for u in (.2, P_.W * .5, P_.W - .1)]; P_.box('plain', 0, P_.W, lo - .3, lo + .85, 0, 2.4, (.27, .25, .22), .5, 'flrt', dens=5)
    for i in range(5): P_.box('plain', P_.W * .28, P_.W * .78, lo - .6, lo + .70 - .16 * i, 2.4, 2.75 + .32 * i, (.30, .28, .25), .5, 'flrt', dens=6)
    [P_.box('trim', u, u + .05, lo + .2, lo + 1.75, 2.45, 4.2, DK, .2, 'lrt', dens=4) if 0 else W.cyl('trim', P_.P(u, lo + 1.75, 2.45), P_.P(u, lo + .95, 4.3), .03 * S, .03 * S, DK, 5, dens=4) for u in (P_.W * .28, P_.W * .78)]
    # the hall
    f, lo = block(-5.9, 29.8, 4.8, 17.0, 4.4, HB); w_ = max(f, key=lambda q: dirF(q, c.U)); L = w_.W
    for i, p in enumerate((.10, .24, .38, .66, .80, .92)): window(c, w_, L * p - .55, lo + 3.2, 1.1, .6, 'win1', 'stair', (.45, .44, .40), HB)
    slabdoor(c, w_, L * .5 - .8, lo + .8, 1.6, 2.1, (.05, .05, .055), 2, .2, 0); w_.box('trim', L * .5 - 1.5, L * .5 + 1.5, lo + 3.05, lo + 3.25, 0, 1.3, DK, .3, 'flrtu', dens=6); w_.box('plain', L * .5 - 2.2, L * .98, -.2, lo + .75, 0, 1.7, (.28, .26, .24), .5, 'flrt', dens=5); [W.cyl('trim', w_.P(a, lo + 1.75, 1.65), w_.P(b, lo + 1.75, 1.65), .03 * S, .03 * S, DK, 5, dens=4) for a, b in ((L * .5 - 2.2, L * .98),)]; [w_.box('trim', u, u + .035, lo + .75, lo + 1.75, 1.63, 1.67, DK, .1, 'flrb', dens=4, occ=False) for u in np.arange(L * .5 - 2.2, L * .98, .3)]
    for q in (f[0], f[2]): [window(c, q, q.W * (i + .5) / 7 - .9, lo + 1.6, 1.8, 1.4, 'win3', 'kit', (.42, .42, .40)) for i in range(7) if c.open(q, q.W * (i + .5) / 7, lo + 2)]
    top(f, lo, 4.4, 2.5, 's', (.17, .195, .22), 'metal', .25)
    f, lo = block(-34.8, -16.6, -1.4, 8.1, 3.2, HB); [window(c, q, q.W * (i + .5) / 4 - .7, lo + 1.0, 1.4, 1.2, 'win2', 'kit', UP) for q in (f[0], f[2]) for i in range(4)]; top(f, lo, 3.2, 1.2, 's', (.36, .35, .31), 'metal', .25); return c
def l_dvh(c):
    """Duntocher Village Hall: rough white walls on a black base, tall brown-framed windows, a white band under dark eaves, a door between two dark posts"""
    a0, a1, t0, t1 = bbox(c); W = c.w; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); WH, BK, BN, RF = (.665, .665, .65), (.035, .037, .042), (.20, .145, .10), (.100, .078, .064); H = 3.9; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WH, dens=(9, 7, 5, 7), y=y); F, Rr, B, Lf = f; L = F.W; X = lambda a: a - a0
    for q in f: q.zone(0, 0, q.W, lo + .42, 'plain', BK); q.box('trim', -.05, q.W + .05, lo + 3.12, lo + 3.22, 0, .05, BK, .2, 'flrtu', dens=6); q.box('trim', -.08, q.W + .08, lo + 3.22, lo + 3.82, 0, .16, (.64, .64, .62), .3, 'flrtu', dens=7); q.box('trim', -.1, q.W + .1, lo + 3.82, lo + 3.94, 0, .24, BK, .2, 'flrtu', dens=6)
    def sash(q, u, w=.95, v=1.05, h=2.0): q.holes.append((u - w / 2, lo + v, u + w / 2, lo + v + h)); window(c, q, u - w / 2, lo + v, w, h, 'wins', 'hall' if 0 else 'live', BN, WH); q.box('plain', u - w / 2 - .1, u + w / 2 + .1, lo + v - .14, lo + v, 0, .1, BK, .2, 'flrtu', dens=6)
    F.holes = [h for h in F.holes]; [sash(F, X(a)) for a in (-12.0, -10.2, -8.4, -6.6, -4.6, -2.7, -.9, .9, 2.7, 4.6, 6.6, 8.6, 10.4, 12.2, 14.0)]; window(c, F, X(-15.9), lo + 2.35, .8, .55, 'win1', 'bath', BN, WH)
    for a in (-4.6, 4.6): [F.box('trim', X(a) + e - .12, X(a) + e + .12, lo - .1, lo + 3.1, .0, .42, BK, .3, 'flrt', dens=6) for e in (-.82, .82)]; F.box('trim', X(a) - 1.15, X(a) + 1.15, lo + 3.05, lo + 3.75, 0, .55, (.64, .64, .62), .3, 'flrtu', dens=7)
    W.cyl('trim', F.P(X(-13.6), lo, .1), F.P(X(-13.6), lo + 3.9, .1), .06 * S, .06 * S, (.16, .06, .035), 6, dens=5)
    w = Lf if Lf.P(0, 0, 0)[0] < Rr.P(0, 0, 0)[0] else Rr; [window(c, w, w.W * p - .5, lo + 2.1, 1.0, .65, 'win1', 'bath', BN, WH) for p in (.13, .30, .47, .64)]; door(c, w, w.W * .80, lo + .15, 1.1, 2.1, (.42, .43, .44), light=False); [w.box('trim', u - .09, u + .09, lo, lo + 3.1, 0, .06, BK, .2, 'flr', dens=5) for u in (.1, w.W - .1)]
    e_ = Rr if w is Lf else Lf; door(c, e_, e_.W * .5, lo + .1, 1.2, 2.1, (.06, .07, .09), light=False); [sash(B, B.W * (i + .5) / 9) for i in range(9)]; fin(f); roof(c, F, t1 - t0, lo + H, 3.2, .35, .1, 'tile', RF, hip=(5.2, 5.2), vcol=BK, fasc=True); return c
def l_newterr(c):
    """New Street's terrace: dark brown roughcast, white windows, a flat hood over each pair of doors"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); BN, RF, UPW = V((.215, .160, .112), r, .04), (.070, .060, .054), (.66, .66, .65); H = 5.5; f, _, lo = c.box4(a0, a1, t0, t1, H, 'dash', BN, dens=(8, 5, 6, 5), y=y); F, Rr, B, Lf = f; L = F.W; c.wall = BN; fl = c.b['id'] % 2; X = lambda p: L * (p if fl else 1 - p)
    window(c, F, X(.34) - .85, lo + .95, 1.7, 1.3, 'win3', 'live', UP, BN); window(c, F, X(.34) - .85, lo + 3.45, 1.7, 1.2, 'win3', 'bed', UP, BN); window(c, F, X(.80) - .5, lo + 3.45, 1.0, 1.2, 'win1', 'bath', UP, BN); door(c, F, X(.80) - .5, lo + .15, 1.0, 2.1, r.choice([UP, UP, (.20, .035, .02)])); F.box('plain', X(.80) - .95, X(.80) + .95, lo + 2.45, lo + 2.56, 0, .65, (.36, .34, .31), .4, 'flrtu', dens=6); pipe(c, F, .12, lo, lo + H - .1, (.04, .04, .045))
    [window(c, B, B.W * p - .6, lo + v, 1.2, 1.2, 'win2', u, UP) for p, u in ((.28, 'kit'), (.72, 'bed')) for v in (1.0, 3.5)]; [q.zone(0, 0, q.W, lo + .3, 'plain', (.13, .11, .09)) for q in f]; fin(f); D_ = t1 - t0; roof(c, F, D_, lo + H, D_ * .28, .25, .02, 'tile', RF, vcol=(.06, .055, .05), fasc=True); [gable(c, q, D_ * .28, 'dash', BN) for q in (Lf, Rr)]; gutter(c, B, 0, L, lo + H - .05, .25); fl and chimney(c, F, .3, -D_ / 2, lo + H + D_ * .28 - .8, 1.5, .9, .7, 'dash', BN, 2, along=True); return c
def l_newfl(c):
    """the three-storey flats at the foot of New Street: tan block, white windows, railed balconies with glass doors in the middle, a stair door under a concrete hood"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); ST, RG, RF, BK = (.300, .228, .150), (.330, .290, .230), (.085, .068, .058), (.03, .031, .034); H = 8.2; f, _, lo = c.box4(a0, a1, t0, t1, H, 'pblock', ST, dens=(7, 5, 6, 5), y=y); F, Rr, B, Lf = f; L = F.W; c.wall = ST; fl = c.b['id'] % 2; X = lambda p: L * (p if fl else 1 - p); [q.zone(0, 0, q.W, lo + H, 'dash', RG) for q in (Rr, Lf)]; [q.zone(0, 0, q.W, lo + .5, 'plain', (.17, .145, .115)) for q in (F, B)]
    for j in range(3):
        v = lo + .25 + 2.7 * j; u = X(.13); uw = 2.0; window(c, F, u - 1.0, v, 2.0, 2.15, 'win3', 'live', UP, ST)
        if j: F.box('plain', u - 1.55, u + 1.55, v - .2, v, 0, 1.0, (.36, .35, .32), .5, 'flrtu', dens=6)
        [F.box('metal', u - 1.5, u + 1.5, v + h, v + h + .04, .93, .97, BK, .1, 'fbtu', dens=4) for h in (.08, .98)]; [F.box('metal', x, x + .025, v + .08, v + .98, .935, .96, BK, .1, 'flrb', dens=3, occ=False) for x in np.arange(u - 1.5, u + 1.5, .14)]; [F.box('metal', x - .02, x + .02, v + .08, v + 1.0, 0, .97, BK, .1, 'lrt', dens=3) for x in (u - 1.5, u + 1.5)] if 0 else None
        [window(c, F, X(p) - w / 2, lo + .9 + 2.7 * j, w, 1.25, k, us, UP, ST) for p, w, k, us in ((.37, 1.6, 'win3', 'bed'), (.58, .7, 'win1', 'bath'), (.84, 1.5, 'win3', 'kit')) if not (j == 0 and p == .58)]
    u = X(.66); slabdoor(c, F, u - .55, lo + .12, 1.1, 2.1, (.10, .05, .035), 1, .2, 1); F.box('plain', u - 1.3, u + 1.3, lo + 2.5, lo + 2.68, 0, 1.1, (.36, .35, .32), .5, 'flrtu', dens=6)
    [window(c, B, B.W * p - .7, lo + .9 + 2.7 * j, 1.4, 1.2, 'win2', r.choice(['kit', 'bed', 'bath']), UP, ST) for p in (.14, .38, .62, .86) for j in range(3)]; [window(c, q, q.W * .5 - .3, lo + 1.1 + 2.7 * j, .6, 1.1, 'win1', 'bath', UP, RG) for q in (Rr, Lf) for j in range(3) if c.open(q, q.W * .5, lo + 2)]; fin(f)
    D_ = t1 - t0; roof(c, F, D_, lo + H, D_ * .26, .3, .05, 'tile', RF, vcol=(.06, .055, .05), fasc=True); [gable(c, q, D_ * .26, 'dash', RG) for q in (Lf, Rr)]; gutter(c, B, 0, L, lo + H - .05, .3); chimney(c, F, .5 if fl else L - .5, -D_ / 2, lo + H + D_ * .26 - .8, 2.6, 1.3, .8, 'brick', (.20, .125, .085), 3, along=False); return c
def l_faif(c):
    """the four-storey flats on Faifley Road: red brick bays with their own gables and round-headed top windows, buff stairs set back between them under tiled hoods on green posts, black balconies on the links"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); RB, BF, CR, GB, FR, TE, RF = (.255, .088, .058), (.445, .380, .300), (.545, .525, .465), (.205, .185, .155), (.040, .036, .040), (.020, .200, .185), (.115, .080, .062); H = 11.0; D_ = t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', BF, dens=(7, 5, 4, 5), y=y); F, Rr, B, Lf = f; L = F.W; c.wall = BF; fh = 2.7; n = max(1, round(L / 20.)); U_ = L / n; k = U_ / 20.
    [q.zone(0, lo + 3 * fh + .1, q.W, lo + H, 'harl', CR) for q in f]; [q.zone(0, 0, q.W, lo + .35, 'plain', (.14, .13, .12)) for q in f]; B.zone(0, lo + .35, B.W, lo + fh, 'plain', GB)
    def bay(x, w, arch):
        G = Frame(W, F.P(x, 0, .85)[[0, 2]], F.P(x + w, 0, .85)[[0, 2]], F.P(0, 0, 0)[1], lo + H, 'brick', RB, .4, 7); G.lo = lo; G.zone(0, 0, w, lo + fh - .05, 'rubble2', GB); G.zone(0, lo + 3 * fh + .1, w, lo + H, 'harl', CR); m = w / 2
        window(c, G, .5, lo + .15, .95, 2.05, 'win1', 'live', FR, GB) if arch else None; window(c, G, m - (.1 if arch else .9), lo + .9, 1.9, 1.25, 'win3', 'kit', FR, GB); [window(c, G, m - 1.25, lo + fh * j + .85, 2.5, 1.3, 'win4', 'live', FR, RB) for j in (1, 2)]; [G.box('plain', m - 1.4, m + 1.4, lo + fh * j + .68, lo + fh * j + .83, 0, .08, (.42, .36, .27), .4, 'flrtu', dens=6) for j in (1, 2)]
        if arch: window(c, G, m - .95, lo + 3 * fh + .55, 1.9, 1.35, 'win3', 'bed', FR, CR); A = [(m + .95 * math.cos(t), lo + 3 * fh + 1.9 + .95 * math.sin(t)) for t in np.linspace(0, math.pi, 13)]; W.poly('plain', [G.P(*a, .03) for a in A], (.05, .06, .07), dens=7); ring(c, G, m, lo + 3 * fh + 1.9, .95, 1.15, .07, 'plain', (.42, .36, .27), 14, 0, math.pi, dep=.07); [G.box('trim', m + d - .025, m + d + .025, lo + 3 * fh + 1.9, lo + 3 * fh + 2.75, .03, .05, FR, 0, 'f', dens=4) for d in (-.3, .3)]
        else: [window(c, G, m + d - .45, lo + 3 * fh + .8, .9, 1.2, 'win1', 'bed', FR, CR) for d in (-.75, .75)]
        G.box('plain', -.05, w + .05, lo + 3 * fh, lo + 3 * fh + .2, 0, .14, (.42, .36, .27), .4, 'flrtu', dens=6); G.finish(); [W.poly('brick', z, RB, dirt=.4, dens=5, two=True) for z in ([F.P(u, 0, .85), F.P(u, 0, 0), F.P(u, lo + H, 0), F.P(u, lo + H, .85)] for u in (x, x + w))]; gablet(c, G, w / 2, lo + H - .25, w + .1, 1.9, 'harl', CR, RF, 4.4, 'tile', (.10, .06, .045))
    for i in range(n):
        o = i * U_; X = lambda a: o + a * k; bay(X(.2), 5.3 * k, i % 2 == 0); bay(X(8.9), 5.1 * k, 1)
        s0, s1 = X(5.5), X(8.9); m = (s0 + s1) / 2; [window(c, F, m - .45, lo + fh * j + 1.0, .9, 1.2, 'win1', 'stair', FR, BF) for j in (1, 2, 3)]; slabdoor(c, F, m - .5, lo + .12, 1.0, 2.1, (.26, .03, .025), 1, .2, 1); ring(c, F, m, lo + 3 * fh + 1.2, 1.35, 1.55, .09, 'plain', (.42, .36, .27), 14, 0, math.pi, dep=.09)
        W.poly('tile', up_([F.P(s0 - .1, lo + 2.55, 1.7), F.P(s1 + .1, lo + 2.55, 1.7), F.P(s1 + .1, lo + 3.25, 0), F.P(s0 - .1, lo + 3.25, 0)]), RF, dirt=.5, dens=6, two=True); [W.cyl('trim', F.P(u, lo - .1, 1.5), F.P(u, lo + 2.55, 1.5), .10 * S, .10 * S, TE, 8, dens=5) for u in (s0 + .35, s1 - .35)]
        l0, l1 = X(14.0), X(20.)                                               # the link with its balconies
        for p in (.28, .72):
            u = l0 + (l1 - l0) * p; window(c, F, u - .75, lo + .2, 1.5, 2.0, 'win2', 'live', FR, BF)
            for j in (1, 2, 3):
                v = lo + fh * j + .25; window(c, F, u - .7, v, 1.4, 2.0, 'win2', 'live', FR, CR if j == 3 else BF); F.box('plain', u - 1.05, u + 1.05, v - .14, v, 0, .55, (.20, .19, .18), .4, 'flrtu', dens=5); [F.box('metal', u - 1.05, u + 1.05, v + h, v + h + .05, .48, .53, FR, .1, 'fbtu', dens=4) for h in (.1, .95)]; [F.box('metal', x, x + .03, v + .1, v + .95, .49, .52, FR, .1, 'flrb', dens=3, occ=False) for x in np.arange(u - 1.05, u + 1.05, .15)]
        F.box('brick', l0, l1, lo + 3 * fh - .1, lo + 3 * fh + .12, 0, .05, RB, .3, 'flrtu', dens=6)
        [window(c, B, X(a) - .8, lo + fh * j + .9, 1.6, 1.25, 'win3', r.choice(['kit', 'bed', 'bath']), FR, GB if not j else CR if j == 3 else BF) for a in (2, 5.2, 9, 12, 15.5, 18.4) for j in range(4)]
    [window(c, q, q.W * .5 - .5, lo + fh * j + .95, 1.0, 1.2, 'win1', 'bath', FR, BF) for q in (Rr, Lf) for j in range(4)]; fin(f); roof(c, F, D_, lo + H, D_ * .22, .35, .1, 'tile', RF, vcol=(.10, .06, .045), fasc=True); [gable(c, q, D_ * .22, 'harl', CR) for q in (Lf, Rr)]; gutter(c, B, 0, L, lo + H - .05, .35); return c
def l_wterr(c):
    """white harled terraces by Waulking Mill Road, brown roofs with solar panels along some of them"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); WH, RF = (.665, .665, .645), (.120, .098, .080); H = 5.3; D_ = t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WH, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; L = F.W; n = max(1, round(L / 7.2)); w = L / n; c.wall = WH; [q.zone(0, 0, q.W, lo + .25, 'plain', (.20, .19, .18)) for q in f]; c.splits = [(a0 + i * w, a0 + (i + 1) * w) for i in range(n)] if hasattr(c, 'splits') else None
    for i in range(n):
        X = (lambda p: (i + p) * w) if i % 2 == 0 else (lambda p: (i + 1 - p) * w); window(c, F, X(.66) - .95, lo + .95, 1.9, 1.25, 'win3', 'live', UP, WH); window(c, F, X(.70) - .8, lo + 3.35, 1.6, 1.15, 'win3', 'bed', UP, WH); window(c, F, X(.24) - .5, lo + 3.35, 1.0, 1.15, 'win2', 'bed', UP, WH); door(c, F, X(.22) - .48, lo + .15, .95, 2.05, r.choice([UP, (.05, .07, .13), (.16, .03, .03)])); W.poly('tile', up_([F.P(X(.22) - .9, lo + 2.45, .9), F.P(X(.22) + .9, lo + 2.45, .9), F.P(X(.22) + .9, lo + 2.85, 0), F.P(X(.22) - .9, lo + 2.85, 0)]), (.28, .10, .06), dirt=.4, dens=6, two=True); [window(c, B, X(p) - .6, lo + v, 1.2, 1.15, 'win2', 'kit', UP) for p in (.3, .72) for v in (1.0, 3.4)]; pipe(c, F, i * w + .1, lo, lo + H - .1)
    [window(c, q, q.W * .5 - .35, lo + 3.4, .7, 1.0, 'win1', 'bath', UP, WH) for q in (Rr, Lf) if c.open(q, q.W * .5, lo + 3.6)]; fin(f); rs = D_ * .36; roof(c, F, D_, lo + H, rs, .28, .06, 'tile', RF, vcol=(.16, .075, .05), fasc=True); [gable(c, q, rs, 'harl', WH) for q in (Lf, Rr)]; gutter(c, B, 0, L, lo + H - .05, .28)
    for i in range(n + 1): (0 < i < n or n == 1) and chimney(c, F, min(max(i * w, .4), L - .4), -D_ / 2, lo + H + rs - .8, 1.6, 1.0, .7, 'harl', (.50, .47, .40), 2, along=True)
    if c.b['id'] in (1388054751, 1388054757):
        sl = rs / (D_ / 2)
        for i in range(n): a, b = i * w + .9, (i + 1) * w - .9; z = lambda u, d: F.P(u, lo + H + d * sl + .09, -d); W.poly('metal', up_([z(a, .55), z(b, .55), z(b, D_ / 2 - .6), z(a, D_ / 2 - .6)]), (.016, .022, .050), dirt=.05, dens=6); [W.poly('trim', up_([z(u - .02, .55) + Y * .01, z(u + .02, .55) + Y * .01, z(u + .02, D_ / 2 - .6) + Y * .01, z(u - .02, D_ / 2 - .6) + Y * .01]), (.22, .23, .25), dens=4) for u in np.linspace(a, b, max(3, int((b - a) / 1.0) + 1))]
    return c
def l_kgrey(c):
    """the long grey flats at the top of Clarence Drive: three floors of grey roughcast over a strip of buff brick, buff panels where the stairs are, brown tiled roofs, a little tower with its own pointed roof at each end"""
    W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); GR, BF, RF, lo = (.395, .395, .385), (.400, .300, .190), (.125, .098, .080), 1.1; H = 8.1
    def rng(a0, a1, t0, t1, al, hips=(0, 0)):
        f, _, lo = c.box4(a0, a1, t0, t1, H, 'dash', GR, dens=(6, 6, 6, 6), y=y); c.wall = GR
        for q in f:
            q.zone(0, 0, q.W, lo + .9, 'brick', BF); lng = q.W > 11; k = max(1, round(q.W / 2.75)); sp = q.W / k
            for i in range(k):
                u = (i + .5) * sp; st = lng and i % 7 == 3
                if not c.open(q, u, lo + 1, .5): continue
                if st: q.zone(u - sp / 2 + .1, 0, u + sp / 2 - .1, lo + H, 'brick', BF)
                for j in range(3):
                    if st and j == 0: slabdoor(c, q, u - .5, lo + .1, 1.0, 2.1, (.05, .07, .12), 1, .2, 1); q.box('trim', u - .9, u + .9, lo + 2.4, lo + 2.52, 0, .8, UP, .2, 'flrtu', dens=5); continue
                    [window(c, q, u + d - .28, lo + .95 + 2.65 * j, .56, 1.2, 'win1', 'stair', UP, BF) for d in (-.45, .45)] if st else window(c, q, u - (.62 if i % 3 else .4), lo + .95 + 2.65 * j, 1.24 if i % 3 else .8, 1.15, 'win2' if i % 3 else 'win1', r.choice(['live', 'bed', 'kit', 'bath']), UP, GR)
            lng and [pipe(c, q, x, lo, lo + H - .1, UP) for x in np.arange(sp * 2, q.W - 1, sp * 7)]
        fin(f); w = min(a1 - a0, t1 - t0); rs = w * .29; q = f[0] if al == 's' else f[3]; roof(c, q, w, lo + H, rs, .35, .1, 'tile', RF, hip=tuple(w * .45 if h else 0 for h in hips), vcol=UP, fasc=True); O = f[2] if al == 's' else f[1]; gutter(c, O, 0, O.W, lo + H - .05, .35); E_ = (f[3], f[1]) if al == 's' else (f[2], f[0]); [gable(c, z, rs, 'dash', GR) for z, h in zip(E_, hips) if not h]; return f
    rng(-23.9, 24., 4.0, 15.3, 's', (1, 1)); rng(-24., -11.2, -15.7, 4.0, 't', (1, 0)); rng(13., 23.9, .5, 4.0, 's', (1, 1))
    for a, t in ((-22.3, 13.9), (22.4, 13.9)):
        f, _, l_ = c.box4(a - 2.3, a + 2.3, t - 2.3, t + 2.3, H + .5, 'dash', GR, dens=(6, 6, 6, 6), y=y); [q.zone(0, 0, q.W, l_ + .9, 'brick', BF) for q in f]; [window(c, q, q.W / 2 - .6, l_ + .95 + 2.65 * j, 1.2, 1.15, 'win2', 'live', UP, GR) for q in f for j in range(3)]; fin(f); hip8(c, [q.P(0, 0, 0)[[0, 2]] for q in f], f[0].P(0, 0, 0)[1] + (l_ + H + .5) * S, 1.5, RF, .35, 'tile', UP)
    return c
def l_step3(c):
    """the two-storey flats by the lawn: grey-buff roughcast, three lengths stepping down the hill, each with its own brown roof, doors set back between them"""
    W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); BF, RF, lo = (.375, .325, .260), (.165, .085, .060), 1.1; a0, a1, t0, t1 = bbox(c); L = a1 - a0
    for i in range(3):
        b0, b1 = a0 + L * i / 3, a0 + L * (i + 1) / 3; H = 5.9 - .45 * i; f, _, lo = c.box4(b0, b1, -2.9, t1, H, 'dash', V(BF, r, .03), dens=(7, 5, 6, 5), y=y); c.wall = BF; [q.zone(0, 0, q.W, lo + .5 - .1 * i, 'plain', (.22, .19, .16)) for q in f]; v0 = lo + .95 - .15 * i
        for q in (f[0], f[2]):
            w = q.W; [window(c, q, w * p - ww / 2, v0 + 2.6 * j, ww, h, k_, u, UP, BF) for j in (0, 1) for p, ww, h, k_, u in ((.18, 1.7, 1.25, 'win3', 'live'), (.48, .6, .9, 'win1', 'bath'), (.74, 1.5, 1.25, 'win2', 'bed'))]; q is f[2] and (slabdoor(c, q, w * .90 - .45, lo + .1, .9, 2.05, (.05, .08, .15), 1, .15, 0), q.box('plain', w * .90 - .8, w * .90 + .6, lo + 2.3, lo + 2.42, 0, .7, (.34, .32, .29), .4, 'flrtu', dens=5))
        fin(f); rs = 2.1; roof(c, f[0], t1 + 2.9, lo + H, rs, .25, .05, 'tile', V(RF, r, .08), vcol=UP, fasc=True); [gable(c, q, rs, 'dash', BF) for q in (f[1], f[3])]; gutter(c, f[2], 0, f[2].W, lo + H - .05, .25)
    return c
def l_parade(c):
    """the three-storey parade on Kilbowie Road: KeyStore and its neighbours behind a stone front, two floors of purple-brown roughcast above, a plain gable with a big chimney up the hill and a flat-roofed block behind"""
    W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); BN, ST, NV, WT, RF = (.190, .122, .098), (.345, .335, .315), (.020, .030, .100), (.64, .64, .62), (.070, .062, .058); d_ = np.array([.994, -.10]); U0, d0 = c.U, np.array(c.b['d'])
    a0, a1 = -5.5, 24.9; f, _, lo = c.box4(a0, a1, -1.0, 8.9, 8.6, 'dash', BN, dens=(8, 6, 6, 6), y=y); c.wall = BN; F = f[0] if dirF(f[0], (.99, -.16)) > .8 else f[2]; L = F.W; N_right = F.P(L, 0, 0)[2] < F.P(0, 0, 0)[2]; X = (lambda p: L * (1 - p)) if N_right else (lambda p: L * p); g = lo + .1     # p runs from the top of the hill down
    F.zone(0, 0, L, lo + 3.25, 'ashlar', ST); F.box('ashlar', -.1, L + .1, lo + 3.0, lo + 3.3, 0, .30, ST, .5, 'flrtu', dens=7); rg = lambda a, b: (min(X(a), X(b)), max(X(a), X(b)))
    u0, u1 = rg(.03, .19); F.box('trim', u0, u1, lo + 2.25, lo + 3.0, 0, .2, WT, .2, 'flrtu', dens=8); let8(c, F, 'Clydebank Co-op', LSF, (u0 + u1) / 2, lo + 2.48, .36, .2, (.05, .06, .22), 0, 1, maxw=(u1 - u0) * .9)
    u0, u1 = rg(.19, .66); F.box('trim', u0, u1, lo + 2.25, lo + 3.0, 0, .2, NV, .2, 'flrtu', dens=8); let8(c, F, 'KeyStore', LS, (u0 + u1) / 2, lo + 2.45, .46, .2, WT, maxw=3.2)
    for a, b, cl in ((.045, .17, (.10, .05, .03)), (.20, .29, (.10, .22, .05)), (.305, .39, None), (.405, .49, (.30, .16, .05)), (.505, .57, None), (.585, .65, (.05, .10, .25))):
        u0, u1 = rg(a, b); F.box('trim', u0 - .06, u1 + .06, g + .35, g + 2.05, 0, .04, NV, .2, 'flrtu', dens=6) if cl else None
        if cl: F.box('trim', u0, u1, g + .45, g + 1.95, .04, .055, cl, .2, 'f', dens=7); [F.box('trim', u0 + (u1 - u0) * (i + .2) / 3, u0 + (u1 - u0) * (i + .8) / 3, g + .6 + .1 * (i % 2), g + 1.3 + .15 * (i % 2), .055, .06, tuple(min(.6, 2.6 * v + .06) for v in cl), .2, 'f', dens=6) for i in range(3)]
        else: glaze(c, F, u0, g, u1 - u0, 2.1, 2, 'imkt', .75, NV, .3, door=0, lc=COOL)
    u0, u1 = rg(.68, .80); board8(c, F, u0, u1, lo + 2.25, lo + 3.0, (.035, .035, .038), (('HAIR STUDIO', LSF, .5, .36, .32, WT, dict(it=1, max=.86)),)); glaze(c, F, u0 + .2, g + .3, u1 - u0 - .4, 1.8, 3, 'ibarber', .6, (.6, .6, .58), .2, door=1, lc=COOL)
    u0, u1 = rg(.82, .98); board8(c, F, u0, u1, lo + 2.25, lo + 3.0, WT, (('PHARMACY', LS, .5, .34, .36, (.02, .22, .10), dict(max=.8)),)); glaze(c, F, u0 + .2, g + .3, u1 - u0 - .4, 1.8, 3, 'iclass', .6, (.6, .6, .58), .2, door=1, lc=COOL); q = X(.985); [F.box('trim', q - .05, q + .05, lo + 3.3 + a, lo + 3.3 + b, .3 + e, .3 + h, (.03, .45, .14), .1, 'flrtub', dens=6) for a, b, e, h in ((0, .9, .32, .6), (.3, .6, 0, .92))]
    for j in range(2): [window(c, F, X(p) - w / 2, lo + 4.05 + 2.35 * j, w, 1.35, k_, 'live', UP, BN) for p, w, k_ in ((.07, 1.7, 'win3'), (.20, .9, 'win1'), (.31, .8, 'win1'), (.42, 1.0, 'win2'), (.54, .8, 'win1'), (.65, .8, 'win1'), (.76, .9, 'win1'), (.88, .8, 'win1'), (.96, .9, 'win1'))]
    O = f[(f.index(F) + 2) % 4]; [window(c, O, u, lo + 1.2 + 2.6 * j, 1.1, 1.3, 'win2', 'kit', UP, BN) for u in np.arange(1.5, O.W - 2, 3.2) for j in (1, 2) if c.open(O, u + .5, lo + 4)]; fin(f); rs = 2.9; roof(c, F, 9.9, lo + 8.6, rs, .25, .05, 'tile', RF, vcol=(.05, .05, .05), fasc=True); [gable(c, q, rs, 'dash', BN) for q in f if q not in (F, O)]; gutter(c, O, 0, L, lo + 8.55, .25)
    for p in (.015, .34, .67): chimney(c, F, X(p), -4.95, lo + 8.6 + rs - .9, 2.1, 2.3, .9, 'dash', BN, 5, along=False)
    for b0, b1, t0, t1, h in ((-5.0, 25.2, -8.6, -1.0, 3.4), (-5.0, 2.5, -9.2, -3.2, 8.2), (-25., -5.8, -5.8, 9.2, 8.4)) if 0 else ((0, 25.0, -8.3, -1.0, 3.2), (13., 24.6, -8.4, -2.4, 8.0), (-25.0, -6.0, -5.6, 9.2, 8.6)):
        k, _, l2 = c.box4(b0, b1, t0, t1, h, 'dash', BN, dens=(6, 5, 5, 5), y=y); [window(c, q, u, l2 + 1.3 + 2.6 * j, 1.1, 1.3, 'win2', 'kit', UP, BN) for q in k for u in np.arange(1.2, q.W - 1.6, 3.) for j in range(int(h // 2.6)) if c.open(q, u + .5, l2 + 1.5 + 2.6 * j)]; fin(k); flat(c, k, l2 + h - .2, .25, (.28, .26, .24))
    return c
def l_goldps(c):
    """Goldenhill Primary: an egg of pale curved panels for the hall, and three long curved classroom wings with ribbed white roofs, silver timber ends, red and dark panels between tall windows, a grey flat roof in the middle with a three-cornered light"""
    W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); lo = 1.1; WH, PB, TM, RD, DK, RW = (.645, .665, .68), (.47, .54, .60), (.300, .255, .200), (.42, .035, .045), (.060, .066, .075), (.60, .615, .63); pt = lambda p: np.array(c.pt(*p), float); yy = lambda v: y + KH + (v - 0) * S
    def path(P, n):
        P = [np.array(p, float) for p in P]; d = [0]; [d.append(d[-1] + np.linalg.norm(b - a)) for a, b in zip(P, P[1:])]; return [np.array([np.interp(t, d, [p[i] for p in P]) for i in (0, 1)]) for t in np.linspace(0, d[-1], n)]
    def wing(A, B, hA, hB, n=16, glA=True, glB=True):
        """a strip between two curves, walls set in under the roof"""
        A, B = path(A, n), path(B, n); top = lambda p, h: np.array([*pt(p)[:1], yy(h), pt(p)[1]])
        ov = lambda p, q, k: p + (q - p) / np.linalg.norm(q - p) * k
        for i in range(n - 1):
            a, b, p, q = A[i], A[i + 1], B[i], B[i + 1]; W.poly('metal', up_([top(a, hA), top(b, hA), top(q, hB), top(p, hB)]), RW, dirt=.35, dens=6, two=True); W.poly('trim', [top(a, hA), top(b, hA), top(b, hA - .32), top(a, hA - .32)], (.56, .57, .58), dens=6, two=True); W.poly('trim', [top(p, hB), top(q, hB), top(q, hB - .32), top(p, hB - .32)], (.56, .57, .58), dens=6, two=True); W.poly('trim', [top(a, hA - .32), top(b, hA - .32), top(q, hB - .32), top(p, hB - .32)], (.45, .46, .47), dens=4, two=True)
            for t in np.linspace(0, 1, 4)[:-1]: s0, s1 = a + (b - a) * t, p + (q - p) * t; W.cyl('metal', tuple(top(s0, hA + .03)), tuple(top(s1, hB + .03)), .035 * S, .035 * S, (.50, .515, .53), 4, dens=3)
            for E0, E1, O0, O1, h, gl in ((a, b, p, q, hA, glA), (q, p, b, a, hB, glB)):
                w0, w1 = pt(ov(E0, O0, .9)), pt(ov(E1, O1, .9)); F = Frame(W, w0, w1, y + KH - lo * S, h - .32 + lo, 'plain', WH, .3, 6); m = (w0 + w1) / 2; inn = (pt(O0) + pt(O1)) / 2
                if F.N[[0, 2]] @ (inn - m) > 0: F = Frame(W, w1, w0, y + KH - lo * S, h - .32 + lo, 'plain', WH, .3, 6)
                F.lo = lo
                if gl and F.W > 1.2:
                    F.zone(0, 0, F.W, lo + h - .32, 'trim', DK); k = max(1, round(F.W / 1.5)); sp = F.W / k
                    for j in range(k):
                        if (i * k + j) % 4 == 1: F.box('trim', j * sp + .05, (j + 1) * sp - .05, lo + .1, lo + h - .5, 0, .05, RD if (i + j) % 3 else (.50, .51, .52), .15, 'flrtu', dens=6)
                        else: glaze(c, F, j * sp + .06, lo + .35, sp - .12, min(2.3, h - 1.1), 1, 'iclass', .5, (.10, .105, .11), .08, lc=COOL)
                F.finish()
        for e, k_ in ((0, 1), (n - 1, -1)):                                    # the boarded ends
            p, q = ov(A[e], B[e], .1), ov(B[e], A[e], .1); nx = A[e] + (A[e + k_] - A[e]) * 0; F = Frame(W, pt(p), pt(q), y + KH - lo * S, min(hA, hB) - .32 + lo, 'clad', TM, .5, 7); m = (pt(p) + pt(q)) / 2; inn = (pt(A[e + k_]) + pt(B[e + k_])) / 2
            if F.N[[0, 2]] @ (inn - m) > 0: F = Frame(W, pt(q), pt(p), y + KH - lo * S, min(hA, hB) - .32 + lo, 'clad', TM, .5, 7)
            F.lo = lo; [F.box('clad', u - .05, u + .05, 0, F.H, 0, .05, tuple(v * r.uniform(.75, 1.2) for v in TM), .5, 'flr', dens=5, occ=False) for u in np.arange(.2, F.W, .36)]; F.finish(); ha, hb = (hA, hB); z = [pt(p), pt(q)]; W.poly('clad', [np.array([z[0][0], yy(min(hA, hB) - .33), z[0][1]]), np.array([z[1][0], yy(min(hA, hB) - .33), z[1][1]]), np.array([z[1][0], yy(hB - .32), z[1][1]]), np.array([z[0][0], yy(hA - .32), z[0][1]])], TM, dirt=.5, dens=6, two=True)
    off_ = lambda P, k: [np.array(p) + k * (lambda d: np.array([-d[1], d[0]]) / np.linalg.norm(d))(np.array(P[min(i + 1, len(P) - 1)], float) - np.array(P[max(i - 1, 0)], float)) for i, p in enumerate(P)]
    E0 = [(36.6, 31.2), (32.4, 27.1), (28.7, 22.2), (25.8, 17.), (23.1, 9.7), (22.1, 5.7), (21.5, -.4), (21.7, -6.3), (22.9, -12.8), (25., -19.1), (28.1, -24.9), (32., -30.3), (36.6, -35.)]; E1 = off_(E0, 8.6); E1 = E1 if E1[6][0] < 21 else off_(E0, -8.6); E1[0], E1[-1] = np.array([30.8, 37.7]), np.array([31.4, -41.6])
    N0 = [(13.5, -44.2), (11.6, -37.6), (8.8, -31.9), (5.2, -26.5), (.8, -21.9), (-4.2, -17.8), (-9.8, -14.6), (-15.9, -12.3), (-22.2, -10.9), (-28.7, -10.5), (-35.2, -11.1)]; N1 = off_(N0, 8.8); N1 = N1 if N1[5][1] > N0[5][1] else off_(N0, -8.8); N1[0], N1[-1] = np.array([22.2, -41.6]), np.array([-36.6, -2.4])
    S0 = [(-34.1, 12.8), (-22., 10.2), (-10.5, 7.8), (-5.8, 8.1), (-2.3, 9.7), (-.1, 11.6)]; S1 = [(-36., 4.2), (-24., 1.7), (-11.4, -.9), (-3.6, -.6), (2.8, 2.2), (6.4, 5.6)]
    C = [(-10, -6.0), (0, -12), (9, -20), (16, -24), (16.5, -10), (13.5, 0), (15., 9), (17, 15.2), (5, 16), (2.5, 8), (-3, 1.5), (-10, .5)]; prism8(c, [pt(p) for p in C], 3.9, 'plain', (.40, .41, .42), ('felt', (.42, .43, .44)), y, 4) if 1 else 0
    wing(E0, E1, 5.2, 4.3, 18); wing(N0, N1, 5.2, 4.2, 16); wing(S0, S1, 5.0, 4.2, 10)
    T = [pt(p) for p in ((5.5, -9.5), (12.2, -11.0), (10.2, -4.2))]; t_ = prism8(c, T, 5.2, 'plain', (.62, .63, .64), ('felt', (.30, .31, .32)), y, 5); fin(t_)
    # the hall
    O = [(2.3, 18.9), (.1, 21.6), (-1.1, 25.), (-1.5, 29.5), (-1.3, 34.2), (-.6, 38.9), (.6, 41.), (2.6, 42.5), (6.4, 44.), (10.9, 44.2), (13.6, 43.7), (16.3, 42.6), (19.8, 40.), (22.0, 37.0), (23.4, 33.0), (23.5, 29.), (22.6, 25.), (20.8, 21.2), (18.0, 18.2), (14.2, 16.4), (10., 15.9), (5.8, 16.8), (2.3, 18.9)]; n = 44; Q = path(O, n + 1)[:-1]; HO = 8.4; g = prism8(c, [pt(p) for p in Q], HO, 'plain', WH, ('felt', (.55, .56, .57)), y, 7)
    for i, q in enumerate(g):
        [q.box('trim', -.01, q.W + .01, lo + v, lo + v + .03, 0, .012, (.48, .52, .55), .1, 'f', dens=4, occ=False) for v in np.arange(.9, HO, .95)]
        for j, v in enumerate((1.0, 2.9, 4.8, 6.7)):
            if (i + j * 5) % 11 < 7: q.box('trim', 0, q.W, lo + v, lo + v + .42, 0, .02, PB, .1, 'f', dens=6)
        if i % 11 == 4: q.box('trim', .1, q.W - .1, lo + 5.9, lo + 6.5, .012, .03, (.05, .06, .07), .1, 'f', dens=6)
        q.zone(0, 0, q.W, lo + .25, 'plain', (.25, .25, .25)); q.box('trim', -.03, q.W + .03, lo + HO - .1, lo + HO + .15, -.35, .05, (.66, .67, .68), .2, 'flrtub', dens=6)
    fin(g)
    for a, t in ((9., 24.5), (9.5, 30.), (15.5, 24.5), (16., 30.5)):           # the wind scoops on its roof
        p = pt((a, t)); W.cyl('trim', (p[0], yy(HO), p[1]), (p[0], yy(HO + 1.1), p[1]), .5 * S, .5 * S, (.62, .63, .64), 4, dens=5, cap=True); W.cyl('trim', (p[0], yy(HO + 1.1), p[1]), (p[0] + .5, yy(HO + 2.0), p[1] - .3), .5 * S, .42 * S, (.62, .63, .64), 4, dens=5, cap=True)
    X_ = [pt(p) for p in ((29.8, 13.3), (28.1, 8.3), (21.5, 10.5), (23.2, 15.5))]; yt = yy(5.9); W.poly('trim', up_([np.array([p[0], yt, p[1]]) for p in X_]), (.64, .65, .66), dens=6, two=True); W.poly('trim', up_([np.array([p[0], yt - .5 * S, p[1]]) for p in X_]), (.50, .51, .52), dens=5, two=True); [W.poly('trim', [np.array([p[0], yt, p[1]]), np.array([q[0], yt, q[1]]), np.array([q[0], yt - .5 * S, q[1]]), np.array([p[0], yt - .5 * S, p[1]])], (.64, .65, .66), dens=6, two=True) for p, q in zip(X_, X_[1:] + X_[:1])]; [W.cyl('trim', (p[0], yy(-1), p[1]), (p[0], yt, p[1]), .09 * S, .09 * S, (.55, .56, .57), 8, dens=5) for p in (X_[0] + (X_[2] - X_[0]) * .1, X_[1] + (X_[3] - X_[1]) * .1)]
    P_ = [pt(p) for p in ((29.0, 35.4), (26.6, 33.0), (23.0, 35.6), (25.5, 38.0))]; k = prism8(c, P_, 3.6, 'trim', (.52, .60, .66), ('felt', (.45, .46, .47)), y, 6); [q.W > 2 and glaze(c, q, .25, lo + .1, q.W - .5, 2.6, 3, 'iclass', .5, (.60, .61, .62), .1, lc=COOL) for q in k]; fin(k); return c
def l_gyard(c):
    """the dark boarded service yard beside the hall"""
    y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); DK = (.075, .078, .088); P = [np.array(p) for p in list(c.b['poly'].exterior.coords)[:-1]]; f = prism8(c, P, 3.0, 'clad', DK, ('felt', (.42, .42, .41)), y, 5); fin(f); return c
def l_radwhite(c):
    P0 = globals()['P5']; globals()['P5'] = lambda *a: [(.655, .655, .64)] * max(3, len(a)) if len(a) > 2 else P0(*a)
    try: return l_radnor(c)
    finally: globals()['P5'] = P0
LANDM[1368102129] = l_spar9; LANDM[180152603] = l_eunan; LANDM[1383293555] = l_dvh; LANDM[1334603279] = l_goldps; LANDM[1334603278] = l_gyard; LANDM[1368176029] = l_kgrey; LANDM[1368175937] = l_step3; LANDM[1222020925] = l_parade; LANDM[1368175942] = l_radwhite
for _i in range(1383293550, 1383293555): LANDM[_i] = l_newterr
for _i in range(1383293526, 1383293530): LANDM[_i] = l_newfl
for _i in (1387393424, 1387393425): LANDM[_i] = l_faif
for _i in (1388054751, 1388054757, 1388054758): LANDM[_i] = l_wterr

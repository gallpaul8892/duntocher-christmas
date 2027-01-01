# ================================================= the pictures of 1 January: John Knox Street, Dunedin Terrace, St Andrews Way, North Douglas Street (exec'd after cbpaul2.py)
CBR, BKP, RBK, BUFB, PLYW = (.445, .375, .275), (.024, .025, .028), (.135, .073, .060), (.150, .118, .092), (.135, .108, .086)
def pipe_(c, F, u, v0, v1, col=(.03, .03, .033), r=.055): c.w.cyl('trim', F.P(u, v0, .09), F.P(u, v1, .09), r * S, r * S, col, 6, dens=4)
@landm(895577062)
def l_knox(c):
    """the long brick works on John Knox Street, its windows bricked up, and the tall painted block on the corner that's now the Champion Centre"""
    W = c.w; r = random.Random(62); lo = 1.1; A, B, D_, E_ = (np.array(p) for p in ((955.1, 2189.4), (1024.6, 2251.8), (1045.8, 2228.2), (976.2, 2165.8))); e = (B - A) / np.linalg.norm(B - A); n = np.array([e[1], -e[0]]); L = np.linalg.norm(B - A); TL = 20. * S; y = min(q[2] for q in c.b['seg']); y = float(np.median([hgt.h1(*(A + e * t - n * 1.2)) for t in np.linspace(3, L - 3, 12)])); M0, M1 = A + e * (L - TL), E_ + e * (L - TL); H1, H2 = 5.15, 11.4; yt = float(hgt.h1(*(B - n * 1.2)))
    # the long low part: brown brick, buff brick where the windows were, boarded doorways
    F = wf(c, A, M0, -n, H1, 'brick', RBK, y, 5); N_ = F.W; fl = np.linalg.norm(F.P(0, 0, 0)[[0, 2]] - A) > 1; X = lambda u, w=0: N_ - u - w if fl else u      # u from the north-west end
    def block(u, w, v, h, col, mat='brick', d=-.06): F.zone(X(u, w), lo + v, X(u, w) + w, lo + v + h, mat, col); F.box('plain', X(u, w) - .1, X(u, w) + w + .1, lo + v - .12, lo + v, 0, .09, (.27, .255, .225), .5, 'flrtu', dens=5)
    block(2.2, 3.4, .1, 3.7, PLYW, 'trim'); block(6.6, 1.9, .1, 3.3, PLYW, 'trim'); block(9.4, 7.6, .1, 4.1, BUFB); F.box('metal', X(13.6, 2.2), X(13.6, 2.2) + 2.2, lo + 2.9, lo + 3.9, 0, .05, (.10, .105, .11), .4, 'flrtu', dens=6); u = 20.
    while u < N_ - 22:
        if r.random() < .16: block(u, 1.9, .1, 2.7, PLYW, 'trim'); u += 4.4
        else: block(u, 2.5, 1.25, 1.95, V(BUFB, r, .05)); u += 4.5
    block(N_ - 20.5, 4.4, .5, 3.1, V(BUFB, r, .04)); u = N_ - 13.5; F.zone(X(u, 2.6), 0, X(u, 2.6) + 2.6, lo + 2.7, 'trim', (.035, .036, .04)); F.box('trim', X(u - .2, 3.0), X(u - .2, 3.0) + 3.0, lo + 2.7, lo + 2.85, 0, .3, (.05, .052, .056), .3, 'flrtu', dens=6); [(F.box('trim', X(a, 2.7), X(a, 2.7) + 2.7, lo + 3.1, lo + 4.1, 0, .10, tuple(SG4[nm][5]), .2, 'flrtu', dens=7), sign3(c, F, nm, X(a, 2.7), lo + 3.1, 2.7, 1.0, .105, .5)) for nm, a in (('teamsp', u - 1.5), ('laserc', u + 1.5))]; block(N_ - 9.2, 3.0, .6, 2.9, V(BUFB, r, .04)); block(N_ - 4.8, 3.2, .6, 2.9, V(BUFB, r, .04))
    for q in np.arange(18.5, N_ - 2, 22.): pipe_(c, F, X(q), lo, lo + H1 - .3)
    F.box('trim', -.04, N_ + .04, lo + H1 - .07, lo + H1 + .08, -.3, .08, (.36, .37, .36), .4, 'flrtu', dens=5); R_ = wf(c, E_, M1, n, H1, 'brick', RBK, y, 3); G = wf(c, A, E_, -e, H1, 'brick', RBK, y, 4); fin((F, R_, G)); k = 2; wd = np.linalg.norm(E_ - A) / k
    for i in range(k):                                                          # two shallow ridges of roof behind the parapet
        a0, a1 = A + n * wd * i, A + n * wd * (i + 1); q = lambda p, t, v: ((p + e * t)[0], y + KH + v * S, (p + e * t)[1]); m_ = (a0 + a1) / 2; Lr = L - TL
        for p0, p1, v0, v1 in ((a0, m_, H1 - .25, 6.7), (m_, a1, 6.7, H1 - .25)): z = [q(p0, 0, v0), q(p0, Lr, v0), q(p1, Lr, v1), q(p1, 0, v1)]; W.poly('metal', z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1], (.20, .205, .21), dirt=.6, dens=2); z = [q(p0, 8, v0 * .6 + v1 * .4 + .04), q(p0, Lr - 8, v0 * .6 + v1 * .4 + .04)]
        for t, sg in ((0, -1),): g3 = [q(a0, t, H1 - .3), q(a1, t, H1 - .3), q(m_, t, 6.7)]; nv = np.cross(np.subtract(g3[1], g3[0]), np.subtract(g3[2], g3[0])); W.poly('brick', g3 if (nv[[0, 2]] @ e) * sg > 0 else g3[::-1], RBK, dens=4)
    # the corner block: black to above the door, cream paint over old brick, boarded panels high up
    FW = wf(c, M0, B, -n, H2, 'brick', CBR, yt, 7); FS = wf(c, B, D_, e, H2, 'brick', CBR, yt, 6); BN = wf(c, D_, M1, n, H2, 'brick', CBR, yt, 4); BW_ = wf(c, M1, M0, -e, H2, 'brick', CBR, yt, 4); Lw = FW.W; f1 = np.linalg.norm(FW.P(0, 0, 0)[[0, 2]] - M0) > 1; Xw = lambda u, w=0: Lw - u - w if f1 else u
    FW.zone(0, 0, Lw, lo + 5.9, 'brick', BKP); FW.zone(Xw(3.0, 15.4), lo + 5.9, Xw(3.0, 15.4) + 15.4, lo + 8.05, 'plain', (.37, .325, .25)); FW.box('plain', Xw(2.9, 15.7), Xw(2.9, 15.7) + 15.7, lo + 8.05, lo + 8.2, 0, .07, (.30, .26, .20), .6, 'flrtu', dens=5)
    for a in (3.3, 7.6, 12.3): FW.box('trim', Xw(a, 3.95), Xw(a, 3.95) + 3.95, lo + 5.95, lo + 7.85, 0, .04, (.47, .475, .47), .3, 'flrtu', dens=6); [FW.box('trim', Xw(a, 3.95), Xw(a, 3.95) + 3.95, lo + v - .012, lo + v + .012, .04, .05, (.33, .335, .33), .3, 'f', dens=5) for v in np.arange(6.25, 7.8, .31)]
    FW.zone(Xw(18.7, 1.15), lo + 5.8, Xw(18.7, 1.15) + 1.15, lo + 6.85, 'brick', (.15, .065, .045)); dx = Xw(13.1, 2.3); FW.zone(dx, 0, dx + 2.3, lo + 2.75, 'trim', (.012, .012, .014)); glaze(c, FW, dx + .25, lo + .55, 1.8, 2.1, 2, 'inight', .6, (.03, .03, .033), .15, door=0, lc=WRM, mul=.06); [FW.box('plain', dx - 1.3, dx + 3.6, lo + .18 * k_, lo + .18 * (k_ + 1), 0, 1.15 - .3 * k_, (.17, .175, .18), .4, 'flrt', dens=6) for k_ in range(3)]; FW.box('trim', dx - 1.4, dx + 3.7, lo + 2.85, lo + 2.98, 0, .45, (.03, .03, .033), .3, 'flrtu', dens=6)
    FW.box('trim', Xw(10.5, 6.2), Xw(10.5, 6.2) + 6.2, lo + 3.1, lo + 4.6, 0, .14, (.018, .019, .021), .2, 'flrtu', dens=8); sign3(c, FW, 'champ', Xw(11.5, 4.1), lo + 3.1, 4.1, 1.5, .145, .7); [shutterb(c, FW, Xw(a, .75), lo + 1.5, .75, 1.7, (.30, .31, .32)) for a in (6.0, 9.2)]; pipe_(c, FW, Xw(3.3), lo + 3.6, lo + 5.9, (.02, .02, .022), .07); pipe_(c, FW, Xw(18.5), lo + 2.6, lo + 5.8, (.02, .02, .022), .07); FW.box('trim', Xw(19.1, .5), Xw(19.1, .5) + .5, lo + 2.9, lo + 3.25, 0, .14, (.5, .5, .5), .3, 'flrtu', dens=5)
    Ls = FS.W; f2 = np.linalg.norm(FS.P(0, 0, 0)[[0, 2]] - B) > 1; Xs = lambda u, w=0: Ls - u - w if f2 else u; FS.zone(Xs(0, 11), 0, Xs(0, 11) + 11, lo + 4.9, 'brick', BKP); FS.zone(Xs(0, .9), lo + 4.9, Xs(0, .9) + .9, lo + 6.2, 'brick', BKP); [shutterb(c, FS, Xs(a, 1.0), lo + 1.3, 1.0, 1.7, (.34, .35, .36)) for a in (4.2, 8.2)]; [pipe_(c, FS, Xs(a), lo, lo + H2 - .2, (.022, .022, .024), .075) for a in (11.3, 14.2, 17.0)]
    for a, w, v, h in ((6.5, 2.2, 6.6, 2.1), (12.0, 1.7, 6.6, 2.0), (15.0, 1.5, 6.6, 2.0), (18.2, 11.5, 6.2, 2.5), (20.0, 3.2, 1.0, 2.6), (25., 2.4, 1.0, 2.4), (31., 1.6, .1, 2.6), (34.5, 3., 6.4, 2.2)): w + a < Ls and (FS.zone(Xs(a, w), lo + v, Xs(a, w) + w, lo + v + h, 'plain', V((.44, .40, .34), r, .05)), FS.box('plain', Xs(a, w) - .12, Xs(a, w) + w + .12, lo + v - .14, lo + v, 0, .10, (.36, .33, .28), .6, 'flrtu', dens=5))
    for q in (FW, FS, BN, BW_): q.box('trim', -.05, q.W + .05, lo + H2 - .1, lo + H2 + .14, -.3, .12, (.46, .50, .47), .4, 'flrtu', dens=5)
    fin((FW, FS, BN, BW_)); slabroof(c, [M0, B, D_, M1], H2 - .25, yt); NIGHT and (W.pts.append((FW.P(dx + 1.1, lo + 2.6, .9), (1, .86, .62), 1.5)), W.pts.append((F.P(X(N_ - 12.2), lo + 3.1, 1.0), COOL, 1.3))); c.doors.append((FW.P(dx + 1.1, 0, 0)[[0, 2]], FW.N[[0, 2]].copy(), True)); W.solids.append([list(map(float, p)) for p in (A, B, D_, E_)]); return c
def wings(c):
    """the parts of a cranked or crossed plan, biggest first: (s0, s1, t0, t1) in metres along the building's own axes"""
    return sorted(c.R, key=lambda q: -(q[1] - q[0]) * (q[3] - q[2]))
def dish9(c, F, u, v, r=.34, col=(.10, .10, .105)):
    """a satellite dish on its bracket"""
    if not c.open(F, u, v): return
    a, b = F.P(u, v, .02), F.P(u + .08, v + .05, .42); c.w.cyl('metal', a, F.P(u, v, .30), .02 * S, .02 * S, (.2, .2, .21), 4, dens=4); c.w.cyl('trim', F.P(u, v, .30), b, r * .35 * S, r * S, col, 10, dens=4)
def aerial9(c, p, h=1.9, r=None):
    """a television aerial on a pole"""
    W = c.w; a = np.asarray(p, float); t = (r or c.r).random() * 3.; u = np.array([math.cos(t), 0, math.sin(t)]); v = np.array([-u[2], 0, u[0]]); GA = (.13, .13, .135); W.cyl('metal', a, a + Y * h * S, .022 * S, .018 * S, GA, 4, dens=3); q = a + Y * (h - .08) * S; W.cyl('metal', q - u * .25 * S, q + u * .95 * S, .016 * S, .016 * S, GA, 4, dens=3); [W.cyl('metal', q + u * x * S - v * w * S, q + u * x * S + v * w * S, .012 * S, .012 * S, GA, 3, dens=3) for x, w in ((-.2, .34), (.05, .28), (.3, .25), (.55, .22), (.85, .20))]
def l_whiteflats(c):
    """four storeys of white roughcast, four gabled ranges set round the stair like the sails of a windmill, shallow brown roofs, little square windows"""
    W = c.w; r = c.r; WHR = (.68, .615, .55); y = min(q[2] for q in c.b['seg']); E = 11.0; lo = 1.1; RT = (.090, .070, .056); R = wings(c); a0, a1, t0, t1 = R[0]; ext = [q for q in R[1:] if q[0] >= a1 - .4 or q[1] <= a0 + .4]; wg = [q for q in R[1:] if q not in ext]; tm = float(np.mean([q[3] if q[2] < (t0 + t1) / 2 - 2 else q[2] for q in ext])) if ext else (t0 + t1) / 2; G4 = []
    for lw in (1, 0):
        z = next((q for q in ext if ((q[2] + q[3]) / 2 < tm) == bool(lw)), R[0]); G4.append((min(a0, z[0]), max(a1, z[1]), t0 if lw else tm, tm if lw else t1, 's'))
    for q in wg: G4.append((q[0], q[1], *((q[2], t0) if q[3] < t0 + 1 else (t1, q[3])), 't'))
    done = [0]
    for i, (p0, p1, q0, q1, ax) in enumerate(G4):
        f, _, lo = c.box4(p0, p1, q0, q1, E, 'dash', WHR, dens=(6, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = WHR; al = ax == 's'; span = (q1 - q0) if al else (p1 - p0)
        for k_, G in enumerate(f):
            G.zone(0, 0, G.W, lo + .62, 'pblock', (.15, .125, .10)); end = (G in (Rr, Lf)) == al; free = [x for x in np.arange(.5, G.W, .5) if c.open(G, x, 3.)]
            if len(free) < 4: continue
            u0, u1 = free[0] - .5, free[-1] + .5; n = u1 - u0; near = u0 < .6; X = lambda x: u0 + x if near else u1 - x      # counted from the free corner
            if n < 3: continue
            if end: cols = [(n * .40, .85, 1.15)]
            elif n > 9: cols = [(3.3, 1.0, 1.55), (7.6, .75, .95), (10.3, .85, 1.3), (13.2, 1.1, 1.3)]
            else: cols = [(n * .33, 1.75, 1.35), (n * .78, .8, 1.1)]
            for s_ in range(4):
                v = lo + 1.0 + 2.68 * s_
                for x, w_, h_ in cols:
                    x = X(x)
                    if x - w_ / 2 > .15 and x + w_ / 2 < G.W - .15 and c.open(G, x, v + .5, .6): window(c, G, x - w_ / 2, v + 1.4 - h_, w_, h_, 'win2' if w_ > 1.3 else 'win1', r.choice(['live', 'bed', 'kit']), UP); G.box('plain', x - w_ / 2 - .12, x + w_ / 2 + .12, v + 1.28 - h_, v + 1.4 - h_, 0, .10, (.62, .59, .55), .3, 'flrtu', dens=6)
            not end and c.open(G, X(.22), 3) and pipe_(c, G, X(.22), lo, lo + E - .2)
            for x, v in (((n * .40 + .75, 4.9), (n * .40 - .7, 7.9)) if end else ((1.2, 9.4), (1.5, 3.6)) if n < 9 else ()): r.random() < .7 and dish9(c, G, X(x), lo + v, .34, r.choice([(.09, .09, .095), (.30, .17, .11), (.42, .42, .42)]))
            if n > 12 and not end and done[0] < 2:                                 # the close door in the corner, a dark recess under a slab
                x = X(n - 1.15); done[0] += 1; G.zone(x - .75, 0, x + .75, lo + 2.45, 'plain', (.045, .045, .05)); door(c, G, x - .5, lo + .15, 1.0, 2.1, (.05, .06, .075)); G.box('plain', x - .95, x + .95, lo + 2.45, lo + 2.62, 0, .55, (.34, .32, .29), .4, 'flrtu', dens=6)
        fin(f); pitched(c, f, lo + E, span * .29, 'tile', RT, .24, ax, vcol=(.040, .036, .034), fasc=True)
    p = c.pt((a0 + a1) / 2, tm); aerial9(c, (p[0], y + KH + (E + .8) * S, p[1]), 3.2); return c
for _i in (1150765486, 1150765487, 1150765488): LANDM[_i] = l_whiteflats
def l_newflats(c):
    """three storeys of new flats: warm brick, one wing in slate-grey brick or black boards, dark frames over pale sills, plain dark roofs with gables to the street"""
    W = c.w; r = c.r; o = NFL[c.b['id']]; y = min(q[2] for q in c.b['seg']); E = 8.5; lo = 1.1; DKF = (.045, .048, .054); SIL = (.52, .515, .49); RT = (.072, .076, .082)
    for i, (a0, a1, t0, t1) in enumerate(o.get('rects') or wings(c)):
        col = o['cols'][min(i, len(o['cols']) - 1)]; f, _, lo = c.box4(a0, a1, t0, t1, E, 'brick', col, dens=(7, 7, 7, 7), y=y); F, Rr, B, Lf = f; c.wall = col; al = (a1 - a0) >= (t1 - t0); span = min(a1 - a0, t1 - t0); CL = []
        for G in f:
            end = (G in (Rr, Lf)) == al; n = max(1, round(G.W / (4.2 if end else 3.1))); cl = o.get('clad')
            if cl and not end and G.W > 9: CL.append((G, G.W * .5 - 2.2, G.W * .5 + 2.2))
            if cl and end and i == 0: near = np.linalg.norm(G.P(0, 0, 0)[[0, 2]] - c.pt(a1, (t0 + t1) / 2)) < np.linalg.norm(G.P(G.W, 0, 0)[[0, 2]] - c.pt(a1, (t0 + t1) / 2)); CL.append((G, 0, G.W * .36) if near else (G, G.W * .64, G.W))
            for G_, p, q in CL: G_ is G and (G.zone(p, lo + .2, q, lo + E, 'trim', cl), seams(G, np.arange(p + .3, q, .3), [], tuple(.55 * x for x in cl), lo + .2, lo + E))
            if o.get('gablecol') and end: G.zone(0, 0, G.W, lo + E, 'brick', o['gablecol'])
            for k in range(n):
                x = G.W * (k + .5) / n; w_ = 1.5 if k % 2 == 0 else 1.0
                for s_ in range(3):
                    v = lo + .95 + 2.78 * s_
                    if c.open(G, x, v + .5, .6): window(c, G, x - w_ / 2, v, w_, 1.45, 'win2' if w_ > 1.2 else 'win1', r.choice(['live', 'bed']), DKF); G.box('plain', x - w_ / 2 - .12, x + w_ / 2 + .12, v - .14, v, 0, .10, SIL, .3, 'flrtu', dens=6)
            not end and c.open(G, .3, 3) and pipe_(c, G, .2, lo, lo + E - .1)
        G = F if al else Rr
        if c.open(G, G.W * .25, lo + 1, 1.): door(c, G, G.W * .25 - .5, lo + .12, 1.05, 2.15, (.06, .065, .07)); G.box('trim', G.W * .25 - .9, G.W * .25 + .95, lo + 2.4, lo + 2.52, 0, .7, DKF, .2, 'flrtu', dens=6)
        fin(f); rs = span * .36; gc = o.get('gablecol') or col; f2 = f
        for G in ((Rr, Lf) if al else (F, B)): G.col = gc
        pitched(c, f2, lo + E, rs, 'tile', RT, .30, 's' if al else 't', vcol=DKF, fasc=True)
        if i == 0 and o.get('xg'):                                                  # a gabled bay standing forward at the far end
            x0, x1 = o['xg']; g4, _, _ = c.box4(a1 - 5., a1 + .55, x0, x1, E, 'brick', col, dens=(6, 6, 6, 6), y=y); G = max(g4, key=lambda q: q.N[[0, 2]] @ c.U)
            for s_ in range(3): v = lo + .95 + 2.78 * s_; window(c, G, G.W / 2 - .9, v, 1.8, 1.45, 'win2', 'live', DKF); G.box('plain', G.W / 2 - 1.05, G.W / 2 + 1.05, v - .14, v, 0, .10, SIL, .3, 'flrtu', dens=6)
            fin(g4); pitched(c, g4, lo + E, (x1 - x0) * .42, 'tile', RT, .25, 's', vcol=DKF, fasc=False)
    return c
GRB, RRB, BRB = (.172, .163, .166), (.205, .135, .108), (.215, .158, .118)
NFL = {1150044476: dict(cols=[RRB, RRB], gablecol=GRB, rects=[(8.4, 20.2, -14.9, 14.9), (-20.2, 8.4, -14.9, -5.3)], xg=(8.6, 14.6)), 1150044475: dict(cols=[RRB, GRB], gablecol=GRB), 1377242582: dict(cols=[BRB, BRB], clad=(.040, .047, .060), rects=[(9.1, 19.2, -8.8, 9.3), (-19.2, 9.1, -2., 9.3), (-19.2, -8.7, -9.3, -2.)]), 1150044479: dict(cols=[RRB]), 1150044480: dict(cols=[RRB])}
for _i in NFL: LANDM[_i] = l_newflats
for _i, _c in ((1377242579, None), (1377242580, None), (1150044461, 0), (1150044462, 1), (1150044463, 0), (1150044464, 1), (1150044465, 0), (1150044472, 1), (1150044473, 0), (1150044474, 1), (1150044477, 0), (1150044478, 1)): NEWR[_i] = (None, None); LANDM[_i] = l_newred; NEWC[_i] = (.198, .124, .094)
@landm(508699607)
def l_creamhall(c):
    """the cream-painted stone house on the corner: banded ground floor with barred windows, a pillared door, a low hipped slate roof with two white dormers"""
    W = c.w; r = c.r; CRS, DR, SL = (.66, .575, .435), (.70, .615, .47), (.100, .100, .105); a0, a1, t0, t1 = bbox(c); f, y, lo = c.box4(a0, a1, t0, t1, 7.5, 'plain', CRS, dens=(9, 7, 6, 7)); F, Rr, B, Lf = f; OCH = (.34, .25, .07); c.wall = CRS
    for G in f: G.zone(0, 0, G.W, lo + 3.55, 'plain', CRS); [G.box('plain', 0, G.W, lo + v - .018, lo + v + .018, 0, .012, (.30, .24, .16), .5, 'f', dens=5) for v in np.arange(.5, 3.4, .42)]; G.box('plain', -.04, G.W + .04, lo + 3.55, lo + 3.75, 0, .14, DR, .5, 'flrtu', dens=6); G.box('plain', -.04, G.W + .04, lo + 7.2, lo + 7.5, 0, .20, DR, .5, 'flrtu', dens=6)
    L = F.W
    for G, prs in ((F, ((L * .26, 2), (L * .74, 1))), (Lf, ((Lf.W * .30, 1), (Lf.W * .72, 1))), (Rr, ((Rr.W * .30, 1), (Rr.W * .72, 1))), (B, ((B.W * .3, 1), (B.W * .7, 1)))):
        for u, n in prs:
            for k in range(n):
                x = u + (k - (n - 1) / 2) * 1.35; window(c, G, x - .5, lo + 4.55, 1.0, 2.15, 'wins', 'live', OCH)
                if not (G is F and u > L * .6): G.zone(x - .5, lo + .75, x + .5, lo + 3.0, 'trim', (.020, .022, .026)); [G.box('metal', x - .5 + .125 * j - .012, x - .5 + .125 * j + .012, lo + .75, lo + 3.0, .02, .05, (.05, .05, .055), .3, 'flr', dens=5) for j in range(1, 8)]
            G.box('plain', u - .75 * n, u + .75 * n, lo + 4.38, lo + 4.55, 0, .12, DR, .5, 'flrtu', dens=6); G.box('plain', u - .8 * n, u + .8 * n, lo + 3.12, lo + 3.34, 0, .20, DR, .5, 'flrtu', dens=6)
    x = L * .74; slabdoor(c, F, x - .6, lo + .25, 1.2, 2.5, (.045, .045, .05), 2, .3); [F.box('plain', x + s_ * .95 - .17, x + s_ * .95 + .17, lo, lo + 3.1, 0, .16, DR, .4, 'flrt', dens=6) for s_ in (-1, 1)]; [F.box('trim', u, u + .28, lo + 3.95, lo + 4.45, 0, .16, (.50, .03, .03), .2, 'flrtu', dens=6) for u in (L * .10,)]; [pipe_(c, q, .25, lo, lo + 7.2) for q in (Lf, Rr)]; fin(f); D_ = Rr.W; l0 = roof(c, F, D_, lo + 7.5, 2.6, .30, .1, 'slate', SL, hip=(D_ * .42, D_ * .42), vcol=DR, fasc=False); [gutter(c, q, -.2, q.W + .2, l0, .3) for q in f]; sl = 2.6 / (D_ / 2)
    for u in (L * .30, L * .70):                                               # canted dormers
        d0 = -.9; vb = lo + 7.5 + .9 * sl - .1; G = Frame(W, F.P(u - .85, 0, d0)[[0, 2]], F.P(u + .85, 0, d0)[[0, 2]], F.P(0, 0, 0)[1], vb + 1.75, 'trim', UP, .3, 8); G.lo = lo; G.holes.append((-.1, -.1, 1.8, vb)); glaze(c, G, .12, vb + .22, 1.46, 1.35, 3, 'inight', .4, UP, .05, lc=WRM, mul=.06); G.finish()
        for s_, x_ in ((-1, 0), (1, 1.7)): z = [G.P(x_, vb, 0), G.P(x_, vb + 1.75, 0), G.P(x_, vb + 1.75, -1.75 / sl)]; W.poly('slate', z if s_ > 0 else z[::-1], SL, dens=6, two=True)
        z = [G.P(-.12, vb + 1.75, .12), G.P(1.82, vb + 1.75, .12), G.P(1.82, vb + 1.95, -1.9 / sl), G.P(-.12, vb + 1.95, -1.9 / sl)]; W.poly('felt', z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1], (.13, .13, .135), dens=5); G.box('trim', -.14, 1.84, vb + 1.6, vb + 1.78, 0, .14, UP, .3, 'flrtu', dens=6)
    chimney(c, F, .5, -D_ / 2, lo + 8.0, 2.6, 1.9, .7, 'harl', CRS, 4, along=False); return c
def oriel(c, F, u, w, d, lo, g, fh, H_, mat, ST, DR, FR, n=3):
    """a canted bay that starts at the first floor, corbelled out from the wall"""
    W = c.w; P = F.P; k = .75; pts = [P(u, 0, 0), P(u + k, 0, d), P(u + w - k, 0, d), P(u + w, 0, 0)]; zb = g + fh + .18; F.holes.append((u + .02, zb, u + w - .02, lo + H_ - .36)); y = P(0, 0, 0)[1]
    for i in range(3):
        z = Frame(W, pts[i][[0, 2]], pts[i + 1][[0, 2]], y, lo + H_ - .36, mat, ST, .4, 9); z.lo = lo; z.holes.append((0, 0, z.W, zb)); z.box('plain', -.05, z.W + .05, zb - .04, zb + .22, 0, .09, DR, .4, 'flrtu', dens=6); m = .17 if i != 1 else .12
        for j in range(1, n):
            v = g + j * fh + .78; h = 2.0; window(c, z, m, v, z.W - 2 * m, h, 'wins', 'live', FR, DR); z.box('plain', 0, z.W, v - .15, v - .02, 0, .07, DR, .4, 'ftu', dens=6)
            j == 1 and z.box('plain', -.10, z.W + .10, v + h + .16, v + h + .40, 0, .24, tuple(.55 * q for q in DR), .6, 'flrtu', dens=6)
        z.finish(); z.box('plain', -.04, z.W + .04, lo + H_ - .36, lo + H_ - .02, 0, .20, DR, .5, 'flrtu', dens=6)
    b_ = [P(u, zb, 0), P(u + k, zb, d), P(u + w - k, zb, d), P(u + w, zb, 0)]; q_ = [P(u + .35, zb - .62, 0), P(u + w - .35, zb - .62, 0)]; [W.poly('plain', q, DR, dirt=.5, dens=6, two=True) for q in ([q_[0], q_[1], b_[2], b_[1]], [q_[0], b_[1], b_[0]], [q_[1], b_[3], b_[2]])]; e = lo + H_ - .03; W.poly('felt', [P(u, e, 0), P(u + k, e, d + .1), P(u + w - k, e, d + .1), P(u + w, e, 0)], (.07, .07, .075), dens=5)
@landm(508699608)
def l_dunedin(c):
    """Dunedin Terrace: closes of blond sandstone gone grey with soot, flat-fronted with hooded windows on the first floor, oriels at the St Andrews Way end, and a red close turning into North Bank Street with a great blank gable"""
    W = c.w; a0, a1, t0, t1 = bbox(c); L = a1 - a0; nw = c.pt(a0, (t0 + t1) / 2)[0] < c.pt(a1, (t0 + t1) / 2)[0]; f_ = lambda x: a0 + x if nw else a1 - x; BLO, REDS = (.400, .335, .245), (.265, .128, .086); LR = 16.2; nb = 7; w = (L - LR) / nb; H_ = 10.6; fh = 3.32; D_ = t1 - t0; SL = (.062, .061, .064); r = c.r
    for i in range(nb + 1):
        red = i == nb; x0, x1 = (i * w, (i + 1) * w) if not red else (L - LR, L); p, q = sorted((f_(x0), f_(x1))); ST = REDS if red else V(BLO, r, .025); DR = tuple(.94 * v for v in ST); HD = tuple(.42 * v for v in ST); f, y, lo = c.box4(p, q, t0, t1, H_, 'ash2', ST, dens=(9, 6, 5, 6)); F, Rr, B, Lf = f; c.wall = ST; c.splits.append((p, q)); g = lo + .22; ww = F.W; n = 3; pale = UP if r.random() < .8 else (.05, .045, .045)
        near = np.linalg.norm(F.P(0, 0, 0)[[0, 2]] - c.pt(f_(x0), t1)) < 1.; X = lambda u: u if near else ww - u                       # u runs from the north-west end of each close
        B.zone(0, 0, B.W, lo + H_, 'brick', (.27, .20, .15)); end = [G for G in (Rr, Lf) if c.open(G, G.W / 2, 3.)]
        bays = i in (0, nb); k = ww / 14.7; pr = (2.05 * k, 12.45 * k); sg = (4.85 * k, 9.1 * k); xd = 6.5 * k; cols = [(x, 2) for x in pr] + [(x, 1) for x in sg]
        for x, m in cols:
            for j in range(n):
                if bays and m == 2 and j > 0: continue
                v = g + j * fh + (.95 if j == 0 else .78); h = 1.95; xs = (-.60, .60) if m == 2 else (0,)
                for e in xs: swin(c, F, X(x) + e - .47, v, .94, h, DR, .13, .02, 'wins', r.choice(['live', 'live', 'bed']), pale, sill=.05)
                if j == 1: hw = .60 * (m - 1) + .78; F.box('plain', X(x) - hw - .12, X(x) + hw + .12, v + h + .30, v + h + .50, 0, .32, HD, .7, 'flrtu', dens=7); [F.box('plain', X(x) + s_ * hw - .09, X(x) + s_ * hw + .09, v + h - .12, v + h + .30, 0, .20, DR, .6, 'flrtu', dens=6) for s_ in (-1, 1)]; F.box('plain', X(x) - hw, X(x) + hw, v + h + .10, v + h + .30, 0, .06, DR, .5, 'f', dens=6)
        if bays: [oriel(c, F, X(x) - 1.5, 3.0, .85, lo, g, fh, H_, 'ash2', ST, DR, pale) for x in pr]
        slabdoor(c, F, X(xd) - .55, g - .1, 1.1, 2.75, r.choice([(.030, .032, .036), (.045, .020, .018), (.028, .040, .034), (.030, .032, .036)]), 1, .28, .3); F.box('plain', X(xd) - .8, X(xd) + .8, g + 2.68, g + 2.9, 0, .08, DR, .5, 'flrtu', dens=6)
        for G in [F] + (end if red else []):
            G.box('plain', -.03, G.W + .03, lo + H_ - .36, lo + H_ - .12, 0, .14, DR, .6, 'flrtu', dens=7); G.box('plain', -.03, G.W + .03, lo + H_ - .14, lo + H_ + .02, 0, .26, HD, .7, 'flrtu', dens=7); G.box('plain', 0, G.W, g + fh - .02, g + fh + .16, 0, .08, HD if not red else DR, .7, 'ftu', dens=6); G is F and [F.box('plain', a, b, g + 2 * fh + .50, g + 2 * fh + .62, 0, .06, DR, .6, 'ftu', dens=6) for a, b in ([(0, ww)] if not bays else [(min(X(3.7 * k), X(10.8 * k)), max(X(3.7 * k), X(10.8 * k)))])]
        pipe_(c, F, X(7.75 * k), lo, lo + H_ - .3, (.11, .115, .105)); i and pipe_(c, F, X(.10), lo, lo + H_ - .3, (.085, .080, .070))
        for j in range(n): [window(c, B, B.W * x - .55, g + j * fh + .9, 1.1, 1.65, 'wins', us, UP) for x, us in ((.12, 'kit'), (.34, 'bath'), (.66, 'bath'), (.88, 'kit'))]
        door(c, B, B.W / 2 - .5, g - .1, 1.0, 2.1, (.05, .07, .05), light=False)
        if end and not red: [G.zone(0, 0, G.W, lo + H_, 'brick', (.25, .185, .135)) for G in end]
        fin(f); hp = [D_ / 2 * .9 if red and G in end else 0 for G in (Lf, Rr)]; rs = 3.1; l0 = roof(c, F, D_, lo + H_, rs, .24, .05, 'slate' if not red else 'tile', SL if not red else (.052, .047, .044), hip=tuple(hp), vcol=DR, fasc=False); gutter(c, F, 0, ww, l0 + .02, .26); gutter(c, B, 0, ww, l0, .22)
        STK = (.235, .175, .125) if not red else (.20, .135, .10); ch = lambda u, m, top, l, pots: chimney(c, F, u, m, lo + H_ + .2, top, l, .95, 'brick', STK, pots, along=False)
        if not red: ch(X(.15), -D_ * .30, 3.1, 2.1, 4); i % 2 == 0 and ch(X(.15), -D_ * .74, 3.1, 2.1, 4); i in (2, 4, 5) and ch(X(7.4), -D_ * .22, 2.3, 1.5, 3)
        else: ch(X(.15), -D_ * .5, 5.0, 3.4, 7); chimney(c, F, X(ww - 2.6), -D_ * .5, lo + H_ + .1, 1.9, 2.2, .8, 'harl', (.25, .24, .22), 0, along=False)
        r.random() < .75 and aerial9(c, F.P(X(.5), lo + H_ + 2.4, -D_ * .34), 2.3)
    return c
@landm(895577053)
def l_northdoug(c):
    """flats behind the trees on North Douglas Street: two floors of buff block under a dark roughcast one, brown hipped roofs"""
    W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); BF, TP, RT = (.43, .335, .235), (.082, .078, .078), (.120, .092, .070); lo = 1.1; DKF = (.11, .085, .065)
    for i, (a0, a1, t0, t1) in enumerate(wings(c)):
        f, _, lo = c.box4(a0, a1, t0, t1, 8.3, 'pblock', BF, dens=(6, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = BF; al = (a1 - a0) >= (t1 - t0); span = min(a1 - a0, t1 - t0)
        for G in f:
            G.zone(0, lo + 5.7, G.W, lo + 8.3, 'dash', TP); G.box('plain', -.03, G.W + .03, lo + 5.62, lo + 5.78, 0, .06, (.30, .24, .17), .4, 'flrtu', dens=5); n = max(1, round(G.W / 3.3))
            for k in range(n):
                x = G.W * (k + .5) / n
                for s_ in range(3): v = lo + .9 + 2.7 * s_; c.open(G, x, v + .5, .6) and window(c, G, x - .6, v, 1.2, 1.35, 'win2', r.choice(['live', 'bed', 'kit']), DKF if s_ < 2 else UP)
        fin(f); D_ = Rr.W if al else F.W; G = F if al else Lf; l0 = roof(c, G, D_, lo + 8.3, D_ * .27, .45, .1, 'tile', RT, hip=(D_ * .45, D_ * .45), vcol=DKF, fasc=True)
    return c

import homes as _HM
def _ownroof(fn, dark=False):
    """its own roof colour, and on the new houses dark boards under the eaves instead of white"""
    def g(c):
        c.b = dict(c.b, rc=None)
        if not dark: return fn(c)
        G = globals(); a, b, k = _HM.gutter, G['gutter'], (.040, .043, .048)
        def gt(c, F, u0, u1, v, d, col=(.03, .03, .033)): F.box('trim', u0, u1, v - .02, v + .085, d - .02, d + .10, col, .3, 'flru', dens=6); F.box('trim', u0, u1, v - .17, v + .02, d - .05, d - .02, k, .4, 'f', dens=6); F.box('trim', u0, u1, v - .17, v - .15, 0, d - .05, k, .4, 'u', dens=5)
        _HM.gutter = G['gutter'] = gt
        try: return fn(c)
        finally: _HM.gutter, G['gutter'] = a, b
    return g
for _i in [1150765486, 1150765487, 1150765488, 508699607, 508699608, 895577053, *NFL, *NEWC]: LANDM[_i] = _ownroof(LANDM[_i], _i in NFL or _i in NEWC)

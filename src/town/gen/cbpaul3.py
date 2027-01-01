# ================================================= the pictures of 1 January: John Knox Street, Dunedin Terrace, St Andrews Way, North Douglas Street (exec'd after cbpaul2.py)
CBR, BKP, RBK, BUFB, PLYW = (.615, .535, .415), (.026, .027, .030), (.200, .088, .060), (.335, .245, .165), (.40, .285, .150)
def pipe_(c, F, u, v0, v1, col=(.03, .03, .033), r=.055): c.w.cyl('trim', F.P(u, v0, .09), F.P(u, v1, .09), r * S, r * S, col, 6, dens=4)
@landm(895577062)
def l_knox(c):
    """the long brick works on John Knox Street, its windows bricked up, and the tall painted block on the corner that's now the Champion Centre"""
    W = c.w; r = random.Random(62); lo = 1.1; A, B, D_, E_ = (np.array(p) for p in ((955.1, 2189.4), (1024.6, 2251.8), (1045.8, 2228.2), (976.2, 2165.8))); e = (B - A) / np.linalg.norm(B - A); n = np.array([e[1], -e[0]]); L = np.linalg.norm(B - A); TL = 20. * S; y = min(q[2] for q in c.b['seg']); y = float(np.median([hgt.h1(*(A + e * t - n * 1.2)) for t in np.linspace(3, L - 3, 12)])); M0, M1 = A + e * (L - TL), E_ + e * (L - TL); H1, H2 = 5.9, 11.4; yt = float(hgt.h1(*(B - n * 1.2)))
    # the long low part: brown brick, buff brick where the windows were, boarded doorways
    F = wf(c, A, M0, -n, H1, 'brick', RBK, y, 5); N_ = F.W; fl = np.linalg.norm(F.P(0, 0, 0)[[0, 2]] - A) > 1; X = lambda u, w=0: N_ - u - w if fl else u      # u from the north-west end
    def block(u, w, v, h, col, mat='brick', d=-.06): F.zone(X(u, w), lo + v, X(u, w) + w, lo + v + h, mat, col); F.box('plain', X(u, w) - .1, X(u, w) + w + .1, lo + v - .12, lo + v, 0, .09, (.27, .255, .225), .5, 'flrtu', dens=5)
    block(2.2, 3.4, .1, 3.7, PLYW, 'trim'); block(6.6, 1.9, .1, 3.3, PLYW, 'trim'); block(9.4, 7.6, .1, 4.5, BUFB); F.box('metal', X(13.6, 2.2), X(13.6, 2.2) + 2.2, lo + 3.1, lo + 4.4, 0, .05, (.10, .105, .11), .4, 'flrtu', dens=6); u = 20.
    while u < N_ - 22:
        if r.random() < .16: block(u, 1.9, .1, 2.7, PLYW, 'trim'); u += 4.4
        else: block(u, 2.5, 1.25, 1.95, V(BUFB, r, .05)); u += 4.5
    block(N_ - 20.5, 4.4, .5, 3.1, V(BUFB, r, .04)); u = N_ - 13.5; F.zone(X(u, 2.6), 0, X(u, 2.6) + 2.6, lo + 2.7, 'trim', (.035, .036, .04)); F.box('trim', X(u - .2, 3.0), X(u - .2, 3.0) + 3.0, lo + 2.7, lo + 2.85, 0, .3, (.05, .052, .056), .3, 'flrtu', dens=6); [(F.box('trim', X(a, 2.7), X(a, 2.7) + 2.7, lo + 3.3, lo + 4.3, 0, .10, tuple(SG4[nm][5]), .2, 'flrtu', dens=7), sign3(c, F, nm, X(a, 2.7), lo + 3.3, 2.7, 1.0, .105, .5)) for nm, a in (('teamsp', u - 1.5), ('laserc', u + 1.5))]; block(N_ - 9.2, 3.0, .6, 2.9, V(BUFB, r, .04)); block(N_ - 4.8, 3.2, .6, 2.9, V(BUFB, r, .04))
    for q in np.arange(18.5, N_ - 2, 22.): pipe_(c, F, X(q), lo, lo + H1 - .3)
    F.box('trim', -.04, N_ + .04, lo + H1 - .1, lo + H1 + .12, -.3, .09, (.52, .53, .52), .4, 'flrtu', dens=5); R_ = wf(c, E_, M1, n, H1, 'brick', RBK, y, 3); G = wf(c, A, E_, -e, H1, 'brick', RBK, y, 4); fin((F, R_, G)); k = 2; wd = np.linalg.norm(E_ - A) / k
    for i in range(k):                                                          # two shallow ridges of roof behind the parapet
        a0, a1 = A + n * wd * i, A + n * wd * (i + 1); q = lambda p, t, v: ((p + e * t)[0], y + KH + v * S, (p + e * t)[1]); m_ = (a0 + a1) / 2; Lr = L - TL
        for p0, p1, v0, v1 in ((a0, m_, H1 - .25, 7.7), (m_, a1, 7.7, H1 - .25)): z = [q(p0, 0, v0), q(p0, Lr, v0), q(p1, Lr, v1), q(p1, 0, v1)]; W.poly('metal', z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1], (.20, .205, .21), dirt=.6, dens=2); z = [q(p0, 8, v0 * .6 + v1 * .4 + .04), q(p0, Lr - 8, v0 * .6 + v1 * .4 + .04)]
        for t, sg in ((0, -1),): g3 = [q(a0, t, H1 - .3), q(a1, t, H1 - .3), q(m_, t, 7.7)]; nv = np.cross(np.subtract(g3[1], g3[0]), np.subtract(g3[2], g3[0])); W.poly('brick', g3 if (nv[[0, 2]] @ e) * sg > 0 else g3[::-1], RBK, dens=4)
    # the corner block: black to above the door, cream paint over old brick, boarded panels high up
    FW = wf(c, M0, B, -n, H2, 'brick', CBR, yt, 7); FS = wf(c, B, D_, e, H2, 'brick', CBR, yt, 6); BN = wf(c, D_, M1, n, H2, 'brick', CBR, yt, 4); BW_ = wf(c, M1, M0, -e, H2, 'brick', CBR, yt, 4); Lw = FW.W; f1 = np.linalg.norm(FW.P(0, 0, 0)[[0, 2]] - M0) > 1; Xw = lambda u, w=0: Lw - u - w if f1 else u
    FW.zone(0, 0, Lw, lo + 4.9, 'brick', BKP); FW.zone(Xw(Lw - 3.4, 3.4), lo + 4.9, Xw(Lw - 3.4, 3.4) + 3.4, lo + 6.2, 'brick', BKP); FW.zone(Xw(1.6, 12.8), lo + 4.9, Xw(1.6, 12.8) + 12.8, lo + 8.6, 'plain', (.50, .455, .385))
    for a in (1.9, 6.0, 10.1): FW.box('trim', Xw(a, 3.7), Xw(a, 3.7) + 3.7, lo + 5.1, lo + 8.4, 0, .04, (.60, .605, .60), .3, 'flrtu', dens=6); [FW.box('trim', Xw(a, 3.7), Xw(a, 3.7) + 3.7, lo + v - .012, lo + v + .012, .04, .05, (.40, .405, .40), .3, 'f', dens=5) for v in np.arange(5.5, 8.4, .36)]
    FW.zone(Xw(15.9, .9), lo + 6.4, Xw(15.9, .9) + .9, lo + 7.9, 'brick', (.27, .10, .06)); dx = Xw(10.6, 2.3); FW.zone(dx, 0, dx + 2.3, lo + 2.75, 'trim', (.012, .012, .014)); glaze(c, FW, dx + .25, lo + .55, 1.8, 2.1, 2, 'inight', .6, (.03, .03, .033), .15, door=0, lc=WRM, mul=.06); [FW.box('plain', dx - .2, dx + 2.5, lo + .18 * k_, lo + .18 * (k_ + 1), 0, .95 - .3 * k_, (.17, .175, .18), .4, 'flrt', dens=6) for k_ in range(3)]; FW.box('trim', dx - .3, dx + 2.6, lo + 2.85, lo + 2.98, 0, .45, (.03, .03, .033), .3, 'flrtu', dens=6)
    FW.box('trim', dx - .9, dx + 3.3, lo + 3.15, lo + 4.75, 0, .14, (.018, .019, .021), .2, 'flrtu', dens=8); sign3(c, FW, 'champ', dx - .85, lo + 3.2, 4.1, 1.5, .145, .7); [shutterb(c, FW, Xw(a, .8), lo + 1.2, .8, 1.5, (.30, .31, .32)) for a in (4.8, 7.4)]; pipe_(c, FW, Xw(.35), lo, lo + 5.4, (.02, .02, .022), .07); pipe_(c, FW, Xw(Lw - 3.5), lo + 1.6, lo + 6.1, (.02, .02, .022), .07)
    Ls = FS.W; f2 = np.linalg.norm(FS.P(0, 0, 0)[[0, 2]] - B) > 1; Xs = lambda u, w=0: Ls - u - w if f2 else u; FS.zone(Xs(0, 11), 0, Xs(0, 11) + 11, lo + 4.9, 'brick', BKP); FS.zone(Xs(0, .9), lo + 4.9, Xs(0, .9) + .9, lo + 6.2, 'brick', BKP); [shutterb(c, FS, Xs(a, 1.0), lo + 1.3, 1.0, 1.7, (.34, .35, .36)) for a in (4.2, 8.2)]; [pipe_(c, FS, Xs(a), lo, lo + H2 - .2, (.022, .022, .024), .075) for a in (11.3, 14.2, 17.0)]
    for a, w, v, h in ((6.5, 2.2, 6.6, 2.1), (12.0, 1.7, 6.6, 2.0), (15.0, 1.5, 6.6, 2.0), (18.2, 11.5, 6.2, 2.5), (20.0, 3.2, 1.0, 2.6), (25., 2.4, 1.0, 2.4), (31., 1.6, .1, 2.6), (34.5, 3., 6.4, 2.2)): w + a < Ls and (FS.zone(Xs(a, w), lo + v, Xs(a, w) + w, lo + v + h, 'plain', V((.44, .40, .34), r, .05)), FS.box('plain', Xs(a, w) - .12, Xs(a, w) + w + .12, lo + v - .14, lo + v, 0, .10, (.36, .33, .28), .6, 'flrtu', dens=5))
    for q in (FW, FS, BN, BW_): q.box('trim', -.05, q.W + .05, lo + H2 - .1, lo + H2 + .14, -.3, .12, (.46, .50, .47), .4, 'flrtu', dens=5)
    fin((FW, FS, BN, BW_)); slabroof(c, [M0, B, D_, M1], H2 - .25, yt); NIGHT and (W.pts.append((FW.P(dx + 1.1, lo + 2.6, .9), (1, .86, .62), 1.5)), W.pts.append((F.P(X(N_ - 12.2), lo + 3.1, 1.0), COOL, 1.3))); c.doors.append((FW.P(dx + 1.1, 0, 0)[[0, 2]], FW.N[[0, 2]].copy(), True)); W.solids.append([list(map(float, p)) for p in (A, B, D_, E_)]); return c
def wings(c):
    """the parts of a cranked or crossed plan, biggest first: (s0, s1, t0, t1) in metres along the building's own axes"""
    return sorted(c.R, key=lambda q: -(q[1] - q[0]) * (q[3] - q[2]))
def l_whiteflats(c):
    """four storeys of white roughcast in the shape of a cross, shallow brown roofs, little square windows"""
    W = c.w; r = c.r; WHR = V((.66, .642, .595), r, .02); y = min(q[2] for q in c.b['seg']); E = 11.0; lo = 1.1; RT = (.115, .088, .068)
    for i, (a0, a1, t0, t1) in enumerate(wings(c)):
        f, _, lo = c.box4(a0, a1, t0, t1, E, 'dash', WHR, dens=(6, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = WHR; al = (a1 - a0) >= (t1 - t0); span = min(a1 - a0, t1 - t0)
        for G in f:
            G.zone(0, 0, G.W, lo + .5, 'brick', (.16, .125, .10)); end = (G in (Rr, Lf)) == al; xs = [G.W * .42] if end else [G.W * (k + .5) / max(2, round(G.W / 2.9)) for k in range(max(2, round(G.W / 2.9)))]
            for k, x in enumerate(xs):
                big = not end and k % 3 == 0
                for s_ in range(4):
                    v = lo + 1.15 + 2.68 * s_; w_ = 1.55 if big else .95
                    if c.open(G, x, v + .5, .6): window(c, G, x - w_ / 2, v, w_, 1.2 if big else 1.1, 'win2' if big else 'win1', r.choice(['live', 'bed', 'kit']), UP); G.box('plain', x - w_ / 2 - .1, x + w_ / 2 + .1, v - .12, v, 0, .09, (.58, .575, .55), .3, 'flrtu', dens=6)
            not end and c.open(G, .3, 3) and pipe_(c, G, .25, lo, lo + E - .2)
        if i == 0: G = F if al else Rr; c.open(G, G.W * .5, lo + 1, 1.) and (G.zone(G.W * .5 - .8, 0, G.W * .5 + .8, lo + 2.5, 'plain', (.05, .05, .055)), door(c, G, G.W * .5 - .5, lo + .15, 1.0, 2.1, (.05, .07, .12)))
        fin(f); pitched(c, f, lo + E, span * .27, 'tile', RT, .28, 's' if al else 't', vcol=(.045, .042, .040), fasc=True)
    return c
for _i in (1150765486, 1150765487, 1150765488): LANDM[_i] = l_whiteflats
def l_newflats(c):
    """three storeys of new flats: warm brick, one wing in slate-grey brick or black boards, dark frames over pale sills, plain dark roofs with gables to the street"""
    W = c.w; r = c.r; o = NFL[c.b['id']]; y = min(q[2] for q in c.b['seg']); E = 8.5; lo = 1.1; DKF = (.045, .048, .054); SIL = (.52, .515, .49); RT = (.072, .076, .082)
    for i, (a0, a1, t0, t1) in enumerate(wings(c)):
        col = o['cols'][min(i, len(o['cols']) - 1)]; f, _, lo = c.box4(a0, a1, t0, t1, E, 'brick', col, dens=(7, 7, 7, 7), y=y); F, Rr, B, Lf = f; c.wall = col; al = (a1 - a0) >= (t1 - t0); span = min(a1 - a0, t1 - t0)
        for G in f:
            end = (G in (Rr, Lf)) == al; n = max(1, round(G.W / (4.2 if end else 3.1)))
            if o.get('clad') and not end and G.W > 9: p = G.W * .5; G.zone(p - 2.2, lo + .2, p + 2.2, lo + E, 'trim', o['clad']); seams(G, [p - 2.2 + .3 * k for k in range(1, 15)], [], tuple(.55 * x for x in o['clad']), lo + .2, lo + E)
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
    return c
GRB, RRB, BRB = (.118, .114, .122), (.315, .135, .088), (.275, .185, .130)
NFL = {1150044476: dict(cols=[RRB, RRB], gablecol=GRB), 1150044475: dict(cols=[RRB, GRB], gablecol=GRB), 1377242582: dict(cols=[BRB, BRB], clad=(.048, .056, .070)), 1150044479: dict(cols=[RRB]), 1150044480: dict(cols=[RRB])}
for _i in NFL: LANDM[_i] = l_newflats
for _i, _c in ((1377242579, None), (1377242580, None), (1150044461, 0), (1150044462, 1), (1150044463, 0), (1150044464, 1), (1150044465, 0), (1150044472, 1), (1150044473, 0), (1150044474, 1), (1150044477, 0), (1150044478, 1)): NEWR[_i] = (None, None); LANDM[_i] = l_newred
@landm(508699607)
def l_creamhall(c):
    """the cream-painted stone house on the corner: banded ground floor with barred windows, a pillared door, a low hipped slate roof with two white dormers"""
    W = c.w; r = c.r; CRS, DR, SL = (.60, .495, .345), (.66, .555, .40), (.100, .100, .105); a0, a1, t0, t1 = bbox(c); f, y, lo = c.box4(a0, a1, t0, t1, 7.5, 'plain', CRS, dens=(9, 7, 6, 7)); F, Rr, B, Lf = f; OCH = (.34, .25, .07); c.wall = CRS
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
@landm(508699608)
def l_dunedin(c):
    """Dunedin Terrace: eight closes of blond sandstone, bow-fronted at the town end, and a red one turning the corner into North Bank Street"""
    a0, a1, t0, t1 = bbox(c); b0 = c.b; L = a1 - a0; BLO, REDS = (.470, .385, .262), (.385, .150, .085); nw = c.pt(a0, (t0 + t1) / 2)[0] < c.pt(a1, (t0 + t1) / 2)[0]; f = lambda x: a0 + x if nw else a1 - x; g = globals(); ch0, ts0 = g['chimney'], g['tside']; red = [0]      # measured from the north-west end
    def side(c, F, lo, fh, n, H_, DR, FR, U_):
        if not red[0]: F.zone(0, 0, F.W, lo + H_, 'brick', (.36, .24, .17)); return
        g_ = lo + .35; k = 3; [swin(c, F, (i + .5) * F.W / k - .5, g_ + j * fh + .8, 1.0, min(1.95, fh * .62), DR, .14, .02, 'wins', 'live', FR, sill=.05) for i in range(k) for j in range(n)]; F.box('plain', -.03, F.W + .03, lo + H_ - .34, lo + H_, 0, .24, DR, .4, 'flrtu', dens=7); F.box('plain', 0, F.W, lo + fh + .28, lo + fh + .42, 0, .07, DR, .4, 'ftu', dens=6)
    TSIDE[b0['id']] = ((.75, .66), []); g['tside'] = side; g['chimney'] = lambda c, F, u, *a, **k: None if red[0] and (u < 1. or u > F.W - 1.) else ch0(c, F, u, *a, **k)
    try:
        for x0, x1, col, bays in ((0, 31., BLO, 1), (31., L - 16.5, tuple(.97 * v for v in BLO), 0), (L - 16.5, L, REDS, 1)):
            p, q = sorted((f(x0), f(x1))); red[0] = col is REDS; c.b = dict(b0, kind='ctene', tn=dict(col=col, shops=0, bays=bays, n=3, fr=UP), cb=dict(b0['cb'], e=10.6, rise=2.8, hip=1. if red[0] else 0., st=3)); k_ctene(c, p, q, t0, t1, True)
    finally: g['tside'], g['chimney'] = ts0, ch0; c.b = b0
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

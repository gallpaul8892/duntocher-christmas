# ================================================= rebuilt from the forty pictures sent on 30 December: Chalmers Street, the foot of Kilbowie Road, Montrose Street (exec'd after cbretail.py)
SG4 = _json3.load(open(TMP + 'signs4.json'))
def wf(c, a, e, out, H, mat, col, y, dens=6, dirt=.45):
    """a wall between two points on the map, seen from the side `out` points to"""
    a, e = np.array(a, float), np.array(e, float); U = e - a; a, e = (a, e) if np.array([-U[1], U[0]]) @ np.array(out, float) > 0 else (e, a); F = Frame(c.w, a, e, y + KH - 1.1 * S, H + 1.1, mat, col, dirt, dens); F.lo = 1.1; return F
def walls(c, pts, H, mat, col, y, dens=6):
    """walls all round an outline given in map points"""
    g = Polygon(pts); o = []
    for p, q in zip(pts, list(pts[1:]) + [pts[0]]):
        if math.dist(p, q) < .15: o.append(None); continue
        m = (np.array(p) + np.array(q)) / 2; v = np.subtract(q, p); v = v / np.linalg.norm(v); n = np.array([-v[1], v[0]]); n = -n if g.contains(Point(m + n * .2)) else n; o.append(wf(c, p, q, n, H, mat, col, y, dens))
    return o
def cap_(c, pts, yy, mat, col, dens=3.5):
    """a level top over an outline in map points"""
    pg = Polygon([((np.array(p) - c.b['cen']) @ c.U / S, (np.array(p) - c.b['cen']) @ c.b['d'] / S) for p in pts]).buffer(0); roofpoly(c, pg, yy, mat, col, dens)
def rimmed(c, fr, H, cope=(.34, .33, .31), par=.45, over=.05, back=None):
    """the inside and the coping of a parapet. H = how high the roof itself is, metres"""
    for F in fr:
        if F is None: continue
        lo = F.lo; F.box('plain', -over, F.W + over, lo + H + par, lo + H + par + .09, -.28, over, cope, .5, 'flrtu', dens=5); c.w.poly('plain', [F.P(F.W, lo + H, -.24), F.P(0, lo + H, -.24), F.P(0, lo + H + par, -.24), F.P(F.W, lo + H + par, -.24)], back or tuple(x * .75 for x in F.col), dirt=.5, dens=4)
RSS = (.225, .086, .052); CRF = (.60, .52, .36); SWH = (.62, .61, .57)
def bowwin(c, F, u, w, v0, v1, sp0, sp1, out=.34, use=('inight', 'inight'), white=SWH):
    """a tall steel window bowed out between two stone piers: glass, a white panel between the floors, glass"""
    e = w * .27; P = [(u, 0.), (u + e, out), (u + w - e, out), (u + w, 0.)]; g = F.P(0, 0, 0)[1]
    for (a, da), (b, db) in zip(P, P[1:]):
        G = Frame(c.w, F.P(a, 0, da + .02)[[0, 2]], F.P(b, 0, db + .02)[[0, 2]], g, v1, 'trim', white, .5, 7); G.lo = F.lo; W_ = G.W; G.holes.append((-.1, -.1, W_ + .1, v0)); n = 1 if b - a < w * .4 else 1
        for (p, q), us in zip(((v0 + .10, sp0), (sp1, v1 - .12)), use): glaze(c, G, .06, p, W_ - .12, q - p, n, us, .3, white, .07, rail=(q - p) * .66, lc=COOL, mul=.055); bl = c.r.random(); bl < .62 and G.box('trim', .12, W_ - .12, p + (q - p) * (.05 if bl < .25 else .45), p + (q - p) * .63, -.075, -.045, (.42, .42, .39), .3, 'f', dens=5)
        G.box('trim', .04, W_ - .04, sp0 + .12, sp0 + .18, 0, .03, tuple(.8 * x for x in white), .5, 'ftu', dens=6); G.finish()
    for v, up_ in ((v1, 1), (v0, 0)): q = [F.P(a, v, d + .02) for a, d in P]; c.w.poly('trim', q if up_ else q[::-1], tuple(.8 * x for x in white), dirt=.5, dens=5); 
    F.box('plain', u - .08, u + w + .08, v0 - .2, v0, 0, out + .12, tuple(min(.6, x * 1.12) for x in F.col), .6, 'flrtu', dens=6); F.holes.append((u + .03, v0 + .02, u + w - .03, v1 - .02))
def cornice(F, v, h=.6, d=.75, col=None, a=-.02, b=.02, k=3):
    """a moulded stone cornice in k steps, dark with a hundred years of weather"""
    col = col or tuple(.42 * x + .012 for x in F.col)
    for i in range(k): F.box('plain', a - d * (i + 1) / k * .0, F.W + b, v + h * i / k, v + h * (i + 1) / k, 0, d * (i + 1) / k, tuple(x * (1.15 - .12 * i) for x in col), .8, 'flrtu', dens=6)
def halfcol(F, u, v0, v1, r, d0, col):
    """a giant column standing half out of the wall: only the half you can see is built"""
    A = np.linspace(-1.45, 1.45, 11); W = F.s.w if 0 else F.w; hc = .75
    for (a, ra), (b, rb) in zip(((v0, 1.12), (v0 + .35, 1.12), (v0 + .36, 1.), (v1 - hc, .90), (v1 - hc + .1, 1.0), (v1 - .25, 1.38)), ((v0 + .35, 1.12), (v0 + .36, 1.), (v1 - hc, .90), (v1 - hc + .1, 1.0), (v1 - .25, 1.38), (v1, 1.38))):
        for t, q in zip(A, A[1:]): W.poly('plain', [F.P(u + r * ra * math.sin(t), a, d0 + r * ra * math.cos(t)), F.P(u + r * ra * math.sin(q), a, d0 + r * ra * math.cos(q)), F.P(u + r * rb * math.sin(q), b, d0 + r * rb * math.cos(q)), F.P(u + r * rb * math.sin(t), b, d0 + r * rb * math.cos(t))], col, dirt=.5, dens=7)
def pilast(F, a, b, v0, v1, d, col=None, cap=True):
    col = col or F.col; F.box('plain', a, b, v0, v1, 0, d, col, .5, 'flrt', dens=7); cap and F.box('plain', a - .07, b + .07, v1 - .34, v1, 0, d + .08, tuple(min(.6, x * 1.12) for x in col), .5, 'flrtu', dens=6); F.box('plain', a - .06, b + .06, v0, v0 + .30, 0, d + .06, tuple(x * .9 for x in col), .6, 'flrt', dens=6)
@landm(497392193)
def l_coopp(c):
    """the Clydebank Co-operative Society's Central Warehouse: red sandstone, giant columns round the corner, tall bowed windows between piers, a deep cornice and an attic floor"""
    b = c.b; W = c.w; y = min(q[2] for q in b['seg']); H_ = 17.0; A0, C0, E0 = np.array([547.77, 1757.99]), np.array([542.76, 1784.83]), np.array([553.36, 1796.31]); u1 = (C0 - A0) / np.linalg.norm(C0 - A0); u2 = (E0 - C0) / np.linalg.norm(E0 - C0); T = 5.6 * S; a, e = C0 - u1 * T, C0 + u2 * T; th = math.acos(u1 @ u2); R = T / math.tan(th / 2); n1 = np.array([u1[1], -u1[0]]); n1 = n1 if n1 @ (E0 - C0) > 0 else -n1; o = a + n1 * R; v0 = a - o; sg = 1 if np.cross(np.append(u1, 0), np.append(u2, 0))[2] > 0 else -1; rot = lambda t: o + np.array([v0[0] * math.cos(t) - v0[1] * math.sin(t), v0[0] * math.sin(t) + v0[1] * math.cos(t)])
    arc = [rot(sg * th * k / 3) for k in range(4)]; pts = [A0, *arc, E0, np.array([563.39, 1787.52]), np.array([557.18, 1771.29]), np.array([558.69, 1763.37]), np.array([562.19, 1764.]), np.array([562.81, 1760.76])]; fr = walls(c, [tuple(p) for p in pts], H_ + .55, 'plain', RSS, y, 7); FW, F1, F2, F3, FS = fr[:5]; m = tuple(min(.6, x * 1.12) for x in RSS); GRN, GRB = (.215, .130, .115), (.095, .040, .036); lo = 1.1
    for F in fr[:5]:
        cornice(F, lo + 5.22, .34, .30, k=2); cornice(F, lo + 13.15, .75, .85, k=4); cornice(F, lo + 16.55, .45, .42, k=2); F.box('plain', 0, F.W, lo + 12.75, lo + 13.15, 0, .10, m, .5, 'flrtu', dens=6); F.box('plain', -.01, F.W + .01, lo + 4.28, lo + 5.22, 0, .14, CRF, .35, 'flrtu', dens=7); F.box('plain', -.01, F.W + .01, lo + 4.18, lo + 4.30, 0, .20, tuple(.8 * x for x in CRF), .5, 'flrtu', dens=6)
    # ---- the long fronts: piers, bowed windows two floors high, three-light windows in the attic
    for F, n in ((FW, 8), (FS, 4)):
        w = F.W / n; pw = 1.15
        for i in range(n):
            x = (i + .5) * w; ww = w - pw - .3; bowwin(c, F, x - ww / 2, ww, lo + 5.85, lo + 12.6, lo + 8.75, lo + 9.65)
            glaze(c, F, x - ww / 2 + .1, lo + 14.35, ww - .2, 1.75, 4 if ww > 2.6 else 3, 'inight', .3, SWH, .22, rail=1.0, lc=COOL, mul=.055); F.box('plain', x - ww / 2 - .1, x + ww / 2 + .1, lo + 14.18, lo + 14.35, 0, .16, m, .6, 'flrtu', dens=6)
            # the shop below: cream frames, dark lights over
            k = 4; us = 'icafe' if F is FS and i in (2, 3) else ('ibarber', 'iclass', 'ibarber', 'imkt')[i % 4]
            if F is FS and i in (2, 3): us = 'icafe'
            glaze(c, F, x - w / 2 + .42, lo + .5, w - .84, 2.75, k, us, .62, CRF, .14, door=1 if i % 3 == 1 else None, lc=WRM if us == 'icafe' else COOL, span=2, mul=.06); glaze(c, F, x - w / 2 + .42, lo + 3.38, w - .84, .78, k, 'inight', .12, (.09, .08, .07), .10, lc=COOL); F.zone(x - w / 2 + .42, lo, x + w / 2 - .42, lo + .5, 'plain', CRF); F.zone(x - w / 2 + .42, lo + 3.2, x + w / 2 - .42, lo + 3.42, 'plain', CRF)
        for i in range(n + 1):
            x = i * w; p0, p1 = max(0, x - pw / 2), min(F.W, x + pw / 2); pilast(F, p0, p1, lo + 5.6, lo + 12.75, .42); F.box('plain', p0 + .08, p1 - .08, lo + 13.9, lo + 16.55, 0, .22, RSS, .5, 'flrt', dens=6); F.box('plain', max(0, x - .42), min(F.W, x + .42), lo, lo + 4.2, 0, .10, tuple(.85 * v for v in RSS), .5, 'flrt', dens=7); 0 < i < n and bracket(c, F, x, lo + 14.5, m, .6, .55, .42)
        x = F.W - pw / 2 if F is FW else pw / 2; carve(c, F, x, lo + 11.9, .62, 1.5, tuple(.8 * v for v in m), .45, 22, 4)
        F is FS and carve(c, F, F.W - pw / 2, lo + 11.9, .62, 1.5, tuple(.8 * v for v in m), .45, 22, 6)
    sign3(c, FW, 'coopfa', FW.W - 18.2, lo + 4.36, 17.4, .80, .16, .25); sign3(c, FS, 'coopfa', .3, lo + 4.36, FS.W - .6, .80, .16, .25)
    # ---- round the corner: three windows between giant columns, pink granite and the way in below
    for j, F in enumerate((F1, F2, F3)):
        x = F.W / 2; F.zone(0, lo, F.W, lo + 4.2, 'plain', GRN); F.zone(0, 0, F.W, lo + 1.55, 'plain', GRB)
        for v, h in ((5.95, 3.15), (9.85, 2.55)): (lambda b_: b_ and F.box('trim', x - .68, x + .68, lo + v + .1, lo + v + h * .66, -.285, -.255, (.46, .46, .43), .3, 'f', dens=6))(j != 0); glaze(c, F, x - .78, lo + v, 1.56, h, 1, 'inight', .3, SWH, .28, rail=h * .68, lc=COOL, mul=.075); [F.box('plain', p, q, lo + v, lo + v + h, 0, .10, m, .5, 'flr', dens=6) for p, q in ((x - 1.0, x - .78), (x + .78, x + 1.0))]; F.box('plain', x - 1.15, x + 1.15, lo + v + h, lo + v + h + .26, 0, .22, m, .6, 'flrtu', dens=6)
        F.box('plain', x - 1.2, x + 1.2, lo + 9.45, lo + 9.8, 0, .34, m, .6, 'flrtu', dens=6); glaze(c, F, x - .72, lo + 14.35, 1.44, 1.75, 1, 'inight', .3, SWH, .22, rail=.9, lc=COOL, mul=.06); F.box('plain', x - .9, x + .9, lo + 14.18, lo + 14.35, 0, .14, m, .6, 'flrtu', dens=6)
        if j == 1: F.box('trim', x - 1.15, x + 1.15, lo + 3.0, lo + 4.1, -.95, -.9, CRF, .3, 'f', dens=6); glaze(c, F, x - 1.15, lo + .05, 2.3, 4.05, 2, 'imkt', .5, CRF, .95, door=1, rail=2.5, lc=WRM, mul=.06)
        else: glaze(c, F, x - 1.15, lo + .05, 2.3, 2.7, 2, 'imkt', .5, CRF, .16, door=0 if j == 2 else None, lc=WRM, mul=.06); F.box('trim', x - 1.15, x + 1.15, lo + 2.80, lo + 4.05, 0, .02, (.018, .022, .023), .2, 'flrtu', dens=7); j == 2 and sign3(c, F, 'cwareh', x - 1.1, lo + 2.9, 2.2, 1.05, .03, .2)
        [F.box('plain', p, q, lo + .05, lo + 4.15, 0, .06, CRF, .3, 'flrt', dens=6) for p, q in ((x - 1.24, x - 1.15), (x + 1.15, x + 1.24))]
    for F, u in ((F2, 0.), (F2, F2.W)): halfcol(F, u, lo + 5.6, lo + 12.75, .50, .22, RSS); carve(c, F, u, lo + 12.35, .9, .35, m, .74, 14, 8)
    for F, u in ((F1, .32), (F3, F3.W - .32)): pilast(F, u - .3, u + .3, lo + 5.6, lo + 12.75, .30)
    for F, u in ((F2, 0.), (F2, F2.W)): bracket(c, F, u, lo + 14.5, m, .7, .6, .5); F.box('plain', u - .38, u + .38, lo + 13.9, lo + 16.55, -.2, .20, RSS, .5, 'flr', dens=6)
    # ---- the stepped block of stone over the corner, gone green
    cc = F2.P(F2.W / 2, 0, 0)[[0, 2]]; nn, uu = F2.N[[0, 2]], F2.U[[0, 2]]; top = y + KH + H_ * S; MO = (.115, .068, .040)
    for hw, dp, h0, h1 in ((4.3, 5.4, .2, 1.45), (2.3, 4.2, 1.45, 2.15), (1.3, 3.2, 2.15, 2.7)):
        q = [cc + (uu * s_ * hw + nn * t_) * S for s_, t_ in ((-1, -.1), (1, -.1), (1, -dp), (-1, -dp))]; fs = walls(c, [tuple(z) for z in q], .01, 'plain', MO, y); [G.box('plain', 0, G.W, G.lo + H_ + h0, G.lo + H_ + h1, -.05, 0, MO, .9, 'f', dens=6) for G in fs]; [G.box('plain', -.04, G.W + .04, G.lo + H_ + h1 - .2, G.lo + H_ + h1, -.05, .05, tuple(.8 * v for v in MO), .9, 'flrtu', dens=6) for G in fs]; cap_(c, [tuple(z) for z in q], top + h1 * S, 'plain', (.075, .080, .030))
    # ---- the back: brick, and rows of plain windows
    for F in fr[5:]:
        if F is None: continue
        F.zone(0, 0, F.W, F.H, 'brick', (.21, .070, .045))
        if F is fr[5]: continue
        rows(c, F, lo, lo + H_, 4.1, 1.5, 2.2, 3.0, 'win3', 'kit', (.5, .5, .48), 1.2)
    fin([F for F in fr if F]); cap_(c, [tuple(p) for p in pts], top, 'felt', (.10, .10, .105)); rimmed(c, fr, H_, (.12, .075, .05))
    yy = lambda h: y + KH + h * S                                              # lift housing and tanks on the roof
    for p, w_, d_, h in ((np.array([553.4, 1760.6]), 5., 5., 3.4), (np.array([561.0, 1762.0]), 3.6, 3., 3.6)): q = [p + (u1 * s_ * w_ / 2 + n1 * t_ * d_ / 2) * S for s_, t_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; fs = walls(c, [tuple(z) for z in q], .01, 'brick', (.27, .085, .045), y); [G.box('brick', 0, G.W, G.lo + H_, G.lo + H_ + h, -.05, 0, (.27, .085, .045), .5, 'f', dens=5) for G in fs]; [G.box('plain', -.12, G.W + .12, G.lo + H_ + h - .05, G.lo + H_ + h + .12, -.1, .14, (.3, .2, .15), .5, 'flrtu', dens=5) for G in fs]; cap_(c, [tuple(z) for z in q], yy(H_ + h + .1), 'felt', (.10, .10, .105))
    NIGHT and [W.pts.append((F.P(F.W * t, lo + 3.6, 1.6), WRM, 1.0)) for F, t in ((FW, .15), (FW, .4), (FW, .65), (FW, .9), (F2, .5), (FS, .25), (FS, .6), (FS, .9))]
    c.xm and [lights(c, F, .1, F.W - .1, lo + 5.6, .34) for F in fr[:5]]
@landm(497392194)
def l_admiral(c):
    """next door, two storeys of the same stone: the Admiral below, three bowed windows and one plain one above"""
    b = c.b; W = c.w; y = min(q[2] for q in b['seg']); RS2 = (.245, .112, .070); pts = [(563.39, 1787.52), (553.36, 1796.31), (562.63, 1806.93), (572.62, 1798.14)]; H_ = 8.3; fr = walls(c, pts, H_ + .5, 'plain', RS2, y, 8); F = fr[1]; lo = 1.1; m = tuple(min(.6, x * 1.12) for x in RS2); NV = tuple(SG4['admf'][5]); L = F.W
    for q in fr: q.zone(0, 0, q.W, q.H, 'brick', (.21, .075, .05)) if q is not F else None
    F.zone(L * .60, 0, L, H_ + lo + .5, 'ashlar', (.175, .086, .055)); F.zone(0, lo + 5.2, L * .60, H_ + lo + .5, 'ashlar', (.175, .086, .055)); fr[2].zone(0, 0, 1.2, q.H, 'ashlar', (.175, .086, .055)); cornice(F, lo + 4.95, .30, .30, k=2); cornice(F, lo + 8.15, .45, .38, k=2); F.box('plain', 0, L * .60, lo + 8.6, lo + 8.95, -.25, .1, tuple(.7 * v for v in RS2), .8, 'flrt', dens=6); F.box('plain', L * .60, L, lo + 8.6, lo + 9.5, -.25, .1, tuple(.7 * v for v in RS2), .8, 'flrt', dens=6)
    for a, w in ((1.0, 2.1), (4.2, 2.9), (8.3, 2.9)): bowwin(c, F, a, w, lo + 5.45, lo + 7.95, lo + 5.52, lo + 5.52, .22, use=('ioff', 'ioff')) if 0 else (lambda: (glaze(c, F, a, lo + 5.4, w, 2.5, 3, 'inight', .3, SWH, .10, rail=1.75, lc=COOL, mul=.06), F.box('plain', a - .15, a + w + .15, lo + 7.9, lo + 8.12, 0, .14, m, .5, 'flrtu', dens=6)))()
    [F.box('plain', a, a + .55, lo + 5.25, lo + 8.15, 0, .12, m, .5, 'flr', dens=6) for a in (.25, 3.4, 7.4, 11.4)]; glaze(c, F, L * .60 + 3.0, lo + 5.4, 1.9, 2.6, 1, 'inight', .25, SWH, .16, rail=1.8, lc=COOL, mul=.07); [F.box('plain', p, q, lo + 5.2, lo + 8.1, 0, .10, m, .5, 'flrt', dens=6) for p, q in ((L * .60 + 2.7, L * .60 + 3.0), (L * .60 + 4.9, L * .60 + 5.2))]
    s1 = L * .60 - .1; F.zone(0, 0, s1, lo + 4.9, 'plain', (.020, .026, .085)); k = 5; w = (s1 - .4) / k
    for i in range(k): glaze(c, F, .2 + i * w + .1, lo + .55 if i != 2 else lo + .08, w - .2, 2.45 if i != 2 else 2.92, 2 if i != 2 else 1, 'inight', .35, (.018, .025, .09), .14, door=0 if i == 2 else None, lc=(.7, .6, 1.), mul=.07); i in (0, 1, 3, 4) and F.box('trim', .2 + i * w + w * .3, .2 + i * w + w * .62, lo + 1.0, lo + 2.2, -.10, -.08, [(.75, .60, .08), (.10, .45, .16), (.55, .10, .30), (.80, .45, .06)][i if i < 2 else i - 1], .1, 'f', dens=8)
    sign3(c, F, 'admw', .25, lo + 3.15, s1 - .5, .78, .04, .5); F.box('trim', 0, s1, lo + 3.95, lo + 4.85, 0, .22, NV, .2, 'flrtu', dens=8); sign3(c, F, 'admf', .05, lo + 4.0, s1 - .1, .80, .23, .7); F.box('trim', s1 + .1, L - .3, lo + 4.15, lo + 4.92, 0, .12, NV, .2, 'flrtu', dens=7)
    x = L * .60 + 3.4; F.box('trim', x, x + 1.25, lo + 1.55, lo + 3.45, 0, .06, NV, .2, 'flrtu', dens=8); sign3(c, F, 'adms', x, lo + 1.55, 1.25, 1.9, .065, .4); F.box('trim', x + 2.3, x + 2.85, lo + 2.2, lo + 2.75, 0, .03, (.62, .60, .56), .2, 'flrtu', dens=7)
    rows(c, fr[2], lo, lo + H_, 4.1, 1.3, 1.5, 4.0, 'win2', 'kit', (.5, .5, .48), 1.4); fin(fr); cap_(c, pts, y + KH + H_ * S, 'felt', (.10, .10, .105)); rimmed(c, fr, H_, (.13, .08, .055)); NIGHT and [W.pts.append((F.P(z, lo + 3.6, 1.5), (.8, .75, 1.), .9)) for z in (3., 9.)]

# ---------------------------------------- the shopping centre's south end: mustard brick over a white band to the west, purple brick round the yard, shops along Sylvania Way
PUR, BUFP, MUSP = (.082, .046, .047), (.285, .205, .125), (.250, .150, .062); BLK = (.022, .023, .026)
def sdoor(c, F, u, w, h=2.25, col=BLK, fr=None):
    """a steel door or a pair of them, set back between brick piers"""
    lo = F.lo; slabdoor(c, F, u, lo + .06, w, h, col, 2 if w > 1.3 else 1, .28, enter=False)
@landm(118929633)
def l_mallSp(c):
    used = set(); done = set(); r = c.r
    def back(c, F, lo, top):
        """the walls of the yard: buff below, purple-brown above, black doors between the piers"""
        h = min(2.75, (top - lo) * .62); F.zone(0, 0, F.W, lo + h, 'brick', BUFP); F.zone(0, lo + h, F.W, F.H, 'brick', PUR); F.box('brick', 0, F.W, lo + h, lo + h + .10, 0, .03, tuple(.7 * v for v in PUR), .5, 'fu', dens=5); u = .9
        while u < F.W - 1.6:
            q = r.random(); w = r.choice([1.0, 1.7, 1.7, 2.6])
            if q < .72 and u + w < F.W - .5 and c.open(F, u + w / 2, lo + 1, 1.2): sdoor(c, F, u, w, 2.3) if w < 2 else shutterb(c, F, u, lo + .05, w, 2.35, (.06, .062, .068)); r.random() < .3 and F.box('trim', u + w / 2 - .25, u + w / 2 + .25, lo + h + .35, lo + h + .85, 0, .03, (.55, .53, .36), .3, 'flrtu', dens=6)
            elif q > .9: F.box('metal', u, u + .6, lo + h + .4, lo + h + .75, 0, .05, (.30, .29, .28), .4, 'flrtu', dens=5)
            u += w + r.choice([.9, 1.1, 2.4])
        NIGHT and F.W > 6 and [c.w.pts.append((F.P(x, lo + h, 1.1), (1, .80, .52), .9)) for x in np.arange(3, F.W - 1, 11.)]
    def west(c, F, lo, top):
        """the long wall to Kilbowie Road"""
        F.zone(0, 0, F.W, lo + 2.75, 'brick', (.205, .148, .095)); F.zone(0, lo + 3.5, F.W, F.H, 'brick', MUSP); F.zone(0, lo + 2.75, F.W, lo + 3.5, 'clad', (.62, .63, .62)); F.box('trim', 0, F.W, lo + 3.46, lo + 3.54, 0, .06, (.42, .42, .41), .3, 'ftu', dens=4); L = F.W
        for i, u in enumerate(np.arange(3.0, L - 12, 5.6)):
            if not c.open(F, u, lo + 1, 1.2): continue
            i % 3 == 2 and F.box('metal', u - .7, u + .7, lo + 2.95, lo + 3.3, 0, .06, (.32, .33, .33), .4, 'flrtu', dens=6)
            sdoor(c, F, u, (1.9, 1.3, 1.1)[i % 3], 2.3) if i % 4 != 3 else F.box('brick', u - .5, u + 2.8, lo, lo + 1.7, 0, 1.2, (.085, .060, .050), .5, 'flrt', dens=5)
            i % 2 and F.box('metal', u + 1.5, u + 3.2, lo + 5.4, lo + 6.5, 0, .04, (.36, .33, .26), .5, 'flrtu', dens=5); i == 2 and F.box('trim', u + 2.6, u + 4.8, lo + 3.9, lo + 5.0, 0, .04, (.55, .53, .50), .3, 'flrtu', dens=6)
        if L > 30: sign3(c, F, 'clydw', L - 13.5, lo + 4.9, 4.6, 1.7, .03, .5); sign3(c, F, 'icel', L - 7.4, lo + 5.1, 2.5, .95, .06, .6); F.box('trim', L - 7.45, L - 4.95, lo + 5.08, lo + 6.02, 0, .05, tuple(SG4['icel'][5]), .1, 'flrtu', dens=6); shutterb(c, F, L - 6.6, lo + .05, 3.4, 3.2, (.05, .052, .056)); F.box('trim', L - 11.2, L - 10.0, lo + .06, lo + 2.8, -.02, .03, BLK, .2, 'flrt', dens=6)
        NIGHT and [c.w.pts.append((F.P(x, lo + 2.6, 1.3), (1, .85, .62), 1.1)) for x in np.arange(5, L, 12.)]
    def shops(c, F, lo, top):
        """along the pedestrian street: glass from pier to pier under a flat canopy"""
        F.zone(0, 0, F.W, F.H, 'brick', PUR); n = max(1, round(F.W / 7.4)); w = F.W / n; F.box('trim', -.1, F.W + .1, lo + 3.05, lo + 3.42, 0, 1.9, (.46, .46, .44), .4, 'flrtu', dens=5)
        for i in range(n):
            p = F.P((i + .5) * w, 0, -4.)[[0, 2]]; nm = poi_at(*p, 9., used=used); q = r.random(); col = r.choice([(.05, .052, .058), (.03, .10, .20), (.33, .03, .04), (.10, .10, .11), (.05, .16, .12)])
            if q < .14 and not nm: shutterb(c, F, i * w + .4, lo + .1, w - .8, 2.5, (.32, .33, .34))
            else: glaze(c, F, i * w + .35, lo + .12, w - .7, 2.45, max(4, round(w / 1.3)), r.choice(['imkt', 'icafe', 'ibarber', 'ibake', 'iclass']), .6, r.choice([(.10, .105, .11), (.55, .56, .56)]), door=1, lc=r.choice([COOL, WRM]), span=3)
            F.box('trim', i * w + .2, (i + 1) * w - .2, lo + 2.62, lo + 3.04, 0, .16, col, .2, 'flrtu', dens=7); nm and (used.add(nm), name_sign(c, F, nm, (i + .5) * w, lo + 2.64, w * .7, .38, .18)); 0 < i and F.box('brick', i * w - .3, i * w + .3, lo, lo + 3.05, 0, .10, BUFP, .4, 'flr', dens=6)
        m_ = F.P(F.W / 2, 0, 0); 'icel' not in done and m_[2] < 1752 and F.W > 14 and (done.add('icel'), F.box('trim', F.W * .5 - 2.2, F.W * .5 + 2.2, lo + 3.42, lo + 4.2, 1.6, 1.75, tuple(SG4['icel'][5]), .1, 'flrtu', dens=7), sign3(c, F, 'icel', F.W * .5 - 2.1, lo + 3.45, 4.2, .72, 1.76, .6))
        NIGHT and [c.w.pts.append((F.P((i + .5) * w, lo + 2.9, 1.6), WRM, 1.0)) for i in range(n)]
    def chalm(c, F, lo, top):
        """the end on Chalmers Street: old doors, the pink poster, a window on the corner, a pale band along the top"""
        L = F.W; F.zone(0, 0, L, F.H, 'brick', PUR); F.box('plain', -.05, L + .05, top - .95, top + .05, 0, .12, (.40, .39, .365), .8, 'flrtu', dens=6)
        if L > 10: slabdoor(c, F, .9, lo + .05, 1.9, 2.35, (.05, .058, .045), 2, .22, enter=False); F.box('trim', 4.0, 7.9, lo + .85, lo + 3.35, 0, .10, (.03, .03, .032), .2, 'flrtu', dens=7); sign3(c, F, 'poster', 4.05, lo + .9, 3.8, 2.4, .11, .5); glaze(c, F, L - 4.0, lo + .5, 3.6, 2.3, 4, 'ibake', .5, (.05, .10, .06), .10, lc=WRM, span=2)
        elif L > 3: slabdoor(c, F, L * .4, lo + .05, 1.2, 2.3, BLK, 1, .8, enter=False)
    def face(c, F, lo, top, outer, main):
        if F.W < 1.: F.zone(0, 0, F.W, F.H, 'brick', PUR); return
        m = F.P(F.W / 2, 0, 0); x, z, nx, nz = m[0], m[2], F.N[0], F.N[2]
        if not outer: F.zone(0, 0, F.W, F.H, 'clad', (.36, .36, .35)); return
        if nx < -.7 and z < 1711 and x < 541: return west(c, F, lo, top)
        if nz < -.7 and z < 1672: F.zone(0, 0, F.W, lo + 2.9, 'brick', BUFP); F.zone(0, lo + 3.6, F.W, F.H, 'brick', MUSP); F.zone(0, lo + 2.9, F.W, lo + 3.6, 'clad', (.62, .63, .62)); F.lo = lo; F.W > 14 and 0 not in done and (done.add(0), vault(c, F, F.W * .5 - 4., 11., lo + 3.7, 18, 'Clyde Shopping Centre')); return
        if nz > .7 and 1769 < z < 1778 and x < 541: return chalm(c, F, lo, top)
        if nx > .7 and 1733 < z and x < 548: return shops(c, F, lo, top)
        if nx < -.7 and z > 1733 and 546 < x < 553: return shops(c, F, lo, top)
        if x < 532 and z > 1711:
            if nx < -.7 and z > 1755 or nx < -.7 and F.P(F.W, 0, 0)[2] > 1768:   # the bookmaker's end: all purple brick
                L = F.W; cut = max(0., min(L, (1755 - F.P(0, 0, 0)[2]) / (F.P(L, 0, 0)[2] - F.P(0, 0, 0)[2] + 1e-6) * L)); F.zone(cut, 0, L, F.H, 'brick', PUR); F.zone(0, 0, cut, lo + 2.75, 'brick', BUFP); F.zone(0, lo + 2.75, cut, F.H, 'brick', PUR)
                for i, u in enumerate(np.arange(1.0, cut - 2.0, 2.75)): sdoor(c, F, u, (1.7, 1.0, 1.7, 1.2)[i % 4], 2.35)
                if L < 9: return
                sign3(c, F, 'ladb', cut + 2.2, lo + 2.15, 2.7, .82, .08, .5); F.box('trim', cut + 2.15, cut + 4.95, lo + 2.12, lo + 3.0, 0, .07, tuple(SG4['ladb'][5]), .2, 'flrtu', dens=6); slabdoor(c, F, cut + .4, lo + .05, 1.2, 2.3, (.03, .06, .04), 1, .25, enter=False)
                [F.box('metal', u, u + .5, lo + 3.0, lo + 3.45, 0, .05, (.42, .42, .42), .3, 'flrtu', dens=6) for u in np.arange(cut + 6.2, L - .8, 3.1)]; L - cut > 9 and slabdoor(c, F, L - 4.2, lo + .05, 1.9, 2.35, BLK, 2, .2, enter=False); [(c.w.cyl('trim', F.P(u + a, 0, .9), F.P(u + a, lo + (.95 if a else 1.05), .9), .05 * S, .05 * S, (.42, .07, .05), 7, dens=5)) for u in (L - 4.7, L - 2.1) for a in (0, .55)]; F.box('metal', 1.5, 3.4, lo + 3.05, lo + 4.1, 0, .04, (.62, .60, .56), .3, 'flrtu', dens=6); return
            return back(c, F, lo, top)
        F.zone(0, 0, F.W, lo + 2.9, 'brick', BUFP); F.zone(0, lo + 2.9, F.W, F.H, 'brick', PUR); rows(c, F, lo + 2.8, top, 3.1, 1.6, 1.1, 4.4, 'win2', 'kit', (.10, .105, .11), .9) if top - lo > 6 else None
        F.W > 9 and [sdoor(c, F, u, 1.7) for u in np.arange(3., F.W - 3, 9.) if c.open(F, u + .8, lo + 1, 1.2)]
    blockwork(c, dict(mat='brick', col=PUR, face=face, par=.45, cope=(.26, .25, .24), roof=lambda c, h, t, a: ('felt', (.13, .13, .135))))
# ---------------------------------------- The Shipyard, Boss Pizza, Dojo 54 and the Candy Box in one block of brown brick
@landm(511990754)
def l_shipyard(c):
    BB, OR = (.245, .165, .098), (.41, .235, .135); MAR = (.135, .026, .044); SHU = (.085, .088, .094); DK = (.026, .027, .030); st = [0]
    def uw(F, x, v, w=1.45, h=1.45, sg=None):
        """a dark metal window in a frame of orange brick"""
        n = 6; [F.box('brick', a, b, v + (h + .1) * j / n, v + (h + .1) * (j + .55) / n, 0, .03, OR, .3, 'flrtu', dens=6) for j in range(n) for a, b in ((x - w / 2 - .22, x - w / 2), (x + w / 2, x + w / 2 + .22))]; F.box('brick', x - w / 2 - .15, x + w / 2 + .15, v + h, v + h + .26, 0, .05, OR, .3, 'flrtu', dens=6); F.box('brick', x - w / 2 - .15, x + w / 2 + .15, v - .22, v, 0, .07, OR, .3, 'flrtu', dens=6)
        glaze(c, F, x - w / 2, v, w, h, 1, 'inight', .3, DK, .12, rail=.32, lc=COOL, mul=.075); sg and sign3(c, F, sg, x - w / 2 + .1, v + .36, w - .2, h - .45, -.10, .4)
    def shutwin(F, u, w, v0, v1): F.box('trim', u - .06, u + w + .06, v0 - .05, v1 + .06, 0, .03, DK, .2, 'flrtu', dens=6); shutterb(c, F, u, v0, w, (v1 - v0) * .76, SHU, .06); F.box('trim', u, u + w, v0 + (v1 - v0) * .76, v1, .0, .035, (.040, .043, .048), .2, 'f', dens=6)
    def boss(F, a, b, lo, top, left):
        """the pizza shop: pale orange brick piers, dark shutters, the long red board"""
        F.zone(a, 0, b, lo + 3.05, 'brick', (.42, .245, .140)); F.box('trim', a + .3, b - .15, lo + 3.12, lo + 4.05, 0, .14, tuple(SG4['bossw'][5]), .2, 'flrtu', dens=7)
        if left: sign3(c, F, 'bossw', a + .3, lo + 3.12, b - a - .5, .93, .15, .5); shutterb(c, F, a + .5, lo + .06, 3.7, 2.75, (.15, .155, .165), .14); n = 5; u0 = a + 5.0; w = (b - .5 - u0) / n; [shutwin(F, u0 + i * w + .22, w - .44, lo + .75, lo + 2.8) for i in range(n)]
        else: sign3(c, F, 'boss2', a + .3, lo + 3.12, b - a - .5, .93, .15, .5); n = 3; w = (b - a - .5) / n; [shutwin(F, a + .3 + i * w + .24, w - .48, lo + .75, lo + 2.8) for i in range(n)]
    def pub(F, a, b, lo, doors):
        """the pub: maroon panelling and shutters under a cream board"""
        F.zone(a, 0, b, lo + 3.0, 'plain', MAR); F.box('trim', a - .1, b + .1, lo + 2.98, lo + 3.92, 0, .32, (.035, .010, .014), .2, 'flrtu', dens=6); F.box('trim', a, b, lo + 3.04, lo + 3.86, .32, .345, tuple(SG4['shipy'][5]), .25, 'flrt', dens=7); n = max(2, round((b - a) / 2.45)); w = (b - a) / n
        for i in range(n + 1): x = a + i * w; [F.box('trim', max(a, x - .24), min(b, x + .24), lo + p, lo + q, 0, d, MAR, .3, 'flrt', dens=6) for p, q, d in ((.02, .7, .20), (.7, 2.98, .13))]
        for i in range(n):
            x = a + i * w + .30; z = w - .60
            if doors and i == n - 1 - 0 and 0 or doors and i == 0: slabdoor(c, F, x, lo + .05, z, 2.35, tuple(1.5 * v for v in MAR), 2, .30, 0); F.box('trim', x, x + z, lo + 2.42, lo + 2.95, 0, .02, SHU, .3, 'flrt', dens=6)
            elif doors: shutterb(c, F, x, lo + .55, z, 2.4, SHU, .08); F.box('trim', x, x + z, lo + .08, lo + .5, 0, .06, tuple(1.2 * v for v in MAR), .3, 'flrt', dens=6)
            else: glaze(c, F, x, lo + .95, z, 1.95, 2, 'ipub', .55, (.03, .012, .014), .10, lc=WRM, mul=.06)
        NIGHT and c.w.pts.append((F.P((a + b) / 2, lo + 3.0, 1.4), WRM, 1.1))
    def face(c, F, lo, top, outer, main):
        L = F.W; H_ = top - lo
        if not outer or L < 1.2: return
        F.lo = lo; m = F.P(L / 2, 0, 0); x, z = m[0], m[2]; nw = dirF(F, (.18, -.98)); ww = dirF(F, (-.98, -.16)); ee = dirF(F, (.99, .16))
        for v in (top - .75, top - 1.75): F.box('brick', 0, L, v, v + .26, 0, .025, OR, .3, 'ftu', dens=6)
        if nw > .8 and L > 20:                                                    # Chalmers Street, east on the left: the pub, a close, the pizza shop
            p1 = 12.2; pub(F, .25, p1, lo, True); sign3(c, F, 'shipy', .4, lo + 3.06, p1 - .4, .80, .35, .45); [swan(c, F, u, lo + 4.05) for u in (1.6, 4.4, 7.2, 10.)]; slabdoor(c, F, p1 + .75, lo + .05, 1.15, 2.6, (.012, .012, .013), 1, .75, enter=False); [F.box('brick', a, b, lo, top, 0, .06, OR if i else tuple(1.1 * v for v in BB), .3, 'flr', dens=6) for i, (a, b) in enumerate(((p1 + 2.7, p1 + 3.3), (p1 + 3.3, p1 + 3.6)))]
            boss(F, p1 + 3.6, L, lo, top, True); [uw(F, u, lo + 4.55) for u in (2.3, 5.0, 9.6)]; b0 = p1 + 3.6; uw(F, b0 + 4.6, lo + 4.55, 1.35, 1.45, 'fitw'); [uw(F, L - u, lo + 4.55, 1.2, 1.35) for u in (1.2, 3.0, 4.8)]; F.box('trim', L - 3.4, L - .5, lo + 6.15, lo + 7.35, .02, .10, tuple(SG4['dojo5'][5]), .2, 'flrtu', dens=6); sign3(c, F, 'dojo5', L - 3.3, lo + 6.2, 2.7, 1.1, .11, .4)
            pts = [(b0, .55)] + [(b0 - 2.2 * t, .55 * (1 - math.sin(t * math.pi / 2)) + .02) for t in np.linspace(.1, 1, 6)]                                        # the parapet sweeps up over the pizza shop
            F.box('brick', b0, L, top + .3, top + .85, -.28, .0, BB, .3, 'flrt', dens=5); c.w.poly('brick', [F.P(L, top, -.28), F.P(b0, top, -.28), F.P(b0, top + .85, -.28), F.P(L, top + .85, -.28)], BB, dirt=.4, dens=4); F.box('trim', b0 - .02, L + .04, top + .85, top + .95, -.32, .05, (.42, .40, .36), .3, 'flrtu', dens=5)
            for (u1, h1), (u0, h0) in zip(pts, pts[1:]): c.w.poly('brick', [F.P(u0, top + .28, .0), F.P(u1, top + .28, .0), F.P(u1, top + .3 + h1, .0), F.P(u0, top + .3 + h0, .0)], BB, dirt=.4, dens=6, two=True); c.w.poly('trim', [F.P(u0, top + .3 + h0, .05), F.P(u1, top + .3 + h1, .05), F.P(u1, top + .3 + h1, -.3), F.P(u0, top + .3 + h0, -.3)], (.42, .40, .36), dirt=.3, dens=5)
        elif ww > .8 and L > 7 and x < 501:                                       # Kilbowie Road
            boss(F, 0, L * .60, lo, top, False); [F.box('trim', a, b, lo + p, lo + q, 0, .04, (.60, .59, .56), .3, 'flrtu', dens=6) for a, b, p, q in ((.7, .78, 4.5, 6.4), (2.62, 2.7, 4.5, 6.4), (.7, 2.7, 4.5, 4.58), (.7, 2.7, 6.32, 6.4))]
            for u, g in ((L * .46, 'fitw'), (L * .63, None), (L * .80, 'boxw')): uw(F, u, lo + 4.55, 1.3, 1.45, g)
            u = L * .72; shutterb(c, F, u, lo + .06, 2.1, 2.55, (.50, .51, .52), .12); F.box('trim', u - .2, u + 2.3, lo + 2.75, lo + 3.7, 0, .10, tuple(SG4['dojo5'][5]), .2, 'flrtu', dens=6); sign3(c, F, 'dojo5', u - .15, lo + 2.77, 2.4, .92, .11, .4); NIGHT and c.w.pts.append((F.P(2., lo + 3., 1.6), (1, .7, .5), 1.0))
        elif nw > .8 and L > 5 and 517 < x < 526: pub(F, .1, L - .1, lo, False); [uw(F, u, lo + 4.55, 1.2, 1.4) for u in (L * .3, L * .72)]
        elif nw > .8 and L > 3 and 522 < x < 527: shutterb(c, F, L * .5 - .1, lo + .06, 1.5, 2.6, (.05, .065, .045), .3); uw(F, L * .32, lo + 4.55, 1.0, 1.4); sign3(c, F, 'candy', .1, lo + 2.75, L * .42, .5, .05, .4)
        elif x > 526 and (ee > .8 and L > 4 or dirF(F, (.85, -.52)) > .8 and L > 3):       # the Candy Box: a side with the door and a canted front with the window
            sd = ee > .8; a, b = .35, L - .35; F.zone(0, 0, L, lo + .55, 'brick', (.42, .245, .140)); F.box('trim', a, b, lo + 2.7, lo + 3.65, 0, .13, tuple(SG3['candy'][5]), .2, 'flrtu', dens=7); sign3(c, F, 'candy', a, lo + 2.72, b - a, .92, .14, .5); F.box('trim', a, b, lo + 2.35, lo + 2.68, 0, .10, (.035, .028, .024), .2, 'flrtu', dens=6)
            if sd: glaze(c, F, a + .1, lo + .55, (b - a) * .55, 1.8, 2, 'imkt', .65, DK, .10, lc=COOL, span=2); slabdoor(c, F, a + (b - a) * .62, lo + .05, 1.05, 2.25, (.02, .022, .03), 1, .35, .4)
            else: glaze(c, F, a + .1, lo + .55, b - a - .2, 1.8, 3, 'imkt', .65, DK, .10, lc=COOL, span=3)
            sign3(c, F, 'candw', a + .15, lo + .6, min(3.0, (b - a) * (.5 if sd else .92)), .72, -.075, .3); uw(F, L / 2, lo + 4.55, 1.45 if not sd else 1.2, 1.45); NIGHT and c.w.pts.append((F.P(L / 2, lo + 2.6, 1.3), COOL, 1.1))
        elif L > 6 and dirF(F, (-.16, .98)) > .5: rows(c, F, lo, top, 3.6, 1.3, 1.2, 4.2, 'win2', 'kit', DK, 1.1)
    blockwork(c, dict(mat='brick', col=BB, face=face, par=.3, cope=(.40, .33, .25), roof=lambda c, h, t, a: ('felt', (.10, .10, .105))))
# ---------------------------------------- Clydebank station: the ticket hall up on the bank
@landm(1390458495)
def l_stnhall(c):
    pts = [(562.46, 1829.42), (555.40, 1823.87), (552.43, 1827.68), (559.53, 1833.22)]; y = min(q[2] for q in c.b['seg']); BK, NV = (.30, .225, .150), tuple(SG4['stnclyd'][5]); H_ = 3.3; fr = walls(c, pts, H_ + .7, 'brick', BK, y, 7); FE, FN, FW, FS = fr; lo = 1.1
    for F in fr: F.box('plain', -.12, F.W + .12, lo - 3.2, lo + .25, -.02, .14, (.26, .25, .235), .9, 'flrt', dens=5); F.box('trim', -.35, F.W + .35, lo + H_ - .1, lo + H_ + .72, -.1, .36, NV, .2, 'flrtu', dens=6); F.box('metal', -.1, F.W + .1, lo + H_ - .35, lo + H_ - .1, 0, .10, (.40, .41, .42), .3, 'flrtu', dens=6)
    sign3(c, FE, 'stnclyd', FE.W - 9.0, lo + H_ - .02, 8.6, .66, .375, .6); sign3(c, FN, 'stnclyd', .1, lo + H_ - .02, FN.W - .2, .5, .375, .6); glaze(c, FN, .5, lo + .15, FN.W - 1.2, 2.75, 4, 'inight', .75, (.52, .53, .54), .12, door=2, lc=COOL, span=4); glaze(c, FE, FE.W - 3.1, lo + .9, 2.6, 2.0, 2, 'inight', .75, (.52, .53, .54), .12, lc=COOL, span=2); [window(c, F, F.W * t - .6, lo + 1.3, 1.2, 1.1, 'win2', 'kit', (.10, .12, .2)) for F, t in ((FW, .25), (FW, .6), (FS, .5))]
    fin(fr); cap_(c, pts, y + KH + (H_ + .70) * S, 'felt', (.16, .165, .17)); NIGHT and [c.w.pts.append((F.P(F.W * t, lo + 2.9, 1.2), COOL, 1.2)) for F, t in ((FE, .8), (FN, .5))]

# ---------------------------------------- the foot of Kilbowie Road, west side: the red tenement, the funeral director's stone cottage, the slate-hung block behind
def reface(c, d):
    """turn a building's own axes so that its front looks along d"""
    d = np.array(d, float); d = d / np.linalg.norm(d); c.U = np.array([d[1], -d[0]]); c.b = dict(c.b, d=d); return c
RSK = (.30, .135, .088)
@landm(1150044486)
def l_tenk(c):
    """three storeys of red sandstone over shops: canted bays at the ends and shallow ones between, roughcast gables, long chimney heads"""
    reface(c, (.986, .164)); a0, a1, t0, t1 = bbox(c); y = min(q[2] for q in c.b['seg']); W = c.w; E_ = 10.7; f, y, lo = c.box4(a0, a1, t0, t1 - .1, E_, 'plain', RSK, dens=(9, 5, 5, 5), y=y); F, Rr, B, Lf = f; L = F.W; m = tuple(min(.6, x * 1.16) for x in RSK); dk = tuple(x * .5 for x in RSK); FR = (.035, .032, .032); GB = (.33, .150, .085); fh = 3.35; g1 = lo + 3.95
    for q in (Rr, Lf, B): q.zone(0, 0, q.W, q.H, 'dash', GB)
    [q.box('plain', 0, q.W, lo + v, lo + v + .10, 0, .06, dk, .5, 'ftu', dens=5) for q in (Rr, Lf) for v in (3.75, 7.1)]
    def pane(G, u, v, w, h): glaze(c, G, u, v, w, h, 1, 'inight', .35, FR, .13, rail=h * .30, lc=WRM, mul=.06); c.r.random() < .5 and G.box('trim', u + .07, u + w - .07, v + h * .34, v + h - .06, -.135, -.11, (.50, .49, .46), .2, 'f', dens=5); [G.box('plain', a, b, v - .02, v + h, 0, .05, m, .4, 'flr', dens=6) for a, b in ((u - .16, u), (u + w, u + w + .16))]
    def flat_(u, w2, n):                                                        # one or two sashes in a plain wall, under a small cornice on the first floor
        for j in range(2):
            v = g1 + j * fh + .55; x0 = u - w2 / 2
            for i in range(n): pane(F, x0 + i * (w2 / n) + .12, v, w2 / n - .24, 1.95)
            F.box('plain', x0 - .1, x0 + w2 + .1, v - .16, v, 0, .12, m, .5, 'flrtu', dens=6); j == 0 and F.box('plain', x0 - .2, x0 + w2 + .2, v + 2.1, v + 2.38, 0, .26, dk, .6, 'flrtu', dens=6)
    def bay(u, w, d, cant):                                                     # a bay two floors high on the shop's cornice, with its own little cornices
        P = [(u - w / 2, 0.), (u - w / 2 + cant, d), (u + w / 2 - cant, d), (u + w / 2, 0.)]; b0, b1 = g1 - .1, lo + E_
        for k, ((a, da), (b, db)) in enumerate(zip(P, P[1:])):
            G = Frame(W, F.P(a, 0, da)[[0, 2]], F.P(b, 0, db)[[0, 2]], F.P(0, 0, 0)[1], b1, 'plain', RSK, .5, 8); G.lo = lo; G.holes.append((-.1, -.1, G.W + .1, b0)); ww = G.W
            for j in range(2):
                v = g1 + j * fh + .55; nn = 2 if k == 1 and ww > 1.9 else 1; wn = (ww - .2) / nn
                ww > .75 and [pane(G, .1 + i * wn + .12, v, wn - .24, 1.95) for i in range(nn)]
                G.box('plain', -.02, ww + .02, v + 2.12, v + 2.42, 0, .20, dk, .7, 'flrtu', dens=6); G.box('plain', -.01, ww + .01, v - .18, v, 0, .10, m, .5, 'flrtu', dens=6)
            G.box('plain', -.03, ww + .03, b1 - .30, b1, 0, .16, dk, .6, 'flrtu', dens=6); G.finish()
        for v, up_ in ((b0, 0), (b1, 1)): q = [F.P(a, v, z) for a, z in P]; W.poly('plain' if not up_ else 'slate', q if up_ else q[::-1], dk if not up_ else SLT, dirt=.5, dens=4)
    k = L / 31.; [bay(*z) for z in ((2.1 * k, 3.3, .85, .8), (12.3 * k, 2.6, .30, .35), (18.0 * k, 2.6, .30, .35), (L - 2.1 * k, 3.3, .85, .8))]; [flat_(*z) for z in ((5.7 * k, 1.9, 2), (8.4 * k, 1.1, 1), (10. * k, .0, 0), (15.2 * k, 1.9, 2), (21.0 * k, 1.9, 2), (23.4 * k, 1.1, 1), (25.7 * k, 1.9, 2)) if z[2]]; [pipe(c, F, x * k, lo + 3.6, lo + E_ - .2, (.05, .045, .04)) for x in (7.2, 13.95, 22.3)]
    # the shops, south to north
    F.zone(0, 0, L, lo + 3.75, 'plain', (.25, .135, .10)); F.box('trim', 0, L, lo + 3.62, lo + 3.92, 0, .42, (.035, .034, .034), .4, 'flrtu', dens=6); U_ = [(9.2, 'carcen', dict(ins='iclass', fr=(.03, .031, .034), sc=(.27, .15, .115), stall=.95, door='m', n=6, lit=.55)), (1.8, '|', dict(dc=(.035, .028, .024), dh=2.6)), (6.0, 'constit', dict(ins='ioff', fr=(.03, .031, .034), sc=(.25, .135, .10), door='m', stall=.8)), (1.7, '|', dict(dc=(.05, .035, .03), dh=2.6)), (4.4, '-', dict(shut='win', sh=(.05, .052, .058), col=(.04, .038, .036), stall=.7, sc=(.25, .135, .10))), (4.2, 'nailb', dict(ins='ibarber', fr=(.10, .12, .13), sc=(.25, .135, .10), stall=.8)), (3.7, 'kwind', dict(ins='ioff', fr=(.03, .031, .034), sc=(.03, .031, .034), stall=.6))]; rowof(c, F, .2, L - .2, lo, U_, gap=.35, h=2.62, fh=.86)
    [F.box('trim', x, x + 1.6, lo + 1.0, lo + 2.0, -.10, -.075, (.42, .46, .55), .1, 'f', dens=7) for x in (.6, 6.6)]
    F.box('plain', -.03, L + .03, lo + E_ - .34, lo + E_, 0, .22, dk, .6, 'flrtu', dens=6); [door(c, B, L * t, lo + .1, 1., 2.1, (.05, .07, .05), light=False) for t in (.25, .6)]; [window(c, B, L * (i + .5) / 9 - .55, lo + .9 + j * fh, 1.1, 1.6, 'wins', 'kit', FR) for i in range(9) for j in range(3)]; [window(c, q, q.W * .62, lo + 4.6 + j * fh, .5, 1.3, 'win1', 'bath', FR) for q in (Rr, Lf) for j in range(2) if q is not (Rr if Rr.N[2] < 0 else Lf)]
    fin(f); D_ = t1 - t0; pitched(c, f, lo + E_, 3.5, 'slate', (.082, .080, .084), .16, 's', vcol=(.10, .06, .045), fasc=False); [chimney(c, F, u, -D_ / 2, lo + E_ + 2.3, 2.5, 3.4, .9, 'brick', (.27, .10, .06), 6, along=False) for u in (.5, L - .5)]; [chimney(c, F, u, -D_ * .5, lo + E_ + 2.7, 1.9, 3.0, .85, 'brick', (.27, .10, .06), 6, along=False) for u in (L * .30, L * .70)]
    c.xm and lights(c, F, .1, L - .1, lo + 3.95, .45)
@landm(1388556071)
def l_mccolgan(c):
    """the funeral director's: one storey of blond stone under a big hipped slate roof, dark sashes and oval signs"""
    reface(c, (.987, .162)); P0 = np.array(c.b['poly'].exterior.coords); q = P0 - c.b['cen']; a, t = q @ c.U / S, q @ c.b['d'] / S; a0, a1, t1 = a.min(), a.max(), t.max(); BS = (.33, .270, .180); m = tuple(min(.6, x * 1.12) for x in BS); W = c.w; y = min(z[2] for z in c.b['seg']); FR = (.045, .038, .034); E_ = 3.5
    def win_(G, u, v=1.05, w=1.0, h=1.75): glaze(c, G, u - w / 2, G.lo + v, w, h, 1, 'inight', .35, FR, .16, rail=h * .5, lc=WRM, mul=.065); [G.box('ashlar', p, q_, G.lo + v - .02, G.lo + v + h, 0, .05, m, .4, 'flr', dens=6) for p, q_ in ((u - w / 2 - .18, u - w / 2), (u + w / 2, u + w / 2 + .18))]; G.box('ashlar', u - w / 2 - .2, u + w / 2 + .2, G.lo + v - .18, G.lo + v, 0, .10, m, .5, 'flrtu', dens=6)
    def brd(G, u): G.box('trim', u - .48, u + .48, G.lo + 1.35, G.lo + 2.95, 0, .05, tuple(SG4['mccol'][5]), .2, 'flrtu', dens=7); sign3(c, G, 'mccol', u - .47, G.lo + 1.36, .94, 1.58, .055, .45)
    f, y, lo = c.box4(a0, a1, t1 - 20., t1, E_, 'ashlar', BS, dens=(9, 7, 5, 7), y=y)      # the front range, along the road, and the wing behind it
    F, Rr, B, Lf = f; L = F.W
    for G in f: G.box('ashlar', -.03, G.W + .03, lo, lo + .85, 0, .09, tuple(.88 * x for x in BS), .8, 'flrt', dens=6); G.box('ashlar', -.05, G.W + .05, lo + 3.05, lo + 3.25, 0, .10, m, .5, 'flrtu', dens=6); G.box('trim', -.25, G.W + .25, lo + 3.3, lo + 3.52, 0, .34, (.035, .032, .030), .4, 'flrtu', dens=6)
    slabdoor(c, F, L * .42 - .55, lo + .12, 1.1, 2.55, (.03, .028, .028), 2, .3, .4); win_(F, L * .24); win_(F, L * .64); [brd(F, u) for u in (L * .10, L * .80)]; S_ = max((Rr, Lf), key=lambda G: -G.N[2]); O_ = Lf if S_ is Rr else Rr; k0 = 0 if S_.P(0, 0, 0)[0] > S_.P(S_.W, 0, 0)[0] else 1
    X = lambda u, G: u if k0 == 0 else G.W - u
    brd(S_, X(1.1, S_)); [win_(S_, X(u, S_)) for u in (2.9, 6.0, 9.2, 12.4, 15.6)]; [win_(O_, u) for u in np.arange(2.5, O_.W - 2, 3.4)]; [win_(B, u) for u in (B.W * .3, B.W * .7)]
    [F.box('plain', u - .5, u + .5, lo + .72, lo + .98, .05, .30, (.10, .13, .05), .3, 'flrt', dens=6) for u in (L * .24, L * .64)]
    fin(f); roof(c, Lf, L, lo + E_, 2.9, .38, .3, 'slate', (.100, .098, .094), hip=(L * .5, L * .5), fasc=False, vcol=(.06, .058, .056)); chimney(c, Lf, 10.5, -L / 2, lo + E_ + 2.3, 1.7, 1.5, .8, 'ashlar', BS, 4); c.solidp = 1
    if a1 - a0 > 0 and t.min() < t1 - 21: g, _, l2 = c.box4(a0 + .3, a0 + 7.5, t.min(), t1 - 20., 3.3, 'ashlar', tuple(.9 * x for x in BS), dens=(4, 5, 4, 5), y=y); [win_(z, u) for z in (g[1], g[3]) for u in np.arange(1.6, z.W - 1, 3.2)]; fin(g); roof(c, g[3], g[0].W, l2 + 3.3, 2.0, .3, .2, 'slate', (.100, .098, .094), hip=(2.5, 2.5), fasc=False)
def l_mansard(c):
    """a buff-brick ground floor under a storey hung with dark slates that leans in"""
    BB, SLT_ = (.27, .195, .12), (.042, .043, .046); b = c.b; y = min(q[2] for q in b['seg']); pts = [tuple(p) for p in list(b['poly'].simplify(.6).exterior.coords)[:-1]]; pg = Polygon(pts); fr = walls(c, pts, 2.9, 'brick', BB, y, 5); lo = 1.1; W = c.w; o = pg.buffer(.55 * S, join_style=2); i_ = pg.buffer(-1.1 * S, join_style=2); T_ = 6.9
    for F in fr:
        if F is None or F.W < 2.5: continue
        n = max(1, round(F.W / 3.6)); [window(c, F, F.W * (k + .5) / n - .8, lo + 1.0, 1.6, 1.25, 'win3', 'kit', (.10, .105, .11)) for k in range(n)]; F.box('trim', -.3, F.W + .3, lo + 2.75, lo + 3.0, 0, .55, (.05, .05, .052), .3, 'flrtu', dens=5)
        a, e = F.P(-.35, lo + 2.95, .55), F.P(F.W + .35, lo + 2.95, .55); a2, e2 = F.P(.9, lo + T_, -1.0), F.P(F.W - .9, lo + T_, -1.0); W.poly('slate', [a, e, e2, a2], SLT_, dirt=.4, dens=5); k2 = max(1, round(F.W / 5.2))
        for k in range(k2):
            u = F.W * (k + .5) / k2; F.W > 4 and (F.box('trim', u - .8, u + .8, lo + 4.2, lo + 5.7, -.5, .22, (.30, .30, .30), .3, 'flrtu', dens=6), F.box('trim', u - .68, u + .68, lo + 4.32, lo + 5.58, .22, .235, (.035, .045, .055), .1, 'f', dens=6))
        F.box('trim', .85, F.W - .85, lo + T_ - .05, lo + T_ + .22, -1.05, -.9, (.07, .07, .072), .3, 'flrtu', dens=5)
    fin([F for F in fr if F]); q = i_ if i_.geom_type == 'Polygon' else max(i_.geoms, key=lambda g: g.area); cap_(c, list(q.exterior.coords)[:-1], y + KH + T_ * S, 'felt', (.10, .10, .105))
LANDM[1150044487] = LANDM[1388556072] = l_mansard
# ---------------------------------------- the new houses round Rosebank Street: red brick, charcoal windows, thin flat canopies, some with their gables to the street
RBN, CHN = (.290, .108, .062), (.040, .047, .054); TLN = (.066, .070, .075)
NEWR = {1368177718: ((1, .0), [('g', 8.7), ('n', 5.8), ('n', 5.8), ('n', 5.7), ('g', 9.0)]), 1388556070: ((.985, .17), [('g', 4.78)] * 4)}
for _i in (1368177714, 1368177715, 1368177716, 1368177717, 1368177719, 1368177720, 1368177721, 1368177722, 1388556064, 1388556069): NEWR[_i] = (None, None)
NEWC = {}
def l_newred(c):
    fd, U_ = NEWR[c.b['id']]; reface(c, fd if fd else c.b['d']); a0, a1, t0, t1 = bbox(c); L = a1 - a0; y = min(q[2] for q in c.b['seg']); W = c.w; r = c.r
    if t1 - t0 > L * 1.15: reface(c, (-c.b['d'][1], c.b['d'][0])); a0, a1, t0, t1 = bbox(c); L = a1 - a0
    if not U_: n = max(2, round(L / 5.3)); U_ = [('n' if 0 < i < n - 1 or r.random() < .4 else 'e', L / n) for i in range(n)]
    tot = sum(w for _, w in U_); u0 = a0; c.wall = RBN; lo = 1.1; first = 0
    for i, (k, w) in enumerate(U_):
        w = w * L / tot; x0, x1 = u0, u0 + w; u0 = x1; c.splits.append((x0, x1)); H_ = 8.1 if k == 'g' else 5.05; col = V(NEWC.get(c.b['id'], RBN), r, .04); back = t0 if k == 'g' else max(t0, t1 - 9.2); f, _, lo = c.box4(x0, x1, back, t1 if k != 'n' or fd is None else t1 - .02, H_, 'brick', col, dens=(9, 6, 6, 6), y=y); F, Rr, B, Lf = f; fl = i % 2; X = lambda u, ww: w - u - ww if fl else u; g = lo + .12; wide = k == 'g' and w > 7
        door(c, F, X(.7, .95), g, wall=col, col=CHN); window(c, F, X(w - 2.6, 1.9), g + .75, 1.9, 1.25, 'win3', 'live', CHN) if k != 'g' else window(c, F, X(w - 2.2, .8), g + 1.35, .8, .65, 'win1', 'bath', CHN); cw = (.35, w - .35) if not wide else (.35, 6.6); q = sorted((X(cw[0], 0), X(cw[1], 0))); F.box('trim', q[0], q[1], g + 2.42, g + 2.55, 0, .75, CHN, .2, 'flrtu', dens=6); [F.box('trim', x - .03, x + .03, g + 2.0, g + 2.42, 0, .5, CHN, .2, 'flr', dens=5) for x in (q[0] + .1, q[1] - .1)]; F.box('metal', X(1.95, .42), X(1.95, .42) + .42, g + .9, g + 1.5, 0, .14, (.10, .12, .13), .3, 'flrt', dens=6)
        if k == 'g':
            window(c, F, X(w - 1.9 if not wide else w - 3.2, 1.2), g + 3.55, 1.2, 1.3, 'win2', 'live', CHN); u = X(1.3 if not wide else 2.0, 1.05); glaze(c, F, u, g + 2.85, 1.05, 2.05, 1, 'inight', .5, CHN, .10, lc=WRM, mul=.08); [F.box('trim', u - .2, u + 1.25, g + v, g + v + .05, .02, .16, (.03, .031, .034), .2, 'flrtu', dens=6) for v in (2.80, 3.85)]; [W.cyl('trim', F.P(x, g + 2.82, .13), F.P(x, g + 3.88, .13), .012 * S, .012 * S, (.03, .031, .034), 4, dens=4, occ=False) for x in np.linspace(u - .17, u + 1.22, 11)]
            [window(c, F, X(x, 1.1), g + 6.2, 1.1, 1.25, 'win2', 'bed', CHN) for x in ((1.25, w - 1.85 - .0) if not wide else (2.0, w - 3.1))]; rs = w / 2 * (.86 if not wide else .72)
            for z in (Rr, Lf): c.open(z, z.W * .5, lo + 1.5) and [window(c, z, z.W * t - .4, g + v, .8, 1.0, 'win1', 'bath', CHN) for t, v in ((.62, 3.6),)] if not wide else None
            [window(c, B, w * t - .55, g + v, 1.1, 1.2, 'win2', 'bed', CHN) for t in (.28, .72) for v in (.8, 3.5, 6.2)]; fin(f); pitched(c, f, lo + H_, rs, 'tile', TLN, .16, 't', vcol=CHN, fasc=False)
            for z in (F,): [W.poly('trim', [z.P(a, lo + H_ + ha - .24, .17), z.P(e, lo + H_ + he - .24, .17), z.P(e, lo + H_ + he + .05, .17), z.P(a, lo + H_ + ha + .05, .17)], CHN, dirt=.2, dens=6, two=True) for a, ha, e, he in ((-.16, -.12, w / 2, rs), (w / 2, rs, w + .16, -.12))]
        else:
            [window(c, F, X(x, 1.0), g + 3.15, 1.0, 1.2, 'win2', 'bed', CHN) for x in (.7, w - 2.1)]; [window(c, B, w * t - .6, g + v, 1.2, 1.2, 'win2', 'kit', CHN) for t in (.28, .72) for v in (.8, 3.2)]; fin(f); pitched(c, f, lo + H_, 2.7, 'tile', TLN, .30, 's', vcol=CHN, fasc=True)
            if r.random() < .35: G = F; D_ = Rr.W; p0 = lambda u, t: G.P(u, lo + H_ + (t - .0) * 2.7 / (D_ / 2) + .10, -t); W.poly('glass', [p0(w * .25, .9), p0(w * .75, .9), p0(w * .75, 2.7), p0(w * .25, 2.7)], (0, 0, 0), uv=[(0, 0), (.02, 0), (.02, .02), (0, .02)], dens=4)
        pipe(c, F, w - .08, lo, lo + H_ - .15, CHN)
        # a step in the ground or the roofline leaves a grey sheet-clad cheek, as built
    return c
for _i in NEWR: LANDM[_i] = l_newred
# ---------------------------------------- Montrose Street: the police office, reclad in charcoal and navy, over its old brown brick skirt
def tri(c, F, a, va, b, vb, v0, col, mat=None, d=0.):
    """the piece of wall between a level line at v0 and a sloping top"""
    c.w.poly(mat or F.mat, [q for q in (F.P(a, v0, d), F.P(b, v0, d), F.P(b, vb, d) if vb > v0 + .01 else None, F.P(a, va, d) if va > v0 + .01 else None) if q is not None], col, dirt=.4, dens=6, off=F.off)
def seams(F, us, vs, col, v0=0., v1=None):
    v1 = v1 or F.H; [F.box('trim', u - .012, u + .012, v0, v1, 0, .012, col, .3, 'f', dens=4) for u in us]; [F.box('trim', 0, F.W, v - .012, v + .012, 0, .012, col, .3, 'f', dens=4) for v in vs]
@landm(329967736)
def l_police(c):
    W = c.w; y = min(q[2] for q in c.b['seg']); lo = 1.1; CH, NV, BR = (.088, .090, .100), (.044, .064, .148), (.150, .092, .068); DF = (.018, .019, .022); r = c.r
    A, B, C, D = (767.0, 1286.3), (778.2, 1288.3), (774.4, 1310.3), (763.6, 1308.3); TALL = Polygon([A, B, C, D]); LH, TH_ = 4.7, 14.3
    # the skirt: brown brick, one storey, pipes and little boxes on it
    LOWP = c.b['poly'].union(Polygon([(777.5, 1289.6), (787.0, 1291.9), (784.7, 1303.0), (776.5, 1301.4)])).buffer(.05).buffer(-.05); pts = [tuple(p) for p in list(LOWP.simplify(.25).exterior.coords)[:-1]]; fr = walls(c, pts, LH + .5, 'brick', BR, y, 7)
    for F in fr:
        if F is None: continue
        m = F.P(F.W / 2, 0, .3)[[0, 2]]
        if TALL.contains(Point(m)): continue
        F.box('trim', -.04, F.W + .04, lo + LH + .42, lo + LH + .60, -.3, .09, (.24, .25, .255), .4, 'flrtu', dens=5); n = int(F.W / 7)
        for i in range(n): x = (i + .5) * F.W / n; c.open(F, x, lo + 1) and (W.cyl('trim', F.P(x, lo - .3, .08), F.P(x, lo + LH + .3, .08), .055 * S, .055 * S, (.10, .13, .19), 6, dens=4), F.box('trim', x - .10, x + .10, lo + LH + .1, lo + LH + .34, 0, .18, (.10, .13, .19), .3, 'flrtu', dens=5), F.box('plain', x + 1.6, x + 1.85, lo + 3.7, lo + 3.88, 0, .14, (.62, .62, .58), .3, 'flrtu', dens=5))
        east = F.N[0] > .8; west = F.N[0] < -.8
        if F.W > 6 and not east: rows(c, F, lo, lo + LH, 4.5, 1.6, 1.1, 3.4, 'win2', 'live', (.20, .22, .26), 1.6)
        if east and F.W > 12: glaze(c, F, 3.2, lo + .55, 1.05, 2.15, 1, 'inight', .1, (.03, .07, .22), .08, door=0); F.box('trim', 3.25, 4.2, lo + .6, lo + 2.62, -.07, -.03, (.030, .075, .26), .3, 'f', dens=7); steps(c, F, 3.0, lo + .55, 1.5, 3); [F.box('metal', x, x + 1.0, lo + .25, lo + 1.15, .10, .48, (.50, .51, .50), .4, 'flrtu', dens=6) for x in (9.2, 13.6)]
    fin([F for F in fr if F]); cap_(c, pts, y + KH + (LH + .02) * S, 'felt', (.13, .135, .14))
    # plant on the low roof
    for (x, z), (a, b, h) in (((781.4, 1298.0), (2.6, 1.6, 1.3)), ((780.6, 1304.0), (1.2, 1.2, .9)), ((756.0, 1306.0), (1.8, 1.2, 1.0)), ((781.8, 1293.4), (1.0, 1.0, .8))): u = np.array([.17, -.985]); p = np.array([x, z]); G = Frame(W, p + u * a / 2 * S * -1, p + u * a / 2 * S, y + KH + LH * S, 1, 'metal', (.42, .43, .43)); G.box('metal', 0, a, 0, h, -b / 2, b / 2, (.42, .43, .43), .4, 'flrt', dens=6); W.poly('metal', [G.P(a, 0, -b / 2), G.P(0, 0, -b / 2), G.P(0, h, -b / 2), G.P(a, h, -b / 2)], (.42, .43, .43), dens=5)
    # the four-storey block: bands of charcoal cladding with ribbons of window between
    ft = walls(c, [A, B, C, D], TH_ + .35, 'trim', CH, y, 6); FN, FE, FSo, FWe = ft
    for F in ft:
        seams(F, [F.W * k / max(2, round(F.W / 3.2)) for k in range(1, max(2, round(F.W / 3.2)))], [lo + v for v in (7.6, 10.9, 13.8)], (.022, .023, .027), lo + LH if F is not FN else 0); F.box('trim', -.05, F.W + .05, lo + TH_ + .2, lo + TH_ + .36, -.25, .08, (.085, .088, .095), .3, 'flrtu', dens=5)
    for F in (FE, FWe):
        flip = F is FWe
        for v in (5.25, 8.45, 11.65):
            L = F.W; q = lambda a, w: L - a - w if flip else a
            glaze(c, F, q(.5, 7.2), lo + v + .75, 7.2, .62, 8, 'ioff', .25, DF, .10, lc=COOL, mul=.06); u0 = 8.0; k = 5; w = (L - u0 - 3.6 - .2) / k if F is FE else (L - u0 - .5) / k
            F.zone(q(7.7, w * k + .4), lo + v - .10, q(7.7, w * k + .4) + w * k + .4, lo + v + 1.62, 'trim', DF)
            for i in range(k):
                x = q(u0 + i * w, w - .22); glaze(c, F, x, lo + v, w - .22, 1.5, 3, 'ioff', .4 if r.random() < .5 else .12, DF, .06, rail=1.12, lc=COOL, mul=.055)
                for j in range(3):
                    if r.random() < .55: a_ = x + j * (w - .22) / 3 + .06; F.box('trim', a_, a_ + (w - .22) / 3 - .1, lo + v + r.choice([.12, .5, .9]), lo + v + 1.44, -.05, -.02, (.50, .51, .49), .2, 'f', dens=6)
    for v in (5.6, 8.8, 12.0): glaze(c, FN, 2.2 if FN.P(2, 0, 0)[0] < 771 else FN.W - 4.6, lo + v, 2.2, .75, 3, 'ioff', .3, DF, .08, lc=COOL, mul=.06)
    fin(ft); cap_(c, [A, B, C, D], y + KH + TH_ * S, 'felt', (.10, .105, .11))
    # the navy tower at the street end, badge near the top
    T = [(771.4, 1285.2), (778.9, 1286.55), (778.15, 1291.0), (770.65, 1289.65)]; tw_ = walls(c, T, 17.6, 'trim', NV, y, 6)
    for F in tw_: seams(F, [F.W * k / max(1, round(F.W / 2.0)) for k in range(1, max(1, round(F.W / 2.0)))], [lo + 2.05 * k for k in range(1, 9)], (.012, .020, .060)); F.box('trim', -.04, F.W + .04, lo + 17.45, lo + 17.66, -.2, .06, (.020, .032, .085), .3, 'flrtu', dens=5)
    for F in (tw_[1], tw_[0]): F.box('trim', F.W / 2 - 1.05, F.W / 2 + 1.05, lo + 14.6, lo + 16.7, 0, .16, (.030, .080, .32), .2, 'flrtu', dens=8); sign3(c, F, 'polb', F.W / 2 - 1.0, lo + 14.65, 2.0, 2.0, .165, .8)
    fin(tw_); cap_(c, T, y + KH + 17.45 * S, 'felt', (.06, .07, .10)); [W.cyl('metal', (x, y + KH + 17.4 * S, z), (x, y + KH + h * S, z), .03 * S, .02 * S, (.3, .3, .3), 5, dens=3) for x, z, h in ((771.6, 1288.9, 20.4), (772.2, 1289.2, 19.2), (770.9, 1289.4, 18.9))]
    # the way in from the street: a dark canopy with the name on it
    p, q = np.array([767.6, 1285.35]), np.array([771.2, 1285.95]); G = wf(c, p, q, (.18, -.98), 3.6, 'trim', DF, y, 7); glaze(c, G, .5, lo + .05, G.W - 1.0, 2.5, 3, 'ioff', .7, DF, .1, door=1, lc=COOL, mul=.07); G.box('trim', -.1, G.W + .1, lo + 2.65, lo + 3.45, 0, .9, (.030, .045, .11), .3, 'flrtu', dens=7); sign3(c, G, 'polf', .1, lo + 2.70, G.W - .2, .70, .91, .8); G.finish(); G.box('trim', 0, G.W, lo + 3.45, lo + 3.6, -.8, .9, (.03, .035, .05), .3, 'flrt', dens=5); NIGHT and W.pts.append((G.P(G.W / 2, lo + 2.4, .8), COOL, 1.6))
    return c
# ---------------------------------------- the long red sandstone terrace across the road: eighteen houses in mirrored pairs
def sandterr(c, P0, P1, n, SO=(.172, .076, .051), DP=8.6):
    W = c.w; r = c.r; lo = 1.1; P0, P1 = np.array(P0, float), np.array(P1, float); u = (P1 - P0) / np.linalg.norm(P1 - P0); out = np.array([-u[1], u[0]]); w = np.linalg.norm(P1 - P0) / n; E_, RS = 3.15, 4.15; SL, TL = (.082, .084, .092), (.070, .058, .050); c.wall = SO
    for k in range(n):
        a, b = P0 + u * w * k, P0 + u * w * (k + 1); y = float(np.mean([hgt.h1(*(a + (b - a) * t + out * .6)) for t in (.1, .5, .9)])) + (.10 if k % 2 else 0) + .02 * (n - k); col = V(SO, r, .06); L = w / S; back = [(q - out * DP * S) for q in (a, b)]; c.splits.append((k * L, (k + 1) * L))
        F = wf(c, a, b, out, E_, 'ashlar', col, y, 8); B_ = wf(c, back[1], back[0], -out, E_, 'harl', (.40, .36, .30), y, 6); q = [wf(c, back[0], a, -u, E_, 'harl', (.34, .29, .23), y, 6), wf(c, b, back[1], u, E_, 'harl', (.34, .29, .23), y, 6)]; Lf, Rr = q; m = tuple(min(.6, x * 1.18) for x in col); dk = tuple(.55 * x for x in col); rc = r.choice([SL, SL, TL, (.060, .062, .068)]); sl = RS / (DP / 2)
        fin((B_, Lf, Rr)); f4 = [F, Rr, B_, Lf]; dep = lambda v: -(v - E_) / sl
        # doors side by side in the middle under one long lintel
        for s_ in (-1, 1):
            x = L / 2 + s_ * .78 - .48; dc = r.choice([(.62, .62, .60), (.03, .03, .033), (.10, .03, .035), (.02, .05, .035), (.05, .055, .07), (.60, .59, .55)]); door(c, F, x, lo + .30, .96, 2.1, dc); F.box('plain', x - .16, x, lo + .3, lo + 2.75, 0, .05, m, .4, 'flr', dens=6); F.box('plain', x + .96, x + 1.12, lo + .3, lo + 2.75, 0, .05, m, .4, 'flr', dens=6); F.box('plain', x - .1, x + 1.06, lo - .2, lo + .30, 0, .5, (.24, .22, .19), .5, 'flrt', dens=5)
        F.box('plain', L / 2 - 1.75, L / 2 + 1.75, lo + 2.78, lo + 2.95, 0, .34, dk, .8, 'flrtu', dens=6); [F.box('plain', L / 2 + s_ * 1.5 - .1, L / 2 + s_ * 1.5 + .1, lo + 2.42, lo + 2.78, 0, .24, dk, .7, 'flr', dens=6) for s_ in (-1, 1)]; pipe(c, F, L / 2, lo, lo + E_ - .1)
        cen = (2.12, L - 2.12); WH_ = UP; F.finish()
        # canted bays, two windows high, each under its own half-timbered gable
        for j, x in enumerate(cen):
            hw_, d_, ca = 1.62, .78, .74; PP = [(x - hw_, 0.), (x - hw_ + ca, d_), (x + hw_ - ca, d_), (x + hw_, 0.)]; tp = E_ + 2.12; g0 = F.P(0, 0, 0)[1]; TR = r.choice([(.020, .026, .024), (.62, .62, .60), (.022, .055, .040), (.10, .035, .025), (.020, .021, .024)])
            for i, ((p, dp), (q_, dq)) in enumerate(zip(PP, PP[1:])):
                G = Frame(W, F.P(p, 0, dp)[[0, 2]], F.P(q_, 0, dq)[[0, 2]], g0, lo + tp, 'ashlar', col, .5, 8); G.lo = lo; ww = G.W; g_ = .24 if i == 1 else .16
                for v, h in ((.78, 1.72), (E_ + .30, 1.52)): glaze(c, G, g_, lo + v, ww - 2 * g_, h, 1, 'inight', .5 if r.random() < .5 else .1, WH_, .13, rail=h * .62, lc=WRM, mul=.075); r.random() < .6 and G.box('trim', g_ + .1, ww - g_ - .1, lo + v + h * r.choice([.12, .5]), lo + v + h - .1, -.125, -.10, (.52, .50, .46), .2, 'f', dens=5); G.box('plain', .02, ww - .02, lo + v - .14, lo + v, 0, .09, m, .5, 'flrtu', dens=6)
                G.box('plain', -.01, ww + .01, lo + E_ - .12, lo + E_ + .06, 0, .07, m, .5, 'flrtu', dens=6); G.finish()
            for s_, e in ((-1, x - hw_), (1, x + hw_)): t = [F.P(e, lo + E_ - .05, 0), F.P(e, lo + tp, 0), F.P(e, lo + tp, dep(tp) - .1), F.P(e, lo + E_ - .05, .0)][:3]; W.poly('slate', t if s_ > 0 else t[::-1], rc, dirt=.4, dens=6, two=True)
            gw, ap, fd, vb = hw_ + .30, tp + 1.72, d_ + .16, tp - .06; sp = [F.P(x - gw, lo + vb, fd), F.P(x + gw, lo + vb, fd), F.P(x + gw, lo + vb, 0), F.P(x - gw, lo + vb, 0)]; W.poly('trim', sp[::-1], tuple(.8 * v for v in TR), dirt=.3, dens=5)
            tim = r.random() < .8; W.poly('plain' if tim else 'slate', [F.P(x - gw, lo + vb, fd - .06), F.P(x + gw, lo + vb, fd - .06), F.P(x, lo + ap, fd - .06)], (.50, .455, .36) if tim else (.060, .062, .068), dirt=.4, dens=7)
            if tim:
                for tx in (-.95, -.48, 0, .48, .95):                            # the fan of dark timbers
                    a_, b0 = np.array([x + tx * .38, lo + vb]), np.array([x + tx * .98, lo + vb + (ap - vb) * (1 - abs(tx) * .98 / gw) - .16]); e = np.array([b0[1] - a_[1], -(b0[0] - a_[0])]); e = e / np.linalg.norm(e) * .055; W.poly('trim', [F.P(*(a_ - e), fd - .045), F.P(*(a_ + e), fd - .045), F.P(*(b0 + e), fd - .045), F.P(*(b0 - e), fd - .045)], (.035, .028, .022), dens=6, two=True)
            F.box('trim', x - gw, x + gw, lo + vb - .02, lo + vb + .14, fd - .06, fd - .01, TR, .3, 'flrtu', dens=6)
            for s_ in (-1, 1):                                                  # roof of the gable, running back into the main roof, and its boards
                e0, e1 = x + s_ * (gw + .10), x; v0, v1 = lo + vb - .10, lo + ap + .02; t = [F.P(e0, v0, fd + .10), F.P(e1, v1, fd + .10), F.P(e1, v1, dep(v1 - lo) - .1), F.P(e0, v0, dep(v0 - lo) - .1)]; W.poly('slate', t if np.cross(t[1] - t[0], t[2] - t[0])[1] > 0 else t[::-1], rc, dirt=.5, dens=6); W.poly('trim', [t[0] - Y * .05, t[1] - Y * .05, t[2] - Y * .05, t[3] - Y * .05][::1 if np.cross(t[1] - t[0], t[2] - t[0])[1] < 0 else -1], TR, dens=4); z = [F.P(e0, v0 - .20, fd + .11), F.P(e1, v1 - .20, fd + .11), F.P(e1, v1 + .04, fd + .11), F.P(e0, v0 + .04, fd + .11)]; W.poly('trim', z if s_ < 0 else z[::-1], TR, dirt=.2, dens=6)
        # the little white dormer the two houses share
        x, dw, v0, v1, va = L / 2, .92, 3.62, 4.72, 5.42; dd = dep(v0) + .12; sg_ = r.random()
        if sg_ < .82:
            G = Frame(W, F.P(x - dw, 0, dd)[[0, 2]], F.P(x + dw, 0, dd)[[0, 2]], F.P(0, 0, 0)[1], lo + v1, 'trim', UP, .3, 8); G.lo = lo; G.holes.append((-.1, -.1, 2 * dw + .1, lo + v0 - .15)); [glaze(c, G, q_, lo + v0 + .16, .62, .80, 1, 'inight', .3, UP, .05, lc=WRM, mul=.08) for q_ in (.20, 2 * dw - .82)]; G.finish(); W.poly('trim', [G.P(0, lo + v1, 0), G.P(2 * dw, lo + v1, 0), G.P(dw, lo + va, 0)], UP, dirt=.3, dens=7)
            for s_, e in ((-1, 0), (1, 2 * dw)): t = [G.P(e, lo + v0 - .15, 0), G.P(e, lo + v1, 0), G.P(e, lo + v1, dep(v1) - dd - .1)]; W.poly('slate', t if s_ > 0 else t[::-1], rc, dens=6, two=True)
            for s_ in (-1, 1): e0 = dw + s_ * (dw + .16); t = [G.P(e0, lo + v1 - .12, .16), G.P(dw, lo + va + .03, .16), G.P(dw, lo + va + .03, dep(va) - dd - .1), G.P(e0, lo + v1 - .12, dep(v1 - .12) - dd - .1)]; W.poly('slate', t if np.cross(t[1] - t[0], t[2] - t[0])[1] > 0 else t[::-1], rc, dirt=.5, dens=6, two=True); z = [G.P(e0, lo + v1 - .26, .17), G.P(dw, lo + va - .13, .17), G.P(dw, lo + va + .06, .17), G.P(e0, lo + v1 - .08, .17)]; W.poly('trim', z if s_ < 0 else z[::-1], UP, dirt=.2, dens=6)
        # roof, ends, chimneys on the wall between one pair and the next
        [gable(c, z, RS) for z in (Lf, Rr)]; roof(c, F, DP, lo + E_, RS, .16, .02, 'slate', rc, vcol=(.05, .05, .055), breaks=[(x - 1.62, x + 1.62) for x in cen]); gutter(c, B_, 0, L, lo + E_ - .16 * sl, .16); chimney(c, F, L, -DP / 2, lo + E_ + RS - .5, 1.35, 1.9, .62, 'brick', (.27, .10, .06), 6, along=False); k == 0 and chimney(c, F, .1, -DP / 2, lo + E_ + RS - .5, 1.35, 1.9, .62, 'brick', (.27, .10, .06), 6, along=False)
        # the kitchen wing the pair share at the back
        o0, o1, dp_ = L / 2 - 2.7, L / 2 + 2.7, 3.9; R_ = [F.P(o0, 0, -DP), F.P(o1, 0, -DP), F.P(o1, 0, -DP - dp_), F.P(o0, 0, -DP - dp_)]; R_ = [q_[[0, 2]] for q_ in R_]; oh = 3.0; g3 = [wf(c, R_[2], R_[3], -out, oh, 'harl', (.40, .36, .30), y, 6), wf(c, R_[3], R_[0], -u, oh, 'harl', (.40, .36, .30), y, 6), wf(c, R_[1], R_[2], u, oh, 'harl', (.40, .36, .30), y, 6)]; Bk = g3[0]
        [window(c, Bk, x, lo + 1.0, 1.1, 1.1, 'win2', 'kit') for x in (.6, Bk.W - 1.7)]; [door(c, z, z.W * .5 - .4, lo + .2, .9, 2.0) for z in g3[1:]]; [window(c, B_, x, lo + 1.0, 1.2, 1.2, 'win2', 'live') for x in (.8, L - 2.0)]; fin(g3); gable(c, Bk, 2.2, col=(.40, .36, .30)); vr = lo + oh + 2.2
        for s_, e0 in ((-1, -.15), (1, Bk.W + .15)): t = [Bk.P(e0, lo + oh - .08, .15), Bk.P(Bk.W / 2, vr, .15), Bk.P(Bk.W / 2, vr, -dp_ - 1.9), Bk.P(e0, lo + oh - .08, -dp_ - .05)]; W.poly('slate', t if np.cross(t[1] - t[0], t[2] - t[0])[1] > 0 else t[::-1], rc, dirt=.5, dens=5)
        W.solids.append([list(map(float, q_)) for q_ in R_])
    return c
@landm(1157749349)
def l_montrose(c): return sandterr(c, [741.1, 1261.25], [810.3, 1272.35], 9)
# ---------------------------------------- the pale roughcast flats below the police office: two slabs set side by side, each with a roof that climbs to the middle
def l_monflats(c):
    W = c.w; b = c.b; y = min(q[2] for q in b['seg']); lo = 1.1; CO_ = V((.50, .43, .335), c.r, .03); pg = b['poly'].simplify(.2); m = np.array(pg.minimum_rotated_rectangle.exterior.coords)[:4]; e = np.array(list(pg.exterior.coords)[:-1]); ed = max(((np.linalg.norm(q - p), tuple((q - p) / np.linalg.norm(q - p))) for p, q in zip(e, np.roll(e, -1, 0))))[1]; u = np.array(ed); v = np.array([-u[1], u[0]]); cen = b['cen']; s, t = (e - cen) @ u, (e - cen) @ v; tm = 0.
    for sg in (1, -1):
        sl_ = pg.intersection(Polygon([cen + u * a + v * z for a, z in ((-40, 0), (40, 0), (40, sg * 40), (-40, sg * 40))]))
        q = (np.array(sl_.exterior.coords) - cen); ss, tt = q @ u, q @ v; far = max(abs(tt)); ed_ = ss[np.abs(tt) > far - .4]; s0, s1 = ed_.min(), ed_.max(); R_ = [cen + u * a + v * z for a, z in ((s0, sg * far), (s1, sg * far), (s1, 0), (s0, 0))]; EO, ES = 11.1, 12.95; fr = walls(c, R_, EO, 'dash', CO_, y, 6); Fo, F1, Fi, F0 = fr
        for F in (F1, F0): o_ = np.linalg.norm(F.P(0, 0, 0)[[0, 2]] - (R_[1] if F is F1 else R_[0])) < .3; tri(c, F, 0, F.H if o_ else F.H + ES - EO, F.W, F.H + ES - EO if o_ else F.H, F.H, CO_)
        tri(c, Fi, 0, Fi.H + ES - EO, Fi.W, Fi.H + ES - EO, Fi.H, CO_)
        for F, xs in ((Fo, [F_ * Fo.W for F_ in (.09, .27, .46, .64, .83)]), (F1, (F1.W * .24, F1.W * .72)), (F0, (F0.W * .24, F0.W * .72))):
            for f_ in range(4):
                for i, x in enumerate(xs): vv = lo + .75 + f_ * 2.68; window(c, F, x - .58, vv, 1.14, 1.2, 'win2', 'live' if i % 2 else 'bed', UP) and None; F.box('plain', x - .64, x + .62, vv - .22, vv, 0, .10, (.66, .65, .61), .3, 'flrtu', dens=6)
        x = Fi.W - 2.2 if sg > 0 else 1.2; door(c, Fi, x, lo + .1, 1.0, 2.1, (.10, .13, .20)); fin(fr); W.solids.append([list(map(float, p)) for p in R_])
        z = [Fo.P(-.12, lo + EO - .03, .14), Fo.P(Fo.W + .12, lo + EO - .03, .14), Fo.P(Fo.W + .12, lo + ES + .03, -F1.W - .1), Fo.P(-.12, lo + ES + .03, -F1.W - .1)]; W.poly('felt', z if np.cross(z[1] - z[0], z[2] - z[0])[1] > 0 else z[::-1], (.20, .195, .185), dirt=.5, dens=4); DKT = (.115, .095, .075)
        for p, q_ in zip(z, z[1:] + z[:1]): z4 = [p - Y * .2 * S, q_ - Y * .2 * S, q_ + Y * .05 * S, p + Y * .05 * S]; W.poly('trim', z4, DKT, dirt=.3, dens=5, two=True)
        W.cyl('metal', Fo.P(Fo.W * .6, lo + EO + .8, -4), Fo.P(Fo.W * .6, lo + EO + 2.4, -4), .02 * S, .02 * S, (.4, .4, .4), 4, dens=3)
    return c
for _i in (1368177678, 1368177679, 1368177684, 1368177685): LANDM[_i] = l_monflats

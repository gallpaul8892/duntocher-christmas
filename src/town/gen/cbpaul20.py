# ================================================= the main street of Old Kilpatrick against street pictures, 2 January (exec'd after cbpaul19.py)
WHT20, GRY20, BNR20 = (.60, .59, .555), (.345, .335, .305), (.105, .080, .064)
# ---- red sandstone tenements at Gavinburn Street and below the bridge
_ten17((1197459717, 1197459718, 1197459719), (.330, .150, .100), 0, 1, 3)
_ten17((1157306788,), (.365, .165, .108), 0, 1, 4); B17[1157306788]['tn']['gab'] = ('ashlar', (.345, .160, .106))
# ---- two-storey terraces in ashlar: windows in pairs, a hooded door in the middle of every house, slates
def l_terr20(ST, DR, doors=((.12, .03, .025), (.55, .54, .50))):
    def g(c):
        a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); H = 6.7; L = a1 - a0; D_ = t1 - t0; n = max(1, round(L / 10.6)); w = L / n; f, _, lo = c.box4(a0, a1, t0, t1, H, 'ashlar', ST, dens=(9, 5, 5, 5), y=y); F, Rr, B, Lf = f; c.wall = ST; [z.zone(0, 0, z.W, lo + H, 'rubble', tuple(.9 * v for v in ST)) for z in (Rr, B, Lf)]
        def sash(q, x, v, h, ww=.92): q.zone(x - ww / 2 - .2, v - .2, x + ww / 2 + .2, v + h + .24, 'plain', DR); window(c, q, x - ww / 2, v, ww, h, 'wins', 'live', UP, DR); q.box('plain', x - ww / 2 - .22, x + ww / 2 + .22, v - .2, v - .03, 0, .09, DR, .4, 'flrtu', dens=7)
        for i in range(n):
            X = lambda p: (i + p) * w; [sash(F, X(p) + s_ * .58, lo + v, h) for p in (.20, .80) for s_ in (-1, 1) for v, h in ((.95, 1.85), (4.15, 1.75))]; sash(F, X(.5), lo + 4.15, 1.75, 1.0); F.zone(X(.5) - .85, lo, X(.5) + .85, lo + 2.95, 'plain', DR); slabdoor(c, F, X(.5) - .52, lo + .3, 1.04, 2.1, doors[(c.b['id'] + i) % 2], 1, .25, 1); F.box('plain', X(.5) - 1.15, X(.5) + 1.15, lo + 2.95, lo + 3.2, 0, .5, DR, .4, 'flrtu', dens=7); [F.box('plain', X(.5) + s_ * .98 - .1, X(.5) + s_ * .98 + .1, lo + 2.45, lo + 2.95, 0, .38, DR, .4, 'flru', dens=6) for s_ in (-1, 1)]; F.box('plain', X(.5) - .9, X(.5) + .9, 0, lo + .24, 0, .8, (.30, .285, .25), .5, 'flrt', dens=6)
            [window(c, B, B.W - X(p) - .5, lo + v, 1.0, 1.5, 'wins', us, UP) for p, us in ((.25, 'kit'), (.75, 'bath')) for v in (1.0, 4.1)]
        F.box('plain', 0, L, lo + 3.42, lo + 3.58, 0, .06, DR, .4, 'ftu', dens=6); F.box('plain', -.05, L + .05, lo + H - .3, lo + H, 0, .2, DR, .4, 'flrtu', dens=7); [pipe(c, F, i * w + .1, lo, lo + H - .35) for i in range(n + 1) if i * w + .2 < L]; fin(f); rs = D_ * .31; roof(c, F, D_, lo + H, rs, .25, .05, 'slate', (.088, .086, .088), vcol=DR, fasc=False); gutter(c, F, 0, L, lo + H - .02, .25); gutter(c, B, 0, L, lo + H - .02, .22); [gable(c, z, rs, 'rubble', tuple(.9 * v for v in ST)) for z in (Lf, Rr)]; [chimney(c, F, x, -D_ / 2, lo + H + rs - .7, 1.9, 2.3, .8, 'brick', (.27, .15, .10), 5, along=False) for x in [.45] + [i * w for i in range(1, n)] + [L - .45]]; return c
    return g
LANDM[1197463295] = l_terr20((.300, .225, .150), (.345, .265, .180)); LANDM[1197463296] = l_terr20((.290, .218, .145), (.335, .258, .175)); LANDM[1197463294] = l_terr20((.165, .140, .112), (.215, .185, .150))
# ---- the white house with its little cottage, beside them
def l_wht20(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); D_ = t1 - t0; S0 = c.U[1] > 0; cut = 3.0; SL, BK = (.085, .083, .084), (.050, .048, .046); A = (a0 + cut, a1) if S0 else (a0, a1 - cut); K = (a0, a0 + cut) if S0 else (a1 - cut, a1)
    f, _, lo = c.box4(*A, t0, t1, 5.9, 'harl', WHT20, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = WHT20; L = F.W; [q.zone(0, 0, q.W, lo + .4, 'plain', BK) for q in f]; rt = Rr if (Rr.P(0, 0, 0)[2] + Rr.P(Rr.W, 0, 0)[2]) < (Lf.P(0, 0, 0)[2] + Lf.P(Lf.W, 0, 0)[2]) else Lf; rt.zone(0, lo, rt.W, lo + 5.9, 'rubble', (.28, .225, .16))
    for p in (.28, .72): window(c, F, L * p - .5, lo + 3.75, 1.0, 1.6, 'wins', 'bed', UP, WHT20); F.box('plain', L * p - .65, L * p + .65, lo + 3.55, lo + 3.72, 0, .08, BK, .3, 'flrtu', dens=6)
    window(c, F, L * .28 - .5, lo + .95, 1.0, 1.6, 'wins', 'live', UP, WHT20); F.box('plain', L * .28 - .65, L * .28 + .65, lo + .75, lo + .92, 0, .08, BK, .3, 'flrtu', dens=6); slabdoor(c, F, L * .72 - .5, lo + .3, 1.0, 2.1, (.58, .57, .54), 1, .2, 1); [window(c, B, L * p - .5, lo + v, 1.0, 1.4, 'wins', 'kit', UP) for p in (.3, .7) for v in (1., 3.8)]; fin(f); rs = D_ * .28; roof(c, F, D_, lo + 5.9, rs, .2, .05, 'slate', SL, vcol=BK, fasc=False); gutter(c, F, 0, L, lo + 5.9, .2); [gable(c, q, rs, 'rubble' if q is rt else 'harl', (.28, .225, .16) if q is rt else WHT20) for q in (Lf, Rr)]; [chimney(c, F, x, -D_ / 2, lo + 5.9 + rs - .7, 1.9, 2.0, .8, 'brick', (.26, .16, .11), 4, along=False) for x in (.45, L - .45)]
    k, _, l2 = c.box4(*K, t1 - 6.5, t1 - .3, 2.75, 'harl', WHT20, dens=(7, 5, 5, 5), y=y); k[0].zone(0, 0, k[0].W, l2 + .4, 'plain', BK); window(c, k[0], k[0].W / 2 - .5, l2 + .95, 1.0, 1.3, 'wins', 'kit', UP, WHT20); fin(k); roof(c, k[0], 6.2, l2 + 2.75, 1.7, .15, .0, 'slate', SL, vcol=BK, fasc=False); [gable(c, q, 1.7, 'harl', WHT20) for q in (k[1], k[3])]; return c
LANDM[1197463297] = l_wht20
# ---- the old harled house below the bridge: red margins, twelve-pane sashes, a piended slate roof
def l_mans20(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); D_ = t1 - t0; HL, RD, SL, DK = (.335, .325, .290), (.255, .070, .048), (.075, .075, .080), (.05, .05, .052); H = 6.5; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', HL, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = HL; L = F.W
    def sash(q, x, v, h, w=1.05): q.zone(x - w / 2 - .17, v - .16, x + w / 2 + .17, v + h + .17, 'plain', RD); window(c, q, x - w / 2, v, w, h, 'wins', 'live', UP, RD)
    [sash(F, L * p, lo + v, h) for p in (.20, .50, .80) for v, h in ((.95, 1.8), (4.0, 1.5)) if not (p == .5 and v < 2)]; F.zone(L * .5 - .85, lo, L * .5 + .85, lo + 2.95, 'plain', RD); slabdoor(c, F, L * .5 - .55, lo + .25, 1.1, 2.1, (.035, .035, .04), 1, .22, 1); W.cyl('trim', F.P(L * .5, lo + 3.35, .05), F.P(L * .5, lo + 3.35, .35), .04 * S, .04 * S, DK, 5, dens=4)
    [sash(q, q.W * p, lo + v, h) for q in (Rr, Lf) for p in (.3, .7) for v, h in ((.95, 1.7), (4.0, 1.5))]; [sash(B, L * p, lo + v, 1.5) for p in (.2, .5, .8) for v in (1., 4.)]; [pipe(c, F, x, lo, lo + H - .3) for x in (.15, L - .15)]; fin(f); rs = D_ * .33; roof(c, F, D_, lo + H, rs, .4, .1, 'slate', SL, hip=(D_ * .42, D_ * .42), vcol=DK, fasc=True); gutter(c, B, 0, L, lo + H - .05, .4); return c
LANDM[1157306790] = l_mans20
# ---- the white house next door: black margins, a gabled bay, a low wing towards the bridge
def l_gab20(c):
    W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, BK, RF = (.60, .595, .57), (.040, .040, .042), (.095, .075, .062); A = part20(c, [(-1753.2, 56.6), (-1754.7, 48.6), (-1761.6, 50.1), (-1760.1, 58.0)]); H = 5.9; D_ = A[3] - A[2]; f, _, lo = c.box4(*A, H, 'harl', WT, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = WT; L = F.W; X = lambda p: L * p if F.P(0, 0, 0)[2] > F.P(L, 0, 0)[2] else L * (1 - p)
    def sash(q, x, v, h, w=1.1): q.zone(x - w / 2 - .17, v - .17, x + w / 2 + .17, v + h + .17, 'plain', BK); window(c, q, x - w / 2, v, w, h, 'wins', 'live', UP, BK); q.box('plain', x - w / 2 - .22, x + w / 2 + .22, v - .2, v - .05, 0, .08, BK, .3, 'flrtu', dens=6)
    [q.zone(0, 0, q.W, lo + .3, 'plain', BK) for q in f]; x = X(.22); bw = 3.5; G = Frame(W, F.P(x - bw / 2, 0, .9)[[0, 2]], F.P(x + bw / 2, 0, .9)[[0, 2]], F.P(0, 0, 0)[1], lo + H, 'harl', WT, .4, 7); G.lo = lo; G.zone(0, 0, bw, lo + .3, 'plain', BK); [sash(G, bw / 2 + o, lo + 3.75, 1.6, .8) for o in (-.45, .45)]; G.zone(bw / 2 - 1.4, lo + .55, bw / 2 + 1.4, lo + 3.0, 'plain', BK); [window(c, G, bw / 2 + o - w / 2, lo + .85, w, 1.9, 'wins', 'live', UP, BK) for o, w in ((-.95, .6), (0, .95), (.95, .6))]; G.box('plain', bw / 2 - 1.5, bw / 2 + 1.5, lo + 2.95, lo + 3.12, 0, .3, BK, .3, 'flrtu', dens=6); G.finish()
    [W.poly('harl', z, WT, dirt=.4, dens=6, two=True) for z in ([F.P(u, 0, .9), F.P(u, 0, 0), F.P(u, lo + H, 0), F.P(u, lo + H, .9)] for u in (x - bw / 2, x + bw / 2))]; gable(c, G, 1.9, 'harl', WT); verge_(c, G, lo + H, 1.9, BK, .12)
    for z in ([G.P(-.15, lo + H - .05, .2), G.P(bw / 2, lo + H + 1.98, .2), G.P(bw / 2, lo + H + 1.98, -3.8), G.P(-.15, lo + H - .05, -1.)], [G.P(bw / 2, lo + H + 1.98, .2), G.P(bw + .15, lo + H - .05, .2), G.P(bw + .15, lo + H - .05, -1.), G.P(bw / 2, lo + H + 1.98, -3.8)]): W.poly('slate', up_(z), RF, dirt=.5, dens=6, two=True)
    sash(F, X(.52), lo + 3.9, 1.35, .95); slabdoor(c, F, X(.52) - .5, lo + .25, 1.0, 2.15, BK, 1, .15, 1); F.box('plain', X(.52) - .9, X(.52) + .9, lo + 2.55, lo + 2.75, 0, .55, BK, .3, 'flrtu', dens=6); sash(F, X(.82), lo + 3.9, 1.35); sash(F, X(.82), lo + 1.0, 1.5); [window(c, B, L * p - .5, lo + v, 1.0, 1.3, 'wins', 'kit', UP) for p in (.25, .7) for v in (1., 3.8)]; [q.box('plain', a_, a_ + .28, lo, lo + H, 0, .03, BK, .3, 'f', dens=5) for q in (F,) for a_ in (0, L - .28)]; fin(f); rs = D_ * .30; roof(c, F, D_, lo + H, rs, .3, .1, 'slate', RF, vcol=BK, fasc=True); gutter(c, B, 0, L, lo + H - .05, .3); [gable(c, q, rs, 'harl', WT) for q in (Lf, Rr)]; [chimney(c, F, u, -D_ / 2, lo + H + rs - .7, 1.9, 1.5, .8, 'harl', WT, 4, along=False) for u in (.45, L - .45)]
    K = part20(c, [(-1750.9, 57.0), (-1749.5, 63.3), (-1756.0, 64.5), (-1757.4, 58.2)]); k, _, l2 = c.box4(*K, 2.6, 'harl', WT, dens=(7, 5, 5, 5), y=y); [q.zone(0, 0, q.W, l2 + .3, 'plain', BK) for q in k]; w = k[0].W; slabdoor(c, k[0], w * .3 - .5, l2 + .2, 1.0, 2.0, BK, 1, .1, 1); [window(c, k[0], w * p - .55, l2 + .95, 1.1, 1.2, 'win2', 'kit', UP) for p in (.55, .82)]; fin(k); rk = (K[3] - K[2]) * .24; roof(c, k[0], K[3] - K[2], l2 + 2.6, rk, .3, .1, 'slate', RF, vcol=BK, fasc=True); [gable(c, q, rk, 'harl', WT) for q in (k[1], k[3])]; return c
LANDM[1157306789] = l_gab20
# ---- St Patrick's hall: a white harled hall, its gable to the road
def l_hall20(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); D_ = t1 - t0; H = 3.6; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WHT20, dens=(6, 5, 5, 5), y=y); F = max(f, key=lambda q: -q.N[0]); c.wall = WHT20; [q.zone(0, 0, q.W, lo + .4, 'plain', (.16, .15, .145)) for q in f]; slabdoor(c, F, F.W * .5 - .9, lo + .2, 1.8, 2.3, (.10, .05, .035), 2, .2, 1)
    for q in f: [window(c, q, q.W * p - .6, lo + 1.2, 1.2, 1.5, 'win2', 'ioff' if 0 else 'kit', UP) for p in ((.2, .8) if q is F else (.12, .3, .5, .7, .88))]
    al = 's' if F in (f[1], f[3]) else 't'; fin(f); pitched(c, f, lo + H, 3.6, 'slate', (.105, .105, .110), .3, al, vcol=(.50, .49, .46)); return c
LANDM[647044876] = l_hall20
# ---- blocks made up of straight pieces, each under its own pitched roof
def part20(c, P_):
    """P_: corners of a right-angled piece on the map -> its four limits along the building's own axes"""
    q = np.array([((np.array(p) - c.b['cen']) @ c.U / S, (np.array(p) - c.b['cen']) @ c.b['d'] / S) for p in P_]); return q[:, 0].min(), q[:, 0].max(), q[:, 1].min(), q[:, 1].max()
def regs20(c, parts_, flats=()):
    R = []
    for P_, e, rs in parts_: x0, x1, z0, z1 = part20(c, P_); R.append((sbox(x0, z0, x1, z1), e, dict(r=(x0, x1, z0, z1), e=e, rise=rs, along=(x1 - x0) >= (z1 - z0))))
    for P_, h in flats: R.append((Polygon([((np.array(p) - c.b['cen']) @ c.U / S, (np.array(p) - c.b['cen']) @ c.b['d'] / S) for p in P_]).buffer(0), h, None))
    pg = unary_union([z for z, h, t in R]).buffer(.05); return pg if pg.geom_type == 'Polygon' else max(pg.geoms, key=lambda q: q.area), R, []
def st_harl20(c):
    r = c.r; BN = (.10, .060, .042)
    def shops(c, F, lo):
        W_ = F.W; w = W_ / 3; K_ = (((.52, .50, .45), 'WONDERFULLY MADE', (.06, .06, .07), 'Liberation Serif'), ((.60, .59, .57), 'McDOWELL\'S', (.05, .05, .055), 'Liberation Sans'), ((.45, .42, .30), 'CUTZ', (.20, .16, .09), 'Liberation Serif'))
        for i, (bc, nm, tx, ft) in enumerate(K_):
            u0, u1 = i * w + .25, (i + 1) * w - .25; F.zone(u0 - .1, 0, u1 + .1, lo + 3.25, 'plain', tuple(.8 * v for v in bc)); F.box('trim', u0 - .1, u1 + .1, lo + 2.55, lo + 3.25, 0, .18, bc, .3, 'flrtu', dens=7); let8(c, F, nm, ft, (u0 + u1) / 2, lo + 2.74, .34, .18, tx, 1, maxw=(u1 - u0) * .8)
            if i == 1: shutterb(c, F, u0, lo + .12, u1 - u0, 2.35, (.32, .33, .34))
            else: glaze(c, F, u0, lo + .15, u1 - u0, 2.3, 3, 'icafe' if i == 0 else 'ibarber', .5, (.55, .54, .52) if i == 0 else (.50, .45, .30), door=2 if i == 0 else 1, rail=.55, lc=WRM, span=3)
    def face(c, F, lo, top, outer, main):
        if F.W < 1.6: return
        shp = outer and top - lo < 8 and F.N[0] < -.8 and F.W > 9; fh = 2.75; n = max(1, int((top - lo + .3) / fh)); f_ = (top - lo - .1) / n; outer and F.zone(0, 0, F.W, lo + .35, 'plain', (.17, .16, .15)); k = max(1, round(F.W / 3.2)) if not shp else 3; sp = F.W / k; f1 = outer and not shp and F.W > 7; nd = max(1, round(F.W / 14)) if f1 else 0; dx = [int((i + .5) * k / nd) for i in range(nd)]; shp and shops(c, F, lo)
        for i in range(k):
            x = (i + .5) * sp
            for j in range(1 if shp else 0, n):
                if i in dx and j == 0: door(c, F, x - .5, lo + .12, 1.0, 2.1, (.045, .045, .05), 4, True, None, True); continue
                w_ = .75 if i in dx else 1.05; window(c, F, x - w_ / 2, lo + j * f_ + .85, w_, 1.4, 'win1', r.choice(['live', 'bed', 'kit']), UP)
        F.box('trim', -.3, F.W + .3, top - .05, top + .15, 0, .36, BN, .3, 'flrtub', dens=5) if outer else None; outer and F.W > 5 and pipe(c, F, .2, lo, top)
    return dict(mat='harl', col=V(GRY20, r, .03), face=face, par=.0, cope=(.20, .19, .175), vc=BN, roof=lambda c, h, t, a: ('tile', BNR20) if t else ('felt', (.085, .078, .072)))
R20 = {9100000101: [(-1704.7, 239.2), (-1691.2, 235.6), (-1688.7, 243.95), (-1702.5, 247.9)], 9100000102: [(-1691.2, 235.6), (-1677.4, 232.0), (-1674.9, 240.1), (-1688.7, 243.95)], 9100000103: [(-1698.4, 247.3), (-1692.2, 267.6), (-1686.7, 265.9), (-1692.9, 245.6)], 9100000104: [(-1693.7, 267.9), (-1689.8, 280.5), (-1683.6, 278.6), (-1687.5, 266.0)], 9100000105: [(-1682.5, 281.4), (-1668.5, 277.1), (-1671.1, 268.7), (-1685.1, 273.0)], 9100000106: [(-1668.5, 277.1), (-1654.6, 272.9), (-1657.2, 264.5), (-1671.1, 268.7)]}
for _i, _q in R20.items(): LANDM[_i] = (lambda q, e: lambda c: blockwork(c, st_harl20(c), regs20(c, [(q, e, 2.3)])))(_q, 5.8 if _i == 9100000103 else 8.6)
for _i in (1389917115, 1389917116): LANDM[_i] = lambda c: blockwork(c, st_harl20(c), (lambda pg: (pg, [(pg, 8.6, None)], []))(mass(c)[0]))
# ---- Barclay Court: dark red brick with charcoal panels between the windows
def st_bar20(c):
    s = st_brick17((.165, .060, .043), None, (.130, .050, .036), (.085, .064, .053), fr=(.48, .47, .45))(c); f0 = s['face']
    def face(c, F, lo, top, outer, main):
        if outer and F.W > 6: k = max(1, round(F.W / 2.9)); sp = F.W / k; [F.zone((i + .5) * sp - 1.25, lo + 2.75, (i + .5) * sp + 1.25, top - .1, 'clad', (.075, .080, .088)) for i in range(k // 2 % 2, k, 2)]
        f0(c, F, lo, top, outer, main)
    return dict(s, face=face)
LANDM[1390500720] = lambda c: blockwork(c, st_bar20(c), regs20(c, [([(-1710.9, 195.1), (-1717.1, 196.6), (-1714.4, 207.7), (-1708.2, 206.2)], 8.6, 2.2), ([(-1713.1, 207.4), (-1707.6, 229.3), (-1706.3, 205.7), (-1700.8, 227.6)], 8.6, 2.3), ([(-1700.8, 227.6), (-1694.9, 226.1), (-1696.6, 219.4), (-1702.5, 220.9)], 8.6, 2.0)]))
# ---- the flats beside the road to the station: three floors of tan brick
TAN20 = st_brick17((.325, .225, .140), None, (.235, .155, .095), (.105, .080, .064), fr=(.060, .045, .036)); LANDM[1197463293] = lambda c: blockwork(c, TAN20(c))
# ---- the new flats at Ashtree Court: four floors, orange brick below and tan above, dark seamed roofs
def st_ash20(c):
    r = c.r; LOW_, UPB, DK = (.420, .205, .120), (.430, .300, .170), (.060, .062, .070)
    def face(c, F, lo, top, outer, main):
        if F.W < 2: return
        n = 4; fh = (top - lo - .2) / n; F.zone(0, 0, F.W, lo + 2 * fh + .1, 'brick', LOW_); k = max(1, round(F.W / 3.1)); sp = F.W / k; st_ = F.N[0] > .8
        for i in range(k):
            x = (i + .5) * sp; w = 1.75 if i % 2 == 0 else .85
            for j in range(n):
                if st_ and i == k // 2 and j == 0: door(c, F, x - .6, lo + .1, 1.2, 2.2, DK, 4, True, None, True); F.box('trim', x - 1.1, x + 1.1, lo + 2.45, lo + 2.6, 0, .9, DK, .3, 'flrtu', dens=6); continue
                window(c, F, x - w / 2, lo + j * fh + (.75 if w > 1 else .6), w, 1.55 if w > 1 else 1.8, 'win2' if w > 1 else 'win1', r.choice(['live', 'bed', 'kit']), (.50, .50, .50))
        F.box('trim', -.2, F.W + .2, top - .05, top + .2, 0, .3, DK, .3, 'flrtub', dens=5) if outer else None
    return dict(mat='brick', col=UPB, face=face, par=.0, cope=DK, vc=DK, roof=lambda c, h, t, a: ('metal', (.085, .087, .095)))
B17[1435662160]['kind'] = 'cblock'; LANDM[1435662160] = lambda c: blockwork(c, st_ash20(c), regs20(c, [([(-1793.6, -16.4), (-1786.8, -18.8), (-1792.1, -34.2), (-1798.9, -31.8)], 11.4, 2.2), ([(-1804.6, -29.9), (-1802.3, -23.2), (-1796.2, -25.4), (-1798.5, -32.0)], 11.4, 1.9)]))
# ---- four-in-a-blocks up from the canal
def l_arch20(c):
    """white four-in-a-blocks with their doors set in pairs behind round-headed red brick arches, steps up to each"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); L = a1 - a0; D_ = min(t1 - t0, 8.6); t0 = t1 - D_; n = max(1, round(L / 15.)); w = L / n; WL, RB, BN, GB = (.57, .555, .515), (.265, .075, .052), (.10, .065, .045), (.30, .285, .25); H = 5.9; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WL, dens=(8, 6, 5, 6), y=y); F, Rr, B, Lf = f; c.wall = WL; [q.zone(0, 0, q.W, lo + .55, 'plain', GB) for q in f]
    for k in range(n):
        X = lambda p: (k + p) * w
        for p in (.09, .30, .56, .80): window(c, F, X(p) - .5, lo + 3.75, 1.05, 1.35, 'win2', r.choice(['bed', 'live']), UP, WL)
        for p in (.09, .30, .62, .90): window(c, F, X(p) - .5, lo + 1.1, 1.05, 1.45, 'win2', r.choice(['live', 'kit']), UP, WL)
        for p, dp in ((.46, .22), (.76, .5)):                                 # one arch over a door, one over the open stair
            x = X(p); F.zone(x - .95, 0, x + .95, lo + 2.5, 'brick', RB); ring(c, F, x, lo + 2.3, .55, .95, .05, 'brick', RB, 16, 0, math.pi); ring(c, F, x, lo + 2.3, 0, .55, .03, 'plain', (.06, .06, .062), 14, 0, math.pi); slabdoor(c, F, x - .55, lo + .45, 1.1, 1.9, r.choice([(.55, .54, .51), (.05, .07, .12), (.20, .03, .03)]) if dp < .4 else (.055, .055, .058), 1, dp, 1)
            for s_ in (-1, 1): F.box('brick', x + s_ * 1.0 - .16, x + s_ * 1.0 + .16, 0, lo + 1.25, 0, 1.5, RB, .4, 'flrtu', dens=6); F.box('plain', x + s_ * 1.0 - .2, x + s_ * 1.0 + .2, lo + 1.25, lo + 1.35, 0, 1.55, GB, .4, 'flrtu', dens=6)
            for j in range(3): F.box('plain', x - .84, x + .84, 0, lo + .42 - .14 * j, 0, .8 + .3 * j, GB, .5, 'flrt', dens=6)
    [window(c, B, B.W * (i + .5) / (4 * n) - .55, lo + v, 1.1, 1.3, 'win2', r.choice(['kit', 'bath', 'bed']), UP) for i in range(4 * n) for v in (1.1, 3.75)]; [window(c, q, q.W * .3 - .4, lo + v, .8, 1.1, 'win1', 'bath', UP) for q in (Rr, Lf) for v in (1.2, 3.8)]; fin(f); rs = D_ * .27; roof(c, F, D_, lo + H, rs, .4, .12, 'tile', (.120, .092, .072), vcol=BN, fasc=True); gutter(c, B, 0, L, lo + H - .05, .4); [gable(c, q, rs, 'harl', WL) for q in (Lf, Rr)]; [chimney(c, F, (i + .5) * w, -D_ / 2, lo + H + rs - .8, 1.9, 2.0, .9, 'harl', (.42, .40, .36), 5, along=True) for i in range(n)]; return c
LANDM[1389079608] = l_arch20
LANDM[1389079607] = lambda c: l_four(c, (.60, .59, .56), (.36, .33, .27), (.115, .088, .070), arch=False)
LANDM[1389079609] = lambda c: l_four(c, (.40, .385, .345), (.35, .335, .30), (.110, .085, .068), arch=False)
# ---- and the houses that only wanted their colours, or the way they face, put right
_T20 = cbtown.cblooks.TAB.setdefault('#id', {}); _h2, _d2, _b2 = cbtown.cblooks._h, cbtown.cblooks._d, cbtown.cblooks._b
_T20.update({i: _d2('8d765c', '85705a', rm='tile', rc=[(.095, .078, .066)], cm=None, base=(.15, .12, .09), porch=.0, can=.3, nf=1) for i in range(1197463271, 1197463278)})
_T20[1157306787] = _d2('9a958b', '938e85', rm='tile', rc=[(.125, .092, .070)], cm='brick', cc=(.20, .12, .08), porch=.0, can=.6, nf=1)
_T20[1157306789] = _h2('ece9e1', rm='tile', rc=[(.070, .062, .058)], cm='brick', cc=(.26, .19, .13), porch=.0, can=.0)
_T20[1093253442] = _h2('cbc5b6', 'c4beb0', rm='tile', rc=[(.125, .095, .075), (.245, .105, .066)], cm='brick', cc=(.13, .09, .07), porch=.0, can=.9)
for _i in (1093253439, 1093253440, 1093253441): _T20[_i] = _h2('ebe8e0', 'e6e2d8', rm='tile', rc=[(.150, .125, .105)], cm='brick', cc=(.20, .13, .09), porch=.0, can=.5)
for _i in (1197459722, 1197459725, 1197459726, 1197459727, 1197459724): _T20[_i] = _h2('e6dcc4', 'e1d6bd', rm='slate', rc=[(.080, .084, .092)], cm='brick', cc=(.20, .11, .08), porch=.0, can=.4)
for _i, _c in ((1197459751, 'd9d2c0'), (1197459752, 'd4cdbb'), (1197459753, 'cdb99b'), (1197459754, 'e0d8c6')): _T20[_i] = _h2(_c, rm='tile', rc=[(.215, .100, .066)], cm='brick', cc=(.22, .11, .075), porch=.0, can=.4)
_T20[1197459755] = _b2('b07a57', 'a97453', rm='tile', rc=[(.100, .080, .068)], porch=.0, can=1.)
for _i in (1197459751, 1197459752, 1197459754, 1197459755, 1197459722, 1197459726, 1093253442, 1093253440):      # they look on to Dumbarton Road, not away from it
    if _i in B17: B17[_i]['d'] = -B17[_i]['d']; B17[_i]['u'] = -B17[_i]['u']; B17[_i]['street'] = 'Dumbarton Road'
def st_rub20(c):
    def face(c, F, lo, top, outer, main):
        if F.W < 2.5: return
        k = max(1, round(F.W / 3.4)); sp = F.W / k
        for i in range(k):
            x = (i + .5) * sp
            for v in (.95, 3.85): F.zone(x - .65, lo + v - .18, x + .65, lo + v + 1.75, 'plain', (.30, .26, .20)); window(c, F, x - .47, lo + v, .94, 1.55, 'wins', 'live', UP, (.30, .26, .20))
    return dict(mat='rubble', col=(.225, .190, .145), face=face, par=.0, vc=(.30, .26, .20), roof=lambda c, h, t, a: ('slate', (.085, .084, .088)))
LANDM[1197463305] = lambda c: blockwork(c, st_rub20(c), regs20(c, [([(-1770.0, -54.1), (-1759.7, -57.8), (-1761.6, -63.1), (-1771.9, -59.4)], 6.0, 2.7)]))
# ---- Dumbarton Road through Mountblow: white above and tan dash below on the north side, grey-brown flat-roofed rows on the south
for _b in bld.BLD:
    _x, _z = _b['cen']
    if not (-1185 < _x < -770 and 585 < _z < 900) or not _b.get('cb'): continue
    if 1388324788 <= _b['id'] <= 1388324821 and _b['street'] in ('Dumbarton Road', 'Brisbane Street', 'Sydney Street') and _b['kind'] in ('cpark', 'cpost', 'cstone', 'cnewb'):
        if _b['kind'] == 'cstone' and not _b.get('tn'): _b['kind'] = 'cpark'
        _T20[_b['id']] = _h2('ebe7de', 'e3ddd0', 'e7e2d6', low=('dash', (.300, .235, .155), 2.72), rm='tile', rc=[(.110, .092, .080), (.120, .098, .082)], cm='brick', cc=(.18, .11, .075), porch=.0, can=.5, nf=1)
    elif _b['cb'].get('flat') and _b['kind'] == 'cpost': _T20[_b['id']] = _d2('a59d90', '978f82', '8f8576', '9f988d', cm=None, base=(.20, .185, .165), porch=.05, can=.6)
_b = B17[1157306788]; _p = Polygon([(-1765.2, 42.1), (-1756.8, 39.1), (-1762.6, 23.6), (-1771.0, 26.6)]); _c = np.array(_p.centroid.coords[0]); _e = np.array(_p.exterior.coords) - _c; _b.update(poly=_p, cen=_c, L=float(np.ptp(_e @ _b['u'])), W=float(np.ptp(_e @ _b['d'])), ext=float(np.ptp(_e @ _b['d'])) / 2)      # the wedge at its corner squared off

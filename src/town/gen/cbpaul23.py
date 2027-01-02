# ================================================= Beeches Road, house by house against street pictures, 2 January (exec'd after cbpaul22.py)
CRM23, WHT23, GRY23, GSL, BSL = (.530, .505, .440), (.600, .590, .560), (.420, .400, .355), (.115, .115, .116), (.150, .112, .086)
def turn23(i, d):
    b = B17.get(i)
    if not b: return
    d = np.array(d, float); d = d / np.linalg.norm(d); u = np.array([-d[1], d[0]]); e = np.array(b['poly'].exterior.coords) - b['cen']; L, W_ = float(np.ptp(e @ u)), float(np.ptp(e @ d)); y = float(np.median([q[2] for q in b['seg']])); b.update(d=d, u=u, L=L, W=W_, ext=W_ / 2, wide=L, seg=[(-L / 2, L / 2, y)])
def bars23(WL, RF, parts_=(None,), hip=(1, 1), side=True, mat='harl', H=5.5, base=(.20, .185, .165), sp_=3.3, chim=('harl', None), door_=((.56, .55, .52), (.16, .03, .03), (.04, .06, .12)), D_max=8.8):
    """roughcast council blocks under hipped roofs: plain rows of windows to the street, the doors round at the ends"""
    def g(c):
        W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WL_ = V(WL, r, .03)
        for m_, P_ in enumerate(parts_):
            if P_ is None: a0, a1, t0, t1 = bbox(c); t0 = max(t0, t1 - D_max)
            else: a0, a1, t0, t1 = part20(c, P_)
            f, _, lo = c.box4(a0, a1, t0, t1, H, mat, WL_, dens=(8, 6, 6, 6), y=y); c.wall = WL_; lng = (a1 - a0) >= (t1 - t0) * .95
            for j, q in enumerate(f):
                q.zone(0, 0, q.W, lo + .35, 'plain', base); k = max(1, round(q.W / sp_)); s_ = q.W / k; end = (j in (1, 3)) == lng
                for i in range(k):
                    x = (i + .5) * s_
                    for v in (.95, 3.7):
                        if side and end and i == k // 2 and v < 2: door(c, q, x - .48, lo + .14, .95, 2.05, r.choice(door_)); q.box('trim', x - .85, x + .85, lo + 2.4, lo + 2.52, 0, .7, (.30, .29, .27), .3, 'flrtu', dens=6); continue
                        w_ = 1.55 if (i + j) % 2 == 0 and not end else .95; window(c, q, x - w_ / 2, lo + v, w_, 1.25, 'win2' if w_ > 1.2 else 'win1', r.choice(['live', 'bed', 'kit']), UP); q.box('plain', x - w_ / 2 - .08, x + w_ / 2 + .08, lo + v - .12, lo + v - .02, 0, .07, base, .3, 'flrtu', dens=6)
            fin(f); q = f[0] if lng else f[1]; D_ = (t1 - t0) if lng else (a1 - a0); L_ = q.W; rs = min(2.7, D_ * .31); hp = tuple(min(D_ * .42, L_ * .4) if h else 0 for h in hip); roof(c, q, D_, lo + H, rs, .4, .1, 'slate' if RF[0] < .13 else 'tile', RF, hip=hp, vcol=(.16, .15, .14), fasc=True); gutter(c, f[2] if lng else f[3], 0, L_, lo + H - .05, .4); [gable(c, z, rs, mat, WL_) for z, h in zip((f[3], f[1]) if lng else (f[0], f[2]), hip) if not h]; n = 2 if L_ > 15 else 1
            m_ == 0 and [chimney(c, q, L_ * (i + .5) / n, -D_ / 2, lo + H + rs - .8, 1.7, 1.6, .8, chim[0], chim[1] or tuple(.8 * v for v in WL_), 4, along=True) for i in range(n)]
        return c
    return g
for _i in (1235564573, 1235564574, 1235564575, 1235564576, 1235564577, 1235564578, 1235564579, 1235564580, 1235564581, 1235564582, 1235140973, 1235140974, 1235140975, 1235140976, 1235140977, 1235140978, 1235140979, 1235140980):
    if _i in B17 and B17[_i]['kind'] == 'c30': LANDM[_i] = bars23(CRM23 if _i % 3 else (.50, .48, .43), BSL if _i in (1235564574, 1235564576, 1235564578, 1235140976) else GSL)
LANDM[1235140971] = bars23((.475, .445, .380), (.125, .110, .080))
LANDM[1378631303] = bars23(WHT23, GSL); LANDM[1378631302] = bars23(WHT23, (.105, .105, .108)); LANDM[1378631301] = bars23((.57, .555, .52), GSL)
LANDM[1299787638] = bars23((.545, .525, .475), (.120, .116, .104), ([(-131.8, -147.2), (-115.7, -146.0), (-115.3, -151.7), (-131.3, -153.9)], [(-130.4, -166.6), (-121.4, -165.9), (-122.4, -152.1), (-130.9, -152.8)]))
LANDM[1299787636] = bars23(WHT23, GSL, ([(-160.9, -149.8), (-144.3, -148.2), (-143.7, -155.0), (-160.3, -156.5)], [(-149.1, -168.0), (-143.1, -167.4), (-144.0, -153.5), (-150.4, -154.2)]))
turn23(1158284183, (-.48, -.88)); LANDM[1158284183] = bars23((.200, .150, .122), (.175, .105, .074), mat='dash', base=(.10, .085, .075), chim=('brick', (.24, .10, .07)))
# ---- two gabled ends to the road with the doors tucked in beside them, red margins: the last block before the park
def l_gab23(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, RM, SL = (.59, .58, .545), (.245, .080, .058), (.090, .090, .094); H = 5.6; D_ = t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WT, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = WT; L = F.W; [q.zone(0, 0, q.W, lo + .5, 'plain', RM) for q in f]; bw = 4.3
    for x0 in (0, L - bw):
        G = Frame(W, F.P(x0, 0, .7)[[0, 2]], F.P(x0 + bw, 0, .7)[[0, 2]], F.P(0, 0, 0)[1], lo + H, 'harl', WT, .4, 7); G.lo = lo; G.zone(0, 0, bw, lo + .5, 'plain', RM); [(window(c, G, bw / 2 - .65, lo + v, 1.3, 1.45, 'win2', 'live', UP, WT), G.box('plain', bw / 2 - .8, bw / 2 + .8, lo + v - .14, lo + v - .02, 0, .08, (.30, .29, .27), .3, 'flrtu', dens=6)) for v in (1.05, 3.75)]; G.finish(); rg = 2.9; gable(c, G, rg, 'harl', WT); verge_(c, G, lo + H, rg, (.30, .29, .28), .12)
        [W.poly('harl', z, WT, dirt=.4, dens=6, two=True) for z in ([F.P(u, 0, .7), F.P(u, 0, 0), F.P(u, lo + H, 0), F.P(u, lo + H, .7)] for u in (x0, x0 + bw))]
        for z in ([G.P(-.18, lo + H - .08, .15), G.P(bw / 2, lo + H + rg + .06, .15), G.P(bw / 2, lo + H + rg + .06, -D_ * .5 - .7), G.P(-.18, lo + H - .08, -D_ * .5 - .7)], [G.P(bw / 2, lo + H + rg + .06, .15), G.P(bw + .18, lo + H - .08, .15), G.P(bw + .18, lo + H - .08, -D_ * .5 - .7), G.P(bw / 2, lo + H + rg + .06, -D_ * .5 - .7)]): W.poly('slate', up_(z), SL, dirt=.5, dens=6, two=True)
    for x in (bw + 1.0, L - bw - 1.0): F.zone(x - .85, lo, x + .85, lo + 2.75, 'plain', RM); door(c, F, x - .48, lo + .16, .95, 2.1, (.57, .56, .53) if x < L / 2 else (.14, .03, .025)); F.box('plain', x - .95, x + .95, lo + 2.6, lo + 2.78, 0, .3, RM, .3, 'flrtu', dens=6)
    [window(c, F, L * p - .55, lo + v, 1.1, 1.3, 'win2', us, UP, WT) for p in (.44, .58) for v, us in ((1.05, 'live'), (3.8, 'bed'))]; [window(c, B, L * p - .6, lo + v, 1.2, 1.25, 'win2', 'kit', UP) for p in (.15, .4, .6, .85) for v in (1.0, 3.75)]; [window(c, q, q.W * p - .45, lo + v, .9, 1.2, 'win1', 'bed', UP) for q in (Rr, Lf) for p in (.35,) for v in (1.0, 3.75)]; fin(f); rs = D_ * .34; roof(c, F, D_, lo + H, rs, .3, .06, 'slate', SL, vcol=(.30, .29, .28), fasc=True); gutter(c, B, 0, L, lo + H - .05, .3); [gable(c, q, rs, 'harl', WT) for q in (Lf, Rr)]; chimney(c, F, L / 2, -D_ / 2, lo + H + rs - .7, 1.8, 1.5, .8, 'brick', (.24, .11, .08), 4, along=True); return c
LANDM[1378620099] = l_gab23
# ---- pairs of houses of about 1970 under one broad gable, brick on one side and hung tiles on the other
def l_pair23(PA, PB, WL=(.385, .365, .325), RF=(.130, .100, .080), vg=(.15, .145, .14), gar=0):
    def g(c):
        a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); L = min(a1 - a0, 11.6); a1 = a0 + L; D_ = min(t1 - t0, 9.2); t0 = t1 - D_; H = 4.75; rs = L / 2 * .44; f, _, lo = c.box4(a0, a1, t0, t1, H, 'dash', WL, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = WL; e = lo + H; top = lambda x: e + rs * (1 - abs(x / (L / 2) - 1)) - .12
        for (x0, x1), (mt, cl), s_ in (((L * .24, L * .5), PA, -1), ((L * .5, L * .76), PB, 1)):
            F.zone(x0, lo + .2, x1, lo + H, mt, cl); W.poly(mt, [F.P(x0, e - .02, .02), F.P(x1, e - .02, .02), F.P(x1, top(x1), .02), F.P(x0, top(x0), .02)], cl, dirt=.35, dens=7); m = (x0 + x1) / 2; [window(c, F, m - 1.15, lo + v, 2.3, h, 'win4' if 'win4' in MATS_ else 'win3', us, UP, cl) for v, h, us in ((.85, 1.5, 'live'), (3.45, 1.15, 'bed'))]
        for x, s_ in ((L * .12, -1), (L * .88, 1)):
            F.box('brick' if s_ < 0 else 'harl', x - .95, x + .95, 0, lo + 2.5, 0, 1.0, PA[1] if s_ < 0 and PA[0] == 'brick' else (.56, .55, .52), .4, 'lrt', dens=7); G = Frame(W, F.P(x - .95, 0, 1.0)[[0, 2]], F.P(x + .95, 0, 1.0)[[0, 2]], F.P(0, 0, 0)[1], lo + 2.5, 'brick' if s_ < 0 else 'harl', PA[1] if s_ < 0 and PA[0] == 'brick' else (.56, .55, .52), .4, 7); G.lo = lo; door(c, G, .5, lo + .12, .9, 2.0, (.58, .57, .55)); G.finish(); F.box('trim', x - 1.05, x + 1.05, lo + 2.45, lo + 2.65, 0, 1.12, (.50, .49, .47), .3, 'flrtu', dens=6); window(c, F, x - .5, lo + 3.35, 1.0, 1.0, 'win2', 'bath', UP, WL)
        [window(c, B, L * p - .8, lo + v, 1.6, 1.2, 'win2', us, UP) for p, us in ((.2, 'kit'), (.4, 'bed'), (.6, 'bed'), (.8, 'kit')) for v in (.95, 3.4)]; fin(f); [gable(c, q, rs, 'dash', WL) for q in (F, B)]; sd = Rr; roof(c, sd, L, e, rs, .38, .22, 'tile', RF, vcol=vg, fasc=True); gutter(c, Rr, 0, D_, e - .05, .38); gutter(c, Lf, 0, D_, e - .05, .38); verge_(c, F, e, rs, vg, .16); verge_(c, B, e, rs, vg, .16); chimney(c, sd, D_ * .55, -L / 2, e + rs - .7, 1.4, 1.2, .6, 'brick', (.20, .12, .09), 2, along=False)
        if gar: k, _, l2 = c.box4(a1, a1 + gar, t1 - 5.6, t1 + .4, 2.5, 'harl', (.50, .49, .46), y=y); shutterb(c, k[0], .3, l2 + .05, gar - .6, 2.05, (.56, .55, .53)); fin(k); flat(c, k, l2 + 2.45, .12, (.50, .49, .47))
        return c
    return g
BKT, BKR, SHB, SHG = ('brick', (.330, .235, .165)), ('brick', (.290, .105, .070)), ('tile', (.150, .078, .056)), ('tile', (.130, .145, .115))
LANDM[1368773631] = l_pair23(BKR, SHG); LANDM[1235564597] = l_pair23(BKT, SHB, gar=3.4); LANDM[1235564596] = l_pair23(BKR, BKR, (.36, .345, .31), vg=(.58, .57, .55))
# ---- rows where every house has gone its own way: roughcast, paint, brick below
def l_units23(U_, RF, n=None, H=5.3, hood=(.20, .10, .07)):
    """U_: one entry a house from left to right, (material, colour, brick below or None)"""
    def g(c):
        a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); L = a1 - a0; D_ = min(t1 - t0, 9.0); t0 = t1 - D_; m = n or max(1, round(L / 7.3)); w = L / m; f, _, lo = c.box4(a0, a1, t0, t1, H, U_[0][0], U_[0][1], dens=(8, 5, 6, 5), y=y); F, Rr, B, Lf = f; c.wall = U_[0][1]
        for i in range(m):
            mt, cl, lw = U_[(i + c.b['id']) % len(U_)] if len(U_) > m else U_[i % len(U_)]; u = i * w; od = (i % 2) ^ 1; X = lambda p: u + w * (1 - p if od else p)
            for q, a in ((F, u), (B, L - u - w)): q.zone(a, 0, a + w, lo + H, mt, cl); q.zone(a, 0, a + w, lo + .3, 'plain', (.19, .17, .15)); lw and q is F and q.zone(a, lo + .3, a + w, lo + 2.6, 'brick', lw)
            dx, wx = X(.22), X(.66); door(c, F, dx - .48, lo + .14, .95, 2.05, r.choice([(.57, .56, .53), (.57, .56, .53), (.05, .07, .05), (.16, .03, .03), (.05, .06, .11)])); F.box('tile', dx - .95, dx + .95, lo + 2.45, lo + 2.62, 0, .8, hood, .3, 'flrtu', dens=6); window(c, F, wx - 1.05, lo + .9, 2.1, 1.4, 'win3', 'live', UP, lw or cl); [window(c, F, X(p) - .6, lo + 3.55, 1.2, 1.15, 'win2', 'bed', UP, cl) for p in (.24, .70)]
            [window(c, B, L - X(p) - .65, lo + v, 1.3, 1.2, 'win2', us, UP, cl) for p, us in ((.28, 'kit'), (.72, 'bed')) for v in (.95, 3.55)]; pipe(c, F, u + .12, lo, lo + H - .2)
        e_ = [U_[(i + c.b['id']) % len(U_)] if len(U_) > m else U_[i % len(U_)] for i in (0, m - 1)]; [z.zone(0, 0, z.W, lo + H, s_[0], s_[1]) for z, s_ in ((Lf, e_[0]), (Rr, e_[1]))]; fin(f); rs = D_ * .30; roof(c, F, D_, lo + H, rs, .35, .12, 'tile', RF, vcol=(.50, .49, .47), fasc=True); gutter(c, B, 0, L, lo + H - .05, .35); gable(c, Lf, rs, *e_[0][:2]); gable(c, Rr, rs, *e_[1][:2]); [chimney(c, F, x, -D_ / 2, lo + H + rs - .7, 1.5, 1.3, .7, 'brick', (.27, .115, .078), 3, along=False) for x in [i * w for i in range(1, m)] + ([L - .5] if m > 1 else [L * .5])]; return c
    return g
PBT, PWH, PGR = ('dash', (.330, .262, .190)), ('harl', (.560, .550, .520)), ('dash', (.400, .380, .335)); LBR = (.225, .098, .068)
for _i, _r in ((1235564583, (.190, .088, .060)), (1235564584, (.185, .090, .062)), (1235564585, (.175, .092, .064)), (1235564586, (.165, .088, .062))): LANDM[_i] = l_units23([(*PBT, LBR), (*PWH, None), (*PBT, LBR), (*PGR, None), (*PWH, LBR)], _r)
LANDM[1235140919] = l_units23([('harl', (.52, .455, .335), None), ('dash', (.285, .255, .215), None), ('harl', (.58, .57, .54), None)], (.170, .080, .056), 3)
for _i in (261466393, 261466391): LANDM[_i] = l_units23([('harl', (.58, .57, .545), None)], (.150, .088, .062), 1)
for _i in (1235564628, 1235564629): LANDM[_i] = l_units23([(*PGR, None), (*PWH, None), (*PGR, None), ('dash', (.36, .34, .30), None)], (.155, .100, .074))
# ---- the end of the flats at Redmoss Road: three white floors, balconies on the corner
def l_end23(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, RL = (.60, .59, .57), (.32, .33, .33); H = 8.2; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WT, dens=(8, 7, 5, 7), y=y); F, Rr, B, Lf = f; c.wall = WT; L = F.W; [q.zone(0, 0, q.W, lo + .35, 'plain', (.25, .24, .22)) for q in f]; bx = L * .72
    for j in range(3):
        v = lo + .25 + j * 2.7; window(c, F, L * .2 - .75, v + .8, 1.5, 1.2, 'win2', 'bed', UP, WT); glaze(c, F, bx - 1.0, v + .1, 2.0, 2.05, 2, 'inight', .15, UP, .06, lc=WRM)
        if j: F.box('plain', bx - 1.5, bx + 1.5, v - .12, v + .04, 0, 1.15, (.42, .41, .39), .4, 'flrtub', dens=6); [F.box('trim', bx - 1.48, bx + 1.48, v + h, v + h + .05, 1.08, 1.13, RL, .2, 'flrtu', dens=6) for h in (.15, .95)]; [F.box('trim', bx - 1.47 + k * .147, bx - 1.45 + k * .147, v + .05, v + .95, 1.09, 1.11, RL, .2, 'flr', dens=5, occ=False) for k in range(21)]; [F.box('trim', x - .02, x + .02, v + .05, v + 1.0, 0, 1.13, RL, .2, 'flrt', dens=5) for x in (bx - 1.46, bx + 1.46)]
        [window(c, q, q.W * p - .6, v + .8, 1.2, 1.2, 'win2', 'kit', UP, WT) for q in (Rr, Lf) for p in (.3, .7)]
    fin(f); pitched(c, f, lo + H, min(2.4, L * .28), 'tile', (.175, .088, .060), .35, 't', vcol=(.50, .49, .47)); return c
LANDM[1235564587] = l_end23

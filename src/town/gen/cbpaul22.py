# ================================================= Station Road, Old Kilpatrick, against street pictures, 2 January (exec'd after cbpaul21.py)
def l_row22(ST, DR, n, bays=True, mat='ashlar', drs=((.05, .045, .045), (.10, .03, .03))):
    def g(c):
        """a row of two-storey stone houses under one slate roof: a canted bay or single sashes, a door with a window over it"""
        a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); H = 6.5; L = a1 - a0; D_ = min(t1 - t0, 9.6); t0 = t1 - D_; w = L / n; f, _, lo = c.box4(a0, a1, t0, t1, H, mat, ST, dens=(9, 5, 5, 5), y=y); F, Rr, B, Lf = f; c.wall = ST; sd = tuple(.88 * v for v in ST); [z.zone(0, 0, z.W, lo + H, 'rubble', sd) for z in (Rr, B, Lf)]; FR = UP; g_ = lo + .3; fh = 3.1
        def sash(q, x, v, h, ww=.95): q.zone(x - ww / 2 - .2, v - .2, x + ww / 2 + .2, v + h + .24, 'plain', DR); window(c, q, x - ww / 2, v, ww, h, 'wins', 'live', FR, DR); q.box('plain', x - ww / 2 - .22, x + ww / 2 + .22, v - .2, v - .03, 0, .09, DR, .4, 'flrtu', dens=7)
        for i in range(n):
            od = i % 2; X = lambda p: (i + (1 - p if od else p)) * w; dx = X(.80)
            if bays: tbay(c, F, X(.33) - 1.5, 3.0, .85, lo, g_, 2, fh, H, ST, DR, FR, 1, 0); sash(F, dx, lo + 4.05, 1.7, .8)
            else: [sash(F, X(p), lo + v, h) for p in (.17, .47) for v, h in ((.95, 1.6), (3.95, 1.55))]; sash(F, dx, lo + 3.95, 1.55)
            F.zone(dx - .8, lo, dx + .8, lo + 2.85, 'plain', DR); slabdoor(c, F, dx - .5, lo + .25, 1.0, 2.1, drs[(c.b['id'] + i) % 2], 1, .22, 1); F.box('plain', dx - 1.0, dx + 1.0, lo + 2.8, lo + 3.0, 0, .3, DR, .4, 'flrtu', dens=7); [window(c, B, B.W - X(p) - .5, lo + v, 1.0, 1.45, 'wins', us, UP) for p, us in ((.25, 'kit'), (.72, 'bath')) for v in (1.0, 4.0)]
        F.box('plain', -.05, L + .05, lo + H - .26, lo + H, 0, .18, DR, .4, 'flrtu', dens=7); [pipe(c, F, i * w + .1, lo, lo + H - .3) for i in range(0, n + 1, 2) if i * w + .2 < L]; fin(f); rs = D_ * .30; roof(c, F, D_, lo + H, rs, .3, .05, 'slate', (.088, .086, .088), vcol=DR, fasc=False); gutter(c, F, 0, L, lo + H - .02, .3); gutter(c, B, 0, L, lo + H - .02, .22); [gable(c, z, rs, 'rubble', sd) for z in (Lf, Rr)]; [chimney(c, F, x, -D_ / 2, lo + H + rs - .7, 1.9, 2.0, .8, 'brick' if bays else 'rubble', (.25, .13, .09) if bays else sd, 5, along=False) for x in [.45] + [i * w for i in range(2, n, 2)] + [L - .45]]; return c
    return g
LANDM[1197591363] = l_row22((.300, .125, .082), (.335, .150, .100), 4); LANDM[1197591361] = l_row22((.330, .245, .180), (.400, .330, .250), 3, False, 'rubble', ((.16, .035, .030), (.14, .035, .030)))
def l_cot22(c):
    """a white cottage, one floor, between a tall chimney at each end"""
    P_ = part20(c, [(-1714.0, -60.0), (-1706.9, -59.7), (-1706.7, -64.5), (-1713.8, -64.9)]); W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, BK, HC = (.60, .595, .575), (.10, .10, .10), (.30, .29, .265); D_ = P_[3] - P_[2]; f, _, lo = c.box4(*P_, 2.55, 'harl', WT, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = WT; L = F.W; [q.zone(0, 0, q.W, lo + .25, 'plain', BK) for q in f]
    for p in (.2, .8): F.zone(L * p - .62, lo + .8, L * p + .62, lo + 2.25, 'plain', BK); window(c, F, L * p - .48, lo + .92, .96, 1.22, 'wins', 'live', UP, BK)
    F.box('harl', L * .5 - .85, L * .5 + .85, 0, lo + 2.3, 0, .9, WT, .3, 'flrt', dens=6); G = Frame(W, F.P(L * .5 - .85, 0, .9)[[0, 2]], F.P(L * .5 + .85, 0, .9)[[0, 2]], F.P(0, 0, 0)[1], .01, 'harl', WT); G.N[[0, 2]] @ F.N[[0, 2]] > 0 and slabdoor(c, G, .4, lo + .12, .9, 1.95, (.56, .55, .52), 1, .05, 1); W.poly('slate', up_([F.P(L * .5 - .95, lo + 2.3, 1.0), F.P(L * .5 + .95, lo + 2.3, 1.0), F.P(L * .5 + .95, lo + 2.75, -.1), F.P(L * .5 - .95, lo + 2.75, -.1)]), (.10, .10, .105), dirt=.4, dens=6, two=True)
    [window(c, B, L * p - .45, lo + 1.0, .9, 1.1, 'wins', 'kit', UP) for p in (.3, .7)]; fin(f); rs = D_ * .36; roof(c, F, D_, lo + 2.55, rs, .2, .04, 'slate', (.095, .094, .096), vcol=BK, fasc=False); gutter(c, F, 0, L, lo + 2.53, .2); [gable(c, q, rs, 'harl', HC) for q in (Lf, Rr)]; [chimney(c, F, x, -D_ / 2, lo + 2.55 + rs - .6, 2.2, 1.3, .7, 'harl', HC, 2, along=False) for x in (.4, L - .4)]; return c
LANDM[1197591362] = l_cot22
def l_bank22(c):
    """the old bank: one tall floor of red sandstone with a moulded cornice, a raised block over the door, dark sashes in pairs"""
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); RS, RD, DK = (.310, .140, .092), (.345, .165, .110), (.045, .046, .050); H = 4.6; f, _, lo = c.box4(a0, a1, t0, t1, H, 'ashlar', RS, dens=(9, 7, 5, 7), y=y); F, Rr, B, Lf = f; c.wall = RS; L = F.W
    for q in f: q.box('plain', -.1, q.W + .1, lo + .35, lo + .5, 0, .10, RD, .4, 'flrtu', dens=6); q.box('plain', -.35, q.W + .35, lo + H - .75, lo + H - .45, 0, .38, RD, .4, 'flrtub', dens=7); q.box('ashlar', -.1, q.W + .1, lo + H - .45, lo + H + .1, -.3, .12, RS, .4, 'flrtb', dens=6)
    dx = L * .30; F.box('ashlar', dx - 1.7, dx + 1.7, lo + H + .1, lo + H + .55, -.3, .16, RD, .4, 'flrtb', dens=7); [F.box('plain', dx + s_ * 1.05 - .2, dx + s_ * 1.05 + .2, lo, lo + 3.45, 0, .18, RD, .4, 'flrt', dens=7) for s_ in (-1, 1)]; F.box('plain', dx - 1.3, dx + 1.3, lo + 3.25, lo + 3.55, 0, .32, RD, .4, 'flrtu', dens=7); slabdoor(c, F, dx - .8, lo + .35, 1.6, 2.2, (.36, .37, .32), 2, .25, 1); F.box('plain', dx - 1.1, dx + 1.1, 0, lo + .3, 0, .6, (.30, .28, .25), .5, 'flrt', dens=6)
    def sash(q, x, w=1.0): q.zone(x - w / 2 - .2, lo + 1.0, x + w / 2 + .2, lo + 3.4, 'plain', RD); window(c, q, x - w / 2, lo + 1.15, w, 2.05, 'wins', 'ioff' if 0 else 'live', DK, RD)
    sash(F, L * .10, .7); [sash(F, x) for x in (L * .58 - .65, L * .58 + .65, L * .85 - .65, L * .85 + .65)]; [sash(q, q.W * p) for q in (Rr, Lf, B) for p in (.2, .5, .8)]; fin(f); flat(c, f, lo + H - .1, .25, RD); chimney(c, F, L * .9, -(t1 - t0) * .6, lo + H - .2, 2.2, 2.2, .9, 'ashlar', RS, 5, along=True); return c
LANDM[1197591366] = l_bank22
LANDM[1197463302] = l_villa((.290, .235, .165), (.370, .310, .225), (.085, .083, .084), gab=True)
_T20[1197591364] = _h2('efede7', rm='slate', rc=[(.090, .090, .094)], cm='harl', cc=(.50, .49, .46), porch=.1, can=.3)
for _i in (1569854343, 1569854341): _T20[_i] = _h2('ece9e1', rm='slate', rc=[(.10, .095, .09)], cm='brick', cc=(.25, .12, .08), porch=.1, can=.3)

# ================================================= Kirkoswald Drive, Argyll Road, Mountblow Road against street pictures, 2 January (exec'd after cbpaul23.py)
def st_tow24(c):
    BG, PN, RB, DKB = (.420, .345, .280), (.470, .490, .490), (.275, .085, .055), (.110, .115, .125); r = c.r
    def face(c, F, lo, top, outer, main):
        if F.W < 1.6 or top - lo < 9: return
        n = max(6, round((top - lo - 3.1) / 2.66)); fh = (top - lo - 3.1) / n; F.zone(0, 0, F.W, lo + 2.75, 'brick', RB); wide = F.W > 12; e_ = 4.7 if wide else 0
        if wide:
            for x0 in (.25, F.W - .25 - e_):
                F.zone(x0, lo + 2.85, x0 + e_, top - .35, 'plain', PN)
                for j in range(n): v = lo + 3.0 + j * fh + .8; [window(c, F, x0 + .2 + i * 2.18, v, 2.1, 1.3, 'win3', r.choice(['live', 'bed', 'kit']), UP, PN) for i in (0, 1)]
        m0, m1 = e_ + .3, F.W - e_ - .3; k = max(1, round((m1 - m0) / 3.3)); sp = (m1 - m0) / k; st_ = k // 2 if wide and fronts(c, F) > .6 else -1
        for i in range(k):
            x = m0 + (i + .5) * sp
            if i == st_: F.zone(x - .8, lo + 2.75, x + .8, top, 'clad', DKB); glaze(c, F, x - 1.1, lo + .12, 2.2, 2.3, 2, 'inight', .4, (.10, .105, .11), door=0, lc=WRM); continue
            for j in range(n): window(c, F, x - .65, lo + 3.0 + j * fh + .85, 1.3, 1.1, 'win2', r.choice(['bed', 'bath', 'kit']), UP, BG)
    return dict(mat='plain', col=BG, face=face, par=.55, cope=(.25, .25, .25), roof=lambda c, h, t, a: ('felt', (.10, .10, .105)))
def l_tow24(c):
    pg, R, plant = mass(c); H_ = max(h for z, h, t in R if z.area > 60); z = pg.simplify(.6); return blockwork(c, st_tow24(c), (z, [(z, min(H_, 32.5), None)], [(-3.2, 3.2, -2.2, 2.2, min(H_, 32.5) + 2.7)]))
for _i in (1042582341, 1042582342, 1042582343, 1042582344, 203780806): LANDM[_i] = l_tow24
def l_slab24(c):
    """three floors of pebbledash, one stair to every eighteen metres, the stairs a different colour from their neighbours"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); CL = ((.285, .200, .132), (.300, .212, .142), (.470, .440, .375), (.270, .190, .128), (.455, .425, .365)); H = 8.6; L, D_ = a1 - a0, t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'dash', CL[0], dens=(6, 5, 5, 5), y=y); F, Rr, B, Lf = f; c.wall = CL[0]; n = max(1, round(L / 17.8)); w = L / n; fh = 2.72; SD = (.120, .112, .105)
    for i in range(n):
        cl = CL[(i + c.b['id']) % 5]; u = i * w; [q.zone(a, 0, a + w, lo + H, 'dash', cl) for q, a in ((F, u), (B, L - u - w))]; x = u + w / 2; F.zone(x - .75, lo + 2.5, x + .75, lo + H - .25, 'clad', SD); door(c, F, x - .55, lo + .12, 1.1, 2.1, (.05, .05, .055), 4, True, None, True); F.box('trim', x - 1.3, x + 1.3, lo + 2.4, lo + 2.56, 0, 1.0, (.30, .29, .27), .3, 'flrtu', dens=6)
        for j in range(3):
            v = lo + .15 + j * fh; window(c, F, x - .5, v + 1.3, 1.0, 1.0, 'win1', 'stair', (.10, .10, .10)) if j else None; [window(c, F, u + w * p - g / 2, v + .85, g, 1.3, 'win3' if g > 1.7 else 'win2', us, UP, cl) for p, g, us in ((.13, 2.1, 'live'), (.33, 1.3, 'bed'), (.67, 1.3, 'bed'), (.87, 2.1, 'live'))]; [window(c, B, L - (u + w * p) - .65, v + .85, 1.3, 1.2, 'win2', us, UP, cl) for p, us in ((.15, 'kit'), (.38, 'bath'), (.62, 'bath'), (.85, 'kit'))]
        pipe(c, F, u + .15, lo, lo + H - .3)
    for q, cl in ((Lf, CL[c.b['id'] % 5]), (Rr, CL[(n - 1 + c.b['id']) % 5])): q.zone(0, 0, q.W, lo + H, 'dash', cl)
    [q.zone(0, 0, q.W, lo + .35, 'plain', (.16, .15, .135)) for q in f]; fin(f); rs = 1.7; roof(c, F, D_, lo + H, rs, .4, .15, 'tile', (.120, .095, .078), vcol=(.14, .13, .12), fasc=True); gutter(c, B, 0, L, lo + H - .05, .4); [gable(c, q, rs, 'dash', CL[k % 5]) for q, k in ((Lf, c.b['id']), (Rr, n - 1 + c.b['id']))]; [chimney(c, F, i * w, -D_ / 2, lo + H + rs - .6, 1.6, 1.5, .8, 'brick', (.24, .13, .09), 4, along=False) for i in range(1, n)]; return c
for _i in (1363613866, 1363613865): LANDM[_i] = l_slab24
# ---- the white works on Argyll Road, now lets and stores, blue along the ground floor; and the car wash before it
def st_wht24(c):
    WT, BL_, FRW = (.60, .595, .575), (.022, .060, .215), UP; r = c.r; done = [0]
    def face(c, F, lo, top, outer, main):
        if F.W < 2: return
        n = 3; fh = (top - lo - .3) / n; fr_ = F.N[0] < -.7 and F.W > 20; k = max(1, round(F.W / 4.4)); sp = F.W / k
        if fr_: F.zone(0, 0, F.W, lo + fh - .5, 'plain', BL_); F.box('trim', .5, F.W - .5, lo + 2.9, lo + 3.55, 0, .14, BL_, .25, 'flrtu', dens=5)
        for i in range(k):
            x = (i + .5) * sp
            if fr_:
                if i % 6 == 2: glaze(c, F, x - 1.4, lo + .12, 2.8, 2.6, 3, 'ioff', .4, (.5, .5, .5), door=1, lc=WRM)
                elif i % 3 == 1: shutterb(c, F, x - 1.5, lo + .1, 3.0, 2.6, (.50, .51, .52))
                else: window(c, F, x - 1.3, lo + .95, 2.6, 1.7, 'win3', 'kit', FRW, BL_)
                i % 6 == 2 and let8(c, F, ('GYM OPEN 7 DAYS', 'STORAGE', 'UNITS TO LET', 'OFFICES')[i // 6 % 4], 'Liberation Sans', x, lo + 3.05, .36, .14, (.60, .60, .58), 1, maxw=6.5)
            else: window(c, F, x - 1.3, lo + 1.0, 2.6, 1.8, 'win3', 'kit', FRW, WT)
            for j in range(1, n): window(c, F, x - 1.35, lo + j * fh + .95, 2.7, 1.9, 'win3', 'kit', FRW, WT); F.box('plain', x - 1.5, x + 1.5, lo + j * fh + .8, lo + j * fh + .93, 0, .08, (.40, .40, .38), .4, 'flrtu', dens=6)
        if fr_ and not done[0]: done[0] = 1; F.box('trim', F.W * .46, F.W * .46 + 8.2, top - 1.9, top - .35, 0, .12, BL_, .2, 'flrtu', dens=6); let8(c, F, 'WHITECROOK', 'Liberation Serif', F.W * .46 + 4.1, top - 1.1, .62, .12, (.60, .60, .58), 1, maxw=7.2); let8(c, F, 'BUSINESS CENTRE', 'Liberation Sans', F.W * .46 + 4.1, top - 1.6, .28, .12, (.60, .60, .58), 0, maxw=7.2)
    return dict(mat='harl', col=WT, face=face, par=.5, cope=(.42, .42, .40), roof=lambda c, h, t, a: ('felt', (.11, .11, .115)))
LANDM[235517787] = lambda c: (lambda pg: blockwork(c, st_wht24(c), (pg, [(pg, 12.4, None)], [])))(mass(c)[0])
def l_wash24(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); YL, NV, BK = (.560, .360, .035), (.020, .070, .260), (.05, .05, .055); H = 3.5; f, _, lo = c.box4(a0, a1, t0, t1, H, 'clad', YL, dens=(6, 6, 4, 6), y=y); F = f[0]; L = F.W
    for q in f: [q.zone(0, lo + v, q.W, lo + v + .22, 'clad', NV) for v in (.35, 1.05, 1.75)]; q.zone(0, lo + 2.45, q.W, lo + H, 'plain', NV)
    for q in (F, f[1], f[3]): q.box('trim', .1, q.W - .1, lo + 2.5, lo + 3.4, 0, .12, NV, .2, 'flrtu', dens=6); let8(c, q, 'HAND CAR WASH & VALET', 'Liberation Sans', q.W / 2, lo + 2.78, .42, .12, (.60, .60, .58), 1, maxw=q.W * .9)
    shutterb(c, F, L * .08, lo + .05, 3.2, 2.35, (.10, .10, .11)); shutterb(c, F, L * .34, lo + .05, 3.2, 2.35, (.10, .10, .11)); glaze(c, F, L * .66, lo + .2, L * .26, 2.1, 3, 'ioff', .4, BK, door=0, rail=.6, lc=WRM, span=3); fin(f); flat(c, f, lo + H - .05, .2, BK); return c
LANDM[235517786] = l_wash24
cbtown.cblooks.TAB['Mountblow Road'] = _d2('94857a', '9d8d80', '887a6e', 'a89a8c', rm='tile', rc=[(.155, .102, .076), (.140, .096, .074)], base=(.12, .10, .085), porch=.05, can=.5, nf=1)
for _i in (1381368684, 1381368686, 1381368687, 1381368689, 1381368690): _T20[_i] = _h2('e2d9c6', 'ddd3bd', rm='slate', rc=[(.105, .100, .096)], cm='brick', cc=(.20, .14, .10), porch=.1, can=.3)
# ---- Cochno Road: white cottages under dark slate-coloured tiles on the one side, bungalows with dormers on the other
_SLK = (.066, .068, .075)
def l_coch24(c):
    c.b = dict(c.b, rc=None)
    for i, R_ in enumerate(c.R):
        L_, D_ = R_[1] - R_[0], R_[3] - R_[2]
        if min(L_, D_) < 7.2 and i == 0 and len(c.R) == 1: one_storey(c, *R_, True, mat='harl', col=WHT20, roofmat='tile', roofc=_SLK, hip=False, pitch=.62, chmat='harl', chcol=WHT20)
        else: two_storey(c, *R_, i == 0, mat='harl', col=WHT20, unit=6.4 if L_ > 9 else L_, eaves=4.7, pitch=.68, roofc=_SLK, chmat='harl', chcol=WHT20, chim='one' if i == 0 else None, wfront=1.5, wtype=('win2', 'win2'), porchp=.2, canopyp=.3, gab=True if L_ < 8.5 and not c.party(R_[0], R_[1], R_[2], R_[3]) else None)
    return c
for _i in (1386664868, 1386664873, 1386664874, 1386664875, 1386664876, 1386665067, 1386665068, 1386665069, 1386665070, 1386665071): LANDM[_i] = l_coch24
def l_bdor24(c):
    c.b = dict(c.b, rc=None)
    for i, R_ in enumerate(c.R): one_storey(c, *R_, i == 0, mat='harl', col=(.55, .535, .49), roofmat='tile', roofc=(.085, .078, .076), hip=False, pitch=.72, bay=1, dorm=1 if i == 0 else 0, chmat='harl', chcol=(.42, .40, .36), low=('brick', (.23, .10, .07), .5))
    return c
for _i in (1387354414, 1387354415, 1387354416): LANDM[_i] = l_bdor24

# ================================================= Glasgow Road between the town centre and Argyll Road, against street pictures, 2 January (exec'd after cbpaul25.py)
def parts26(c, zs):
    """[(corners on the map, height, tag)] -> the footprint cut up in that order; what is left over takes the last height"""
    pg = mass(c)[0]; R, T_ = [], []; rest = pg; loc = lambda P_: Polygon([((np.array(p) - c.b['cen']) @ c.U / S, (np.array(p) - c.b['cen']) @ c.b['d'] / S) for p in P_]).buffer(0)
    for P_, h, t in zs:
        g = rest if P_ is None else rest.intersection(loc(P_).buffer(.02)); rest = rest.difference(g) if P_ is not None else Polygon()
        for q in getattr(g, 'geoms', [g]):
            if q.geom_type == 'Polygon' and q.area > 2: R.append((q.simplify(.03), h, None)); T_.append(t)
    return (pg, R, []), T_
def tag26(c, F, R, T_):
    """which of the parts a wall belongs to"""
    m = F.P(F.W / 2, 0, -.5)[[0, 2]]; q = Point((m - c.b['cen']) @ c.U / S, (m - c.b['cen']) @ c.b['d'] / S); return min(zip(R[1], T_), key=lambda z: z[0][0].distance(q))[1]
def jul26(F, x, v, w, col, h=1.0, n=None):
    """a rail across a tall window"""
    [F.box('trim', x - .05, x + w + .05, v + t, v + t + .05, .07, .11, col, .2, 'flrtu', dens=5) for t in (.08, h)]; n = n or max(3, int(w / .16)); [F.box('trim', x + w * i / n - .012, x + w * i / n + .012, v + .1, v + h, .08, .10, col, .2, 'flr', dens=4, occ=False) for i in range(n + 1)]
# ---- the black stone tenements opposite the car park: three tall floors of flats, no shops
for _i in (235511619, 235511610): _ten17((_i,), (.205, .168, .112), 0, 0, 3, (.065, .060, .055)); B17[_i]['tn']['gab'] = ('rubble', (.165, .135, .095))
# ---- the new flats at Wallace Street: cream brick with a dark metal top floor and stair
CRB, ZNC, BKF, PKB, BRZ = (.520, .445, .335), (.072, .077, .082), (.022, .023, .025), (.450, .255, .165), (.300, .190, .085)
def flat26(c, F, lo, top, col, xs, fh=2.9, f0=0, mat='brick', big=True, bal=True):
    n = int((top - lo + .4) / fh)
    for i, x in enumerate(xs):
        for j in range(f0, n):
            tall = i % 2 == 0 and big; w, h, s_ = (1.75, 2.05, .25) if tall else (.95, 1.55, .80); v = lo + j * fh + s_
            if x - w / 2 < .2 or x + w / 2 > F.W - .2: continue
            window(c, F, x - w / 2, v, w, h, 'win2' if tall else 'win1', c.r.choice(['live', 'bed', 'kit']), BKF, col); F.box('trim', x - w / 2 - .06, x + w / 2 + .06, v - .07, v, 0, .07, BKF, .2, 'flrtu', dens=5); tall and bal and j and jul26(F, x - w / 2, v, w, BKF)
def l_wal26(c):
    R, T_ = parts26(c, [(None, 14.3, 'a')]); stair = np.array([516.2, 1926.0])
    def face(c, F, lo, top, outer, main):
        if F.W < 1.2: return
        F.zone(0, lo + 11.55, F.W, F.H, 'clad', ZNC); m = F.P(F.W / 2, 0, 0)[[0, 2]]; k = max(1, round(F.W / 2.9)); sp = F.W / k
        if np.linalg.norm(m - stair) < 6 and F.W < 14: F.zone(0, 0, F.W * .45, F.H, 'clad', ZNC); outer and door(c, F, F.W * .2, lo + .12, 1.0, 2.1, (.05, .05, .055))
        flat26(c, F, lo, top, CRB, [(i + .5) * sp for i in range(k)])
    blockwork(c, dict(mat='brick', col=CRB, face=face, par=.35, cope=(.12, .125, .13), roof=lambda c, h, t, a: ('felt', (.115, .12, .125))), R)
LANDM[1150044468] = l_wal26
# ---- the long new block at Titan Boulevard: a dark tower with bronze balconies on the corner, cream and pink brick either side
TOWP = [(534.6, 1944.8), (541.2, 1937.8), (551.0, 1948.3), (544.2, 1954.6)]; CRMP = [(551.0, 1948.3), (544.2, 1954.6), (552.6, 1961.0), (558.9, 1953.2)]; PNKP = [(552.4, 1951.0), (547.0, 1957.5), (566.0, 1972.0), (574.0, 1963.0)]; WTOP = [(482.0, 1994.0), (491.0, 1985.2), (499.5, 1994.5), (490.0, 2003.0)]
def l_tit26(c):
    R, T_ = parts26(c, [(TOWP, 20.3, 't'), (CRMP, 17.4, 'c'), (PNKP, 14.6, 'p'), (WTOP, 20.3, 'w'), (None, 14.9, 'b')]); W = c.w
    def face(c, F, lo, top, outer, main):
        L = F.W
        if L < 1.0: return
        g = tag26(c, F, R, T_); nn = F.N[[0, 2]]; rd = nn @ np.array([.69, -.72]); bv = nn @ np.array([-.72, -.69])
        if g == 't':
            F.zone(0, 0, L, F.H, 'clad', ZNC); n = 7; fh = (top - lo) / n
            if rd > .8 and L > 6:                                                 # open balconies in a bronze frame, towards the road
                a = F.W - 6.2 if F.P(0, 0, 0)[0] > F.P(L, 0, 0)[0] else .2; b = a + 6.0; F.zone(a, lo + 2.9, b, F.H, 'clad', BRZ); [F.box('clad', x - .16, x + .16, lo + 2.9, F.H, 0, 1.3, BRZ, .3, 'flrt', dens=5) for x in (a, b)]; F.box('clad', a, b, F.H - .35, F.H, 0, 1.3, BRZ, .3, 'flrtub', dens=5)
                for j in range(1, n):
                    v = lo + j * fh; F.box('plain', a + .1, b - .1, v - .14, v + .04, 0, 1.25, (.16, .16, .165), .4, 'flrtu', dens=5); jul26(F, a + .2, v, b - a - .4, BKF, 1.05, 26); [F.box('trim', a + .2 + (b - a - .4) * i / 26 - .012, a + .2 + (b - a - .4) * i / 26 + .012, v + .1, v + 1.05, 1.18, 1.20, BKF, .2, 'flr', dens=4, occ=False) for i in range(27)]; F.box('trim', a + .15, b - .15, v + 1.03, v + 1.08, 1.17, 1.22, BKF, .2, 'flrtu', dens=5); glaze(c, F, a + .9, v + .1, 2.4, 2.1, 2, 'inight', .1, BKF, .06); glaze(c, F, a + 3.7, v + .1, 1.4, 2.1, 1, 'inight', .1, BKF, .06)
                xs = [x for x in np.arange(1.5, L, 2.9) if x < a - 1 or x > b + 1]; flat26(c, F, lo, top, ZNC, xs, fh, 1, big=False)
            else:
                k = max(1, round(L / 3.1)); sp = L / k; flat26(c, F, lo, top, ZNC, [(i + .5) * sp for i in range(k)], fh, 1, big=False)
                if bv > .8 and L > 8: [F.box('clad', (i + .5) * sp - .75, (i + .5) * sp - .58, lo + j * fh + .55, lo + j * fh + 2.55, 0, .45, BRZ, .3, 'flrtub', dens=5) or F.box('clad', (i + .5) * sp - .75, (i + .5) * sp + .62, lo + j * fh + 2.4, lo + j * fh + 2.55, 0, .45, BRZ, .3, 'flrtub', dens=5) for i in range(k) for j in range(1, n) if i % 2 == 0]
            if outer and L > 5: k = max(2, round(L / 2.6)); [F.zone(L * (i + .15) / k, lo + .25, L * (i + .85) / k, lo + 2.5, 'clad', BRZ if i % 2 else BKF) for i in range(k)]
        elif g == 'c':
            F.zone(0, 0, L, F.H, 'brick', CRB); k = max(1, round(L / 2.4)); flat26(c, F, lo, top, CRB, [(i + .5) * L / k for i in range(k)], 2.9, 1, big=False); [F.zone((i + .5) * L / k - .55, lo + .3, (i + .5) * L / k + .55, lo + 2.5, 'clad', (.12, .09, .07)) for i in range(k)]
        elif g == 'p':
            F.zone(0, 0, L, F.H, 'brick', PKB); k = max(1, round(L / 2.75)); n = int((top - lo + .4) / 2.9)
            for i in range(k):
                x = (i + .5) * L / k
                for j in range(n):
                    v = lo + j * 2.9 + .3; w = 1.5 if i % 2 == 0 else .8
                    if x - w / 2 < .2 or x + w / 2 > L - .2: continue
                    i % 2 == 0 and F.zone(x - w / 2 - .55, v - .05, x - w / 2, v + 2.15, 'clad', (.10, .085, .075)); window(c, F, x - w / 2, v, w, 2.1, 'win2' if w > 1 else 'win1', c.r.choice(['live', 'bed', 'kit']), BKF, PKB); i % 2 == 0 and j and jul26(F, x - w / 2, v, w, BKF)
        else:
            w_ = 7.6; k = max(1, round(L / w_)); w_ = L / k
            for i in range(k):
                a = i * w_; gr = i % 2 == 1 and k > 2; cl = ZNC if gr else CRB; F.zone(a, 0, a + w_, F.H, 'clad' if gr else 'brick', cl); gr or F.zone(a, top - 2.9, a + w_, F.H, 'clad', ZNC) if i % 4 == 2 else None; flat26(c, F, lo, top, cl, [a + w_ * p for p in (.25, .72)], 2.9, 0)
                if outer and i % 2 == 0 and bv > .8: door(c, F, a + w_ * .46, lo + .12, 1.0, 2.1, (.05, .05, .055))
    blockwork(c, dict(mat='brick', col=CRB, face=face, par=.35, cope=(.10, .105, .11), roof=lambda c, h, t, a: ('felt', (.115, .12, .125))), R)
LANDM[1305478287] = l_tit26
# ---- the flats of the 1990s along the north side, in yellow brick
YLB, RDB, BLB, RFD = (.400, .262, .125), (.215, .066, .044), (.040, .036, .036), (.060, .047, .040)
def st_red26(c):
    """four floors, red brick at the foot, in the bands and round the balconies"""
    DW = (.075, .045, .035)
    def face(c, F, lo, top, outer, main):
        L = F.W
        if L < 1.4: return
        outer and F.zone(0, 0, L, lo + .95, 'brick', RDB); k = max(1, round(L / 3.0)); sp = L / k; n = 4; fh = (top - lo) / n
        for z in (1, 2, 3): F.zone(0, lo + z * fh - .02, L, lo + z * fh + .13, 'brick', RDB)
        F.zone(0, top - .42, L, top, 'brick', RDB); ends = L > 9
        for i in range(k):
            x = (i + .5) * sp; red = (i % 4 == 1 and L > 8) or (L < 6 and i == 0)
            if red: F.zone(x - 1.15, lo + .3, x + 1.15, top, 'brick', RDB)
            for j in range(n):
                v = lo + j * fh
                if red and not (j == 0 and outer and fronts(c, F) < -.5): glaze(c, F, x - .7, v + .15, 1.4, 2.1, 2, 'inight', .1, DW, .06); j and (F.box('plain', x - .95, x + .95, v - .05, v + .07, 0, .35, (.32, .30, .26), .4, 'flrtu', dens=5), jul26(F, x - .9, v + .05, 1.8, (.30, .05, .04), .95, 12))
                elif red: door(c, F, x - .5, lo + .12, 1.0, 2.1, (.24, .04, .03))
                else: w = 1.45 if i % 2 == 0 else .8; window(c, F, x - w / 2, v + .85, w, 1.3, 'win2' if w > 1 else 'win1', c.r.choice(['live', 'bed', 'kit']), DW, YLB)
    return dict(mat='brick', col=YLB, face=face, par=.0, vc=(.07, .05, .04), roof=lambda c, h, t, a: ('tile', RFD) if t else ('felt', (.09, .09, .095)))
def st_blk26(n, bal=(.05, .075, .11), glz=()):
    """yellow brick with thin black bands at the foot, white windows; glz: corners on the map where a glazed bay goes up under a gable"""
    def st(c):
        def face(c, F, lo, top, outer, main):
            L = F.W
            if L < 1.4: return
            if outer: [F.zone(0, lo + v, L, lo + v + .16, 'brick', BLB) for v in (.0, .55, 1.0, 1.9, 2.3)]
            F.zone(0, top - .5, L, top - .34, 'brick', BLB); F.zone(0, top - .16, L, top, 'brick', BLB); k = max(1, round(L / 2.9)); sp = L / k; fh = (top - lo) / n; fr = F.N[[0, 2]] @ np.array([-.68, .73]) > .7
            for i in range(k):
                x = (i + .5) * sp; fd = i % 3 == (1 if k > 3 else 0) and L > 5
                for j in range(n):
                    v = lo + j * fh
                    if j == 0 and outer and i % 6 == 3 and k > 4: door(c, F, x - .5, lo + .14, 1.0, 2.1, (.02, .035, .22)); F.box('trim', x - 1.1, x + 1.1, lo + 2.5, lo + 2.66, 0, .95, (.05, .05, .06), .3, 'flrtub', dens=5); [F.box('trim', x + s_ * 1.0 - .05, x + s_ * 1.0 + .05, 0, lo + 2.5, .85, .95, (.03, .05, .16), .3, 'flrt', dens=5) for s_ in (-1, 1)]; continue
                    if fd and j: glaze(c, F, x - .75, v + .2, 1.5, 2.05, 2, 'inight', .1, UP, .07); jul26(F, x - .85, v + .15, 1.7, bal, .95, 10); [F.box('trim', x - .85, x + .85, v + .5, v + .55, .07, .11, bal, .2, 'flrtu', dens=5)]
                    else: w = 1.35 if i % 2 == 0 else 1.0; window(c, F, x - w / 2, v + .85, w, 1.3, 'win2', c.r.choice(['live', 'bed', 'kit']), UP, YLB); F.box('plain', x - w / 2 - .08, x + w / 2 + .08, v + .73, v + .83, 0, .06, BLB, .3, 'flrtu', dens=5)
        return dict(mat='brick', col=YLB, face=face, par=.0, vc=(.06, .05, .045), roof=lambda c, h, t, a: ('tile', RFD) if t else ('felt', (.09, .09, .095)))
    return st
def l_628(c): blockwork(c, st_red26(c), regs20(c, [([(558.6, 1918.4), (563.0, 1913.8), (584.9, 1934.3), (580.7, 1938.9)], 11.4, 2.3), ([(563.2, 1913.6), (577.6, 1897.8), (584.7, 1904.5), (570.3, 1920.2)], 11.4, 2.3)]))
LANDM[235511628] = l_628
def l_623(c):
    blockwork(c, st_blk26(4)(c), regs20(c, [([(586.8, 1952.2), (600.8, 1965.2), (605.7, 1960.0), (591.7, 1947.0)], 11.0, 1.9), ([(580.6, 1946.5), (586.8, 1952.2), (599.5, 1938.6), (593.3, 1932.8)], 11.6, 2.0)])); W = c.w; y = min(q[2] for q in c.b['seg'])
    # the glazed bay under a gable at the corner, with its glass porch
    a, b = np.array([581.0, 1946.9]), np.array([585.6, 1951.1]); d = np.array([-.68, .73]); a, b = a + d * .12, b + d * .12; G = Frame(W, a, b, y + KH - 1.1 * S, 1.1 + 11.7, 'brick', YLB, .4, 7); G = G if G.N[[0, 2]] @ d > 0 else Frame(W, b, a, y + KH - 1.1 * S, 1.1 + 11.7, 'brick', YLB, .4, 7); G.lo = lo = 1.1; L = G.W; [G.zone(0, lo + v, L, lo + v + .16, 'brick', BLB) for v in (.0, .55, 1.0, 1.9, 2.3, 11.2, 11.5)]
    [(window(c, G, L / 2 + (.06 if s_ > 0 else -1.86), lo + 2.9 * j + .35, 1.8, 2.0, 'win2', c.r.choice(['live', 'bed']), UP, YLB), G.box('trim', L / 2 - 1.9, L / 2 + 1.9, lo + 2.9 * j + 1.25, lo + 2.9 * j + 1.33, 0, .06, UP, .2, 'flrtu', dens=5)) for j in range(1, 4) for s_ in (-1, 1)]; slabdoor(c, G, L / 2 - .8, lo + .1, 1.6, 2.2, (.05, .045, .045), 2, .2, 1); G.finish(); gable(c, G, 1.5, 'brick', YLB); verge_(c, G, lo + 11.7, 1.5, (.08, .07, .065), .14); [W.poly('brick', [G.P(t, 0, 0), G.P(t, lo + 11.7, 0), G.P(t, lo + 11.7, -.3), G.P(t, 0, -.3)], YLB, dens=6, two=True) for t in (0, L)]
    [W.poly('tile', up_(z), RFD, dirt=.4, dens=6, two=True) for z in ([G.P(-.2, lo + 11.62, .25), G.P(L / 2, lo + 13.28, .25), G.P(L / 2, lo + 13.28, -4.4), G.P(-.2, lo + 11.62, -4.4)], [G.P(L / 2, lo + 13.28, .25), G.P(L + .2, lo + 11.62, .25), G.P(L + .2, lo + 11.62, -4.4), G.P(L / 2, lo + 13.28, -4.4)])]
    [G.box('trim', x - .06, x + .06, 0, lo + 2.7, 1.9, 2.02, (.06, .055, .05), .3, 'flrt', dens=5) for x in (L / 2 - 1.5, L / 2 + 1.5)]; [W.poly('metal', up_(z), (.30, .32, .31), dirt=.3, dens=6, two=True) for z in ([G.P(L / 2 - 1.8, lo + 2.65, 2.2), G.P(L / 2, lo + 3.4, 2.2), G.P(L / 2, lo + 3.4, 0), G.P(L / 2 - 1.8, lo + 2.65, 0)], [G.P(L / 2, lo + 3.4, 2.2), G.P(L / 2 + 1.8, lo + 2.65, 2.2), G.P(L / 2 + 1.8, lo + 2.65, 0), G.P(L / 2, lo + 3.4, 0)])]; return c
LANDM[235511623] = l_623
LANDM[235511612] = lambda c: blockwork(c, st_blk26(2)(c), regs20(c, [([(623.0, 1978.8), (627.1, 1974.3), (610.0, 1958.5), (605.9, 1962.9)], 5.7, 2.0)]))
LANDM[235511621] = lambda c: blockwork(c, st_blk26(4, (.03, .06, .26))(c), regs20(c, [([(621.3, 1984.1), (626.8, 1978.1), (645.4, 1995.6), (640.3, 2002.0)], 11.0, 2.0), ([(642.0, 2002.0), (636.6, 1997.0), (655.9, 1976.7), (661.2, 1981.5)], 11.0, 2.0)]))
# ---- Hume Street corner: the funeral parlour's low stone front, the tall red stone hall with its blue doors, a brick hall, and painted walls to the square
def l_hum26(c):
    RS, RSD, RBK, PNT, GRN = (.300, .145, .095), (.340, .175, .120), (.230, .085, .055), (.330, .085, .045), (.20, .135, .11); HALL = [(560.5, 1889.5), (567.5, 1896.3), (574.2, 1890.0), (567.0, 1883.0)]; BRH = [(567.0, 1883.0), (574.2, 1890.0), (579.5, 1887.0), (564.0, 1873.0)]; FUN = [(552.0, 1898.0), (560.5, 1889.5), (567.5, 1896.3), (557.3, 1907.5)]; R, T_ = parts26(c, [(HALL, 12.6, 'h'), (FUN, 5.0, 'f'), (BRH, 4.4, 'b'), (None, 4.1, 'w')]); DF = (.50, .49, .47)
    def face(c, F, lo, top, outer, main):
        L = F.W; g = tag26(c, F, R, T_)
        if L < 1.2: return
        hs = F.N[[0, 2]] @ np.array([.69, .73]) > .7; sw = F.N[[0, 2]] @ np.array([-.65, .76]) > .7
        if g == 'h':
            F.zone(0, 0, L, F.H, 'ashlar' if hs else 'brick', RS if hs else RBK)
            if hs:
                F.zone(0, 0, L, lo + .9, 'plain', GRN); dx = [L * .2, L * .8]
                for x, cl in zip(dx, ((.02, .07, .22), (.02, .07, .22))): F.zone(x - 1.5, lo, x + 1.5, lo + 4.4, 'ashlar', RSD); slabdoor(c, F, x - 1.0, lo + .1, 2.0, 2.6, cl, 2, .3, 1); glaze(c, F, x - 1.0, lo + 2.75, 2.0, .8, 4, 'inight', .2, UP, .08); F.box('ashlar', x - 1.5, x + 1.5, lo + 3.7, lo + 4.4, 0, .1, RSD, .4, 'flrtu', dens=6)
                F.box('plain', -.03, L + .03, lo + 4.45, lo + 4.75, 0, .22, RSD, .4, 'flrtu', dens=7); k = 3
                for i in range(k):
                    for j in (0, 1): x = L * (i + .5) / k; v = lo + 5.5 + j * 3.6; F.zone(x - .85, v - .25, x + .85, v + 2.5, 'plain', RSD); window(c, F, x - .6, v, 1.2, 2.15, 'wins', 'kit', UP, RSD); F.box('plain', x - .95, x + .95, v + 2.35, v + 2.55, 0, .16, RSD, .4, 'flrtu', dens=6)
                F.box('plain', -.05, L + .05, top - .1, top + .3, 0, .3, RSD, .4, 'flrtub', dens=7)
        elif g == 'f':
            F.zone(0, 0, L, F.H, 'ashlar' if hs else 'harl', RS if hs else PNT)
            if hs:
                F.zone(0, 0, L, lo + .95, 'plain', GRN); k = max(3, round(L / 2.6)); sp = L / k
                for i in range(k):
                    x = (i + .5) * sp
                    if i == (0 if F.P(0, 0, 0)[0] < F.P(L, 0, 0)[0] else k - 1): slabdoor(c, F, x - .85, lo + .1, 1.7, 2.3, (.57, .56, .54), 2, .2, 1); glaze(c, F, x - .85, lo + 2.5, 1.7, .75, 1, 'inight', .2, UP, .08)
                    else: window(c, F, x - .95, lo + 1.1, 1.9, 2.3, 'win2', 'blind' if 0 else 'kit', UP, RSD)
                    F.box('ashlar', i * sp - .2, i * sp + .2, lo + .95, lo + 3.7, 0, .14, RSD, .4, 'flrt', dens=6)
                F.box('plain', -.02, L + .02, lo + .9, lo + 1.02, 0, .12, RSD, .4, 'flrtu', dens=6); F.box('plain', -.05, L + .05, lo + 3.7, lo + 4.1, 0, .25, RSD, .4, 'flrtub', dens=7); F.box('plain', -.05, L + .05, top - .15, top + .35, 0, .18, (.17, .10, .07), .4, 'flrtub', dens=7)
        elif g == 'b':
            F.zone(0, 0, L, F.H, 'brick', RBK)
            if hs and L > 5: slabdoor(c, F, L / 2 - .7, lo + .15, 1.4, 2.4, (.34, .025, .03), 2, .2, 1); [window(c, F, x - .9, lo + 1.3, 1.8, 1.5, 'win4' if 'win4' in MATS_ else 'win2', 'kit', DF, RBK) for x in (L * .2, L * .8)]; F.box('plain', .3, L - .3, lo + 3.0, lo + 3.25, 0, .06, (.15, .07, .05), .4, 'flrtu', dens=6)
            else: [window(c, F, x, lo + 1.3, 1.3, 1.5, 'win2', 'kit', DF, RBK) for x in np.arange(1.4, L - 2, 3.4)]
        else:
            F.zone(0, 0, L, F.H, 'harl', PNT); F.zone(0, 0, L, lo + .3, 'plain', (.16, .05, .03))
            if sw and L > 10: [window(c, F, x, lo + 1.6, 1.5, 1.3, 'win2', 'kit', (.13, .12, .12), PNT) for x in np.arange(L * .62, L - 2.2, 2.6)]
    blockwork(c, dict(mat='brick', col=RBK, face=face, par=.3, cope=(.20, .11, .08), roof=lambda c, h, t, a: ('felt', (.095, .090, .090))), R); W = c.w; y = min(q[2] for q in c.b['seg'])
    # the gable of the brick hall and its roof, a slate roof and chimneys on the tall one
    for q, e, rs, mt, cl in ((((570.3, 1893.2), (577.4, 1886.9), (566.3, 1876.6), (560.0, 1883.7)), 4.6, 2.3, 'slate', (.075, .073, .076)), (((567.6, 1896.1), (574.0, 1890.1), (567.0, 1883.2), (560.7, 1889.4)), 12.9, 2.6, 'slate', (.085, .082, .083))):
        A, B, C_, D_ = [np.array(v) for v in q]; up = lambda p, h: (p[0], y + KH + h * S, p[1]); M0, M1 = (A + B) / 2, (C_ + D_) / 2; n_ = (M0 - M1) / np.linalg.norm(M0 - M1); M0o = M0 + n_ * .02
        W.poly('brick' if e < 6 else 'ashlar', [up(A, e - .3), up(B, e - .3), up(M0, e + rs)], RBK if e < 6 else RS, dens=6, two=True); W.poly('brick', [up(C_, e - .3), up(D_, e - .3), up(M1, e + rs)], RBK, dens=6, two=True); [W.poly(mt, up_([up(a_, e - .25), up(M0 + n_ * .12, e + rs), up(M1, e + rs), up(b_, e - .25)]), cl, dirt=.4, dens=6, two=True) for a_, b_ in ((A, D_), (B, C_))]
        if e > 6:
            for M in (M0 - n_ * .6, M1 + n_ * .6): W.cyl('brick', np.array(up(M, e + rs - .6)), np.array(up(M, e + rs + 1.9)), .5 * S, .5 * S, RBK, 4, dens=5)
    return c
LANDM[235511604] = l_hum26
# ---- the Lucky Break without the brick block that stood up behind it
def l_luc26(c):
    R, T_ = parts26(c, [([(509.0, 1904.6), (499.0, 1895.8), (491.0, 1905.6), (500.6, 1914.2)], 7.7, 'a'), (None, 6.3, 'b')]); g = globals(); old = g['blockwork']; g['blockwork'] = lambda c_, st, regs=None: old(c_, st, R)
    try: return l_lucky(c)
    finally: g['blockwork'] = old
LANDM[235511633] = l_luc26

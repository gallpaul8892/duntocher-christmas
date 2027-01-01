# ================================================= Drumry Road and Duntocher Road, looked at in street pictures: grey four-in-a-block houses with red panels, old stone villas (exec'd after cbpaul10.py)
def l_four(c, WL=(.395, .365, .315), PN=(.30, .040, .034), RF=(.105, .088, .074), arch=True):
    """grey roughcast blocks of four flats: two doors under flat hoods, panels round the end windows, a stone-sided stair up each end, one tall chimney in the middle"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); L0 = a1 - a0; n = 2 if L0 > 23 else 1; WL = V(WL, r, .04); H = 5.7; D_ = t1 - t0
    f, _, lo = c.box4(a0, a1, t0, t1, H, 'dash', WL, dens=(7, 6, 5, 6), y=y); F, Rr, B, Lf = f; c.wall = WL; g = lo + .16; w = L0 / n; BN = (.10, .065, .045); [q.zone(0, 0, q.W, lo + .35, 'plain', (.14, .13, .12)) for q in f]
    for k in range(n):
        X = lambda p: (k + p) * w
        for p in (.18, .30, .43, .57, .70, .82):
            end = p in (.18, .82); mid = p in (.43, .57)
            if end: F.zone(X(p) - .72, lo + 3.05, X(p) + .72, lo + 5.25, 'dash', PN); F.zone(X(p) - .58, lo + 3.05, X(p) + .58, lo + 3.55, 'dash', PN)
            window(c, F, X(p) - .5, lo + 3.6, 1.0, 1.15, 'win2', r.choice(['bed', 'live', 'bath']), UP, PN if end else WL)
            if end: door(c, F, X(p) - .48, g, .95, 2.05, r.choice([UP, UP, (.20, .03, .03), (.05, .07, .12)])); F.box('trim', X(p) - .95, X(p) + .95, lo + 2.55, lo + 2.66, 0, .75, BN, .3, 'flrtu', dens=6)
            else:
                if mid and arch: F.zone(X(p) - .78, lo + .35, X(p) + .78, lo + 2.75, 'dash', PN)
                window(c, F, X(p) - .5, lo + .95, 1.0, 1.45, 'win2', r.choice(['live', 'kit']), UP, PN if mid and arch else WL)
        [window(c, B, X(p) - .6, lo + v, 1.2, 1.2, 'win2', r.choice(['kit', 'bed', 'bath']), UP) for p in (.15, .38, .62, .85) for v in (1.0, 3.6)]; chimney(c, F, X(.5), -D_ / 2, lo + H + .7, 1.7, 2.1, .9, 'brick', (.33, .26, .18), 4, along=True)
    for q, sg in ((Lf, 1), (Rr, -1)):                                          # the outside stairs to the flats above
        m = q.W * .55; slabdoor(c, q, m, lo + 2.9, .9, 2.0, (.10, .06, .045), 1, .12, 1); window(c, q, q.W * .22, lo + 3.6, .8, 1.0, 'win1', 'bath', UP); nn = 9; ln = 2.7; s0 = m + .45
        for i in range(nn): d0 = .05; u = s0 - .55 + (1 if sg > 0 else -1) * (-i * ln / nn); a, b = (u - ln / nn, u) if sg > 0 else (u, u + ln / nn); q.box('plain', min(a, b), max(a, b), 0, lo + 2.9 * (1 - (i + 1) / (nn + 1)), 0, 1.15, (.30, .285, .26), .5, 'flrt', dens=5)
        q.box('plain', s0 - .6, s0 + .7, 0, lo + 2.88, 0, 1.2, (.30, .285, .26), .5, 'flrt', dens=5); q.box('dash', s0 - .6, s0 + .7, lo + 2.88, lo + 3.75, 1.1, 1.22, WL, .4, 'fblrt', dens=5)
    fin(f); roof(c, F, D_, lo + H, min(1.9, D_ * .22), .4, .12, 'tile', RF, hip=(0, 0), vcol=BN, fasc=True); gutter(c, B, 0, L0, lo + H - .05, .4); [gable(c, q, min(1.9, D_ * .22), 'dash', WL) for q in (Lf, Rr)]; return c
def l_villa(st, dr=None, sl=(.060, .062, .068), gab=False, fr=None):
    def g(c):
        """a detached stone villa: windows in pairs, a door with a round head in the middle, a bay on one side, a piended slate roof on wide dark eaves"""
        a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); DR = dr or tuple(min(.6, 1.45 * v) for v in st); H = 6.5; D0 = t1 - t0; D_ = min(D0, 10.5); L = a1 - a0; L = min(L, 15.); m0 = (a0 + a1) / 2; a0, a1 = m0 - L / 2, m0 + L / 2
        f, _, lo = c.box4(a0, a1, t1 - D_, t1, H, 'rubble', st, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = st; BN = (.065, .042, .032)
        def pair(q, u, v, h, n=2, w=.92):
            a = u - (n * w + (n - 1) * .24) / 2; q.zone(a - .2, v - .18, a + n * w + (n - 1) * .24 + .2, v + h + .24, 'plain', DR); [window(c, q, a + i * (w + .24), v, w, h, 'wins', 'live', fr or UP, DR) for i in range(n)]; q.box('plain', a - .26, a + n * w + (n - 1) * .24 + .26, v - .2, v - .02, 0, .1, DR, .4, 'flrtu', dens=7)
        fl = r.random() < .5; X = lambda p: L * (1 - p) if fl else L * p
        if gab:                                                                # a gabled bay running up through both floors
            x = X(.24); bw = 3.6; G = Frame(W, F.P(x - bw / 2, 0, .9)[[0, 2]], F.P(x + bw / 2, 0, .9)[[0, 2]], F.P(0, 0, 0)[1], lo + H + .3, 'rubble', st, .4, 7); G.lo = lo; [(G.zone(.35, lo + v - .2, bw - .35, lo + v + 2.15, 'plain', DR), [window(c, G, .5 + i * .9, lo + v, .8, 1.9, 'wins', 'live', UP, DR) for i in range(3)]) for v in (.95, 4.15)]; G.finish(); [W.poly('rubble', z, st, dirt=.45, dens=6, two=True) for z in ([F.P(u, 0, .9), F.P(u, 0, 0), F.P(u, lo + H + .3, 0), F.P(u, lo + H + .3, .9)] for u in (x - bw / 2, x + bw / 2))]; gable(c, G, 2.3, 'rubble', st); verge_(c, G, lo + H + .3, 2.3, DR, .13)
            for z in ([G.P(-.15, lo + H + .25, .2), G.P(bw / 2, lo + H + 2.75, .2), G.P(bw / 2, lo + H + 2.75, -4.6), G.P(-.15, lo + H + .25, -3.0)], [G.P(bw / 2, lo + H + 2.75, .2), G.P(bw + .15, lo + H + .25, .2), G.P(bw + .15, lo + H + .25, -3.0), G.P(bw / 2, lo + H + 2.75, -4.6)]): W.poly('slate', up_(z), sl, dirt=.5, dens=6, two=True)
        else: pair(F, X(.22), lo + 4.0, 1.75); pair(F, X(.22), lo + .95, 1.85)
        pair(F, X(.80), lo + 4.0, 1.75); pair(F, X(.5), lo + 4.0, 1.75, 1)
        if gab: pair(F, X(.80), lo + .95, 1.85)
        else: bayw(c, F, X(.80) - 1.45, lo + .2, 2.9, .85, 'rubble', st, 'slate', sl)
        u = X(.5); F.zone(u - .85, lo, u + .85, lo + 3.05, 'plain', DR); slabdoor(c, F, u - .55, lo + .25, 1.1, 2.2, r.choice([(.05, .10, .16), (.10, .03, .025), (.03, .07, .05)]), 1, .25, 1); ring(c, F, u, lo + 2.45, 0, .55, .02, 'plain', (.05, .06, .07), 14, 0, math.pi); ring(c, F, u, lo + 2.45, .55, .8, .07, 'plain', DR, 14, 0, math.pi, dep=.07)
        for q in f: q.box('trim', -.1, q.W + .1, lo + H - .16, lo + H + .02, 0, .42, BN, .3, 'flrtu', dens=5)
        [pair(q, q.W * p, lo + v, 1.6, 1) for q in (Rr, Lf) for p in (.3, .72) for v in (1.0, 4.05) if r.random() < .7]; [window(c, B, B.W * p - .5, lo + v, 1.0, 1.5, 'wins', 'kit', UP) for p in (.2, .5, .8) for v in (1.0, 4.1)]; fin(f); rs = D_ * .32; roof(c, F, D_, lo + H, rs, .42, .1, 'slate', sl, hip=(D_ * .46, D_ * .46), vcol=BN, fasc=True); gutter(c, B, 0, L, lo + H - .05, .42)
        for u_ in (.35, L - .35): chimney(c, F, u_, -D_ * .5, lo + H - .2, 1.9, 2.5, .8, 'rubble', st, 4, along=False)
        if D0 > 12: k, _, l2 = c.box4(a0 + L * .2, a1 - L * .25, t0, t1 - D_, 3.4, 'rubble', st, y=y); [window(c, k[2], k[2].W * p - .5, l2 + 1.1, 1.0, 1.3, 'win2', 'kit', UP) for p in (.3, .7)]; fin(k); pitched(c, k, l2 + 3.4, 1.9, 'slate', sl, .2, 't', vcol=BN)
        return c
    return g
for _i in (1157263679, 1157749345, 1157749346, 203633977, 203633979, 203633978, 203633975): LANDM[_i] = l_four
for _i in (1157263687, 1160899858): LANDM[_i] = lambda c: l_four(c, (.455, .415, .375), (.20, .085, .060), (.115, .10, .09), False)
LANDM[1160899863] = l_villa((.255, .205, .140)); LANDM[1160899862] = l_villa((.165, .130, .085), (.30, .245, .165)); LANDM[1160899861] = l_villa((.215, .140, .100), (.27, .175, .125)); LANDM[1160899859] = l_villa((.225, .120, .080), None, gab=True)

def l_gabsemi(c):
    """the pairs above Duntocher Road: white harl with dark toothed corners, two small gables side by side in the middle of a piended slate roof, windows in threes"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); D0 = t1 - t0; D_ = min(D0, 9.2); L = a1 - a0; mm = (a0 + a1) / 2; L = min(L, 18.); a0, a1 = mm - L / 2, mm + L / 2; H = 5.5; SL = V((.088, .085, .082), r, .1); QU = (.085, .050, .038); pal = [(.655, .645, .61), (.64, .585, .46), (.62, .62, .61), (.50, .51, .51), (.66, .65, .62)]; C2 = [V(pal[int(r.random() * 5)], r, .03) for _ in range(2)]
    f, _, lo = c.box4(a0, a1, t1 - D_, t1, H, 'harl', C2[0], dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = C2[0]; F.zone(L / 2, 0, L, lo + H, 'harl', C2[1]); B.zone(0, 0, L / 2, lo + H, 'harl', C2[1]); Rr.zone(0, 0, Rr.W, lo + H, 'harl', C2[1]); bc = (.05, .045, .045) if r.random() < .5 else (.20, .045, .035); [q.zone(0, 0, q.W, lo + .5, 'plain', bc) for q in f]
    for u0, sg in ((0, 1), (L, -1)):                                           # the corners, long and short
        for i in range(13): w = .46 if i % 2 else .27; v = lo + .5 + i * .385; F.box('brick', min(u0, u0 + sg * w), max(u0, u0 + sg * w), v, v + .36, 0, .03, QU, .3, 'flrtu', dens=6)
        q = Lf if sg > 0 else Rr; e_ = q.W if sg > 0 else 0
        for i in range(13): w = .27 if i % 2 else .46; v = lo + .5 + i * .385; q.box('brick', min(e_, e_ - sg * w), max(e_, e_ - sg * w), v, v + .36, 0, .03, QU, .3, 'flrtu', dens=6)
    for h in (0, 1):
        X = (lambda p: p * L / 2) if h == 0 else (lambda p: L - p * L / 2); cl = C2[h]; fr = UP
        window(c, F, X(.22) - 1.05, lo + .95, 2.1, 1.35, 'win4', 'live', fr, cl); window(c, F, X(.78) - .95, lo + .95, 1.9, 1.35, 'win3', 'kit', fr, cl); window(c, F, X(.22) - .85, lo + 3.55, 1.7, 1.25, 'win3', 'bed', fr, cl); window(c, F, X(.74) - .85, lo + 3.55, 1.7, 1.25, 'win3', 'bed', fr, cl); door(c, F, X(.50) - .48, lo + .2, .95, 2.05, r.choice([UP, (.04, .045, .05), (.10, .03, .03), (.05, .08, .14)]), wall=cl); F.box('trim', X(.50) - .8, X(.50) + .8, lo + 2.5, lo + 2.62, 0, .7, (.08, .07, .065), .3, 'flrtu', dens=6)
        gablet(c, F, X(.74), lo + H - .3, 2.9, 1.35, 'harl', cl, SL, 3.2, 'slate', (.055, .05, .05)); [window(c, B, B.W * (p if h else 1 - p) - .6, lo + v, 1.2, 1.2, 'win2', u, UP) for p, u in ((.12, 'bath'), (.34, 'kit')) for v in (1.0, 3.55)]
    [window(c, q, q.W * .5 - .45, lo + v, .9, 1.1, 'win1', 'bath', UP) for q in (Rr, Lf) for v in (1.1, 3.6) if r.random() < .6]; fin(f); rs = D_ * .36; roof(c, F, D_, lo + H, rs, .32, .1, 'slate', SL, hip=(D_ * .45, D_ * .45), vcol=(.055, .05, .05), fasc=True); gutter(c, B, 0, L, lo + H - .05, .32); chimney(c, F, L / 2, -D_ * .5, lo + H + rs - .9, 1.7, 1.8, .75, 'brick', (.30, .22, .15), 4, along=True)
    if D0 > 10.5: k, _, l2 = c.box4(a0 + L * .1, a1 - L * .5, t0, t1 - D_, 2.6, 'harl', C2[1], y=y); window(c, k[2], k[2].W * .5 - .7, l2 + 1.0, 1.4, 1.1, 'win2', 'kit', UP); fin(k); flat(c, k, l2 + 2.5, .2)
    return c
def l_tw2(c):
    """two floors of tan stone-faced flats, a pair of brown boarded bays with their own little gables in the middle"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); ST, BN, RF = (.36, .275, .170), (.085, .045, .033), (.085, .066, .055); H = 5.5; L, D_ = a1 - a0, t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'pblock', ST, dens=(7, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = ST; RD_ = (.68, .73) if c.b['id'] == 1368103813 else None; F = max(f, key=lambda q: dirF(q, RD_)) if RD_ else F; L = F.W; fr = (.10, .055, .04)
    for p in (.12, .88): [window(c, F, L * p - .6, lo + v, 1.2, 1.25, 'win2', 'bed', fr, ST) for v in (.95, 3.6)]
    for p in (.37, .63):
        x = L * p; w = 2.7; G = Frame(W, F.P(x - w / 2, 0, .6)[[0, 2]], F.P(x + w / 2, 0, .6)[[0, 2]], F.P(0, 0, 0)[1], lo + H - .1, 'clad', BN, .3, 7); G.lo = lo; [W.poly('clad', z, BN, dirt=.3, dens=6, two=True) for z in ([F.P(u, 0, .6), F.P(u, 0, 0), F.P(u, lo + H, 0), F.P(u, lo + H, .6)] for u in (x - w / 2, x + w / 2))]; [window(c, G, .3, lo + v, 2.1, 1.4, 'win3', 'live', fr, BN) for v in (.95, 3.6)]; G.finish()
        gablet(c, G, w / 2, lo + H - .25, w + .3, 1.25, 'clad', BN, RF, 3.4, 'tile', fr)
    for q in f:
        q.zone(0, 0, q.W, lo + .3, 'plain', (.20, .15, .10))
        if q is not F: k = max(1, round(q.W / 4.)); [window(c, q, q.W * (i + .5) / k - .6, lo + v, 1.2, 1.25, 'win2', r.choice(['bed', 'kit']), fr, ST) for i in range(k) for v in (.95, 3.6) if c.open(q, q.W * (i + .5) / k, lo + v)]
    fin(f); S_ = f[0] if f[0].W >= f[1].W else f[1]; dp = min(f[0].W, f[1].W); roof(c, S_, dp, lo + H, dp * .24, .45, .1, 'tile', RF, hip=(dp * .45, dp * .45), vcol=fr, fasc=True); O = f[(f.index(S_) + 2) % 4]; gutter(c, O, 0, O.W, lo + H - .05, .45); return c
for _i in range(1234721978, 1234721984): LANDM[_i] = l_gabsemi
LANDM[1368103813] = l_tw2; LANDM[1368103098] = l_tw2
LANDM[1368103100] = l_villa((.285, .215, .130), gab=True); LANDM[1368103101] = l_villa((.315, .245, .155)); LANDM[1368103099] = l_villa((.30, .225, .135), gab=True)
for _i in range(1234721978, 1234721984): cbtown.FSTY[_i] = ('hwhite', 1.0)

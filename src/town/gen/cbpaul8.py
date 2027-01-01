# ================================================= Dalmuir, looked at in street pictures: the square with KeyStore and its shops, the row from Yara to Picasso, the flats along Dumbarton Road, red tenement streets with rendered gables (exec'd after cbpaul7.py)
LS, LSF = 'Liberation Sans', 'Liberation Serif'
def let8(c, F, text, font, u, v, size, d, col, bold=1, it=0, maxw=None, thick=.03):
    """lettering centred on u, its baseline at v"""
    g = glyphs(text, font, 100, bold, it); x0, _, x1, _ = g.bounds; k = size if not maxw or (x1 - x0) * size <= maxw else maxw / (x1 - x0); letters(c, F, text, font, u - (x1 - x0) * k / 2, v, k, d, col, bold, it, thick)
def board8(c, F, u0, u1, v0, v1, col, items=(), d=.16, mat='trim'):
    """a shop's board: items = (text, font, across 0-1, up 0-1, size in metres, colour, options)"""
    F.box(mat, u0, u1, v0, v1, 0, d, col, .15, 'flrtu', dens=8); w, h = u1 - u0, v1 - v0
    for text, font, x, y, size, cl, o in items: let8(c, F, text, font, u0 + w * x, v0 + h * y, size, d, cl, o.get('bold', 1), o.get('it', 0), o.get('max', .96) * w, o.get('thick', .025))
def l_dalrow(c):
    """the row on Dumbarton Road between Pattison Street and Dunn Street: a low flat-roofed run of shops"""
    a0, a1, t0, t1 = bbox(c); W = c.w; H = 3.75; BK, WT, GR = (.020, .021, .024), (.66, .66, .65), (.025, .17, .055); BRK = (.13, .070, .050); f, y, lo = c.box4(a0, a1, t0, t1, H, 'brick', BRK, dens=(8, 5, 4, 5)); F = f[0]; L = F.W; c.b = dict(c.b, rc=None); g = lo + .12
    X = lambda a: a - a0; y0, y1, y2, y3, y4 = X(-7.4), X(.3), X(6.3), X(17.8), L
    # Yara: dark glass behind a long black board
    F.zone(0, 0, y0, lo + H, 'plain', BK); board8(c, F, 0, y0 - .1, lo + 2.72, lo + 3.72, BK, (('YARA LOUNGE', LS, .245, .25, .66, (.62, .60, .58), dict(max=.44)), ('&', LS, .535, .24, .72, (.50, .03, .03), {}), ('RESTAURANT', LS, .78, .25, .66, (.62, .60, .58), dict(max=.36))), .2)
    for k, (p, q) in enumerate(((.3, 4.0), (4.3, 8.0), (11.6, 13.7), (13.9, y0 - .35))): glaze(c, F, p, g + .1, q - p, 2.35, 2, 'icafe', .35, (.16, .16, .16), .12, lc=WRM)
    glaze(c, F, 8.3, g, 3.0, 2.45, 3, 'icafe', .5, (.42, .42, .42), .5, door=1, lc=WRM); W.poly('plain', up_([F.P(7.9, g - .03, .1), F.P(11.7, g - .03, .1), F.P(11.7, g - .06, 1.7), F.P(7.9, g - .06, 1.7)]), (.09, .20, .05), dens=6)
    # Star Hardware
    board8(c, F, y0 + .05, y1 - .05, lo + 2.72, lo + 3.62, GR, (('Star Hardware', LS, .5, .42, .58, WT, dict(max=.78)), ('Home Hardware + Paint Tools + Electrical Goods', LS, .5, .12, .17, WT, dict(max=.9, thick=.012)))); glaze(c, F, y0 + .3, g + .1, 2.1, 2.4, 1, 'imkt', .6, WT, lc=COOL); glaze(c, F, y0 + 2.7, g, 1.2, 2.5, 1, 'imkt', .6, WT, .5, door=0, lc=COOL); glaze(c, F, y0 + 4.2, g + .1, 3.1, 2.4, 2, 'imkt', .6, WT, lc=COOL)
    for i in range(5): F.box('trim', y0 + 2.45 - .02 * i, y0 + 2.62, g + .1 + i * .34, g + .36 + i * .34, .02, .16, ((.45, .05, .04), (.05, .20, .42), (.50, .38, .04), (.06, .28, .10), (.40, .40, .40))[i], .2, 'flrtu', dens=6)
    # Yan's Garden: purple surround, blue shutter
    PU = (.085, .028, .105); F.zone(y1, 0, y2, lo + H, 'plain', PU); board8(c, F, y1 + .35, y2 - .35, lo + 2.66, lo + 3.45, (.02, .30, .12), (("YAN'S GARDEN", LSF, .40, .42, .50, (.60, .62, .55), dict(max=.70)), ('Quality Chinese Food to Take Away', LSF, .40, .12, .18, (.60, .62, .55), dict(max=.62, thick=.012)))); shutterb(c, F, y1 + .4, g, y2 - y1 - .8, 2.5, (.045, .24, .36)); F.box('trim', y1, y2, lo + 3.45, lo + 3.62, 0, .2, PU, .2, 'flrtu', dens=6)
    # the pharmacy, white with its name twice
    NV = (.018, .035, .14); BU = (.02, .16, .40); F.zone(y2, 0, y3, lo + H, 'plain', WT); m = (y3 - y2) / 2
    for s_ in (0, 1): board8(c, F, y2 + s_ * m + .02, y2 + (s_ + 1) * m - .02, lo + 2.70, lo + 3.72, WT, (('DALMUIR', LS, .36, .30, .50, NV, dict(max=.44)), ('Pharmacy +', LS, .76, .52, .24, BU, dict(max=.30)), ('Healthcare', LS, .76, .24, .24, BU, dict(max=.30))))
    glaze(c, F, y2 + .25, g + .05, 2.0, 2.4, 1, 'iclass', .6, WT, lc=COOL); glaze(c, F, y2 + 2.45, g, 1.5, 2.45, 2, 'iclass', .6, WT, .6, door=0, lc=COOL); glaze(c, F, y2 + 4.1, g + .05, m - 4.3, 2.4, 1, 'iclass', .6, WT, lc=COOL); [let8(c, F, t, LS, y2 + m + 1.6, g + 1.95 - i * .30, .20, .01, BU, 0, 0, None, .012) for i, t in enumerate(('Providing the', 'Dalmuir community', 'the healthcare it', 'truly deserves.'))]
    F.box('trim', y2 + m - .06, y2 + m + .06, lo + 2.5, lo + 3.3, .2, .95, (.02, .22, .30), .2, 'flrtub', dens=6)
    # Picasso at the corner
    F.zone(y3, 0, y4, lo + H, 'plain', BK); board8(c, F, y3 + .1, y4 - .1, lo + 2.55, lo + 3.68, BK, (('Picasso', LSF, .58, .36, .74, (.62, .60, .58), dict(it=1, max=.5)), ('PIZZAS   KEBABS   BURGERS   CURRIES', LS, .5, .035, .15, (.62, .60, .58), dict(max=.92, thick=.012)))); F.box('trim', y3 + .1, y4 - .1, lo + 2.50, lo + 2.72, .165, .175, (.45, .025, .02), .1, 'f', dens=7); [shutterb(c, F, y3 + .25 + i * 2.75, g, 2.6, 2.3, (.42, .42, .42)) for i in (0, 1)]
    [F.box('brick', x - .09, x + .09, 0, lo + H, 0, .05, BRK, .4, 'flr', dens=5) for x in (0.1, y3)]; [backs(c, q, lo, H) for q in (f[2],)]; fin(f); flat(c, f, lo + H - .25, .28, (.20, .20, .20)); return c
def l_keyst(c):
    """KeyStore and the post office on Dalmuir Square: white ribbed panels over blue shopfronts, tall slots of glass, a brick tower of a stair at the back corner, low shops at the other end"""
    y = min(q[2] for q in c.b['seg']); W = c.w; c.b = dict(c.b, rc=None); WH, BRK, CON, BL_ = (.60, .60, .58), (.105, .048, .036), (.27, .265, .25), (.018, .060, .27); WT = (.66, .66, .65); DKF = (.05, .055, .06)
    f, _, lo = c.box4(-25.6, 11.1, -12.8, 12.8, 8.4, 'plain', WH, dens=(8, 6, 4, 7), y=y); F, Rr, B, Lf = f; L = F.W; g = lo + .1; X = lambda a: a + 25.6; s1 = X(5.1)
    [q.zone(0, 0, q.W, lo + 3.1, 'brick', BRK) for q in f]; Lf.zone(0, lo + 3.1, Lf.W, lo + 8.4, 'plain', CON); B.zone(0, lo + 3.1, B.W, lo + 8.4, 'plain', CON)
    for q, cl, st in ((F, WH, 1.22), (Rr, WH, 1.22), (Lf, CON, .42), (B, CON, .84)): [q.box('plain', u, u + .05, lo + 3.12, lo + 8.3, 0, .03, tuple(.72 * v for v in cl), .4, 'flr', dens=5, occ=False) for u in np.arange(st, q.W - .1, st)]; q.box('trim', -.05, q.W + .05, lo + 8.28, lo + 8.46, 0, .09, DKF, .2, 'flrtu', dens=5); q.box('plain', 0, q.W, lo + 3.02, lo + 3.2, 0, .12, tuple(.8 * v for v in cl), .4, 'ftu', dens=6)
    for a in (-11.6, -8.0, -4.4, -.8, 2.6, 5.8): x = X(a); F.zone(x - .62, lo + 3.2, x + .62, lo + 8.3, 'plain', (.07, .07, .068)); glaze(c, F, x - .42, lo + 4.2, .84, 3.9, 1, 'ioff', .3, (.5, .5, .5), .35, rail=2.2); F.box('plain', x - .62, x + .62, lo + 3.3, lo + 4.1, 0, .28, (.16, .125, .085), .4, 'flrtu', dens=6)
    # the blue shopfronts
    F.zone(0, 0, s1, lo + 3.1, 'plain', BL_); n = 6; w = s1 / n
    for i in range(n): u = i * w; i == 0 and glaze(c, F, u + .9, g, 2.2, 2.5, 2, 'imkt', .75, BL_, .6, door=0, lc=COOL); glaze(c, F, u + (3.4 if i == 0 else .35), g + .45, w - (3.7 if i == 0 else .7), 2.05, 2 if i else 1, 'imkt', .75, WT, .14, lc=COOL); F.box('trim', u + (3.3 if i == 0 else .3), u + w - .3, g, g + .42, 0, .05, WT, .2, 'flrtu', dens=6); F.box('trim', u - .18, u + .18, 0, lo + 3.1, 0, .14, BL_, .2, 'flrt', dens=7)
    F.box('trim', 0, s1 + .2, lo + 2.72, lo + 3.1, 0, .22, BL_, .2, 'flrtu', dens=7); board8(c, F, .1, X(-10.2), lo + 3.12, lo + 4.12, BL_, (('KeyStore', LS, .46, .34, .58, WT, dict(it=1, max=.4)), ('more', LS, .63, .62, .28, (.50, .05, .06), dict(it=1)), ('CONVENIENCE', LS, .46, .10, .18, WT, dict(max=.34, thick=.012)), ('CO', LS, .955, .52, .30, BL_, {}), ('OP', LS, .955, .16, .30, BL_, {})), .2); F.box('trim', X(-10.2) - 1.3, X(-10.2), lo + 3.12, lo + 4.12, .2, .215, WT, .1, 'f', dens=7); let8(c, F, 'CO', LS, X(-10.2) - .65, lo + 3.64, .34, .216, BL_, 1, 0, None, .012); let8(c, F, 'OP', LS, X(-10.2) - .65, lo + 3.26, .34, .216, BL_, 1, 0, None, .012)
    disc2(c, F, 'clock', .95, lo + 3.62, .01, .2) if 0 else None; ring(c, F, .95, lo + 3.62, 0, .52, .225, 'trim', (.52, .03, .03), 20); F.box('trim', .35, 1.55, lo + 3.52, lo + 3.72, .225, .235, WT, .1, 'f', dens=7); let8(c, F, 'POST OFFICE', LS, .95, lo + 3.57, .14, .236, (.45, .02, .02), 1, 0, 1.1, .008)
    board8(c, Lf, Lf.W - 7.4, Lf.W - 1.0, lo + 2.55, lo + 3.45, BL_, (('KeyStore', LS, .36, .34, .50, WT, dict(it=1, max=.5)), ('CONVENIENCE', LS, .36, .10, .16, WT, dict(max=.4, thick=.012)))); Lf.box('trim', Lf.W - 7.2, Lf.W - 1.2, lo + 1.0, lo + 2.35, 0, .04, (.55, .36, .06), .1, 'flrtu', dens=8); rr = random.Random(4)
    for i in range(40): u, v = Lf.W - 7.1 + rr.random() * 5.6, lo + 1.05 + rr.random() * 1.05; Lf.box('trim', u, u + rr.uniform(.1, .5), v, v + rr.uniform(.08, .22), .04, .045, rr.choice([(.50, .10, .05), (.08, .30, .35), (.55, .50, .30), (.10, .22, .08), (.45, .20, .35)]), .1, 'f', dens=6, occ=False)
    for u in (Lf.W - 6.0, Lf.W - 2.6): Lf.zone(u - .6, lo + 4.0, u + .6, lo + 7.6, 'plain', (.10, .10, .10)); glaze(c, Lf, u - .45, lo + 4.2, .9, 3.2, 1, 'ioff', .2, (.5, .5, .5), .2); Lf.box('trim', u - .42, u + .42, lo + 4.3, lo + 5.6, .0, .03, (.55, .56, .60), .1, 'f', dens=6); Lf.box('trim', u - .42, u + .42, lo + 5.6, lo + 6.1, .0, .03, BL_, .1, 'f', dens=6)
    fin(f); flat(c, f, lo + 8.2, .22, (.10, .10, .11), (.055, .055, .058))
    # the brick stair block
    t, _, _ = c.box4(-33.8, -25.6, -5., 3.1, 6.2, 'brick', BRK, dens=(6, 3, 6, 8), y=y); TL = t[3]; hs = lambda s: 6.2 + (2.3 * max(0., 1 - abs(s - 5.4) / 5.4) if s < 5.4 else 2.3 * (1 - (s - 5.4) / 8.1)); tw = TL.W
    glaze(c, TL, 5.6, lo + 2.9, .9, 3.6, 1, 'stair' if 'stair' in SG else 'ioff', .5, DKF, .2); slabdoor(c, t[0], 2.0, g, 1.9, 2.2, (.30, .30, .30), 2, .5, 1); t[0].box('trim', 1.4, 5.2, lo + 2.5, lo + 3.0, 0, .2, (.10, .11, .12), .2, 'flrtu', dens=6); TL.box('trim', tw - 1.7, tw - .5, lo + 1.0, lo + 2.5, 0, .04, (.52, .42, .22), .1, 'flrtu', dens=7); fin(t)
    for z, flip in ((TL, 0), (t[1], 1)): P_ = lambda s: z.P(z.W - s if flip else s, lo + hs(s), 0); W.poly('brick', [z.P(z.W if flip else 0, lo + 6.2, 0), z.P(0 if flip else z.W, lo + 6.2, 0), P_(tw), P_(5.4), P_(0)][::-1 if flip else 1], BRK, dirt=.4, dens=7, two=True)
    Q = lambda s, e: TL.P(s, lo + hs(s) + .02, -8.2 if e else .05); [W.poly('felt', up_([Q(a, 0), Q(b, 0), Q(b, 1), Q(a, 1)]), (.08, .08, .085), dens=4) for a, b in ((0, 5.4), (5.4, tw))]; [W.poly('brick', [t[k].P(0, lo + 6.2, 0), t[k].P(t[k].W, lo + 6.2, 0), t[k].P(t[k].W, lo + hs(s), 0), t[k].P(0, lo + hs(s), 0)], BRK, dens=5, two=True) for k, s in ((0, tw), (2, 0))]
    # the low end: bookmaker, cafe and its neighbour
    for (p, q, r0, r1), units in (((11.1, 23.3, -12.8, 10.2), (('Ladbrokes', (.48, .022, .022), 9.0, 'ioff'), ('', (.05, .05, .055), 2.9, 'inight'))), ((23.3, 33.7, -12., 4.2), (('DALMUIR CAFE', (.02, .15, .08), 5.4, 'icafe'), ('', (.035, .04, .045), 4.6, 'ibarber')))):
        h, _, _ = c.box4(p, q, r0, r1, 3.6, 'brick', BRK, dens=(8, 5, 4, 5), y=y); G = h[0]; u = .15; [v.zone(0, lo + 3.0, v.W, lo + 3.6, 'plain', WH) for v in h[1:]]
        for nm, cl, ww, ins in units: board8(c, G, u, u + ww, lo + 2.62, lo + 3.55, cl, ((nm, LS, .32 if nm == 'Ladbrokes' else .5, .30, .46, WT, dict(max=.6)),) if nm else ()); glaze(c, G, u + .3, g + .3, ww * .58, 2.1, 2, ins, .6, WT, lc=COOL if ins == 'ioff' else WRM); glaze(c, G, u + ww * .58 + .6, g, 1.1, 2.4, 1, ins, .6, WT, .4, door=0, lc=COOL if ins == 'ioff' else WRM); u += ww + .1
        backs(c, h[2], lo, 3.6); fin(h); flat(c, h, lo + 3.35, .27, (.5, .5, .49), (.06, .06, .063))
    return c
def l_dallib(c):
    """the white-roofed hall at the end of the square: brick piers, a band of windows under a deep pale eaves board"""
    c.b = dict(c.b, rc=None); a0, a1, t0, t1 = bbox(c); f, y, lo = c.box4(a0, a1, t0, t1, 4.3, 'brick', (.20, .125, .085), dens=(6, 6, 6, 6)); W = c.w; WT = (.64, .64, .62)
    for q in f:
        k = max(2, round(q.W / 3.5)); s = q.W / k; [(q.zone(i * s + .35, lo + 2.1, (i + 1) * s - .35, lo + 3.4, 'plain', WT), glaze(c, q, i * s + .45, lo + 2.15, s - .9, 1.1, 3, 'ioff', .4, WT, .1)) for i in range(k) if not (q is f[0] and i == k // 2)]; q.box('trim', -.3, q.W + .3, lo + 3.55, lo + 4.3, 0, .35, WT, .3, 'flrtu', dens=6)
    F = f[0]; k = max(2, round(F.W / 3.5)); s = F.W / k; glaze(c, F, (k // 2) * s + .5, lo + .1, s - 1., 2.6, 2, 'inight', .5, (.10, .11, .13), .5, door=0, lc=WRM); fin(f); flat(c, f, lo + 4.1, .22, WT, (.50, .51, .51)); L, D = F.W, f[1].W
    for u in (.25, .5, .75): z = [F.P(L * u - .15, lo + 4.14, .1), F.P(L * u + .15, lo + 4.14, .1), F.P(L * u + .15, lo + 4.14, -D), F.P(L * u - .15, lo + 4.14, -D)]; W.poly('felt', up_(z), (.07, .07, .075), dens=4)
    return c
BRF = (.065, .038, .026)
def sty_dalA(c):
    """three storeys of buff brick with red brick bays standing forward, brown windows, a dark tiled roof"""
    r = c.r; BU, RE = (.42, .265, .135), (.235, .068, .040)
    def face(c, F, lo, top, outer, main):
        if F.W < 1.6: return
        n = 3; fh = (top - lo) / n; F.zone(0, 0, F.W, lo + .9, 'brick', RE); f_ = F.W > 7; k = max(1, round(F.W / 3.0)); sp = F.W / k; ent = f_ and c.b['id'] == 229203403 and dirF(F, (-.44, .9)) > .8
        for i in range(k):
            u = (i + .5) * sp; red = f_ and i % 5 in (1,) or (f_ and i in (0, k - 1))
            if not c.open(F, u, lo + 1): continue
            if red and sp > 2.4: F.box('brick', u - sp / 2 + .05, u + sp / 2 - .05, 0, top - .05, 0, .55, RE, .4, 'flrt', dens=7); z = Frame(c.w, F.P(u - sp / 2 + .05, 0, .55)[[0, 2]], F.P(u + sp / 2 - .05, 0, .55)[[0, 2]], F.P(0, 0, 0)[1], .01, 'brick', RE); [window(c, z, z.W / 2 - 1.0, lo + j * fh + .95, 2.0, 1.3, 'win3', 'live', BRF, RE) for j in range(n)]; continue
            door_ = f_ and not red and i % 5 == 3
            for j in range(n):
                v = lo + j * fh
                if door_ and j == 0: F.box('plain', u - 1.05, u + 1.05, lo, lo + 2.9, 0, .10, (.38, .30, .19), .4, 'flrt', dens=7); slabdoor(c, F, u - .7, lo + .12, 1.4, 2.15, (.06, .035, .025), 2, -.1 if 0 else .25, 1)
                elif door_: window(c, F, u - .6, v + .5, 1.2, 1.9, 'win2', 'stair', BRF, BU)
                else: window(c, F, u - .62, v + .95, 1.25, 1.3, 'win2', r.choice(['live', 'bed', 'kit']), BRF, BU)
        F.box('brick', 0, F.W, top - .42, top - .26, 0, .05, RE, .3, 'ftu', dens=6)
    return dict(mat='brick', col=V(BU, r, .03), face=face, par=.15, vc=BRF, roof=lambda c, h, t, a: ('tile', (.070, .058, .052)) if t else ('felt', (.08, .08, .085)))
def sty_dalB(c):
    """the red flats on Pattison Street: painted brick, tall slots of blue glass up the stairs, dark hoods over the doors"""
    r = c.r; RE = (.215, .060, .042); BG = (.012, .075, .30)
    def face(c, F, lo, top, outer, main):
        if F.W < 1.6: return
        n = 3; fh = (top - lo) / n; f_ = F.W > 7; k = max(1, round(F.W / 2.9)); sp = F.W / k
        for i in range(k):
            u = (i + .5) * sp
            if not c.open(F, u, lo + 1): continue
            if f_ and i % 5 == 2:
                F.zone(u - .75, lo + 2.9, u + .75, top - .4, 'plain', (.03, .032, .036)); [F.box('trim', u - .62, u + .62, v, v + .78, 0, .03, BG if q % 3 else (.10, .16, .24), .05, 'f', dens=7) for q, v in enumerate(np.arange(lo + 3.0, top - 1.0, .86))]; slabdoor(c, F, u - .6, lo + .1, 1.2, 2.15, (.045, .05, .06), 2, .35, 1)
                z = [F.P(u - 1.9, lo + 2.55, 1.25), F.P(u + 1.9, lo + 2.55, 1.25), F.P(u + 1.9, lo + 3.0, 0), F.P(u - 1.9, lo + 3.0, 0)]; c.w.poly('tile', up_(z), (.035, .033, .034), dens=6, two=True); F.box('trim', u - 1.9, u + 1.9, lo + 2.42, lo + 2.56, 0, 1.26, (.03, .03, .033), .2, 'flru', dens=5); [c.w.cyl('trim', F.P(u + x, 0, 1.15), F.P(u + x, lo + 2.5, 1.15), .06 * S, .06 * S, (.03, .03, .033), 6, dens=4) for x in (-1.8, 1.8)]; continue
            for j in range(n): big = i % 5 in (0, 4); window(c, F, u - (1.0 if big else .55), lo + j * fh + .95, 2.0 if big else 1.1, 1.3, 'win3' if big else 'win2', r.choice(['live', 'bed', 'kit']), BRF, RE)
    return dict(mat='brick', col=V(RE, r, .03), face=face, par=.15, vc=(.05, .04, .04), roof=lambda c, h, t, a: ('tile', (.060, .052, .050)) if t else ('felt', (.08, .08, .085)))
DALE = {802304582: (.69, .72), 229203337: (-.69, -.72)}                       # which way the white corner looks, along the road
def sty_dalC(c):
    """the newer flats facing the square: red-brown brick, strips of window over window with pale panels between, white render at the doors, and a white corner over brick with a dark boxed bay where Roberts Street comes in"""
    r = c.r; RE, PA, DK, WT = (.235, .078, .050), (.40, .47, .48), (.045, .050, .058), (.60, .595, .57); GY = (.085, .092, .105); E = np.array(DALE.get(c.b['id'], (0, 0))); pts = np.array(c.b['poly'].exterior.coords); far = (pts @ E).max()
    def bay(c, F, a, b, lo, fh, top):
        """two floors of dark boxed glass let into the corner"""
        F.zone(a, lo + fh + .25, b, top - .25, 'trim', GY); [F.box('trim', p, q, v0, v1, 0, .10, GY, .2, 'flrtu', dens=6) for p, q, v0, v1 in ((a, b, lo + fh + .22, lo + fh + .34), (a, b, top - .34, top - .22), (a, a + .08, lo + fh + .3, top - .3), (b - .08, b, lo + fh + .3, top - .3))]
        for j in (1, 2):
            w = min(1.9, b - a - .5); u = (a + b - w) / 2; window(c, F, u, lo + j * fh + .55, w, 1.85, 'win3' if w > 1.3 else 'win1', 'live', DK, GY)
            for h in (0, .5): F.box('metal', u - .05, u + w + .05, lo + j * fh + .62 + h, lo + j * fh + .66 + h, .10, .14, (.30, .31, .32), .1, 'ftu', dens=5)
            [F.box('metal', x - .01, x + .01, lo + j * fh + .62, lo + j * fh + 1.14, .11, .13, (.30, .31, .32), .1, 'flr', dens=4) for x in np.arange(u, u + w + .02, w / 12)]
    def face(c, F, lo, top, outer, main):
        if F.W < 1.6: return
        n = 3; fh = (top - lo) / n; W_ = F.W; P0, P1 = F.P(0, 0, 0)[[0, 2]], F.P(W_, 0, 0)[[0, 2]]; f_ = W_ > 9; x0, x1 = 0, W_
        if E.any():
            at = 0 if P0 @ E > P1 @ E else 1; near = max(P0 @ E, P1 @ E) > far - 1.2
            if f_ and near and dirF(F, (.71, -.70)) > .6:                      # the road side: white over brick for the last six metres
                a, b = (0, 6.2) if at == 0 else (W_ - 6.2, W_); F.zone(a, lo + fh + .1, b, top, 'harl', WT); g = lambda p, q: (p, q) if at == 0 else (W_ - q, W_ - p); bay(c, F, *g(.02, 2.7), lo, fh, top)
                for j, u, w in ((0, 2.0, 1.7), (0, 4.9, 1.1), (1, 4.6, 1.15), (2, 4.6, 1.15)): z = g(u - w / 2, u + w / 2); window(c, F, z[0], lo + j * fh + .95, w, 1.3, 'win2' if w > 1.2 else 'win1', 'live', DK, WT if j else RE)
                x0, x1 = (6.2, W_) if at == 0 else (0, W_ - 6.2)
            elif W_ > 5 and dirF(F, E) > .8:                          # the end wall round the corner
                k_ = dirF(F, (.71, -.70)); at = 0 if P0 @ np.array([.71, -.70]) > P1 @ np.array([.71, -.70]) else 1; g = lambda p, q: (p, q) if at == 0 else (W_ - q, W_ - p); z = g(0, W_ - 2.2); F.zone(z[0], lo + fh + .1, z[1], top, 'harl', WT); bay(c, F, *g(.02, 1.7), lo, fh, top)
                for j in range(3):
                    for u in np.arange(3.2, W_ - 1, 2.6): z = g(u - .5, u + .5); window(c, F, z[0], lo + j * fh + .95, 1.0, 1.3, 'win1', 'bed', DK, WT if j else RE)
                F.box('trim', -.05, W_ + .05, top - .12, top + .06, 0, .28, DK, .2, 'flrtu', dens=5); return
        k = max(1, round((x1 - x0) / 2.45)); sp = (x1 - x0) / k
        for i in range(k):
            u = x0 + (i + .5) * sp; m = i % 6
            if not c.open(F, u, lo + 1): continue
            if f_ and m in (0, 5):                                            # the strips: glass over pale panel, all in a dark frame
                F.zone(u - .95, lo + .3, u + .95, top - .1, 'trim', DK)
                for j in range(n): v = lo + j * fh; F.box('trim', u - .85, u + .85, v + .12 if j else lo + .38, v + .92, 0, .05, PA, .15, 'flrtu', dens=6); window(c, F, u - .85, v + 1.0, 1.7, 1.55, 'win3', 'live', DK, DK)
                continue
            if f_ and m == 2 and (i // 6) % 2 == 0:
                F.zone(u - 1.1, 0, u + 1.1, lo + 2 * fh - .2, 'harl', WT); slabdoor(c, F, u - .55, lo + .1, 1.1, 2.15, (.06, .065, .075), 1, .3, 1); F.box('trim', u - 1.3, u + 1.3, lo + 2.5, lo + 2.66, 0, 1.25, DK, .2, 'flrtu', dens=6); [window(c, F, u - .45, lo + j * fh + .9, .9, 1.4, 'win1', 'stair', DK, RE) for j in (1, 2)]; continue
            for j in range(n): w = 1.5 if m == 3 else .8; window(c, F, u - w / 2, lo + j * fh + 1.0, w, 1.3, 'win2' if w > 1 else 'win1', r.choice(['live', 'bed', 'kit', 'bath']), DK, RE)
        F.box('trim', -.05, F.W + .05, top - .12, top + .06, 0, .28, DK, .2, 'flrtu', dens=5)
    return dict(mat='brick', col=V(RE, r, .03), face=face, par=.1, cope=DK, vc=DK, roof=lambda c, h, t, a: ('slate', (.060, .055, .054)) if t else ('felt', (.08, .08, .085)))
def sty_castle(c):
    """the small streets behind the flats (Castle Street, French Street): red brick pairs under low dark roofs, a white corner with a tall slot of window, pale boarding in the gables"""
    r = c.r; RE, WT, BD, DK, GB = (.235, .075, .048), (.60, .595, .57), (.36, .42, .47), (.045, .050, .058), (.40, .45, .50)
    def face(c, F, lo, top, outer, main):
        W_ = F.W
        if W_ < 1.6: return
        n = max(1, round((top - lo) / 2.65)); fh = (top - lo) / n; F.box('trim', -.05, W_ + .05, top - .10, top + .05, 0, .30, DK, .2, 'flrtu', dens=5)
        if W_ < max(9.5, .74 * max(c.b['L'], c.b['W']) / S):                 # a gable end: the white turret of the stair at the front corner
            s_ = F.P(W_, 0, 0)[[0, 2]] - F.P(0, 0, 0)[[0, 2]]; at = 1 if s_ @ np.array(c.b['d']) > 0 else 0; a = W_ - 3.0 if at else .6; F.zone(a - .1, 0, a + 2.5, top, 'harl', WT); F.box('harl', a, a + 2.4, 0, top + .5, 0, .75, WT, .3, 'lrtu', dens=7); F.box('trim', a - .25, a + 2.65, top + .5, top + .64, 0, 1.05, DK, .2, 'flrtu', dens=6)
            G = Frame(c.w, F.P(a, 0, .75)[[0, 2]], F.P(a + 2.4, 0, .75)[[0, 2]], F.P(0, 0, 0)[1], top + .5, 'harl', WT, .4, 7); G.lo = lo; G.zone(.2, lo + .3, 1.5, top + .35, 'trim', DK); window(c, G, .35, lo + .5, 1.0, fh + .1, 'win1', 'stair', DK, DK); window(c, G, .35, lo + fh + .85, 1.0, min(1.5, top + .25 - lo - fh - .85), 'win1', 'stair', DK, DK); G.finish(); window(c, F, (a - 2.2) if at else a + 3.6, lo + .95, 1.1, 1.3, 'win2', 'kit', DK, RE) if W_ > 7.5 else None; return
        k = max(2, round(W_ / 2.55)); sp = W_ / k; u_ = max(1, round(W_ / 8.5))
        for i in range(k):
            u = (i + .5) * sp; fr = fronts(c, F) > .6
            if not c.open(F, u, lo + 1): continue
            m = i % max(2, k // u_)
            if m == 0 and fr or not fr and m == 1: slabdoor(c, F, u - .5, lo + .1, 1.0, 2.1, r.choice([(.05, .09, .19), (.25, .05, .04), (.06, .065, .075), (.09, .17, .12)]), 1, .3, 1); F.box('trim', u - .9, u + .9, lo + 2.4, lo + 2.54, 0, 1.0, DK, .2, 'flrtu', dens=6); n > 1 and window(c, F, u - .45, lo + fh + .95, .9, 1.25, 'win1', 'bath', DK, RE); continue
            for j in range(n):
                w = 1.7 if m == 1 else 1.1
                if fr and m == 1 and j: F.zone(u - w / 2 - .2, lo + fh + .1, u + w / 2 + .2, top, 'trim', BD)
                window(c, F, u - w / 2, lo + j * fh + .9, w, 1.3, 'win3' if w > 1.3 else 'win2', r.choice(['live', 'bed', 'kit']), DK, RE)
    return dict(mat='brick', col=V(RE, r, .04), face=face, par=.1, cope=DK, vc=DK, gab=GB, roof=lambda c, h, t, a: ('slate', (.070, .064, .060)) if t else ('felt', (.08, .08, .085)))
def _sty8(fn):
    def g(c): c.b = dict(c.b, rc=None); blockwork(c, fn(c)); return c
    return g
def l_localfit(c):
    """the tyre garage by the canal bridge: a ribbed shed with a gable to the yard, a wide door and a green and black board"""
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); CR, GN = (.40, .395, .34), (.03, .25, .16); f, y, lo = c.box4(a0, a1, t0, t1, 4.2, 'vclad' if 'vclad' in MATS_ else 'metal', CR, dens=(7, 5, 5, 5)); return f, y, lo, CR, GN
def l_tyre(c):
    f, y, lo, CR, GN = l_localfit(c); W = c.w; BL_, WT, YL = (.020, .085, .36), (.66, .66, .65), (.58, .47, .05); F = max(f, key=lambda q: dirF(q, (.60, -.80))); L = F.W; [q.zone(0, 0, q.W, lo + 1.2, 'brick', (.30, .26, .20)) for q in f]; u = L * .10
    shutterb(c, F, u, lo, 5.4, 3.3, (.05, .05, .055)) if 0 else (F.holes.append((u, lo, u + 5.4, lo + 3.3)), F.q('plain', u, lo, u + 5.4, lo + 3.3, -1.6, (.045, .045, .048), .2, dens=5), [W.poly('plain', z, (.07, .07, .075), dens=4, two=True) for z in ([F.P(u, lo, 0), F.P(u, lo + 3.3, 0), F.P(u, lo + 3.3, -1.6), F.P(u, lo, -1.6)], [F.P(u + 5.4, lo, 0), F.P(u + 5.4, lo + 3.3, 0), F.P(u + 5.4, lo + 3.3, -1.6), F.P(u + 5.4, lo, -1.6)], [F.P(u, lo + 3.3, 0), F.P(u + 5.4, lo + 3.3, 0), F.P(u + 5.4, lo + 3.3, -1.6), F.P(u, lo + 3.3, -1.6)])])
    board8(c, F, u - .3, u + 5.7, lo + 3.35, lo + 4.15, (.03, .032, .035), (('Local Fit', LS, .5, .28, .50, (.10, .50, .34), dict(max=.6)),)); x = u + 6.1; w = min(8.6, L - x - .2)
    if w > 3: board8(c, F, x, x + w, lo + 3.0, lo + 4.9, BL_, (('SERVICE FROM £49.99', LS, .5, .70, .44, YL, dict(max=.9)), ('Oil & Filters  Brakes  Exhausts  Batteries', LS, .5, .44, .22, WT, dict(max=.9, thick=.012)), ('HOT Patches  Wheel Alignment  Welding', LS, .5, .24, .22, WT, dict(max=.9, thick=.012)), ('Body works  Smart Repairs  Painting', LS, .5, .05, .22, WT, dict(max=.9, thick=.012))), .25); window(c, F, x + 1.0, lo + 1.1, 1.8, 1.2, 'win3', 'kit', UP); window(c, F, x + 4.2, lo + 1.1, 1.8, 1.2, 'win3', 'kit', UP); rr = random.Random(2); [W.cyl('trim', F.P(x + .4 + i * .78, lo - .02 + j * .2, .75), F.P(x + .4 + i * .78, lo + .17 + j * .2, .75), .33 * S, .33 * S, (.018, .018, .019), 12, cap=True, dens=5) for i in range(int(w / .78) - 1) for j in range(rr.randrange(4, 8))]; W.solids.append([[float(q[0]), float(q[2])] for q in (F.P(x, 0, .3), F.P(x + w - .8, 0, .3), F.P(x + w - .8, 0, 1.15), F.P(x, 0, 1.15))])
    fin(f); pitched(c, f, lo + 4.2, 1.9, 'metal', (.16, .30, .25), .15, 's' if f[0].W > f[1].W else 't', vcol=CR); return c
def l_moto(c):
    """the old filling station next door, now motorcycles: a flat canopy on posts before a low workshop"""
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); NV, WT = (.03, .10, .24), (.64, .64, .62); f, y, lo = c.box4(a0, a1, t0, t1, 3.4, 'harl', (.46, .44, .38), dens=(7, 5, 5, 5)); F = max(f, key=lambda q: dirF(q, (.60, -.80))); L = F.W; board8(c, F, .2, L - .2, lo + 2.6, lo + 3.4, NV, (('MOTORCYCLE STATION', LS, .4, .28, .46, WT, dict(max=.6)), ('MOT  Tyres  Servicing', LS, .84, .32, .24, WT, dict(max=.26, thick=.012))), .18); [shutterb(c, F, L * q - 1.4, lo, 2.8, 2.5, (.44, .45, .45)) for q in (.22, .5)]; glaze(c, F, L * .72, lo + .5, L * .2, 1.7, 2, 'ioff', .4, WT); fin(f); flat(c, f, lo + 3.2, .25); return c
LANDM[229203321] = l_dalrow; LANDM[229203293] = l_keyst; LANDM[229203334] = l_dallib; LANDM[478251207] = l_tyre; LANDM[478251254] = l_moto
for _i in (229203403, 229203324, 229203329): LANDM[_i] = _sty8(sty_dalA)
LANDM[229203401] = _sty8(sty_dalB)
for _i in (802304582, 229203337): LANDM[_i] = _sty8(sty_dalC)
for _i in (229203338, 229203299, 229203315, 229203347, 229203314, 229203356, 229203325, 229203318, 229203364, 229203374, 802304569, 802304570, 802304571, 229203358): LANDM[_i] = _sty8(sty_castle)
# ---------------------------------------- the tower blocks: pale panels, corner columns of glass over blue-grey, a brick storey at the bottom, a red line and a railing round the top
def l_dtower(c):
    r = c.r; pg, R, plant = mass(c); H_ = max(h for z, h, t in R if z.area > 60); n = max(8, round((H_ - .6) / 2.75)); fh = (H_ - .6) / n; z = pg.simplify(.6); PAN, TL, GD, RE = (.60, .595, .565), (.17, .235, .255), (.36, .215, .095), (.25, .075, .048); done = [0]; east = c.b['id'] in (478251229, 229203396)
    def face(c, F, lo, top, outer, main):
        if F.W < 2: return
        k = max(1, round(F.W / 3.3)); sp = F.W / k; F.zone(0, 0, F.W, lo + 2.75, 'brick', RE); gold = east and dirF(F, (1, 0)) < -.8
        for i in range(k):
            col_ = (i in (0, k - 1)) if k > 3 else i == 0
            if gold and not col_: F.zone(i * sp + .1, lo + 2.8, (i + 1) * sp - .1, top - .6, 'plain', GD)
            if col_: F.zone(i * sp + .12, lo + 2.8, (i + 1) * sp - .12, top - .6, 'plain', TL)
            for j in range(n):
                v = lo + .35 + j * fh
                if j == 0 and outer and fronts(c, F) > .6 and i == k // 2 and not done[0]: done[0] = 1; glaze(c, F, i * sp + .3, lo + .1, sp - .6, 2.3, 2, 'inight', .4, (.10, .105, .11), door=0, lc=WRM); continue
                if col_ and j: window(c, F, i * sp + .22, v + .78, sp - .44, 1.5, 'win4', 'live', UP, TL); F.box('trim', i * sp + .2, (i + 1) * sp - .2, v + .68, v + .76, 0, .06, UP, .1, 'ftu', dens=4, occ=False)
                else: window(c, F, (i + .5) * sp - .75, v + .85, 1.5, 1.25, 'win2', 'bed' if (i + j) % 2 else 'kit', UP, PAN)
        [F.box('plain', 0, F.W, lo + 2.7 + j * fh, lo + 2.76 + j * fh, 0, .02, tuple(.82 * x for x in PAN), .4, 'ftu', dens=3, occ=False) for j in range(n)]; F.box('trim', -.05, F.W + .05, top - .30, top + .02, 0, .08, (.42, .075, .045), .2, 'flrtu', dens=4); [F.box('metal', 0, F.W, top + v, top + v + .05, -.25, -.20, (.30, .33, .34), .2, 'ftub', dens=3, occ=False) for v in (.55, 1.05)]; [F.box('metal', u, u + .05, top, top + 1.1, -.25, -.20, (.30, .33, .34), .2, 'flrb', dens=3, occ=False) for u in np.arange(0, F.W, 1.1)]
    c.b = dict(c.b, rc=None); blockwork(c, dict(mat='dash', col=V(PAN, r, .02), face=face, par=.15, cope=(.42, .075, .045), roof=lambda c, h, t, a: ('felt', (.10, .10, .105))), (z, [(z, H_, None)], [p for p in plant if p[4] > H_ + .8] or [(-3, 3, -2, 2, H_ + 2.6)])); return c
for _i in (229203398, 229203396, 478251229, 192667488): LANDM[_i] = l_dtower

def prism8(c, P, H, mat, col, roof, y, dens=6):
    """walls round any outline given in world places, with a flat roof on top"""
    P = [np.array(p, float) for p in P]; g = Polygon([tuple(p) for p in P]); f = []
    for a, e in zip(P, P[1:] + P[:1]):
        F = Frame(c.w, a, e, y + KH - 1.1 * S, H + 1.1, mat, col, .4, dens); m = (a + e) / 2 + F.N[[0, 2]] * .05
        if g.contains(Point(*m)): F = Frame(c.w, e, a, y + KH - 1.1 * S, H + 1.1, mat, col, .4, dens)
        F.lo = 1.1; f.append(F)
    q = Polygon([((p - c.b['cen']) @ c.U / S, (p - c.b['cen']) @ np.array(c.b['d']) / S) for p in P]); roofpoly(c, q, y + KH + H * S, roof[0], roof[1]); return f
def l_meth(c):
    """Clydebank Methodist Church: a plain orange brick box under a deep green copper band, the front held up on concrete posts over a recessed porch"""
    c.b = dict(c.b, rc=None); W = c.w; y = min(q[2] for q in c.b['seg']); BR, CON, CU, WT = (.32, .125, .060), (.24, .225, .19), (.085, .155, .125), (.64, .64, .62); N = [(378.1, 1209.0), (392.1, 1213.0), (389.9, 1221.1), (376.0, 1216.9)]
    f = prism8(c, N, 10.6, 'brick', BR, ('felt', (.50, .51, .52)), y); F = max(f, key=lambda q: dirF(q, (.275, -.961))); L = F.W; lo = 1.1
    for q in f:
        q.zone(0, lo + 8.1, q.W, lo + 10.6, 'metal', CU); [q.box('metal', u - .02, u + .02, lo + 8.12, lo + 10.56, 0, .05, tuple(.72 * v for v in CU), .5, 'flr', dens=5, occ=False) for u in np.arange(.3, q.W, .62)]; q.box('metal', -.04, q.W + .04, lo + 8.02, lo + 8.14, 0, .07, tuple(.6 * v for v in CU), .4, 'flrtu', dens=5); q.box('metal', -.04, q.W + .04, lo + 10.5, lo + 10.66, -.2, .07, tuple(.7 * v for v in CU), .4, 'flrtu', dens=5)
    F.holes.append((.2, lo - .05, L - .2, lo + 3.1)); G = Frame(W, F.P(.2, 0, -3.)[[0, 2]], F.P(L - .2, 0, -3.)[[0, 2]], F.P(0, 0, 0)[1], lo + 3.1, 'brick', tuple(.8 * v for v in BR), .4, 6); G.lo = lo
    slabdoor(c, G, L * .24, lo + .05, 1.8, 2.3, (.05, .055, .06), 4, .3, 1); [glaze(c, G, L * p, lo + .8, L * w, 1.75, n, 'ihall' if 'ihall' in globals() else 'iclass', .3, WT, lc=WRM) for p, w, n in ((.50, .15, 2), (.70, .20, 3))]; G.finish()
    v = lo + 3.1; W.poly('plain', up_([F.P(.2, lo - .03, 0), F.P(L - .2, lo - .03, 0), F.P(L - .2, lo - .03, -3.), F.P(.2, lo - .03, -3.)]), (.20, .195, .18), dirt=.5, dens=5); W.poly('plain', [F.P(.2, v, 0), F.P(L - .2, v, 0), F.P(L - .2, v, -3.), F.P(.2, v, -3.)], (.25, .24, .215), dirt=.3, dens=5, two=True)
    for u in (.2, L - .2): W.poly('brick', [F.P(u, lo - .05, 0), F.P(u, v, 0), F.P(u, v, -3.), F.P(u, lo - .05, -3.)], BR, dirt=.4, dens=5, two=True)
    F.box('plain', 0, L, lo + 3.1, lo + 3.95, 0, .14, CON, .5, 'flrtu', dens=7); [F.box('plain', u - .22, u + .22, lo - .05, lo + 3.1, -.42, .04, CON, .5, 'fblr', dens=6) for u in (.75, L * .34, L * .645, L - .75)]; F.box('brick', 1.1, L * .28, lo - .05, lo + 1.0, -.25, .04, BR, .4, 'fblrt', dens=7)
    board8(c, F, .9, 3.5, lo + 4.9, lo + 6.1, WT, (('Clydebank Methodist Church', LS, .5, .74, .17, (.02, .05, .25), dict(max=.94, thick=.01)), ('Sunday Worship', LS, .62, .44, .15, (.02, .05, .25), dict(max=.6, thick=.008)), ('All welcome', LS, .62, .18, .13, (.30, .03, .03), dict(max=.6, thick=.008))), .05)
    F.box('trim', .55, 1.15, lo + 3.15, lo + 3.85, .14, .17, (.40, .41, .42), .1, 'flrtu', dens=7); F.box('trim', .83, .87, lo + 3.25, lo + 3.75, .17, .185, WT, 0, 'f', dens=8); F.box('trim', .70, 1.0, lo + 3.52, lo + 3.56, .17, .185, WT, 0, 'f', dens=8)
    for q in f:
        if q is not F and q.W > 8: [window(c, q, u, lo + 1.2, .6, 5.6, 'win1', 'hall' if 0 else 'stair', (.10, .10, .10), BR) for u in ((q.W * .3, q.W * .6) if dirF(q, (.96, .27)) < .7 else (q.W * .5,))]
    fin(f); g = prism8(c, [(379.6, 1217.9), (382., 1225.2), (388.9, 1228.), (394.2, 1223.9), (394.2, 1219.), (390.9, 1217.5)], 7.0, 'brick', BR, ('felt', (.48, .49, .50)), y)
    for q in g: q.box('metal', -.04, q.W + .04, lo + 6.7, lo + 7.05, 0, .10, CU, .4, 'flrtu', dens=5); q.W > 4 and [window(c, q, u - .4, lo + 2.2, .8, 3.6, 'win1', 'stair', (.10, .10, .10), BR) for u in np.arange(q.W / 2 - 1.5, q.W / 2 + 1.6, 1.5)]
    fin(g); return c
LANDM[9100000031] = l_meth

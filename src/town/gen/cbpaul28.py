# ================================================= Second Avenue and Hawthorn Street against street pictures, 2 January (exec'd after cbpaul27.py)
# ---- Hawthorn Street and Broom Drive: the same houses in bare grey roughcast, not painted
def l_kilg(c):
    g = globals(); ks = ('WHTR', 'CREM', 'GREW', 'STNR', 'REDB', 'GRYB'); old = [g[k] for k in ks]; g.update(dict(zip(ks, ((.365, .350, .320), (.405, .380, .335), (.330, .316, .288), (.350, .328, .288), (.240, .218, .185), (.205, .192, .172)))))
    try: return l_kilw(c)
    finally: g.update(dict(zip(ks, old)))
for _i in KILW:
    if B17[_i]['street'] in ('Hawthorn Street', 'Broom Drive') and 140 < B17[_i]['cen'][0] < 480: LANDM[_i] = l_kilg
# ---- the flats on the bank above Second Avenue: pale pebbledash on a brick foot, louvres up the stairs
def st_avf28(c):
    HL, BR, LV = (.475, .460, .430), (.235, .135, .090), (.155, .155, .150); r = c.r
    def face(c, F, lo, top, outer, main):
        L = F.W
        if L < 1.5: return
        outer and F.zone(0, 0, L, lo + .75, 'brick', BR); n = max(1, int((top - lo + .3) / 2.72)); k = max(1, round(L / 2.7)); sp = L / k; st_ = k // 2 if L > 11 else -1
        for i in range(k):
            x = (i + .5) * sp
            if i == st_:
                if outer: F.zone(x - .8, lo + .75, x + .8, lo + 3.0, 'plain', LV); slabdoor(c, F, x - .5, lo + .2, 1.0, 2.2, (.17, .030, .032), 1, .1, 1)
                for j in range(1, n): F.zone(x - 1.0, lo + j * 2.72 + .55, x + 1.0, lo + j * 2.72 + 2.0, 'clad', LV); [F.box('trim', x - 1.0, x + 1.0, lo + j * 2.72 + .62 + t * .2, lo + j * 2.72 + .70 + t * .2, 0, .06, (.30, .30, .29), .3, 'flrtu', dens=5) for t in range(7)]
                continue
            w = 1.65 if i % 2 == 0 else .75; [window(c, F, x - w / 2, lo + j * 2.72 + 1.1, w, 1.2 if w > 1 else .95, 'win2' if w > 1 else 'win1', r.choice(['live', 'bed', 'kit']), UP, HL) for j in range(n)]
        outer and L > 4 and pipe(c, F, L * .5 + sp * .5, lo + .2, top - .1)
    return dict(mat='dash', col=V(HL, r, .03), face=face, par=.12, cope=(.20, .17, .15), vc=(.16, .13, .12), roof=lambda c, h, t, a: ('tile', (.165, .125, .100)) if t else ('felt', (.13, .125, .12)))
for _i in (1368102769, 1368102770, 1368102749, 1368102748, 1360178711, 1360178712, 1360178713, 1360178714, 1360178715, 1360178716, 1360178717, 1360178718): LANDM[_i] = lambda c: blockwork(c, st_avf28(c))
# ---- the fours in a block beyond them: red brick, bare roughcast between the floors and on the corners, windows in threes
def l_av28(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); BR, RC, SL = (.235, .078, .052), (.235, .218, .185), (.100, .092, .088); D_ = min(t1 - t0, 9.6); t0 = t1 - D_; H = 6.2; f, _, lo = c.box4(a0, a1, t0, t1, H, 'brick', BR, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = BR; L = F.W; hf = c.b['id'] % 2
    for q in f: q.zone(0, lo + 2.75, q.W, lo + 3.75, 'dash', RC); q.zone(0, lo + H - .55, q.W, lo + H, 'dash', RC)
    for q in (Rr, Lf): q.zone(0, lo + 3.75, q.W, lo + H - .5, 'dash', RC); [q.zone(u0, lo + v, u1, lo + v + .5, 'brick', BR) for u0, u1 in ((0, .55), (q.W - .55, q.W)) for v in (3.0, 4.0, 5.0)]
    F.zone(0 if hf else L * .78, lo + 3.75, L * .22 if hf else L, lo + H - .5, 'dash', RC); [F.zone(0 if hf else L - .6, lo + v, .6 if hf else L, lo + v + .5, 'brick', BR) for v in (3.2, 4.2, 5.2)]
    for p in (.27, .73):
        for v, h, us in ((.95, 1.45, 'live'), (3.95, 1.4, 'bed')): [window(c, F, L * p + o - w / 2, lo + v, w, h, 'win1' if w < 1 else 'win2', us, UP, BR) for o, w in ((-1.35, .7), (0, 1.35), (1.35, .7))]; F.box('plain', L * p - 1.85, L * p + 1.85, lo + v - .16, lo + v - .02, 0, .09, (.30, .28, .24), .3, 'flrtu', dens=6)
    [window(c, B, L * p - .7, lo + v, 1.4, 1.3, 'win2', us, UP) for p, us in ((.16, 'kit'), (.38, 'bath'), (.62, 'bath'), (.84, 'kit')) for v in (.95, 3.95)]
    for q, e in ((Lf, 1), (Rr, -1)): m = q.W * .5; door(c, q, m - 1.3, lo + .14, .95, 2.05, r.choice([(.05, .07, .05), (.14, .03, .03), (.05, .06, .11)])); door(c, q, m + .5, lo + 3.45, .95, 2.05, (.16, .15, .14), None, False)
    pipe(c, F, L * .5, lo, lo + H - .2); fin(f); rs = D_ * .34; roof(c, F, D_, lo + H, rs, .35, .1, 'tile', (.120, .088, .070), hip=(D_ * .36, D_ * .36), vcol=(.12, .09, .07), fasc=True); gutter(c, B, 0, L, lo + H - .05, .35); chimney(c, F, L * .5, -D_ * .42, lo + H + rs - .9, 2.1, 2.0, .8, 'brick', (.245, .085, .058), 6, along=True); return c
for _i in (1368102745, 1368102744, 1368102699, 1368102697, 1368102698): LANDM[_i] = l_av28
# ---- Queen Elizabeth Court: three floors of orange brick with white corners under hipped brown roofs
def st_qec28(c):
    BR, WT, BN = (.420, .255, .125), (.560, .545, .510), (.095, .070, .055); r = c.r
    def face(c, F, lo, top, outer, main):
        L = F.W
        if L < 1.5: return
        n = max(1, int((top - lo + .3) / 2.8)); k = max(1, round(L / 2.9)); sp = L / k
        for i in range(k):
            wh = i in (0, k - 1) or i % 5 == 3; x = (i + .5) * sp; wh and F.zone(i * sp, 0, (i + 1) * sp, top, 'harl', WT)
            for j in range(n):
                v = lo + j * 2.8
                if wh and i not in (0, k - 1) and outer and j == 0: door(c, F, x - .55, lo + .14, 1.1, 2.1, (.05, .07, .13), 4, True, None, True); F.box('trim', x - 1.0, x + 1.0, lo + 2.4, lo + 2.55, 0, .8, BN, .3, 'flrtu', dens=5); continue
                if wh: glaze(c, F, x - .65, v + .25, 1.3, 2.0, 2, 'inight', .1, UP, .07); j and jul26(F, x - .75, v + .2, 1.5, (.07, .07, .075), .95, 9)
                else: w = 1.5 if i % 2 else .95; window(c, F, x - w / 2, v + .85, w, 1.25, 'win2' if w > 1 else 'win1', r.choice(['live', 'bed', 'kit']), UP, BR)
        F.zone(0, lo + 2.72, L, lo + 2.84, 'plain', (.40, .37, .31))
    return dict(mat='brick', col=BR, face=face, par=.0, vc=BN, roof=lambda c, h, t, a: ('tile', (.110, .082, .066)) if t else ('felt', (.10, .095, .09)))
for _i in (1160670926, 1160670927): LANDM[_i] = lambda c: blockwork(c, st_qec28(c))
# ---- Parkhall Road: red sandstone pairs with a slated turret of a bay at either end, a buff one beside them, and the white works at the foot of the hill
def l_twr28(ST, DR):
    def g(c):
        a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); D_ = min(t1 - t0, 10.5); t0 = t1 - D_; H = 6.6; SL, WT = (.082, .084, .092), (.56, .55, .52); f, _, lo = c.box4(a0, a1, t0, t1, H, 'ashlar', ST, dens=(9, 6, 5, 6), y=y); F, Rr, B, Lf = f; c.wall = ST; L = F.W; sd = tuple(.86 * v for v in ST); [z.zone(0, 0, z.W, lo + H, 'rubble', sd) for z in (Rr, B, Lf)]; g_ = lo + .3; fh = 3.15; w = min(3.3, L * .27); d = 1.15
        for x in (L * .17, L * .83):
            u = x - w / 2; tbay(c, F, u, w, d, lo, g_, 2, fh, H, ST, DR, UP, 1, 0); e = lo + H; P_ = [F.P(u - .15, e, -.3), F.P(u - .15, e, d * .45), F.P(u + w * .25, e, d + .2), F.P(u + w * .75, e, d + .2), F.P(u + w + .15, e, d * .45), F.P(u + w + .15, e, -.3)]; A = F.P(x, e + 2.3, -.5); F.box('trim', u - .1, u + w + .1, e - .22, e + .02, 0, d * .6, WT, .3, 'flrtu', dens=6); [W.poly('slate', up_([p, q, A]), SL, dirt=.45, dens=7, two=True) for p, q in zip(P_, P_[1:])]; W.cyl('trim', np.array(A), np.array(F.P(x, e + 2.9, -.5)), .03 * S, .02 * S, (.06, .06, .065), 5, dens=4)
        for s_ in (-1, 1):
            x = L / 2 + s_ * 1.0; F.zone(x - .7, lo, x + .7, lo + 3.1, 'plain', DR); slabdoor(c, F, x - .5, lo + .3, 1.0, 2.1, (.07, .05, .045) if s_ < 0 else (.05, .07, .06), 1, .25, 1); F.zone(x - .68, lo + 3.95, x + .68, lo + 5.95, 'plain', DR); window(c, F, x - .48, lo + 4.15, .96, 1.6, 'wins', 'bed', UP, DR)
        F.box('plain', L / 2 - 2.0, L / 2 + 2.0, lo + 3.05, lo + 3.3, 0, .3, DR, .4, 'flrtu', dens=7); G = Frame(W, F.P(L / 2 - 1.5, 0, .1)[[0, 2]], F.P(L / 2 + 1.5, 0, .1)[[0, 2]], F.P(0, 0, 0)[1], lo + H + .1, 'plain', WT, .4, 7); G.lo = lo; G.holes.append((0, 0, 3.0, lo + H - .5)); G.finish(); gable(c, G, 1.5, 'harl', WT); [G.box('trim', 1.5 + o - .06, 1.5 + o + .06, lo + H - .5, lo + H + 1.3 - abs(o) * .95, 0, .06, (.07, .05, .045), .3, 'flr', dens=5) for o in (-.9, -.45, 0, .45, .9)]
        [W.poly('slate', up_(z), SL, dirt=.5, dens=6, two=True) for z in ([G.P(-.2, lo + H - .05, .2), G.P(1.5, lo + H + 1.68, .2), G.P(1.5, lo + H + 1.68, -3.4), G.P(-.2, lo + H - .05, -3.4)], [G.P(1.5, lo + H + 1.68, .2), G.P(3.2, lo + H - .05, .2), G.P(3.2, lo + H - .05, -3.4), G.P(1.5, lo + H + 1.68, -3.4)])]
        [window(c, B, L * p - .55, lo + v, 1.1, 1.5, 'wins', us, UP) for p, us in ((.15, 'kit'), (.38, 'bath'), (.62, 'bath'), (.85, 'kit')) for v in (1.0, 4.1)]; [pipe(c, F, x, lo, lo + H - .3) for x in (L * .34, L * .66)]; fin(f); rs = D_ * .34; roof(c, F, D_, lo + H, rs, .3, .08, 'slate', SL, vcol=DR, fasc=True); gutter(c, F, 0, L, lo + H - .03, .3); gutter(c, B, 0, L, lo + H - .03, .3); [gable(c, q, rs, 'rubble', sd) for q in (Lf, Rr)]; [chimney(c, F, x, -D_ / 2, lo + H + rs - .7, 2.0, 2.0, .8, 'ashlar', sd, 6, along=False) for x in (.45, L - .45)]; return c
    return g
for _i in (1368104074, 1368104075, 1368104163): LANDM[_i] = l_twr28((.235, .112, .076), (.285, .145, .100))
LANDM[1368104164] = l_twr28((.325, .258, .175), (.400, .330, .235))
def l_wrk28(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, BN = (.545, .540, .510), (.075, .080, .085); H = 3.7; D_ = t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'brick', WT, dens=(7, 6, 5, 6), y=y); c.wall = WT
    for q in f:
        k = max(1, round(q.W / 3.9)); [window(c, q, (i + .5) * q.W / k - .95, lo + 1.55, 1.9, 1.25, 'win3', 'kit', BN, WT) for i in range(k)]; q.box('plain', -.1, q.W + .1, lo + H - .22, lo + H, 0, .16, (.12, .12, .125), .4, 'flrtu', dens=6)
    fin(f); F, Rr, B, Lf = f; roof(c, F, D_, lo + H, .9, .25, .1, 'felt', (.125, .125, .13), vcol=(.10, .10, .105), fasc=True); [gable(c, q, .9, 'brick', WT) for q in (Lf, Rr)]; return c
LANDM[1368104034] = l_wrk28

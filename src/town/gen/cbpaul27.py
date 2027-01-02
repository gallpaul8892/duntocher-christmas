# ================================================= Faifley Road against street pictures, 2 January (exec'd after cbpaul26.py)
def quad27(c, q, H, mat, col, y=None, lo=1.1):
    """four walls on the corners q (A-B and C-D the short ends): [end, long side, end, long side], facing out"""
    W = c.w; y = min(v[2] for v in c.b['seg']) if y is None else y; P_ = [np.array(v, float) for v in q]; cen = np.mean(P_, 0); o = []
    for a, b in zip(P_, P_[1:] + P_[:1]):
        F = Frame(W, a, b, y + KH - lo * S, H + lo, mat, col, .4, 7); F = F if F.N[[0, 2]] @ ((a + b) / 2 - cen) > 0 else Frame(W, b, a, y + KH - lo * S, H + lo, mat, col, .4, 7); F.lo = lo; o.append(F)
    return o, y, lo
def roof27(c, q, y, e, rs, mt, cl, gm, gc, o=.35, vg=None):
    """a pitched roof over the same corners, the ridge from the middle of A-B to the middle of C-D"""
    W = c.w; A, B, C_, D_ = [np.array(v, float) for v in q]; M0, M1 = (A + B) / 2, (C_ + D_) / 2; u = (M1 - M0) / np.linalg.norm(M1 - M0); s0 = (B - A) / np.linalg.norm(B - A); up = lambda p, h: (float(p[0]), y + KH + h * S, float(p[1])); g = o * rs / (np.linalg.norm(B - A) / 2 / S)
    for p0, p1, m in ((A, B, M0), (C_, D_, M1)): W.poly(gm, [up(p0, e - .05), up(p1, e - .05), up(m, e + rs)], gc, dirt=.35, dens=7, two=True)
    for p0, p1, sg in ((A, D_, -1), (B, C_, 1)):
        a, b = p0 + s0 * sg * o * S - u * .15, p1 + s0 * sg * o * S + u * .15; z = [up(a, e - g), up(M0 - u * .15, e + rs + .06), up(M1 + u * .15, e + rs + .06), up(b, e - g)]; W.poly(mt, up_(z), cl, dirt=.45, dens=6, two=True); W.poly('trim', [up(a, e - g - .2), up(b, e - g - .2), up(b, e - g + .02), up(a, e - g + .02)], vg or (.12, .10, .09), dens=5, two=True)
# ---- the curved block opposite the shop at Fullers Gate: white harl and buff stone, brown oriels, a turquoise glass drum under every gable
def l_ful27(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); WT, BF, BN, TQ, RBN = (.60, .59, .56), (.330, .265, .180), (.050, .034, .028), (.030, .200, .215), (.130, .040, .028); bp = 1.6; t1 -= bp; H = 8.3; D_ = t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WT, dens=(8, 5, 5, 5), y=y); F, Rr, B, Lf = f; c.wall = WT; L = F.W; [q.zone(0, 0, q.W, lo + .8, 'brick', BF) for q in f]; m = L / 2; fh = 2.72; sw = min(4.4, L * .34)
    for s_ in (-1, 1):
        hw = (L - sw) / 2; k = max(1, round(hw / 3.1)); e_ = m + s_ * (sw / 2 + hw)
        for i in range(k):
            x = m + s_ * (sw / 2 + hw * (i + .5) / k)
            if i == 0 and hw > 2.9:
                w_ = min(2.5, hw / k - .35); G = Frame(W, F.P(x - w_ / 2, 0, .65)[[0, 2]], F.P(x + w_ / 2, 0, .65)[[0, 2]], F.P(0, 0, 0)[1], lo + H - .1, 'harl', WT, .4, 7); G.lo = lo; G.holes.append((0, 0, w_, lo + 2.55)); G.zone(0, lo + 2.55, w_, lo + 2.85, 'plain', BN)
                for j in (1, 2): window(c, G, .08, lo + j * fh + .85, w_ - .16, 1.4, 'win3', 'live', BN, WT); G.box('trim', -.06, w_ + .06, lo + j * fh + .72, lo + j * fh + .86, 0, .07, BN, .3, 'flrtu', dens=5); G.box('trim', -.06, w_ + .06, lo + j * fh + 2.24, lo + j * fh + 2.36, 0, .07, BN, .3, 'flrtu', dens=5)
                G.finish(); [W.poly('harl', [F.P(u, lo + 2.55, .65), F.P(u, lo + 2.55, 0), F.P(u, lo + H - .1, 0), F.P(u, lo + H - .1, .65)], WT, dirt=.4, dens=6, two=True) for u in (x - w_ / 2, x + w_ / 2)]; W.poly('plain', [F.P(x - w_ / 2, lo + 2.55, 0), F.P(x + w_ / 2, lo + 2.55, 0), F.P(x + w_ / 2, lo + 2.55, .65), F.P(x - w_ / 2, lo + 2.55, .65)], (.4, .39, .37), dens=5, two=True); glaze(c, F, x - .85, lo + .15, 1.7, 2.05, 2, 'inight', .1, BN, .06)
            else: [window(c, F, x - .75, lo + j * fh + .9, 1.5, 1.3, 'win2', r.choice(['bed', 'live', 'kit']), BN, WT) for j in range(3)]
    G = Frame(W, F.P(m - sw / 2, 0, bp)[[0, 2]], F.P(m + sw / 2, 0, bp)[[0, 2]], F.P(0, 0, 0)[1], lo + H + .9, 'brick', BF, .4, 7); G.lo = lo; c_ = sw / 2; glaze(c, G, c_ - 1.25, lo + 2.95, 2.5, 4.4, 4, 'inight', .2, TQ, .10, rail=1.); G.zone(c_ - 1.45, lo + 7.35, c_ + 1.45, lo + 7.6, 'plain', BN); [F_.box('clad', c_ - 1.3 + i * .52, c_ - .82 + i * .52, lo + 4.95, lo + 5.5, 0, .05, TQ, .2, 'flrt', dens=5) for F_ in (G,) for i in range(5)]
    slabdoor(c, G, c_ - .95, lo + .1, 1.9, 2.25, (.10, .105, .11), 2, .15, 1); G.box('clad', c_ - 1.9, c_ + 1.9, lo + 7.6, lo + 7.85, 0, .7, (.16, .15, .13), .3, 'flrtub', dens=5); G.finish(); gable(c, G, 1.7, 'brick', BF); [W.poly('brick', [G.P(u, 0, 0), G.P(u, lo + H + .9, 0), G.P(u, lo + H + .9, -bp - .6), G.P(u, 0, -bp - .6)], BF, dirt=.4, dens=6, two=True) for u in (0, sw)]; RF = (.110, .092, .080)
    [W.poly('tile', up_(z), RF, dirt=.5, dens=6, two=True) for z in ([G.P(-.15, lo + H + .84, .12), G.P(c_, lo + H + 2.66, .12), G.P(c_, lo + H + 2.66, -bp - D_ * .5), G.P(-.15, lo + H + .84, -bp - D_ * .5)], [G.P(c_, lo + H + 2.66, .12), G.P(sw + .15, lo + H + .84, .12), G.P(sw + .15, lo + H + .84, -bp - D_ * .5), G.P(c_, lo + H + 2.66, -bp - D_ * .5)])]
    for z in ([G.P(c_ - 1.9, lo + 2.45, 1.3), G.P(c_, lo + 3.45, 1.3), G.P(c_, lo + 3.45, 0), G.P(c_ - 1.9, lo + 2.45, 0)], [G.P(c_, lo + 3.45, 1.3), G.P(c_ + 1.9, lo + 2.45, 1.3), G.P(c_ + 1.9, lo + 2.45, 0), G.P(c_, lo + 3.45, 0)]): W.poly('clad', up_(z), RBN, dirt=.4, dens=6, two=True)
    [G.box('trim', x - .05, x + .05, 0, lo + 2.5, 1.15, 1.25, RBN, .3, 'flrt', dens=5) for x in (c_ - 1.7, c_ + 1.7)]; [[window(c, B, L * p - .7, lo + j * fh + .9, 1.4, 1.25, 'win2', 'kit', BN, WT) for p in (.15, .38, .62, .85)] for j in range(3)]; fin(f); rs = D_ * .22; roof(c, F, D_, lo + H, rs, .45, .1, 'tile', RF, vcol=BN, fasc=True); gutter(c, B, 0, L, lo + H - .05, .45); [gable(c, q, rs, 'harl', WT) for q in (Lf, Rr)]; return c
for _i in (1387354431, 1387354432, 1387354433, 1387354434, 1387354435):
    if _i in B17: LANDM[_i] = l_ful27
# ---- houses in tan brick below and slate-grey brick above, box dormers in the roof
def l_gry27(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); LB, GB, RF, BN = (.400, .255, .165), (.125, .122, .122), (.085, .072, .064), (.06, .05, .045); H = 5.3; D_ = t1 - t0; f, _, lo = c.box4(a0, a1, t0, t1, H, 'brick', GB, dens=(8, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = GB; L = F.W; [q.zone(0, 0, q.W, lo + 2.75, 'brick', LB) for q in f]; n = max(1, round(L / 6.0)); w = L / n
    for i in range(n):
        X = lambda p: (i + (1 - p if i % 2 else p)) * w; door(c, F, X(.2) - .48, lo + .14, .95, 2.05, r.choice([(.16, .03, .03), (.04, .06, .12), (.55, .54, .51)])); F.box('tile', X(.2) - .9, X(.2) + .9, lo + 2.45, lo + 2.62, 0, .9, RF, .3, 'flrtu', dens=6); window(c, F, X(.66) - 1.05, lo + .9, 2.1, 1.35, 'win3', 'live', UP, LB); [window(c, F, X(p) - .6, lo + 3.6, 1.2, 1.15, 'win2', 'bed', UP, GB) for p in (.25, .7)]; [window(c, B, L - X(p) - .65, lo + v, 1.3, 1.2, 'win2', 'kit', UP) for p in (.28, .72) for v in (.95, 3.6)]
    [window(c, q, q.W * .5 - .5, lo + 3.6, 1.0, 1.15, 'win1', 'stair', UP, GB) for q in (Rr, Lf)]; fin(f); rs = D_ * .27; roof(c, F, D_, lo + H, rs, .5, .35, 'tile', RF, vcol=BN, fasc=True); gutter(c, B, 0, L, lo + H - .05, .5); [(gable(c, q, rs, 'brick', GB), verge_(c, q, lo + H, rs, BN, .18)) for q in (Lf, Rr)]; G = Frame(W, F.P(L / 2 - 1.9, 0, -D_ * .16)[[0, 2]], F.P(L / 2 + 1.9, 0, -D_ * .16)[[0, 2]], F.P(0, 0, 0)[1], lo + H + 2.35, 'plain', GB, .4, 7); G.lo = lo; G.holes.append((0, 0, 3.8, lo + H + .6)); [window(c, G, x, lo + H + .95, 1.5, 1.1, 'win2', 'bed', UP, GB) for x in (.25, 2.05)]; G.finish(); dp = -D_ * .42
    [W.poly('clad', [G.P(u, lo + H + .5, 0), G.P(u, lo + H + 2.35, 0), G.P(u, lo + H + 2.35, dp), G.P(u, lo + H + .5, dp)], GB, dens=6, two=True) for u in (0, 3.8)]; W.poly('felt', up_([G.P(-.2, lo + H + 2.37, .25), G.P(4.0, lo + H + 2.37, .25), G.P(4.0, lo + H + 2.37, dp), G.P(-.2, lo + H + 2.37, dp)]), (.10, .10, .105), dens=6, two=True); G.box('trim', -.2, 4.0, lo + H + 2.2, lo + H + 2.4, 0, .27, BN, .3, 'flrub', dens=6); return c
for _i in (1387354436, 1387354437, 1387354438, 1387354439):
    if _i in B17: LANDM[_i] = l_gry27
# ---- the four-storey harled block with a glazed gallery along its second floor and stairs in towers of their own
def l_deck27(c):
    W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); HL, TB, BN, GP, RB = (.440, .425, .390), (.330, .245, .165), (.060, .035, .032), (.420, .465, .475), (.220, .080, .055); A = part20(c, [(1031.8, -448.5), (1076.6, -450.1), (1076.4, -456.2), (1031.9, -455.1)]); H = 11.0; f, _, lo = c.box4(*A, H, 'harl', HL, dens=(6, 6, 5, 6), y=y); F, Rr, B, Lf = f; c.wall = HL; L = F.W; D_ = A[3] - A[2]; fh = 2.72; X = lambda x: L * (x - 1031.9) / (1076.4 - 1031.9) if F.P(0, 0, 0)[0] < F.P(L, 0, 0)[0] else L * (1 - (x - 1031.9) / (1076.4 - 1031.9)); TW = [(1052.3, 1056.0, 6.1, TB, 'brick'), (1072.9, 1076.4, 4.4, HL, 'harl')]; [q.zone(0, 0, q.W, lo + .4, 'plain', (.20, .19, .17)) for q in f]
    n = round(L / 3.35)
    for i in range(n):
        x = (i + .5) * L / n
        for j in range(4):
            if j == 2: w_ = 1.3
            else: w_ = 1.9 if (i + j) % 3 == 0 else 1.0
            window(c, F, x - w_ / 2, lo + j * fh + .85, w_, 1.25, 'win2' if w_ > 1.2 else 'win1', r.choice(['live', 'bed', 'kit']), BN, HL); window(c, B, L - x - .75, lo + j * fh + .85, 1.5, 1.25, 'win2', r.choice(['live', 'bed', 'kit']), BN, HL)
    [window(c, q, q.W / 2 - .5, lo + j * fh + .9, 1.0, 1.2, 'win1', 'stair', BN, HL) for q in (Lf, Rr) for j in range(4)]
    for xa, xb in ((1033.5, 1049.5), (1058.5, 1071.5)):
        u0, u1 = sorted((X(xa), X(xb))); v = lo + 2 * fh; G = Frame(W, F.P(u0, 0, 1.15)[[0, 2]], F.P(u1, 0, 1.15)[[0, 2]], F.P(0, 0, 0)[1], v + 2.35, 'clad', GP, .3, 6); G.lo = lo; G.holes.append((0, 0, u1 - u0, v - .25)); k = max(2, round((u1 - u0) / 1.25)); wk = (u1 - u0) / k; [glaze(c, G, i * wk + .05, v + 1.0, wk - .1, 1.2, 1, 'inight', .1, (.33, .34, .34), .05) for i in range(k)]; G.zone(0, v - .25, u1 - u0, v, 'plain', (.36, .35, .32)); G.finish(); F.box('plain', u0, u1, v - .25, v - .02, 0, 1.15, (.36, .35, .32), .4, 'lru', dens=5); F.box('felt', u0 - .1, u1 + .1, v + 2.35, v + 2.45, 0, 1.3, (.13, .13, .135), .3, 'flrtu', dens=5); [W.poly('clad', [F.P(u, v, 1.15), F.P(u, v, 0), F.P(u, v + 2.35, 0), F.P(u, v + 2.35, 1.15)], GP, dens=6, two=True) for u in (u0, u1)]
    for xa, xb, pj, cl, mt in TW:
        u0, u1 = sorted((X(xa), X(xb))); w_ = u1 - u0; h = H + .7; G = Frame(W, F.P(u0, 0, pj)[[0, 2]], F.P(u1, 0, pj)[[0, 2]], F.P(0, 0, 0)[1], lo + h, mt, cl, .4, 7); G.lo = lo; Q_ = [Frame(W, F.P(u, 0, a_)[[0, 2]], F.P(u, 0, b_)[[0, 2]], F.P(0, 0, 0)[1], lo + h, mt, cl, .4, 7) for u, a_, b_ in ((u0, 0, pj), (u1, pj, 0))]
        if mt == 'brick': glaze(c, G, w_ * .12, lo + 2.9, w_ * .5, 7.6, 3, 'inight', .15, BN, .08); [G.box('trim', w_ * .12, w_ * .62, lo + 2.9 + t, lo + 2.98 + t, -.05, .05, BN, .2, 'flrtu', dens=5) for t in (1.25, 2.5, 3.8, 5.0, 6.3)]; G.zone(0, 0, w_, lo + 2.5, 'brick', RB)
        else: [glaze(c, G, w_ * p - .28, lo + 3.2, .56, 6.6, 1, 'inight', .15, BN, .08) for p in (.3, .68)]; [G.box('trim', w_ * p - .28, w_ * p + .28, lo + 3.2 + t, lo + 3.27 + t, -.05, .04, BN, .2, 'flrtu', dens=5) for p in (.3, .68) for t in (1.1, 2.2, 3.3, 4.4, 5.5)]; G.zone(0, 0, w_, lo + 2.6, 'brick', RB)
        slabdoor(c, G, w_ * .72 - .5, lo + .1, 1.0, 2.2, (.07, .06, .06), 1, .15, 1) if mt == 'brick' else None; G.finish(); [(z.__setattr__('lo', lo), z.zone(0, 0, z.W, lo + 2.5, 'brick', RB), z.finish()) for z in Q_]; W.poly('felt', up_([G.P(-.25, lo + h + .55, .3), G.P(w_ + .25, lo + h + .55, .3), G.P(w_ + .25, lo + h + .05, -pj - .2), G.P(-.25, lo + h + .05, -pj - .2)]), (.14, .14, .145), dens=6, two=True); G.box('trim', -.25, w_ + .25, lo + h - .05, lo + h + .55, -.1, .3, (.30, .29, .27), .3, 'flrub', dens=6)
        G.box('brick', -2.4 if xa > 1060 else w_, 0 if xa > 1060 else w_ + 2.2, 0, lo + 2.4, -3.2, 0, RB, .4, 'flrt', dens=6)
    fin(f); rs = 1.5; roof(c, F, D_, lo + H, rs, .35, .1, 'tile', (.150, .140, .130), vcol=(.20, .19, .18), fasc=True); gutter(c, B, 0, L, lo + H - .05, .35); [gable(c, q, rs, 'harl', HL) for q in (Lf, Rr)]; return c
LANDM[1156108725] = l_deck27
# ---- the terraces across the road: cream brick, a strip of white harl beside every door, paired porches, and rooms in the roof at the outer ends
def l_crm27(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); CB, WT, TN, RF, BN = (.455, .385, .285), (.585, .575, .545), (.330, .225, .135), (.088, .084, .084), (.10, .10, .105); D_ = min(t1 - t0, 9.0); t0 = t1 - D_; H = 5.4; f, _, lo = c.box4(a0, a1, t0, t1, H, 'brick', CB, dens=(7, 6, 5, 6), y=y); F, Rr, B, Lf = f; c.wall = CB; L = F.W; n = max(2, 2 * round(L / 12.6)); w = L / n; [z.zone(0, 0, z.W, lo + H, 'brick', TN) for z in (Rr, Lf)]
    endx = None; x0, x1 = F.P(0, 0, 0)[0], F.P(L, 0, 0)[0]
    if c.b['id'] == 1157254931: endx = (0, 1) if x0 < x1 else (n - 2, n - 1)
    if c.b['id'] == 1157254929: endx = (n - 2, n - 1) if x0 < x1 else (0, 1)
    for i in range(n):
        X = lambda p: (i + (1 - p if i % 2 else p)) * w; e_ = endx and i in endx; a, b = sorted((X(.05), X(.38)))
        if e_: F.zone(i * w, lo + .3, (i + 1) * w, lo + H, 'harl', WT)
        else: F.zone(a, lo + .3, b, lo + H, 'harl', WT)
        window(c, F, X(.21) - .85, lo + .75, 1.7, 1.6, 'win2', 'live', UP, WT); window(c, F, X(.21) - .75, lo + 3.55, 1.5, 1.2, 'win2', 'bed', UP, WT); window(c, F, X(.72) - .7, lo + 3.65, 1.4, 1.05, 'win2', 'bed', UP, CB)
        [window(c, B, L - X(p) - .65, lo + v, 1.3, 1.2, 'win2', 'kit', UP) for p in (.28, .72) for v in (.95, 3.55)]; slabdoor(c, F, X(.80) - .5, lo + .15, 1.0, 2.08, ((.56, .55, .52), (.13, .04, .03))[i % 3 == 1], 1, .75, 1)
        if i % 2 == 0: F.box('plain', X(.62), X(.62) + 2 * w * .38, lo + 2.42, lo + 2.6, 0, .55, WT, .3, 'flrtu', dens=6); [F.box('brick', x - .15, x + .15, 0, lo + 2.45, 0, .5, WT if abs(x - (i + 1) * w) < .1 else CB, .3, 'flrt', dens=6) for x in (X(.62), (i + 1) * w, X(.62) + 2 * w * .38)]
    fin(f); rs = D_ * .25; roof(c, F, D_, lo + H, rs, .45, .15, 'slate', RF, vcol=BN, fasc=True); gutter(c, B, 0, L, lo + H - .05, .45); [(gable(c, q, rs, 'brick', TN), verge_(c, q, lo + H, rs, BN, .2)) for q in (Lf, Rr)]
    for i in endx or ():
        G = Frame(W, F.P(i * w + .5, 0, -.9)[[0, 2]], F.P((i + 1) * w - .5, 0, -.9)[[0, 2]], F.P(0, 0, 0)[1], lo + H + 2.35, 'plain', (.13, .13, .135), .4, 7); G.lo = lo; g = G.W; G.holes.append((0, 0, g, lo + H + .2)); [window(c, G, g * p - .85, lo + H + .75, 1.7, 1.2, 'win2', 'bed', UP, WT) for p in (.28, .72)]; G.finish(); dp = -D_ * .55; W.poly('felt', up_([G.P(-.3, lo + H + 2.5, .4), G.P(g + .3, lo + H + 2.5, .4), G.P(g + .3, lo + H + 2.3, dp), G.P(-.3, lo + H + 2.3, dp)]), (.10, .10, .105), dens=6, two=True); G.box('trim', -.3, g + .3, lo + H + 2.3, lo + H + 2.52, 0, .42, BN, .3, 'flrub', dens=6); [W.poly('clad', [G.P(u, lo + H, 0), G.P(u, lo + H + 2.35, 0), G.P(u, lo + H + 2.3, dp), G.P(u, lo + H, dp)], (.13, .13, .135), dens=6, two=True) for u in (0, g)]
    return c
for _i in (1157254929, 1157254930, 1157254931): LANDM[_i] = l_crm27
# ---- the two blocks set back round a court: brown brick, three floors in the middle, wings of two floors coming forward
CRT27 = {1387647227: ([(1118.0, -452.7), (1118.6, -444.9), (1131.8, -445.8), (1131.2, -453.6)], [(1102.6, -461.6), (1099.2, -455.8), (1116.9, -445.2), (1120.4, -451.0)], [(1147.9, -459.3), (1143.4, -464.4), (1130.6, -453.4), (1134.9, -448.1)]),
         1387647228: ([(1170.3, -462.9), (1173.2, -455.6), (1185.0, -460.6), (1182.1, -467.9)], [(1153.8, -466.8), (1152.2, -459.7), (1171.4, -455.2), (1173.0, -462.3)], [(1194.9, -475.6), (1188.7, -479.3), (1181.4, -468.0), (1187.1, -462.4)])}
def l_crt27(c):
    BR, WT, RF, BN = (.315, .185, .112), (.57, .56, .53), (.092, .088, .088), (.07, .06, .055); C_, *wg = CRT27[c.b['id']]; r = c.r; W = c.w; c.b = dict(c.b, rc=None)
    o, y, lo = quad27(c, C_, 8.3, 'brick', BR); c.wall = BR
    for F in o:
        k = max(1, round(F.W / 2.6)); fr = F.N[2] < -.6; F.zone(0, 0, F.W, lo + .25, 'plain', (.20, .19, .17))
        for i in range(k):
            x = (i + .5) * F.W / k
            if fr and i == k // 2: glaze(c, F, F.W / 2 - .75, lo + 2.6, 1.5, 5.0, 2, 'inight', .15, (.34, .36, .37), .08, rail=1.); slabdoor(c, F, F.W / 2 - .6, lo + .1, 1.2, 2.2, (.16, .17, .18), 1, .12, 1); F.box('trim', F.W / 2 - 1.1, F.W / 2 + 1.1, lo + 2.35, lo + 2.5, 0, .9, (.40, .40, .39), .3, 'flrtu', dens=5); continue
            if fr and abs(x - F.W / 2) < 1.5: continue
            [window(c, F, x - .5, lo + .9 + j * 2.7, 1.0, 1.25, 'win1', r.choice(['bed', 'live', 'kit']), UP, BR) for j in range(3)]
        F.finish()
    roof27(c, C_, y, 8.3, 2.1, 'slate', RF, 'brick', BR, vg=BN)
    for q in wg:
        o, _, _ = quad27(c, q, 5.3, 'brick', BR, y=y)
        for j_, F in enumerate(o):
            k = max(1, round(F.W / 3.3)); F.zone(0, 0, F.W, lo + .25, 'plain', (.20, .19, .17)); fr = j_ in (1, 3) and F.N[2] < -.2
            for i in range(k):
                x = (i + .5) * F.W / k
                if fr and i % 2 == 1: door(c, F, x - .48, lo + .14, .95, 2.05, (.11, .045, .035)); F.box('tile', x - .95, x + .95, lo + 2.45, lo + 2.6, 0, .8, RF, .3, 'flrtu', dens=5); window(c, F, x - .5, lo + 3.5, 1.0, 1.15, 'win1', 'bath', UP, BR); continue
                if fr and i % 4 == 2: F.zone(x - 1.3, lo + 2.55, x + 1.3, lo + 5.3, 'harl', WT)
                window(c, F, x - .95, lo + .85, 1.9, 1.4, 'win3', 'live', UP, BR); window(c, F, x - .7, lo + 3.5, 1.4, 1.15, 'win2', 'bed', UP, BR)
            F.finish()
        roof27(c, q, y, 5.3, 1.9, 'slate', RF, 'brick', BR, vg=BN)
    return c
for _i in CRT27: LANDM[_i] = l_crt27

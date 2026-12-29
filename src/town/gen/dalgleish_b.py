# ================================================= the foot of Dalgleish Avenue: the corner shop, the flats and terraces of Antonine Gate, the white rows of Hogan Court; after photographs of 2021, 2024 and 2025
AGW, AGB, AGR, AGT, AGC = (.60, .59, .555), (.40, .160, .070), (.300, .026, .034), (.105, .088, .070), (.27, .25, .225)      # render, brick, red boards, roof tiles, string course
def leanporch(c, F, u, v, w, d, col=AGB, roofc=(.15, .082, .055), dc=None):
    """a brick porch under a lean-to roof, a little window beside the door; u is its left edge"""
    if not c.open(F, u + w / 2, v + 1, d + .3) or u < .02 or u + w > F.W - .02: return False
    W = c.w; h = 2.32; hb = 3.08; base = F.P(0, 0, 0)[1]; f = Frame(W, F.P(u, 0, d)[[0, 2]], F.P(u + w, 0, d)[[0, 2]], base, v + h, 'brick', col, .4, 9); l = Frame(W, F.P(u, 0, 0)[[0, 2]], F.P(u, 0, d)[[0, 2]], base, v + h, 'brick', col, .4, 8); q = Frame(W, F.P(u + w, 0, d)[[0, 2]], F.P(u + w, 0, 0)[[0, 2]], base, v + h, 'brick', col, .4, 8)
    for z in (f, l, q): z.lo = F.lo
    door(c, f, w - 1.18, v, col=dc); window(c, f, .28, v + .98, .48, .95, 'winp', 'bath', UP, col); [z.finish() for z in (f, l, q)]
    P = F.P; [W.poly('brick', t if s else t[::-1], col, dirt=.4, dens=7) for s, t in ((0, [P(u, v + h, 0), P(u, v + hb, 0), P(u, v + h, d)]), (1, [P(u + w, v + h, 0), P(u + w, v + hb, 0), P(u + w, v + h, d)]))]
    a, b, e = u - .14, u + w + .14, d + .20; y0 = v + h - (hb - h) * .20 / d; W.poly('tile', [P(a, y0, e), P(b, y0, e), P(b, v + hb, 0), P(a, v + hb, 0)], roofc, dirt=.4, dens=8); W.poly('trim', [P(a, y0 - .16, e), P(b, y0 - .16, e), P(b, y0 + .01, e), P(a, y0 + .01, e)], UP, dens=6)
    for x, s in ((a, -1), (b, 1)): t = [P(x, y0 - .16, e), P(x, y0 + .01, e), P(x, v + hb + .01, 0), P(x, v + hb - .16, 0)]; W.poly('trim', t if s < 0 else t[::-1], UP, dens=6, two=True)
    W.solids.append([list(map(float, P(x, 0, z)[[0, 2]])) for x, z in ((u, d), (u + w, d), (u + w, 0), (u, 0))]); return True
def k_agrow(c, a0, a1, t0, t1, m):
    """the Antonine Gate terraces: white render and orange brick by turns, brown tiles, a brick porch to every door"""
    r = c.r; W = c.w; L, D_ = a1 - a0, t1 - t0; front = c.b['cen'][1] > 34; n = split(L, 5.6 if front else 4.9); w = L / n; H_ = 5.0; f, y, lo = c.box4(a0, a1, t0, t1, H_, 'harl', AGW); F, Rr, B, Lf = f; e = lo + H_; g = lo + .12; c.wall = AGW; c.splits += [(a0 + i * w, a0 + (i + 1) * w) for i in range(n)]; i0 = int(round((a0 - c.R[0][0]) / w)); PC = [(.03, .035, .045), (.80, .80, .78), (.50, .33, .08), (.80, .80, .78), (.05, .09, .07)]
    for i in range(n):
        u = i * w; k = i + i0; fl = k % 2 == 1; X = lambda x, ww: u + (w - x - ww if fl else x); bk = front and k % 4 in (1, 2); wc = AGB if bk else AGW
        if bk: F.zone(u, 0, u + w, e, 'brick', AGB)
        if not leanporch(c, F, X(w - 2.42, 2.25), g, 2.25, 1.15, dc=PC[(k * 3 + int(c.b['id'])) % 5]): door(c, F, X(w - 1.6, .95), g, wall=wc)
        window(c, F, X(.50, 1.95), g + .85, 1.95, 1.25, 'win3', 'live', UP, wc); window(c, F, X(.60, 1.55), lo + 3.35, 1.55, 1.18, 'win2', 'bed', UP, wc); window(c, F, X(w - 1.85, 1.15), lo + 3.35, 1.15, 1.18, 'win2', 'bed', UP, wc)
        v = lambda x, ww: L - (u + x + ww); door(c, B, v(.7, 1.5), g, 1.5, light=False, col=UP); window(c, B, v(w - 2.0, 1.2), g + .95, 1.2, 1.1, 'win2', 'kit'); window(c, B, v(.75, 1.4), lo + 3.35, 1.4, 1.18, 'win2', 'bed'); window(c, B, v(w - 1.6, .62), lo + 3.55, .62, .95, 'win1', 'bath')
        i and pipe(c, F, u, lo, e - .1); i and pipe(c, B, L - u, lo, e - .1)
    for q in (Rr, Lf): c.open(q, q.W / 2, 3) and r.random() < .5 and window(c, q, q.W * .55, lo + 3.45, .62, 1.0, 'win1', 'bath')
    fin(f); rs = D_ / 2 * .56; l0 = pitched(c, f, e, rs, 'tile', V((.150, .082, .055), r, .07), .26); [W.put('aerial', F.P(L * z, e + rs, -D_ / 2), F.U[[0, 2]], S, S) for z in (.3, .74) if r.random() < .5]
    c.xm and lights(c, F, .1, L - .1, l0, .28)
def k_agflat(c, a0, a1, t0, t1, m):
    r = c.r; L = a1 - a0
    if (t1 - t0) < 4 or L < 6: return lean(c, a0, a1, t0, t1)
    flats(c, a0, a1, t0, t1, m, n=3, mat='harl', col=AGW, stair=AGB, smat='brick', proj=.0, roofc=AGT, pitch=.50, ch=False, cano='flat', doorc=(.80, .80, .78), wl=1.9, wb=1.3, close=17., base=AGB)
def k_lowrow(c, a0, a1, t0, t1, m):
    """single-storey white cottages in a row, under one low dark roof"""
    r = c.r; W = c.w; L, D_ = a1 - a0, t1 - t0; H_ = 2.55; WH = V((.68, .675, .645), random.Random(int(c.b['street'][0] == 'H')), .02); f, y, lo = c.box4(a0, a1, t0, t1, H_, 'harl', WH, dens=(9, 6, 7, 6)); F, Rr, B, Lf = f; g = lo + .10; n = split(L, 7.6); w = L / n; c.splits += [(a0 + i * w, a0 + (i + 1) * w) for i in range(n)]; [q.zone(0, 0, q.W, lo + .22, 'plain', (.10, .10, .105)) for q in f]
    for i in range(n):
        u = i * w; fl = i % 2 == 1; X = lambda x, ww: u + (w - x - ww if fl else x); door(c, F, X(w * .60, .95), g) and canopy(c, F, X(w * .60, .95) + .48, g + 2.18, 1.7, .72, (.10, .10, .105)); window(c, F, X(w * .10, 1.9), g + .78, 1.9, 1.2, 'win3', 'live'); window(c, F, X(w - .35 - .9, .9), g + .88, .9, 1.05, 'win1', 'bath')
        v = lambda x, ww: L - (u + x + ww); [window(c, B, v(w * x, ww), g + .85, ww, 1.12, k, us) for x, ww, k, us in ((.10, 1.35, 'win2', 'bed'), (.42, 1.1, 'win1', 'kit'), (.72, 1.35, 'win2', 'bed'))]
    for q in (Rr, Lf): c.open(q, q.W / 2, 1.5) and window(c, q, q.W * .36, g + 1.0, .75, .9, 'win1', 'bath')
    fin(f); rs = D_ / 2 * .52; RC = (.082, .082, .088); [gable(c, q, rs) for q in (Lf, Rr)]; en = .16 if c.open(Lf, D_ / 2, 1.5) and c.open(Rr, D_ / 2, 1.5) else .02; l0 = roof(c, F, D_, lo + H_, rs, .30, en, 'tile', RC, vcol=(.70, .70, .68)); gutter(c, B, 0, L, l0, .30); pipe(c, F, .2, lo, lo + H_ - .1); c.xm and lights(c, F, .1, L - .1, l0, .30)
def k_mrow(c, a0, a1, t0, t1, m):
    """white two-storey terraces and semis with plain gables"""
    r = c.r; base = pick(c.b, [(.64, .62, .565), (.60, .585, .54), WHT_]); two_storey(c, a0, a1, t0, t1, m, mat='harl', col=V(base, r, .03), unit=6.0, eaves=4.95, pitch=.52, roofc=V(pick(c.b, [TGR, (.105, .095, .088), TGR]), r, .07), chim=None, wfront=2.0, wtype=('win3', 'win2'), porchp=.30, canopyp=.6, base=(.20, .195, .185))
def k_dterr(c, a0, a1, t0, t1, m):
    """the long brown pebble-dashed terraces above the green"""
    r = c.r; two_storey(c, a0, a1, t0, t1, m, mat='dash', col=V((.285, .250, .200), random.Random(4), .03), unit=6.0, eaves=4.9, pitch=.50, roofc=V((.105, .090, .072), r, .06), chim=None, wfront=2.0, wtype=('win3', 'win2'), porchp=.12, canopyp=.6, base=(.17, .16, .145))
def juliet(c, F, u, v, w, h=1.05):
    """a rail across a tall window"""
    BL = (.03, .03, .033); F.box('metal', u - .10, u + w + .10, v + h - .04, v + h, .06, .11, BL, 0, 'flrtu', dens=5); F.box('metal', u - .10, u + w + .10, v + .06, v + .10, .06, .10, BL, 0, 'flrtu', dens=5); n = int((w + .2) / .11); [F.box('metal', u - .10 + i * (w + .18) / n, u - .08 + i * (w + .18) / n, v + .08, v + h, .07, .09, BL, 0, 'flr', dens=3, occ=False) for i in range(n + 1)]
def s_agcorner(c):
    """the flats on the corner of Antonine Gate: three white storeys, red boards round the top, brick in the angle by the door, and the red prow over the car park"""
    W = c.w; r = c.r; R = c.R; aE, aW = min(q[0] for q in R), max(q[1] for q in R); tS, tN = min(q[2] for q in R), max(q[3] for q in R); wg = max(R, key=lambda q: q[3]); aN = wg[1] if wg[1] < aW - 1 else 1.5; rest = [q for q in R if q[1] > aW - 1]; tn = max(q[3] for q in rest) if rest else tN - 6.2
    H_, fh, g_ = 8.15, 2.68, .14; sv = 5.52; lit = 'live'; LX = AGC
    def col2(F, u, w, us=('live', 'live', 'live'), panel=True, top='win2', kind='win2', tall=False):
        """windows one above another: w wide, brick between the lower two"""
        g = lo + g_
        for j in range(3):
            v = g + j * fh + .82; h = 1.42
            if j == 2 and tall: window(c, F, u, g + 2 * fh + .16, w, 2.10, 'win2', us[j], UP, AGR); juliet(c, F, u, g + 2 * fh + .12, w); continue
            window(c, F, u, v, w, h if j < 2 else 1.32, top if j == 2 else kind, us[j], UP, F.col if j < 2 or not F.red else AGR); (j < 2 or not F.red) and F.box('plain', u - .07, u + w + .07, v - .09, v, 0, .07, LX, .5, 'flrtu', dens=6)
        if panel: F.box('brick', u, u + w, g + .82 + 1.42 + .02, g + fh + .82 - .09, 0, .012, AGB, .4, 'f', dens=8)
    def slim(F, u, w, us=('bed', 'bed', 'bed'), h=1.30, red=False):
        g = lo + g_
        for j in range(3): v = g + j * fh + .92; window(c, F, u, v, w, h if j < 2 else 1.22, 'win1', us[j], UP, AGR if red and j == 2 else F.col); (not (red and j == 2)) and F.box('plain', u - .06, u + w + .06, v - .09, v, 0, .07, LX, .5, 'flrtu', dens=6)
    def boards(F, u0, u1, v0=None, v1=None): F.zone(u0, lo + sv if v0 is None else v0, u1, lo + H_ if v1 is None else v1, 'clad', AGR); F.box('plain', u0 - .02, u1 + .02, lo + sv - .13, lo + sv, 0, .07, LX, .5, 'flrtu', dens=6)
    # ---- the block along the car park, and the wing towards Dalgleish Avenue
    f, y, lo = c.box4(aE, aW, tS, tn, H_, 'harl', AGW, dens=(7, 7, 8, 8)); n1, w1, s1, e1 = f                  # north (u from the east), west, south (u from the west), east (u from the south)
    p = [c.pt(aE, tN), c.pt(aN, tN), c.pt(aN, tn), c.pt(aE, tn)]; mk = lambda a, b, d: Frame(W, a, b, y + KH - lo * S, H_ + lo, 'harl', AGW, .45, d); n2, w2, e2 = mk(p[0], p[1], 8), mk(p[1], p[2], 8), mk(c.pt(aE, tS), c.pt(aE, tN), 8)
    for q in (n2, w2, e2): q.lo = lo
    for q in (n1, w1, s1, n2, w2, e2): q.red = False; q.zone(0, 0, q.W, lo + .12, 'brick', AGB)
    g = lo + g_; e = lo + H_
    # north face: red corner at the east end
    boards(n2, 0, 3.7); n2.red = True; col2(n2, 1.0, 1.5); n2.red = False; slim(n2, 6.25, .62, ('bath', 'bath', 'bath'), 1.05); pipe(c, n2, n2.W - .12, lo, e - .1)
    # west side of the wing: windows, then brick into the angle
    k = w2.W - 2.45; w2.zone(k, 0, w2.W, e, 'brick', AGB); col2(w2, .95, 1.25, ('bed', 'bed', 'bed'), False); wc = w2.col; w2.col = AGB; slim(w2, k + .75, .72, ('bath', 'bath', 'bath')); w2.col = wc
    # north side of the car-park block: brick with the door, then white with a red top and a tall window
    x0 = aN - aE; n1.holes.append((0, 0, x0, e)); n1.zone(x0, 0, x0 + 2.2, e, 'brick', AGB); door(c, n1, x0 + .72, g, 1.02, 2.12, (.80, .80, .78), 3, wall=AGB); wc = n1.col; n1.col = AGB; [window(c, n1, x0 + .55, g + j * fh + 1.25, .82, .82, 'win1', 'stair', UP, AGB) for j in (1, 2)]; n1.col = wc; lantern(c, n1, x0 + 1.95, lo + 2.0)
    boards(n1, x0 + 2.2, n1.W); n1.red = True; col2(n1, x0 + 3.3, min(1.75, n1.W - x0 - 3.7), tall=True)
    # west gable
    boards(w1, 0, 4.0); w1.red = True; window(c, w1, .55, g + 2 * fh + .16, 1.25, 2.10, 'win2', 'live', UP, AGR); juliet(c, w1, .55, g + 2 * fh + .12, 1.25); w1.red = False; slim(w1, 5.5, .70)
    # south face over the car park
    T0 = s1.W - 4.35; boards(s1, 1.45, T0); s1.red = True; col2(s1, 1.6, 1.35); slim(s1, 6.9, 1.0, red=True); slim(s1, 9.9, 1.0, ('kit', 'kit', 'kit'), red=True); pipe(c, s1, .16, lo, e - .1)
    # east face, towards the road: prow, stair bay, red corner
    e2.red = True; boards(e2, 9.95, e2.W); slim(e2, 4.35, .82, ('bath', 'bath', 'bath')); slim(e2, 10.6, .85, red=True); col2(e2, e2.W - 3.35, 1.55); pipe(c, e2, 3.72, lo, e - .1); pipe(c, e2, e2.W - .14, lo, e - .1)
    b0, b1, bd = 5.95, 9.75, .34; Bf = Frame(W, e2.P(b0, 0, bd)[[0, 2]], e2.P(b1, 0, bd)[[0, 2]], e2.P(0, 0, 0)[1], e + .55, 'harl', AGW, .45, 8); Bf.lo = lo; e2.holes.append((b0, 0, b1, e)); [W.poly('harl', t, AGW, dirt=.45, dens=6) for t in ([e2.P(b0, 0, -.6), e2.P(b0, 0, bd), e2.P(b0, e + .55, bd), e2.P(b0, e + .55, -.6)], [e2.P(b1, 0, bd), e2.P(b1, 0, -.6), e2.P(b1, e + .55, -.6), e2.P(b1, e + .55, bd)])]
    [window(c, Bf, 1.42, lo + v, .98, h, 'win1', 'stair', UP) for v, h in ((3.62, 1.25), (4.89, 1.25), (6.16, 1.35))]; Bf.box('plain', 1.35, 2.47, lo + 3.52, lo + 3.62, 0, .07, LX, .5, 'flrtu', dens=6); door(c, Bf, 2.05, g, 1.05, 2.14, (.80, .80, .78), 3); lantern(c, Bf, 1.75, lo + 2.05); pipe(c, Bf, .32, lo, e + .3)
    ro = lo + H_ + .55; W.poly('felt', [Bf.P(-.18, ro + .02, .22), Bf.P(Bf.W + .18, ro + .02, .22), Bf.P(Bf.W + .18, ro + .10, -2.4), Bf.P(-.18, ro + .10, -2.4)], (.07, .07, .072), dens=5); Bf.box('trim', -.18, Bf.W + .18, ro - .16, ro + .03, -.5, .22, (.62, .62, .60), .4, 'flru', dens=6); c.doors.append((e2.P(b0 + 2.6, 0, bd)[[0, 2]], e2.N[[0, 2]].copy(), True)) if 0 else None
    # ---- the prow: boards rising to a point over the south-east corner
    ph, dp = 3.15, 3.55; col2_ = None; s1.zone(T0, lo + sv, s1.W, e, 'clad', AGR); e2.zone(0, lo + sv, dp, e, 'clad', AGR); s1.box('plain', T0 - .02, s1.W + .07, lo + sv - .13, lo + sv, 0, .07, LX, .5, 'flrtu', dens=6); e2.box('plain', -.07, dp, lo + sv - .13, lo + sv, 0, .07, LX, .5, 'flrtu', dens=6)
    s1.red = True; col2(s1, T0 + 1.45, 1.95, top='win3'); col2(e2, .95, 1.55); pr = dict(dirt=.35, dens=7); P1, P2 = s1.P, e2.P
    W.poly('clad', [P1(T0, e, 0), P1(s1.W, e, 0), P1(s1.W, e + ph, 0), P1(T0, e + ph, 0)], AGR, off=s1.off, **pr); W.poly('clad', [P2(0, e, 0), P2(dp, e, 0), P2(0, e + ph, 0)], AGR, off=e2.off, **pr); W.poly('clad', [P1(T0, e, -dp), P1(T0, e, 0), P1(T0, e + ph, 0)], AGR, off=s1.off, **pr)
    o = .34; sl = ph / dp; A, B_, C_, D__ = P1(T0 - .22, e + ph + o * sl * .55 + .10, o), P1(s1.W + .24, e + ph + o * sl * .55 + .10, o), P1(s1.W + .24, e + .02, -dp - .10), P1(T0 - .22, e + .02, -dp - .10); W.poly('tile', [A, B_, C_, D__], AGT, dirt=.5, dens=6); th = Y * .20 * S; W.poly('trim', [A - th, B_ - th, B_, A], (.55, .54, .51), dirt=.4, dens=6); W.poly('trim', [B_ - th, C_ - th, C_, B_], (.55, .54, .51), dirt=.4, dens=6); W.poly('trim', [D__ - th, A - th, A, D__], (.55, .54, .51), dirt=.4, dens=6); W.poly('trim', [D__ - th, C_ - th, B_ - th, A - th], (.55, .54, .51), dirt=.4, dens=5)
    # ---- roofs: one ridge over the car-park block with a gable to the west, one over the wing with a hip to the north
    fin((n1, w1, s1, n2, w2, e2, Bf)); D1 = w1.W; r1 = D1 / 2 * .50; gable(c, w1, r1); u0 = 4.0; h1_ = r1 * 2; tl = min(4.0, D1 / 2); v1 = e + r1 * tl / (D1 / 2); W.poly('clad', [w1.P(.0, e, .012), w1.P(tl, e, .012), w1.P(tl, v1, .012)], AGR, dirt=.35, dens=7)
    l0 = roof(c, s1, D1, e, r1, .32, .26, 'tile', AGT, hip=(0, D1 / 2 * .95), vcol=(.66, .66, .64), fasc=False)
    Dw = n2.W; Lw = (tN - (tS + tn) / 2); G = Frame(W, c.pt(aE, (tS + tn) / 2), c.pt(aE, tN), y + KH - lo * S, H_ + lo, 'harl', AGW, .4, 5); W.patches.remove(G.pat); roof(c, G, Dw, e, r1 * .985, .32, 0, 'tile', AGT, hip=(0, Dw / 2 * .95), vcol=AGT, fasc=False)
    gutter(c, s1, -.2, T0 - .2, l0, .32); gutter(c, e2, dp + .1, b0 - .2, l0, .32); gutter(c, e2, b1 + .2, e2.W + .3, l0, .32); gutter(c, n2, -.3, n2.W + .3, l0, .32); gutter(c, w2, -.3, w2.W - .3, l0, .32); gutter(c, n1, x0 + .32, n1.W + .2, l0, .32)
    W.put('dish', n1.P(x0 - 1.5, e + r1 + .1, -2.2), n1.U[[0, 2]], S * 1.5, S * 1.5, (.40, .41, .42)); c.xm and lights(c, n1, x0 + 2.2, n1.W, lo + sv + .02, .08); c.xm and lights(c, n2, 0, 3.7, lo + sv + .02, .08); NIGHT and lights(c, e2, 10, e2.W, lo + sv + .02, .08)
def s_dalshop(c):
    """the corner shop: a white two-storey block, the shop at its west end under a grey fascia, a flat above, one long low gable"""
    W = c.w; WH, GY, PL, FR = (.74, .74, .73), (.155, .165, .175), (.070, .078, .092), (.24, .26, .28); a0, a1, t0, t1 = c.R[0]; H_ = 5.70; f, y, lo = c.box4(a0, a1, t0, t1, H_, 'harl', WH, .14, dens=(11, 8, 7, 8)); F, Rr, B, Lf = f; e = lo + H_; g = lo + .28; L, D_ = F.W, Rr.W; k = L / 13
    F.zone(0, 0, L, lo + .40, 'brick', PL); Lf.zone(0, 0, D_, lo + .40, 'brick', PL); Rr.zone(0, 0, D_, lo + .30, 'plain', PL)
    # upstairs along the front: a wide window over the shop, then two single ones, each with a little leaded light at the top
    for u, w, kd in ((1.70, 2.35, 'win2'), (6.85, 1.18, 'win1'), (10.60, 1.24, 'win1')): u *= k; window(c, F, u, lo + 4.02, w, 1.26, kd, 'live' if w > 2 else 'bed', UP, WH); F.box('plain', u - .08, u + w + .08, lo + 3.90, lo + 4.02, 0, .11, (.50, .49, .47), .5, 'flrtu', dens=6); F.box('trim', u + .04, u + w - .04, lo + 4.93, lo + 4.965, -.055, -.02, UP, .1, 'ftu', dens=5, occ=False)
    # the shop: door, window with posters, roller-shutter boxes, fascia with its lamps
    glaze(c, F, 1.30, g, 1.18, 2.14, 1, 'imkt', .85, GY, .16, door=0, lc=(1, .92, .78)); glaze(c, F, 2.72, lo + .92, 3.25, 1.52, 2, 'imkt', .80, GY, .10, span=2, lc=(1, .92, .78)); F.box('trim', 2.60, 6.10, lo + .40, lo + .86, 0, .03, (.62, .62, .60), .4, 'flrt', dens=6)
    for u0, u1 in ((1.16, 2.60), (2.60, 6.10)): F.box('trim', u0, u1, lo + 2.44, lo + 2.70, 0, .16, FR, .3, 'flru', dens=6)
    [F.box('trim', u, u + .12, lo + .0, lo + 2.46, 0, .07, FR, .3, 'flr', dens=6) for u in (1.16, 2.52, 6.02)]
    F.box('trim', .42, 6.36, lo + 2.68, lo + 3.26, 0, .22, GY, .25, 'flrtu', dens=9); F.box('trim', .56, 6.22, lo + 2.74, lo + 3.20, .22, .235, (.74, .75, .75), .15, 'flrtu', dens=9); signfit(c, F, 'dallife', .70, lo + 2.76, 5.3, .42, .245, .85); F.box('trim', .40, 6.38, lo + 3.26, lo + 3.32, 0, .30, (.10, .105, .11), .3, 'flrtu', dens=6)
    if NIGHT: [W.pts.append((F.P(u, lo + 2.55, .55), (1, .90, .74), .55)) for u in (1.9, 4.3)]; [(W.cyl('metal', F.P(u, lo + 3.30, .24), F.P(u, lo + 3.42, .52), .014 * S, .014 * S, (.03, .03, .03), 4), W.pts.append((F.P(u, lo + 3.05, .55), (1, .92, .8), .22))) for u in (1.2, 3.0, 4.8)]
    # the steel shop door folded back, and the paper board beside it; bins and a sandwich board of the shop's own
    F.box('trim', .52, 1.14, lo + .30, lo + 2.36, .02, .07, (.72, .73, .72), .35, 'flrtu', dens=8); sheet(c, F, 'dalpost', .60, lo + 1.35, 1.06, lo + 2.08, .078, lit=.25); F.box('trim', .62, 1.04, lo + .62, lo + 1.16, .07, .076, (.80, .80, .78), .2, 'f', dens=6)
    for i, (d, h) in enumerate(((.42, .14), (.95, .0))): F.box('plain', 1.06, 2.74, lo - .5, lo + .26 - i * .14, d - .53 if i else 0, d, (.15, .15, .152), .5, 'flrt', dens=7)
    W.decks.append(([list(map(float, F.P(u, 0, d)[[0, 2]])) for u, d in ((1.06, 0), (2.74, 0), (2.74, .42), (1.06, .42))], float(F.P(0, lo + .26, 0)[1]))); W.decks.append(([list(map(float, F.P(u, 0, d)[[0, 2]])) for u, d in ((1.06, .42), (2.74, .42), (2.74, .95), (1.06, .95))], float(F.P(0, lo + .12, 0)[1])))
    # along the wall: the big dish, cables, vent, alarm, the back-shop door and window
    W.put('dish', F.P(.62, lo + 3.92, 0), F.U[[0, 2]], S * 1.45, S * 1.45, (.50, .51, .52)); F.box('metal', 6.4, L - .5, lo + 3.02, lo + 3.06, .02, .06, (.55, .55, .54), .5, 'ftu', dens=4); F.box('metal', 6.4, 7.6, lo + 3.12, lo + 3.15, .02, .05, (.10, .10, .105), .5, 'ftu', dens=4); [F.box('metal', u, u + .16, lo + 2.95, lo + 3.15, 0, .09, (.55, .55, .54), .4, 'flrtu', dens=4) for u in (7.6 * k, 11.9 * k)]
    F.box('trim', 8.62 * k, 8.90 * k, lo + 3.30, lo + 3.62, 0, .10, (.70, .72, .74), .2, 'flrtu', dens=6); F.box('trim', 8.66 * k, 8.86 * k, lo + 3.34, lo + 3.44, .10, .11, (.03, .10, .30), 0, 'f', dens=5); F.box('plain', 8.45 * k, 8.80 * k, lo + 2.20, lo + 2.70, 0, .02, (.03, .03, .032), .3, 'f', dens=6); [F.box('metal', 8.43 * k, 8.82 * k, lo + 2.22 + i * .10, lo + 2.26 + i * .10, .02, .06, (.42, .43, .43), .4, 'ftu', dens=4) for i in range(5)]
    door(c, F, 9.25 * k, g - .06, .95, 2.08, (.33, .345, .35), 5, wall=WH); window(c, F, 11.25 * k, lo + 1.25, .95, 1.10, 'win1', 'kit', UP, WH)
    # gable to the footpath, gable to the yard, back
    [window(c, Rr, u * D_ / 9, lo + 4.02, w, 1.22, 'win1', us, UP, WH) for u, w, us in ((4.0, 1.12, 'bed'), (6.9, .90, 'bath'))]; Rr.box('plain', .02, D_ - .02, lo + 2.96, lo + 3.02, 0, .03, (.55, .55, .53), .5, 'ftu', dens=5); window(c, Lf, D_ * .30, lo + 4.05, .9, 1.15, 'win1', 'bath', UP, WH); Lf.box('metal', 2.2, 2.7, lo + 1.7, lo + 2.2, 0, .3, (.55, .56, .56), .5, 'flrtu', dens=5)
    door(c, B, L * .55, g, .95, 2.08, (.20, .025, .03)); canopy(c, B, L * .55 + .48, g + 2.3, 1.5, .7, (.10, .10, .105)); [window(c, B, u * k, lo + 4.02, w, 1.2, kd, us, UP, WH) for u, w, kd, us in ((1.2, 1.5, 'win2', 'bed'), (6.0, .9, 'win1', 'stair'), (10.2, 1.5, 'win2', 'kit'))]; shutterb(c, B, 9.6 * k, g, 1.7, 2.1, (.30, .31, .32))
    # roof: low and dark, white boards and gutters
    WG = (.68, .68, .66); rs = 1.98; fin(f); [gable(c, q, rs) for q in (Lf, Rr)]; o = .30; l0 = roof(c, F, D_, e, rs, o, .20, 'tile', (.088, .080, .072), vcol=(.095, .085, .078), fasc=False)
    for q in (F, B): q.box('trim', -.16, q.W + .16, l0 - .02, l0 + .085, o - .02, o + .10, WG, .4, 'flru', dens=6); q.box('trim', -.16, q.W + .16, l0 - .20, l0 - .0, o - .05, o - .02, WG, .4, 'f', dens=6); q.box('trim', -.16, q.W + .16, l0 - .20, l0 - .18, 0, o - .05, WG, .4, 'u', dens=5)
    pipe(c, Rr, .14, lo, e - .1, WG); pipe(c, F, .14, lo + 3.3, e - .1, WG); W.put('aerial', Rr.P(D_ * .80, e + rs * .4, .1), Rr.U[[0, 2]], S, S); NIGHT and lights(c, F, .5, 6.3, lo + 3.34, .30); lantern(c, Rr, 1.1, lo + 2.5)
SPEC.update(dalshop=s_dalshop, agcorner=s_agcorner)

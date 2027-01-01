# ================================================= Kilbowie Road round Drumry Road, looked at in street pictures: the red church with its tower, the pink sandstone cottages below it, the terrace with the red bays on Drumry Road (exec'd after cbpaul6.py)
PNK, PNKD, BFF, RDB = (.255, .108, .074), (.20, .082, .056), (.335, .265, .165), (.265, .112, .070)
def verge_(c, z, e, rs, col, r=.16):
    """a stone coping up both sides of a gable"""
    [c.w.cyl('plain', z.P(a, e + va, -.05), z.P(z.W / 2, e + rs + .12, -.05), r * S, r * S, col, 6, dens=5) for a, va in ((-.15, -.05), (z.W + .15, -.05))]
def fence7(c, pts, wall=.45, rail=.9, hedge=0., col=(.022, .022, .025), stone=(.20, .092, .064), step=2.0):
    """a railing following the ground through points given in the building's own metres, on a low stone wall, with a clipped hedge behind it"""
    W = c.w; P_ = [np.array(c.pt(*p), float) for p in pts]
    for a, b in zip(P_, P_[1:]):
        L = np.linalg.norm(b - a) / S; n = max(1, round(L / step)); u = (b - a) / np.linalg.norm(b - a); W.solids.append([[float(v) for v in q] for q in (a, b)])
        for i in range(n):
            p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; y = float(hgt.h1(*((p + q) / 2))) + .01; F = Frame(W, p, q, y, .01, 'rubble2', stone); w = F.W
            if wall: F.box('rubble2', 0, w, -.4, wall, -.17, .17, stone, .5, 'flrtb', dens=6); F.box('plain', -.02, w + .02, wall, wall + .09, -.21, .21, tuple(1.25 * v for v in stone), .4, 'flrtb', dens=5)
            if rail: [F.box('trim', 0, w, wall + v, wall + v + .045, -.02, .02, col, .2, 'flrtb', dens=4) for v in (.16, rail)]; F.box('trim', 0, .05, 0, wall + rail + .05, -.025, .025, col, .2, 'flrtb', dens=4); k = int(w / .13); [F.box('trim', (j + .5) * w / k - .009, (j + .5) * w / k + .009, wall + .16, wall + rail + (.07 if wall else 0), -.009, .009, col, .1, 'flrb', dens=3, occ=False) for j in range(k)]
            if hedge: nn = F.N[[0, 2]]; m = (p + q) / 2 + nn * (1 if nn @ (c.b['cen'] - p) > 0 else -1) * .6 * S; W.put('hedge', (m[0], float(hgt.h1(*m)) - .02, m[1]), u, w * S * 1.04, hedge * S, (.72, .80, .60), c.r.random(), (1, 1, 1), c.r.random())
def perp_(c, F, u, v, w, h, n, st, spring=.56, ring=.34):
    """a wide pointed window of n lights: stone mullions running up to the arch, little arched heads, a transom low down"""
    W = c.w; vs = v + h * spring; hw = w / 2
    def arch(k, m=12):
        r = (hw + k) * 1.5; o = r - (hw + k); t1 = math.acos(o / r); A = [(u + hw + k - r + r * math.cos(t), vs + r * math.sin(t)) for t in np.linspace(0, t1, m)]; return A + [(2 * u - x, y) for x, y in A[::-1]][1:]
    top = lambda x: vs + math.sqrt(max(0., (hw * 1.5) ** 2 - (abs(x - u) + hw * .5) ** 2)); A0, A1 = arch(0), arch(ring); d0, d1 = .03, .11
    F.q('glass' if not NIGHT else 'plain', u - hw, v, u + hw, vs, d0, (.0, .0, .0) if not NIGHT else (.16, .11, .05), 0, uv=[(SG['inight'][0], SG['inight'][1])] * 4 if not NIGHT else None, dens=5) if 0 else W.poly('plain', [F.P(u - hw, v, d0), F.P(u + hw, v, d0)] + [F.P(*q, d0) for q in A0], (.030, .038, .046) if not NIGHT else (.16, .11, .05), dirt=.05, dens=8)
    [W.poly('plain', [F.P(*a, d1), F.P(*b, d1), F.P(*e, d1), F.P(*g, d1)], st, dirt=.4, dens=8, two=True) for a, b, g, e in zip(A1, A1[1:], A0, A0[1:])]; [W.poly('plain', [F.P(*a, d1), F.P(*b, d1), F.P(*b, 0), F.P(*a, 0)], st, dirt=.4, dens=6, two=True) for z in (A0, A1) for a, b in zip(z, z[1:])]
    [F.box('plain', a, b, v - .1, vs, 0, d1, st, .4, 'flrt', dens=8) for a, b in ((u - hw - ring, u - hw), (u + hw, u + hw + ring))]; F.box('plain', u - hw - ring - .1, u + hw + ring + .1, v - .32, v - .08, 0, .2, st, .5, 'flrtu', dens=8); lw = w / n; B = lambda a, b, y0, y1, d=.10: F.box('plain', a, b, y0, y1, d0, d, st, .3, 'flrtu', dens=7)
    for i in range(1, n): x = u - hw + i * lw; B(x - .07, x + .07, v, top(x) + .02)
    B(u - hw, u + hw, v + (vs - v) * .42, v + (vs - v) * .42 + .13)
    def bar(a, b, r=.045): W.cyl('plain', F.P(*a, .075), F.P(*b, .075), r * S, r * S, st, 5, dens=6)
    for i in range(n):                                                          # pointed heads to the lights, and the smaller lights above them
        x = u - hw + (i + .5) * lw; vh = min(top(x - lw * .5 * (1 if x > u else -1)), vs + .2) - .1; P_ = [(x - lw / 2 + .05, vh - lw * .45), (x - lw * .30, vh - lw * .1), (x, vh + lw * .16), (x + lw * .30, vh - lw * .1), (x + lw / 2 - .05, vh - lw * .45)]; [bar(a, b) for a, b in zip(P_, P_[1:])]; yt = top(x); yt - vh > .7 and bar((x, vh + lw * .16), (x, yt), .04)
    for k in range(1, 5): y = v + (vs - v) * k / 5; F.box('trim', u - hw, u + hw, y, y + .025, d0, .05, (.05, .05, .055), 0, 'f', dens=4, occ=False)
def l_towerc(c):
    y = min(q[2] for q in c.b['seg']); W = c.w; r = c.r; ST, DR, SLT_ = (.170, .078, .054), (.215, .105, .072), (.088, .084, .080); WH = (.60, .60, .57); BK = (.035, .030, .030); mt = 'rubble'; c.b = dict(c.b, rc=None); NL = (.05, .055, .065)
    # the nave, its gable to Kilbowie Road
    e_, rs = 4.5, 6.4; f, _, lo = c.box4(-26.9, -10.0, -5.9, 5.7, e_, mt, ST, dens=(6, 5, 7, 9), y=y); F, Rr, B, Lf = f; e = lo + e_; c.wall = ST
    for z in f: z.box('plain', -.05, z.W + .05, 0, lo + .55, 0, .12, DR, .5, 'flrt', dens=6)
    [W.poly(mt, [z.P(0, e, 0), z.P(z.W, e, 0), z.P(z.W / 2, e + rs, 0)], ST, dirt=.45, dens=8, off=z.off) for z in (Lf, Rr)]; m = Lf.W / 2
    perp_(c, Lf, m, lo + 2.45, 4.1, 5.9, 4, DR); verge_(c, Lf, e, rs, DR); verge_(c, Rr, e, rs, DR); [Lf.box(mt, a, b, 0, lo + v, 0, .75, ST, .45, 'flrt', dens=7) for a, b in ((-.15, .85), (8.5, 9.3)) for v in (4.3,)]; [Lf.box('plain', a - .08, b + .08, lo + 4.3, lo + 4.52, 0, .85, DR, .4, 'flrtu', dens=6) for a, b in ((-.15, .85), (8.5, 9.3))]
    cross3(c, Lf.P(m, e + rs + .1, -.05), Lf.U[[0, 2]], 1.3, .8, .16, DR, 'plain')
    for k in range(3):                                                         # low wide windows between buttresses along the car park side
        u = 1.5 + k * 5.2; glaze(c, B, u + .9, lo + 1.7, 2.6, 1.7, 3, 'istain', .4, DR, .22, lc=(1, .84, .6)); B.box('plain', u + .7, u + 3.7, lo + 3.4, lo + 3.66, 0, .07, DR, .4, 'flrtu', dens=6); B.box(mt, u - .35, u + .35, 0, lo + 3.7, 0, .6, ST, .45, 'flrt', dens=6); B.box('plain', u - .4, u + .4, lo + 3.7, lo + 3.85, 0, .7, DR, .4, 'flrtu', dens=6)
    roof(c, F, 11.6, e, rs, .15, -.15, 'slate', SLT_, vcol=DR, fasc=False); gutter(c, B, 0, B.W, e - .1, .15); fin(f)
    # the aisle on the other side, a lean-to behind the tower
    g, _, _ = c.box4(-22.4, -10.0, 5.7, 9.9, 3.0, mt, ST, dens=(7, 5, 3, 5), y=y); [glaze(c, g[0], x, lo + 1.3, 1.5, 1.2, 2, 'istain', .3, DR, .2, lc=(1, .84, .6)) for x in (1.6, 5.3, 9.)]; fin(g); G = g[0]
    W.poly('slate', [G.P(-.1, lo + 2.95, .2), G.P(G.W, lo + 2.95, .2), G.P(G.W, e - .05, -4.2), G.P(-.1, e - .05, -4.2)], SLT_, dirt=.5, dens=6); [W.poly(mt, q, ST, dirt=.45, dens=6, two=True) for q in ([G.P(0, lo + 2.9, 0), G.P(0, lo + 2.9, -4.2), G.P(0, e - .1, -4.2)],)]; gutter(c, G, 0, G.W, lo + 2.85, .2)
    # the tower
    t, _, _ = c.box4(-27.15, -22.4, 3.45, 8.1, 14.0, mt, ST, dens=(6, 5, 5, 8), y=y); H_ = lo + 14.0; TL = t[3]
    for q in t:
        w = q.W; [q.box('plain', -.10, w + .10, lo + v, lo + v + .22, 0, .12, DR, .5, 'flrtu', dens=6) for v in (.5,)]; [q.box(mt, a, b, 0, lo + 5.6, 0, .30, ST, .45, 'flrt', dens=6) for a, b in ((-.25, .62), (w - .62, w + .25))]; [q.box('plain', a, b, lo + 5.6, lo + 5.85, 0, .34, DR, .5, 'flrtu', dens=5) for a, b in ((-.25, .66), (w - .66, w + .25))]
        for k in range(3):                                                     # louvres
            u = w / 2 - 1.05 + k * .74; q.holes.append((u, lo + 10.5, u + .62, lo + 12.5)); q.q('plain', u, lo + 10.5, u + .62, lo + 12.5, -.28, (.02, .018, .018), 0, dens=4); [q.box('trim', u, u + .62, lo + 10.55 + i * .24, lo + 10.67 + i * .24, -.26, -.05, (.16, .055, .035), .3, 'fu', dens=5, occ=False) for i in range(8)]
        q.box('plain', w / 2 - 1.3, w / 2 + 1.3, lo + 12.5, lo + 12.78, 0, .10, DR, .4, 'flrtu', dens=6); q.box('plain', w / 2 - 1.3, w / 2 + 1.3, lo + 10.28, lo + 10.5, 0, .12, DR, .4, 'flrtu', dens=6)
        q.box('plain', -.12, w + .12, H_ - .95, H_ - .72, 0, .16, BK, .4, 'flrtu', dens=6); q.zone(0, H_ - .72, w, H_, mt, tuple(.45 * v for v in ST)); [q.box(mt, a, b, H_ - .02, H_ + .55, -.5, .03, tuple(.45 * v for v in ST), .5, 'flrtb', dens=6) for a, b in ((0, 1.0), (w - 1.0, w), (w / 2 - .6, w / 2 + .6))]; q.box('plain', -.06, w + .06, H_ - .02, H_ + .10, -.45, .08, BK, .4, 'flrtu', dens=5)
    TL.holes.append((TL.W / 2 - .45, lo + 4.4, TL.W / 2 + .45, lo + 5.6)); TL.q('glass', TL.W / 2 - .45, lo + 4.4, TL.W / 2 + .45, lo + 5.6, -.15, (.10, .08, .05) if NIGHT else (0, 0, 0), 0, uv=[(SG['istain'][i], SG['istain'][j]) for i, j in ((0, 1), (2, 1), (2, 3), (0, 3))], dens=5); TL.box('trim', TL.W / 2 - .04, TL.W / 2 + .04, lo + 4.4, lo + 5.6, -.14, -.05, DR, .3, 'flr', dens=5)
    BL, x = (.018, .060, .36), TL.W / 2                                         # the three blue notice boards
    for a, b, h in ((x - 2.05, x - .95, 1.05), (x - .80, x + .80, 1.25), (x + .95, x + 2.05, 1.05)):
        TL.box('trim', a, b, lo + 2.35, lo + 2.35 + h, .32, .42, BL, .1, 'flrtu', dens=8); W.poly('trim', [TL.P(a, lo + 2.35 + h, .42), TL.P(b, lo + 2.35 + h, .42), TL.P((a + b) / 2, lo + 2.35 + h + .28, .42)], BL, dirt=.1, dens=8); b - a < 1.3 and [TL.box('trim', a + .18 + .06 * (i % 2), b - .18 - .06 * (i % 2), lo + 2.5 + i * .13, lo + 2.54 + i * .13, .42, .425, (.55, .58, .66), 0, 'f', dens=5, occ=False) for i in range(6)]
    [letters(c, TL, s_, 'Liberation Sans', x - .66, lo + v, .15, .42, (.72, .74, .78), bold=1, thick=.012, maxw=1.32) for s_, v in (('KILBOWIE', 3.32), ("ST ANDREW'S", 3.08), ('PARISH CHURCH', 2.86), ('CHURCH OF SCOTLAND', 2.62))]
    slabdoor(c, t[0], t[0].W / 2 - .75, lo + .2, 1.5, 2.6, (.12, .035, .025), 2, .25, 1); fin(t); W.poly('felt', [t[0].P(0, H_ - .5, 0), t[0].P(t[0].W, H_ - .5, 0), t[0].P(t[0].W, H_ - .5, -4.65), t[0].P(0, H_ - .5, -4.65)], (.12, .12, .12), dens=3)
    # the crossing, its gables to north and south
    x_, _, _ = c.box4(-10.1, -.4, -10.3, 10.1, 5.0, mt, ST, dens=(8, 6, 8, 6), y=y); ex, rx = lo + 5.0, 5.9
    for z in (x_[0], x_[2]):
        W.poly(mt, [z.P(0, ex, 0), z.P(z.W, ex, 0), z.P(z.W / 2, ex + rx, 0)], ST, dirt=.45, dens=8, off=z.off); verge_(c, z, ex, rx, DR); perp_(c, z, z.W / 2, lo + 2.4, 3.0, 4.7, 3, DR); z.box('plain', 0, z.W, 0, lo + .5, 0, .1, DR, .5, 'ft', dens=6)
    [glaze(c, x_[3], x_[3].W - 2.9, lo + 1.6, 1.3, 2.0, 2, 'istain', .3, DR, .2, lc=(1, .84, .6))]; roof(c, x_[3], 9.7, ex, rx, .12, -.15, 'slate', SLT_, vcol=DR, fasc=False); [gutter(c, z, 0, z.W, ex - .1, .12) for z in (x_[1], x_[3])]; fin(x_)
    # white harled pieces behind, and the low hall
    h, _, _ = c.box4(-.4, 5.3, -5.6, 5.0, 5.4, 'harl', WH, dens=(7, 6, 7, 5), y=y); [window(c, z, z.W / 2 - .6, lo + 2.2, 1.2, 1.9, 'wins', 'live', UP) for z in (h[0], h[2])]; window(c, h[1], 7.6, lo + 2.5, .9, 1.4, 'wins', 'live', UP); [q.zone(0, 0, q.W, lo + .4, 'plain', (.16, .15, .14)) for q in h]; fin(h); roof(c, h[3], 5.7, lo + 5.4, 3.1, .2, .1, 'slate', SLT_, hip=(2.8, 0), vcol=UP); gable(c, h[0], 3.1)
    k, _, _ = c.box4(5.3, 26.85, -4.05, 10.4, 2.75, 'harl', WH, dens=(6, 5, 6, 3), y=y); [q.zone(0, 0, q.W, lo + .3, 'plain', (.16, .15, .14)) for q in k]
    for z in (k[0], k[2]): [window(c, z, z.W * (i + .5) / 6 - .8, lo + 1.15, 1.6, .95, 'win2', 'live', UP) for i in range(6) if not (z is k[2] and i == 5)]
    door(c, k[2], k[2].W - 2.4, lo + .12, 1.0, 2.05, (.05, .06, .10)); window(c, k[1], 4., lo + 1.1, 1.2, 1.0, 'win2', 'kit', UP); fin(k); pitched(c, k, lo + 2.75, 2.5, 'tile', (.105, .070, .052), .45, 's', vcol=UP)
    fence7(c, [(-32.1, 11.2), (-32.3, -7.2)], .45, .85, 1.05); fence7(c, [(-28.2, 11.2), (-32.1, 11.2)][::-1], .45, .85, 1.05); fence7(c, [(-32.3, -7.2), (16.0, -33.9)], 0, 1.05, 0, (.30, .31, .32)); return c
def cothouse(c, a0, a1, t0, t1, fl, y, r, ends, col):
    """one of a pair of pink sandstone cottages: a canted stone bay under a gabled timber dormer, the door by its neighbour's with half a shared dormer above. fl = the neighbour is on the left"""
    W = c.w; E_, RS = 3.3, 3.95; DP = t1 - t0; w = a1 - a0; sl = RS / (DP / 2); f, y, lo = c.box4(a0, a1, t0, t1, E_, 'ashlar', col, dens=(9, 5, 5, 5), y=y); F, Rr, B, Lf = f; e = lo + E_; P = F.P; X = lambda u, ww=0.: u if fl else w - u - ww; m = tuple(min(.6, x * 1.2) for x in col); rc = r.choice([(.040, .040, .043), (.050, .047, .046), (.045, .047, .052), (.060, .050, .045)]); dep = lambda v: -(v - E_) / sl; c.wall = col; c.splits.append((a0, a1))
    [q.zone(0, 0, q.W, lo + E_, 'harl', (.36, .32, .27)) for q in (B,)]; F.box('plain', 0, w, 0, lo + .42, 0, .07, PNKD, .5, 'ft', dens=6)
    door(c, F, X(.55, 1.0), lo + .25, 1.0, 2.1, r.choice([(.10, .035, .022), (.10, .035, .022), (.03, .032, .036), (.62, .62, .60), (.03, .07, .05), (.05, .055, .07)])); F.box('plain', X(.40, 1.3), X(.40, 1.3) + 1.3, lo + 2.55, lo + 2.78, 0, .07, m, .4, 'flrtu', dens=7); ww = 1.0; u = X(1.95, ww)
    w > 5.9 and window(c, F, u, lo + 1.0, ww, 1.6, 'wins', 'live', UP, col)
    FR = r.choice([UP, UP, UP, (.085, .030, .020), (.085, .030, .020)]); x = X(w - 1.75); bp = [(x - 1.45, 0.), (x - .85, .52), (x + .85, .52), (x + 1.45, 0.)]; g0 = P(0, 0, 0)[1]; F.holes.append((x - 1.43, lo + .3, x + 1.43, lo + 2.95))
    for i, ((p, dp), (q_, dq)) in enumerate(zip(bp, bp[1:])):
        G = Frame(W, P(p, 0, dp)[[0, 2]], P(q_, 0, dq)[[0, 2]], g0, e - .25, 'ashlar', col, .45, 9); G.lo = lo; gw = G.W; k = .22 if i == 1 else .13; window(c, G, k, lo + .95, gw - 2 * k, 1.75, 'wins', 'live', FR if r.random() < .6 else UP, col); G.box('plain', 0, gw, lo + .80, lo + .95, 0, .08, m, .5, 'flrtu', dens=6); G.finish()
    W.poly('tile', [P(x - 1.6, e - .28, .0), P(x - .92, e - .28, .66), P(x + .92, e - .28, .66), P(x + 1.6, e - .28, 0), P(x + 1.0, e + .1, -.1), P(x - 1.0, e + .1, -.1)], rc, dirt=.4, dens=7, two=True)
    # the gabled dormer over the bay
    D_ = [(x - 1.30, -.62), (x - .78, -.12), (x + .78, -.12), (x + 1.30, -.62)]; v0, v1 = e + .22, e + 1.72; FC = tuple(.9 * v for v in FR)
    for i, ((p, dp), (q_, dq)) in enumerate(zip(D_, D_[1:])):
        G = Frame(W, P(p, 0, dp)[[0, 2]], P(q_, 0, dq)[[0, 2]], g0, v1, 'trim', FC, .3, 8); G.lo = lo; G.holes.append((-.1, 0, G.W + .1, v0 - .35)); gw = G.W; n = 2 if i == 1 else 1; k = .08; glaze(c, G, k, v0 + .15, gw - 2 * k, 1.22, n, 'inight', .4 if r.random() < .4 else .08, FR, .06, lc=WRM, mul=.08); G.finish()
    for s_, q in ((-1, D_[0]), (1, D_[3])): a = [P(q[0], e + .1, q[1]), P(q[0], v1, q[1]), P(q[0], v1, dep(E_ + 1.72) - .1)]; W.poly('tile', a if s_ > 0 else a[::-1], rc, dens=6, two=True)
    gh, vr = 1.52, v1 + 1.02; W.poly('trim', [P(x - gh + .1, v1 - .05, -.02), P(x + gh - .1, v1 - .05, -.02), P(x, vr - .08, -.02)], FC, dirt=.3, dens=8); W.poly('trim', [P(x - gh + .1, v1 - .05, -.02), P(x - gh + .1, v1 - .05, -.7), P(x + gh - .1, v1 - .05, -.7), P(x + gh - .1, v1 - .05, -.02)], FC, dens=5, two=True)
    for s_ in (-1, 1):
        t = [P(x + s_ * (gh + .12), v1 - .12, .16), P(x, vr + .03, .16), P(x, vr + .03, dep(vr - lo) - .1), P(x + s_ * (gh + .12), v1 - .12, dep(v1 - .12 - lo) - .1)]; W.poly('tile', up_(t), rc, dirt=.5, dens=6, two=True); z = [P(x + s_ * (gh + .12), v1 - .30, .17), P(x, vr - .15, .17), P(x, vr + .04, .17), P(x + s_ * (gh + .12), v1 - .11, .17)]; W.poly('trim', z, FR, dirt=.2, dens=6, two=True)
    # half of the dormer the pair share
    h0, h1 = X(0, 1.55), X(0, 1.55) + 1.55; fd = -.62; F2 = r.choice([UP, UP, (.085, .030, .020)]); G = Frame(W, P(h0, 0, fd)[[0, 2]], P(h1, 0, fd)[[0, 2]], g0, e + 1.62, 'trim', F2, .3, 8); G.lo = lo; G.holes.append((-.1, 0, 1.7, e + .3)); glaze(c, G, .14 if fl else .30, e + .52, 1.1, .95, 2, 'inight', .3 if r.random() < .3 else .06, F2, .05, lc=WRM, mul=.07); G.finish(); oe = h1 if fl else h0
    a = [P(oe, e + .3, fd), P(oe, e + 1.62, fd), P(oe, e + 1.62, dep(E_ + 1.62) - .1)]; W.poly('tile', a, rc, dens=6, two=True); s_ = 1 if fl else -1; t = [P(h0 - (.12 if not fl else 0), e + 1.60, fd + .16), P(h1 + (.12 if fl else 0), e + 1.60, fd + .16), P(h1 + (.12 if fl else 0), e + 2.05, dep(E_ + 2.05) - .15), P(h0 - (.12 if not fl else 0), e + 2.05, dep(E_ + 2.05) - .15)]; W.poly('tile', up_(t), rc, dirt=.5, dens=6, two=True); G.box('trim', -.02, 1.57, e + 1.46, e + 1.62, 0, .14, F2, .2, 'flrtu', dens=6)
    roof(c, F, DP, e, RS, .30, .0 if not ends else .0, 'tile', rc, vcol=(.05, .05, .055)); gutter(c, B, 0, w, e - .1, .3); pipe(c, F, X(.18), lo, e - .1); [window(c, B, B.W * q - .6, lo + 1.0, 1.2, 1.2, 'win2', 'kit', UP) for q in (.25, .75)]; fin(f); return F, f, lo, e + RS
def l_kilcot(c):
    """the pink sandstone cottages on Kilbowie Road below the church, a tall hipped house on the corner at the top of each row"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); big = a1 - a0 > 40; ca = a0 + 7.5; tb = -1.5 if big else -3.6; HC, SL_ = (.34, .30, .25), (.050, .050, .054)
    # the corner
    f, y, lo = c.box4(a0, ca, t0, t1, 5.9, 'rubble', PNK, dens=(8, 5, 5, 7)); F, Rr, B, Lf = f; w = F.W; c.wall = PNK; g = lo + .25; P = F.P; e = lo + 5.9; WR = tuple(1.15 * v for v in PNK)
    for q in f: q.box('plain', 0, q.W, 0, lo + .45, 0, .07, PNKD, .5, 'ft', dens=6)
    door(c, F, w - 1.7, g, 1.0, 2.1, (.05, .055, .07)); F.box('plain', w - 1.95, w - .45, lo + 2.55, lo + 2.8, 0, .12, WR, .4, 'flrtu', dens=6); swin(c, F, w - 1.65, lo + 3.75, .95, 1.6, WR, .13, .05, 'wins', 'bed', UP); tbay(c, F, 1.0, 3.2, .8, lo, g, 2, 2.95, 6.05, PNK, WR, UP)
    for z in (Lf,): [swin(c, z, z.W * q - .5, lo + v, 1.0, h, WR, .14, .05, 'wins', us, UP) for q in (.22, .74) for v, h, us in ((.95, 1.7, 'live'), (3.75, 1.6, 'bed'))]
    [window(c, B, B.W * .5 - .6, lo + v, 1.2, 1.3, 'win2', 'kit', UP) for v in (1., 3.8)]; Rr.zone(0, 0, Rr.W, e, 'rubble', tuple(.9 * v for v in PNK)); roof(c, Lf, w, e, 3.0, .35, .1, 'slate', SL_, hip=(3.9, 3.9), vcol=UP); [gutter(c, q, -.35, q.W + .35, e - .28, .35) for q in (Rr, F, B)]; fin(f)
    top = [P(1.0 - .25, e + .03, 0), P(1.72, e + .03, 1.05), P(3.48, e + .03, 1.05), P(4.45, e + .03, 0)]; ap = P(2.6, e + 1.25, -.35); [W.poly('slate', [a, b, ap], SL_, dirt=.5, dens=6, two=True) for a, b in zip(top, top[1:])]; [chimney(c, Lf, Lf.W * q, -.6, e - .3, 2.2, 1.5, .62, 'brick', (.16, .075, .05), 4) for q in (.36, .68)]
    # the row
    if big: us = [(ca, ca + 6.2, 1)] + [(ca + 6.2 + (a1 - ca - 6.2) / 6 * i, ca + 6.2 + (a1 - ca - 6.2) / 6 * (i + 1), i % 2) for i in range(6)]
    else: us = [(ca + (a1 - ca) / 3 * i, ca + (a1 - ca) / 3 * (i + 1), (i + 1) % 2 if i else 1) for i in range(3)]
    us = [(a, b, fl) for a, b, fl in us]; n = len(us); ya = None
    for i, (a, b, fl) in enumerate(us):
        if fl == 0 or ya is None or i == 0: ya = c.level((a + b) / 2, t1)
        F, f, lo, yr = cothouse(c, a, b, tb, t1, fl, ya if fl else None, r, i in (0, n - 1), V(PNK, r, .05)); ya = None if fl else ya
        if i == n - 1: gable(c, f[1], 3.95)
        if fl == 0 or i == n - 1: u = 0 if fl == 0 else F.W; chimney(c, F, u, -(t1 - tb) / 2, yr - .55, 1.9, 1.5, .66, 'harl', r.choice([(.16, .155, .15), (.27, .22, .13), (.20, .19, .18)]), 5, along=False)
    if big:
        for a, b in ((15.6, 19.3), (21.9, 26.)): q, _, l_ = c.box4(a, b, -4.3, tb, 2.8, 'harl', HC, dens=(3, 4, 6, 4)); window(c, q[2], q[2].W / 2 - .5, l_ + 1., 1.0, 1.1, 'win2', 'kit', UP); fin(q); W.poly('tile', up_([q[2].P(-.15, l_ + 2.8, .15), q[2].P(q[2].W + .15, l_ + 2.8, .15), q[2].P(q[2].W + .15, l_ + 3.35, tb + 4.3 and -(tb + 4.3)), q[2].P(-.15, l_ + 3.35, -(tb + 4.3))]), (.05, .05, .053), dens=5)
    return c
def l_drumry(c):
    """the terrace along Drumry Road: buff stone with two-storey red sandstone bays standing side by side under pointed roofs, doors in pairs between, a shop on the corner and a white salon behind it"""
    a0, a1, t0, t1 = bbox(c); W = c.w; r = c.r; c.b = dict(c.b, rc=None); n = 12; A = -32.7; w = (a1 - A) / n; tb = 3.5; E_, RS = 5.9, 3.0; HC = (.38, .33, .25); SL_ = (.080, .073, .068)
    for i in range(-1, n):
        fl = i % 2 == 0; p, q = (a0, A) if i < 0 else (A + w * i, A + w * (i + 1)); col = V(BFF, r, .05); f, y, lo = c.box4(p, q, tb, t1, E_, 'rubble', col, dens=(9, 5, 5, 8)); F, Rr, B, Lf = f; c.wall = col; c.splits.append((p, q)); ww = F.W; X = lambda u, k=0.: u if fl else ww - u - k; g = lo + .35; e = lo + E_; P = F.P; rc = r.choice([SL_, SL_, (.068, .068, .074), (.095, .075, .062)]); B.zone(0, 0, B.W, e, 'harl', HC); F.box('plain', 0, ww, 0, lo + .5, 0, .07, RDB, .5, 'ft', dens=6); F.box('plain', 0, ww, e - .3, e - .05, 0, .12, RDB, .4, 'ftu', dens=6)
        if i < 0:                                                              # the corner: the barber's
            F.zone(0, 0, ww, e, 'rubble', col); glaze(c, F, 1.0, lo + .8, 2.3, 1.7, 2, 'ibarber', .5, DKG, lc=WRM); slabdoor(c, F, 4.1, g, 1.05, 2.2, (.03, .032, .036), 1, .25, 1); glaze(c, F, 5.5, lo + .8, 1.5, 1.7, 1, 'ibarber', .4, DKG, lc=WRM); F.box('trim', .7, ww - .5, lo + 2.75, lo + 3.25, 0, .12, (.03, .032, .036), .2, 'flrtu', dens=7); letters(c, F, 'BARBER SHOP', 'Liberation Sans', 2.0, lo + 2.88, .32, .13, (.70, .68, .60), bold=1, thick=.03); [swin(c, F, ww * k - .5, lo + 3.75, 1.0, 1.55, RDB, .14, .05, 'wins', 'bed', UP) for k in (.25, .75)]
            [swin(c, Lf, Lf.W * k - .5, lo + v, 1.0, h, RDB, .14, .05, 'wins', us, UP) for k in (.28, .72) for v, h, us in ((.95, 1.7, 'live'), (3.75, 1.55, 'bed'))]; [window(c, B, B.W * k - .5, lo + v, 1.0, 1.3, 'win2', 'kit', UP) for k in (.3,) for v in (3.9,)]
            roof(c, F, t1 - tb, e, RS, .35, .0, 'slate', rc, hip=(3.6, 0), vcol=UP); gutter(c, B, 0, ww, e - .2, .35); fin(f); chimney(c, F, ww, -(t1 - tb) / 2, e + RS - .5, 1.5, 1.9, .7, 'brick', (.20, .075, .05), 6, along=False); continue
        door(c, F, X(.5, 1.0), g, 1.0, 2.15, r.choice([(.62, .62, .60), (.16, .035, .025), (.10, .035, .022), (.03, .032, .036), (.05, .06, .09)])); F.box('plain', X(.28, 1.44), X(.28, 1.44) + 1.44, lo + 2.95, lo + 3.2, 0, .10, RDB, .4, 'flrtu', dens=7); [F.box('plain', z, z + .2, lo + .35, lo + 2.95, 0, .06, RDB, .4, 'flr', dens=7) for z in (X(.28, .2), X(1.52, .2))]; swin(c, F, X(.75, .8), lo + 3.95, .8, 1.25, RDB, .16, .05, 'wins', 'bath', UP)
        u = X(ww - 3.35, 3.0); tbay(c, F, u, 3.0, .85, lo, g, 2, 2.95, 6.0, RDB, tuple(1.12 * v for v in RDB), UP if r.random() < .8 else (.085, .030, .020)); q4 = [P(u - .28, e + .02, -.02), P(u + .62, e + .02, 1.12), P(u + 2.38, e + .02, 1.12), P(u + 3.28, e + .02, -.02)]; ap = P(u + 1.5, e + 1.35, -.45); [W.poly('slate', [a, b, ap], rc, dirt=.5, dens=6, two=True) for a, b in zip(q4, q4[1:])]; [W.poly('slate', [q4[j], ap, P(u + 1.5, e + .9, -2.2), P(u + (-.28 if j == 0 else 3.28), e, -.35)], rc, dens=5, two=True) for j in (0, 3)]
        W.poly('trim', [q4[0], q4[1], q4[2], q4[3]], UP, dens=5, two=True); roof(c, F, t1 - tb, e, RS, .30, .0, 'slate', rc, vcol=UP, breaks=[(u - .15, u + 3.15)]); gutter(c, B, 0, ww, e - .18, .3); pipe(c, F, X(0.02), lo, e - .2); [window(c, B, B.W * k - .6, lo + v, 1.2, 1.3, 'win2', us, UP) for k, v, us in ((.78 if fl else .22, .95, 'live'), (.5, 3.9, 'bed'))]; i == n - 1 and gable(c, Rr, RS); fin(f)
        if not fl or i == 0: chimney(c, F, 0 if i == 0 else ww, -(t1 - tb) / 2, e + RS - .5, 1.5, 1.9, .7, 'brick', (.20, .075, .05), 6, along=False) if i else None
        fl or chimney(c, F, 0, -(t1 - tb) / 2, e + RS - .5, 1.4, 1.5, .66, 'brick', (.20, .075, .05), 4, along=False)
    for m in (-27.1, -14.6, -2.5, 9.8, 21.8, 36.8):                            # the kitchen wings behind, one between two
        k, _, l_ = c.box4(m - 2.2, m + 2.2, -1.7, tb, 4.6, 'harl', HC, dens=(3, 5, 6, 5)); [window(c, k[2], x - .5, l_ + v, 1.0, 1.1, 'win2', 'kit', UP) for x in (1.1, 3.3) for v in (1.0, 3.2)]; [door(c, z, z.W * .5 - .45, l_ + .15, .9, 2.0) for z in (k[1], k[3])]; fin(k); gable(c, k[2], 1.5); roof(c, k[3], 4.4, l_ + 4.6, 1.5, .2, .1, 'slate', SL_, vcol=UP)
    s, _, l_ = c.box4(-37.8, -33.7, -13.3, tb, 3.0, 'harl', (.62, .615, .59), dens=(4, 5, 7, 8)); G = s[3]; G.zone(0, 0, G.W, l_ + .35, 'plain', (.05, .05, .053)); glaze(c, G, G.W - 6.4, l_ + .6, 2.6, 1.9, 2, 'isalon' if 'isalon' in SG else 'ibarber', .6, UP, lc=COOL); slabdoor(c, G, G.W - 3.4, l_ + .12, 1.0, 2.2, (.62, .62, .60), 1, .2, 1); G.box('trim', G.W - 7.0, G.W - 1.9, l_ + 2.45, l_ + 3.05, 0, .14, (.025, .026, .030), .2, 'flrtu', dens=7); letters(c, G, 'JON & CO', 'Liberation Serif', G.W - 5.9, l_ + 2.62, .36, .15, (.70, .68, .62), thick=.03); [window(c, G, x, l_ + 1.0, 1.2, 1.1, 'win2', 'kit', UP) for x in (1.5, 4.6)]; fin(s); flat(c, s, l_ + 2.75, .25); return c
LANDM[1357880022] = l_towerc; LANDM[1357880013] = LANDM[1357880012] = l_kilcot; LANDM[1368175903] = l_drumry
# ---------------------------------------- Clarence Crescent's front on Kilbowie Road: flat-topped brick boxes standing end-on to the road, some with a hipped roof rising behind the parapet, decks with railings between them over the garages
CLARB, CLARR = (.43, .285, .175), (.285, .088, .050)
CLAR = {1368175931: ('T', CLARB, 0), 1368175932: ('T', CLARB, 4.1), 1368175933: ('F', CLARB, 3.3), 1368175934: ('F', CLARB, 3.7), 1368175935: ('F', CLARB, 0), 1368175936: ('H', CLARB, 0), 1385088837: ('T', CLARR, 5.6), 1368175927: ('H', CLARR, 4.7), 1368175926: ('F', CLARR, 3.6), 1368175925: ('F', CLARR, 3.2), 1368175924: ('F', CLARR, 0)}
def l_clar(c):
    kind, col, gap = CLAR[c.b['id']]; a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); WP, DKT, RC = (.64, .64, .62), (.050, .048, .050), (.085, .070, .060); H = dict(F=6.6, T=6.9, H=6.6)[kind]; f, y, lo = c.box4(a0, a1, t0, t1, H, 'brick', col, dens=(10, 6, 6, 6)); F = f[0]; w = F.W; m = w / 2; c.wall = col; e = lo + H; g = lo + .25; D = t1 - t0
    ww = min(3.3, w - 1.5); pv = .72
    def front(F, m, v, french):                                                 # white panels either side of the glass and a white band over it
        F.box('trim', m - ww / 2 - .1, m + ww / 2 + .1, v + 2.22, v + 2.46, 0, .09, WP, .2, 'flrtu', dens=7)
        if french:
            for s_ in (-1, 1): q = m + s_ * (ww / 2 - pv / 2) - pv / 2; F.box('trim', q, q + pv, v + 1.72, v + 2.22, 0, .05, WP, .2, 'flrtu', dens=7); window(c, F, q + .06, v + 1.52, pv - .12, .62, 'wins', 'bath', WP, WP)
            glaze(c, F, m - .85, v, 1.7, 2.2, 2, 'inight', .4, WP, .08, lc=WRM, rail=None); IR = (.022, .022, .025); k = .32
            [F.box('trim', m - 1.15, m + 1.15, v + z, v + z + .05, k - .05, k, IR, .1, 'flrtub', dens=7) for z in (.02, 1.05)]; [F.box('trim', m + s_ * 1.13 - .025, m + s_ * 1.13 + .025, v + z, v + z + .05, 0, k, IR, .1, 'flrtub', dens=6) for s_ in (-1, 1) for z in (.02, 1.05)]; [F.box('trim', m - 1.15 + i * .1095, m - 1.13 + i * .1095, v + .05, v + 1.05, k - .035, k - .015, IR, .1, 'flr', dens=5, occ=False) for i in range(22)]
        else: window(c, F, m - 1.1, v + .55, 2.2, 1.65, 'win3' if 'win3' in MATS_ else 'win2', 'live', WP, WP); F.box('trim', m - 1.2, m + 1.2, v + .42, v + .55, 0, .12, WP, .2, 'flrtu', dens=6); [F.box('trim', m + s_ * 1.28 - .12, m + s_ * 1.28 + .12, v + .42, v + 2.22, 0, .05, WP, .2, 'flr', dens=6) for s_ in (-1, 1)]
    front(F, m, lo + .25, 0); front(F, m, lo + 3.25, 1)
    for z, us in ((f[1], (.78,)), (f[3], (.22,))): [door(c, z, z.W * q - .45, lo + 3.2, .95, 2.05, (.62, .62, .60), step=False) for q in us] if kind != 'T' else None
    [window(c, f[2], w * .5 - .6, lo + v, 1.2, 1.2, 'win2', 'kit', WP) for v in (.95, 4.0)]; [pipe(c, f[1], .5, lo, e - .3)]
    if kind == 'H':
        fin(f); flat(c, f, e - .45, .45, DKT); [q.box('trim', -.08, q.W + .08, e - .16, e + .05, 0, .10, DKT, .2, 'flrtu', dens=6) for q in f]; k_, _, _ = c.box4(a0 + .02, a1 - .02, t0 + .02, t1 - 2.5, 8.25, 'brick', col, dens=(6, 6, 6, 6), y=y); [q.holes.append((0, 0, q.W, e - .3)) for q in k_]; e2 = lo + 8.25
        for q in k_: q.lo = 0
        window(c, k_[0], w * .5 - .7, e + .35, 1.4, .95, 'win2', 'bed', WP, WP); F.W and window(c, k_[1], k_[1].W * .5 - .6, e + .3, 1.2, 1.0, 'win2', 'bed', WP, WP); fin(k_); roof(c, k_[0], D - 2.52, e2, 2.1, .35, .1, 'tile', RC, hip=(min(w, D - 2.5) * .5,) * 2, vcol=WP); [gutter(c, q, -.35, q.W + .35, e2 - .32, .35, WP) for q in k_]
    else:
        fin(f); flat(c, f, e - .45, .45, DKT); [q.box('trim', -.08, q.W + .08, e - .16, e + .05, 0, .10, DKT, .2, 'flrtu', dens=6) for q in f]
        if kind == 'T':
            b_ = [c.pt(*q) for q in ((a0 + .2, t1 - 1.9), (a1 - .2, t1 - 1.9), (a1 - .2, t0 + .2), (a0 + .2, t0 + .2))]; yb = F.P(0, e - .1, 0)[1]; hp = 2.1 * S; q = [np.array([p[0], yb, p[1]]) for p in b_]; d_ = np.array([c.b['d'][0], 0, c.b['d'][1]]); k_ = (a1 - a0) / 2 - .2; r0, r1 = (q[0] + q[1]) / 2 - d_ * k_ * S + Y * hp, (q[2] + q[3]) / 2 + d_ * k_ * S + Y * hp
            if (r0 - r1) @ d_ < 0: r0 = r1 = (r0 + r1) / 2
            [W.poly('tile', up_(z), RC, dirt=.5, dens=6) for z in ([q[0], q[1], r0], [q[1], q[2], r1, r0], [q[2], q[3], r1], [q[3], q[0], r0, r1])]
    if gap:                                                                    # the deck to the next house: boards on a dark edge, railings, a timber fence below on the road side
        IR, TB = (.022, .022, .025), (.27, .20, .135); za, zb = t0 + .6, t1 - 2.2; A = Frame(W, c.pt(a1, zb), c.pt(a1 + gap, zb), F.P(0, 0, 0)[1], .01, 'trim', IR); dd = zb - za; A.box('plain', 0, gap, lo + 2.95, lo + 3.15, -dd, 0, (.16, .15, .14), .3, 'flrtub', dens=5)
        for d in (0, -dd): A.box('trim', 0, gap, lo + 4.15, lo + 4.20, d - .05, d, IR, .1, 'flrtub', dens=5); [A.box('trim', x, x + .02, lo + 3.15, lo + 4.15, d - .035, d - .015, IR, .1, 'flrb', dens=4, occ=False) for x in np.arange(.05, gap, .11)]
        Fc = Frame(W, c.pt(a1, t1 - .5), c.pt(a1 + gap, t1 - .5), F.P(0, 0, 0)[1], .01, 'trim', TB); n = max(1, int(gap / .15)); [Fc.box('plain', i * gap / n + .01, (i + 1) * gap / n - .01, 0, lo + 1.75 + (.03 if i % 3 else 0), -.03, .0, tuple(v * (.85 + .3 * c.r.random()) for v in TB), .4, 'flrtb', dens=5) for i in range(n)]; W.solids.append([[float(v[0]), float(v[1])] for v in (c.pt(a1, t1 - .6), c.pt(a1 + gap, t1 - .6), c.pt(a1 + gap, t1 - .45), c.pt(a1, t1 - .45))])
    return c
for _i in CLAR: LANDM[_i] = l_clar
# ---------------------------------------- Goldenhill Court and the empty centre on Stewart Drive, at the top of Kilbowie Road
GBF, GBR, GTL = (.40, .275, .165), (.060, .043, .035), (.042, .040, .040); GFR = (.075, .045, .032)
def flat7(c, R, n, brown, y=None, open_=None, hips=(1, 1)):
    """a few storeys of buff brick, the top one dark brown, under a low hipped roof with wide eaves; brown window frames"""
    a0, a1, t0, t1 = R; W = c.w; fh = 2.75; H = n * fh + .3; f, y, lo = c.box4(a0, a1, t0, t1, H, 'brick', GBF, dens=(7, 6, 7, 6), y=y); e = lo + H; r = c.r
    for q in f:
        if brown: q.zone(0, e - fh - .05, q.W, e, 'brick', GBR); q.box('brick', 0, q.W, e - fh - .18, e - fh - .05, 0, .05, GBR, .3, 'ftu', dens=6)
        q.zone(0, 0, q.W, lo + .3, 'brick', GBR); k = max(1, int((q.W - 1.) / 3.4))
        for i in range(k):
            x = q.W * (i + .5) / k; big = (i + int(a0 * 3)) % 3 == 0
            for j in range(n):
                v = lo + .25 + j * fh + .85; w = 2.1 if big else 1.15
                if open_ and q is open_[0](f) and j == 0 and open_[1] - 1.2 < x < open_[2] + 1.2: continue
                if c.open(q, x, v + .5, .8): window(c, q, x - w / 2, v, w, 1.25, 'win2' if not big else 'win3', 'live' if big else 'kit', GFR, GBF)
            if big and not (open_ and q is open_[0](f)) and c.open(q, x, lo + 1, 1.2):          # the little tiled hood over the ground-floor windows
                z = [q.P(x - 1.5, lo + 2.55, .85), q.P(x + 1.5, lo + 2.55, .85), q.P(x + 1.0, lo + 3.0, 0), q.P(x - 1.0, lo + 3.0, 0)]; W.poly('tile', z, GTL, dens=6, two=True); [W.poly('tile', t, GTL, dens=6, two=True) for t in ([q.P(x - 1.5, lo + 2.55, .85), z[3], q.P(x - 1.5, lo + 2.55, 0)], [q.P(x + 1.5, lo + 2.55, .85), z[2], q.P(x + 1.5, lo + 2.55, 0)])]; q.box('trim', x - 1.5, x + 1.5, lo + 2.42, lo + 2.55, .0, .86, GFR, .2, 'flrb', dens=5)
    if open_:                                                                  # the way through to the car park behind
        q = open_[0](f); u0, u1 = open_[1:3]; h = lo + 3.0; q.holes.append((u0, 0, u1, h)); dp = 6.; P = q.P; [W.poly('brick', z, GBF, dirt=.6, dens=5, two=True) for z in ([P(u0, 0, 0), P(u0, h, 0), P(u0, h, -dp), P(u0, 0, -dp)], [P(u1, 0, 0), P(u1, h, 0), P(u1, h, -dp), P(u1, 0, -dp)])]; W.poly('plain', [P(u0, h, 0), P(u1, h, 0), P(u1, h, -dp), P(u0, h, -dp)], (.35, .35, .34), dens=4, two=True); W.poly('plain', [P(u0, 0, -dp), P(u1, 0, -dp), P(u1, h, -dp), P(u0, h, -dp)], (.10, .12, .08), dens=4); W.poly('plain', up_([P(u0, lo + .03, .1), P(u1, lo + .03, .1), P(u1, lo + .03, -dp), P(u0, lo + .03, -dp)]), (.09, .09, .092), dens=4)
    fin(f); L, D = a1 - a0, t1 - t0; al = L >= D; m = min(L, D); F = f[0] if al else f[3]; rs = m / 2 * .55; roof(c, F, m, e, rs, .55, .1, 'tile', GTL, hip=tuple(m * .5 if h else 0 for h in hips), vcol=GFR); [gutter(c, q, -.5, q.W + .5, e - .55 * .55, .55, GFR) for q in f]; return f, y, lo
def l_goldc(c):
    c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg'])
    if c.b['id'] == 1164910163: flat7(c, (7.4, 20.8, -6.2, 6.2), 3, 0, y); flat7(c, (-20.8, -6.9, -4.3, 7.95), 3, 1, y); flat7(c, (-7.7, 7.6, -7.95, 4.8), 4, 1, y, (lambda f: f[2], 10.85, 14.5)); return c
    for i, R in enumerate(sorted(c.R, key=lambda q: -(q[1] - q[0]) * (q[3] - q[2]))): (R[1] - R[0]) * (R[3] - R[2]) > 20 and flat7(c, R, 3, i == 0, y)
    return c
def l_stewc(c):
    """the empty single-storey centre: buff roughcast under long brown hipped roofs, most of its windows sheeted over"""
    c.b = dict(c.b, rc=None); y = min(q[2] for q in c.b['seg']); W = c.w; r = c.r; BF = (.36, .27, .18)
    for R in sorted(c.R, key=lambda q: -(q[1] - q[0]) * (q[3] - q[2])):
        a0, a1, t0, t1 = R; L, D = a1 - a0, t1 - t0
        if L * D < 12: continue
        f, y, lo = c.box4(a0, a1, t0, t1, 2.8, 'dash', BF, dens=(6, 5, 6, 5), y=y); e = lo + 2.8
        for q in f:
            q.zone(0, 0, q.W, lo + .55, 'brick', (.16, .085, .055)); k = int(q.W / 4.2)
            for i in range(k):
                x = q.W * (i + .5) / k; w = r.choice([1.2, 2.4, 2.4])
                if not c.open(q, x, lo + 1.4, 1.3): continue
                if r.random() < .6: q.box('metal' if 'metal' in MATS_ else 'plain', x - w / 2, x + w / 2, lo + .9, lo + 2.3, 0, .05, (.42, .44, .46), .3, 'flrtu', dens=6)
                else: window(c, q, x - w / 2, lo + 1.0, w, 1.2, 'win2', 'kit', UP, BF)
        fin(f); al = L >= D; m = min(L, D); roof(c, f[0] if al else f[3], m, e, m / 2 * .5, .45, .1, 'tile', (.095, .066, .050), hip=(m * .5, m * .5), vcol=UP); [gutter(c, q, -.4, q.W + .4, e - .22, .45) for q in f]
    return c
LANDM[1164910163] = LANDM[1164910164] = l_goldc; LANDM[1164910162] = l_stewc

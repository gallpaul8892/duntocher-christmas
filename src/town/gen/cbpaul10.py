# ================================================= Glasgow Road, looked at in street and air pictures: Our Holy Redeemer's, the two red stone buildings, the glass-fronted works, the coloured sheds and the old stone works (exec'd after cbpaul8.py)
def gablet(c, F, x, v, w, rise, mat, col, roofc, dep=3.4, rm='tile', edge=None):
    """a small gable standing up through the eaves, with its own bit of roof running back"""
    W = c.w; G = Frame(W, F.P(x - w / 2, 0, .07)[[0, 2]], F.P(x + w / 2, 0, .07)[[0, 2]], F.P(0, v, 0)[1], .25, mat, col, .4, 6); G.finish(); gable(c, G, rise, mat, col); h = w / 2
    for z in ([G.P(-.2, .18, .28), G.P(h, rise + .36, .28), G.P(h, rise + .36, -dep), G.P(-.2, .18, -dep * .55)], [G.P(h, rise + .36, .28), G.P(w + .2, .18, .28), G.P(w + .2, .18, -dep * .55), G.P(h, rise + .36, -dep)]): W.poly(rm, up_(z), roofc, dirt=.5, dens=5, two=True)
    for a, b in ((-.2, h), (w + .2, h)): W.cyl('trim', G.P(a, .12, .26), G.P(b, rise + .30, .26), .07 * S, .07 * S, edge or (.11, .085, .065), 5, dens=4)
def l_redeem(c):
    """Our Holy Redeemer's: a tall red stone nave whose gable, with its run of lancets between buttresses, stands right on Glasgow Road; an eight-sided baptistery on the right, a low wing on the left, slated aisles down both sides"""
    y = min(q[2] for q in c.b['seg']); W = c.w; c.b = dict(c.b, rc=None); mt = 'rubble'; ST, DR, SL = (.195, .082, .056), (.235, .112, .077), (.085, .086, .086); c.wall = ST; n0, n1 = -4.9, 5.6
    f, _, lo = c.box4(-28.8, 20, n0, n1, 12., mt, ST, dens=(6, 5, 5, 8), y=y); F, Rr, B, Lf = f; e, rs = lo + 12., 8.2; w = Lf.W; m = w / 2
    [W.poly(mt, [z.P(0, e, 0), z.P(z.W, e, 0), z.P(z.W / 2, e + rs, 0)], ST, dirt=.45, dens=8, off=z.off) for z in (Lf, Rr)]; [verge_(c, z, e, rs + .2, DR, .2) for z in (Lf, Rr)]; cross3(c, Lf.P(m, e + rs + .2, -.05), Lf.U[[0, 2]], 1.5, .9, .18, DR, 'plain')
    perp_(c, Lf, m, lo + 7.0, 1.0, 9.4, 1, DR, .88, .2); [perp_(c, Lf, m + d, lo + 7.3, .78, 5.6, 1, DR, .84, .18) for d in (-3.05, -1.75, 1.75, 3.05)]
    for d in (-2.4, 2.4): ring(c, Lf, m + d, lo + 14.1, 0, .42, .05, 'plain', (.030, .038, .046), 14); ring(c, Lf, m + d, lo + 14.1, .42, .62, .12, 'plain', DR, 14, dep=.1)
    [Lf.box('plain', 0, w, lo + v, lo + v + .26, 0, .16, DR, .5, 'flrtu', dens=6) for v in (.5, 6.35)]
    for a, b, h, d in ((-.55, .75, 9.2, 1.15), (-.45, .65, 13.4, .8), (w - .75, w + .55, 9.2, 1.15), (w - .65, w + .45, 13.4, .8), (m - 1.22, m - .68, 9.6, .5), (m + .68, m + 1.22, 9.6, .5)): Lf.box(mt, a, b, 0, lo + h, 0, d, ST, .45, 'flrt', dens=7); Lf.box('plain', a - .06, b + .06, lo + h, lo + h + .26, 0, d + .1, DR, .5, 'flrtu', dens=6)
    for x in (.1, w - .1):                                                     # the stone caps on the corners
        q = [Lf.P(x - .55, 0, .7), Lf.P(x + .55, 0, .7), Lf.P(x + .55, 0, -.4), Lf.P(x - .55, 0, -.4)]; h0 = lo + 13.4; Lf.box(mt, x - .55, x + .55, h0, h0 + 2.5, -.4, .7, ST, .45, 'flrtb', dens=7); Lf.box('plain', x - .65, x + .65, h0 + 2.5, h0 + 2.72, -.5, .8, DR, .5, 'flrtub', dens=6); T = Lf.P(x, h0 + 4.0, .15)
        for i in range(4): a, b = q[i] + Y * (h0 + 2.72) * S, q[(i + 1) % 4] + Y * (h0 + 2.72) * S; W.poly('plain', [a, b, T], DR, dirt=.5, dens=6, two=True)
    for d in (-2.45, 2.45):                                                    # the two doors, pointed, a step up
        perp_(c, Lf, m + d, lo + .55, 1.7, 3.9, 1, DR, .62, .42); Lf.box('wood' if 'wood' in globals().get('MATN', ()) else 'trim', m + d - .8, m + d + .8, lo + .45, lo + 2.9, .03, .07, (.085, .035, .022), .4, 'flrtu', dens=7); Lf.box('trim', m + d - .015, m + d + .015, lo + .45, lo + 2.9, .07, .075, (.03, .015, .01), 0, 'f', dens=5); steps(c, Lf, m + d - 1.1, lo + .35, 2.2, 3, .35)
    for z, k in ((F, 1), (B, 0)):                                              # small windows high up between the aisle roof and the eaves
        for i in range(9): u = z.W - 6.6 - i * 4.9 if 0 else (6.8 + i * 4.9); u = u if k == (1 if dirF(z, c.b['d']) > 0 else 0) and 0 else u; 2 < u < z.W - 2 and perp_(c, z, u, lo + 9.85, .85, 1.5, 1, DR, .7, .16)
    roof(c, F, n1 - n0, e, rs, .15, -.1, 'slate', SL, vcol=DR, fasc=False); [gutter(c, z, 0, z.W, e - .1, .15) for z in (F, B)]; fin(f)
    for a0, a1, t0, t1, out in ((-24.1, 20, n1, 12.7, 0), (-24.1, 6.1, -12.7, n0, 2)):   # the aisles
        g, _, _ = c.box4(a0, a1, t0, t1, 5.0, mt, ST, dens=(7, 5, 7, 6), y=y); G = g[out]; L = G.W; k = max(2, round(L / 4.9)); sp = L / k; dp = t1 - t0
        for i in range(k): perp_(c, G, (i + .5) * sp, lo + 1.5, 1.9, 2.75, 2, DR, .6, .24)
        for i in range(k + 1): u = min(max(i * sp, .35), L - .35); G.box(mt, u - .35, u + .35, 0, lo + 3.9, 0, .8, ST, .45, 'flrt', dens=6); G.box('plain', u - .4, u + .4, lo + 3.9, lo + 4.1, 0, .9, DR, .4, 'flrtu', dens=5)
        G.box('plain', 0, L, lo + .5, lo + .7, 0, .12, DR, .4, 'flrtu', dens=5); W.poly('slate', up_([G.P(-.1, lo + 4.95, .25), G.P(L + .1, lo + 4.95, .25), G.P(L + .1, lo + 9.5, -dp), G.P(-.1, lo + 9.5, -dp)]), SL, dirt=.5, dens=6); gutter(c, G, 0, L, lo + 4.9, .25)
        [W.poly(mt, [G.P(u, lo + 4.95, 0), G.P(u, lo + 4.95, -dp), G.P(u, lo + 9.45, -dp)], ST, dirt=.45, dens=6, two=True) for u in (0, L)]; fin(g)
    # the wing on the left: two floors of small windows under a piended slate roof
    h, _, _ = c.box4(-28.4, -23.4, -10.2, n0, 6.6, mt, ST, dens=(7, 5, 7, 7), y=y); z = h[3]; perp_(c, z, z.W * .30, lo + 1.5, .95, 2.1, 1, DR, .62, .2); perp_(c, z, z.W * .72, lo + 1.5, .95, 2.1, 1, DR, .62, .2); [perp_(c, z, z.W * p, lo + 4.6, .6, 1.3, 1, DR, .72, .14) for p in (.2, .5, .8)]; [perp_(c, h[2], h[2].W * p, lo + 1.6, .8, 2.2, 1, DR, .62, .18) for p in (.3, .7)]; [q.box('plain', 0, q.W, lo + 3.95, lo + 4.15, 0, .1, DR, .4, 'flrtu', dens=5) for q in (z, h[2])]; fin(h)
    roof(c, h[3], 5.0, lo + 6.6, 2.7, .25, .1, 'slate', SL, hip=(2.2, 0), vcol=DR, fasc=False)
    # the baptistery
    P = [c.pt(-28.6 + 3.5 * math.cos(t), 8.5 + 3.5 * math.sin(t)) for t in (np.arange(8) + .5) * math.pi / 4]; H8 = 5.2; g = prism8(c, P, H8, mt, ST, ('felt', (.1, .1, .1)), y, 8); ce = np.array(c.pt(-28.6, 8.5), float); T = np.array([ce[0], y + KH + (H8 + 3.3) * S, ce[1]]); R8 = [np.array([*(ce + (np.array(p) - ce) * 1.09)]) for p in P]; ye = y + KH + (H8 - .05) * S
    for q in g: (q.N[[0, 2]] @ (np.array(c.pt(-60, 20)) - ce) > 0 or q.N[[0, 2]] @ (np.array(c.pt(-40, 40)) - ce) > 0) and perp_(c, q, q.W / 2, lo + 1.9, .75, 2.3, 1, DR, .66, .2); q.box('plain', -.03, q.W + .03, lo + .9, lo + 1.1, 0, .12, DR, .4, 'flrtu', dens=5); q.box('plain', -.03, q.W + .03, lo + H8 - .3, lo + H8 - .05, 0, .16, DR, .4, 'flrtu', dens=5)
    for a, b in zip(R8, R8[1:] + R8[:1]): z = [np.array([a[0], ye, a[1]]), np.array([b[0], ye, b[1]]), T]; W.poly('slate', up_(z), SL, dirt=.5, dens=7, two=True)
    fin(g); cross3(c, T, Lf.U[[0, 2]], 1.1, .6, .08, (.05, .05, .055), 'trim')
    # the sacristy and house behind
    x, _, _ = c.box4(20, 28.8, -9.8, 4.6, 7.4, mt, ST, dens=(6, 6, 6, 6), y=y); [window(c, q, q.W * (i + .5) / n - .55, lo + 1.0 + j * 3.3, 1.1, 1.9, 'wins', 'live', UP) for q, n in ((x[1], 4), (x[0], 2), (x[2], 2)) for i in range(n) for j in (0, 1)]; fin(x); roof(c, x[1], 8.8, lo + 7.4, 3.4, .25, .1, 'slate', SL, hip=(3.6, 3.6), vcol=DR, fasc=False)
    s2, _, _ = c.box4(6.1, 20, -9.8, n0, 4.0, mt, ST, dens=(6, 5, 6, 5), y=y); [window(c, s2[2], u, lo + 1.2, 1.1, 1.8, 'wins', 'live', UP) for u in (2., 6., 10.)]; fin(s2); W.poly('slate', up_([s2[2].P(0, lo + 3.95, .2), s2[2].P(13.9, lo + 3.95, .2), s2[2].P(13.9, lo + 7.0, -4.9), s2[2].P(0, lo + 7.0, -4.9)]), SL, dirt=.5, dens=6)
    fence7(c, [(-30.9, 12.6), (-30.9, 22.5)], .7, .7, 1.35, (.03, .075, .05), (.185, .08, .055)); fence7(c, [(-30.9, -4.6), (-30.9, -14.5), (-24.0, -16.2), (6.0, -16.2)], .6, .75, 1.5, (.03, .075, .05), (.185, .08, .055)); return c
def l_columba(c):
    """St Columba's: a low red stone church with a big slate roof, five narrow lights together between the buttresses"""
    y = min(q[2] for q in c.b['seg']); W = c.w; c.b = dict(c.b, rc=None); mt = 'rubble'; ST, DR, SL = (.195, .078, .055), (.235, .112, .077), (.088, .088, .086); c.wall = ST
    def piece(a0, a1, t0, t1, H, rs, al, wins=5, gab=(1, 1)):
        f, _, lo = c.box4(a0, a1, t0, t1, H, mt, ST, dens=(7, 7, 7, 7), y=y); e = lo + H; lng = (f[0], f[2]) if al == 's' else (f[1], f[3]); ends = (f[1], f[3]) if al == 's' else (f[0], f[2]); dp = (t1 - t0) if al == 's' else (a1 - a0)
        for z in lng:
            k = max(1, round(z.W / 5.2)); sp = z.W / k
            for i in range(k):
                u = (i + .5) * sp
                if c.open(z, u, lo + 2, .5): [perp_(c, z, u + d * .62, lo + 1.3, .42, 1.95 + .35 * (1 - abs(d) / 2), 1, DR, .8, .11) for d in range(-2, 3)]
            for i in range(k + 1): u = min(max(i * sp, .3), z.W - .3); c.open(z, u, lo + 1, .4) and (z.box(mt, u - .3, u + .3, 0, lo + H * .8, 0, .6, ST, .45, 'flrt', dens=6), z.box('plain', u - .35, u + .35, lo + H * .8, lo + H * .8 + .2, 0, .7, DR, .4, 'flrtu', dens=5))
            gutter(c, z, 0, z.W, e - .1, .15)
        for z in ends: W.poly(mt, [z.P(0, e, 0), z.P(z.W, e, 0), z.P(z.W / 2, e + rs, 0)], ST, dirt=.45, dens=7, off=z.off); verge_(c, z, e, rs, DR); c.open(z, z.W / 2, lo + 2, .5) and z.W > 5 and perp_(c, z, z.W / 2, lo + 1.8, min(3.0, z.W * .4), min(H + rs * .35, 5.6), 3, DR)
        [z.box('plain', 0, z.W, lo + .4, lo + .6, 0, .1, DR, .4, 'flrtu', dens=5) for z in f]; roof(c, lng[0], dp, e, rs, .15, -.1, 'slate', SL, vcol=DR, fasc=False); fin(f); return f, lo
    piece(-14.7, 14.8, 3.9, 12.4, 4.2, 5.6, 's'); f, lo = piece(-6.7, 1.5, 12.4, 15.8, 3.0, 3.2, 't'); piece(-14.3, 14.0, -15.8, -5.3, 4.0, 4.6, 's'); piece(-4.9, 1.4, -5.3, 3.9, 3.4, 3.0, 't'); return c
def l_tgb(c):
    """the old red sandstone office on Glasgow Road: two tall storeys, windows in stone frames in pairs and singles, round-headed stone gablets with ball finials over every second bay, a flat-topped bay with the door at the right"""
    W = c.w; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); RS, DR, SL = (.265, .122, .084), (.315, .155, .110), (.088, .088, .092); H_ = 8.0; f, _, lo = c.box4(-17.1, 17.1, -5.4, 9.3, H_, 'ashlar', RS, dens=(6, 5, 6, 8), y=y); F = max(f, key=lambda q: dirF(q, (-.66, .75))); L = F.W; e = lo + H_
    def lights(q, u, v, h, n, ww=1.05):
        w = n * ww + (n - 1) * .22; a = u - w / 2; [window(c, q, a + i * (ww + .22), v, ww, h, 'wins', 'live', UP, RS) for i in range(n)]; q.box('ashlar', a - .24, a + w + .24, v + h, v + h + .26, 0, .12, DR, .4, 'flrtu', dens=7); q.box('ashlar', a - .26, a + w + .26, v - .2, v, 0, .15, DR, .4, 'flrtu', dens=7); [q.box('ashlar', p, p + .22, v, v + h, 0, .07, DR, .4, 'flr', dens=7) for p in [a - .22 + i * (ww + .22) for i in range(n + 1)]]
    B_ = [(L * .135, 2), (L * .385, 1), (L * .625, 2)]                          # left to right
    for u, n in B_: lights(F, u, lo + 1.05, 2.25, n); lights(F, u, lo + 5.0, 2.15, n); F.box('ashlar', u - .9, u + .9, lo + 4.55, lo + 4.72, 0, .05, DR, .3, 'flrtu', dens=6)
    x = L * .88; F.box('ashlar', x - 1.75, L + .25, 0, lo + 4.9, 0, .45, RS, .4, 'flrt', dens=7); lights(F, x, lo + 5.1, 1.95, 1, 1.25); G = Frame(W, F.P(x - 1.75, 0, .45)[[0, 2]], F.P(L + .25, 0, .45)[[0, 2]], F.P(0, 0, 0)[1], .01, 'ashlar', RS); G.lo = lo; G.box('ashlar', -.08, G.W + .08, lo + 4.55, lo + 4.95, 0, .16, DR, .4, 'flrtu', dens=7)
    G.box('trim', .75, 2.45, lo + .1, lo + 3.1, 0, .05, (.60, .60, .58), .1, 'flrtu', dens=7); G.box('trim', .70, 2.50, lo + 3.2, lo + 3.75, 0, .08, (.030, .045, .30), .1, 'flrtu', dens=7); let8(c, G, 'TG BAKER (SOUND) LTD', LS, 1.6, lo + 3.48, .16, .08, (.6, .6, .6), maxw=1.6, thick=.01)
    F.box('trim', B_[0][0] - 1.0, B_[0][0] + 1.1, lo + 4.42, lo + 4.85, .05, .10, (.030, .06, .32), .1, 'flrtu', dens=7)
    for q in f:
        q.box('ashlar', -.06, q.W + .06, lo + 4.15, lo + 4.42, 0, .14, DR, .4, 'flrtu', dens=6); q.box('ashlar', -.14, q.W + .14, e - .38, e, 0, .30, DR, .4, 'flrtu', dens=6); plinth([q], lo, .6, (.20, .085, .05))
        if q is not F: k = max(1, round(q.W / 4.2)); [lights(q, q.W * (i + .5) / k, lo + 1.1 + j * 3.95, 2.1, 1) for i in range(k) for j in (0, 1) if c.open(q, q.W * (i + .5) / k, lo + 2)]
    fin(f); S_ = max(f, key=lambda q: (q.W, dirF(q, c.b['d']))); roof(c, S_, 14.7, e, 4.2, .3, .1, 'slate', SL, hip=(6.0, 6.0), fasc=False)
    for u in (B_[0][0], B_[2][0]):                                             # the gablets
        w = 2.9; q = Frame(W, F.P(u - w / 2, 0, .10)[[0, 2]], F.P(u + w / 2, 0, .10)[[0, 2]], F.P(0, e - .02, 0)[1], .55, 'ashlar', RS, .4, 8); q.finish(); A = [(w / 2 + w * .40 * math.cos(t), .55 + w * .44 * math.sin(t)) for t in np.linspace(0, math.pi, 13)]; W.poly('ashlar', [q.P(*a, 0) for a in A], RS, dirt=.4, dens=8); W.poly('ashlar', [q.P(*a, -.45) for a in A][::-1], RS, dirt=.4, dens=6)
        [W.poly('ashlar', [q.P(*a, .10), q.P(*b, .10), q.P(*b, -.45), q.P(*a, -.45)], DR, dens=6, two=True) for a, b in zip(A, A[1:])]; q.box('ashlar', -.14, w + .14, .48, .66, -.45, .12, DR, .4, 'flrtub', dens=6); T = (w / 2, .55 + w * .44); W.cyl('ashlar', q.P(*T, -.15), q.P(T[0], T[1] + .35, -.15), .10 * S, .14 * S, DR, 8, dens=5); W.cyl('ashlar', q.P(T[0], T[1] + .35, -.15), q.P(T[0], T[1] + .85, -.15), .17 * S, .03 * S, DR, 8, dens=5)
    k, _, l2 = c.box4(-11.6, -.4, -9.2, -5.4, 4.0, 'brick', (.26, .11, .07), y=y); [window(c, k[2], u, l2 + 1.2, 1.1, 1.3, 'win2', 'kit', UP) for u in (2., 6.)]; fin(k); flat(c, k, l2 + 3.8, .25); return c
def l_glflats(c):
    """the flats set back from Glasgow Road: two floors of cream block under a dark slate-hung one, wide windows in maroon frames, a pair of little gables over the stairs"""
    W = c.w; r = c.r; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); BF, TP, RT, MR, lo = (.40, .315, .225), (.060, .060, .066), (.095, .083, .074), (.105, .022, .020), 1.1; RD_ = (-.62, .78)
    for a0, a1, t0, t1 in wings(c):
        f, _, lo = c.box4(a0, a1, t0, t1, 8.3, 'pblock', BF, dens=(6, 6, 6, 6), y=y); F, Rr, B, Lf = f; c.wall = BF; al = (a1 - a0) >= (t1 - t0)
        for G in f:
            G.zone(0, lo + 5.65, G.W, lo + 8.3, 'dash', TP); G.box('plain', -.03, G.W + .03, lo + 5.56, lo + 5.74, 0, .08, (.30, .235, .165), .4, 'flrtu', dens=5); G.box('plain', -.02, G.W + .02, lo + 2.72, lo + 2.86, 0, .04, (.34, .265, .185), .4, 'flrtu', dens=5); G.zone(0, 0, G.W, lo + .5, 'plain', (.20, .15, .11)); n = max(1, round(G.W / 3.9)); rd = dirF(G, RD_) > .8 and G.W > 12
            for k in range(n):
                x = G.W * (k + .5) / n; dr = rd and k % 4 == 1
                for s_ in range(3):
                    v = lo + .9 + 2.72 * s_; wd = 2.5 if k % 2 == 0 else 1.25
                    if dr and s_ == 0: c.open(G, x, v, .8) and (slabdoor(c, G, x - .55, lo + .12, 1.1, 2.15, (.05, .045, .045), 1, .5, 1), G.box('trim', x - .85, x + .85, lo + 2.35, lo + 2.5, 0, .7, MR, .2, 'flrtu', dens=6)); continue
                    c.open(G, x, v + .5, wd / 2) and window(c, G, x - wd / 2, v, wd, 1.3, 'win3' if wd > 2 else 'win2', r.choice(['live', 'bed', 'kit']), MR, TP if s_ == 2 else BF)
            if rd: [gablet(c, G, G.W * (k + .5) / n, lo + 8.05, 2.9, 1.15, 'dash', TP, RT, 3.2) for k in range(1, n, 4)]
        fin(f); D_ = Rr.W if al else F.W; G = F if al else Lf; roof(c, G, D_, lo + 8.3, D_ * .25, .5, .1, 'tile', RT, hip=(D_ * .45, D_ * .45), vcol=(.11, .085, .065), fasc=True)
    return c
def sty_redblk(c):
    """the three-storey flats in red stone-faced block: brown sashes, slim square bays running the full height, a dark oversailing eaves"""
    r = c.r; RS, DK = (.365, .175, .125), (.055, .035, .030)
    def face(c, F, lo, top, outer, main):
        W_ = F.W
        if W_ < 2: return
        n = 3 if top - lo > 6.5 else max(1, round((top - lo) / 2.8)); fh = (top - lo) / n; k = max(1, round(W_ / 3.1)); sp = W_ / k; F.box('trim', -.05, W_ + .05, top - .14, top + .06, 0, .45, DK, .2, 'flrtu', dens=5); F.box('pblock', -.02, W_ + .02, lo + fh - .12, lo + fh + .08, 0, .07, (.24, .10, .068), .4, 'flrtu', dens=6)
        for i in range(k):
            u = (i + .5) * sp
            if not c.open(F, u, lo + 1, .6): continue
            if W_ > 12 and i % 4 == 1:
                F.box('pblock', u - 1.25, u + 1.25, 0, top - .12, 0, .55, RS, .4, 'lr', dens=7); G = Frame(c.w, F.P(u - 1.25, 0, .55)[[0, 2]], F.P(u + 1.25, 0, .55)[[0, 2]], F.P(0, 0, 0)[1], top - .1, 'pblock', RS, .4, 7); G.lo = lo; [window(c, G, .2 + d, lo + j * fh + .85, .95, 1.45, 'wins', 'live', DK, RS) for j in range(n) for d in (0, 1.15)]; G.finish(); continue
            for j in range(n): window(c, F, u - .5, lo + j * fh + .85, 1.0, 1.45, 'wins', r.choice(['live', 'bed', 'kit']), DK, RS)
        [pipe(c, F, x, lo, top - .2) for x in np.arange(sp * 2, W_ - 1, sp * 4)]
    return dict(mat='pblock', col=V(RS, r, .03), face=face, par=.1, cope=DK, vc=DK, roof=lambda c, h, t, a: ('slate', (.060, .057, .056)) if t else ('felt', (.08, .08, .085)))
def l_roxb(c):
    """the white two-storey front with the blue boards, a deep frame round a wall of glass"""
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); WT, BL_, GR = (.62, .62, .60), (.025, .14, .42), (.40, .41, .42); H = 6.6; f, y, lo = c.box4(a0, a1, t0, t1, H, 'harl', GR, dens=(8, 5, 4, 5)); F = max(f, key=lambda q: dirF(q, (-.67, .74))); L = F.W; F.zone(0, 0, L, lo + H, 'plain', WT); g = lo + .1
    [F.box('plain', a, b, v0, v1, 0, .45, WT, .2, 'flrtu', dens=6) for a, b, v0, v1 in ((0, .55, 0, lo + H), (L - .55, L, 0, lo + H), (0, L, lo + H - .75, lo + H))]; glaze(c, F, .75, lo + 2.75, L - 1.5, 3.0, 8, 'ioff', .5, WT, .12, lc=COOL); F.box('trim', .6, L - .6, lo + 3.55, lo + 4.25, .0, .14, BL_, .1, 'flrtu', dens=7); let8(c, F, 'ROXBURGH', LS, L * .30, lo + 3.72, .44, .14, WT, maxw=L * .36)
    F.box('trim', -.1, L * .58, lo + 2.45, lo + 2.72, 0, 1.0, BL_, .2, 'flrtu', dens=6); glaze(c, F, L * .16, g, 1.7, 2.2, 2, 'ioff', .5, WT, .4, door=0, lc=WRM); [F.box('trim', a, b, g + v0, g + v1, 0, .05, cl, .2, 'flrtu', dens=6) for a, b, v0, v1, cl in ((L * .38, L * .55, 0, 2.2, (.04, .22, .52)), (L * .60, L - .7, .05, .85, (.04, .22, .52)), (.7, L * .12, .6, 1.8, (.04, .22, .52)))]
    for q in f:
        if q is not F and q.W > 6: [window(c, q, u, lo + 3.6, 1.2, 1.2, 'win2', 'kit', UP) for u in np.arange(2.5, q.W - 2, 3.8) if c.open(q, u + .6, lo + 4)]
    fin(f); flat(c, f, lo + H - .25, .28, (.30, .30, .30)); return c
def l_fieldco(c):
    """the works whose whole front is a grid of blue-grey glass under a curved green edge, a long pale blue shed behind"""
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); r = c.r; WT, TL = (.56, .575, .57), (.030, .125, .115); H, UPH = 6.3, 1.5; f, y, lo = c.box4(a0, a1, t0, t1, H, 'metal', (.36, .40, .42), dens=(5, 8, 5, 5)); F = max(f, key=lambda q: dirF(q, (.66, -.75))); L = F.W; F.zone(0, 0, L, lo + H, 'trim', WT); k = 19; sp = (L - .8) / k; arc = lambda u: H + UPH * math.sin(math.pi * min(1, max(0, u / L)))
    W.poly('trim', [F.P(u, lo + arc(u), 0) for u in np.linspace(0, L, 17)], WT, dirt=.2, dens=6) if 0 else [W.poly('trim', [F.P(a, lo + H, 0), F.P(b, lo + H, 0), F.P(b, lo + arc(b), 0), F.P(a, lo + arc(a), 0)], WT, dirt=.2, dens=6) for a, b in zip(np.linspace(0, L, 17), np.linspace(0, L, 17)[1:])]
    for i in range(k):
        u = .4 + i * sp
        for j in range(8):
            v = .25 + j * .98; tp = min(v + .92, arc(u + sp / 2) - .25)
            if tp - v < .3: continue
            cl = r.choice([(.050, .070, .085), (.060, .085, .100), (.045, .060, .070), (.075, .100, .115), (.040, .050, .056)]); F.box('trim', u + .04, u + sp - .04, lo + v, lo + tp, 0, .012, cl, .1, 'f', dens=5, occ=False)
            if j in (1, 4) and i % 3 == 1: [F.box('trim', a, b, v0, v1, .012, .05, (.62, .63, .62), .1, 'flrtu', dens=5) for a, b, v0, v1 in ((u + .04, u + .12, lo + v, lo + tp), (u + sp - .12, u + sp - .04, lo + v, lo + tp), (u + .04, u + sp - .04, lo + v, lo + v + .08), (u + .04, u + sp - .04, lo + tp - .08, lo + tp))]
    U_ = np.linspace(-.35, L + .35, 15); dp = [q for q in f if abs(dirF(q, (.66, -.75))) < .3][0].W
    for a, b in zip(U_, U_[1:]): va, vb = lo + arc(a) + .05, lo + arc(b) + .05; W.poly('metal', up_([F.P(a, va, .5), F.P(b, vb, .5), F.P(b, vb, -dp), F.P(a, va, -dp)]), (.20, .36, .44), dirt=.4, dens=5, two=True); W.poly('metal', [F.P(a, va - .42, .5), F.P(b, vb - .42, .5), F.P(b, vb, .5), F.P(a, va, .5)], TL, dirt=.2, dens=6, two=True)
    for q in f:
        if q is not F and q.W > 30: q.zone(0, 0, q.W, lo + 2.2, 'brick', (.20, .085, .06)); [shutterb(c, q, u, lo, 3.6, 3.6, (.30, .34, .37)) for u in (q.W * .35, q.W * .7)]
    fin(f); return c
def l_haven(c):
    """a long works in brown ribbed sheet over red brick, slots of window under the sheet and a white board"""
    a0, a1, t0, t1 = bbox(c); W = c.w; c.b = dict(c.b, rc=None); BN, BR, WT = (.040, .030, .026), (.185, .072, .048), (.64, .64, .62); H = 6.4; f, y, lo = c.box4(a0, a1, t0, t1, H, 'vclad', BN, dens=(6, 6, 5, 5))
    for q in f: q.zone(0, 0, q.W, lo + 2.3, 'brick', BR); q.box('trim', -.05, q.W + .05, lo + 2.25, lo + 2.36, 0, .09, BN, .2, 'flrtu', dens=5); q.box('trim', -.05, q.W + .05, lo + H - .1, lo + H + .08, -.2, .08, (.11, .09, .08), .2, 'flrtu', dens=5); [window(c, q, u, lo + 1.35, 1.5, .8, 'win2', 'kit', (.05, .045, .04)) for u in np.arange(1.6, q.W - 2, 3.1) if c.open(q, u + .7, lo + 1)]
    F = max(f, key=lambda q: dirF(q, (.68, -.73))); L = F.W; board8(c, F, L * .62, L * .62 + 6.0, lo + 3.5, lo + 5.2, WT, (('Haven', LS, .5, .42, .95, (.10, .11, .12), dict(bold=0, max=.6)), ('A great place to work and learn', LS, .5, .10, .24, (.25, .26, .27), dict(bold=0, max=.9, thick=.01))), .14) if 0 else board8(c, F, L * .62, L * .62 + 6.0, lo + 3.5, lo + 5.2, WT, (('Haven', LS, .5, .34, .95, (.10, .11, .12), dict(bold=0, max=.6)),), .14); slabdoor(c, F, L * .66, lo + .05, 2.6, 2.15, (.025, .060, .045), 2, .2, 0); fin(f); flat(c, f, lo + H - .2, .2, (.42, .42, .41)); return c
def shedsty(col, band, sign=None, face_=(-.67, .74), pale=(.50, .49, .44)):
    def st(c):
        def face(c, F, lo, top, outer, main):
            L = F.W
            if L < 2: return
            [F.box('vclad', u - .03, u + .03, lo, top, 0, .04, tuple(.8 * v for v in col), .3, 'flr', dens=5, occ=False) for u in np.arange(1.2, L, 1.2)]; fr = dirF(F, face_) > .8 and outer
            if fr and L > 20:
                F.box('trim', 0, L * .30, top - 1.25, top + .55, 0, .9, pale, .3, 'flrtub', dens=6)
                if sign: board8(c, F, L * .58, L * .84, top - 1.55, top - .15, (.016, .018, .018), ((sign[0], LS, .5, .48, .62, (.60, .60, .58), dict(max=.94)), (sign[1], LS, .5, .16, .24, (.60, .60, .58), dict(max=.86, thick=.012))), .14)
            elif outer and L > 8: [shutterb(c, F, u, lo, 3.4, 3.3, (.30, .31, .32)) for u in np.arange(3, L - 4, 8.5) if c.open(F, u + 1.7, lo + 1)]
        return dict(mat='vclad', col=col, face=face, par=.25, cope=band, vc=band, roof=lambda c, h, t, a: ('felt', (.30, .30, .29)))
    return st
def l_stoneworks(c):
    """the old works: two long halls of grey-brown stone side by side, round-headed windows in white frames, gables to Glasgow Road, slate roofs, a low link behind"""
    W = c.w; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); ST, DR, SL, WT = (.235, .200, .145), (.300, .262, .195), (.070, .070, .074), (.62, .62, .60); mt = 'rubble2' if 1 else 'rubble'; c.wall = ST
    def rhead(q, u, v, w, h, use='kit'):
        """a round-headed window: dark glass, a white frame with bars, a ring of dressed stone"""
        R = w / 2; vs = v + h - R; A = [(u + R * math.cos(t), vs + R * math.sin(t)) for t in np.linspace(0, math.pi, 13)]; W.poly('plain', [q.P(u - R, v, .03), q.P(u + R, v, .03)] + [q.P(*a, .03) for a in A], (.045, .055, .062), dirt=.05, dens=8); ring(c, q, u, vs, R, R + .26, .09, 'plain', DR, 16, 0, math.pi, dep=.09); ring(c, q, u, vs, R - .09, R, .07, 'trim', WT, 16, 0, math.pi); [q.box('plain', a, b, v, vs, 0, .09, DR, .4, 'flr', dens=7) for a, b in ((u - R - .26, u - R), (u + R, u + R + .26))]; q.box('plain', u - R - .3, u + R + .3, v - .2, v, 0, .14, DR, .4, 'flrtu', dens=6)
        [q.box('trim', a, b, v, vs, .03, .07, WT, .1, 'flr', dens=6) for a, b in ((u - R, u - R + .09), (u + R - .09, u + R), (u - .04, u + .04))]; q.box('trim', u - .04, u + .04, vs, vs + R - .05, .03, .07, WT, .1, 'flr', dens=5); [q.box('trim', u - R, u + R, x - .035, x + .035, .03, .07, WT, .1, 'ftu', dens=5) for x in (v + (vs - v) * .5, vs)]
    for a0, a1 in ((2.1, 18.4), (-18.1, -6.0)):
        f, _, lo = c.box4(a0, a1, -7.5, 17.1, 5.3, mt, ST, dens=(6, 6, 5, 6), y=y); F, Rr, B, Lf = f; w = a1 - a0; rs = w * .31
        for q in (Rr, Lf): k = 5; [rhead(q, q.W * (i + .5) / k, lo + 1.2, 1.9, 3.1) for i in range(k) if c.open(q, q.W * (i + .5) / k, lo + 2)]; q.box('plain', -.03, q.W + .03, lo + 5.0, lo + 5.3, 0, .16, DR, .4, 'flrtu', dens=6)
        [W.poly(mt, [z.P(0, lo + 5.3, 0), z.P(z.W, lo + 5.3, 0), z.P(z.W / 2, lo + 5.3 + rs, 0)], ST, dirt=.45, dens=7, off=z.off) for z in (F, B)]; [verge_(c, z, lo + 5.3, rs, DR, .14) for z in (F, B)]; m = F.W / 2; shutterb(c, F, m - 2., lo, 4., 4.0, (.10, .10, .105)); ring(c, F, m, lo + 6.6, 0, .6, .03, 'plain', (.045, .055, .062), 14); ring(c, F, m, lo + 6.6, .6, .85, .09, 'plain', DR, 14, dep=.09); [rhead(F, x, lo + 1.3, 1.5, 2.7) for x in (F.W * .16, F.W * .84)]
        roof(c, Lf, w, lo + 5.3, rs, .2, -.1, 'slate', SL, vcol=DR, fasc=False); [gutter(c, z, 0, z.W, lo + 5.2, .2) for z in (Rr, Lf)]; fin(f)
    g, _, lo = c.box4(-20.5, 20.4, -17.2, -7.5, 4.4, 'brick', (.22, .09, .065), dens=(5, 4, 5, 4), y=y); [window(c, g[2], u, lo + 1.5, 1.8, 1.2, 'win3', 'kit', UP) for u in np.arange(3, 38, 5.)]; fin(g); flat(c, g, lo + 4.2, .25); return c
LANDM[85257556] = l_redeem; LANDM[85257436] = l_columba; LANDM[508429032] = l_tgb; LANDM[1150044449] = l_roxb; LANDM[187952720] = l_fieldco; LANDM[187952697] = l_haven; LANDM[1377242583] = l_stoneworks
for _i in (895577052, 895577053): LANDM[_i] = l_glflats
LANDM[187952685] = _sty8(sty_redblk)
def l_redfl(c): _sty8(sty_redblk)(c); fence7(c, [(-15, 9.2), (15, 9.2)], .38, .95, 0, (.40, .050, .045), (.215, .075, .050)); return c
LANDM[187952689] = l_redfl
LANDM[508715228] = _sty8(shedsty((.055, .135, .300), (.10, .17, .30), ('REFLECTION CAR CARE', 'Detailing  •  Valeting  •  Bodywork'))); LANDM[508715224] = _sty8(shedsty((.46, .395, .215), (.10, .085, .07)))

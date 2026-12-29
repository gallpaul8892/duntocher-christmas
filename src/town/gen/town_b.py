# ================================================= buildings the maps and the photographs from the air added: garages and outbuildings, lock-ups, barns, the shops on Beeches Road, Skypoint, the new campus
def k_shed(c, a0, a1, t0, t1, m):
    """anything from a garden shed to a double garage"""
    r = c.r; L, D_ = a1 - a0, t1 - t0; A = L * D_
    if A < 11.5 or min(L, D_) < 2.15:                                      # a wooden shed under felt
        h = 1.95; col = V(r.choice([(.20, .11, .06), (.145, .09, .055), (.11, .15, .11), (.21, .20, .18), (.25, .155, .085)]), r); f, y, lo = c.box4(a0, a1, t0, t1, h, 'clad', col, dens=(6, 5, 4, 5)); F = f[0]
        if F.W > 1.4: door(c, F, F.W * (.5 if F.W < 2.2 else .3) - .4, lo + .1, .8, 1.75, tuple(x * .8 for x in col), 5, light=False)
        if F.W > 2.4: window(c, F, F.W * .72 - .4, lo + .95, .8, .7, 'win1', 'bath', tuple(x * .9 for x in col))
        fin(f); pitched(c, f, lo + h, min(L, D_) * .24, 'felt', (.075, .078, .075), .12, 's' if L > D_ else 't', vcol=tuple(x * .9 for x in col), fasc=False); return
    big = A > 34; H_ = 2.45 if not big else 2.65; mat, col = r.choice([('brick', (.33, .17, .11)), ('dash', WHT_), ('dash', (.48, .44, .38)), ('dash', (.56, .53, .47)), ('harl', (.60, .58, .53)), ('brick', (.27, .15, .105))]); f, y, lo = c.box4(a0, a1, t0, t1, H_, mat, V(col, r), dens=(7, 4, 4, 4)); F = f[0]; dc = r.choice([UP, UP, (.16, .17, .18), (.06, .10, .07), (.17, .08, .04), (.10, .13, .20)])
    if F.W > 5.6: [door(c, F, F.W * x - 1.1, lo + .02, 2.2, 1.98, dc, 6 + (r.random() < .3), False) for x in (.28, .74)] if r.random() < .5 else door(c, F, F.W / 2 - 2.0, lo + .02, 4.0, 2.05, dc, 6, False)
    elif F.W > 3.9: x = r.choice([.36, .62]); door(c, F, F.W * x - 1.1, lo + .02, 2.2, 1.98, dc, 6 + (r.random() < .3), False)
    elif F.W > 2.45: door(c, F, F.W / 2 - 1.1, lo + .02, 2.2, 1.98, dc, 6 + (r.random() < .3), False)
    elif F.W > 1.3: door(c, F, F.W / 2 - .4, lo + .1, .8, 1.95, r.choice([(.10, .06, .035), UP]), 5, light=False)
    q = r.choice([f[1], f[3]])                                             # a side door or a window
    if q.W > 3.4: door(c, q, q.W * .72, lo + .08, .8, 1.95, dc, 5, light=False) if r.random() < .5 else window(c, q, q.W * .5 - .5, lo + 1.15, 1.0, .75, 'win1', 'kit')
    if big and f[2].W > 3: window(c, f[2], f[2].W / 2 - .7, lo + 1.0, 1.4, 1.0, 'win2', 'kit')
    fin(f); rc = c.b.get('rc'); pit = r.random() < (.38 if not big else .55)
    if pit: pitched(c, f, lo + H_, min(L, D_) * .24, 'tile', V(rc or r.choice([TBR, TGR, TRD]), r), .2, 't' if F.W < f[1].W else 's')
    else:
        P = F.P; v = lo + H_; c.w.poly('felt', [P(-.12, v + .05, .12), P(L + .12, v + .05, .12), P(L + .12, v + .05, -D_ - .12), P(-.12, v + .05, -D_ - .12)], (.07, .07, .07), dens=4); [z.box('trim', -.12, z.W + .12, v - .16, v + .08, 0, .12, r.choice([UP, (.05, .05, .05)]) if i == 0 else UP, .3, 'fu', dens=4) for i, z in enumerate(f)]
def k_lockup(c, a0, a1, t0, t1, m):
    """a row of lock-up garages under one shallow metal roof"""
    r = c.r; f, y, lo = c.box4(a0, a1, t0, t1, 2.5, 'dash', V((.42, .40, .36), r), dens=(6, 4, 4, 4)); F = f[0]; n = max(1, int(F.W / 2.75)); w = F.W / n; dc = [(.045, .10, .075), (.10, .13, .20), UP, (.17, .08, .04), (.30, .31, .32)]; b = r.choice(dc)
    for i in range(n): door(c, F, w * (i + .5) - 1.08, lo + .02, 2.16, 2.0, b if r.random() < .7 else r.choice(dc), 6 + (r.random() < .3), False)
    fin(f); over(c, f, lo + 2.5, .18, .14, (.10, .105, .11), (.115, .118, .12) if r.random() < .6 else (.36, .365, .37))
def k_barn(c, a0, a1, t0, t1, m):
    f, y, lo = c.box4(a0, a1, t0, t1, 3.6, 'clad', V((.16, .20, .17), c.r), dens=(3, 3, 3, 3)); [q.zone(0, 0, q.W, lo + 1.1, 'dash', (.30, .29, .27)) for q in f]; al = 's' if f[0].W > f[1].W else 't'; g = f[1] if al == 's' else f[0]; g.W > 4 and shutterb(c, g, g.W / 2 - 1.8, lo + .1, 3.6, 3.1, (.20, .21, .21)); fin(f); pitched(c, f, lo + 3.6, min(f[0].W, f[1].W) * .17, 'metal', (.27, .28, .28), .3, al)
def k_pavil(c, a0, a1, t0, t1, m):
    """the football pavilion in Friendship Park: long, low, shuttered, a pale ribbed roof"""
    r = c.r; f, y, lo = c.box4(a0, a1, t0, t1, 2.9, 'brick', (.36, .22, .145)); plinth(f, lo); s_ = [q for q in f if q.W > 12]
    for q in s_:
        n = max(3, int(q.W / 3.2)); [door(c, q, q.W * (i + .5) / n - .5, lo + .1, 1.0, 2.1, (.05, .12, .07), 5, light=False) if i % 3 == 1 else shutterb(c, q, q.W * (i + .5) / n - .7, lo + 1.35, 1.4, .8, (.30, .31, .32)) for i in range(n)]
    fin(f); pitched(c, f, lo + 2.9, min(f[0].W, f[1].W) * .13, 'metal', (.41, .42, .41), .45, 's' if f[0].W > f[1].W else 't', vcol=(.05, .12, .07)); [lantern(c, q, q.W * .5, lo + 2.45) for q in s_]
def k_longhall(c, a0, a1, t0, t1, m):
    """the hall in Dunn Street: one long storey, pale harling, a flat porch towards the street"""
    r = c.r; L = a1 - a0; f, y, lo = c.box4(a0, a1, t0, t1, 3.3, 'harl', (.62, .60, .54)); F, Rr, B, Lf = f; plinth(f, lo, .45, (.23, .15, .11)); n = 11
    for q in (F, B): [window(c, q, q.W * (i + .5) / n - .95, lo + .95, 1.9, 1.5, 'win3', 'kit', UP) for i in range(n) if not (q is F and i == 6)]
    [window(c, q, q.W / 2 - .7, lo + 1.0, 1.4, 1.4, 'win2', 'kit', UP) for q in (Rr, Lf)]; fin(f); pitched(c, f, lo + 3.3, f[1].W * .30, 'tile', tuple(c.b['rc'] or TBR), .35)
    x = a0 + L * 6.5 / n; g, y, lo = c.box4(x - 2.6, x + 2.6, t1, t1 + 3.0, 2.8, 'brick', (.30, .165, .11), y=y); door(c, g[0], 1.7, lo + .1, 1.8, 2.15, (.05, .10, .22), 4); [window(c, q, q.W / 2 - .5, lo + .9, 1.0, 1.2, 'win1', 'stair', UP) for q in (g[1], g[3])]; fin(g); flat(c, g, lo + 2.55, .25); lantern(c, g[0], 1.2, lo + 2.2)
def k_flathall(c, a0, a1, t0, t1, m):
    """the flat-roofed hall on Lennox Drive"""
    A = (a1 - a0) * (t1 - t0); h = 3.6 if A > 150 else 2.9; f, y, lo = c.box4(a0, a1, t0, t1, h, 'brick' if A > 150 else 'harl', (.40, .30, .21) if A > 150 else (.66, .65, .61)); plinth(f, lo); fr = (.62, .63, .62)
    for q in f:
        n = max(1, int(q.W / 3.4)); [window(c, q, q.W * (i + .5) / n - 1.1, lo + 1.0, 2.2, 1.6, 'win3', 'kit', fr) for i in range(n) if not (m and q is f[0] and i == n // 2)]
        if m and q is f[0]: x = q.W * (n // 2 + .5) / n; door(c, q, x - .85, lo + .1, 1.7, 2.2, (.05, .11, .20), 4); canopy(c, q, x, lo + 2.5, 3, 1.3, (.10, .11, .12), True, 'metal'); lantern(c, q, x + 1.3, lo + 2.2)
    flat(c, f, lo + h - .3, .3); fin(f)
def k_point4(c, a0, a1, t0, t1, m):
    """the four-storey blocks on Stark Avenue: a cross of wings under dark tiles"""
    r = c.r; fh = 2.62; n = 4; H_ = n * fh + .2; col = V((.50, .47, .41), random.Random(3), .02); f, y, lo = c.box4(a0, a1, t0, t1, H_, 'dash', col, dens=(7, 6, 6, 6)); [q.zone(0, 0, q.W, lo + .5, 'plain', (.25, .24, .23)) for q in f]
    for q in f:
        k = 1 if q.W < 6 else 2 if q.W < 11 else 3
        for i in range(k):
            x = q.W * (i + .5) / k
            for j in range(n):
                if m and q is f[0] and i == k // 2 and j == 0: door(c, q, x - .75, lo + .12, 1.5, 2.15, (.05, .09, .14), 4); canopy(c, q, x, lo + 2.4, 2.4, .9, (.12, .12, .13), False, 'metal'); continue
                window(c, q, x - (1.0 if j or 1 else .6), lo + .85 + j * fh, 2.0 if q.W > 3 else 1.1, 1.3, 'win4' if q.W > 3 else 'win2', 'live' if (i + j) % 2 else 'bed')
    fin(f); L, D_ = a1 - a0, t1 - t0; pitched(c, f, lo + H_, min(L, D_) / 2 * .62, 'tile', tuple(c.b['rc'] or TGR), .3, 's' if L >= D_ else 't'); [pipe(c, q, .25, lo, lo + H_ - .2) for q in f[:2]]
def s_kiosk(c):
    """the little pyramid-roofed shop beside Stevie's"""
    f, y, lo = c.box4(*c.R[0], 3.0, 'brick', (.31, .17, .115)); F = f[0]; plinth(f, lo); parade(c, F, .3, F.W - .3, lo, [('gtake', (.10, .10, .11), 'icafe', .6, UP, 0)], 2.2, .62); q = f[3]; window(c, q, q.W / 2 - .8, lo + 1, 1.6, 1.3, 'win2', 'kit'); door(c, f[2], 1.2, lo + .1); fin(f); P = F.P; o = .4; e = lo + 3.0; L, D_ = F.W, f[1].W; ap = P(L / 2, e + min(L, D_) * .34, -D_ / 2)
    for q in f: c.w.poly('tile', [q.P(-o, e - .1, o), q.P(q.W + o, e - .1, o), ap], (.135, .083, .064), dirt=.4, dens=6); gutter(c, q, -o, q.W + o, e - .1, o)
def s_stevie(c):
    """the supermarket on Beeches Road: a low flat-roofed box, dark fascia, the shopfront on the gable to the street"""
    R = c.R[0]; f, y, lo = c.box4(*R, 3.9, 'brick', (.30, .185, .13)); to = np.array([0., 1.]); F = max(f, key=lambda q: q.N[[0, 2]] @ to); plinth(f, lo); g = lo + .12; w = min(F.W - 1.6, 10); u = F.W / 2 - w / 2
    glaze(c, F, u, g, w, 2.6, max(4, int(w / 1.5)), 'imkt', .8, (.5, .51, .52), door=2, span=3); [q.box('trim', -.1, q.W + .1, lo + 2.95, lo + 3.75, 0, .14, (.030, .055, .14), .25, 'flrtu', dens=6) for q in f if q is F or q.N[0] < -.5]; signfit(c, F, 'dalstev', F.W / 2 - 3.6, lo + 2.98, 7.2, .74, .16, .9)
    for q in f:
        if q is F: continue
        n = max(2, int(q.W / 5)); [shutterb(c, q, q.W * (i + .5) / n - .8, lo + 1.5, 1.6, 1.0, (.36, .37, .38)) if i % 2 else window(c, q, q.W * (i + .5) / n - .7, lo + 1.5, 1.4, 1.0, 'win2', 'stair', (.5, .51, .52)) for i in range(n)]
    flat(c, f, lo + 3.6, .3, (.10, .105, .115), (.075, .078, .085)); fin(f); lights(c, F, .2, F.W - .2, lo + 2.95, .16); lantern(c, F, .5, lo + 2.5)
SKB, SKW, SKF = (.36, .235, .155), (.62, .61, .57), (.50, .51, .50)
def s_skyA(c):
    """Skypoint, the old school on Lennox Drive: the flat-roofed front block with the way in"""
    f, y, lo = c.box4(*c.R[0], 4.6, 'brick', SKB); plinth(f, lo); G_ = f[0]; q0 = max(f, key=lambda q: q.N[[0, 2]] @ np.array([-.86, .5]))      # the entrance looks over the car park
    for q in f: n = max(2, int(q.W / 4)); g = n // 2 if q is q0 else -1; ribbon_(c, q, lo + 1.1, 2.1, n, frame=SKF, pan=[(.05, .20, .34), (.62, .61, .57)], p=.3, skip=(g,))
    q = q0; n = max(2, int(q.W / 4)); u = .7 + (q.W - 1.4) / n * (n // 2 + .5); glaze(c, q, u - 1.8, lo + .15, 3.6, 2.7, 3, 'ilib', .4, (.05, .12, .22), door=1, span=3, lc=WRM); canopy(c, q, u, lo + 3.05, 4.6, 1.8, (.05, .12, .22), True, 'metal'); signfit(c, q, 'dalsky', u - 3.2, lo + 3.55, 6.4, .75, .1, .45); lights(c, q, .4, q.W - .4, lo + 4.55, .1); flat(c, f, lo + 4.2, .4, SKF, (.08, .08, .085)); fin(f)
def s_skyB(c):
    f, y, lo = c.box4(*c.R[0], 6.6, 'clad', (.60, .60, .57), dens=(5, 5, 5, 5)); [q.zone(0, 0, q.W, lo + 1.6, 'brick', SKB) for q in f]; [ribbon_(c, q, lo + 4.4, 1.3, max(2, int(q.W / 4)), 'inight', .06, frame=SKF) for q in f]; fin(f); pitched(c, f, lo + 6.6, min(f[0].W, f[1].W) * .10, 'metal', (.40, .41, .41), .35, 's' if f[0].W > f[1].W else 't', vcol=SKF)
def s_skyC(c):
    """the long classroom wing: two storeys, twin ridges"""
    s = np.array(c.b['poly'].exterior.coords)[:-1] - c.b['cen']; a, t = s @ c.U / S, s @ c.b['d'] / S; a0, a1, t0, t1 = a.min() + 1, a.max() - 3.4, t.min() + 2.6, t.max() - 1.2; m = (t0 + t1) / 2
    for i, (p, q_) in enumerate(((m, t1), (t0, m))):
        f, y, lo = c.box4(a0 + (3 if i else 0), a1, p, q_, 6.4, 'dash', SKW); plinth(f, lo, .5, (.24, .15, .11)); n = int(f[0].W / 3.9)
        for q in ((f[0], f[1], f[3]) if not i else (f[2], f[1], f[3])): k = max(1, int(q.W / 3.9)); [ribbon_(c, q, lo + .95 + j * 3.2, 1.75, k, frame=SKF, p=.42) for j in (0, 1)]
        fin(f); pitched(c, f, lo + 6.4, (q_ - p) * .27, 'tile', (.095, .082, .078), .35)
def s_skyD(c):
    f, y, lo = c.box4(*c.R[0], 3.7, 'brick', SKB); plinth(f, lo); [ribbon_(c, q, lo + .95, 1.9, max(2, int(q.W / 4)), frame=SKF, pan=[(.62, .42, .06), (.10, .30, .18), (.50, .08, .06)], p=.35) for q in f]; q = f[2]; door(c, q, q.W * .5 - .8, lo + .1, 1.6, 2.2, (.10, .30, .18), 4); fin(f); pitched(c, f, lo + 3.7, min(f[0].W, f[1].W) * .22, 'tile', (.095, .082, .078), .4, 's' if f[0].W > f[1].W else 't')
def s_campus(c):
    """Faifley Campus, opened 2025: pale brick below, ribbed copper-brown cladding and black windows above, flat roofs with solar panels"""
    BK, CU, FR = (.50, .485, .44), (.30, .135, .055), (.030, .032, .036); r = c.r; big = sorted(c.R, key=lambda q: -(q[1] - q[0]) * (q[3] - q[2])); y0 = None
    for i, R in enumerate(big):
        A = (R[1] - R[0]) * (R[3] - R[2]); fl = 3 if i == 0 else 2 if A > 260 else 1; h = 4.0 + 3.7 * (fl - 1) + .5; f, y, lo = c.box4(*R, h, 'brick', BK, dens=(5, 5, 5, 5), y=y0); y0 = y; [q.zone(0, lo + 4.2, q.W, lo + h, 'shut' if 0 else 'clad', CU) for q in f if fl > 1]; plinth(f, lo, .25)
        for q in f:
            if q.W < 3: continue
            n = max(1, int(q.W / 5.4)); nar = max(2, int(q.W / 2.7)); en = i == 0 and q is f[0]
            [(glaze(c, q, q.W * (k + .5) / nar - .4, lo + .5, .8, 2.7, 1, 'iclass', .30, FR, .16, lc=WRM) if c.open(q, q.W * (k + .5) / nar, 1.5) and not (en and abs(q.W * (k + .5) / nar - q.W / 2) < 4.2) else None) for k in range(nar) if k % 4 != 3]
            for j in range(1, fl): [glaze(c, q, q.W * (k + .5) / n - 1.5, lo + 4.9 + (j - 1) * 3.7, 3.0, 1.75, 3, 'iclass', .30 if (k * 7 + j) % 5 < 3 else .04, FR, .14, lc=COOL, span=3) for k in range(n) if c.open(q, q.W * (k + .5) / n, 6)]
            if en: u = q.W / 2; glaze(c, q, u - 3.6, lo + .12, 7.2, 3.4, 6, 'ilib', .55, FR, .2, door=2, span=6, lc=WRM); q.box('clad', u - 4.4, u + 4.4, lo + 3.7, lo + 4.2, 0, 2.4, CU, .2, 'flrtu', dens=6); [q.box('clad', u + s * 4.0 - .3, u + s * 4.0 + .3, lo, lo + 3.7, 1.8, 2.4, CU, .2, 'flr', dens=6) for s in (-1, 1)]; signfit(c, q, 'dalcamp', u - 4.2, lo + 4.45, 8.4, .8, .06, .5); lights(c, q, u - 4.4, u + 4.4, lo + 3.7, 2.42)
        flat(c, f, lo + h - .5, .5, FR, (.10, .105, .11)); fin(f); F = f[0]; L, D_ = F.W, f[1].W; hr = lo + h - .5
        if A > 300:                                                        # panels in rows, and the plant that keeps the place warm
            for a in np.arange(3, L - 6, 7.5):
                for d in np.arange(4, D_ - 4, 3.4):
                    if r.random() < .82: P = F.P; c.w.poly('metal', [P(a, hr + .12, -d), P(a + 5.6, hr + .12, -d), P(a + 5.6, hr + .55, -d - 1.7), P(a, hr + .55, -d - 1.7)], (.018, .024, .045), dens=4)
            F.box('metal', L * .5, L * .5 + 7, hr, hr + 1.6, -D_ * .5 - 1.6, -D_ * .5 + 1.6, (.45, .46, .46), .3, 'flrt', dens=4)
SPEC.update(kiosk=s_kiosk, stevie=s_stevie, skyA=s_skyA, skyB=s_skyB, skyC=s_skyC, skyD=s_skyD, campus=s_campus)

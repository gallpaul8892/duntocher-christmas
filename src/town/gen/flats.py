# ================================================= tenement blocks, one close at a time
def flats(c, a0, a1, t0, t1, m, *, n, col, stair, mat='dash', smat='dash', proj=.0, roofmat='tile', roofc=TRD, pitch=.50, sw=2.9, close=16., frame=UP, low=None, topc=None, balc=None, oriel=None, chcol=(.62, .60, .56), chmat='harl', cano='tile', doorc=(.20, .03, .03), wl=2.0, wb=1.4, gablet=None, fh=2.72, ch=True, base=(.24, .23, .215), topm=None):
    W = c.w; r = c.r; L, D_ = a1 - a0, t1 - t0; n = c.b.get('st') or n; H_ = n * fh + .35; f, y, lo = c.box4(a0, a1, t0, t1, H_, mat, col, dens=(8, 5, 5, 5)); F, Rr, B, Lf = f; k = split(L, close); w = L / k; c.wall = col; e = lo + H_; c.splits += [(a0 + i * w, a0 + (i + 1) * w) for i in range(k)]
    for q in f:
        if low: q.zone(0, 0, q.W, lo + low[2], low[0], low[1])
        if topc: q.zone(0, lo + (n - 1) * fh + .3, q.W, e, topm or mat, topc)
        q.zone(0, 0, q.W, lo + .30, 'plain', base)
    for i in range(k):
        u = i * w; m_ = u + w / 2; s0, s1 = m_ - sw / 2, m_ + sw / 2; g = lo + .32; q = F
        if proj:                                                          # the stair stands forward of the front
            G = Frame(W, F.P(s0, 0, proj)[[0, 2]], F.P(s1, 0, proj)[[0, 2]], F.P(0, 0, 0)[1], H_ + (gablet and gablet[1] or 0) + lo, smat, stair, .4, 8); G.lo = lo; q = G; [W.poly(smat, t, stair, dirt=.4, dens=5) for t in ([F.P(s0, 0, 0), F.P(s0, 0, proj), F.P(s0, e, proj), F.P(s0, e, 0)], [F.P(s1, 0, proj), F.P(s1, 0, 0), F.P(s1, e, 0), F.P(s1, e, proj)])]; F.holes.append((s0, 0, s1, e - .01)); X = lambda x: x - s0
        else: F.zone(s0, 0, s1, e, smat, stair); X = lambda x: x
        if door(c, q, X(m_ - .55), g - .18, 1.1, 2.15, doorc, r.choice([0, 4]), True, stair, False):
            if cano == 'tile': canopy(c, q, X(m_), g + 2.35, sw * .92, 1.25, TBR, True)
            elif cano == 'flat': P = q.P; a, b_ = X(m_) - 1.1, X(m_) + 1.1; q.box('trim', a, b_, g + 2.3, g + 2.5, 0, 1.0, (.55, .55, .54), .5, 'flrtu', dens=6)
            if NIGHT: p = q.P(X(m_), g + 2.2, .5); W.pts.append((p, (1, .80, .56), .55)); W.put('light', q.P(X(m_) + .75, g + 1.8, 0), q.U[[0, 2]], S, S)
        for j in range(n):
            v = g + j * fh
            if j: window(c, q, X(m_ - .55), max(v - .55, g + 3.02 if cano == 'tile' else 0), 1.1, 1.15 if j > 1 or cano != 'tile' else .95, 'win1', 'stair', frame, stair)
            for sg in (-1, 1):
                lo_, hi = (u + .35, s0 - .2) if sg < 0 else (s1 + .2, u + w - .35); sp = hi - lo_
                if sp < 2: continue
                if sp > 5.4: q_ = [(lo_ + sp * .27, wb, 'bed'), (lo_ + sp * .74, wl, 'live')] if sg < 0 else [(lo_ + sp * .26, wl, 'live'), (lo_ + sp * .73, wb, 'bed')]
                else: q_ = [(lo_ + sp / 2, min(wl, sp - .6), 'live')]
                for x, ww, us in q_:
                    if balc and us == 'live':
                        balcony(c, F, x, v, ww, *balc, j); window(c, F, x - ww / 2, v + .1, ww, 2.1, 'win4', us, frame, col)
                        if balc[2] == 'bar' and balc[0] < .5 and j == n - 1:   # a brick arch over the top opening
                            A_ = np.linspace(0, math.pi, 11); R0, R1 = ww / 2 + .02, ww / 2 + .26; o_ = [F.P(x + R0 * math.cos(z), v + 2.2 + .34 * math.sin(z), .035) for z in A_]; o1 = [F.P(x + R1 * math.cos(z), v + 2.2 + .58 * math.sin(z), .035) for z in A_]; [W.poly('brick', [o_[z], o1[z], o1[z + 1], o_[z + 1]], tuple(q__ * .62 for q__ in col), dirt=.3, dens=5, occ=False) for z in range(10)]; W.poly('harl', [F.P(x + R0 * math.cos(z), v + 2.2 + .34 * math.sin(z), .02) for z in A_], stair, dirt=.2, dens=6, occ=False)
                        continue
                    if oriel and us == 'live' and (oriel != 'some' or j): orielw(c, F, x, v + .62, ww + .3, frame); continue
                    window(c, F, x - ww / 2, v + .82, ww, 1.35, 'win4' if ww > 1.8 else 'win2', us, frame, low[1] if low and v + .82 < lo + low[2] else col)
            for x, ww, us in ((.12, 1.3, 'kit'), (.30, 1.6, 'bed'), (.44, .7, 'bath'), (.57, .7, 'bath'), (.70, 1.6, 'bed'), (.88, 1.3, 'kit')): window(c, B, L - (u + w * x) - ww / 2, v + .85, ww, 1.25, 'win2' if ww > 1 else 'win1', us, frame, low[1] if low and v + .85 < lo + low[2] else col)
        if proj: 
            if gablet and gablet[0] == 'dutch':                                # turquoise glazing between the landings, grey lead over the arch
                tq = (.085, .33, .35); [G.box('trim', X(m_ - .62), X(m_ + .62), v0, v1, 0, .05, tq, .1, 'flrtu', dens=6) for v0, v1 in [(max(g + (j) * fh - .55, g + 3.02) + (1.2 if j > 1 else 1.0), g + (j + 1) * fh - .60) for j in range(1, n - 1)] + [(g + (n - 1) * fh + .66, e + .75)]]; G.box('trim', X(m_) - .05, X(m_) + .05, g + (n - 1) * fh + .66, e + .75, .05, .08, (.05, .05, .055), 0, 'flr', dens=5)
            if gablet: archtop(c, G, H_ + lo, *gablet)
            G.finish()
        door(c, B, L - m_ - .5, g - .18, 1.0, 2.1, doorc, 5, light=False)
        pipe(c, F, max(.2, u + .16), lo, e); pipe(c, B, u + .3, lo, e)
    for q in (Rr, Lf):
        gw = r.random()
        for j in range(n):
            if gw < .8: window(c, q, q.W * .5 - .45, lo + .32 + j * fh + .95, .9, 1.1, 'win1', 'bed', frame)
            if q.W > 8 and gw > .45: window(c, q, q.W * .20 - .35, lo + .32 + j * fh + 1.0, .7, .95, 'win1', 'bath', frame)
        pipe(c, q, q.W * .80, lo, e)
        [r.random() < .5 and dish(c, q, lo + j * fh + 2.0) for j in range(1, n)]
    for q in f: q.finish()
    rs = D_ / 2 * pitch; [gable(c, q, rs, topm, topc) for q in (Rr, Lf)]; l0 = roof(c, F, D_, e, rs, .36, .14, roofmat, V(roofc, r, .06)); gutter(c, B, -.1, L + .1, l0, .36)
    if ch:
        for i in range(k): [chimney(c, F, min(L - .7, max(.7, i * w + w * q)), -D_ / 2, e + rs - .6, 1.75, 1.9, .75, chmat, chcol, 6, along=False) for q in ((.27, .73) if ch == 2 else (.5,))]
    if c.xm and c.rn.random() < .4: eaves_lights(c, F, .2, min(L - .2, w), l0, .36)
def balcony(c, F, x, v, ww, d, col, xs, j):
    W, P = c.w, F.P; a, b_ = x - ww / 2 - .35, x + ww / 2 + .35; F.box('plain', a, b_, v - .12, v + .02, 0, d, (.36, .35, .33), .7, 'flrtu', dens=6)
    if xs == 'bar':
        g = (.05, .055, .06); F.box('metal', a, b_, v + 1.02, v + 1.07, d - .05, d, g, 0, 'fbtu' if 0 else 'ftu', dens=5); [F.box('metal', a + (b_ - a) * i / 14 - .008, a + (b_ - a) * i / 14 + .008, v + .02, v + 1.02, d - .03, d - .014, g, 0, 'flr', dens=3, occ=False) for i in range(15)]; [F.box('metal', q - .02, q + .02, v + .02, v + 1.07, 0, d, g, 0, 'lr', dens=3, occ=False) for q in ()]
        for q in (a, b_): F.box('metal', q - .015, q + .015, v + 1.02, v + 1.07, 0, d, g, 0, 'flrt', dens=4); [F.box('metal', q - .008, q + .008, v + .02, v + 1.02, d * z, d * z + .016, g, 0, 'flr', dens=3, occ=False) for z in (.2, .4, .6, .8)]
    else:
        F.box('trim', a, b_, v + .02, v + 1.05, d - .05, d, col, .3, 'fbt' if 0 else 'ft', dens=8); W.poly('trim', [P(b_, v + .02, d - .05), P(a, v + .02, d - .05), P(a, v + 1.05, d - .05), P(b_, v + 1.05, d - .05)], col, dens=5)
        for q, s in ((a, -1), (b_, 1)): t = [P(q, v + .02, 0), P(q, v + .02, d), P(q, v + 1.05, d), P(q, v + 1.05, 0)]; W.poly('trim', t if s < 0 else t[::-1], col, dirt=.3, dens=6, two=True)
        if xs == 'x':                                                       # dark timber frame across the panel, and posts to the floor above
            g = (.07, .05, .04)
            for q in (a, x, b_): F.box('trim', q - .05, q + .05, v, v + 2.6, d - .04, d + .03, g, .2, 'flr', dens=5)
            for z in (v + .06, v + 1.05): F.box('trim', a, b_, z - .05, z + .05, d, d + .04, g, .2, 'ftu', dens=5)
            for u0, u1 in ((a, x), (x, b_)):
                for e0, e1 in ((v + .1, v + 1.0), (v + 1.0, v + .1)): n = nrm(np.array([-(e1 - e0), u1 - u0])) * .035; W.poly('trim', [P(u0 - n[0], e0 - n[1], d + .02), P(u1 - n[0], e1 - n[1], d + .02), P(u1 + n[0], e1 + n[1], d + .02), P(u0 + n[0], e0 + n[1], d + .02)], g, dens=5, occ=False)
def orielw(c, F, x, v, w, frame):
    """a black-framed box window"""
    W, r = c.w, c.r; d = .42; a, b_ = x - w / 2, x + w / 2; h = 1.65; F.box('trim', a - .06, b_ + .06, v - .1, v, 0, d + .06, frame, .2, dens=6); F.box('trim', a - .06, b_ + .06, v + h, v + h + .12, 0, d + .06, frame, .2, dens=6); lv = (c.rn.randrange(4) * 16 + c.rn.randrange(7, 15)) / 255 if NIGHT and c.rn.random() < .6 else 0; cell = r.choice(LIVE); cell = c.rn.choice(XM) if NIGHT and c.rn.random() < .2 else cell
    f = Frame(W, F.P(a, 0, d)[[0, 2]], F.P(b_, 0, d)[[0, 2]], F.P(0, v, 0)[1], h, 'trim', frame, .1, 6); W.put('win3', f.P(w / 2, 0, .1), F.U[[0, 2]], w * S, h * S, frame, cell / 255, frame, lv)
    for q, s in ((a, -1), (b_, 1)): f = Frame(W, F.P(q, 0, 0 if s < 0 else d)[[0, 2]], F.P(q, 0, d if s < 0 else 0)[[0, 2]], F.P(0, v, 0)[1], h, 'trim', frame, .1, 6); W.put('winp', f.P(d / 2, 0, .1), f.U[[0, 2]], d * S, h * S, frame, cell / 255, frame, lv)
    if lv: q = [F.P(a, v, d + .02), F.P(b_, v, d + .02), F.P(b_, v + h, d + .02), F.P(a, v + h, d + .02)]; W.emit.append((np.array(q), F.N, tuple(.5 * z for z in WARM[int(lv * 255) // 16])))
def archtop(c, G, e, kind, rise):
    """what the stair bay ends in: a plain gable, or a curved Dutch gable"""
    W = c.w; w = G.W; P = G.P; mat, col = G.mat, G.col
    G.H = e
    if kind == 'gable': W.poly(mat, [P(-.2, e, 0), P(w + .2, e, 0), P(w / 2, e + rise, 0)], col, dirt=.3, dens=7); q = [P(-.35, e - .1, .1), P(w / 2, e + rise + .05, .1), P(w / 2, e + rise + .05, -3.2), P(-.35, e - .1, -3.2)]; W.poly('tile', q[::-1] if np.cross(q[1] - q[0], q[2] - q[0])[1] < 0 else q, TBR, dirt=.4, dens=5); q = [P(w / 2, e + rise + .05, .1), P(w + .35, e - .1, .1), P(w + .35, e - .1, -3.2), P(w / 2, e + rise + .05, -3.2)]; W.poly('tile', q[::-1] if np.cross(q[1] - q[0], q[2] - q[0])[1] < 0 else q, TBR, dirt=.4, dens=5); [W.poly('trim', [P(a, z0 - .15, .11), P(b_, z1 - .15, .11), P(b_, z1 + .05, .11), P(a, z0 + .05, .11)], UP, dens=5) for a, z0, b_, z1 in ((-.35, e - .1, w / 2, e + rise + .05), (w / 2, e + rise + .05, w + .35, e - .1))]
    else:
        t = np.linspace(0, math.pi, 15); pts = [(-.5, e - .6), (w + .5, e - .6), (w + .5, e - .1), (w + .05, e + .15)] + [(w / 2 + (w / 2 - .1) * math.cos(q), e + .45 + (rise - .45) * math.sin(q)) for q in t] + [(-.05, e + .15), (-.5, e - .1)]; W.poly(mat, [P(a, z, .02) for a, z in pts], col, dirt=.2, dens=7); W.poly(mat, [P(a, z, -.35) for a, z in pts][::-1], col, dirt=.2, dens=5)
        for (a, z), (b_, z1) in zip(pts[2:], pts[3:]): q = [P(a, z, .06), P(a, z, -.40), P(b_, z1, -.40), P(b_, z1, .06)]; n = np.cross(q[1] - q[0], q[2] - q[0]); W.poly('plain', q if n[1] > 0 or (abs(n[1]) < 1e-6) else q[::-1], (.10, .10, .11), dens=5)
def k_flats3(c, a0, a1, t0, t1, m): r = c.r; col = pick(c.b, [GRYD, GRYB, (.33, .31, .28)]); flats(c, a0, a1, t0, t1, m, n=3, col=V(col, r, .04), stair=V((.17, .125, .095), r), smat='brick', roofc=pick(c.b, [TRD, (.19, .085, .06)]), balc=(1.05, (.58, .55, .47), 'solid') if r.random() < .6 else None, chcol=(.22, .13, .10), chmat='brick', ch=2, doorc=r.choice([(.05, .08, .14), (.2, .03, .03), (.05, .10, .07)]))
def k_bryson(c, a0, a1, t0, t1, m): r = c.r; q = pick(c.b, [((.62, .60, .565), (.42, .22, .17)), ((.66, .62, .55), (.38, .20, .15)), ((.58, .56, .53), (.44, .27, .21))]); flats(c, a0, a1, t0, t1, m, n=4, col=V(q[0], r, .03), stair=V(q[1], r, .03), roofc=pick(c.b, [TRD, (.19, .09, .065), TBR]), chcol=(.60, .58, .54), ch=2, low=('dash', q[1], .75) if r.random() < .5 else None, doorc=(.045, .06, .11))
def k_turq(c, a0, a1, t0, t1, m): r = c.r; flats(c, a0, a1, t0, t1, m, n=4, col=V((.66, .62, .51), r, .02), stair=V((.10, .33, .40), r, .04), smat='plain', roofmat='metal', roofc=(.22, .23, .24), pitch=.20, balc=(1.25, None, 'bar'), ch=0, cano='flat', doorc=(.05, .10, .13), base=(.26, .15, .11))
def k_old4(c, a0, a1, t0, t1, m): r = c.r; flats(c, a0, a1, t0, t1, m, n=4, col=V((.42, .41, .38), r, .04), stair=V((.42, .41, .38), r, .03), topc=V((.29, .235, .185), r), balc=(1.0, V((.52, .105, .035), r), 'x') if r.random() < .75 else None, roofc=(.15, .12, .10), chcol=(.34, .33, .31), doorc=(.36, .03, .03), cano='flat')
def k_craigpark(c, a0, a1, t0, t1, m): r = c.r; flats(c, a0, a1, t0, t1, m, n=4, col=V((.44, .335, .235), r, .03), stair=V((.62, .575, .49), r, .03), proj=.55, mat='brick', smat='plain', roofc=TGR, ch=0, low=('brick', (.24, .15, .11), .9), wl=2.2)
def k_turn(c, a0, a1, t0, t1, m): r = c.r; n = 3; flats(c, a0, a1, t0, t1, m, n=n, mat='brick', col=V((.30, .105, .07), r, .04), stair=V((.62, .57, .47), r, .03), smat='harl', proj=.35, gablet=('gable', 1.5), roofc=(.11, .10, .10), pitch=.62, close=13.5, sw=3.6, low=('brick', (.155, .10, .08), 1.1), balc=(.35, None, 'bar'), ch=0, frame=(.06, .045, .04), doorc=(.04, .06, .12), cano='flat', base=(.15, .10, .08))
def k_white90(c, a0, a1, t0, t1, m): r = c.r; flats(c, a0, a1, t0, t1, m, n=3, mat='harl', col=(.74, .735, .715), stair=(.74, .735, .715), smat='harl', proj=.5, gablet=('dutch', 2.1), roofc=(.115, .095, .085), pitch=.66, close=17., sw=3.4, low=('brick', (.50, .39, .245), 1.3), oriel='all', frame=BKF, ch=0, doorc=(.05, .20, .21), cano='tile')

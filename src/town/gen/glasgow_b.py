# ================================================= Glasgow Road from the burn to the Goldenhill, after street photographs of June 2026
def beam(c, a, b, w, h, col, mat='trim', dirt=.35, up=None):
    """a squared timber from a to b, w across and h deep (metres)"""
    a, b = np.asarray(a, float), np.asarray(b, float); u = (b - a) / np.linalg.norm(b - a); s = np.cross(u, Y if abs(u[1]) < .95 else np.array([1., 0, 0])) if up is None else np.cross(u, up); s /= np.linalg.norm(s); t = np.cross(s, u); s = s * w / 2 * S; t = t * h / 2 * S
    q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for i in range(4): m, n = q[i], q[(i + 1) % 4]; p = lambda e, k: e + s * k[0] + t * k[1]; c.w.poly(mat, [p(a, m), p(b, m), p(b, n), p(a, n)], col, dirt=dirt, dens=4)
    c.w.poly(mat, [a + s * i + t * j for i, j in q], col, dirt=dirt, dens=4); c.w.poly(mat, [b + s * i + t * j for i, j in q][::-1], col, dirt=dirt, dens=4)
def swin(c, F, u, v, w, h, col, m=.17, d=.045, kind='wins', use='live', frame=(.33, .34, .36), board=None, sill=.07, top=None, mat='plain'):
    """a window with dressed stone or painted margins round it"""
    if not c.open(F, u + w / 2, v + h / 2): return
    if board: F.holes.append((u, v, u + w, v + h)); F.q('plain', u, v, u + w, v + h, -.07, board, .4, dens=6); W = c.w; [W.poly('plain', q, col, dirt=.3, dens=5) for q in ([F.P(u, v, -.07), F.P(u, v, 0), F.P(u, v + h, 0), F.P(u, v + h, -.07)], [F.P(u + w, v, 0), F.P(u + w, v, -.07), F.P(u + w, v + h, -.07), F.P(u + w, v + h, 0)], [F.P(u, v + h, 0), F.P(u + w, v + h, 0), F.P(u + w, v + h, -.07), F.P(u, v + h, -.07)])]
    else:
        window(c, F, u, v, w, h, kind, use, frame, wall=col)
        if F.holes and abs(F.holes[-1][0] - u) < 1e-6: F.holes[-1] = (u + .010, v + .010, u + w - .010, v + h - .010)
    t = top or m; [F.box(mat, *q, 0, d, col, .35, 'flrtu', dens=6) for q in ((u - m, u, v, v + h), (u + w, u + w + m, v, v + h), (u - m, u + w + m, v + h, v + h + t))]; sill and F.box(mat, u - m - .05, u + w + m + .05, v - .15, v, 0, d + sill, col, .5, 'flrtu', dens=6)
def slabdoor(c, F, u, v, w, h, col, leaves=2, dep=.24, light=0, frame=None, rows=3, enter=True):
    """a big panelled door set back in the wall, with a lit fanlight if light > 0"""
    W = c.w; hh_ = h - (.42 if light else 0); F.holes.append((u, v, u + w, v + h)); F.q('trim', u, v, u + w, v + hh_, -dep, col, .3, dens=7); fr = frame or F.col
    for q in ([F.P(u, v, -dep), F.P(u, v, 0), F.P(u, v + h, 0), F.P(u, v + h, -dep)], [F.P(u + w, v, 0), F.P(u + w, v, -dep), F.P(u + w, v + h, -dep), F.P(u + w, v + h, 0)], [F.P(u, v + h, 0), F.P(u + w, v + h, 0), F.P(u + w, v + h, -dep), F.P(u, v + h, -dep)]): W.poly('trim' if frame else F.mat, q, fr, dirt=.3, dens=6)
    if light: a = SG['ipub']; k = tuple(light * x for x in WRM) if NIGHT else (0, 0, 0); F.q('glass', u, v + hh_, u + w, v + h, -dep + .02, k, 0, uv=[(a[0], a[1] + .02), (a[2], a[1] + .02), (a[2], a[3]), (a[0], a[3])], dens=8); F.box('trim', u, u + w, v + hh_ - .05, v + hh_ + .05, -dep, -dep + .07, col, .2, 'ftu', dens=6); NIGHT and W.emit.append((np.array([F.P(u, v + hh_, 0), F.P(u + w, v + hh_, 0), F.P(u + w, v + h, 0), F.P(u, v + h, 0)]), F.N, tuple(.6 * x for x in k)))
    lw = w / leaves; hl = tuple(min(1, x * 1.25 + .004) for x in col)
    for i in range(leaves):
        x0 = u + i * lw; F.box('trim', x0 + .012, x0 + lw - .012, v + .02, v + hh_ - .02, -dep, -dep + .035, col, .3, 'flrt', dens=6); cw = (lw - .30) / 2
        for j in range(2):
            for r_ in range(rows): y0 = v + .14 + (hh_ - .24) * r_ / rows; y1 = v + .02 + (hh_ - .24) * (r_ + 1) / rows; a = x0 + .10 + j * (cw + .10); F.box('trim', a, a + cw, y0, y1, -dep + .035, -dep + .055, hl, .3, 'flrtu', dens=6)
        F.box('metal', x0 + (lw - .13 if i == 0 else .08), x0 + (lw - .08 if i == 0 else .13), v + .95, v + 1.15, -dep + .05, -dep + .10, (.42, .36, .2), 0, dens=4, occ=False)
    F.box('plain', u - .02, u + w + .02, v - .14, v, -dep, .16, (.27, .25, .22), .6, 'flrt', dens=6); enter and c.doors.append((F.P(u + w / 2, 0, 0)[[0, 2]], F.N[[0, 2]].copy(), True))
def hang(c, F, u, v, w, h, name, shape='box', arm=.22, lit=.3):
    """a sign standing out from the wall on an arm, the same on both sides"""
    W = c.w; a = SG[name]; k = (lit,) * 3 if NIGHT else (0, 0, 0); n = 22; F.box('metal', u - .02, u + .02, v + h / 2 - .02, v + h / 2 + .02, 0, arm + .06, (.02, .02, .022), 0, dens=4)
    if shape == 'box': pt = [(0, 0), (1, 0), (1, 1), (0, 1)]
    else: pt = [(.5 + .5 * math.cos(i / n * 6.28318), .5 + .5 * math.sin(i / n * 6.28318)) for i in range(n)]
    for sg in (1, -1):
        q = [F.P(u + sg * .045, v + h * y, arm + w * (1 - x if sg > 0 else x)) for x, y in pt]; uv = [(a[0] + (a[2] - a[0]) * x, a[1] + (a[3] - a[1]) * y) for x, y in pt]
        W.poly('sign', q, k, uv=uv, dens=9)
    r = [F.P(u, v + h * y, arm + w * x) for x, y in pt]
    for p, q in zip(r, r[1:] + r[:1]): o = F.U * .045 * S; W.poly('trim', [p - o, p + o, q + o, q - o], (.03, .03, .033), dens=4, two=True)
def s_goldenhill(c):
    """The Goldenhill Bar and Function Suite: buff ashlar over painted blockwork, grey fascia, the covered stair at the burn end"""
    W = c.w; STN, CRM, BK, GB, RC, WH = (.232, .188, .132), (.62, .595, .515), (.017, .018, .021), (.092, .105, .137), (.44, .45, .445), (.66, .655, .62); f, y, lo = c.box4(-13.2, 13.1, -3.2, 6.9, 6.5, 'ashlar', STN, dens=(10, 7, 6, 7)); F, Rr, B, Lf = f; g = lo + .10; e = lo + 6.5
    F.zone(0, 0, F.W, lo + 3.0, 'pblock', CRM); F.zone(0, 0, F.W, lo + .52, 'plain', BK); Lf.zone(0, 0, Lf.W, e, 'harl', RC); B.zone(0, 0, B.W, e, 'harl', (.42, .415, .39)); F.zone(0, lo + 3.7, .26, e, 'harl', RC); Rr.zone(0, 0, .10, lo + 3.0, 'plain', BK)
    # doors and ground floor windows, west to east
    slabdoor(c, F, 7.45, g, 1.75, 2.62, (.030, .034, .040), 2, .20, .5, BK); [F.box('trim', a, a + .11, g, lo + 2.95, 0, .05, BK, .3, 'flr', dens=6) for a in (7.34, 9.2)]
    for i, u in enumerate((13.0, 15.35, 17.7)): glaze(c, F, u, lo + 1.12, .74, 1.72, 1, 'ipub', .62, (.13, .135, .15), .13, lc=WRM, rail=1.28)
    sheet(c, F, 'ghboard', 13.06, lo + 1.16, 13.68, lo + 2.60, -.085, lit=.10); slabdoor(c, F, 20.55, g, 1.30, 2.62, (.026, .022, .024), 2, .26, .62, GB)
    for a in (20.13, 21.85):                                                # fluted pilasters
        F.box('trim', a, a + .42, lo + .02, lo + 2.95, 0, .10, GB, .3, 'flrt', dens=8); [F.box('trim', a + .06 + j * .085, a + .10 + j * .085, lo + .30, lo + 2.62, .10, .118, tuple(x * 1.35 for x in GB), .2, 'flrtu', dens=6) for j in range(4)]
    [F.box('trim', a, a + .09, lo + .02, lo + 2.95, 0, .06, BK, .3, 'flr', dens=6) for a in (20.04, 22.27)]; F.box('metal', 22.62, 23.02, lo + 1.35, lo + 1.78, 0, .10, (.42, .40, .36), .5, 'flrtu', dens=7); [F.box('metal', 22.67, 22.97, lo + 1.41 + j * .11, lo + 1.47 + j * .11, .10, .115, (.12, .12, .12), .3, 'fu', dens=5) for j in range(3)]
    for u in (23.45, 24.95): glaze(c, F, u, lo + 1.05, .80, 1.78, 1, 'ipub', .55, (.16, .165, .18), .12, lc=WRM, rail=1.32); F.box('plain', u - .08, u + .88, lo + .94, lo + 1.05, 0, .09, CRM, .4, 'flrtu', dens=6)
    F.box('trim', F.W - .26, F.W, lo, lo + 2.98, 0, .09, BK, .3, 'flr', dens=6)
    # fascia, cornice and lettering
    for q, col, ex in ((F, GB, (0, .0)), (Lf, (.028, .030, .036), (0, 0))):
        q.box('trim', -.14, q.W + .14, lo + 2.93, lo + 3.0, 0, .17, BK, .3, 'flrtu', dens=6); q.box('trim', -.10, q.W + .10, lo + 3.0, lo + 3.50, 0, .13, col, .3, 'flrtu', dens=9); q.box('trim', -.16, q.W + .16, lo + 3.50, lo + 3.60, 0, .20, BK, .3, 'flrtu', dens=6); q.box('trim', -.26, q.W + .26, lo + 3.60, lo + 3.75, 0, .32, BK, .4, 'flrtu', dens=6); q.box('felt', -.26, q.W + .26, lo + 3.75, lo + 3.78, 0, .33, (.05, .05, .052), .5, 'ft', dens=5)
    for a in (F.W - .02,): F.box('trim', a, a + .30, lo + 2.80, lo + 3.92, -.02, .40, BK, .3, 'flrtu', dens=6); F.box('trim', a + .05, a + .25, lo + 2.55, lo + 2.80, -.02, .24, BK, .3, 'flrtu', dens=6)
    signfit(c, F, 'ghname', 12.6, lo + 3.01, 5.6, .47, .14, .55); signfit(c, F, 'ghlounge', 19.5, lo + 3.01, 3.2, .47, .14, .5); signfit(c, Lf, 'ghwest', Lf.W - 6.9, lo + 3.01, 4.7, .47, .14, .45); sheet(c, F, 'vicplace', 24.6, lo + 3.98, 25.75, lo + 4.16, .02, lit=.04)
    for u in np.arange(2.0, 26, 3.1): F.box('metal', u - .05, u + .05, lo + 3.80, lo + 3.95, .10, .44, (.03, .03, .032), 0, 'flrtu', dens=4); F.box('metal', u - .12, u + .12, lo + 3.92, lo + 4.0, .34, .50, (.03, .03, .032), 0, 'flrtu', dens=4); NIGHT and W.pts.append((F.P(u, lo + 3.70, .62), WRM, .42))      # little floodlights over the lettering
    # upstairs: ten windows in broad white margins, the last three boarded
    for i in range(10): u = 1.95 + 2.44 * i; swin(c, F, u, lo + 4.42, .98, 1.50, WH, .17, .05, 'wins', 'live', (.36, .37, .40), board=(.40, .31, .20) if i > 6 else None)
    F.box('plain', -.06, F.W + .06, e - .26, e - .10, 0, .10, tuple(x * .85 for x in STN), .5, 'flrtu', dens=6); F.box('plain', -.10, F.W + .10, e - .10, e + .02, 0, .20, tuple(x * .8 for x in STN), .5, 'flrtu', dens=6); Lf.box('plain', -.10, Lf.W + .10, e - .10, e + .02, 0, .20, tuple(x * .9 for x in RC), .5, 'flrtu', dens=6)
    hang(c, F, 4.35, lo + 4.95, .56, .56, 'ghround', 'disc', .30); hang(c, F, 6.55, lo + 4.55, .78, 1.08, 'ghhang', 'box', .30); hang(c, F, 19.15, lo + 4.72, .92, .58, 'ghoval', 'disc', .30); F.box('glow' if NIGHT else 'trim', 14.02, 14.20, lo + 4.72, lo + 5.42, .24, .74, (.85, .035, .03) if NIGHT else (.62, .02, .025), 0, 'flrtu', dens=6); F.box('metal', 14.08, 14.14, lo + 5.0, lo + 5.06, 0, .26, (.03, .03, .03), 0, dens=4); NIGHT and W.pts.append((F.P(14.1, lo + 5.0, .95), (1, .16, .10), .32))
    pipe(c, F, .34, lo + 3.8, e - .15, (.22, .23, .23)); pipe(c, Lf, .25, lo + 3.8, e - .15, (.22, .23, .23)); pipe(c, Rr, .28, lo + 3.9, e, (.025, .025, .027))
    door(c, B, 18.0, g, 1.0, 2.1, (.05, .055, .06), 4, light=True); [window(c, B, x, lo + 4.1, 1.0, 1.3, 'win1', 'bath') for x in (3.5, 6.5, 20.5, 23.2)]; fin(f)
    l0 = roof(c, F, Rr.W, e, 2.35, .24, .06, 'slate', (.10, .105, .115), hip=(4.7, 0), vcol=(.16, .13, .09), fasc=False); [gutter(c, q, -.24, q.W + .24, l0, .24) for q in (B, Lf)]; F.box('trim', -.2, F.W + .06, l0 - .03, l0 + .07, .20, .34, (.03, .03, .033), .3, 'flru', dens=6); gable(c, Rr, 2.35); D_ = Rr.W
    for s in (0, 1): a, b = Rr.P(0 if not s else D_, e, .03), Rr.P(D_ / 2, e + 2.35, .03); beam(c, a + Y * .06 * S, b + Y * .06 * S, .30, .13, tuple(x * .8 for x in STN), 'plain')      # skews
    # the white turret at the back
    f2, y2, l2 = c.box4(8.4, 12.7, -3.15, .95, 5.1, 'harl', (.60, .60, .575), y=y + 5.7 * S); [setattr(q, 'lo', 0) for q in f2]; fin(f2); [gable(c, q, 1.25) for q in (f2[1], f2[3])]; roof(c, f2[0], f2[1].W, l2 + 5.1, 1.25, .24, .22, 'slate', SLT, vcol=(.035, .035, .038)); signfit(c, f2[1], 'ghgable', .65, l2 + 2.85, 2.8, 1.80, .05, .32); f2[1].box('trim', .70, 3.40, l2 + 2.80, l2 + 4.70, 0, .035, (.06, .065, .07), .2, 'flrtu', dens=5)
    # satellite dishes on the gable
    for u, v, k in ((3.05, 5.05, .85), (3.95, 4.95, 1.0), (5.55, 6.35, 1.9)): W.put('dish', Rr.P(u, lo + v, 0), Rr.U[[0, 2]], S * k, S * k, (.55, .55, .55) if k > .9 else (.42, .43, .44))
    # the covered stair to the function suite
    BR, BD, d0, d1 = (.115, .058, .032), (.055, .034, .026), .10, 1.78; P = lambda u, v, d: Rr.P(u, lo + v, d); vf = lambda u: .86 + (u - 2.1) * 2.9 / 4.2; vr = lambda u: 2.95 + (u - .1) * 3.35 / 7.2 if u < 7.3 else 6.30 - (u - 7.3) * .56
    for i in range(5): u = .30 + .34 * i; Rr.box('plain', u, 2.15, lo - .6, lo + .17 * (i + 1), 0, d1 + .02, (.20, .165, .13), .7, 'flrt', dens=6)
    for i in range(17): u = 2.1 + 4.2 * i / 17; v = .86 + 2.9 * (i + 1) / 17; Rr.box('trim', u, u + .285, lo + v - .05, lo + v, d0 + .04, d1 - .04, BR, .4, 'flrtu', dens=4)
    for d in (d0, d1): beam(c, P(2.0, vf(2.0) - .06, d), P(6.35, vf(6.35) - .06, d), .06, .28, BD)
    Rr.box('trim', 6.3, 9.0, lo + 3.62, lo + 3.76, 0, d1 + .04, BR, .4, 'flrtu', dens=5); W.poly('trim', [P(9.0, 3.62, 0), P(9.0, 3.62, d1), P(9.0, 3.76, d1), P(9.0, 3.76, 0)][::-1], BR, dens=5)
    for u in (.36, 2.0, 3.45, 4.9, 6.35, 8.92): beam(c, P(u, -1.6, d1), P(u, vr(u) - .10, d1), .12, .12, BD)
    for u in (.36, 8.92): beam(c, P(u, -.8, d0), P(u, vr(u) - .10, d0), .10, .10, BD)
    for k in range(6): beam(c, P(2.05, vf(2.05) + .12 + k * .165, d1 + .03), P(6.35, vf(6.35) + .12 + k * .165, d1 + .03), .03, .125, tuple(x * (1.15 - .06 * (k % 3)) for x in BR))      # the boarded side
    for a, b in ((3.45, 4.9), (4.9, 6.35)): beam(c, P(a, vf(a) + 1.1, d1), P(b, vr(b) - .15, d1), .07, .07, BD); beam(c, P(a, vr(a) - .15, d1), P(b, vf(b) + 1.1, d1), .07, .07, BD)
    beam(c, P(.36, .95, d1), P(2.0, 1.75, d1), .07, .09, BR); beam(c, P(.36, .2, d1), P(2.0, 1.7, d1), .07, .07, BD); beam(c, P(.36, 1.5, d1), P(2.0, .5, d1), .07, .07, BD); beam(c, P(.3, .95, .06), P(2.1, 1.80, .06), .05, .20, BR); beam(c, P(2.1, 1.80, .06), P(6.3, vf(6.3) + .92, .06), .05, .10, BR)
    for a, b in ((4.9, 6.35), (6.35, 8.92)): beam(c, P(a, .1, d1), P(b, vf(b) - .3 if b < 6.4 else 3.5, d1), .08, .08, BD); beam(c, P(a, vf(a) - .3 if a < 6.3 else 3.5, d1), P(b, .1, d1), .08, .08, BD)
    beam(c, P(6.35, 4.78, d1), P(8.92, 4.78, d1), .07, .09, BR); beam(c, P(8.92, 4.78, d0), P(8.92, 4.78, d1), .07, .09, BR); [beam(c, P(u, 3.76, d1), P(u, 4.76, d1), .035, .035, BD) for u in np.arange(6.55, 8.9, .19)]; [beam(c, P(8.92, 3.76, d), P(8.92, 4.76, d), .035, .035, BD) for d in np.arange(.28, 1.7, .19)]
    for a, b in ((6.35, 7.63), (7.63, 8.92)): beam(c, P(a, 4.8, d1), P(b, vr(b) - .2, d1), .06, .06, BD); beam(c, P(a, vr(a) - .2, d1), P(b, 4.8, d1), .06, .06, BD)
    beam(c, P(7.63, 3.7, d1), P(7.63, vr(7.63) - .1, d1), .10, .10, BD); beam(c, P(8.92, 4.8, d0), P(8.92, vr(8.92) - .2, d1), .06, .06, BD); beam(c, P(8.92, vr(8.92) - .2, d0), P(8.92, 4.8, d1), .06, .06, BD)
    TI = (.105, .085, .055); dd = 2.06
    for a, b in ((.02, 7.3), (7.3, 9.35)): W.poly('tile', [P(a, vr(a), dd), P(b, vr(b), dd), P(b, vr(b), 0), P(a, vr(a), 0)], TI, dirt=.6, dens=7); W.poly('trim', [P(a, vr(a) - .07, dd), P(b, vr(b) - .07, dd), P(b, vr(b) - .07, 0), P(a, vr(a) - .07, 0)][::-1], BR, dirt=.4, dens=5); beam(c, P(a, vr(a) - .09, dd), P(b, vr(b) - .09, dd), .04, .24, (.20, .125, .075))
    for u in np.arange(.8, 9.2, .62): beam(c, P(u, vr(u) - .13, .02), P(u, vr(u) - .13, dd - .04), .05, .10, BD)
    G = Frame(W, P(.02, 0, 0)[[0, 2]], P(.02, 0, dd)[[0, 2]], P(0, 0, 0)[1], 1, 'trim', BR); G.box('trim', -.02, dd + .02, 2.66, 2.98, -.05, .02, BR, .3, 'flrtu', dens=7); signfit(c, G, 'ghfunc', .10, 2.70, 1.72, .25, .03, .5); NIGHT and W.pts.append((P(-.25, 2.55, 1.0), WRM, .30)); NIGHT and W.pts.append((P(1.6, 2.55, 1.0), WRM, .55)); NIGHT and W.pts.append((P(7.0, 5.6, 1.0), WRM, .55)); W.put('light', P(1.3, 2.2, 0), Rr.U[[0, 2]], S, S)
    Rr.box('trim', 7.15, 8.05, lo + 3.78, lo + 5.75, 0, .05, (.05, .02, .02), .3, 'flrt', dens=6); [Rr.box('trim', 7.25, 7.95, lo + v0, lo + v0 + .78, .05, .065, (.075, .03, .03), .3, 'flrtu', dens=6) for v0 in (3.92, 4.84)]
    W.solids.append([[float(x) for x in Rr.P(u, 0, d)[[0, 2]]] for u, d in ((.3, -.1), (9.0, -.1), (9.0, 1.86), (.3, 1.86))])
    # the store at the back
    f, y, l3 = c.box4(-2.8, 5.7, -6.8, -3.2, 2.9, 'harl', (.42, .415, .39)); door(c, f[2], 3.5, l3 + .12, 1, 2.1, enter_ := (.05, .06, .07), 4, light=False); flat(c, f, l3 + 2.6, .3); fin(f); lights(c, F, .1, F.W - .1, lo + 3.72, .36); lights(c, Lf, .1, Lf.W - .1, lo + 3.72, .36)
def hiproof(c, f, e, rise, col=SLT, o=.22, ends=None, vcol=UP):
    """a roof hipped wherever it can be, its ridge along the longer side"""
    F, Rr, B, Lf = f; al = F.W >= Rr.W; G, D_ = (F, Rr.W) if al else (Rr, F.W); k = min(D_ / 2, G.W / 2 - .05) * .96; h = tuple(k * q for q in (ends or (1, 1))); l0 = roof(c, G, D_, e, rise, o, .1, 'slate', col, hip=h, vcol=vcol, fasc=False)
    for i, q in enumerate(f): gutter(c, q, -o, q.W + o, l0, o)
    if not h[0]: gable(c, Lf if al else F, rise)
    if not h[1]: gable(c, Rr if al else B, rise)
    return l0
def s_ten11(c):
    """No. 11: a two-storey tenement of brown sandstone, right on the pavement"""
    W = c.w; ST, DR, BRN = (.275, .228, .155), (.305, .255, .175), (.060, .022, .018); f, y, lo = c.box4(-8.2, 8.2, -1.5, 6.6, 5.9, 'rubble', ST, dens=(10, 7, 6, 7)); F, Rr, B, Lf = f; g = lo + .12; e = lo + 5.9
    for u in (1.25, 3.85, 6.35, 9.05, 11.65, 14.15): swin(c, F, u, lo + .98, 1.0, 1.55, DR, .15, .012, 'wins', 'live', BRN, sill=.05, top=.26, mat='plain'); swin(c, F, u, lo + 3.95, 1.0, 1.42, DR, .15, .012, 'wins', 'bed', BRN, sill=.05, top=.24, mat='plain')
    [pipe(c, F, u, lo, e - .1) for u in (5.55, 10.75)]; [door(c, B, u, g, .95, 2.08) for u in (7.6, 12.9)]; [window(c, B, u, lo + v, 1.0, 1.3, 'wins', us, BRN) for u in (1.0, 8.9, 14.6) for v, us in ((1.0, 'kit'), (4.0, 'bath'))]; [swin(c, q, x, lo + 4.0, .8, 1.25, DR, .12, .012, 'wins', 'bath', BRN, sill=.05) for q, x in ((Lf, 5.2), (Rr, 2.4))]
    F.box('plain', -.03, F.W + .03, e - .16, e, 0, .10, DR, .5, 'flrtu', dens=6); fin(f); SL = (.115, .108, .102); pitched(c, f, e, 3.0, 'slate', SL, .20, vcol=DR)
    for q in (Lf, Rr):                                                      # stone skews
        for s in (0, 1): beam(c, q.P(0 if not s else q.W, e + .02, .02), q.P(q.W / 2, e + 3.06, .02), .30, .14, DR, 'plain')
    [chimney(c, F, u, -4.05, e + 2.35, 1.85, 1.9, .75, 'rubble', (.24, .195, .14), n, along=False) for u, n in ((.42, 5), (6.0, 4), (F.W - .42, 5))]
    for R in c.R[1:3]: f2, _, l2 = c.box4(*R, 5.2, 'harl', (.40, .35, .26)); q = f2[2]; window(c, q, q.W / 2 - .45, l2 + 2.6, .9, 1.4, 'wins', 'stair', BRN); [window(c, q, q.W / 2 - .4, l2 + 1.0, .8, 1.0, 'win1', 'bath', BRN) for q in (f2[1], f2[3])]; fin(f2); hiproof(c, f2, l2 + 5.2, min(f2[0].W, f2[1].W) * .42, SL)
    c.xm and lights(c, F, .2, F.W - .2, e - .25, .12)
def s_ten9(c):
    """the roughcast tenement beside it, hipped at the burn end"""
    W = c.w; TN, BG, BRN = (.355, .275, .145), (.165, .125, .080), (.060, .022, .018); f, y, lo = c.box4(-6.6, 6.6, -1.8, 6.0, 5.85, 'dash', TN, dens=(10, 7, 6, 7)); F, Rr, B, Lf = f; g = lo + .12; e = lo + 5.85; [q.zone(0, 0, q.W, lo + .34, 'plain', (.15, .125, .09)) for q in f]; Rr.zone(0, 0, Rr.W, e, 'dash', BG)       # west is the right-hand end
    for u in (.95, 3.95, 7.2, 10.75): swin(c, F, u, lo + 1.0, 1.02, 1.55, tuple(x * 1.12 for x in TN), .10, .015, 'wins', 'live', BRN, sill=.05); swin(c, F, u + .06, lo + 3.95, .92, 1.42, tuple(x * 1.12 for x in TN), .10, .015, 'wins', 'bed', (.05, .05, .055), sill=.05)
    pipe(c, F, F.W - .14, lo, e - .1); pipe(c, F, .2, lo, e - .1); [door(c, B, u, g, .95, 2.08) for u in (2.2, 4.2)]; [window(c, B, u, lo + v, 1.0, 1.3, 'wins', us, BRN) for u in (.6, 9.5, 11.6) for v, us in ((1.0, 'kit'), (4.0, 'bath'))]; [window(c, Lf, 3.0, lo + v, .8, 1.3, 'wins', 'bed', BRN) for v in (1.0, 4.0)]; fin(f)
    SL = (.110, .108, .108); l0 = roof(c, F, Rr.W, e, 2.95, .22, .06, 'slate', SL, hip=(3.6, 0), vcol=(.10, .08, .055), fasc=False); [gutter(c, q, -.2, q.W + .2, l0, .22) for q in (F, B, Lf)]; gable(c, Rr, 2.95, 'dash', BG); [chimney(c, F, u, m, e + h, 1.9, l, .8, 'ashlar', (.24, .19, .125), n, along=a) for u, m, h, l, n, a in ((F.W - .5, -3.9, 2.2, 1.7, 4, False), (4.2, -3.9, 2.3, 1.5, 4, False))]
    R = (-2.6, 4.9, -6.0, -1.8); f2, _, l2 = c.box4(*R, 5.0, 'dash', TN); q = f2[2]; [window(c, q, q.W * x - .5, l2 + v, 1.0, 1.25, 'wins', 'kit', BRN) for x in (.25, .72) for v in (1.0, 3.3)]; [window(c, q, q.W / 2 - .4, l2 + 3.3, .8, 1.1, 'win1', 'bath', BRN) for q in (f2[1], f2[3])]; fin(f2); hiproof(c, f2, l2 + 5.0, 1.9, SL); c.xm and lights(c, F, .2, F.W - .2, e - .25, .12)
# ------------------------------------------------ Hillside Park: buff brick, navy frames and panels, a dark brick base
NV, BB, EB, HPR = (.012, .022, .070), (.435, .315, .175), (.050, .050, .056), (.060, .052, .046)
def strip3(c, F, u, w, segs, d=.05):
    """windows and navy panels stacked in one frame"""
    v0, v1 = segs[0][0], segs[-1][1]; F.box('trim', u - .07, u + w + .07, v0 - .07, v1 + .07, 0, d, NV, .2, 'lrtu', dens=6)
    for x0, x1, y0, y1 in ((u - .07, u, v0 - .07, v1 + .07), (u + w, u + w + .07, v0 - .07, v1 + .07), (u, u + w, v1, v1 + .07), (u, u + w, v0 - .07, v0)): F.q('trim', x0, y0, x1, y1, d, NV, .2, dens=6)
    for a, b, k in segs:
        if k == 'p': F.q('trim', u, a, u + w, b, d - .02, NV, .2, dens=6); [F.box('trim', u + w * t - .012, u + w * t + .012, a, b, d - .02, d, tuple(x * 1.5 for x in NV), .1, 'flr', dens=5) for t in (.5,)]; F.box('trim', u, u + w, b - .035, b, d - .02, d + .012, tuple(x * 1.4 for x in NV), .1, 'ftu', dens=5)
        else: hs = F.holes; F.holes = []; window(c, F, u, a, w, b - a, 'win2' if w > 1.2 else 'win1', k, NV, wall=NV); F.holes = hs + [(u + .012, a + .012, u + w - .012, b - .012)]
def hbase(q, lo, h=1.15): q.zone(0, 0, q.W, lo + h, 'brick', EB); q.box('plain', 0, q.W, lo + h, lo + h + .06, 0, .03, (.10, .10, .11), .4, 'ftu', dens=5)
def s_hpT(c):
    """the twin-gabled blocks"""
    W = c.w; a0, a1, t0, t1 = c.R[0]; m = (a0 + a1) / 2; h = 8.1; bw = (a1 - a0) / 2 - 1.35; fr = []; c.U[0]
    for s in (0, 1):
        A = (a0, a0 + bw) if s == 0 else (a1 - bw, a1); f, y, lo = c.box4(*A, t0, t1, h, 'brick', BB, dens=(9, 7, 6, 7)); F, Rr, B, Lf = f; [hbase(q, lo) for q in f]; x = F.W / 2; rs = F.W / 2 * 1.12
        strip3(c, F, x - .80, 1.6, [(lo + 1.45, lo + 2.75, 'live'), (lo + 2.75, lo + 3.75, 'p'), (lo + 3.75, lo + 5.25, 'live')])
        u0, u1, v0, v1, d = x - 1.45, x + 1.45, lo + 6.15, lo + 7.35, .42; E_ = Frame(W, F.P(u0, 0, d)[[0, 2]], F.P(u1, 0, d)[[0, 2]], F.P(0, 0, 0)[1], 1, 'trim', NV); E_.box('trim', 0, u1 - u0, v0 - .22, v0, -d, 0, NV, .2, 'flru', dens=7); [window(c, E_, .06 + i * .93, v0, .90, v1 - v0, 'winp', 'bed', NV, wall=NV) for i in range(3)] if 0 else None      # the box window under its lead roof
        for i in range(3): p = E_.P(.06 + i * .93 + .45, v0, .0); r = c.rn; lv = r.randrange(7, 14) if NIGHT and r.random() < .6 else 0; pal = r.randrange(5); W.put('winf', p, E_.U[[0, 2]], .90 * S, (v1 - v0) * S, NV, c.r.choice(BED) / 255, NV, (pal * 16 + lv) / 255, n=.10); lv and W.emit.append((np.array([E_.P(.06 + i * .93, v0, .03), E_.P(.96 + i * .93, v0, .03), E_.P(.96 + i * .93, v1, .03), E_.P(.06 + i * .93, v1, .03)]), E_.N, tuple(lv / 15 * .28 * z for z in WARM[pal])))
        E_.box('trim', -.03, u1 - u0 + .03, v0 - .02, v1 + .06, -d, -.035, NV, .2, 'flrtu', dens=6); E_.box('trim', -.03, u1 - u0 + .03, v1, v1 + .10, -d, .02, NV, .2, 'flrtu', dens=6); LD = (.20, .21, .225); W.poly('metal', [E_.P(-.12, v1 + .10, .10), E_.P(u1 - u0 + .12, v1 + .10, .10), E_.P(u1 - u0 - .05, v1 + .80, -d), E_.P(.05, v1 + .80, -d)], LD, dirt=.4, dens=6); [W.poly('metal', t if z else t[::-1], LD, dirt=.4, dens=5) for z, t in ((0, [E_.P(-.12, v1 + .10, .10), E_.P(-.12, v1 + .10, -d), E_.P(.05, v1 + .80, -d)]), (1, [E_.P(u1 - u0 + .12, v1 + .10, .10), E_.P(u1 - u0 + .12, v1 + .10, -d), E_.P(u1 - u0 - .05, v1 + .80, -d)]))]
        out = Lf if s == 0 else Rr; [window(c, out, z, lo + v, .62, .78, 'win1', 'bath', NV) for z in (2.0, out.W - 2.7) for v in (2.0, 4.65, 7.0 - .1)]; [window(c, B, B.W * z - .8, lo + v, 1.6, 1.25, 'win2', us, NV) for z in (.28, .74) for v, us in ((1.4, 'kit'), (3.95, 'live'), (6.5, 'bed'))]; pipe(c, out, .25, lo, lo + h)
        fin(f); k = [gable(c, q, rs) for q in (F, B)]; l0 = roof(c, Lf, F.W, lo + h, rs, .16, .10, 'tile', HPR, vcol=(.045, .045, .05)); gutter(c, Rr, -.1, Rr.W + .1, l0, .16); ring(c, F, x, lo + h + rs * .46, 0, .30, .035, 'plain', (.02, .025, .035), 18); ring(c, F, x, lo + h + rs * .46, .30, .42, .06, 'brick', EB, 18, dep=.06); W.put('aerial', F.P(x, lo + h + rs, -(t1 - t0) * .4), F.U[[0, 2]], S, S) if s else None; fr.append((F, lo))
    f, y, lo = c.box4(a0 + bw, a1 - bw, t0 + .5, t1 - 1.05, h + 1.3, 'brick', BB, dens=(9, 5, 6, 5)); F, Rr, B, Lf = f; hbase(F, lo, 1.0); w = F.W; g = lo + .30; u0 = w / 2 - .85                      # the stair between them
    glaze(c, F, u0, g, 1.7, 3.55, 2, 'inight', .34, NV, .14, door=0, rail=2.2, lc=(1, .86, .62)); F.box('metal', -.05, w + .05, lo + 4.05, lo + 4.24, 0, 1.25, (.14, .145, .155), .3, 'flrtu', dens=6); window(c, F, w / 2 - .32, lo + 5.6, .64, 1.75, 'win1', 'stair', NV); F.box('plain', u0 - .5, u0 + 2.2, lo - .5, lo + .28, 0, 1.6, (.22, .21, .20), .5, 'flrt', dens=6); F.box('plain', u0 - .5, u0 + 2.2, lo - .5, lo + .12, 1.6, 1.95, (.22, .21, .20), .5, 'flrt', dens=6); NIGHT and W.pts.append((F.P(w / 2, lo + 3.8, .7), (1, .86, .62), .6)); W.put('light', F.P(w / 2 + 1.05, lo + 2.6, 0), F.U[[0, 2]], S, S)
    window(c, B, B.W / 2 - .5, lo + 3.4, 1.0, 1.6, 'win1', 'stair', NV); fin(f); flat(c, f, lo + h + 1.0, .3, (.10, .10, .11)); c.xm and lights(c, fr[0][0], .1, fr[0][0].W - .1, fr[0][1] + 7.95, .06)
def unit_c(c, F, x0, lo, flip=False, top=True):
    """half of a long block: big window, slit, two navy strips with the pipe between"""
    X = lambda x, w: x0 + (x if not flip else 10.65 - x - w); f_ = [(lo + .22, lo + 1.12, 'p'), (lo + 1.12, lo + 2.52, 'kit'), (lo + 2.52, lo + 3.42, 'p'), (lo + 3.42, lo + 4.72, 'live'), (lo + 4.72, lo + 5.62, 'p'), (lo + 5.62, lo + 6.92, 'bed')]
    strip3(c, F, X(3.35, 1.95), 1.95, f_); strip3(c, F, X(5.95, 1.95), 1.95, f_); pipe(c, F, X(5.62, .02), lo, lo + 7.2)
    strip3(c, F, X(.55, 2.2), 2.2, [(lo + 3.0, lo + 3.30, 'p'), (lo + 3.30, lo + 5.0, 'live')]); window(c, F, X(1.95, .66), lo + 5.55, .66, 1.45, 'win1', 'bath', NV)
    strip3(c, F, X(8.45, 1.75), 1.75, [(lo + 3.0, lo + 3.30, 'p'), (lo + 3.30, lo + 5.0, 'live')]); window(c, F, X(8.45, .66), lo + 5.55, .66, 1.45, 'win1', 'bath', NV)
    for x, w in ((.75, 1.0), (8.75, 1.0)): door(c, F, X(x, w), lo + .12, w, 2.08, (.36, .135, .035), 4); F.box('plain', X(x, w) - .3, X(x, w) + w + .3, lo + 2.36, lo + 2.46, 0, .55, (.10, .10, .11), .4, 'flrtu', dens=5)
def s_hpL(c):
    """the long low blocks: 21 has two halves, 17 and 22 one, each with a little wing"""
    W = c.w; a0, a1, t0, t1 = c.R[0]; h = 7.35; f, y, lo = c.box4(a0, a1, t0, t1, h, 'brick', BB, dens=(9, 7, 6, 7)); F, Rr, B, Lf = f; [q.zone(0, 0, q.W, lo + 2.62, 'brick', EB) for q in f]; n = 2 if F.W > 16 else 1
    [unit_c(c, F, (F.W - 10.65 * n) / 2 + 10.65 * i, lo, i % 2 == 1) for i in range(n)]
    for q in (Rr, Lf): window(c, q, q.W * .5 - .30, lo + 3.4, .60, 2.3, 'win1', 'stair', NV); window(c, q, q.W * .78 - .3, lo + 1.1, .6, 1.0, 'win1', 'bath', NV)
    k = 4 * n; [window(c, B, B.W * (i + .5) / k - .75, lo + v, 1.5, 1.25, 'win2', us, NV) for i in range(k) for v, us in ((1.0, 'kit'), (3.4, 'live'), (5.75, 'bed'))]; fin(f); rs = (t1 - t0) / 2 * .36; pitched(c, f, lo + h, rs, 'tile', HPR, .18, vcol=(.045, .045, .05)); W.put('aerial', F.P(F.W * .2, lo + h + rs, -(t1 - t0) / 2), F.U[[0, 2]], S, S); [pipe(c, q, .3, lo, lo + h) for q in (B,)]
    for R in c.R[1:2]:                                                      # the wing: a lean-to roof and a round window
        f2, _, l2 = c.box4(*R, 4.4, 'brick', BB); [q.zone(0, 0, q.W, l2 + 2.62, 'brick', EB) for q in f2]; q = f2[0]; west = R[0] > a0; ring(c, q, q.W / 2, l2 + 3.65, 0, .30, .035, 'plain', (.02, .025, .035), 18); ring(c, q, q.W / 2, l2 + 3.65, .30, .42, .06, 'brick', EB, 18, dep=.06); door(c, q, q.W / 2 - .5, l2 + .12, 1.0, 2.08, (.36, .135, .035), 4)
        fin(f2); wd = q.W; hi, l_ = (0, wd) if west else (wd, 0); P = q.P; dp = -(R[3] - R[2]); r1 = 1.5; Z = lambda u: l2 + 4.4 + r1 * (1 - abs(u - hi) / wd); t = [P(0, Z(0), .15), P(wd, Z(wd), .15), P(wd, Z(wd), dp - .15), P(0, Z(0), dp - .15)]; W.poly('tile', t, HPR, dirt=.5, dens=6); [W.poly('brick', v if s else v[::-1], BB, dirt=.4, dens=6) for s, v in ((1, [P(0, l2 + 4.4, 0), P(wd, l2 + 4.4, 0), P(hi, l2 + 5.9, 0)]), (0, [P(0, l2 + 4.4, dp), P(wd, l2 + 4.4, dp), P(hi, l2 + 5.9, dp)]))]
    c.xm and lights(c, F, .1, F.W - .1, lo + h - .12, .22)
def s_hpP(c):
    """the plain three-storey one between"""
    W = c.w; a0, a1, t0, t1 = c.R[0]; h = 7.9; f, y, lo = c.box4(a0, a1, t0, t1, h, 'brick', BB, dens=(9, 7, 6, 7)); F, Rr, B, Lf = f; [hbase(q, lo) for q in f]; sg = [(lo + 1.35, lo + 2.6, 'live'), (lo + 2.6, lo + 3.75, 'p'), (lo + 3.75, lo + 5.05, 'live'), (lo + 5.05, lo + 6.1, 'p'), (lo + 6.1, lo + 7.35, 'bed')]
    [strip3(c, F, x, 1.7, sg) for x in (1.5, F.W - 3.2)]; [window(c, F, x, lo + v, .7, 1.25, 'win1', 'bath', NV) for x in (4.1, F.W - 4.8) for v in (1.35, 3.8, 6.1)]; m = F.W / 2; glaze(c, F, m - .8, lo + .15, 1.6, 2.35, 2, 'inight', .34, NV, .14, door=0, lc=(1, .86, .62)); F.box('metal', m - 1.3, m + 1.3, lo + 2.68, lo + 2.84, 0, 1.0, (.14, .145, .155), .3, 'flrtu', dens=6); [window(c, F, m - .35, lo + v, .7, 1.5, 'win1', 'stair', NV) for v in (3.6, 5.95)]
    for q in (Rr, Lf): [window(c, q, z, lo + v, .62, .78, 'win1', 'bath', NV) for z in (2.4, q.W - 3.0) for v in (2.0, 4.4, 6.6)]
    [window(c, B, B.W * (i + .5) / 4 - .75, lo + v, 1.5, 1.25, 'win2', us, NV) for i in range(4) for v, us in ((1.4, 'kit'), (3.85, 'live'), (6.15, 'bed'))]; fin(f); pitched(c, f, lo + h, 1.9, 'tile', HPR, .18, vcol=(.045, .045, .05)); NIGHT and W.pts.append((F.P(m, lo + 2.5, .6), (1, .86, .62), .5)); c.xm and lights(c, F, .1, F.W - .1, lo + h - .12, .22)
# ------------------------------------------------ the castellated hall
def label(c, F, u, v, w, col, d=.09, drop=.34):
    """a label mould over an opening: a bar with its ends turned down"""
    F.box('plain', u - .16, u + w + .16, v, v + .11, 0, d, col, .5, 'flrtu', dens=6); [F.box('plain', a, a + .15, v - drop, v, 0, d, col, .5, 'flrtu', dens=6) for a in (u - .22, u + w + .07)]; [F.box('plain', a, a + .23, v - drop - .09, v - drop, 0, d + .03, col, .5, 'flrtu', dens=6) for a in (u - .26, u + w + .03)]
def s_hghall(c):
    """Hardgate Hall: warm ashlar front with battlements up the gable, grey rubble behind"""
    W = c.w; ST, RB, DR, CR = (.275, .195, .115), (.142, .123, .099), (.255, .212, .150), (.50, .485, .45); y0 = c.level(0, 0); up_ = .30
    f, y, lo = c.box4(-4.5, 5.0, 1.0, 13.2, 7.3 + up_, 'rubble', RB, dens=(11, 7, 5, 7)); F, Rr, B, Lf = f; F.mat = 'ashlar'; F.col = ST; w = F.W; m = w / 2; b_ = lo + .55 + up_; e = lo + 7.3 + up_; rs = m * .72; [q.zone(0, 0, q.W, lo + .5, 'rubble', tuple(x * .85 for x in RB)) for q in (Rr, Lf)]
    F.box('plain', -.06, w + .06, b_ - .10, b_ + .02, 0, .07, DR, .5, 'flrtu', dens=6)                                           # plinth course
    # the door: four-centred arch, double leaves, hood
    dw, dh = 1.36, 2.35; slabdoor(c, F, m - dw / 2, b_, dw, dh + .30, (.016, .015, .018), 2, .34, 0, DR, 2); W.poly('plain', [F.P(m - dw / 2, b_ + dh + .30, -.20), F.P(m - dw / 2, b_ + dh, -.20), F.P(m - dw / 4, b_ + dh + .22, -.20), F.P(m, b_ + dh + .30, -.20)], DR, dirt=.4, dens=8); W.poly('plain', [F.P(m, b_ + dh + .30, -.20), F.P(m + dw / 4, b_ + dh + .22, -.20), F.P(m + dw / 2, b_ + dh, -.20), F.P(m + dw / 2, b_ + dh + .30, -.20)], DR, dirt=.4, dens=8)
    [F.box('plain', m + s * dw / 2 - (.20 if s < 0 else 0), m + s * dw / 2 + (.20 if s > 0 else 0), b_, b_ + dh + .30, 0, .05, DR, .4, 'flrt', dens=7) for s in (-1, 1)]; F.box('plain', m - dw / 2 - .20, m + dw / 2 + .20, b_ + dh + .30, b_ + dh + .52, 0, .05, DR, .4, 'flrtu', dens=7); label(c, F, m - dw / 2 - .20, b_ + dh + .78, dw + .40, DR, .16, .42); F.box('plain', m - dw / 2 - .3, m + dw / 2 + .3, b_ + dh + .89, b_ + dh + .97, 0, .12, DR, .5, 'flrt', dens=6); lantern(c, F, m - 1.15, b_ + 1.9)
    for x in (m - 2.95, m + 2.95):                                          # narrow lights either side, up and down
        for v, h, board in ((b_ + 1.05, 1.42, (.42, .34, .26)), (b_ + 4.35, 1.75, None)): swin(c, F, x - .29, v, .58, h, DR, .15, .03, 'wins', 'live', CR, board=board, sill=.05); label(c, F, x - .36, v + h + .26, .72, DR, .10, .30)
    u0, v0, h0 = m - .56, b_ + 4.15, 2.75; swin(c, F, u0, v0, 1.12, h0, DR, .17, .04, 'wins', 'live', CR, sill=.06); label(c, F, u0 - .12, v0 + h0 + .50, 1.36, DR, .14, .55)
    for s in (0, 1): ring(c, F, u0 + .28 + .56 * s, v0 + h0 - .06, .16, .28, .06, 'plain', DR, 12, 0, math.pi, dep=.06); F.box('plain', u0 + .52, u0 + .60, v0 + h0 - .55, v0 + h0 + .2, 0, .07, DR, .4, 'flrtu', dens=6)      # a little tracery in its head
    fin(f); [gable(c, q, rs) for q in (F, B)]; SL = (.125, .13, .14); roof(c, Lf, w, e, rs, .10, -.12, 'slate', SL, vcol=DR, fasc=False)
    # skews with battlements, corner piers on corbels, the block at the top
    P = F.P; TH = .42
    for s in (0, 1):
        at = lambda t: (t * m if s == 0 else w - t * m, e + t * rs); a, b = at(0), at(1); beam(c, P(a[0], a[1] + .10, -TH / 2 + .06), P(b[0], b[1] + .10, -TH / 2 + .06), TH, .22, DR, 'plain')
        for i in range(8): t = .20 + .078 * i; x, z = at(t); F.box('ashlar', x - .115, x + .115, z + .12, z + .50, -TH + .06, .06, ST, .5, 'flrt', dens=6); W.poly('ashlar', [P(x + .115, z + .12, -TH + .06), P(x - .115, z + .12, -TH + .06), P(x - .115, z + .50, -TH + .06), P(x + .115, z + .50, -TH + .06)], ST, dirt=.5, dens=5)
        x0, x1 = (-.20, .78) if s == 0 else (w - .78, w + .20); v = e - 1.55; bx = lambda mt, xa, xb, ya, yb, da, db, col: (F.box(mt, xa, xb, ya, yb, da, db, col, .5, 'flrtu', dens=7), W.poly(mt, [P(xb, ya, da), P(xa, ya, da), P(xa, yb, da), P(xb, yb, da)], col, dirt=.5, dens=5))
        bx('ashlar', x0, x1, v, e + .92, -1.0, .20, ST); bx('plain', x0 - .09, x1 + .09, e + .92, e + 1.10, -1.09, .29, DR); bx('plain', x0 - .03, x1 + .03, e + 1.10, e + 1.20, -1.03, .23, DR); [bx('plain', x0 + .05 * j, x1 - .05 * j, v - .13 * (j + 1), v - .13 * j, -.9, .20 - .06 * (j + 1), DR) for j in range(3)]
    ap = e + rs; bx('ashlar', m - .74, m + .74, ap - .42, ap + .42, -.62, .16, ST); bx('plain', m - .84, m + .84, ap + .42, ap + .56, -.72, .26, DR); bx('ashlar', m - .46, m + .46, ap + .56, ap + 1.0, -.52, .12, ST); bx('plain', m - .54, m + .54, ap + 1.0, ap + 1.12, -.60, .20, DR); [F.box('plain', x - .10, x + .10, ap - .78, ap - .42, 0, .14, DR, .5, 'flrtu', dens=6) for x in (m - .55, m - .18, m + .18, m + .55)]; F.box('plain', m - .66, m + .66, ap - .90, ap - .78, 0, .08, DR, .5, 'flrtu', dens=6)
    # the wings behind, and the long back part
    DK = (.17, .055, .028)
    for R, h, al in (((-9.6, 9.6, -2.4, 7.0), 6.7 + up_, 's'), ((-3.4, 3.7, -13.1, -2.4), 5.0 + up_, 't')):
        f2, _, l2 = c.box4(*R, h, 'rubble', RB); q0, q1, q2, q3 = f2; hw = min(q0.W, q1.W) / 2; k2 = hw * .80
        if al == 's':
            for q in (q0, q2): [swin(c, q, x - .29, l2 + v, .58, hh_, DR, .13, .03, 'wins', 'live', DK if v < 3 else (.55, .54, .52), sill=.05) for x in (2.4, q.W - 2.4) for v, hh_ in ((1.55 + up_, 1.40), (4.35 + up_, 1.40))]
            for q in (q1, q3): [swin(c, q, q.W * z - .29, l2 + v, .58, 1.4, DR, .13, .03, 'wins', 'live', (.55, .54, .52), sill=.05) for z in (.28, .72) for v in (1.55 + up_, 4.35 + up_)]
        else: [swin(c, q, q.W * z - .35, l2 + 1.6, .7, 1.7, DR, .13, .03, 'wins', 'live', (.55, .54, .52), sill=.05) for q in (q1, q3) for z in (.2, .5, .8)]; door(c, q2, q2.W / 2 - .5, l2 + .12, 1.0, 2.1, DK, 4)
        fin(f2); G = (q1, q3) if al == 's' else (q0, q2); [gable(c, q, k2) for q in G]; roof(c, q0 if al == 's' else q3, 2 * hw, l2 + h, k2, .16, -.10, 'slate', SL, vcol=DR, fasc=True); gutter(c, q2 if al == 's' else q1, 0, (q2 if al == 's' else q1).W, l2 + h - .13, .16)
        for q in G: [beam(c, q.P(0 if not s else q.W, l2 + h + .08, -.16), q.P(q.W / 2, l2 + h + k2 + .10, -.16), .36, .18, DR, 'plain') for s in (0, 1)]; al == 's' and beam(c, q.P(q.W / 2, l2 + h + k2 + .1, -.16), q.P(q.W / 2, l2 + h + k2 + .85, -.16), .22, .22, DR, 'plain')
    c.gate = F; lights(c, F, .9, w - .9, e - 1.75, .12)
def s_exchange(c):
    """the white building at Waulkmill Lane: painted render, a stair tower, grey sheeting on top and a square chimney"""
    W = c.w; WT, SH, CL, FR = (.60, .60, .585), (.36, .37, .38), (.40, .41, .42), (.20, .21, .225); f, y, lo = c.box4(-20.4, 15.1, -6.1, 5.8, 7.4, 'dash', WT, dens=(8, 6, 6, 6)); F, Rr, B, Lf = f; [q.zone(0, 0, q.W, lo + .55, 'plain', (.30, .28, .25)) for q in f]; U0 = 22.2                 # the tower starts here
    def pair(q, x, v, h, w=.62, n=1): [(window(c, q, x + i * .74, v, w, h, 'win1', 'stair' if c.r.random() < .3 else 'kit', FR), q.box('plain', x + i * .74 - .06, x + i * .74 + w + .06, v - .10, v, 0, .07, SH, .4, 'flrtu', dens=5)) for i in range(n)]
    for i in range(9): x = 1.0 + i * 2.32; pair(F, x, lo + 1.25, 1.65); pair(F, x + .95, lo + 1.25, 1.65); pair(F, x, lo + 4.45, 1.95); pair(F, x + .95, lo + 4.45, 1.95)
    for x in (28.6, 32.2): pair(F, x, lo + 4.9, 1.25, .8); pair(F, x + (0 if x < 30 else .4), lo + 1.5, 1.25, .8, 2 if x > 30 else 1)
    for q in (B, Lf, Rr): k = max(2, int(q.W / 3.4)); [pair(q, q.W * (i + .5) / k - .4, lo + v, 1.5, .8) for i in range(k) for v in (1.3, 4.6)]
    [q.box('plain', -.06, q.W + .06, lo + 3.75, lo + 3.88, 0, .05, SH, .3, 'flrtu', dens=5) for q in (F,)]; fin(f); flat(c, f, lo + 7.0, .4, SH)
    ft, _, l1 = c.box4(1.8, 6.8, 2.5, 7.8, 9.9, 'dash', WT); T_, tr, tb, tl = ft                                                  # the tower
    [q.zone(0, l1 + 7.6, q.W, l1 + 9.9, 'vclad', CL) for q in ft]; glaze(c, T_, .55, l1 + 3.5, 1.5, 3.9, 2, 'inight', .30, FR, .10, rail=1.9, lc=(1, .86, .62)); T_.holes.append((.45, l1 + .75, 2.35, l1 + 3.05)); T_.q('plain', .45, l1 + .75, 2.35, l1 + 3.05, -1.1, (.05, .05, .055), .3, dens=6); T_.q('trim', .75, l1 + .75, 1.75, l1 + 2.85, -1.08, (.03, .04, .05), .2, dens=6); [W.poly('plain', q, (.28, .28, .28), dirt=.4, dens=6) for q in ([T_.P(.45, l1 + .75, -1.1), T_.P(.45, l1 + .75, 0), T_.P(.45, l1 + 3.05, 0), T_.P(.45, l1 + 3.05, -1.1)], [T_.P(2.35, l1 + .75, 0), T_.P(2.35, l1 + .75, -1.1), T_.P(2.35, l1 + 3.05, -1.1), T_.P(2.35, l1 + 3.05, 0)], [T_.P(.45, l1 + 3.05, 0), T_.P(2.35, l1 + 3.05, 0), T_.P(2.35, l1 + 3.05, -1.1), T_.P(.45, l1 + 3.05, -1.1)], [T_.P(.45, l1 + .75, -1.1), T_.P(2.35, l1 + .75, -1.1), T_.P(2.35, l1 + .75, 0), T_.P(.45, l1 + .75, 0)][::-1])]
    c.doors.append((T_.P(1.4, 0, 0)[[0, 2]], T_.N[[0, 2]].copy(), False)); steps(c, T_, .45, l1 + .75, 1.9, 6, .30); [beam(c, T_.P(x, l1 + 1.6, .1), T_.P(x, l1 + .75, 1.9), .04, .04, (.03, .03, .032), 'metal') for x in (.5, 2.3)]; [beam(c, T_.P(x, l1 + a, d), T_.P(x, l1 - .2, d), .04, .04, (.03, .03, .032), 'metal') for x in (.5, 2.3) for a, d in ((1.6, .1), (1.18, 1.0), (.78, 1.85))]; fin(ft)
    NIGHT and W.pts.append((T_.P(1.4, l1 + 2.8, -.4), (1, .9, .72), .35)); Pt = T_.P; W.poly('metal', [Pt(-.15, l1 + 9.9, .15), Pt(T_.W + .15, l1 + 9.4 + .5, .15), Pt(T_.W + .15, l1 + 10.7, -tr.W - .1), Pt(-.15, l1 + 10.7, -tr.W - .1)], (.20, .21, .215), dirt=.4, dens=5); [W.poly('vclad', t, CL, dirt=.4, dens=6) for t in ([tr.P(0, l1 + 9.9, 0), tr.P(tr.W, l1 + 9.9, 0), tr.P(tr.W, l1 + 10.7, 0)], [tl.P(0, l1 + 9.9, 0), tl.P(tl.W, l1 + 9.9, 0), tl.P(0, l1 + 10.7, 0)], [tb.P(0, l1 + 9.9, 0), tb.P(tb.W, l1 + 9.9, 0), tb.P(tb.W, l1 + 10.7, 0), tb.P(0, l1 + 10.7, 0)])]
    f3, _, l3 = c.box4(5.0, 14.4, -5.4, 2.2, 3.4, 'vclad', CL, y=y + 6.3 * S); [setattr(q, 'lo', 0) for q in f3]; q = f3[0]; [window(c, q, 2.6 + i * 1.5, l3 + .95, 1.1, .9, 'win2', 'kit', FR) for i in range(2)]; fin(f3); [gable(c, z, 1.5) for z in (f3[1], f3[3])]; roof(c, q, f3[1].W, l3 + 3.4, 1.5, .15, .08, 'metal', (.22, .23, .235), vcol=CL)
    chimney(c, F, 29.0, -1.3, lo + 6.9, 6.0, 1.15, 1.15, 'dash', (.56, .56, .54), 1); f4, _, l4 = c.box4(15.7, 21.3, -8.0, -.8, 4.2, 'dash', WT); [pair(q, q.W * .3, l4 + 2.0, 1.2, .9, 2) for q in f4]; fin(f4); flat(c, f4, l4 + 3.9, .3, SH); lights(c, T_, .1, T_.W - .1, l1 + 7.6, .06)
def s_tyres(c):
    """the dark units on the south side: a takeaway next to the burn, then the tyre place and the garages"""
    W = c.w; DKC, WT = (.040, .042, .048), (.60, .60, .585); cx = c.b['cen'][0]; big = cx > 366; SPL = [(4.3, 15.5, -7.7, 7.7, 'take'), (-15.5, 4.3, -1.6, 7.7, 'tyres')] if big else [(*c.R[0], 'garage')]
    F0 = Frame(TW(0), c.pt(-1, 0), c.pt(1, 0), 0, 1, 'plain', UP); east = F0.U[0] > 0
    if big and not east: SPL = [(*c.R[0][:2], c.R[0][2], c.R[0][3], 'tyres'), *[(*r, 'plain') for r in c.R[1:]]]
    for a0, a1, t0, t1, k in SPL:
        h = {'take': 4.0, 'tyres': 4.3, 'garage': 3.9, 'plain': 3.7}[k]; f, y, lo = c.box4(a0, a1, t0, t1, h, 'clad' if k != 'garage' else 'harl', DKC if k != 'garage' else (.46, .46, .45)); F, Rr, B, Lf = f; g = lo + .10
        if k in ('take', 'tyres'):
            n = max(2, int(F.W / 5.2)); w = F.W / n; 
            for i in range(n):
                u = i * w
                if k == 'tyres' and i == 0 and big: F.zone(u + .25, 0, u + w - .25, lo + 2.95, 'harl', WT); glaze(c, F, u + .5, lo + .8, w - 2.2, 1.9, 3, 'icafe', .55, (.02, .02, .022), lc=WRM, span=3); door(c, F, u + w - 1.35, g, .95, 2.1, (.02, .02, .022), 4); F.box('trim', u + .1, u + w - .1, lo + 3.0, lo + 3.7, 0, .14, (.016, .016, .018), .2, 'flrtu', dens=7); signfit(c, F, 'gtake', u + .3, lo + 3.05, w - .6, .60, .15, .6); continue
                if i == 1: glaze(c, F, u + .5, lo + .15, w - 1.0, 2.55, 3, 'inight', .42, (.02, .02, .022), door=1, span=3)
                else: shutterb(c, F, u + w / 2 - 1.8, g, 3.6, 3.0, (.05, .052, .058) if i % 2 else (.32, .33, .34))
            m0 = w if k == 'tyres' and big else 0; m = F.W; F.box('trim', m0 + .1, m - .1, lo + 3.2, lo + 4.0, 0, .16, (.014, .014, .016), .2, 'flrtu', dens=8); signfit(c, F, 'gtyres' if k == 'tyres' else 'gtake', m0 + .5, lo + 3.25, min(m - m0 - 1, 7.), .70, .17, .75)
        elif k == 'garage':
            n = max(2, int(F.W / 5.5)); w = F.W / n
            for i in range(n): u = i * w; s, cl = [('gmot', (.03, .24, .05)), ('gparts', (.02, .06, .24))][i % 2]; shutterb(c, F, u + w / 2 - 1.7, g, 3.4, 2.75, [(.30, .31, .32), (.03, .08, .22)][i % 2]); F.box('trim', u + .15, u + w - .15, lo + 2.95, lo + 3.6, 0, .14, cl, .2, 'flrtu', dens=7); signfit(c, F, s, u + .3, lo + 2.98, w - .6, .60, .15, .55)
        [glaze(c, q, q.W * .5 - 1.0, lo + 1.5, 2.0, 1.1, 2, 'inight', .05, (.05, .05, .055)) for q in f[1:] if q.W > 5 and c.open(q, q.W / 2, 2)]; fin(f); flat(c, f, lo + h - .35, .35, (.05, .05, .055), (.07, .07, .072)); NIGHT and [W.pts.append((F.P(u, lo + 2.9, .6), COOL, .4)) for u in np.arange(2.5, F.W - 1, 5)]
SPEC.update(goldenhill=s_goldenhill, ten11=s_ten11, ten9=s_ten9, hpT=s_hpT, hpL=s_hpL, hpP=s_hpP, hghall=s_hghall, exchange=s_exchange, tyres=s_tyres)

# ================================================= the places people know: churches, schools, shops, pubs, the garage
import json as _json
SG = _json.load(open(TMP + 'signs.json')) if os.path.exists(TMP + 'signs.json') else {}
BUF, BRB, PRP, CON, DKG, CRM = (.47, .36, .22), (.30, .165, .11), (.165, .062, .055), (.40, .385, .355), (.035, .037, .042), (.62, .575, .46)
COPPER, STN, OAK = (.20, .36, .28), (.47, .41, .30), (.33, .17, .055)
def sheet(c, F, n, u0, v0, u1, v1, d=.02, mat='sign', lit=0., occ=True):
    a = SG[n]; k = (lit,) * 3 if np.ndim(lit) == 0 else tuple(lit)
    if not NIGHT: k = (0, 0, 0)
    F.q(mat, u0, v0, u1, v1, d, k, 0, uv=[(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])], dens=10, occ=occ)
    if NIGHT and max(k) > .08: c.w.emit.append((np.array([F.P(u0, v0, d + .02), F.P(u1, v0, d + .02), F.P(u1, v1, d + .02), F.P(u0, v1, d + .02)]), F.N, tuple(x * (1. if mat == 'glass' else .45) for x in k)))
def signfit(c, F, n, u, v, w, h, d, lit=.45):
    """the sign as large as fits a space, centred"""
    r = SG[n][4]; sw = min(w, h * r); sh = sw / r; x, y = u + (w - sw) / 2, v + (h - sh) / 2; sheet(c, F, n, x, y, x + sw, y + sh, d, lit=lit)
COOL, WRM = (1, .93, .80), (1, .74, .42)
def glaze(c, F, u, v, w, h, n, ins='inight', lit=0., frame=DKG, dep=.12, door=None, rail=None, lc=COOL, span=1, mul=.05):
    """a glazed opening: n panes, the inside spread over `span` panes at a time, door = index of the pane that opens"""
    F.holes.append((u, v, u + w, v + h)); d = -dep; W = c.w; par = W.patch(F.P(u, v, d + .06), F.U * w * S, Y * h * S, 9); b = lambda a, e, g, q, z=.06: F.box('trim', a, e, g, q, d - .02, d + z, frame, .2, 'flrtu', par=par, occ=False); k = mul
    for p in ([(F.P(u, v, d), F.P(u, v, 0), F.P(u, v + h, 0), F.P(u, v + h, d))[::-1], (F.P(u + w, v, d), F.P(u + w, v, 0), F.P(u + w, v + h, 0), F.P(u + w, v + h, d)), (F.P(u, v + h, 0), F.P(u + w, v + h, 0), F.P(u + w, v + h, d), F.P(u, v + h, d))[::-1]]): W.poly(F.mat, p, F.col, dirt=.3, dens=6)
    F.box('plain', u, u + w, v - .06, v, d, .05, (.42, .41, .38), .5, 'ft', dens=6); b(u, u + w, v, v + k + .02); b(u, u + w, v + h - k, v + h)
    for i in range(n + 1): x = u + (w - k) * i / n; b(x, x + k, v, v + h)
    if rail: b(u, u + w, v + rail, v + rail + k)
    a = SG[ins]; col = tuple(lit * x for x in lc) if NIGHT else (0, 0, 0); off = c.r.randrange(span)
    for i in range(n):
        x0, x1 = u + (w - k) * i / n + k, u + (w - k) * (i + 1) / n; f0 = ((i + off) % span) / span; f1 = f0 + 1 / span; A0, A1 = a[0] + (a[2] - a[0]) * f0, a[0] + (a[2] - a[0]) * f1; F.q('glass', x0, v + k, x1, v + h - k, d, col, 0, uv=[(A0, a[1]), (A1, a[1]), (A1, a[3]), (A0, a[3])], dens=9)
        if door == i: b(x0, x1, v + 2.05, v + 2.12); F.box('metal', x1 - .16, x1 - .12, v + .85, v + 1.35, d + .05, d + .09, (.5, .5, .5), 0, dens=4, occ=False); c.doors.append((F.P((x0 + x1) / 2, 0, 0)[[0, 2]], F.N[[0, 2]].copy(), False)); b(x0, x1, v, v + .16)
    if NIGHT and max(col) > .04: W.emit.append((np.array([F.P(u, v, .02), F.P(u + w, v, .02), F.P(u + w, v + h, .02), F.P(u, v + h, .02)]), F.N, tuple(.75 * x for x in col)))
def shutterb(c, F, u, v, w, h, col=(.42, .43, .44), dep=.1): F.holes.append((u, v, u + w, v + h)); F.q('shut', u, v, u + w, v + h, -dep, col, .6, dens=6); F.box('trim', u, u + w, v + h - .3, v + h, -dep, .03, tuple(x * .85 for x in col), .4, 'fu', dens=6); [c.w.poly(F.mat, q, F.col, dirt=.3, dens=5) for q in ([F.P(u, v, -dep), F.P(u, v + h, -dep), F.P(u, v + h, 0), F.P(u, v, 0)], [F.P(u + w, v, 0), F.P(u + w, v + h, 0), F.P(u + w, v + h, -dep), F.P(u + w, v, -dep)])]
def band(c, F, v0, v1, d, mat, col, u0=-.0, u1=0., dirt=.3, faces='flrtu'): F.box(mat, u0, F.W + u1, v0, v1, 0, d, col, dirt, faces, dens=6)
def flat(c, f, h, par=.45, cop=(.36, .35, .33), felt=(.085, .085, .085), over=.05):
    """parapet roof over four frames whose walls run up to h + par (above lo)"""
    F = f[0]; L, D_ = F.W, f[1].W; P = F.P; W = c.w; W.poly('felt', [P(.0, h, 0), P(L, h, 0), P(L, h, -D_), P(0, h, -D_)], felt, dirt=.3, dens=4)
    for q in f:
        q.box('plain', -over, q.W + over, h + par, h + par + .07, -.26, over, cop, .5, 'flrt', dens=5); W.poly('plain', [q.P(q.W, h, -.22), q.P(0, h, -.22), q.P(0, h + par + .07, -.24), q.P(q.W, h + par + .07, -.24)], tuple(x * .7 for x in cop), dirt=.5, dens=4)
def over(c, f, h, o=.35, t=.28, fas=UP, felt=(.085, .085, .085), sof=(.55, .55, .53)):
    """a flat roof that oversails, with a fascia board"""
    F = f[0]; L, D_ = F.W, f[1].W; P = F.P; W = c.w; W.poly('felt', [P(-o, h + t, o), P(L + o, h + t, o), P(L + o, h + t, -D_ - o), P(-o, h + t, -D_ - o)], felt, dirt=.3, dens=4)
    for q in f: q.box('trim', -o, q.W + o, h, h + t, 0, o, fas, .3, 'fu', dens=6)
def pitched(c, f, e, rise, mat, col, o=.4, along='s', vcol=UP, fasc=True):
    F, Rr, B, Lf = f
    if along == 's': [gable(c, q, rise) for q in (Lf, Rr)]; l0 = roof(c, F, Rr.W, e, rise, o, .2, mat, col, vcol=vcol, fasc=fasc); fasc and gutter(c, B, -.2, B.W + .2, l0, o)
    else: [gable(c, q, rise) for q in (F, B)]; l0 = roof(c, Lf, F.W, e, rise, o, .2, mat, col, vcol=vcol, fasc=fasc); fasc and gutter(c, Rr, -.2, Rr.W + .2, l0, o)
    return l0
def fin(f): [q.finish() for q in f]
def plinth(f, lo, h=.2, col=(.21, .20, .19)): [q.zone(0, 0, q.W, lo + h, 'plain', col) for q in f]
def steps(c, F, u, v, w, n=6, tr=.32, col=(.38, .365, .33)):
    """a flight down from a door whose sill is at v, as far as the ground needs"""
    for i in range(n):
        top = v - .16 * i; d1 = .55 + tr * i; d0 = 0 if i == 0 else d1 - tr; g_ = F.P(u + w / 2, 0, d1)[[0, 2]]; gy = (hgt.h1(*g_) + KH - F.P(0, 0, 0)[1]) / S
        F.box('plain', u, u + w, max(gy - .25, top - .8), top, 0, d1, col, .5, 'flrt', dens=6)
        if top - gy < .20: break
def lantern(c, F, u, v): c.w.put('light', F.P(u, v, 0), F.U[[0, 2]], S, S); NIGHT and c.w.pts.append((F.P(u, v, .25), (1, .72, .40), .5))
def ring(c, F, u, v, r0, r1, d, mat, col, n=20, a0=0, a1=2 * math.pi, dep=0.):
    for i in range(n):
        a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; q = [F.P(u + r0 * math.cos(a), v + r0 * math.sin(a), d), F.P(u + r1 * math.cos(a), v + r1 * math.sin(a), d), F.P(u + r1 * math.cos(b), v + r1 * math.sin(b), d), F.P(u + r0 * math.cos(b), v + r0 * math.sin(b), d)]; c.w.poly(mat, q, col, dirt=.3, dens=8)
        if dep: c.w.poly(mat, [F.P(u + r1 * math.cos(b), v + r1 * math.sin(b), d), F.P(u + r1 * math.cos(a), v + r1 * math.sin(a), d), F.P(u + r1 * math.cos(a), v + r1 * math.sin(a), d - dep), F.P(u + r1 * math.cos(b), v + r1 * math.sin(b), d - dep)][::-1], col, dirt=.3, dens=5)
def cross3(c, p, U, h, w, t, col, mat='trim'):
    F = Frame(c.w, p[[0, 2]] - U * .5 * S, p[[0, 2]] + U * .5 * S, p[1], 1, mat, col); a = t / 2
    for q in ((.5 - a, .5 + a, 0, h), (.5 - w / 2, .5 + w / 2, h * .66, h * .66 + t)): F.box(mat, *q, -a, a, col, .1, 'flrtu', dens=6); c.w.poly(mat, [F.P(q[1], q[2], -a), F.P(q[0], q[2], -a), F.P(q[0], q[3], -a), F.P(q[1], q[3], -a)], col, dens=6)
def lights(c, F, u0, u1, v, d=.02): NIGHT and eaves_lights(c, F, u0, u1, v, d)
# ------------------------------------------------ St Mary's
def s_stmary(c):
    r = c.r; W = c.w; BK = dict(mat='brick', col=PRP); G = COPPER
    f, y, lo = c.box4(-16.9, 13.0, -4.3, 10.3, 8.2, **BK); F, Rr, B, Lf = f; plinth(f, lo, .4, (.27, .245, .20)); e = lo + 8.2
    for q in (F, B):
        n = 6
        for i in range(n):
            u = q.W * (i + .5) / n
            if q is B and i == 0: continue
            q.box('harl', u - .72, u + .72, lo + 2.2, lo + 2.4, 0, .10, STN, .4, dens=6); glaze(c, q, u - .55, lo + 2.4, 1.1, 4.3, 1, 'istain', .42, (.12, .10, .09), .22, lc=(1, .86, .66)); q.box('harl', u - .72, u + .72, lo + 6.7, lo + 6.95, 0, .10, STN, .4, dens=6)
            if i: q.box('brick', q.W * i / n - .28, q.W * i / n + .28, 0, lo + 7.1, 0, .35, PRP, .5, 'flrt', dens=5)
    fin(f); pitched(c, f, e, 3.9, 'metal', G, .45, vcol=(.16, .28, .22))
    # the front block, across the east end, with the gable over the doors
    f, y, lo = c.box4(13.0, 18.4, -9.7, 7.9, 5.4, **BK); F, R_, B, L_ = f; plinth(f, lo, .4, (.27, .245, .20)); Wd = R_.W; m = Wd * .43
    [glaze(c, R_, u - .35, lo + 1.5, .7, 2.5, 1, 'istain', .32, (.12, .10, .09), .2, lc=(1, .86, .66)) for u in (Wd * .08, Wd * .16, Wd * .78, Wd * .90)]; flat(c, f, lo + 4.8, .5, G); fin(f)
    p0, p1 = R_.P(m - 4.7, 0, .5), R_.P(m + 4.7, 0, .5); g = Frame(W, p0[[0, 2]], p1[[0, 2]], y + KH - lo * S, lo + 9.6, 'brick', PRP, .45, 9); g.lo = lo; gs = [g, Frame(W, p1[[0, 2]], (p1 - R_.N * 6 * S)[[0, 2]], y + KH - lo * S, lo + 9.6, 'brick', PRP, .45, 5), Frame(W, (p0 - R_.N * 6 * S)[[0, 2]], p0[[0, 2]], y + KH - lo * S, lo + 9.6, 'brick', PRP, .45, 5)]; [q.zone(0, 0, q.W, lo + .4, 'plain', (.27, .245, .20)) for q in gs]; e = lo + 9.6; H_ = 4.7 * .92; u = g.W / 2
    W.poly('brick', [g.P(0, e, 0), g.P(g.W, e, 0), g.P(u, e + H_, 0)], PRP, dirt=.4, dens=8, off=g.off)
    for s in (-1, 1): a = u + s * (g.W / 2 + .22); q = [g.P(a, e - .2, .25), g.P(a, e - .2, -6.0), g.P(u, e + H_ + .05, -6.0), g.P(u, e + H_ + .05, .25)]; W.poly('metal', q if s > 0 else q[::-1], G, dirt=.4, dens=5); q = [g.P(a, e - .42, .27), g.P(u, e + H_ - .22, .27), g.P(u, e + H_ + .06, .27), g.P(a, e - .18, .27)]; W.poly('harl', q if s < 0 else q[::-1], STN, dirt=.4, dens=6)
    g.holes.append((u - 1.05, lo + .3, u + 1.05, lo + 3.2)); [g.box('harl', a, b, lo, lo + 3.75, 0, .32, STN, .3, 'flrt', dens=9) for a, b in ((u - 1.95, u - 1.05), (u + 1.05, u + 1.95))]; g.box('harl', u - 1.95, u + 1.95, lo + 3.2, lo + 3.9, 0, .36, STN, .3, 'flrtu', dens=9); W.poly('harl', [g.P(u - 1.95, lo + 3.9, .34), g.P(u + 1.95, lo + 3.9, .34), g.P(u, lo + 4.9, .34)], STN, dirt=.3, dens=9)
    for s in (0, 1):
        a = u - 1.03 + s * 1.04; g.box('trim', a, a + 1.02, lo + .3, lo + 3.18, -.2, -.12, OAK, .2, 'flr', dens=9)
        for i in range(3): g.box('trim', a + .12, a + .90, lo + .45 + i * .92, lo + 1.22 + i * .92, -.12, -.09, tuple(x * 1.15 for x in OAK), .2, 'flrtu', dens=7, occ=False)
    g.box('trim', u - .12 if 0 else u + .06, u + .11, lo + 1.2, lo + 1.65, -.1, -.03, (.5, .42, .2), 0, dens=5, occ=False); c.doors.append((g.P(u, 0, 0)[[0, 2]], g.N[[0, 2]].copy(), True)); lantern(c, g, u - 2.3, lo + 2.7); lantern(c, g, u + 2.3, lo + 2.7)
    steps(c, g, u - 1.7, lo + .3, 3.4); v = lo + 8.0; ring(c, g, u, v, 1.25, 1.62, .10, 'harl', STN, 24, dep=.1); ring(c, g, u, v, 0, 1.25, .015, 'glass' if 0 else 'plain', (.07, .075, .09), 24)
    for a, b, e0, e1 in ((-.13, .13, -1.25, 1.25), (-1.25, 1.25, .18, .44)): g.box('harl', u + a, u + b, v + e0, v + e1, 0, .09, STN, .3, 'flrt', dens=8)
    NIGHT and [W.pts.append((g.P(u + x, v + z, .3), (.55, .68, 1), .22)) for x, z in ((-.8, .6), (.8, -.5))]
    g.box('harl', u - .5, u + .5, lo + 5.35, lo + 5.5, 0, .32, STN, .4, 'flrtu', dens=8); W.cyl('plain', g.P(u, lo + 5.5, .16), g.P(u, lo + 6.25, .16), .17 * S, .10 * S, (.66, .65, .62), 8, dens=8); W.cyl('plain', g.P(u, lo + 6.25, .16), g.P(u, lo + 6.46, .16), .075 * S, .06 * S, (.66, .65, .62), 8, True); fin(gs); cross3(c, g.P(u, e + H_ + .02, .1), g.U[[0, 2]], 1.5, .9, .12, (.62, .60, .55))
    # the campanile
    f, y, lo = c.box4(8.9, 13.0, -9.7, -5.4, 19.5, **BK, dens=(6, 6, 6, 6)); H_ = lo + 19.5
    for q in f:
        m = q.W / 2; q.zone(0, H_ - 1.0, q.W, H_, 'harl', STN)
        for z0, z1, w in ((8.5, 11.0, .34), (13.6, 17.6, .55)): 
            for x in ((m - .65, m + .65) if z0 > 12 else (m,)): q.holes.append((x - w / 2, lo + z0, x + w / 2, lo + z1)); q.q('plain', x - w / 2, lo + z0, x + w / 2, lo + z1, -.25, (.03, .03, .035), 0, dens=4); q.box('harl', x - w / 2 - .1, x + w / 2 + .1, lo + z0 - .15, lo + z0, -.2, .06, STN, .4, 'flrt', dens=5)
        q.box('plain', -.15, q.W + .15, H_, H_ + .22, -.3, .15, STN, .4, 'flrtu', dens=5)
    fin(f); F = f[0]; ap = F.P(F.W / 2, H_ + 2.1, -f[1].W / 2); [W.poly('metal', [q.P(-.1, H_ + .22, .1), q.P(q.W + .1, H_ + .22, .1), ap], G, dirt=.3, dens=5) for q in f]; cross3(c, ap - Y * .1, F.U[[0, 2]], 1.9, 1.0, .10, (.06, .06, .065), 'metal')
    for R in ((-16.9, -12.6, -12.4, -4.3), (-18.4, -16.9, -2.3, 7.9)): f, y, lo = c.box4(*R, 3.4, **BK); [window(c, q, q.W / 2 - .5, lo + 1.2, 1.0, 1.4, 'win1', 'kit') for q in f[:1] + f[2:]]; flat(c, f, lo + 3.0, .4, G); fin(f)
def s_stmaryhall(c):
    f, y, lo = c.box4(-13.8, 13.8, -6.3, 6.3, 4.3, 'brick', (.21, .09, .07)); F, Rr, B, Lf = f; plinth(f, lo)
    for q in (F, B): [glaze(c, q, q.W * (i + .5) / 6 - 1.1, lo + 1.5, 2.2, 1.9, 3, 'iclass', .35 if i in (1, 2, 3) else .05, UP, lc=WRM, rail=1.3, span=3) for i in range(6) if q is B or i != 5]
    door(c, F, F.W * .917 - .8, lo + .12, 1.6, 2.3, (.05, .14, .09), 4); canopy(c, F, F.W * .917, lo + 2.7, 2.6, 1.3, (.20, .21, .22), True, 'metal'); lantern(c, F, F.W * .917 - 1.2, lo + 2.2); fin(f); pitched(c, f, lo + 4.3, 2.9, 'metal', (.24, .25, .26), .4)
# ------------------------------------------------ schools
def ribbon_(c, F, v, h, n, ins='iclass', lit=.35, pan=None, frame=UP, m=.7, p=.45, mull=None, skip=()):
    if c.b['kind'] in ('sp_school', 'sp_nursery'): p = .07
    """a run of classroom windows with coloured panels under them"""
    w = (F.W - 2 * m) / n; k = mull or max(2, int(w / 1.15))
    for i in range(n):
        if i in skip: continue
        u = m + i * w + .15; glaze(c, F, u, v, w - .3, h, k, ins, (lit if c.r.random() < p else .03), frame, lc=WRM, rail=h * .68, span=k)
        if pan: F.box('trim', u, u + w - .3, v - .95, v - .08, 0, .05, pan[i % len(pan)], .3, 'flrt', dens=6)
def s_carleith(c):
    r = c.r; WH = (.70, .70, .67); f, y, lo = c.box4(-42.8, 30.6, -16, 16, 3.9, 'harl', WH, dens=(6, 5, 5, 5)); F, Rr, B, Lf = f; plinth(f, lo, .45, (.22, .12, .09)); bl = (.05, .12, .26)
    ribbon_(c, F, lo + 1.25, 1.9, 11, pan=None, frame=(.10, .11, .12), skip=(5,)); [ribbon_(c, q, lo + 1.25, 1.9, n, frame=(.10, .11, .12)) for q, n in ((B, 11), (Lf, 5), (Rr, 3))]; u = F.W * .5; glaze(c, F, u - 2.4, lo + .15, 4.8, 3.0, 4, 'iclass', .22, bl, door=1, span=4, lc=WRM); flat(c, f, lo + 3.9 - .5, .5, (.12, .12, .125)); [band(c, q, lo + 3.35, lo + 3.9, .08, 'trim', (.10, .11, .12)) for q in f]; signfit(c, F, 'carleith', u + 3.4, lo + 2.65, 5.2, .6, .1, .15); canopy(c, F, u, lo + 3.35, 5.6, 1.8, (.10, .11, .12), True, 'metal'); fin(f); lantern(c, F, u - 2.8, lo + 2.4)
    f, y, lo = c.box4(-20, 8, -8, 6, 7.6, 'clad', (.60, .61, .60), dens=(4, 4, 4, 4), y=y); [ribbon_(c, q, lo + 5.2, 1.3, max(2, int(q.W / 5)), 'inight', .05, frame=(.10, .11, .12)) for q in f]; flat(c, f, lo + 7.3, .3, (.12, .12, .125)); fin(f)
    f, y, lo = c.box4(30.6, 42.8, -5, 16, 5.6, 'brick', BRB); ribbon_(c, f[0], lo + 3.4, 1.4, 4, frame=UP); flat(c, f, lo + 5.1, .5); fin(f); lights(c, F, 1, F.W - 1, lo + 3.9, .1)
def s_stmaryps(c):
    r = c.r; f, y, lo = c.box4(-13.5, 32.3, -7.4, 19.7, 7.2, 'brick', (.36, .23, .15), dens=(6, 5, 5, 5)); F, Rr, B, Lf = f; plinth(f, lo); P_ = [(.05, .13, .30), (.62, .60, .52)]; u = F.W * .28
    for j in (0, 1): ribbon_(c, F, lo + 1.25 + j * 3.4, 1.75, 7, pan=P_, skip=(2,) if not j else ()); ribbon_(c, B, lo + 1.25 + j * 3.4, 1.75, 7, pan=P_); ribbon_(c, Lf, lo + 1.25 + j * 3.4, 1.75, 4, pan=P_); ribbon_(c, Rr, lo + 1.25 + j * 3.4, 1.75, 4, pan=P_)
    u = .7 + (F.W - 1.4) / 7 * 2.5; glaze(c, F, u - 2.2, lo + .15, 4.4, 2.7, 4, 'iclass', .20, (.05, .10, .26), door=2, lc=WRM, span=4); canopy(c, F, u, lo + 3.0, 5.4, 2.0, (.05, .10, .26), True, 'metal'); flat(c, f, lo + 6.8, .45, (.12, .12, .125)); [band(c, q, lo + 6.55, lo + 7.2, .10, 'trim', (.62, .60, .52)) for q in f]; signfit(c, F, 'stmaryps', u + 3.3, lo + 6.6, 7, .58, .12, .15); fin(f)
    for R, h, n in (((-39.8, -13.5, -19.7, 4.9), 5.4, 6), ((-13.5, 8.9, -19.7, -7.4), 3.7, 4), ((32.3, 39.9, -7.4, 15.2), 3.7, 2)):
        f, y, lo = c.box4(*R, h, 'brick', (.36, .23, .15) if h < 5 else (.60, .58, .51)); [ribbon_(c, q, lo + 1.25, 1.75, max(1, int(q.W / 6)), pan=P_) for q in f]; flat(c, f, lo + h - .45, .45, (.12, .12, .125)); fin(f)
def s_edin(c):
    """the new campus: two storeys, pale brick and coloured panels"""
    BB, PN = (.44, .39, .32), [(.04, .24, .28), (.62, .63, .61), (.40, .50, .10), (.62, .63, .61), (.05, .16, .30)]; r = c.r; f, y, lo = c.box4(-23.7, 35.3, -32.6, 18.9, 8.0, 'brick', BB, dens=(5, 4, 4, 4)); plinth(f, lo)
    for q in f:
        n = int(q.W / 5.2); g = n // 2 if q is f[0] else -1
        for j in (0, 1): ribbon_(c, q, lo + 1.1 + j * 3.8, 2.0, n, pan=PN[j:] + PN[:j], frame=(.10, .105, .11), skip=(g,) if not j else (), p=.38)
        if q is f[0]: w = (q.W - 1.4) / n; u = .7 + w * (g + .5); glaze(c, q, u - 2.4, lo + .12, 4.8, 3.2, 4, 'iclass', .25, (.10, .105, .11), door=1, span=4, lc=WRM); canopy(c, q, u, lo + 3.7, 7.5, 2.8, (.16, .17, .18), True, 'metal'); signfit(c, q, 'edin', u - 4, lo + 4.05, 8, .75, .14, .4); lights(c, q, u - 4, u + 4, lo + 3.7, 2.8)
    flat(c, f, lo + 7.5, .5, (.15, .155, .16)); fin(f)
    for R, h in (((25.8, 40.6, 18.9, 38.2), 9.0), ((-40, -24.6, 15.2, 33.1), 6.2)): f, y, lo = c.box4(*R, h, 'clad', (.38, .40, .41) if h > 7 else (.42, .24, .10)); plinth(f, lo, .9, BB); [ribbon_(c, q, lo + h - 2.6, 1.5, max(2, int(q.W / 5)), 'inight', .05, frame=(.10, .105, .11)) for q in f]; flat(c, f, lo + h - .4, .4, (.15, .155, .16)); fin(f)
    f, y, lo = c.box4(-24.6, -10.3, 18.9, 23.8, 3.5, 'brick', BB); ribbon_(c, f[0], lo + 1.1, 1.9, 3); flat(c, f, lo + 3.1, .4); fin(f)
def s_stjps(c):
    WH, TM = (.68, .675, .65), (.36, .205, .10); PN = [(.10, .22, .42), (.62, .42, .06), (.50, .08, .06), (.12, .32, .16)]; f, y, lo = c.box4(-46.1, 45.9, -4.3, 3.2, 7.4, 'harl', WH, dens=(5, 5, 5, 5)); plinth(f, lo, .8, (.22, .13, .10))
    for q in (f[0], f[2]): [ribbon_(c, q, lo + 1.3 + j * 3.5, 1.8, 15, frame=(.10, .11, .12), pan=PN if j else None, p=.3) for j in (0, 1)]
    fin(f); F = f[0]; e = lo + 7.4; pitched(c, f, e, 1.3, 'metal', (.26, .27, .28), .7)
    for R, h in (((-6.7, 10.3, -23.4, -4.3), 6.5), ((-3.3, 9.4, 3.2, 28.4), 6.8), ((-42.1, -33.0, 3.2, 28.4), 3.9), ((-42.1, -33.7, -28.6, -4.3), 3.9), ((18.2, 45.9, -9.9, -4.3), 3.9)):
        hall = h > 5; f, y, lo = c.box4(*R, h, 'clad' if hall else 'harl', TM if hall else WH); plinth(f, lo, .8, (.22, .13, .10)); al = 's' if f[0].W > f[1].W else 't'; [ribbon_(c, q, lo + 1.3 if not hall else lo + h - 2.4, 1.7, max(1, int(q.W / 5)), frame=(.10, .11, .12), p=.35) for q in f if not (R[3] > 25 and q is f[0] and hall)]
        if R[3] > 25 and hall: q = f[0]; glaze(c, q, q.W / 2 - 3, lo + .15, 6, 5.2, 5, 'iclass', .22, (.10, .11, .12), door=2, rail=2.6, span=5, lc=WRM); canopy(c, q, q.W / 2, lo + 3.0, 5.2, 2.2, (.18, .19, .2), True, 'metal'); lantern(c, q, .8, lo + 2.4)
        fin(f); pitched(c, f, lo + h, min(f[0].W, f[1].W) * .16, 'metal', (.26, .27, .28), .6, al)
def s_nursery(c):
    TM = (.36, .205, .10)
    for i, (R, h) in enumerate((((-24.3, -10.4, -25.6, 1.6), 3.6), ((-11.1, 17.3, 1.6, 17.9), 4.2), ((17.3, 24.5, -25.6, 8.6), 3.6), ((9.8, 21.3, 17.9, 23.4), 3.2), ((-18.9, -11.1, 1.6, 8.6), 3.3))):
        f, y, lo = c.box4(*R, h, 'brick' if i != 1 else 'clad', BUF if i != 1 else TM); plinth(f, lo, .5, (.24, .14, .10)); al = 's' if f[0].W > f[1].W else 't'; [ribbon_(c, q, lo + .95, 1.7, max(1, int(q.W / 4.6)), frame=(.05, .16, .10), p=.45, skip=(2,) if i == 1 and q is f[0] else ()) for q in f]
        if i == 1: q = f[0]; w = (q.W - 1.4) / max(1, int(q.W / 4.6)); u = .7 + w * 2.5; glaze(c, q, u - 1.8, lo + .12, 3.6, 2.6, 3, 'iclass', .25, (.05, .16, .10), door=1, span=3, lc=WRM); signfit(c, q, 'nursery', u - 3, lo + 3.1, 6, .66, .06, .3); lights(c, q, .5, q.W - .5, lo + h, .5)
        fin(f); pitched(c, f, lo + h, min(f[0].W, f[1].W) * .19, 'metal', (.19, .20, .21), .6, al)
# ------------------------------------------------ churches of Faifley
def ngon(c, cx, ct, R, n, h, mat, col, y, lo, rot=0., dens=6):
    p = [c.pt(cx + R * math.sin(-2 * math.pi * i / n + rot), ct + R * math.cos(-2 * math.pi * i / n + rot)) for i in range(n)]; q = [Frame(c.w, p[i], p[(i + 1) % n], y + KH - lo * S, h + lo, mat, col, .4, dens) for i in range(n)]
    if (q[0].N[[0, 2]] @ (p[0] - c.pt(cx, ct))) < 0: p = p[::-1]; q = [Frame(c.w, p[i], p[(i + 1) % n], y + KH - lo * S, h + lo, mat, col, .4, dens) for i in range(n)]
    for f in q: f.lo = lo
    return q, p
def s_pfc(c):
    W = c.w; WH = (.70, .69, .66); lo = 1.1; y = c.level(0, 0); q, p = ngon(c, -14.3, -4.2, 10.2, 10, 5.0, 'harl', WH, y, lo); e = lo + 5.0; m = c.pt(-14.3, -4.2); top = np.array([m[0], y + KH + 7.6 * S, m[1]])
    for i, f in enumerate(q):
        f.zone(0, 0, f.W, lo + .3, 'plain', (.22, .21, .2)); glaze(c, f, f.W / 2 - .5, lo + .9, 1.0, 3.2, 1, 'istain', .40, (.09, .08, .08), .2, lc=(1, .86, .66)) if i % 2 == 0 else None; f.box('trim', -.16, f.W + .16, e - .15, e + .55, 0, .28, (.045, .042, .042), .3, 'fut', dens=6); f.finish(); a, b = f.P(-.16, e + .55, .28), f.P(f.W + .16, e + .55, .28); k = .24; a1, b1 = top + (a - top) * [k, 0, k], top + (b - top) * [k, 0, k]; a1[1] = b1[1] = f.P(0, e + 1.75, 0)[1]; W.poly('metal', [a, b, b1, a1], (.40, .41, .41), dirt=.3, dens=5); W.poly('glass', [a1, b1, top + Y * .5], (.16, .14, .11) if NIGHT else (0, 0, 0), uv=[(SG['icafe'][0], SG['icafe'][3] - .002)] * 3, dens=5)
    # the hall, under a barrel roof, and the links
    f, y, lo = c.box4(6, 18.9, -12.2, 9.7, 3.4, 'harl', WH); plinth(f, lo); F, Rr, B, Lf = f; [ribbon_(c, z, lo + 1.0, 1.7, max(2, int(z.W / 4)), frame=UP, p=.5) for z in (Rr, B, Lf)]; ribbon_(c, F, lo + 1.0, 1.7, 3); fin(f); n = 10; L = F.W; H_ = 2.3; D_ = Rr.W; pr = [(-.4 + (L + .8) * i / n, lo + 3.35 + H_ * math.sin(math.pi * i / n) ** .8) for i in range(n + 1)]
    for (u0, v0), (u1, v1) in zip(pr, pr[1:]): W.poly('metal', [F.P(u0, v0, .4), F.P(u1, v1, .4), F.P(u1, v1, -D_ - .4), F.P(u0, v0, -D_ - .4)], (.27, .28, .29), dirt=.3, dens=5)
    for z, s in ((0., 1), (-D_, -1)): pts = [F.P(u, v - .04, z) for u, v in pr] ; W.poly('harl', pts[::-1] if s > 0 else pts, WH, dirt=.3, dens=6); pts = [F.P(u, v, z + s * .4) for u, v in pr] + [F.P(u, v - .22, z + s * .4) for u, v in pr[::-1]]; [W.poly('trim', (lambda t: t if np.cross(t[1] - t[0], t[2] - t[0]) @ (F.N * s) > 0 else t[::-1])([F.P(u0, v0, z + s * .4), F.P(u1, v1, z + s * .4), F.P(u1, v1 - .24, z + s * .4), F.P(u0, v0 - .24, z + s * .4)]), (.045, .042, .042), dens=5) for (u0, v0), (u1, v1) in zip(pr, pr[1:])]
    f, y, lo = c.box4(-6.5, 6, 0, 9.7, 3.0, 'harl', WH); F = f[0]; u = F.W * .45; c.doors.append((F.P(u, 0, .4)[[0, 2]], F.N[[0, 2]].copy(), True)); [(F.holes.append((u + q_, lo + .5, u + q_ + 1.0, lo + 2.65)), W.put('door', F.P(u + q_ + .5, lo + .5, 0), F.U[[0, 2]], S, 2.15 * S, (.66, .66, .64), 5 / 255, WH, 0, n=.12)) for q_ in (-1.02, .02)]; [(F.holes.append((u + q_, lo + 1.35, u + q_ + .7, lo + 2.55)), W.put('win1', F.P(u + q_ + .35, lo + 1.35, 0), F.U[[0, 2]], .7 * S, 1.2 * S, UP, 10 / 255, WH, 0 if not NIGHT else 12 / 255, n=.10)) for q_ in (-2.3, 1.6)]; signfit(c, F, 'bpfc', u + 2.4, lo + .9, 1.8, 1.5, .06, .35); over(c, f, lo + 3.0, .35, .3, (.045, .042, .042)); fin(f); [F.box('slab' if 0 else 'plain', u - 2.2, u + 2.2, lo - .2, lo + .5 - i * .14, 0, .5 + i * .34, (.36, .35, .33), .5, 'flrt', dens=5) for i in range(1, 4)]; lights(c, F, .2, F.W - .2, lo + 3.0, .35); lantern(c, F, u - 2.3, lo + 2.2)
    f, y, lo = c.box4(18.9, 24.7, -2.8, 6.0, 2.8, 'harl', WH); [window(c, z, z.W / 2 - .5, lo + 1, 1, 1.1, 'win1', 'kit') for z in f[:2]]; over(c, f, lo + 2.8, .3, .28, (.045, .042, .042)); fin(f)
    # open bell tower, four legs and a thin white cross
    o = c.pt(-1.5, 17.5); y = hgt.h1(*o) + KH; U = c.U; V_ = c.b['d']
    for a in (-1, 1):
        for b in (-1, 1): p = o + U * a * .95 * S + V_ * b * .95 * S; F = Frame(W, p - U * .2 * S + V_ * .2 * S, p + U * .2 * S + V_ * .2 * S, y - .2, 1, 'brick', (.38, .24, .16)); F.box('brick', 0, .4, 0, 8.2, -.4, 0, (.38, .24, .16), .5, 'flr', dens=6); W.poly('brick', [F.P(.4, 0, -.4), F.P(0, 0, -.4), F.P(0, 8.2, -.4), F.P(.4, 8.2, -.4)], (.38, .24, .16), dirt=.5, dens=5)
    F = Frame(W, o - U * 1.35 * S + V_ * 1.35 * S, o + U * 1.35 * S + V_ * 1.35 * S, y - .2, 1, 'plain', WH)
    for v in (3.6, 6.2, 8.2): F.box('plain', 0, 2.7, v, v + .28, -2.7, 0, WH, .4, 'flrtu', dens=6); W.poly('plain', [F.P(2.7, v, -2.7), F.P(0, v, -2.7), F.P(0, v + .28, -2.7), F.P(2.7, v + .28, -2.7)], WH, dirt=.4, dens=5)
    W.cyl('metal', F.P(1.35, 6.2, -1.35), F.P(1.35, 5.5, -1.35), .10 * S, .34 * S, (.16, .12, .06), 12); cross3(c, F.P(1.35, 8.48, -1.35), U, 3.4, 1.7, .11, (.75, .75, .74)); W.solids.append([list(map(float, o + U * a * S + V_ * b * S)) for a, b in ((-1.2, -1.2), (1.2, -1.2), (1.2, 1.2), (-1.2, 1.2))]); NIGHT and W.pts.append((F.P(1.35, 3.3, -1.35), (1, .78, .5), .8))
def s_stjc(c):
    W = c.w; BK, MT = (.47, .285, .155), (.27, .285, .295); f, y, lo = c.box4(-6.6, 11.5, -14.1, 6.3, 4.2, 'brick', BK); F, Rr, B, Lf = f; plinth(f, lo, .3, (.25, .15, .10)); L, D_ = F.W, Rr.W
    for q, n in ((F, 5), (B, 5), (Rr, 6), (Lf, 6)): [glaze(c, q, q.W * (i + .5) / n - .28, lo + .5, .56, 3.3, 1, 'istain', .36, (.09, .09, .09), .2, lc=(1, .86, .66)) for i in range(n) if not (q is F and i == 2)]
    glaze(c, F, L / 2 - 1.5, lo + .12, 3.0, 2.5, 3, 'icafe', .55, (.09, .09, .09), door=1, span=3, lc=WRM); fin(f)
    # a roof that sweeps up from one eave and over, with a strip of windows under its high edge
    n = 12; pr = [(-.8, lo + 3.9)] + [(-.8 + (L * .80 + .8) * math.sin(math.pi / 2 * i / n) ** 1.0, lo + 3.9 + 6.6 * (1 - math.cos(math.pi / 2 * i / n)) ** .85) for i in range(1, n + 1)]; hi = pr[-1]
    for (u0, v0), (u1, v1) in zip(pr, pr[1:]):
        W.poly('metal', [F.P(u0, v0, .7), F.P(u1, v1, .7), F.P(u1, v1, -D_ - .7), F.P(u0, v0, -D_ - .7)], MT, dirt=.3, dens=5); W.poly('trim', [F.P(u0, v0 - .16, .7), F.P(u1, v1 - .16, .7), F.P(u1, v1, .7), F.P(u0, v0, .7)], (.6, .6, .58), dens=5); W.poly('trim', [F.P(u1, v1 - .16, -D_ - .7), F.P(u0, v0 - .16, -D_ - .7), F.P(u0, v0, -D_ - .7), F.P(u1, v1, -D_ - .7)], (.6, .6, .58), dens=5)
        a0, a1 = max(0, u0), max(0, u1)
        for z, s in ((0, 1), (-D_, -1)): t = [F.P(a0, lo + 4.2, z), F.P(a1, lo + 4.2, z), F.P(a1, v1 - .1, z), F.P(a0, max(lo + 4.2, v0 - .1), z)]; a1 > a0 and W.poly('brick', t if s > 0 else t[::-1], BK, dirt=.3, dens=6)
    t = [F.P(hi[0], lo + 4.2, 0), F.P(hi[0], lo + 4.2, -D_), F.P(hi[0], hi[1] - .15, -D_), F.P(hi[0], hi[1] - .15, 0)]; q = Frame(W, F.P(hi[0], 0, 0)[[0, 2]], F.P(hi[0], 0, -D_)[[0, 2]], F.P(0, lo + 4.0, 0)[1], hi[1] - .15 - lo - 4.0, 'brick', BK, .3, 6); q.lo = 0; glaze(c, q, .5, q.H - 3.4, q.W - 1, 2.9, 12, 'icafe', .42, (.09, .09, .09), .1, span=4, lc=WRM); q.finish()
    W.poly('metal', [F.P(hi[0] - .1, hi[1], .7), F.P(hi[0] + .9, hi[1] - .05, .7), F.P(hi[0] + .9, hi[1] - .05, -D_ - .7), F.P(hi[0] - .1, hi[1], -D_ - .7)], MT, dens=4); W.poly('metal', [F.P(hi[0], lo + 5.1, .6), F.P(L + .7, lo + 4.05, .6), F.P(L + .7, lo + 4.05, -D_ - .6), F.P(hi[0], lo + 5.1, -D_ - .6)], MT, dirt=.3, dens=5); [W.poly('brick', x, BK, dens=5) for x in ([F.P(hi[0], lo + 4.2, 0), F.P(L, lo + 4.2, 0), F.P(hi[0], lo + 5.1, 0)], [F.P(L, lo + 4.2, -D_), F.P(hi[0], lo + 4.2, -D_), F.P(hi[0], lo + 5.1, -D_)])]
    for R in ((11.5, 14.8, -9.9, 14.0), (7.1, 11.5, 6.3, 14.0), (-12.9, -6.6, -14.1, -3.5), (-15.0, -12.9, -11.2, -7.4)): f, y, lo = c.box4(*R, 2.9, 'brick', BK); [window(c, z, z.W * (i + .5) / k - .5, lo + .95, 1, 1.3, 'win1', 'kit') for z in f for k in (max(1, int(z.W / 3.2)),) for i in range(k)]; over(c, f, lo + 2.9, .4, .25, MT); fin(f)
    o = c.pt(1, 12.5); y = hgt.h1(*o) + KH; g = Frame(W, o - c.U * .8 * S, o + c.U * .8 * S, y - .2, 1, 'brick', BK); g.box('brick', 0, 1.6, 0, 1.1, -.8, .8, BK, .4, 'flrt', dens=6); W.poly('brick', [g.P(1.6, 0, -.8), g.P(0, 0, -.8), g.P(0, 1.1, -.8), g.P(1.6, 1.1, -.8)], BK, dens=6); cross3(c, np.array([o[0], y + .85 * S, o[1]]), c.U, 5.4, 2.5, .24, (.20, .12, .07)); W.solids.append([list(map(float, o + c.U * a * S + c.b['d'] * b * S)) for a, b in ((-.9, -.9), (.9, -.9), (.9, .9), (-.9, .9))])
# ------------------------------------------------ shops
def parade(c, F, u0, u1, lo, units, h=2.75, fh=.95, stall=.45, cop=None, d=.16, ws=None):
    """a row of shop units along a wall: units = (sign, fascia colour, inside, light, frame, shut?), ws = how wide each is"""
    ws = ws or [1] * len(units); ws = [(u1 - u0) * q / sum(ws) for q in ws]
    for i, (sg, col, ins, lit, fr, sh) in enumerate(units):
        w = ws[i]; u = u0 + sum(ws[:i]); a, b = u + .22, u + w - .22; F.zone(a, lo + .12, b, lo + stall, 'plain', tuple(.8 * x + .03 for x in col)) if stall > .2 else None; n = max(3, round((b - a) / 1.45)); k = c.r.choice([0, n - 1, n // 2])
        if sh: shutterb(c, F, a, lo + .12, b - a, h - .1, (.40, .41, .42))
        else:
            x0, x1 = a + (b - a) * k / n, a + (b - a) * (k + 1) / n; glaze(c, F, x0, lo + .12, x1 - x0, h - .1, 1, ins, lit, fr, door=0, lc=COOL if ins in ('imkt', 'ibarber', 'icars') else WRM, span=3)
            for s0, s1, m in ((a, x0, k), (x1, b, n - 1 - k)):
                if m: glaze(c, F, s0, lo + stall, s1 - s0, h + .02 - stall, m, ins, lit, fr, lc=COOL if ins in ('imkt', 'ibarber', 'icars') else WRM, span=max(1, min(3, m)))
        F.box('trim', u + .06, u + w - .06, lo + h + .12, lo + h + .12 + fh, 0, d, col, .3, 'flrtu', dens=9); F.box('trim', u + .02, u + w - .02, lo + h + .12 + fh, lo + h + .2 + fh, 0, d + .07, tuple(x * .7 for x in col), .3, 'flrtu', dens=6)
        if sg: signfit(c, F, sg, u + .3, lo + h + .16, w - .6, fh - .08, d + .02, .55 if not sh else .10)
def s_precinct(c):
    """Hardgate's shops: the brick supermarket at the east end and the low dark row beside it, facing Glasgow Road"""
    W = c.w; f, y, lo = c.box4(18.5, 32.5, -15.0, 11.3, 4.6, 'brick', (.52, .42, .27)); B = f[2]; plinth(f, lo, .3); L = B.W                                  # B looks north over the car park, u from east to west
    glaze(c, B, .8, lo + .12, 12.4, 2.9, 9, 'imkt', .85, (.45, .46, .47), door=5, span=3); B.box('trim', .6, L - .6, lo + 3.25, lo + 4.2, 0, .18, (.80, .81, .82), .2, 'flrtu', dens=8); signfit(c, B, 'tesco', 2.2, lo + 3.3, 9.6, .86, .20, .95); [window(c, f[1], x, lo + 2.2, 1.6, .8, 'winp', 'kit') for x in (4, 9, 14)]; flat(c, f, lo + 4.2, .4); fin(f)
    units = [('empire', (.36, .02, .025), 'icafe', .55, DKG, 0), ('fox', (.45, .025, .03), 'imkt', .60, (.5, .51, .52), 0), ('perfect', (.02, .035, .04), 'icafe', .62, DKG, 0), ('sams', (.05, .03, .02), 'icafe', .55, (.10, .06, .04), 0), ('greggs', (.02, .045, .07), 'ibake', .62, DKG, 0), (None, (.13, .13, .14), 'inight', .03, DKG, 1), ('spharm', (.02, .20, .16), 'iclass', .30, UP, 0), ('mclaren', (.02, .035, .07), 'ibarber', .25, UP, 0)]
    f, y, lo = c.box4(-26.8, 18.5, -14.2, -1.8, 4.15, 'dash', (.30, .29, .27), y=y); B = f[2]; plinth(f, lo); parade(c, B, .3, B.W - .3, lo, units, ws=[4.6, 4.6, 5.6, 6.4, 7.4, 5, 6, 5]); band(c, B, lo + 3.95, lo + 4.75, .55, 'trim', (.045, .046, .05)); flat(c, f, lo + 3.75, .4, (.06, .06, .065)); [window(c, f[0], x, lo + 1.5, 1.2, 1.1, 'win1', 'kit') for x in np.arange(3, f[0].W - 3, 5.2)]; fin(f); lights(c, B, .3, B.W - .3, lo + 3.98, .58)
    f, y, lo = c.box4(-32.5, -26.8, -14.8, -6.2, 3.7, 'dash', (.34, .33, .31), y=y); parade(c, f[2], .1, f[2].W - .1, lo, [('hcafe', (.62, .57, .46), 'icafe', .12, (.32, .22, .14), 0)], 2.4, .8); flat(c, f, lo + 3.35, .35); fin(f)
    for R, h in (((-3.8, 8.1, -1.8, 10.6), 3.6), ((-21, -9.2, -1.8, 5.7), 3.4), ((13.3, 26.0, 11.3, 18.2), 3.6)): f, y, lo = c.box4(*R, h, 'dash', (.34, .33, .31), y=y); shutterb(c, f[0], f[0].W / 2 - 1, lo + .1, 2, 2.4); flat(c, f, lo + h - .35, .35); fin(f)
def s_kilbowie(c):
    """the flat-roofed row on Kilbowie Road"""
    f, y, lo = c.box4(-22.1, 22.1, -4.7, 10.7, 4.5, 'brick', BUF); F = f[0]; plinth(f, lo); u = [('keystore', (.44, .03, .025), 'imkt', .75, UP, 0), (None, (.32, .30, .27), 'inight', .03, UP, 0), (None, (.10, .13, .15), 'inight', .03, DKG, 1), ('kurdish', (.015, .015, .015), 'ibarber', .58, DKG, 0), ('mchugh', (.03, .06, .035), 'ibake', .12, DKG, 0), ('india', (.12, .02, .03), 'icafe', .60, (.10, .06, .04), 0)]
    parade(c, F, .3, F.W - .3, lo, u, ws=[9.5, 8, 9, 7, 6, 5]); band(c, F, lo + 4.05, lo + 4.5, .10, 'plain', CON); [window(c, f[2], x, lo + 1.4, 1.3, 1.2, 'win2', 'kit') for x in np.arange(3, f[2].W - 3, 6)]; flat(c, f, lo + 4.1, .4, CON); fin(f); lights(c, F, .3, F.W - .3, lo + 4.5, .12); f, y, lo = c.box4(-16.9, 6.5, -10.7, -4.7, 3.1, 'brick', BUF); flat(c, f, lo + 2.8, .3); fin(f)
def s_centre(c):
    """Hardgate Centre: brown brick under a big tiled roof"""
    f, y, lo = c.box4(-13.4, 13.4, -9.3, 9.3, 3.3, 'brick', BRB); F = f[0]; plinth(f, lo); [ribbon_(c, q, lo + .95, 1.5, max(3, int(q.W / 4)), 'icafe', .45, frame=BRF, p=.6, skip=(2,) if q is F else ()) for q in f]; w = (F.W - 1.4) / max(3, int(F.W / 4)); u = .7 + 2.5 * w; glaze(c, F, u - 1.4, lo + .12, 2.8, 2.4, 3, 'icafe', .6, BRF, door=1, span=3, lc=WRM); fin(f); pitched(c, f, lo + 3.3, 5.2, 'tile', TBR, .7); canopy(c, F, u, lo + 2.75, 3.8, 1.8, TBR, True); lantern(c, F, u - 1.8, lo + 2.1); lights(c, F, .2, F.W - .2, lo + 2.95, .7)
def s_shopsS(c): x = c.b['cen'][0]; (s_precinct if x > 640 and c.b['L'] > 40 else s_kilbowie if x < 628 else s_centre if c.b['L'] / S > 20 else lambda c: k_villa(c, *c.R[0], True))(c)
def s_shopsN(c):
    if c.b['cen'][0] < 660: return s_hgpost(c)
    W = c.w; f, y, lo = c.box4(-33.5, 33.5, -17.1, -2.5, 4.0, 'dash', (.44, .43, .41)); B = f[2]; plinth(f, lo); SV = (.45, .46, .47); U_ = [('hill', (.02, .05, .14), 'ibarber', .62, SV, 0), ('dental', (.62, .66, .67), 'iclass', .10, SV, 0), ('hour', (.60, .62, .55), 'iclass', .35, SV, 0), ('hot', (.60, .10, .02), 'ibarber', .55, SV, 0), ('three', (.50, .30, .02), 'icafe', .62, SV, 0), ('lillys', (.01, .055, .045), 'icafe', .60, SV, 0), ('cycle', (.60, .60, .57), 'inight', .05, SV, 0), ('enterprise', (.03, .16, .07), 'iclass', .30, SV, 0), (None, (.28, .30, .29), 'inight', .03, SV, 1)]
    parade(c, B, .4, B.W - .4, lo, U_, 2.7, .62, .25, ws=[7, 11, 11, 7, 5, 5, 6, 10, 5]); B.box('trim', -.4, B.W + .4, lo + 3.62, lo + 3.92, 0, 2.5, (.56, .565, .56), .3, 'flrtu', dens=6)                       # the long canopy
    for u in np.arange(1, B.W, 5.6): W.cyl('metal', B.P(u, lo - .1, 2.2), B.P(u, lo + 3.64, 2.2), .05 * S, .05 * S, (.42, .43, .44), 8); 
    if NIGHT: [(W.pts.append((B.P(u, lo + 3.45, 1.3), COOL, .85)), B.box('glow', u - .35, u + .35, lo + 3.585, lo + 3.62, 1.2, 1.4, (.36, .34, .30), 0, 'fu', dens=4, occ=False)) for u in np.arange(2.8, B.W, 5.6)]
    flat(c, f, lo + 3.92, .08, (.30, .30, .30)); [window(c, f[0], x, lo + 1.5, 1.2, 1.0, 'win1', 'kit') for x in np.arange(3, 44, 5)]; fin(f); lights(c, B, 0, B.W, lo + 3.66, 2.52)
    for R, h in (((-33.5, -17.8, -2.5, 12.9), 6.4), ((-33.5, -27.5, 12.9, 17.1), 3.2)): f, y, lo = c.box4(*R, h, 'dash', (.42, .41, .39)); [window(c, q, q.W * (i + .5) / 3 - .7, lo + 1.2 + j * 2.9, 1.4, 1.2, 'win2', 'kit') for q in f for i in range(3) for j in range(2 if h > 5 else 1)]; flat(c, f, lo + h - .4, .4); fin(f)
def s_hgpost(c):
    f, y, lo = c.box4(-11.4, 11.4, -7.0, 2.8, 3.85, 'harl', WHT_); F, Rr, B, Lf = f; plinth(f, lo); parade(c, F, 9.5, 21.5, lo, [('hgpost', (.40, .02, .025), 'imkt', .30, UP, 0), ('drummond', (.015, .015, .02), 'icafe', .22, (.10, .07, .05), 0)], 2.45, .62); [window(c, F, x, lo + .9, 1.6, 1.3, 'win3', 'live') for x in (1.5, 5.5)]; [window(c, B, x, lo + .9, 1.3, 1.2, 'win2', 'kit') for x in (3, 8, 14, 19)]; fin(f); pitched(c, f, lo + 3.85, 2.6, 'slate', SLT, .3); f, y, lo = c.box4(2.9, 11.4, 2.8, 7.0, 2.9, 'harl', WHT_) if 0 else (None, 0, 0)
def s_vets(c):
    PL = (.075, .022, .05); f, y, lo = c.box4(-9.8, 9.8, -8.1, 8.1, 4.0, 'dash', (.38, .375, .36)); B, L_ = f[2], f[3]; plinth(f, lo); [glaze(c, B, x, lo + 1.0, 3.4, 1.7, 3, 'ibarber', .45 if i == 1 else .08, UP, lc=COOL, span=3) for i, x in enumerate((1.6, 7.0, 14.6))]; [B.box('plain', x - .1, x + 3.5, lo + .45, lo + .95, 0, .04, (.72, .72, .70), .3, 'flrt', dens=6) for x in (1.6, 7.0, 14.6)]; glaze(c, B, 11.2, lo + .12, 1.9, 2.6, 2, 'ibarber', .5, PL, door=0, lc=COOL)
    for q in f: q.box('trim', -.12, q.W + .12, lo + 3.0, lo + 3.95, 0, .12, PL, .3, 'flrtu', dens=6); q.box('trim', -.18, q.W + .18, lo + 3.95, lo + 4.1, 0, .18, (.72, .72, .70), .3, 'flrtu', dens=5)
    signfit(c, B, 'vets', 4.5, lo + 3.05, 10.5, .82, .14, .5); [signfit(c, q, 'vetsq', 1.0, lo + 1.1, 1.9, 1.55, .05, .2) for q in (L_, f[1])]; flat(c, f, lo + 3.7, .3, (.72, .72, .70)); fin(f); lights(c, B, 0, B.W, lo + 3.0, .14)
def s_peugeot(c):
    """the garage at the edge of the map: white panels over a glass showroom, workshop at the far end"""
    W = c.w; f, y, lo = c.box4(-15.7, 15.7, -9.6, 9.6, 6.6, 'clad', (.60, .61, .62), dens=(9, 6, 5, 6)); F, Rr, B, Lf = f; plinth(f, lo, .35); g = lo + .15; DB = (.012, .014, .018)
    glaze(c, F, .7, g, 19.6, 4.0, 10, 'icars', .80, DB, .16, door=6, span=5, rail=2.6); glaze(c, Lf, Lf.W - 11, g, 10.3, 4.0, 5, 'icars', .80, DB, .16, span=5, rail=2.6)
    for i in range(2): shutterb(c, F, 21.6 + i * 4.8, g, 4.0, 3.9, (.36, .37, .38), .15)
    for q in (F, Lf, Rr): q.box('trim', -.25, q.W + .25, lo + 4.45, lo + 6.75, 0, .30, DB, .15, 'flrtu', dens=6); q.box('trim', -.27, q.W + .27, lo + 4.45, lo + 4.53, .30, .33, (.55, .57, .60), 0, 'f', dens=5)
    signfit(c, F, 'peugeot', 1.0, lo + 5.0, 11, 1.25, .33, .9); signfit(c, F, 'clydebank', 23, lo + 5.15, 7, .85, .33, .6); signfit(c, Lf, 'peugeot', Lf.W - 10, lo + 5.1, 8, 1.0, .33, .8); [window(c, B, x, lo + 3.4, 1.8, 1.0, 'win2', 'kit') for x in np.arange(2.5, 29, 5)]; flat(c, f, lo + 6.3, .3, (.10, .10, .11)); fin(f); NIGHT and [W.pts.append((F.P(u, lo + 4.3, .6), COOL, .5)) for u in np.arange(2, 21, 3)]
def s_hotel(c):
    """Cameron House: curved corner on to the roundabout, ribbon windows, and the hotel with its tower behind"""
    W = c.w; ST, CP, RB, GW = (.50, .45, .36), (.62, .575, .47), (.17, .055, .035), (.46, .455, .44); f, y, lo = c.box4(-31.3, 28.3, -15.0, -1.3, 7.2, 'plain', CP, dens=(5, 6, 8, 5)); F, Rr, B, Lf = f; N_ = 7.2                    # B is the street side; its u runs from the roundabout end eastwards
    e = B.W; g = lo + .12; B.zone(0, 0, e, lo + 3.6, 'dash', ST); B.zone(e - 17, 0, e, lo + 7.2, 'dash', GW); u1 = e - 17.4; n = 8; w = u1 / n; sg = ['hair', 'dryclean', None, None, None, 'quoiters', None, None]; ii = ['ibarber', 'iclass', 'inight', 'icafe', 'inight', 'ipub', 'ipub', 'inight']; li = [.10, .30, .03, .10, .03, .62, .62, .03]
    for i in range(n):
        u = .4 + i * w; glaze(c, B, u, g + .4, w - .9, 2.35, max(2, int(w / 1.5)), ii[i], li[i], RB, lc=WRM, span=3); glaze(c, B, u - .15, lo + 4.6, w - .1, 1.55, 4, 'inight' if i % 3 else 'ioff', .04 if i % 3 else .35, RB, .08, lc=WRM, span=4)
        if sg[i]: B.box('trim', u - .2, u + w * (2 if i == 5 else 1) - .8, lo + 3.0, lo + 3.62, 0, .15, [(.02, .015, .025), (.02, .13, .35), None, None, None, (.012, .02, .016)][i], .3, 'flrtu', dens=7); signfit(c, B, sg[i], u - .1, lo + 3.03, w * (2 if i == 5 else 1) - 1.0, .56, .17, .5)
    parade(c, B, e - 16.6, e - .3, lo, [('ladbrokes', (.48, .015, .02), 'ibarber', .60, UP, 0), (None, (.17, .16, .15), 'inight', .03, UP, 1)], 2.35, .72, ws=[9, 7]); [window(c, B, e - x, lo + 4.4, 1.3, 1.2, 'win1', 'bed', RB, GW) for x in (15, 10.5, 6, 2.6)]
    [window(c, Rr if 0 else Lf, x, lo + 1.2 + j * 3.3, 1.4, 1.2, 'win2', 'bed') for x in (3, 8) for j in (0, 1)]; [window(c, F, x, lo + 1.2 + j * 3.3, 1.4, 1.2, 'win2', 'bed') for x in np.arange(20, 56, 5) for j in (0, 1)]
    for q in (B, F, Lf): q.box('trim', -.1, q.W + .1, lo + 6.45, lo + 7.35, 0, .22, (.05, .045, .045), .3, 'flrtu', dens=5)
    fin(f); flat(c, f, lo + 7.0, .25, (.12, .12, .12)); m = Rr.W / 2; O = Rr.P(m, 0, 0); k = 14; R = m
    for i in range(k):                                                      # the drum
        a, b = math.pi * i / k, math.pi * (i + 1) / k; q = lambda t: (O + Rr.U * (-math.cos(t)) * R * S + Rr.N * math.sin(t) * R * .8 * S)[[0, 2]]; h = Frame(W, q(a), q(b), y + KH - lo * S, lo + 7.2, 'plain', CP, .35, 8); h.lo = lo; h.zone(0, 0, h.W, lo + 3.6, 'dash', ST); glaze(c, h, .10, g + .4, h.W - .2, 2.35, 1, 'icafe', .5, RB, .1, lc=WRM); glaze(c, h, .04, lo + 4.6, h.W - .08, 1.55, 1, 'ioff', .28, RB, .06, lc=WRM); (i in (4, 5, 6, 7, 8, 9)) and h.box('trim', -.02, h.W + .02, lo + 2.98, lo + 3.6, 0, .14, (.42, .02, .03), .3, 'fut', dens=7); i in (6, 7) and None; h.finish(); h.box('trim', -.03, h.W + .03, lo + 6.45, lo + 7.35, 0, .22, (.05, .045, .045), .3, 'fut', dens=5); T_ = h.P(0, lo + 7.25, 0), h.P(h.W, lo + 7.25, 0), O + Y * 0 + np.array([0, h.P(0, lo + 7.25, 0)[1] - O[1], 0]); W.poly('felt', T_, (.08, .08, .08), dens=4)
    h = Frame(W, (O + Rr.U * -2.2 * S + Rr.N * (R * .8 + .18) * S)[[0, 2]], (O + Rr.U * 2.2 * S + Rr.N * (R * .8 + .18) * S)[[0, 2]], y + KH - lo * S, 1, 'trim', UP); signfit(c, h, 'bombay', 0, lo + 2.92, 4.4, .74, .02, .75)
    f, y, lo = c.box4(-26.7, -14.3, -1.3, 16.0, 9.6, 'dash', GW); [window(c, q, q.W * (i + .5) / k - .65, lo + 1.0 + j * 3.0, 1.3, 1.25, 'win2', 'bed') for q in f for k in (max(2, int(q.W / 3.2)),) for i in range(k) for j in range(3)]; flat(c, f, lo + 9.2, .4, (.32, .31, .29)); fin(f)
    f, y, lo = c.box4(-14.3, -8.6, -1.3, 6.6, 14.2, 'brick', (.25, .185, .13)); [q.holes.append((q.W / 2 - .3, lo + 4 + j * 3, q.W / 2 + .3, lo + 5.6 + j * 3)) or q.q('plain', q.W / 2 - .3, lo + 4 + j * 3, q.W / 2 + .3, lo + 5.6 + j * 3, -.1, (.03, .035, .045), 0, dens=4) for q in f for j in range(3)]; [signfit(c, q, 'hotelv', q.W / 2 - 1.3, lo + 12.1, 2.6, 1.5, .08, .7) for q in f]; flat(c, f, lo + 13.9, .3, (.20, .17, .14)); fin(f); f, y, lo = c.box4(-8.6, 4.5, -1.3, 4.6, 3.4, 'dash', GW); flat(c, f, lo + 3.1, .3); fin(f); lights(c, B, 0, u1, lo + 6.45, .24)
def s_goldenhill(c):
    CRW = (.68, .60, .43); W = c.w; f, y, lo = c.box4(-13.2, 13.1, -3.2, 6.9, 4.15, 'harl', CRW); F, Rr, B, Lf = f; GR = (.022, .022, .025); [q.zone(0, 0, q.W, lo + .75, 'plain', (.03, .032, .035)) for q in f]; g = lo + .12
    for x, w in ((1.2, 3.2), (5.4, 3.2), (16.0, 3.2), (20.6, 3.4)): [F.box('trim', p0, p1, q0, q1, 0, .05, (.03, .032, .035), .2, 'flrtu', dens=6) for p0, p1, q0, q1 in ((x - .16, x, lo + .78, lo + 2.75), (x + w, x + w + .16, lo + .78, lo + 2.75), (x, x + w, lo + 2.62, lo + 2.75), (x, x + w, lo + .78, lo + .92))]; glaze(c, F, x, lo + .92, w, 1.7, 4, 'ipub', .62, (.03, .032, .035), .08, lc=WRM, span=4, rail=1.2)
    [F.box('trim', x0, x1, y0, y1, 0, .12, GR, .2, 'flrtu', dens=8) for x0, x1, y0, y1 in ((10.0, 11.565, g, lo + 3.0), (12.985, 14.6, g, lo + 3.0), (11.565, 12.985, g + 2.235, lo + 3.0))]; door(c, F, 11.55, g, 1.45, 2.25, (.26, .018, .022), 4, wall=GR, light=False); lantern(c, F, 10.6, lo + 2.3); lantern(c, F, 14.0, lo + 2.3); F.box('trim', .5, F.W - .5, lo + 3.02, lo + 3.62, 0, .16, GR, .2, 'flrtu', dens=8); signfit(c, F, 'goldenhill', 8.3, lo + 3.04, 8.2, .56, .18, .62)
    [glaze(c, q, q.W / 2 - 1.2, lo + 1.0, 2.4, 1.5, 3, 'ipub', .5, (.03, .032, .035), .08, lc=WRM, span=3) for q in (Rr, Lf)]; fin(f); pitched(c, f, lo + 4.15, 3.2, 'slate', SLT, .45); [chimney(c, F, x, -5.05, lo + 6.9, 1.5, 1.2, .7, 'harl', CRW, 3, along=False) for x in (.7, F.W - .7)]
    for s in (0, 1): p = F.P(24.6 if s else 24.52, lo + 4.2, .3); q = [F.P(24.6, lo + 2.05 + .9, .25), F.P(24.6, lo + 2.95, 1.35), F.P(24.6, lo + 4.4, 1.35), F.P(24.6, lo + 4.4, .25)]; a = SG['goldpic']; uv = [(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])]; k = (.25,) * 3 if NIGHT else (0, 0, 0); W.poly('sign', [z + F.U * (.03 if not s else -.03) * S for z in (q if s == 0 else [q[1], q[0], q[3], q[2]])][::1 if 0 else 1], k, uv=uv, dens=10)
    F.box('metal', 24.55, 24.65, lo + 4.42, lo + 4.5, 0, 1.5, (.03, .03, .03), 0, dens=5); f, y, lo2 = c.box4(-2.8, 5.7, -6.8, -3.2, 2.9, 'harl', CRW); door(c, f[2], 3.5, lo2 + .12, 1, 2.1); flat(c, f, lo2 + 2.6, .3); fin(f); lights(c, F, .1, F.W - .1, lo + 3.72, .62); lights(c, Rr, .2, Rr.W - .2, lo + 3.0, .05)
def s_spring(c):
    W = c.w; f, y, lo = c.box4(-11.4, 11.4, -6.3, 6.3, 4.0, 'harl', (.68, .66, .60)); F, Rr, B, Lf = f; RD = (.34, .025, .025); plinth(f, lo, .5, (.22, .04, .035)); g = lo + .12
    [glaze(c, F, x, lo + .8, 3.2, 1.9, 4, 'icafe', .62, RD, lc=(1, .66, .36), span=4) for x in (1.5, 5.6, 14.0, 18.2)]; door(c, F, 10.7, g, 1.5, 2.3, RD, 4); [glaze(c, q, q.W / 2 + x, lo + .8, 2.8, 1.9, 3, 'icafe', .6, RD, lc=(1, .66, .36), span=3) for q in (Lf, Rr) for x in (-4.4, 1.6)]
    for q in (F, Lf): q.box('trim', .6, q.W - .6, lo + 2.85, lo + 3.45, 0, .16, RD, .2, 'flrtu', dens=7); signfit(c, q, 'spring', q.W / 2 - 3.5, lo + 2.87, 7, .56, .18, .7)
    fin(f); pitched(c, f, lo + 4.0, 3.2, 'tile', TRD, .5); [(W.cyl('cloth', q.P(x, lo + 2.75, .5), q.P(x, lo + 2.35, .5), .14 * S, .14 * S, (.62, .03, .02), 8, True), NIGHT and W.pts.append((q.P(x, lo + 2.5, .7), (1, .25, .12), .3))) for q, x in ((F, 9.8), (F, 13.1))]
def s_esso(c):
    """petrol station: canopy on columns, pumps, and the shop at the back"""
    W = c.w; b = c.b; y = c.level(0, 0) + KH; bl = (.02, .045, .16); p0, p1 = c.pt(-13.5, 2.8), c.pt(13.5, 2.8); F = Frame(W, p0, p1, y, 1, 'trim', UP); D_ = 13.4; v0, v1 = 4.7, 5.7
    F.box('trim', 0, 27, v0, v1, -D_, 0, (.72, .72, .71), .2, 'flr', dens=6); W.poly('trim', [F.P(27, v0, -D_), F.P(0, v0, -D_), F.P(0, v1, -D_), F.P(27, v1, -D_)], (.72, .72, .71), dirt=.2, dens=8); W.poly('trim', [F.P(0, v0, -D_), F.P(27, v0, -D_), F.P(27, v0, 0), F.P(0, v0, 0)], (.66, .66, .65), dens=5); W.poly('felt', [F.P(0, v1, 0), F.P(27, v1, 0), F.P(27, v1, -D_), F.P(0, v1, -D_)], (.10, .10, .10), dens=4)
    B = Frame(W, p1 - b['d'] * D_ * S, p0 - b['d'] * D_ * S, y, 1, 'trim', UP); [q.box('trim', -.02, 27.02, v0 + .62, v0 + .82, 0, .02, (.55, .02, .03), .1, 'f', dens=5) for q in (F, B)]; signfit(c, B, 'esso', 18.5, v0 + .02, 5.5, .95, .04, .95); signfit(c, F, 'esso', 3, v0 + .02, 5.5, .95, .04, .95)
    for u in (4.5, 13.5, 22.5):
        F.box('trim', u - .16, u + .16, -.2, v0, -D_ / 2 - .16, -D_ / 2 + .16, (.70, .70, .69), .3, 'flr', dens=6); W.poly('trim', [F.P(u + .16, -.2, -D_ / 2 - .16), F.P(u - .16, -.2, -D_ / 2 - .16), F.P(u - .16, v0, -D_ / 2 - .16), F.P(u + .16, v0, -D_ / 2 - .16)], (.70, .70, .69), dens=5); F.box('plain', u - 2.4, u + 2.4, -.15, .16, -D_ / 2 - .55, -D_ / 2 + .55, (.40, .39, .37), .5, 'flrt', dens=6); W.poly('plain', [F.P(u + 2.4, -.15, -D_ / 2 - .55), F.P(u - 2.4, -.15, -D_ / 2 - .55), F.P(u - 2.4, .16, -D_ / 2 - .55), F.P(u + 2.4, .16, -D_ / 2 - .55)], (.40, .39, .37), dens=5); W.solids.append([list(map(float, F.P(u + a, 0, -D_ / 2 + b_)[[0, 2]])) for a, b_ in ((-2.4, -.55), (2.4, -.55), (2.4, .55), (-2.4, .55))])
        for s in (-1, 1):
            z = u + s * 1.25
            for q in (F, B): x = z if q is F else 27 - z; d0 = -D_ / 2; q.box('trim', x - .45, x + .45, .16, 1.75, d0 - .28, d0 + .28, (.72, .72, .71), .2, 'flrt', dens=7); q.box('trim', x - .40, x + .40, 1.05, 1.62, d0 + .28, d0 + .30, (.02, .025, .03), 0, 'f', dens=6); q.box('trim', x - .45, x + .45, .16, .42, d0 + .28, d0 + .31, bl, .2, 'f', dens=5); [q.box('trim', x - .32 + i * .2, x - .22 + i * .2, .55, .95, d0 + .28, d0 + .36, k, 0, 'flrtu', dens=4, occ=False) for i, k in enumerate(((.03, .25, .08), (.02, .02, .02), (.02, .05, .3), (.03, .25, .08)))]
    if NIGHT:
        for i in range(6):
            for j in range(3): u, z = 2.5 + i * 4.4, -2 - j * 4.6; F.box('glow', u - .4, u + .4, v0 - .03, v0, z - .4, z + .4, (.55, .53, .48), 0, 'fu', dens=3, occ=False); W.pts.append((F.P(u, v0 - .25, z), COOL, 1.15))
    f, y, lo = c.box4(3.6, 13.5, 2.8 + .9, 12.7, 3.3, 'clad', (.66, .665, .66)); q = f[2]; plinth(f, lo); glaze(c, q, .6, lo + .12, 8.7, 2.5, 6, 'imkt', .8, (.5, .51, .52), door=3, span=3); [x.box('trim', -.1, x.W + .1, lo + 2.75, lo + 3.4, 0, .1, bl, .2, 'flrtu', dens=6) for x in f]; flat(c, f, lo + 3.1, .3, (.72, .72, .71)); fin(f)
def s_exchange(c):
    f, y, lo = c.box4(-20.4, 15.1, -6.1, 5.8, 6.8, 'brick', (.34, .20, .13)); F, Rr, B, Lf = f; plinth(f, lo); [ribbon_(c, q, lo + 1.2 + j * 3.3, 1.8, 7, 'inight', .04, frame=UP, p=.1, skip=(5,) if q is F and not j else ()) for q in (F, B) for j in (0, 1)]; u = .7 + (F.W - 1.4) / 7 * 5.5; door(c, F, u - .7, lo + .12, 1.4, 2.3, (.03, .10, .20), 5); signfit(c, F, 'exchange', u - 1.6, lo + 2.75, 3.2, .42, .04, .15); [band(c, q, lo + 6.3, lo + 6.85, .12, 'plain', CON) for q in f]; flat(c, f, lo + 6.4, .4, CON); fin(f); f, y, lo = c.box4(15.7, 21.3, -8, -.8, 2.8, 'brick', (.34, .20, .13)); shutterb(c, f[0], .8, lo + .1, 2.6, 2.2); flat(c, f, lo + 2.5, .3); fin(f)
def s_industrial(c):
    R = c.R[0]; col = c.r.choice([(.20, .26, .30), (.42, .43, .42), (.12, .19, .16)]); f, y, lo = c.box4(*R, 4.4, 'clad', col); F = f[0]; [q.zone(0, 0, q.W, lo + 1.3, 'brick', (.33, .18, .12)) for q in f]; n = max(1, int(F.W / 6)); [shutterb(c, F, F.W * (i + .5) / n - 1.7, lo + .1, 3.4, 3.3, c.r.choice([(.36, .37, .38), (.05, .12, .24), (.36, .37, .38)])) for i in range(n)]; [glaze(c, q, q.W * .5 - 1.2, lo + 1.5, 2.4, 1.2, 3, 'inight', .05, UP) for q in f[1:]]; fin(f); pitched(c, f, lo + 4.4, min(F.W, f[1].W) * .13, 'metal', (.26, .27, .27), .3, 's' if F.W > f[1].W else 't'); [lean(c, *q) for q in c.R[1:]]
def s_glenhead(c):
    """the community centre"""
    BK = (.40, .27, .17); f, y, lo = c.box4(-2.6, 13.0, -15.0, 12.9, 5.4, 'brick', BK); F, Rr, B, Lf = f; plinth(f, lo); [ribbon_(c, q, lo + 3.2, 1.5, max(2, int(q.W / 5)), 'iclass', .45, frame=UP, p=.8) for q in (F, B, Rr, Lf)]; u = F.W * .62; glaze(c, F, u - 1.6, lo + .12, 3.2, 2.5, 3, 'iclass', .6, (.05, .16, .11), door=1, lc=WRM, span=3); canopy(c, F, u, lo + 2.75, 4.6, 1.8, (.05, .16, .11), True, 'metal'); signfit(c, F, 'commcen', u - 3.0, lo + 4.75, 6, .58, .06, .3); flat(c, f, lo + 5.0, .4, (.12, .12, .125)); fin(f); lights(c, F, .2, F.W - .2, lo + 5.35, .05)
    f, y, lo = c.box4(-13.0, -2.6, 5.5, 15.1, 3.5, 'brick', BK); F, Rr, B, Lf = f; plinth(f, lo); glaze(c, F, .8, lo + .7, 6.0, 1.9, 5, 'ilib', .42, (.05, .10, .16), lc=WRM, span=5); door(c, F, 8.0, lo + .12, 1.3, 2.2, (.05, .10, .16), 4); ribbon_(c, Lf, lo + .8, 1.7, 2, 'ilib', .4); over(c, f, lo + 3.4, .5, .32, (.05, .10, .16)); fin(f)
def s_coop(c, sg='coop', col=(.01, .19, .28), bk=(.40, .25, .16)):
    R = c.R[0]; f, y, lo = c.box4(*R, 4.4, 'brick', bk); F, Rr, B, Lf = f; plinth(f, lo); g = lo + .12; w = min(F.W - 4, 14); glaze(c, F, F.W / 2 - w / 2, g, w, 2.7, int(w / 1.5), 'imkt', .82, (.5, .51, .52), door=int(w / 3), span=3)
    for q in (F, Rr, Lf): q.box('trim', -.12, q.W + .12, lo + 3.05, lo + 4.05, 0, .16, col, .25, 'flrtu', dens=6)
    signfit(c, F, sg, F.W / 2 - 3.6, lo + 3.1, 7.2, .9, .18, .9); signfit(c, Lf, sg, Lf.W / 2 - 3, lo + 3.12, 6, .84, .18, .7); shutterb(c, B, 3, g, 2.6, 2.5); door(c, B, 7, g); flat(c, f, lo + 4.05, .35, (.30, .30, .30)); fin(f); lights(c, F, 0, F.W, lo + 3.05, .18)
def s_dublet(c):
    f, y, lo = c.box4(*c.R[0], 3.75, 'harl', (.66, .63, .55)); F, Rr, B, Lf = f; DR = (.10, .012, .02); [q.zone(0, 0, q.W, lo + .8, 'plain', DR) for q in f]; g = lo + .12; m = F.W / 2; [glaze(c, F, x, lo + .95, 2.5, 1.5, 3, 'ipub', .6, (.03, .025, .025), .08, lc=WRM, span=3, rail=1.0) for x in (.8, F.W - 3.3)]; door(c, F, m - .7, g, 1.4, 2.2, DR, 4); F.box('trim', .5, F.W - .5, lo + 2.62, lo + 3.2, 0, .15, DR, .2, 'flrtu', dens=7); signfit(c, F, 'dublet', m - 3.4, lo + 2.64, 6.8, .54, .17, .6); [lantern(c, F, m + x, lo + 2.1) for x in (-1.2, 1.2)]; [glaze(c, q, q.W / 2 - 1, lo + 1, 2, 1.4, 3, 'ipub', .5, (.03, .025, .025), .08, lc=WRM, span=3) for q in (Rr, Lf)]; fin(f); pitched(c, f, lo + 3.75, min(F.W, Rr.W) * .32, 'slate', SLT, .35, 's' if F.W > Rr.W else 't'); lights(c, F, .1, F.W - .1, lo + 3.42, .3)
def s_lifestyle(c): s_coop(c, 'lifestyle', (.10, .03, .22), (.45, .44, .41))
def s_news(c):
    """gable-fronted harled box with shutters"""
    R = c.R[0]; f, y, lo = c.box4(*R, 3.7, 'harl', WHT_); F = f[0]; plinth(f, lo); parade(c, F, .2, F.W - .2, lo, [('faifleynews', (.03, .09, .28), 'imkt', .6, UP, 0)] if F.W < 13 else [('faifleynews', (.03, .09, .28), 'imkt', .6, UP, 0), (None, (.5, .5, .48), 'inight', 0, UP, 1)], 2.15, .7); fin(f); pitched(c, f, lo + 3.7, F.W * .24, 'tile', TBR, .3, 't'); lights(c, F, .2, F.W - .2, lo + 3.35, .2)
def s_roof(c):
    W = c.w; y = c.level(0, 0) + KH; R = c.R[0]; F = Frame(W, c.pt(R[0], R[3]), c.pt(R[1], R[3]), y, 1, 'trim', DKG); D_ = R[3] - R[2]; [W.cyl('metal', F.P(u, -.1, z), F.P(u, 2.6, z), .06 * S, .06 * S, (.10, .16, .13), 7) for u in (.3, F.W - .3) for z in (-.3, -D_ + .3)]; m = F.P(F.W / 2, 3.7, -D_ / 2); q = [F.P(-.3, 2.6, .3), F.P(F.W + .3, 2.6, .3), F.P(F.W + .3, 2.6, -D_ - .3), F.P(-.3, 2.6, -D_ - .3)]; [W.poly('metal', [q[i], q[(i + 1) % 4], m], (.10, .16, .13), dens=5, two=True) for i in range(4)]
def s_club(c):
    f, y, lo = c.box4(*c.R[0], 3.2, 'harl', (.58, .57, .53)); F = f[0]; [q.zone(0, 0, q.W, lo + 1.0, 'plain', (.30, .03, .03)) for q in f]; n = max(2, int(F.W / 4)); [shutterb(c, F, F.W * (i + .5) / n - .9, lo + 1.15, 1.8, 1.3, (.05, .05, .055)) if i % 2 else door(c, F, F.W * (i + .5) / n - .5, lo + .12, 1, 2.1, (.05, .05, .055), 5) for i in range(n)]; flat(c, f, lo + 2.9, .3); fin(f)
def s_trinity(c):
    """dark red brick, square tower with a flat cap, a tall gable with a pointed window"""
    W = c.w; BK = (.20, .075, .055); x0 = min(q[0] for q in c.R); s = np.array(c.b['poly'].exterior.coords)[:-1] - c.b['cen']; a = s @ c.U / S; t = s @ c.b['d'] / S; a0, a1, t0, t1 = a.min(), a.max(), t.min(), t.max(); al = a1 - a0 > t1 - t0
    R = (a0 + 4.5, a1, t0, t1) if al else (a0, a1, t0, t1 - 4.5); f, y, lo = c.box4(*R, 6.2, 'brick', BK); g = f[3] if al else f[0]; m = g.W / 2; plinth(f, lo, .4); rs = min(f[0].W, f[1].W) * .46
    for q in f:
        if q is g: continue
        n = max(2, int(q.W / 4)); [(q.box('harl', q.W * (i + .5) / n - .7, q.W * (i + .5) / n + .7, lo + 1.5, lo + 1.68, 0, .08, STN, .4, dens=5), glaze(c, q, q.W * (i + .5) / n - .5, lo + 1.7, 1.0, 3.3, 1, 'istain', .4, (.12, .10, .09), .2, lc=(1, .86, .66))) for i in range(n)]
    w = 3.2; glaze(c, g, m - w / 2, lo + 2.9, w, 3.4, 4, 'istain', .5, STN, .25, lc=(1, .84, .6), span=1); fin(f); pitched(c, f, lo + 6.2, rs, 'tile', TBR, .4, 's' if al else 't'); k = 8                    # the head of the big window
    ar = [(m + s_ * w / 2 * math.cos(q) ** .9, lo + 6.3 + 2.9 * math.sin(q)) for s_ in (1,) for q in np.linspace(0, math.pi / 2, k)] + [(m - w / 2 * math.cos(q) ** .9, lo + 6.3 + 2.9 * math.sin(q)) for q in np.linspace(math.pi / 2, 0, k)[1:]]; A = SG['istain']; W.poly('glass', [g.P(u, v, .03) for u, v in ar], tuple(.5 * x for x in (1, .84, .6)) if NIGHT else (0, 0, 0), uv=[(A[0] + (A[2] - A[0]) * (u - m + w / 2) / w, A[1] + (A[3] - A[1]) * (.55 + .4 * (v - lo - 6.3) / 2.9)) for u, v in ar], dens=8)
    for (u0, v0), (u1, v1) in zip([(m + w / 2, lo + 2.7)] + ar, ar + [(m - w / 2, lo + 2.7)]): n = nrm(np.array([v1 - v0, -(u1 - u0)])) * .32; q = [g.P(u0, v0, .08), g.P(u0 + n[0], v0 + n[1], .08), g.P(u1 + n[0], v1 + n[1], .08), g.P(u1, v1, .08)]; W.poly('harl', q, STN, dirt=.3, dens=7)
    T_ = (a0, a0 + 5.2, t1 - 5.2, t1) if al else (a0, a0 + 5.2, t1 - 5.2, t1); f, y, lo = c.box4(*T_, 15.0, 'brick', BK, dens=(6, 6, 6, 6)); H_ = lo + 15
    for q in f: m = q.W / 2; q.box('harl', -.12, q.W + .12, H_, H_ + .4, -.3, .22, STN, .4, 'flrtu', dens=5); [q.holes.append((m + x - .3, lo + 11, m + x + .3, lo + 13.6)) or q.q('plain', m + x - .3, lo + 11, m + x + .3, lo + 13.6, -.2, (.03, .03, .035), 0, dens=4) for x in (-.9, 0, .9)]; q.box('harl', m - 1.4, m + 1.4, lo + 10.8, lo + 11, 0, .1, STN, .4, dens=5)
    [glaze(c, q, q.W / 2 - .4, lo + 5, .8, 2.6, 1, 'istain', .3, (.12, .10, .09), .2, lc=(1, .86, .66)) for q in f[:1] + f[3:]]; q = f[0]; c.doors.append((q.P(q.W / 2, 0, .2)[[0, 2]], q.N[[0, 2]].copy(), True)); q.box('harl', q.W / 2 - 1.3, q.W / 2 + 1.3, lo, lo + 3.4, 0, .2, STN, .3, 'flrt', dens=8); q.box('trim', q.W / 2 - .85, q.W / 2 + .85, lo + .2, lo + 2.8, .2, .23, OAK, .2, 'flrt', dens=8); fin(f); F = f[0]; ap = F.P(F.W / 2, H_ + 1.5, -f[1].W / 2); [W.poly('metal', [q.P(0, H_ + .4, 0), q.P(q.W, H_ + .4, 0), ap], (.20, .21, .21), dens=4) for q in f]; cross3(c, ap - Y * .05, F.U[[0, 2]], 1.6, .9, .09, (.06, .06, .06), 'metal')
def s_hghall(c):
    """Hardgate Hall, the old Free Church: grey stone, a gable to the road with a turret on each corner"""
    W = c.w; ST, DR = (.30, .265, .21), (.44, .39, .30); R = c.R[0]; f, y, lo = c.box4(*R, 6.0, 'rubble', ST); al = f[0].W > f[1].W; G_ = [q for q in f if (q.W < 1.02 * min(f[0].W, f[1].W))]; to = np.array([479.14, -140.]) if c.b['cen'][1] < -100 else np.array([479., -100.]); g = min(G_, key=lambda q: min(ALLD.distance(Point(q.P(q.W / 2, 0, .3)[[0, 2]])), 99)); m = g.W / 2; e = lo + 6.0; rs = g.W / 2 * 1.02; plinth(f, lo, .5, (.24, .21, .17))
    for q in f:
        if q in G_: continue
        n = max(3, int(q.W / 3.6)); [(q.box('plain', q.W * (i + .5) / n - .62, q.W * (i + .5) / n + .62, lo + 1.7, lo + 1.86, 0, .08, DR, .5, dens=5), glaze(c, q, q.W * (i + .5) / n - .42, lo + 1.88, .84, 2.7, 1, 'istain', .34, DR, .22, lc=(1, .84, .6))) for i in range(n)]
    c.gate = g; g.holes.append((m - .95, lo + .2, m + .95, lo + 2.9)); g.box('trim', m - .95, m + .95, lo + .2, lo + 2.9, -.25, -.18, (.10, .035, .02), .2, 'f', dens=8); [g.box('plain', m + s * .95 - (.32 if s < 0 else 0), m + s * .95 + (0 if s < 0 else .32), lo, lo + 3.1, 0, .16, DR, .5, 'flrt', dens=8) for s in (-1, 1)]; W.poly('plain', [g.P(m - 1.27, lo + 3.1, .12), g.P(m + 1.27, lo + 3.1, .12), g.P(m, lo + 4.3, .12)], DR, dirt=.5, dens=8); steps(c, g, m - 1.1, lo + .2, 2.2); c.doors.append((g.P(m, 0, 0)[[0, 2]], g.N[[0, 2]].copy(), True)); [lantern(c, g, m + s * 1.6, lo + 2.4) for s in (-1, 1)]
    [glaze(c, g, m + s * g.W * .30 - .45, lo + 1.7, .9, 2.9, 1, 'istain', .34, DR, .22, lc=(1, .84, .6)) for s in (-1, 1)]; fin(f); pitched(c, f, e, rs, 'slate', SLT, .12, 's' if al else 't', vcol=DR, fasc=False); ring(c, g, m, e + rs * .28, 0, .62, .03, 'glass' if 0 else 'plain', (.05, .06, .08), 16); ring(c, g, m, e + rs * .28, .62, .84, .10, 'plain', DR, 16, dep=.1)
    for s in (0, 1):                                                        # turrets
        u = 0 if not s else g.W; h = Frame(W, g.P(u - .62, 0, .28)[[0, 2]], g.P(u + .62, 0, .28)[[0, 2]], g.P(0, 0, 0)[1], 1, 'rubble', ST); obb = ((0, 1.24, 0, e + 1.5),); h.box('rubble', 0, 1.24, 0, e + 1.5, -1.24, 0, ST, .5, 'flr', dens=6); W.poly('rubble', [h.P(1.24, 0, -1.24), h.P(0, 0, -1.24), h.P(0, e + 1.5, -1.24), h.P(1.24, e + 1.5, -1.24)], ST, dirt=.5, dens=5); h.box('plain', -.12, 1.36, e + 1.5, e + 1.72, -1.36, .12, DR, .5, 'flrtu', dens=6); W.poly('plain', [h.P(1.36, e + 1.5, -1.36), h.P(-.12, e + 1.5, -1.36), h.P(-.12, e + 1.72, -1.36), h.P(1.36, e + 1.72, -1.36)], DR, dens=5); ap = h.P(.62, e + 3.9, -.62); b = [h.P(0, e + 1.72, 0), h.P(1.24, e + 1.72, 0), h.P(1.24, e + 1.72, -1.24), h.P(0, e + 1.72, -1.24)]; [W.poly('slate', [b[i], b[(i + 1) % 4], ap], SLT, dirt=.4, dens=6) for i in range(4)]
    for R in c.R[1:3]: f, y, lo = c.box4(*R, 4.2, 'rubble', ST); plinth(f, lo, .4, (.24, .21, .17)); [glaze(c, q, q.W * (i + .5) / k - .4, lo + 1.3, .8, 2.0, 1, 'istain', .22, DR, .2, lc=(1, .84, .6)) for q in f for k in (max(1, int(q.W / 3.4)),) for i in range(k)]; fin(f); pitched(c, f, lo + 4.2, min(f[0].W, f[1].W) * .42, 'slate', SLT, .15, 's' if f[0].W > f[1].W else 't', vcol=DR)
    lights(c, g, .2, g.W - .2, e - .2, .1)
from shapely.strtree import STRtree as _ST
ALLD = unary_union([r['line'] for r in ROADS if r['name'] in ('Dumbarton Road', 'Cochno Road', 'Glasgow Road')])
def s_hall(c): f, y, lo = c.box4(*c.R[0], 3.4, 'brick', (.47, .285, .155)); plinth(f, lo); [ribbon_(c, q, lo + .95, 1.6, max(2, int(q.W / 4.5)), 'iclass', .45, frame=UP, p=.5, skip=(1,) if q is f[0] else ()) for q in f]; F = f[0]; n = max(2, int(F.W / 4.5)); u = .7 + (F.W - 1.4) / n * 1.5; door(c, F, u - .8, lo + .12, 1.6, 2.3, (.05, .10, .22), 4); fin(f); pitched(c, f, lo + 3.4, min(F.W, f[1].W) * .24, 'metal', (.27, .285, .295), .5, 's' if F.W > f[1].W else 't')
def s_school(c): x, z = c.b['cen']; (s_carleith if x < -300 else SPEC['stmaryps'] if x < 300 else s_edin if x < 1100 else s_stjps)(c)
SPEC = dict(hghall=s_hghall, dublet=s_dublet, stmary=s_stmary, stmaryhall=s_stmaryhall, school=s_school, nursery=s_nursery, pfc=s_pfc, stjc=s_stjc, shopsS=s_shopsS, shopsN=s_shopsN, vets=s_vets, peugeot=s_peugeot, hotel=s_hotel, goldenhill=s_goldenhill, spring=s_spring, esso=s_esso, exchange=s_exchange, industrial=s_industrial, glenhead=s_glenhead, coop=s_coop, lifestyle=s_lifestyle, news=s_news, roof=s_roof, club=s_club, trinity=s_trinity, hall=s_hall, church=s_trinity)
exec(open(HERE + '/chapel_b.py').read())
exec(open(HERE + '/glasgow_b.py').read())
exec(open(HERE + '/dalgleish_b.py').read())
exec(open(HERE + '/town_b.py').read())
exec(open(HERE + '/cbhomes.py').read())
exec(open(HERE + '/cbland.py').read())
exec(open(HERE + '/cbfronts.py').read())
exec(open(HERE + '/cbhall.py').read())
exec(open(HERE + '/cbretail.py').read())
exec(open(HERE + '/cbpaul.py').read())
exec(open(HERE + '/cbpaul2.py').read())
exec(open(HERE + '/cbpaul3.py').read())
exec(open(HERE + '/cbpaul4.py').read())
exec(open(HERE + '/cbpaul5.py').read())
exec(open(HERE + '/cbpaul6.py').read())
exec(open(HERE + '/cbpaul7.py').read())
exec(open(HERE + '/cbpaul8.py').read())
exec(open(HERE + '/cbpaul10.py').read())
exec(open(HERE + '/cbpaul11.py').read())
exec(open(HERE + '/cbpaul12.py').read())
exec(open(HERE + '/cbpaul13.py').read())
exec(open(HERE + '/cbpaul14.py').read())
exec(open(HERE + '/cbpaul15.py').read())
exec(open(HERE + '/cbpaul16.py').read())
exec(open(HERE + '/cbpaul17.py').read())
exec(open(HERE + '/cbpaul18.py').read())
exec(open(HERE + '/cbpaul19.py').read())
exec(open(HERE + '/cbpaul20.py').read())
exec(open(HERE + '/cbpaul21.py').read())
exec(open(HERE + '/cbpaul22.py').read())
exec(open(HERE + '/cbpaul23.py').read())
exec(open(HERE + '/cbpaul24.py').read())
exec(open(HERE + '/cbpaul25.py').read())
exec(open(HERE + '/cbpaul26.py').read())
exec(open(HERE + '/cbpaul27.py').read())
exec(open(HERE + '/cbpaul28.py').read())
_dw = dwelling
def dwelling(w, b):
    k = b['kind']; c = landwell(w, b) if b.get('new') or b['id'] in LANDM else None
    if c is not None: return c
    if not k.startswith('sp_') or k[3:] not in SPEC: return _dw(w, b)
    c = House(w, b); SPEC[k[3:]](c)
    if k not in ('sp_esso', 'sp_roof'): w.solids.append([[float(x), float(z)] for x, z in list(b['poly'].simplify(.05).exterior.coords)[:-1]])
    return c

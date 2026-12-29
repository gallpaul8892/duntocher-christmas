# ================================================= Clydebank's own landmarks and its big shops (exec'd after cbhomes.py)
LANDM = {}
def landm(i):
    def f(fn): LANDM[i] = fn; return fn
    return f
def nearface(f, v): v = np.array(v, float); v /= np.linalg.norm(v); return max(f, key=lambda q: q.N[0] * v[0] + q.N[2] * v[1])
def facing2(F, v): v = np.array(v, float); v /= np.linalg.norm(v); return F.N[0] * v[0] + F.N[2] * v[1]
def disc2(c, F, n, u, v, r, d, lit=.0, m=24):
    """a round picture (a clock face) from the second sheet"""
    a = SG2[n]; cx, cy, rx, ry = (a[0] + a[2]) / 2, (a[1] + a[3]) / 2, (a[2] - a[0]) / 2, (a[3] - a[1]) / 2; k = (lit,) * 3 if NIGHT else (0, 0, 0); A_ = [2 * math.pi * i / m for i in range(m)]
    for i in range(0, m - 2, 2): I_ = [0, i + 1, i + 2]; I_ = [0, i + 1, i + 2, min(i + 3, m - 1)] if i + 3 < m else I_; c.w.poly('sign2', [F.P(u + r * math.cos(A_[j]), v + r * math.sin(A_[j]), d) for j in I_], k, uv=[(cx + rx * math.cos(A_[j]), cy + ry * math.sin(A_[j])) for j in I_], dens=10)
BLOND, REDS = (.44, .385, .285), (.33, .165, .115)
def sash(c, F, u, v, w, h, use='kit', col=None, head=0.):
    """a stone building's window: raised margins, sill and maybe a hood"""
    m = col or tuple(min(.7, x * 1.12) for x in F.col); [F.box(F.mat, a, b, v - .02, v + h + .02, 0, .07, m, .3, 'flr', dens=7) for a, b in ((u - .2, u), (u + w, u + w + .2))]; F.box(F.mat, u - .24, u + w + .24, v + h, v + h + .26, 0, .09, m, .3, 'flrtu', dens=7); F.box(F.mat, u - .26, u + w + .26, v - .2, v, 0, .12, m, .5, 'flrtu', dens=7); window(c, F, u, v, w, h, 'win1' if w < 1.25 else 'win2', use, (.10, .105, .11))
    if head: F.box(F.mat, u - .32, u + w + .32, v + h + .26, v + h + .38, 0, .20, m, .3, 'flrtu', dens=6)
@landm(235515072)
def l_townhall(c):
    """Clydebank Town Hall, 1902: the long stone front on Dumbarton Road, its carved door and the clock tower at the Hall Street end"""
    b = c.b; W = c.w; FR = (.6, -.8); ST = BLOND; y = min(q[2] for q in b['seg']); RF = (.075, .08, .088)
    A0, A1, T0, T1 = -34.0, -22.6, -17.0, 18.9; e_ = 10.2
    f, y, lo = c.box4(A0, A1, T0, T1, e_, 'ashlar', ST, dens=(6, 5, 4, 5), y=y); pitched(c, f, e_ + lo, 3.5, 'slate', RF, .35, 't'); F = nearface(f, FR); g1, g2 = lo + .55, lo + 5.35
    for q in f: q.box('ashlar', -.06, q.W + .06, lo, lo + .55, 0, .10, tuple(x * .85 for x in ST), .7, 'ft', dens=6); q.box('ashlar', -.08, q.W + .08, lo + 4.72, lo + 4.98, 0, .14, ST, .4, 'ftu', dens=6); q.box('ashlar', -.2, q.W + .2, lo + e_ - .55, lo + e_ - .12, 0, .34, tuple(min(.6, x * 1.06) for x in ST), .4, 'flrtu', dens=6)
    L = F.W; mid = L / 2 - 1.2                                          # tower on the far right as you face it (the Hall Street side)
    right = np.dot(F.U[[0, 2]], (-.8, -.6)) > 0; tu = (L - 6.6) if right else .6; oth = .5 if right else L - 5.9
    for u0 in np.linspace(oth + (6.6 if right else -18), mid - 4.1 if right else mid - 4.1, 3) if right else np.linspace(tu + 7.6, mid - 4.1, 3): sash(c, F, u0, g1 + .75, 1.15, 2.25); sash(c, F, u0, g2 + .75, 1.15, 2.7, 'live', None, 1)
    for u0 in np.linspace(mid + 3.0, (tu - 2.2) if right else oth - 2.0, 4): sash(c, F, u0, g1 + .75, 1.15, 2.25); sash(c, F, u0, g2 + .75, 1.15, 2.7, 'live', None, 1)
    # the end bay: a tall round-headed window under a curved hood
    def arch(F, u, v, w, h, use='wins', d0=0.):
        swin(c, F, u, v, w, h, tuple(min(.6, x * 1.12) for x in ST), .22, .07, use, 'live', (.10, .105, .11))
    ob = oth + 2.0; F.box('ashlar', oth - .1, oth + 5.3, lo, lo + e_ + .9, 0, .38, ST, .4, 'flrt', dens=6)
    Fb = Frame(W, F.P(oth - .1, 0, .38)[[0, 2]], F.P(oth + 5.3, 0, .38)[[0, 2]], y + KH - lo * S, .01, 'ashlar', ST); Fb.lo = lo; arch(Fb, oth * 0 + 1.8, g1 + .7, 1.6, 2.5); arch(Fb, 1.8, g2 + .5, 1.6, 3.4); ring(c, Fb, 2.7, lo + e_ - .3, 2.1, 2.55, .12, 'ashlar', ST, 12, .25, math.pi - .25, .3)
    # the door, its columns and the broken pediment with the figures over it
    F.box('ashlar', mid - 2.5, mid + 2.5, lo, lo + e_ + .5, 0, .55, ST, .4, 'flrt', dens=6); Fc = Frame(W, F.P(mid - 2.5, 0, .55)[[0, 2]], F.P(mid + 2.5, 0, .55)[[0, 2]], y + KH - lo * S, .01, 'ashlar', ST); Fc.lo = lo
    slabdoor(c, Fc, 1.6, lo + .15, 1.8, 3.0, (.02, .021, .024), 2, .5); arch(Fc, 1.55, g2 + .55, 1.9, 3.3); m = tuple(min(.6, x * 1.12) for x in ST); [W.cyl('ashlar', Fc.P(x, lo + 4.98, .30), Fc.P(x, lo + e_ - .55, .30), .20 * S, .17 * S, m, 12, dirt=.3, dens=6) for x in (.55, 1.05, 3.95, 4.45)]; [Fc.box('ashlar', x - .5, x + .5, lo + 3.6, lo + 4.98, 0, .55, m, .4, 'flrtu', dens=6) for x in (.8, 4.2)]; Fc.box('ashlar', .2, 4.8, lo + 3.55, lo + 3.9, 0, .7, m, .4, 'flrtu', dens=6)
    Fc.box('ashlar', -.1, 5.1, lo + e_ - .55, lo + e_ + .1, 0, .55, m, .4, 'flrtu', dens=6); Fc.box('ashlar', .5, 4.5, lo + e_ + .1, lo + e_ + 1.5, -.7, .3, m, .4, 'flrt', dens=6); [Fc.box('ashlar', x - .32, x + .32, lo + e_ + 1.5, lo + e_ + 2.2, -.5, .15, m, .4, 'flrt', dens=6) for x in (.85, 4.15)]; [W.cyl('ashlar', Fc.P(x, lo + e_ + 2.2, -.18), Fc.P(x, lo + e_ + 3.0, -.18), .16 * S, .30 * S, m, 10, dens=5) for x in (.85, 4.15)]
    for dx, h, r_ in ((0, 2.3, .30), (-.62, 1.45, .28), (.62, 1.45, .28)): W.cyl('ashlar', Fc.P(2.5 + dx, lo + e_ + 1.5, -.2), Fc.P(2.5 + dx, lo + e_ + 1.5 + h * .72, -.2), r_ * S, r_ * .62 * S, m, 9, dens=5); W.cyl('ashlar', Fc.P(2.5 + dx, lo + e_ + 1.5 + h * .70, -.2), Fc.P(2.5 + dx, lo + e_ + 1.5 + h * .88, -.2), .17 * S, .20 * S, m, 8, dens=5); W.cyl('ashlar', Fc.P(2.5 + dx, lo + e_ + 1.5 + h * .88, -.2), Fc.P(2.5 + dx, lo + e_ + 1.5 + h, -.2), .20 * S, .06 * S, m, 8, dens=5)
    nm = 'Clydebank Town Hall'; nm in SG2 and name_sign(c, Fc, nm, 2.5, lo + 4.12, 3.4, .55, .6)
    [lantern(c, Fc, x, lo + 3.4) for x in (.25, 4.75)]
    # the clock tower
    a_ = F.P(tu, 0, .5)[[0, 2]]; e2 = F.P(tu + 5.9, 0, .5)[[0, 2]]; n_ = -F.N[[0, 2]]; P4 = [a_, e2, e2 + n_ * 5.9 * S, a_ + n_ * 5.9 * S]; TH = 24.5; fr = [Frame(W, P4[i], P4[(i + 1) % 4], y + KH - lo * S, TH + lo, 'ashlar', ST, .45, 6) for i in range(4)]
    for i, q in enumerate(fr):
        q.lo = lo; [q.box('ashlar', -.1, q.W + .1, lo + v, lo + v + .32, 0, .16, m, .4, 'flrtu', dens=6) for v in (4.72, 10.6, 17.2)]; [q.box('ashlar', a, a + .75, lo + 10.9, lo + TH - .8, 0, .12, m, .4, 'flrt', dens=6) for a in (0, q.W - .75)]; q.box('ashlar', -.35, q.W + .35, lo + TH - .8, lo + TH, 0, .42, m, .4, 'flrtu', dens=6)
        if i == 0: arch(q, 2.1, g1 + .7, 1.7, 2.6); arch(q, 2.1, g2 + .4, 1.7, 3.5); ring(c, q, 2.95, lo + 9.2, 2.0, 2.4, .2, 'ashlar', m, 12, .2, math.pi - .2, .3)
        q.holes.append((2.62, lo + 12.6, 3.28, lo + 15.4)); q.q('plain', 2.62, lo + 12.6, 3.28, lo + 15.4, -.2, (.02, .02, .024), .2, dens=6); ring(c, q, 2.95, lo + 20.3, 1.62, 1.98, .15, 'ashlar', m, 24, 0, 2 * math.pi, .15); disc2(c, q, 'clock', 2.95, lo + 20.3, 1.62, .06, .62); q.finish()
    top = y + KH + TH * S; Q = lambda p: (p[0], top, p[1]); W.poly('ashlar', [Q(p) for p in P4], tuple(x * .8 for x in ST), dirt=.5, dens=4); cen = sum(P4) / 4; pt = lambda r, k, h, n=8, r0=22.5: (cen[0] + r * S * math.cos(math.radians(r0 + 360 / n * k)), top + h * S, cen[1] + r * S * math.sin(math.radians(r0 + 360 / n * k)))
    for p in P4: v = cen + (p - cen) * .86; W.cyl('ashlar', (v[0], top, v[1]), (v[0], top + 1.3 * S, v[1]), .34 * S, .30 * S, m, 8, dens=5); W.cyl('ashlar', (v[0], top + 1.3 * S, v[1]), (v[0], top + 2.3 * S, v[1]), .30 * S, .03 * S, m, 8, dens=5)
    up = lambda q: q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0 else q[::-1]
    W.cyl('ashlar', (cen[0], top, cen[1]), (cen[0], top + 1.0 * S, cen[1]), 2.25 * S, 2.25 * S, m, 8, dens=5); [W.cyl('ashlar', pt(1.85, k, 1.0), pt(1.85, k, 3.9), .24 * S, .22 * S, m, 8, dens=5) for k in range(8)]; W.cyl('plain', (cen[0], top + 1.0 * S, cen[1]), (cen[0], top + 3.9 * S, cen[1]), 1.05 * S, 1.05 * S, (.05, .05, .055), 8, dens=3); W.cyl('ashlar', (cen[0], top + 3.9 * S, cen[1]), (cen[0], top + 4.4 * S, cen[1]), 2.4 * S, 2.4 * S, m, 12, dens=5); W.poly('ashlar', up([pt(2.4, k, 4.4, 12, 0) for k in range(12)]), m, dens=4)
    prof = [(2.05, 4.4), (1.98, 5.0), (1.75, 5.7), (1.35, 6.35), (.8, 6.8), (.3, 7.0)]; [W.cyl('ashlar', (cen[0], top + h0 * S, cen[1]), (cen[0], top + h1 * S, cen[1]), r0 * S, r1 * S, m, 14, dens=5) for (r0, h0), (r1, h1) in zip(prof, prof[1:])]; W.cyl('ashlar', (cen[0], top + 6.9 * S, cen[1]), (cen[0], top + 8.0 * S, cen[1]), .26 * S, .05 * S, m, 8, dens=4)
    [chimney(c, F, u, -5.7, lo + e_ + 2.7, 2.3, 1.7, .8, 'ashlar', ST, 3) for u in (mid - 5.5, mid + 5.0)]
    NIGHT and [c.w.pts.append((F.P(u, 4., 2.0), (1, .80, .52), .9)) for u in (oth + 2.6, mid - 5, mid + 6, tu + 3)]
    fin(f)
    # the hall behind it, and the lower wings round its yard
    h2, y2, l2 = c.box4(-22.6, 19.4, -10.8, 7.4, 9.2, 'brick', (.36, .20, .14), dens=(4, 4, 4, 4), y=y); pitched(c, h2, 9.2 + l2, 4.2, 'slate', RF, .3, 's'); [rows(c, q, l2, l2 + 9.2, 4.4, 1.5, 2.4, 3.6, 'win2', 'kit', UP, 1.2) for q in h2]; fin(h2)
    for R, h in (((-22.6, 19.4, 7.4, 18.9), 7.6), ((-22.6, 5.0, -17.0, -10.8), 7.6), ((19.4, 34.2, 13.2, 19.2), 8.4), ((19.4, 29.6, -10.4, 13.2), 4.6)): g, _, l3 = c.box4(*R, h + .4, 'brick' if h < 8 else 'ashlar', (.38, .22, .15) if h < 8 else ST, dens=(4, 4, 4, 4), y=y); flat(c, g, l3 + h, .4); [rows(c, q, l3, l3 + h, 3.7, 1.4, 1.9, 3.4, 'win2', 'kit', UP, 1.) for q in g if c.open(q, q.W / 2, l3 + 2)]; fin(g)
def glasswall(c, F, u, v, w, h, n, col, lit=.35, lc=COOL, fr=(.55, .56, .57), rail=(), dep=.08):
    """tinted curtain wall: panes in one flat colour with white or dark ribs"""
    F.holes.append((u, v, u + w, v + h)); a = SG['inight']; lit_ = tuple(lit * x * y for x, y in zip(lc, col)) if NIGHT else (0, 0, 0)
    cx, cy = a[0] + (a[2] - a[0]) * .5, a[1] + (a[3] - a[1]) * .35; F.q('trim', u, v, u + w, v + h, -dep, tuple(x * .5 for x in col), 0, dens=4); [(lambda k: F.q('glass', u + w * i / n, v, u + w * (i + 1) / n, v + h, -dep + .02, tuple(x * k for x in lit_), 0, uv=[(cx, cy)] * 4, dens=6))(c.r.choice([.25, .6, 1., 1., 1.3])) for i in range(n)]
    [F.box('trim', u + w * i / n - .04, u + w * i / n + .04, v, v + h, -dep, .05, fr, .2, 'flr', dens=5, occ=False) for i in range(n + 1)]; [F.box('trim', u, u + w, v + q, v + q + .08, -dep, .05, fr, .2, 'ftu', dens=5, occ=False) for q in (0, h - .08, *rail)]
    if NIGHT and max(lit_) > .03: c.w.emit.append((np.array([F.P(u, v, .02), F.P(u + w, v, .02), F.P(u + w, v + h, .02), F.P(u, v + h, .02)]), F.N, tuple(.6 * x for x in lit_)))
TEAL = (.30, .52, .48)
def vault(c, F, u, w, base, dep, sign=None, col=TEAL, out=2.6):
    """the shopping centre's glass barrel over a white portico"""
    W = c.w; r = w / 2; n = 14; P = F.P; WH = (.72, .73, .73); lit = tuple(.42 * x for x in (.75, 1, .92)) if NIGHT else (0, 0, 0); a = SG['inight']; uv = [(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])]
    pts = [(u + r - r * math.cos(math.pi * i / n), base + r * .92 * math.sin(math.pi * i / n)) for i in range(n + 1)]
    for (u0, v0), (u1, v1) in zip(pts, pts[1:]):
        k = max(1, int(dep / 5)); [W.poly('glass', [P(u0, v0, out - (dep) * j / k), P(u1, v1, out - dep * j / k), P(u1, v1, out - dep * (j + 1) / k), P(u0, v0, out - dep * (j + 1) / k)][::1], lit, uv=uv, dens=3) for j in range(k)]; W.poly('glass', [P(u + r, base, out - .05), P(u1, v1, out - .05), P(u0, v0, out - .05)], tuple(.8 * x for x in lit), uv=uv[:3], dens=5)
        W.cyl('trim', P(u0, v0, out), P(u1, v1, out), .11 * S, .11 * S, WH, 5, dens=4)
    for (u0, v0) in pts[::2]: W.cyl('trim', P(u0, v0 + .05, out), P(u0, v0 + .05, out - dep), .05 * S, .05 * S, WH, 4, dens=3); W.cyl('trim', P(u + r, base, out), P(u0, v0, out), .045 * S, .045 * S, WH, 4, dens=4)
    F.box('trim', u - .3, u + w + .3, base - .55, base, 0, out + .1, WH, .3, 'flrtu', dens=6); [W.cyl('trim', P(x, 0, out - .3), P(x, base - .55, out - .3), .19 * S, .19 * S, WH, 12, dirt=.3, dens=6) for x in np.linspace(u + .3, u + w - .3, max(4, int(w / 2.6) + 1)) if abs(x - u - r) > 1.4]
    lo = F.lo; glaze(c, F, u + .4, lo + .1, w - .8, base - .75 - lo, max(4, int(w / 1.6)), 'inight', .7, (.70, .71, .71), door=int(w / 3.2), lc=COOL); sign and name_sign(c, F, sign, u + r, base + .35, min(w * .62, 6.2), 1.1, out + .05)
    NIGHT and [W.pts.append((P(u + r + x, base - .8, out + .4), (.9, 1, .96), .9)) for x in (-w / 4, w / 4)]
def bricks2(c, F, lo, top, base=2.9, low=(.47, .36, .235), up=(.115, .062, .050)):
    F.zone(0, 0, F.W, lo + base, 'brick', low); F.zone(0, lo + base, F.W, F.H, 'brick', up); F.box('plain', 0, F.W, lo + base, lo + base + .22, 0, .10, (.52, .51, .48), .5, 'ftu', dens=5)
def bays2(c, F, lo, base, used, sh=.30, shops=True):
    """the ground floor of the centre: brick piers, service doors, and a shop front wherever there really is one"""
    n = max(1, round(F.W / 4.6)); w = F.W / n; r = c.r; i = 0
    while i < n:
        u = i * w; nm = None
        if shops and i + 1 < n:
            p = F.P(u + w, 0, -4.)[[0, 2]]; nm = poi_at(*p, 9., used=used)
        if nm and c.open(F, u + w, lo + 1, 1.5):
            used.add(nm); glaze(c, F, u + .3, lo + .1, 2 * w - .6, 2.75, max(4, round(w)), 'icafe' if any(k in nm for k in ('Nando', 'McDon', 'Booffi', 'Domino', 'Subway', 'Hatch', 'Greggs', 'Costa')) else 'imkt', .62, (.12, .125, .13), door=1, lc=COOL if r.random() < .5 else WRM, span=3); F.box('trim', u + .1, u + 2 * w - .1, lo + 2.95, lo + 3.95, 0, .18, (.055, .058, .062), .3, 'flrtu', dens=6); name_sign(c, F, nm, u + w, lo + 3.02, 2 * w - .8, .85, .2); i += 2; continue
        F.box('brick', u, u + .55, lo, lo + base, 0, .22, (.47, .36, .235), .5, 'flr', dens=6)
        if NIGHT and i % 3 == 1 and c.open(F, u + w / 2, lo + 1, 1.2): F.box('glow', u + w / 2 - .22, u + w / 2 + .22, lo + base - .25, lo + base - .12, .0, .18, (.6, .5, .34), 0, 'flrtu', dens=6, occ=False); c.w.pts.append((F.P(u + w / 2, lo + base - .4, .9), (1, .80, .52), 1.1))
        if r.random() < sh and c.open(F, u + w / 2, lo + 1, 1.2): (shutterb(c, F, u + 1.0, lo + .05, w - 1.5, base - .35, r.choice([(.30, .31, .32), (.20, .21, .23), (.10, .14, .20)])) if r.random() < .45 else door(c, F, u + w / 2 - .5, lo + .08, 1.05, 2.15, r.choice([(.03, .032, .036), (.05, .09, .16), (.10, .10, .10)]), 5, True))
        i += 1
def skylight(c, a0, a1, t0, t1, y, h, along='a'):
    """a long pitched rooflight on the roof"""
    W = c.w; g = lambda a, t, z: (lambda p: (p[0], y + z * S, p[1]))(c.pt(a, t)); lit = tuple(.22 * x for x in (.75, 1, .92)) if NIGHT else (0, 0, 0); A = SG['inight']; uv = [(A[0], A[1]), (A[2], A[1]), (A[2], A[3]), (A[0], A[3])]; L = a1 - a0 if along == 'a' else t1 - t0; n = max(1, int(L / 4)); WH = (.60, .61, .61)
    for i in range(n):
        s0, s1 = i / n, (i + 1) / n
        if along == 'a': q0, q1, m0, m1 = lambda s, z: g(a0 + L * s, t0, z), lambda s, z: g(a0 + L * s, t1, z), 0, 0; ridge = lambda s: g(a0 + L * s, (t0 + t1) / 2, h)
        else: q0, q1 = lambda s, z: g(a0, t0 + L * s, z), lambda s, z: g(a1, t0 + L * s, z); ridge = lambda s: g((a0 + a1) / 2, t0 + L * s, h)
        for q in (q0, q1):
            z = [q(s0, .4), q(s1, .4), ridge(s1), ridge(s0)]; z = z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1]; W.poly('glass', z, lit, uv=uv, dens=2); W.cyl('trim', q(s0, .42), ridge(s0), .05 * S, .05 * S, WH, 4, dens=2)
            b0 = [q(s0, 0), q(s1, 0), q(s1, .4), q(s0, .4)]; W.poly('trim', b0, WH, dens=2); W.poly('trim', b0[::-1], WH, dens=2)
        W.cyl('trim', ridge(s0), ridge(s1), .08 * S, .08 * S, WH, 4, dens=2)
    for s in (0, 1):
        z = [q0(s, .4), q1(s, .4), ridge(s)]; [W.poly('glass', k, lit, uv=uv[:3], dens=2) for k in (z, z[::-1])]
def _mallstyle(c, vaults=(), base=2.9):
    used = set(); done = set()
    def face(c, F, lo, top, outer, main):
        if not outer or F.W < 1.2: outer or bricks2(c, F, lo, top, -.2); return
        bricks2(c, F, lo, top, min(base, top - lo - .6)); F.lo = lo; cut = []
        for k, (x, z, v, w, dep, nm) in enumerate(vaults):
            p0, p1 = F.P(0, 0, 0)[[0, 2]], F.P(F.W, 0, 0)[[0, 2]]; q = np.array([x, z]); t = (q - p0) @ F.U[[0, 2]] / S
            if k not in done and facing2(F, v) > .75 and abs((q - p0) @ F.N[[0, 2]]) / S < 14 and w / 2 - 2 < t < F.W - w / 2 + 2: done.add(k); u = min(max(.2, t - w / 2), F.W - w - .2); vault(c, F, u, w, lo + 3.7, dep, nm); cut.append((u - 1, u + w + 1))
        if F.W > 3.5 and not cut: bays2(c, F, lo, base, used)
        elif cut:
            for a, b in ((0, cut[0][0]), (cut[-1][1], F.W)):
                if b - a > 5:
                    G = Frame(c.w, F.P(a, 0, .0)[[0, 2]], F.P(b, 0, .0)[[0, 2]], F.O[1], .01, F.mat, F.col); G.lo = lo; G.holes = F.holes if False else []; [G.box('brick', x, x + .55, lo, lo + base, 0, .22, (.47, .36, .235), .5, 'flr', dens=6) for x in np.arange(.4, b - a - .6, 4.6)]
    return dict(mat='brick', col=(.115, .062, .050), face=face, par=.7, cope=(.40, .41, .41), roof=lambda c, h, t, a: ('felt', (.13, .13, .135)))
@landm(897327718)
def l_mall(c):
    """the Clyde Shopping Centre"""
    R = blockwork(c, _mallstyle(c, [(566, 1436, (-1, -.2), 11.5, 22, 'Clyde Shopping Centre'), (603, 1638, (0, 1), 13.5, 26, 'Clyde Shopping Centre'), (640, 1560, (1, .1), 9., 14, 'Clyde Shopping Centre')])); y = min(q[2] for q in c.b['seg']) + KH
    for a0, a1, t0, t1, al in ((-118, 150, 32, 39, 'a'), (30, 37, -58, 28, 't'), (-60, 24, -8, -1, 'a')):
        z = sbox(a0, t0, a1, t1); hh = max([h for p, h, t in R if p.intersection(z).area > 20] or [5.4]); skylight(c, a0, a1, t0, t1, y + (hh + .05) * S, 2.6, al)
@landm(118929633)
def l_mallS(c):
    """its south end, over the canal, with the co-op's red brick behind"""
    blockwork(c, _mallstyle(c, [(545, 1690, (-.3, -1), 12., 20, 'Clyde Shopping Centre'), (580, 1665, (0, -1), 12., 20, 'Clyde Shopping Centre')]))
@landm(507326033)
def l_leisure(c):
    """Clydebank Leisure Centre: glossy black brick below, silver standing seams above, green glass"""
    b = c.b; done = [0]; BK, SV = (.030, .031, .036), (.60, .62, .64); y = min(q[2] for q in b['seg'])
    def face(c, F, lo, top, outer, main):
        h1 = 6.2; F.zone(0, 0, F.W, lo + h1, 'brick', BK)
        if F.W < 6: F.zone(0, lo + h1, F.W, F.H, 'brick', BK); return
        F.zone(0, lo + h1, 5.4, F.H, 'brick', BK)
        if outer and F.W > 18:
            n = max(1, int((F.W - 14) / 20)); 
            for i in range(n):
                u = 7.5 + i * (F.W - 13) / n; w = min(13., (F.W - 13) / n - 3)
                if w > 3 and c.open(F, u + w / 2, lo + 1, 1.5): glasswall(c, F, u, lo + .5, w, 4.4, max(3, int(w / 1.3)), (.55, .80, .66), .55, (1, 1, .92), (.10, .105, .11))
            if not done[0] and facing2(F, (.76, -.65)) > .6: done[0] = 1; u = F.W * .62; F.box('trim', u, u + 13, lo + 3.4, lo + 3.8, 0, 3.4, BK, .2, 'flrtu', dens=5); glaze(c, F, u + 1, lo + .1, 11, 3.2, 8, 'inight', .75, (.05, .052, .056), door=3, lc=WRM); name_sign(c, F, 'Clydebank Leisure Centre', u + 6.5, lo + 6.9, 9.5, 1.25, .08); NIGHT and c.w.pts.append((F.P(u + 6.5, lo + 3.2, 2), (1, .85, .6), 1.4))
    blockwork(c, dict(mat='vclad', col=SV, face=face, par=.4, cope=(.10, .105, .11), roof=lambda c, h, t, a: ('metal', (.42, .43, .44))), (lambda pg: (pg, [(pg, 14.2, None)], [(-12, 14, -9, 8, 18.6)]))(mass(c)[0]))
@landm(95794757)
def l_college(c):
    """the college at Queens Quay: pale block base, white framed boxes of ribbon windows, teal stair towers"""
    pg, R, plant = mass(c); done = [0]; WHT_, BS, FRM = (.64, .655, .67), (.50, .44, .34), (.10, .105, .11)
    def face(c, F, lo, top, outer, main):
        if F.W < 2.5: return
        n = max(2, round((top - lo) / 4.4)); fh = (top - lo) / n; F.zone(0, 0, F.W, lo + fh * .92, 'pblock', BS)
        if not outer: rows(c, F, lo, top, fh, 2.2, 1.5, 3.4, 'win3', 'kit', FRM); return
        k = max(1, round(F.W / 27)); w = F.W / k
        for i in range(k):
            u = i * w; tw = 4.4 if w > 16 else 0
            if tw and c.open(F, u + tw / 2 + .3, lo + 1, 1.5): glasswall(c, F, u + .3, lo + .3, tw - .6, top - lo - 1.0, 3, (.20, .50, .52), .42, (.8, 1, 1), FRM, [fh * j for j in range(1, n)])
            for j in range(n):
                v = lo + j * fh + (1.0 if j else 1.1); a, e = u + tw + .8, u + w - .8
                if e - a < 2.2: continue
                q = max(1, round((e - a) / 7.6)); pw = (e - a) / q
                for z in range(q):
                    if c.open(F, a + pw * (z + .5), lo + 1): glaze(c, F, a + pw * z + .2, v, pw - .4, 1.75 if j else 2.0, max(3, round(pw / 1.25)), 'iclass' if (i + j + z) % 3 else 'ioff', c.r.choice([0, 0, .25, .5]), FRM, span=3)
            if w > 16: [F.box('trim', *b_, 0, .55, (.70, .71, .72), .25, 'flrtu', dens=5) for b_ in ((u + tw + .2, u + w - .2, lo + fh * .94, lo + fh * .94 + .4), (u + tw + .2, u + w - .2, top - .75, top - .35), (u + tw + .2, u + tw + .6, lo + fh * .94, top - .35), (u + w - .6, u + w - .2, lo + fh * .94, top - .35))]
        if not done[0] and F.W > 24 and facing2(F, (.2, -1)) > .7: done[0] = 1; u = F.W / 2; F.box('trim', u - 5, u + 5, lo + 3.1, lo + 3.5, 0, 3.2, (.70, .71, .72), .2, 'flrtu', dens=5); [c.w.cyl('trim', F.P(u + x, 0, 2.9), F.P(u + x, lo + 3.1, 2.9), .12 * S, .12 * S, (.6, .61, .62), 10, dens=5) for x in (-4.6, 4.6)]; name_sign(c, F, 'West College Scotland - Clydebank Campus', u, lo + 3.62, 9., .72, 2.2); NIGHT and c.w.pts.append((F.P(u, lo + 2.8, 1.8), (1, .88, .66), 1.4))
    blockwork(c, dict(mat='clad', col=WHT_, face=face, par=.5, cope=(.55, .56, .57), roof=lambda c, h, t, a: ('metal', (.40, .41, .42))), (pg, R, plant))
def _palebrick(c, fl, band_, sign, fr=(.035, .037, .042), entry=None):
    done = [0]; BR = (.47, .405, .315)
    def face(c, F, lo, top, outer, main):
        if F.W < 1.8: return
        n = max(1, round((top - lo) / fl)); fh = (top - lo) / n; ok = lambda u: c.open(F, u, lo + 1); r = c.r
        if outer and not done[0] and F.W > 10 and facing2(F, entry) > .7: done[0] = 1; u = F.W * .5; glaze(c, F, u - 4.5, lo + .1, 9, 2.8, 7, 'inight', .75, (.12, .05, .03), door=3, lc=WRM); F.box('trim', u - 5, u + 5, lo + 2.95, lo + 3.2, 0, 1.6, (.16, .07, .04), .3, 'flrtu', dens=5); name_sign(c, F, sign, u, lo + 3.25, 6.4, .7, .1); NIGHT and c.w.pts.append((F.P(u, lo + 2.6, 1.4), (1, .82, .55), 1.2))
        for j in range(n):
            if j == n - 1 and band_ and F.W > 12 and outer: glasswall(c, F, .6, lo + j * fh + .5, F.W - 1.2, fh - .8, max(4, int(F.W / 1.9)), (.16, .24, .28), .5, WRM, fr); continue
            x = .9
            while x < F.W - 1.6:
                w = r.choice([1.05, 1.5, 1.9, 2.2]); w = min(w, F.W - x - .7)
                if w > .8 and ok(x + w / 2) and r.random() < .86 and not (done[0] == 1 and j == 0 and abs(x + w / 2 - F.W / 2) < 6.2 and F.W > 10): window(c, F, x, lo + j * fh + .75, w, min(1.75, fh - 1.3), 'win1' if w < 1.3 else 'win2', r.choice(['kit', 'live', 'bed']), fr)
                x += w + r.choice([1.1, 1.6, 2.2])
        if done[0] == 1 and outer: done[0] = 2
    blockwork(c, dict(mat='brick', col=BR, face=face, par=.6, cope=(.07, .072, .08), roof=lambda c, h, t, a: ('felt', (.12, .12, .125))))
@landm(15541218)
def l_health(c): _palebrick(c, 4.0, True, 'Clydebank Health & Care Centre', entry=(-.5, .87))
@landm(17905794)
def l_quayhouse(c): _palebrick(c, 3.4, False, 'Queens Quay House', entry=(-.71, .71))
@landm(916479212)
def l_energy(c):
    """the energy centre: a dark brick base in a sleeve of pierced silver panels, and its flue"""
    def face(c, F, lo, top, outer, main):
        F.zone(0, 0, F.W, lo + 3.0, 'brick', (.05, .05, .055)); n = max(1, int(F.W / 2.4)); w = F.W / n; [F.box('trim', i * w + .06, (i + 1) * w - .06, lo + 3.0, top - .1, 0, .22, V((.42, .44, .45), c.r, .10), .2, 'flrtu', dens=4) for i in range(n)]
        if F.W > 14 and outer: shutterb(c, F, F.W * .3, lo + .05, 4, 2.7, (.10, .105, .11)); door(c, F, F.W * .6, lo + .08, 1., 2.1, (.06, .062, .07), 5, True)
        if NIGHT and outer and F.W > 10: glasswall(c, F, F.W * .72, lo + .5, 4., 2.2, 4, (.75, .80, .95), .5)
    R = blockwork(c, dict(mat='metal', col=(.36, .38, .39), face=face, par=.3, roof=lambda c, h, t, a: ('metal', (.34, .35, .36)))); p = c.pt(9, 4); y = min(q[2] for q in c.b['seg']); c.w.cyl('metal', (p[0], y, p[1]), (p[0], y + 24 * S, p[1]), .95 * S, .95 * S, (.55, .56, .57), 16, dens=3)
@landm(236092318)
def l_titan(c):
    """the Titan crane, 1907, up close: lattice tower, jib and machine house"""
    W = c.w; m = S; cx = np.array([360., 2096.]); y = float(hgt.h1(*cx)); g = (.075, .185, .205); a0 = math.radians(-32); d = np.array([math.cos(a0), math.sin(a0)]); n = np.array([-d[1], d[0]]); P_ = lambda x, h, z=0: np.array([cx[0] + (d[0] * x + n[0] * z) * m, y + h * m, cx[1] + (d[1] * x + n[1] * z) * m]); B = lambda a, b, w=.5, k=4: W.cyl('trim', P_(*a), P_(*b), w * .6 * m, w * .6 * m, V(g, c.r, .10), k, dirt=.4, dens=1.5)
    for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1)):
        W.box if False else None; W.cyl('plain', P_(sx * 6.1, -1, sz * 6.1), P_(sx * 6.1, 1.6, sz * 6.1), 1.5 * m, 1.3 * m, (.40, .39, .36), 8, dirt=.6, dens=4)
        W.solids.append([[float(q[0]), float(q[2])] for q in (P_(sx * 6.1 - 1, 0, sz * 6.1 - 1), P_(sx * 6.1 + 1, 0, sz * 6.1 - 1), P_(sx * 6.1 + 1, 0, sz * 6.1 + 1), P_(sx * 6.1 - 1, 0, sz * 6.1 + 1))])
        for i in range(4):
            h0, h1 = 1.6 + i * 9.0, 1.6 + (i + 1) * 9.0; B((sx * 6.1, h0, sz * 6.1), (sx * 6.1, h1, sz * 6.1), 1.0, 6); nx, nz = (sx, -sz) if sx == sz else (-sx, sz); B((sx * 6.1, h0, sz * 6.1), (nx * 6.1, h1, nz * 6.1), .42); B((nx * 6.1, h0, nz * 6.1), (sx * 6.1, h1, sz * 6.1), .42); B((sx * 6.1, h1, sz * 6.1), (nx * 6.1, h1, nz * 6.1), .6)
    B((0, 1, 0), (0, 37, 0), 1.6, 8); [B((-6.1 * (1 if i % 2 else -1) * .5, 1.6 + i * 3.6, 6.4), (6.1 * (1 if i % 2 else -1) * .5, 1.6 + (i + 1) * 3.6, 6.4), .5) for i in range(10)]
    W.cyl('trim', P_(0, 37.6, 0), P_(0, 39.2, 0), 7.4 * m, 7.4 * m, g, 24, dirt=.4, dens=2); N = 18; X_ = [-27 + 73 * i / N for i in range(N + 1)]; top = lambda x: 46 + 5.5 * max(0, 1 - abs(x) / (47 if x > 0 else 29))
    for sz in (-3.2, 3.2):
        for i in range(N):
            a, e = X_[i], X_[i + 1]; B((a, 40, sz), (e, 40, sz), .9); B((a, top(a), sz), (e, top(e), sz), .8); B((a, 40, sz), (a, top(a), sz), .45); B((a, 40, sz), (e, top(e), sz), .3); B((a, top(a), sz), (e, 40, sz), .3)
        B((X_[-1], 40, sz), (X_[-1], top(X_[-1]), sz), .6)
    for i, x in enumerate(X_): B((x, 40, -3.2), (x, 40, 3.2), .4); B((x, top(x), -3.2), (x, top(x), 3.2), .35); i < N and B((x, 40, -3.2), (X_[i + 1], 40, 3.2), .28)
    for sz in (-4.2, 4.2): [B((x, 40.2, sz), (x, 41.3, sz), .10) for x in X_]; [B((X_[0], h, sz), (X_[-1], h, sz), .10) for h in (40.75, 41.3)]
    q0, q1 = P_(-27, 0, -4)[[0, 2]], P_(-15, 0, -4)[[0, 2]]; q2, q3 = P_(-15, 0, 4)[[0, 2]], P_(-27, 0, 4)[[0, 2]]; fr = [Frame(W, a, e, y + 40.6 * m, 7.4, 'vclad', (.34, .37, .37), .5, 2) for a, e in ((q3, q2), (q2, q1), (q1, q0), (q0, q3))]
    for F in fr: F.lo = 0; [window(c, F, x, 3.0, 1.2, 1.2, 'win2', 'kit', (.4, .41, .42)) for x in np.arange(1.4, F.W - 1.6, 3.)]; F.finish()
    W.poly('metal', [(p[0], y + 48 * m, p[1]) for p in (q0, q1, q2, q3)], (.20, .22, .22), dens=1.5); W.poly('metal', [(p[0], y + 48 * m, p[1]) for p in (q3, q2, q1, q0)], (.20, .22, .22), dens=1.5)
    B((30, 40, 0), (30, 26, 0), .12); B((30, 26, 0), (30, 24.6, 0), .9, 8)
    NIGHT and [W.pts.append((tuple(P_(sx * 4, 3., sz * 8.)), (.55, .75, 1.), 2.2)) for sx in (-1, 1) for sz in (-1, 1)]
    c.nosolid = 1
@landm(139444531)
def l_singer(c):
    """Singer station's ticket hall on the bridge"""
    def face(c, F, lo, top, outer, main):
        F.zone(0, 0, F.W, lo + .6, 'brick', (.10, .10, .11))
        if outer and facing2(F, (1, .2)) > .7: glaze(c, F, .8, lo + .1, F.W - 1.6, 2.5, max(4, int(F.W / 1.2)), 'inight', .7, (.05, .06, .12), door=2, lc=COOL); F.box('trim', -.4, F.W + .4, lo + 2.7, lo + 3.5, 0, 1.1, (.03, .05, .18), .3, 'flrtu', dens=6); name_sign(c, F, 'stn:Singer', F.W / 2, lo + 2.8, F.W * .8, .62, 1.12)
        elif outer: rows(c, F, lo, lo + 3.6, 3.4, 1.4, 1.2, 2.8, 'win2', 'kit', (.05, .06, .12))
    pg, R, pl = mass(c); blockwork(c, dict(mat='clad', col=(.50, .51, .53), face=face, par=.3, cope=(.03, .05, .18), roof=lambda c, h, t, a: ('metal', (.35, .36, .37))), (pg, [(pg, 4.2, None)], []))
def l_coop17(c):
    """the co-op's tall sandstone block with shops below"""
    s = _stoneblock(c, REDS, 4.6)
def _stoneblock(c, col, fl=4.2, shops=True):
    used = set(); mt = 'ashlar'
    def face(c, F, lo, top, outer, main):
        if F.W < 2.: return
        n = max(2, round((top - lo) / fl)); fh = (top - lo) / n
        if not outer or facing2(F, c.b['d']) < -.3: F.zone(0, 0, F.W, F.H, 'brick', (.38, .21, .15)); rows(c, F, lo, top, fh, 1.2, 1.9, 2.9, 'win1', 'kit', UP, 1.1); return
        m = tuple(min(.6, x * 1.15) for x in col); [F.box(mt, -.06, F.W + .06, lo + v, lo + v + .3, 0, .2, m, .4, 'flrtu', dens=6) for v in (fh * .97, top - lo - .8)]; k = max(1, round(F.W / 3.4)); sp = F.W / k
        for j in range(1, n): [sash(c, F, (i + .5) * sp - .6, lo + j * fh + .9, 1.2, min(2.3, fh - 1.7), c.r.choice(['live', 'kit']), m, j == 1) for i in range(k)]
        q = max(1, round(F.W / 6.8)); w = F.W / q
        if not shops: [sash(c, F, (i + .5) * sp - .6, lo + .9, 1.2, min(2.4, fh - 1.5), 'kit', m) for i in range(k) if i != k // 2]; slabdoor(c, F, (k // 2 + .5) * sp - .9, lo + .1, 1.8, 2.9, (.03, .05, .04), 2, .4); return
        for i in range(q): u = i * w; p = F.P(u + w / 2, 0, -3)[[0, 2]]; nm = poi_at(*p, 9., used=used); nm and used.add(nm); (glaze(c, F, u + .4, lo + .12, w - .8, fh - 1.35, max(3, round(w / 1.4)), c.r.choice(['imkt', 'icafe', 'ibarber']), .5, (.10, .05, .03), door=1, lc=WRM, span=3), F.box('trim', u + .15, u + w - .15, lo + fh - 1.15, lo + fh - .2, 0, .16, c.r.choice([(.05, .05, .055), (.03, .14, .09), (.16, .02, .03)]), .3, 'flrtu', dens=6), nm and name_sign(c, F, nm, u + w / 2, lo + fh - 1.05, w - .8, .75, .18)) if c.open(F, u + w / 2, lo + 1, 1.2) else None
    blockwork(c, dict(mat=mt, col=col, face=face, par=.6, cope=(.36, .33, .27), roof=lambda c, h, t, a: ('slate', (.075, .08, .088)) if t else ('felt', (.10, .10, .105)))); return True
LANDM[497392193] = l_coop17
def sty_box(c):
    """a retail shed: brick plinth, pale cladding, a glazed way in under each name"""
    r = c.r; b = c.b; col = pick(b, [(.64, .65, .66), (.60, .59, .55), (.50, .52, .54), (.62, .60, .53)]); br = pick(b, [(.36, .20, .14), (.47, .36, .24), (.30, .165, .11)]); own = [sname(b)]; fa = r.choice([(.10, .105, .115), (.42, .43, .44), (.05, .09, .18), (.30, .31, .32)]); used = set()
    def face(c, F, lo, top, outer, main):
        F.zone(0, 0, F.W, lo + 1.15, 'brick', br); F.box('trim', 0, F.W, top - .2, top + .35, 0, .12, fa, .3, 'flrtu', dens=4)
        if not outer or F.W < 5: return
        H_ = top - lo; fr_ = fronts(c, F); n = max(1, round(F.W / 24)); w = F.W / n
        for i in range(n):
            u = (i + .5) * w; p = F.P(u, 0, -7.)[[0, 2]]; nm = poi_at(*p, max(20., w * S * .75), used=used) if F.W > 9 else None
            if nm is not None and fr_ < .5 and facing2(F, np.array(next(q[2:4] for q in _S2.POI if q[0] == nm)) - c.b['cen']) < .35 and fr_ < -.2: nm = None
            if nm is None and own[0] and fr_ > .75 and F.W > 9: nm = own[0]; own[0] = None
            if nm and nm == own[0]: own[0] = None
            if (nm or fr_ > .75 and F.W > 14) and c.open(F, u, lo + 1, 2.):
                nm and used.add(nm); g = min(w * .62, 15. if nm else 7.); hh = min(3.3, H_ - 1.6); glaze(c, F, u - g / 2, lo + .1, g, hh, max(4, round(g / 1.5)), 'imkt', .7, (.12, .125, .13), door=max(1, round(g / 3)), lc=COOL, span=4); F.box('trim', u - g / 2 - .5, u + g / 2 + .5, lo + hh + .12, lo + hh + .5, 0, 2.0, fa, .3, 'flrtu', dens=5); [c.w.cyl('trim', F.P(u + x, 0, 1.8), F.P(u + x, lo + hh + .12, 1.8), .07 * S, .07 * S, (.55, .56, .57), 8, dens=5) for x in np.linspace(-g / 2, g / 2, 4)]
                if nm: sh = min(1.7, H_ - hh - .9); sh > .5 and (F.box('trim', u - g / 2 - .3, u + g / 2 + .3, lo + hh + .55, lo + hh + .75 + sh, 0, .10, (.055, .058, .064), .3, 'flrtu', dens=4), name_sign(c, F, nm, u, lo + hh + .65, g, sh, .12)); NIGHT and c.w.pts.append((F.P(u, lo + hh, 2.6), (1, .93, .8), 1.6))
            elif fr_ < -.4 and F.W > 14 and c.open(F, u, lo + 1, 2.): shutterb(c, F, u - 1.8, lo + .05, 3.6, min(3.8, H_ - 1), (.42, .43, .44)) if i % 2 == 0 else door(c, F, u - .5, lo + .08, 1., 2.1, (.20, .21, .22), 5, True)
    return dict(mat='vclad', col=V(col, r, .03), face=face, par=.35, cope=fa, roof=lambda c, h, t, a: ('metal', tuple(max(.16, min(.5, x)) for x in (c.b.get('rc') or (.40, .41, .42)))))
@landm(118929618)
def l_asda(c):
    """the superstore: a long glass front under a white canopy on slim posts"""
    WH = (.66, .67, .67); GR = (.12, .32, .08); done = [0]
    def face(c, F, lo, top, outer, main):
        F.zone(0, 0, F.W, lo + 1.0, 'brick', (.42, .30, .19)); F.box('trim', 0, F.W, top - .3, top + .35, 0, .14, (.55, .56, .57), .3, 'flrtu', dens=4)
        if not outer or F.W < 6: return
        if facing2(F, (-.16, .99)) > .7 and F.W > 24 and c.open(F, F.W / 2, lo + 1, 2.):
            k = max(1, round(F.W / 15)); w = F.W / k; [glaze(c, F, i * w + .6, lo + .15, w - 1.2, 3.6, max(6, round(w / 1.7)), 'imkt', .62, (.55, .56, .57), door=(3 if i == k // 2 else None), lc=COOL, span=4) for i in range(k)]; F.box('trim', .2, F.W - .2, lo + 4.1, lo + 4.55, 0, 4.2, WH, .2, 'flrtu', dens=4); [c.w.cyl('trim', F.P(x, 0, 3.9), F.P(x, lo + 4.1, 3.9), .10 * S, .10 * S, WH, 10, dens=5) for x in np.arange(1., F.W, 7.5)]; F.zone(0, lo + 4.55, F.W, F.H, 'trim', WH)
            if not done[0]: done[0] = 1; name_sign(c, F, 'Asda', F.W / 2, lo + 5.2, 9., 2.3, .12); F.box('trim', F.W / 2 - 6, F.W / 2 + 6, lo + 5.0, lo + 7.7, 0, .10, GR, .2, 'flrtu', dens=4)
            NIGHT and [c.w.pts.append((F.P(x, lo + 3.8, 2.6), (1, .95, .85), 1.5)) for x in np.arange(5, F.W, 11.)]
        else: k = max(1, int(F.W / 22)); [(shutterb(c, F, F.W * (i + .5) / k - 1.8, lo + .05, 3.6, 3.6, (.42, .43, .44)) if i % 2 else door(c, F, F.W * (i + .5) / k, lo + .08, 1., 2.1, (.20, .21, .22), 5, True)) for i in range(k) if c.open(F, F.W * (i + .5) / k, lo + 1, 2.)]
    blockwork(c, dict(mat='vclad', col=(.60, .61, .62), face=face, par=.35, cope=(.45, .46, .47), roof=lambda c, h, t, a: ('metal', (.46, .47, .48))))
@landm(647044878)
def l_bandstand(c):
    """the bandstand by the canal"""
    W = c.w; q = np.array(c.b['cen']); y = float(hgt.h1(*q)) + KH; e = lambda k, R_, h: (q[0] + R_ * S * math.cos(k * math.pi / 4 + .39), y + h * S, q[1] + R_ * S * math.sin(k * math.pi / 4 + .39)); G = (.03, .035, .04); up = lambda z: z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1]
    for k in range(8):
        a = [e(k, 3.4, -.4), e(k + 1, 3.4, -.4), e(k + 1, 3.4, .5), e(k, 3.4, .5)]; nv = np.cross(np.subtract(a[1], a[0]), np.subtract(a[2], a[0])); o_ = np.array(e(k + .5, 1, 0)) - [q[0], y, q[1]]; W.poly('plain', a if nv @ o_ > 0 else a[::-1], (.34, .33, .31), dirt=.6, dens=5); W.cyl('trim', e(k, 3.05, .5), e(k, 3.05, 3.4), .09 * S, .08 * S, G, 8, dens=5); k != 1 and W.cyl('trim', e(k, 3.05, 1.45), e(k + 1, 3.05, 1.45), .04 * S, .04 * S, G, 5, dens=4); W.cyl('trim', e(k, 3.05, 3.3), e(k + 1, 3.05, 3.3), .10 * S, .10 * S, G, 6, dens=4)
        W.poly('slate', up([e(k, 3.8, 3.35), e(k + 1, 3.8, 3.35), (q[0], y + 5.6 * S, q[1])]), (.075, .08, .088), dirt=.3, dens=4); W.poly('trim', up([e(k, 3.8, 3.33), e(k + 1, 3.8, 3.33), (q[0], y + 3.33 * S, q[1])])[::-1], (.40, .40, .39), dirt=.2, dens=4)
    W.poly('pave2', up([e(k, 3.4, .5) for k in range(8)]), (.24, .23, .22), dirt=.5, dens=4); W.cyl('trim', (q[0], y + 5.5 * S, q[1]), (q[0], y + 7.0 * S, q[1]), .16 * S, .03 * S, G, 8, dens=4); NIGHT and W.pts.append((np.array([q[0], y + 3.0 * S, q[1]]), (1, .80, .52), 1.7))
@landm(1699204)
def l_jubilee(c):
    """the Golden Jubilee: dark red brick with pale courses, a grid of square windows, green eaves"""
    BR, PL, GN = (.215, .095, .070), (.47, .41, .33), (.13, .27, .215); done = set()
    def face(c, F, lo, top, outer, main):
        if F.W < 2: return
        n = max(1, round((top - lo) / 3.7)); fh = (top - lo) / n
        for j in range(n): F.zone(0, lo + j * fh + .35, F.W, lo + j * fh + .62, 'plain', PL); F.zone(0, lo + j * fh + 2.65, F.W, lo + j * fh + 2.8, 'plain', PL)
        F.box('trim', -.5, F.W + .5, top - .45, top + .1, 0, .75, GN, .4, 'flrtu', dens=4); k = max(0, int((F.W - 1.2) / 3.3)); sp = F.W / max(1, k)
        for key, v, x, z, nm in (('h', (-.4, -.9), -430, 1330, 'Golden Jubilee National Hospital'), ('t', (-.9, .2), -505, 1410, 'Golden Jubilee Conference Hotel')):
            p = F.P(F.W / 2, 0, 0)[[0, 2]]
            if outer and key not in done and F.W > 14 and facing2(F, v) > .55 and math.dist(p, (x, z)) < 46 and c.open(F, F.W / 2, lo + 1, 2.): done.add(key); u = F.W / 2; F.box('trim', u - 6, u + 6, lo + 3.3, lo + 3.8, 0, 4.5, (.66, .665, .66), .3, 'flrtu', dens=4); [c.w.cyl('trim', F.P(u + a, 0, 4.1), F.P(u + a, lo + 3.3, 4.1), .16 * S, .16 * S, (.6, .6, .6), 10, dens=5) for a in (-5.4, 0, 5.4)]; glaze(c, F, u - 4.4, lo + .1, 8.8, 2.9, 7, 'inight', .75, (.10, .105, .11), door=3, lc=WRM); name_sign(c, F, nm, u, lo + 3.95, 9.5, .85, .35); NIGHT and [c.w.pts.append((F.P(u + a, lo + 3., 2.4), (1, .86, .62), 1.4)) for a in (-3, 3)]
        for i in range(k):
            u = (i + .5) * sp
            if not c.open(F, u, lo + 1): continue
            for j in range(n): window(c, F, u - .8, lo + j * fh + .95, 1.6, 1.5, 'win2', c.r.choice(['kit', 'bed', 'kit', 'live']), (.62, .63, .63))
    blockwork(c, dict(mat='brick', col=BR, face=face, par=.2, cope=GN, vc=GN, roof=lambda c, h, t, a: ('metal', (.34, .385, .30)) if t else ('felt', (.30, .31, .27))))
def _pubs():
    out = {}
    from shapely.strtree import STRtree; B = [b for b in bld.BLD if b.get('new')]; T = STRtree([b['poly'] for b in B])
    for n, k, x, z in _S2.POI:
        if k in ('pub', 'bar') or n in ('The Atlantis Bar', 'John Browns', 'The Lovat Arms', 'The Station Bar', 'The Lucky Break Bar'):
            p = Point(x, z); I = [int(i) for i in T.query(p.buffer(12))]
            if I: b = B[min(I, key=lambda i: B[i]['poly'].distance(p))]; b['poly'].distance(p) < 9 and out.setdefault(b['id'], n)
    return out
import bld
PUBS = cached('pubs', _pubs)
def sty_pub(c, nm):
    r = c.r; b = c.b; wall = r.choice([('dash', (.46, .45, .42)), ('harl', (.60, .58, .53)), ('brick', (.34, .17, .11))]); fc = r.choice([(.028, .045, .038), (.06, .018, .02), (.022, .026, .045), (.035, .03, .028)]); done = [0]; gold = (.42, .30, .10)
    def face(c, F, lo, top, outer, main):
        if not outer or F.W < 2: return
        if fronts(c, F) > .55 and F.W > 4 and c.open(F, F.W / 2, lo + 1, 1.2):
            h = min(3.35, top - lo); F.zone(0, 0, F.W, lo + h, 'plain', fc); F.box('trim', 0, F.W, lo + h - .1, lo + h + .1, 0, .22, gold, .3, 'flrtu', dens=6); n = max(2, round(F.W / 2.9)); w = F.W / n; k = n // 2
            for i in range(n):
                u = i * w; [F.box('trim', x, x + .16, lo + .1, lo + h - .95, 0, .08, tuple(min(.5, q * 1.7) for q in fc), .3, 'flr', dens=6) for x in (u, u + w - .16)]
                if i == k and not done[0]: slabdoor(c, F, u + w / 2 - .65, lo + .1, 1.3, 2.15, tuple(q * 1.4 for q in fc), 2, .25)
                else: glaze(c, F, u + .35, lo + .85, w - .7, h - 1.95, 2, 'ipub', .62, fc, lc=WRM)
            if not done[0]: done[0] = 1; name_sign(c, F, nm, F.W / 2, lo + h - .9, min(F.W * .8, 7.), .76, .10); [lantern(c, F, x, lo + h - .2) for x in (F.W * .12, F.W * .88)]
            lights(c, F, .1, F.W - .1, lo + h + .2, .1); top - lo > 5.6 and rows(c, F, lo + h, top, 2.9, 1.3, 1.45, 2.6, 'win2', 'live', UP, .7)
        else: rows(c, F, lo, top, 2.9, 1.2, 1.3, 3., 'win2', 'kit', UP, .95)
    return dict(mat=wall[0], col=V(wall[1], r, .03), face=face, par=.3, roof=lambda c, h, t, a: ('slate', SLT) if t else ('felt', (.10, .10, .105)))
def sty_wshop(c):
    """the low white shops at the foot of Kilbowie Road"""
    r = c.r; used = set(); WL = (c.b.get('tn') or {}).get('col') or (.62, .61, .58)
    T_ = c.b.get('tn') or {}
    def face(c, F, lo, top, outer, main):
        if T_.get('low'): F.zone(0, 0, F.W, F.H if F.W < 9 else lo + 3.7, 'brick', T_['low'])
        if not outer or F.W < 2.5: return
        if c.open(F, F.W / 2, lo + 1, 2.5) and F.W > 5:
            q = max(1, round(F.W / 6.5)); w = F.W / q
            for i in range(q):
                u = i * w; p = F.P(u + w / 2, 0, -3)[[0, 2]]; nm = poi_at(*p, 8., used=used) or genname(c, r, used); nm and used.add(nm); col = GENC.get(nm, r.choice(SHOPC)); n_ = max(3, round(w / 1.4)); (shutterb(c, F, u + .3, lo + .1, w - .6, 2.5, (.40, .41, .42)) if r.random() < .15 and not nm else glaze(c, F, u + .3, lo + .15, w - .6, 2.5, n_, r.choice(['imkt', 'icafe', 'ibarber', 'ioff']), .5, (.10, .105, .11), door=r.choice([0, n_ - 1]), rail=.5, lc=r.choice([COOL, WRM]), span=3)); F.box('trim', u + .1, u + w - .1, lo + 2.75, lo + 3.55, 0, .18, col, .3, 'flrtu', dens=6); nm and name_sign(c, F, nm, u + w / 2, lo + 2.83, min(w - .6, 6), .64, .2)
            fl = max(0, int((top - lo - 3.7) / 2.6)); [window(c, F, F.W * (i + .5) / (q * 2) - .7, lo + 4.2 + j * (top - lo - 3.7) / max(1, fl), 1.4, 1.35, 'win2', c.r.choice(['kit', 'live', 'bed']), UP) for i in range(q * 2) for j in range(fl)]
        else: rows(c, F, lo, top, 3., 1.2, 1.2, 3.4, 'win2', 'kit', UP, .95)
    return dict(mat=T_.get('mat', 'harl'), col=V(WL, r, .03), face=face, par=.7, cope=(.30, .30, .29), roof=lambda c, h, t, a: ('slate', SLT) if t else ('felt', (.10, .10, .105)))
def sty_gflats(c, wall=(.50, .385, .235)):
    """the buff brick flats along Glasgow Road: thin dark courses, white windows, little blue balconies, timber porches"""
    r = c.r; DK = (.075, .05, .042); BLU = (.05, .16, .24)
    def face(c, F, lo, top, outer, main):
        if F.W < 1.6: return
        n = max(2, round((top - lo) / 2.9)); fh = (top - lo) / n; [F.zone(0, lo + v, F.W, lo + v + .22, 'brick', DK) for j in range(n) for v in ((.55, 1.05) if j == 0 else (j * fh - .1,))]; k = max(1, round(F.W / 3.1)); sp = F.W / k; f_ = outer and fronts(c, F) > .5 and F.W > 7
        for i in range(k):
            u = (i + .5) * sp; dr = f_ and i % 4 == 2; bal = outer and i % 4 in (0, 3) and F.W > 6
            if not c.open(F, u, lo + 1): continue
            for j in range(n):
                v = lo + j * fh + .25
                if dr:
                    if j == 0: door(c, F, u - .55, v - .1, 1.1, 2.1, (.05, .07, .16), 4, True); [c.w.cyl('trim', F.P(u + x, 0, 1.5), F.P(u + x, lo + 2.5, 1.5), .07 * S, .07 * S, (.10, .06, .04), 6, dens=5) for x in (-1.1, 1.1)]; canopy(c, F, u, lo + 2.55, 2.6, 1.7, (.09, .085, .085))
                    else: window(c, F, u - .45, v + .75, .9, 1.0, 'win1', 'stair', (.10, .105, .11))
                elif bal and j: window(c, F, u - .7, v - .05, 1.4, 2.05, 'win2', 'live', UP); [F.box('trim', u - .95 + z * .19, u - .92 + z * .19, v, v + 1.02, .28, .31, BLU, .2, 'flr', dens=4, occ=False) for z in range(11)]; [F.box('trim', u - .97, u + .97, v + y_, v + y_ + .05, .0, .33, BLU, .2, 'flrtu', dens=5, occ=False) for y_ in (0, 1.0)]
                else: window(c, F, u - .65, v + .65, 1.3, 1.25, 'win2', r.choice(['live', 'bed', 'kit']), UP)
    return dict(mat='brick', col=V(wall, r, .03), face=face, par=.2, roof=lambda c, h, t, a: ('tile', (.10, .088, .082)) if t else ('felt', (.10, .10, .105)))
def sty_qflats(c):
    """the new blocks at Queens Quay: a grid of dark windows in buff brick with pale panels"""
    r = c.r; BR, PN, DK = (.47, .375, .27), (.66, .655, .63), (.04, .042, .047)
    def face(c, F, lo, top, outer, main):
        if F.W < 1.6: return
        n = max(2, round((top - lo) / 3.05)); fh = (top - lo) / n; k = max(1, round(F.W / 3.6)); sp = F.W / k; f_ = outer and F.W > 12
        for i in range(k):
            u = (i + .5) * sp; pan = (i // 2) % 2 == 1
            if pan: F.zone(i * sp + .1, lo + fh, (i + 1) * sp - .1, top - .5, 'dash', PN)
            if not c.open(F, u, lo + 1): continue
            for j in range(n):
                v = lo + j * fh + .3
                if f_ and j == 0 and i % 7 == 3: glaze(c, F, u - 1.2, lo + .1, 2.4, 2.4, 2, 'inight', .55, DK, door=0, lc=WRM); F.box('trim', u - 1.5, u + 1.5, lo + 2.6, lo + 2.8, 0, 1.2, DK, .3, 'flrtu', dens=5); continue
                window(c, F, u - .85, v + (.15 if pan else .55), 1.7, 2.0 if pan else 1.6, 'win2', r.choice(['live', 'bed', 'kit']), DK)
                if pan and j: [F.box('trim', u - .95, u + .95, v + y_, v + y_ + .05, 0, .3, DK, .2, 'flrtu', dens=5, occ=False) for y_ in (.1, 1.1)]; [F.box('trim', u - .93 + z * .23, u - .90 + z * .23, v + .1, v + 1.1, .25, .28, DK, .2, 'flr', dens=4, occ=False) for z in range(9)]
    return dict(mat='brick', col=V(BR, r, .03), face=face, par=.8, cope=(.07, .072, .08), roof=lambda c, h, t, a: ('felt', (.12, .12, .125)))
STY.update(wshop=sty_wshop, gflats=sty_gflats, qflats=sty_qflats)
@landm(235515075)
def l_oldlib(c): _stoneblock(c, REDS, 4.6, shops=False)
def _biz(b): return b['kind'] == 'cretail' and 170 < b['cen'][0] < 535 and 1200 < b['cen'][1] < 1600 and not sname(b)
def usestyle(c):
    b = c.b; u = b['cb'].get('use'); A = b['poly'].area / S / S
    if b['id'] in PUBS and not b.get('tn'): return sty_pub(c, PUBS[b['id']])
    if _biz(b): return sty_office(c) if A < 5200 else sty_work(c)
    if u == 'shop' and A > 1000: return sty_box(c)
    return STY.get(u, sty_civic)(c)
def _block(c): blockwork(c, usestyle(c))
k_cblock = k_cwork = k_cretail = whole(_block)
def landwell(w, b):
    """None unless it's a place built specially"""
    fn = LANDM.get(b['id'])
    if fn is None and b['id'] in PUBS and not b.get('tn') and b.get('new') and b['kind'] in ('cmod', 'cpark', 'cpost', 'cvilla', 'cbung', 'cbrown'): fn = _block
    if fn is None: return None
    c = House(w, b); c.nosolid = 0; fn(c)
    if not c.nosolid: w.solids.append([[float(x), float(z)] for x, z in list(b['poly'].simplify(.05).exterior.coords)[:-1]])
    return c

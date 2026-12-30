# ================================================= Clydebank Town Hall, drawn from looking at it on Dumbarton Road and from Hall Street (exec'd after cbfronts.py)
def archw(c, F, u, v, w, h, use='ioff', col=None, n=3, bars=5, fr=(.022, .023, .026), dep=.20, rise=None, key=True, lit=.3, sur=.26):
    """a window with a round (or flatter) head: glazed square, then the stone filled back in over the curve. u = left edge, h to the top of the curve"""
    m = col or tuple(min(.6, x * 1.10) for x in F.col); rise = rise or w / 2; W = c.w; R = (w * w / 4 + rise * rise) / (2 * rise); cx, cy = u + w / 2, v + h - R; a0 = math.asin(max(-1, min(1, (v + h - rise - cy) / R))); arc = [(cx + R * math.cos(a), cy + R * math.sin(a)) for a in np.linspace(a0, math.pi - a0, 13)]
    glaze(c, F, u, v, w, h, n, use, lit, fr, dep, lc=WRM, span=n, mul=.045); [F.box('trim', u + .02, u + w - .02, v + h * j / bars - .018, v + h * j / bars + .018, -dep, -dep + .055, fr, .1, 'ftu', dens=6, occ=False) for j in range(1, bars)]
    for side in (0, 1):
        A = arc[:7] if side == 0 else arc[6:][::-1]; k = (u + w, v + h) if side == 0 else (u, v + h)
        for p, q in zip(A, A[1:]): t = [k, q, p] if side == 0 else [k, p, q]; W.poly(F.mat, [F.P(*z, .0) for z in t], F.col, dirt=.3, dens=8); W.poly(F.mat, [F.P(*p, 0), F.P(*q, 0), F.P(*q, -dep), F.P(*p, -dep)][::1 if side == 0 else -1], F.col, dirt=.4, dens=6)
    ring(c, F, cx, cy, R, R + sur, .07, F.mat, m, 12, a0, math.pi - a0, .07); vs = v + h - rise
    nb = max(2, round((vs - v) / .42)); [F.box(F.mat, a, b, v + (vs - v) * j / nb, v + (vs - v) * (j + .86) / nb, 0, .08, m, .4, 'flrtu', dens=7) for j in range(nb) for a, b in ((u - (.34 if j % 2 == 0 else .20), u), (u + w, u + w + (.34 if j % 2 == 0 else .20)))]
    F.box(F.mat, u - .28, u + w + .28, v - .18, v, 0, .15, m, .5, 'flrtu', dens=7); key and F.box(F.mat, cx - .13, cx + .13, v + h - .02, v + h + sur + .14, 0, .15, m, .3, 'flrtu', dens=7)
def quoinw(c, F, u, v, w, h, use='ioff', col=None, n=2, bars=4, hood=1, fr=(.022, .023, .026), step=.40, lit=.3):
    """a square-headed window between blocks that are long and short by turns, under a flat hood"""
    m = col or tuple(min(.6, x * 1.10) for x in F.col); glaze(c, F, u, v, w, h, n, use, lit, fr, .20, lc=WRM, span=n, mul=.045); [F.box('trim', u + .02, u + w - .02, v + h * j / bars - .018, v + h * j / bars + .018, -.20, -.145, fr, .1, 'ftu', dens=6, occ=False) for j in range(1, bars)]
    nb = max(3, round(h / step)); [F.box(F.mat, a, b, v + h * j / nb, v + h * (j + .84) / nb, 0, .09, m, .4, 'flrtu', dens=7) for j in range(nb) for a, b in ((u - (.36 if j % 2 == 0 else .19), u), (u + w, u + w + (.36 if j % 2 == 0 else .19)))]
    F.box(F.mat, u - .26, u + w + .26, v - .18, v, 0, .16, m, .5, 'flrtu', dens=7); F.box(F.mat, u - .2, u + w + .2, v + h, v + h + .30, 0, .08, m, .3, 'flrtu', dens=7); hood and F.box(F.mat, u - .30, u + w + .30, v + h + .30, v + h + .44, 0, .22, m, .3, 'flrtu', dens=6)
def column(c, F, u, v0, v1, d, r, col, band_=False, base=True):
    W = c.w; P = F.P; hc = .30; F.box(F.mat, u - r * 1.5, u + r * 1.5, v0, v0 + .16, d - r * 1.5, d + r * 1.5, col, .4, 'flrt', dens=6) if base else None; W.cyl(F.mat, P(u, v0 + .1, d), P(u, v1 - hc, d), r * S, r * .86 * S, col, 12, dirt=.35, dens=7); W.cyl(F.mat, P(u, v1 - hc, d), P(u, v1 - .12, d), r * .9 * S, r * 1.35 * S, col, 10, dirt=.3, dens=6); F.box(F.mat, u - r * 1.45, u + r * 1.45, v1 - .12, v1, d - r * 1.45, d + r * 1.45, col, .3, 'flrtu', dens=6)
    if band_: n = max(2, round((v1 - v0) / .55)); [F.box(F.mat, u - r * 1.3, u + r * 1.3, v0 + (v1 - v0 - .3) * (j + .35) / n, v0 + (v1 - v0 - .3) * (j + .8) / n, d - r, d + r * 1.3, col, .4, 'flrtu', dens=6) for j in range(n)]
def bracket(c, F, u, v, col, w=.42, h=.62, d=.5):
    """a console under a sill or a cornice: three steps out"""
    [F.box(F.mat, u - w / 2 * k, u + w / 2 * k, v - h * a, v - h * b, 0, d * e, col, .4, 'flru', dens=6) for k, a, b, e in ((.6, 1, .62, .35), (.8, .62, .28, .7), (1, .28, 0, 1))]
def carve(c, F, u, v, w, h, col, d=.1, n=26, sd=3, sym=True):
    """a panel of carving: bosses and scrolls that catch the light, the same on either side of the middle"""
    r = random.Random(sd); W = c.w
    for i in range(n):
        a, b = r.uniform(0, .5), r.uniform(-.5, .5); s_ = r.uniform(.07, .17) * min(1.6, h); a *= math.sqrt(max(0, 1 - (max(0, b) * 1.7) ** 2)) if b > 0 else 1.
        for sg in ((1, -1) if sym else (1,)): p = (u + sg * a * w, v + b * h); W.cyl(F.mat, F.P(p[0], p[1], d - .08), F.P(p[0] + sg * s_ * .35, p[1] + s_ * r.uniform(-.2, .5), d + s_ * 1.1), s_ * S, s_ * .42 * S, tuple(x * r.uniform(.82, 1.12) for x in col), 7, dirt=.5, dens=6)
def baluster(c, F, u0, u1, v, d, col, h=.95, st=.30):
    """a stone balustrade"""
    F.box(F.mat, u0, u1, v, v + .16, d - .16, d + .16, col, .5, 'flrtu', dens=6); F.box(F.mat, u0, u1, v + h - .15, v + h, d - .18, d + .18, col, .4, 'flrtu', dens=6); n = max(2, round((u1 - u0) / st))
    for i in range(n):
        u = u0 + (u1 - u0) * (i + .5) / n
        if i % 6 == 0 or i == n - 1: F.box(F.mat, u - .13, u + .13, v + .16, v + h - .15, d - .13, d + .13, col, .4, 'flrb', dens=6)
        else: m_ = v + .16 + (h - .31) * .38; [c.w.cyl(F.mat, F.P(u, a, d), F.P(u, b, d), ra * S, rb * S, col, 7, dens=5) for a, b, ra, rb in ((v + .16, m_, .055, .115), (m_, v + h - .15, .115, .05))]
def finial(c, p, h, col, r=.32, kind='urn'):
    """a carved top piece on a block: p = where its foot stands (world)"""
    at = lambda v: (p[0], p[1] + v * h * S, p[2]); W = c.w; q = [(0, .10, r * .9, r * .9), (.10, .18, r * .5, r * .42), (.18, .42, r * .42, r * 1.05), (.42, .60, r * 1.05, r * .85), (.60, .74, r * .85, r * .30), (.74, .88, r * .30, r * .46), (.88, 1., r * .46, r * .06)]
    [W.cyl('ashlar', at(a), at(b), ra * S, rb * S, tuple(x * (.9 + .1 * (i % 2)) for x in col), 9, dirt=.4, dens=6) for i, (a, b, ra, rb) in enumerate(q)]
def proj(c, F, u0, u1, v1, d, mat='ashlar', col=None, v0=0.):
    """a part of a wall that stands forward: its sides and top, and a wall of its own to cut openings in"""
    col = col or F.col; F.box(mat, u0, u1, v0, v1, 0, d, col, .4, 'lrtu' if v0 else 'lrt', dens=6); F.holes.append((u0 + .02, max(v0, .02), u1 - .02, v1 - .02)); G = Frame(c.w, F.P(u0, 0, d)[[0, 2]], F.P(u1, 0, d)[[0, 2]], F.P(0, 0, 0)[1], v1, mat, col, .45, 8); G.lo = F.lo; v0 and G.holes.append((-.1, -.1, u1 - u0 + .1, v0)); return G
def segped(c, G, u, v, a, rise, col, back=2.4, sd=5, crest=True):
    """a big round-topped pediment full of carving, with a stone barrel roof behind it. u = its middle, a = half its width"""
    R = (a * a + rise * rise) / (2 * rise); cy = v + rise - R; a0 = math.asin((v - cy) / R); A = np.linspace(a0, math.pi - a0, 17); W = c.w; pt = lambda t, r, d: G.P(u + r * math.cos(t), cy + r * math.sin(t), d); dk = tuple(.86 * x for x in col); G.box('ashlar', u - a - .22, u + a + .22, v - .34, v, -.3, .34, col, .5, 'flrtu', dens=6)
    for p, q in zip(A, A[1:]): W.poly('ashlar', [G.P(u, v, -.06), pt(p, R, -.06), pt(q, R, -.06)], dk, dirt=.5, dens=8); W.poly('ashlar', [pt(p, R + .28, .30), pt(p, R + .28, -back), pt(q, R + .28, -back), pt(q, R + .28, .30)], tuple(.8 * x for x in col), dirt=.7, dens=6); W.poly('ashlar', [pt(q, R, .30), pt(q, R, -.06), pt(p, R, -.06), pt(p, R, .30)], dk, dirt=.5, dens=6); W.poly('ashlar', [G.P(u, v, -back), pt(q, R + .28, -back), pt(p, R + .28, -back)], dk, dirt=.5, dens=4)
    ring(c, G, u, cy, R, R + .28, .30, 'ashlar', col, 18, a0, math.pi - a0); carve(c, G, u, v + rise * .46, a * 1.35, rise * .78, col, -.02, 30, sd); crest and finial(c, G.P(u, v + rise + .26, .1), 1.0, col, .24)
def paneldoor(c, F, u, v, w, h, col=(.022, .022, .024), gold=(.42, .31, .13)):
    """tall double doors, black with gold lines round the panels"""
    slabdoor(c, F, u, v, w, h, col, 2, .35)
    for k in range(2):
        for a, b in ((.08, .46), (.52, .92)):
            x0, x1, y0, y1 = u + w * (k + .16) / 2, u + w * (k + .84) / 2, v + h * a, v + h * b; [F.box('trim', p, q, r, s_, -.34, -.285, gold, .1, 'f', dens=7, occ=False) for p, q, r, s_ in ((x0, x1, y0, y0 + .04), (x0, x1, y1 - .04, y1), (x0, x0 + .04, y0, y1), (x1 - .04, x1, y0, y1))]
def lampstd(c, p, h=3.7):
    """an old black lamp standard with a glass lantern"""
    W = c.w; y0 = hgt.h1(p[0], p[1]) + KH; at = lambda v: (p[0], y0 + v * S, p[1]); BK_ = (.02, .021, .023); [W.cyl('trim', at(a), at(b), ra * S, rb * S, BK_, 9, dens=6) for a, b, ra, rb in ((0, .5, .22, .18), (.5, .62, .24, .10), (.62, h - .55, .075, .055), (h - .55, h - .42, .05, .17))]; W.cyl('glass' if 0 else 'plain', at(h - .42), at(h + .10), .15 * S, .24 * S, (.62, .60, .52) if not NIGHT else (.9, .72, .42), 6, dens=6); W.cyl('trim', at(h + .10), at(h + .34), .28 * S, .05 * S, BK_, 6, dens=6); W.cyl('trim', at(h + .34), at(h + .5), .03 * S, .01 * S, BK_, 5, dens=5)
    W.solids.append([[float(p[0] + a), float(p[1] + b)] for a, b in ((-.12, -.12), (.12, -.12), (.12, .12), (-.12, .12))]); NIGHT and W.pts.append((np.array(at(h - .15)), (1, .74, .42), 1.0))
def discs(c, F, n, u, v, r, d, lit=.0, m=26):
    a = SG3[n]; cx, cy, rx, ry = (a[0] + a[2]) / 2, (a[1] + a[3]) / 2, (a[2] - a[0]) / 2 * .97, (a[3] - a[1]) / 2 * .97; k = (lit,) * 3 if NIGHT else (0, 0, 0); A_ = [2 * math.pi * i / m for i in range(m)]
    for i in range(1, m - 1): c.w.poly('sign3', [F.P(u + r * math.cos(A_[j]), v + r * math.sin(A_[j]), d) for j in (0, i, i + 1)], k, uv=[(cx + rx * math.cos(A_[j]), cy + ry * math.sin(A_[j])) for j in (0, i, i + 1)], dens=10)
@landm(235515072)
def l_townhall3(c):
    """Clydebank Town Hall, 1902. Dumbarton Road: two round-topped end pavilions, three bays, the carved doorway, three bays, and the clock tower on the Hall Street corner.
    Hall Street: the long warm stone side, two hipped towers with a pillared porch between them under the hall's gable, then the lower offices"""
    b = c.b; W = c.w; ST = (.345, .297, .215); WM = (.405, .300, .185); y = min(q[2] for q in b['seg']); RF = (.075, .078, .086); m = tuple(min(.6, x * 1.10) for x in ST); mw = tuple(min(.6, x * 1.08) for x in WM); lt = lambda k, x: tuple(min(.6, v * k) for v in x)
    A0, A1, T0, T1, e_ = -34.0, -22.6, -17.0, 13.0, 10.2; f, y, lo = c.box4(A0, A1, T0, T1, e_, 'ashlar', ST, dens=(6, 5, 4, 7), y=y); F = f[3]; L = F.W; g1, g2 = lo + .95, lo + 5.35
    pitched(c, f, e_ + lo, 3.7, 'slate', RF, .3, 't')
    for q in f: q.zone(0, 0, q.W, lo + .8, 'ashlar', lt(.72, ST)); q.box('ashlar', -.06, q.W + .06, lo, lo + .8, 0, .12, lt(.78, ST), .8, 'ft', dens=6); q.box('ashlar', -.08, q.W + .08, lo + 4.62, lo + 4.95, 0, .16, m, .5, 'ftu', dens=6); q.box('ashlar', -.1, q.W + .1, lo + e_ - 1.0, lo + e_ - .78, 0, .10, m, .4, 'ftu', dens=5); q.box('ashlar', -.2, q.W + .2, lo + e_ - .5, lo + e_ - .08, 0, .42, m, .5, 'flrtu', dens=6)
    # ---- Dumbarton Road, left to right as you face it
    pav, cw = 4.9, 4.7; mid = L / 2; bays = [pav + (mid - cw / 2 - pav) * (i + .5) / 3 for i in range(3)]; bays += [L - x for x in bays]
    for x in bays: archw(c, F, x - .62, g1 + .55, 1.24, 2.05, 'ioff', m, 3, 5, rise=.34); quoinw(c, F, x - .60, g2 + 1.05, 1.20, 2.15, 'ioff', m, 3, 5, 0)
    for k, u0 in enumerate((0., L - pav)):
        G = proj(c, F, u0 - (.12 if k == 0 else 0), u0 + pav, lo + e_ + .1, .55); gw = G.W; G.box('ashlar', -.05, gw + .05, lo, lo + .8, 0, .12, lt(.78, ST), .8, 'flrt', dens=6); [G.box('ashlar', -.06, gw + .06, lo + v, lo + v + h_, 0, d_, m, .5, 'flrtu', dens=6) for v, h_, d_ in ((4.62, .33, .16), (e_ - .5, .42, .42))]
        nq = 11; [G.box('ashlar', a, a + w_, lo + .85 + j * .82, lo + .85 + j * .82 + .74, 0, .08, m, .5, 'flrtu', dens=6) for j in range(nq) if not 3.7 < .85 + j * .82 < 4.95 for a, w_ in (((0, .62), (gw - .62, .62)) if j % 2 == 0 else ((0, .42), (gw - .42, .42)))]
        if k == 0: archw(c, G, gw / 2 - .95, lo + .15, 1.9, 3.5, 'ioff', m, 6, 2, (.012, .012, .014), .5, key=True, lit=.1)
        else: archw(c, G, gw / 2 - .85, g1 + .35, 1.7, 2.5, 'ioff', m, 4, 6)
        archw(c, G, gw / 2 - .82, g2 + .75, 1.64, 3.3, 'ioff', m, 4, 8); G.box('ashlar', gw / 2 - 1.35, gw / 2 + 1.35, lo + e_ - .5, lo + e_ - .08, 0, .5, m, .4, 'flrtu', dens=6); segped(c, G, gw / 2, lo + e_ + .15, 2.35, 1.9, m, 3.2, 5 + k); G.finish()
    # the doorway
    G = proj(c, F, mid - cw / 2, mid + cw / 2, lo + e_ + .1, .6); q = cw / 2; paneldoor(c, G, q - .95, lo + .30, 1.9, 2.95); G.box('stone', q - 1.5, q + 1.5, 0, lo + .30, 0, .75, lt(.8, ST), .6, 'flrt', dens=6); G.box('stone', q - 1.8, q + 1.8, 0, lo + .15, .75, 1.15, lt(.8, ST), .6, 'flrt', dens=6)
    [G.box('ashlar', a, a + .55, lo, lo + 3.55, 0, .30, m, .5, 'flr', dens=7) for a in (q - 1.62, q + 1.07)]; [bracket(c, G, q + s_ * 1.35, lo + 4.35, m, .55, .85, .9) for s_ in (-1, 1)]; carve(c, G, q, lo + 3.95, 3.1, 1.15, m, .22, 30, 11); G.box('ashlar', q - 2.15, q + 2.15, lo + 4.62, lo + 4.98, 0, 1.0, m, .5, 'flrtu', dens=6); baluster(c, G, q - 1.0, q + 1.0, lo + 4.98, .82, m, .85, .26)
    archw(c, G, q - .72, g2 + .55, 1.44, 3.25, 'ioff', m, 3, 8); [column(c, G, q + s_ * x, lo + 5.05, lo + e_ - .5, .30, .17, m) for s_ in (-1, 1) for x in (1.32, 1.86)]; [G.box('ashlar', q + s_ * 1.59 - .52, q + s_ * 1.59 + .52, lo + 4.98, lo + 5.15, 0, .62, m, .4, 'flrt', dens=6) for s_ in (-1, 1)]; G.box('ashlar', -.1, cw + .1, lo + e_ - .5, lo + e_ - .02, 0, .66, m, .5, 'flrtu', dens=6)
    G.box('ashlar', .25, cw - .25, lo + e_ - .02, lo + e_ + 1.75, -1.3, .25, m, .5, 'flrt', dens=7); G.box('ashlar', .1, cw - .1, lo + e_ + 1.75, lo + e_ + 1.98, -1.4, .42, m, .5, 'flrtu', dens=6); ring(c, G, q, lo + e_ + .25, 1.05, 1.32, .34, 'ashlar', m, 14, .1, math.pi - .1, .09); carve(c, G, q, lo + e_ + .75, 1.8, .9, m, .24, 18, 4); [finial(c, G.P(q + x, lo + e_ + 1.98, -.45), h_, m, r_) for x, h_, r_ in ((-1.75, 1.55, .50), (1.75, 1.55, .50), (0, 2.3, .62))]
    carve(c, G, q, lo + e_ + 2.75, 1.5, 1.1, m, -.35, 16, 9); fp = G.P(q, lo + e_ + 3.9, -.5); W.cyl('trim', fp, (fp[0], fp[1] + 3.4 * S, fp[2]), .035 * S, .025 * S, (.62, .62, .6), 6, dens=4); fu = F.U; top_ = fp[1] + 3.3 * S; FL = lambda a, v: (fp[0] + fu[0] * a * S, top_ - v * S - .05 * a * a * S, fp[2] + fu[2] * a * S + .06 * math.sin(a * 4) * S)
    [W.poly('trim', [FL(a0_, .95), FL(a1_, .95), FL(a1_, 0), FL(a0_, 0)], (.02, .12, .42), dens=6, two=True) for a0_, a1_ in ((0, .5), (.5, 1.), (1., 1.55))]; [W.poly('trim', [tuple(np.add(FL(p0[0], p0[1]), (0, 0, dz))) for p0 in ((0, z0 + .06), (1.55, z1 + .06), (1.55, z1 - .06), (0, z0 - .06))], (.62, .62, .62), dens=6, two=True) for z0, z1 in ((.09, .86), (.86, .09)) for dz in (-.012, .012)]; G.finish()
    [chimney(c, F, u, -5.7, lo + e_ + 2.6, 2.6, 1.6, .85, 'ashlar', ST, 3) for u in (pav + 2.6, L - pav - 2.6)]
    for s_ in (-1, 1): z = F.P(mid + s_ * 3.0, 0, 2.9); lampstd(c, (z[0], z[2]))
    NIGHT and [W.pts.append((F.P(u, 4., 2.0), (1, .80, .52), .9)) for u in (2.4, mid - 5, mid + 5, L - 2.4)]
    fin(f)
    # ---- the clock tower
    tw = 6.2; TH = 26.5; a_ = np.array(c.pt(-34.15, 13.05)); e2 = np.array(c.pt(-34.15, 13.05 + tw)); n_ = -F.N[[0, 2]]; P4 = [a_, e2, e2 + n_ * tw * S, a_ + n_ * tw * S]; fr = [Frame(W, P4[i], P4[(i + 1) % 4], y + KH - lo * S, TH + lo, 'ashlar', ST, .5, 6) for i in range(4)]
    for i, q in enumerate(fr):
        q.lo = lo; q.zone(0, 0, q.W, lo + 1.0, 'ashlar', lt(.72, ST)); q.box('ashlar', -.08, q.W + .08, lo, lo + 1.0, 0, .14, lt(.78, ST), .8, 'flrt', dens=6); q.box('ashlar', -.1, q.W + .1, lo + 4.62, lo + 4.95, 0, .16, m, .5, 'flrtu', dens=6); q.box('ashlar', -.02, q.W + .02, lo + 12.3, lo + 12.5, 0, .10, m, .4, 'flrtu', dens=5); q.box('ashlar', -.14, q.W + .14, lo + TH - 1.6, lo + TH - 1.4, 0, .14, m, .4, 'flrtu', dens=6); q.box('ashlar', -.45, q.W + .45, lo + TH - .55, lo + TH - .25, 0, .55, m, .5, 'flrtu', dens=6); q.box('ashlar', -.75, q.W + .75, lo + TH - .25, lo + TH, 0, .85, m, .5, 'flrtu', dens=6)
        n = 11; [bracket(c, q, q.W * (j + .5) / n, lo + TH - .55, m, .26, .5, .5) for j in range(n)]
        if i in (0, 1): [quoinw(c, q, x, lo + 5.95, .80, 2.05, 'ioff', m, 2, 5, 0, step=.5) for x in (1.45, 3.55)]; quoinw(c, q, 2.3, lo + 2.0, 1.0, 1.5, 'ioff', m, 2, 4, 0)
        [(q.holes.append((x, lo + 14.4, x + .26, lo + 16.2)), q.q('plain', x, lo + 14.4, x + .26, lo + 16.2, -.25, (.015, .015, .018), 0, dens=5)) for x in (q.W / 2 - .13,)]
        ring(c, q, q.W / 2, lo + 22.3, 1.42, 1.78, .20, 'trim', (.018, .030, .085), 28, 0, 2 * math.pi, .2); discs(c, q, 'clockb', q.W / 2, lo + 22.3, 1.43, .10, .7); q.finish()
    top = y + KH + TH * S; Q = lambda p: (p[0], top, p[1]); W.poly('ashlar', [Q(p) for p in P4], lt(.8, ST), dirt=.5, dens=4); cen = sum(P4) / 4; pt = lambda r, k, h, n=8, r0=22.5: (cen[0] + r * S * math.cos(math.radians(r0 + 360 / n * k)), top + h * S, cen[1] + r * S * math.sin(math.radians(r0 + 360 / n * k)))
    for p in P4: v = cen + (p - cen) * .80; finial(c, (v[0], top, v[1]), 2.4, m, .42)
    up = lambda q: q if np.cross(np.subtract(q[1], q[0]), np.subtract(q[2], q[0]))[1] > 0 else q[::-1]; at = lambda v: (cen[0], top + v * S, cen[1])
    W.cyl('ashlar', at(0), at(.9), 2.45 * S, 2.35 * S, m, 8, dirt=.5, dens=6)                                    # the belfry: eight sides, four open arches, a stone dome
    for k in range(8):
        a, e = np.array(pt(2.15, k, .9)), np.array(pt(2.15, k + 1, .9)); q = Frame(W, a[[0, 2]], e[[0, 2]], top + .9 * S, 3.1, 'ashlar', ST, .5, 6) if (e[0] - a[0]) * (cen[1] - a[2]) - (e[2] - a[2]) * (cen[0] - a[0]) < 0 else Frame(W, e[[0, 2]], a[[0, 2]], top + .9 * S, 3.1, 'ashlar', ST, .5, 6); q.lo = 0.
        if k % 2: q.hole(q.W / 2 - .52, .25, q.W / 2 + .52, 2.5, .35); ring(c, q, q.W / 2, 2.0, .52, .74, .08, 'ashlar', m, 10, 0, math.pi, .08); q.q('plain', q.W / 2 - .5, .25, q.W / 2 + .5, 2.5, -.55, (.015, .015, .017), 0, dens=4)
        else: q.box('ashlar', q.W / 2 - .3, q.W / 2 + .3, .1, 2.8, 0, .16, m, .4, 'flrt', dens=6)
        q.finish(); W.cyl('ashlar', pt(2.3, k, .9), pt(2.3, k, 3.9), .15 * S, .13 * S, m, 7, dens=5)
    W.cyl('ashlar', at(3.92), at(4.02), 1.9 * S, 2.56 * S, m, 16, dirt=.5, dens=6); W.cyl('ashlar', at(4.0), at(4.35), 2.55 * S, 2.62 * S, m, 16, dirt=.5, dens=6); W.cyl('ashlar', at(4.35), at(4.6), 2.62 * S, 2.15 * S, m, 16, dirt=.5, dens=6); pr = [(2.1, 4.6), (2.05, 5.1), (1.82, 5.8), (1.42, 6.4), (.86, 6.85), (.3, 7.05)]; [W.cyl('ashlar', at(h0), at(h1), r0 * S, r1 * S, lt(.9, m), 16, dirt=.6, dens=6) for (r0, h0), (r1, h1) in zip(pr, pr[1:])]; finial(c, at(6.95), 1.5, m, .26)
    # ---- Hall Street: the long side of the front block and the wing of five big windows
    B0, B1 = -27.8, -3.0; e2_ = 8.9; f2, _, l2 = c.box4(B0, B1, 6.0, 18.9, e2_, 'ashlar', WM, dens=(7, 5, 4, 5), y=y); H = f2[0]; [q.zone(0, 0, q.W, l2 + 1.35, 'ashlar', lt(.72, WM)) for q in f2]; H.box('ashlar', 0, H.W, l2, l2 + 1.35, 0, .14, lt(.74, WM), .9, 'ft', dens=6); H.box('ashlar', 0, H.W, l2 + 4.55, l2 + 4.85, 0, .18, mw, .5, 'ftu', dens=6); H.box('ashlar', -.1, H.W + .1, l2 + e2_ - .75, l2 + e2_ - .5, 0, .16, mw, .4, 'ftu', dens=6); H.box('ashlar', -.1, H.W, l2 + e2_ - .35, l2 + e2_, 0, .5, mw, .5, 'flrtu', dens=6); pitched(c, f2, l2 + e2_, 3.2, 'slate', RF, .3, 's', fasc=False)
    xa = 9.6                                                                                                    # three bays nearest the tower, with a small pillared bay in the middle
    for x in (1.0, 7.0): quoinw(c, H, x, l2 + 1.75, .95, 2.3, 'ioff', mw, 2, 5, 1); quoinw(c, H, x, l2 + 5.5, .95, 2.1, 'ioff', mw, 2, 5, 0)
    O = proj(c, H, 3.1, 6.0, l2 + 8.2, .55, 'ashlar', WM, l2 + 4.7); O.box('ashlar', 0, 2.9, l2 + 4.7, l2 + 5.1, 0, .2, mw, .4, 'flrtu', dens=6); [bracket(c, H, x, l2 + 4.7, mw, .4, .7, .5) for x in (3.5, 5.6)]; [quoinw(c, O, x, l2 + 5.6, .75, 1.95, 'ioff', mw, 2, 5, 0, step=9) for x in (.55, 1.6)]; [column(c, O, x, l2 + 5.1, l2 + 7.85, .22, .13, mw) for x in (.2, 1.45, 2.7)]; O.box('ashlar', -.15, 3.05, l2 + 7.85, l2 + 8.2, 0, .42, mw, .4, 'flrtu', dens=6); O.finish(); segped(c, O, 1.45, l2 + 8.2, 1.3, .85, mw, 1.2, 8, False); quoinw(c, H, 4.05, l2 + 1.75, .95, 2.3, 'ioff', mw, 2, 5, 1)
    n = 5; w5 = 11.4 / n
    for i in range(n): x = xa + i * w5; quoinw(c, H, x + .72, l2 + 1.65, .72, 2.55, 'ioff', mw, 1, 1, 1, step=.44); x_ = x + .22; glaze(c, H, x_ + .2, l2 + 5.75, w5 - .62, 1.75, 4, 'ioff', .3, (.022, .023, .026), .22, lc=WRM, span=4, mul=.045); [H.box('trim', x_ + .2, x_ + w5 - .42, l2 + 5.75 + v, l2 + 5.79 + v, -.22, -.165, (.022, .023, .026), .1, 'ftu', dens=6, occ=False) for v in (.44, .88, 1.32)]
    for i in range(n + 1): x = xa + i * w5 + .10; bracket(c, H, x, l2 + 5.62, mw, .46, .72, .5); column(c, H, x, l2 + 5.62, l2 + 7.75, .30, .15, mw, True, False)
    H.box('ashlar', xa - .2, xa + 11.6, l2 + 7.75, l2 + 8.0, 0, .48, mw, .4, 'flrtu', dens=6); H.box('ashlar', xa - .1, xa + 11.5, l2 + 5.58, l2 + 5.75, 0, .14, mw, .4, 'ftu', dens=6)
    dx = 22.9; paneldoor(c, H, dx - .8, l2 + .22, 1.6, 2.85); [H.box('ashlar', a, a + .42, l2, l2 + 3.35, 0, .26, mw, .5, 'flr', dens=7) for a in (dx - 1.28, dx + .86)]; H.box('ashlar', dx - 1.5, dx + 1.5, l2 + 3.35, l2 + 3.6, 0, .42, mw, .4, 'flrtu', dens=6); segped(c, H, dx, l2 + 3.62, 1.35, .85, mw, .02, 12, False); H.box('stone', dx - 1.4, dx + 1.4, 0, l2 + .2, 0, .55, lt(.8, WM), .6, 'flrt', dens=6); fin(f2)
    lp = H.P(H.W - .35, 0, .08); W.cyl('trim', lp, (lp[0], lp[1] + (l2 + e2_ - .4) * S, lp[2]), .07 * S, .07 * S, (.03, .032, .036), 6, dens=5)
    # ---- the hall, its gable over the porch, and the two towers
    g, _, l3 = c.box4(-3.0, 17.0, -11.0, 16.4, 10.0, 'ashlar', WM, dens=(6, 5, 4, 5), y=y); [q.zone(0, 0, q.W, q.H, 'brick', (.30, .145, .095)) for q in g[1:]]; N = g[0]; nm = N.W / 2; ex = (3.4, N.W - 6.6)                                 # N runs from the left tower to the right one
    pitched(c, g, l3 + 10.0, 6.4, 'slate', RF, .25, 't', vcol=mw); uL, uR = 6.3, 13.7; um = (uL + uR) / 2
    Z = Frame(W, N.P(0, 0, .02)[[0, 2]], N.P(N.W, 0, .02)[[0, 2]], N.P(0, 0, 0)[1], .01, 'ashlar', WM); Z.lo = l3; rr_ = 2.75; ring(c, Z, um, l3 + 8.35, 0, rr_, .0, 'trim', (.03, .035, .042), 20, .12, math.pi - .12); [Z.box('trim', um + x - .03, um + x + .03, l3 + 8.65, l3 + 8.35 + math.sqrt(max(.01, rr_ * rr_ - x * x)) - .02, 0, .05, (.022, .023, .026), .1, 'flr', dens=6, occ=False) for x in np.arange(-2.4, 2.5, .4)]; [Z.box('trim', um - math.sqrt(max(.01, rr_ * rr_ - v * v)), um + math.sqrt(max(.01, rr_ * rr_ - v * v)), l3 + 8.35 + v, l3 + 8.39 + v, 0, .05, (.022, .023, .026), .1, 'ftu', dens=6, occ=False) for v in (.8, 1.35, 1.9)]
    ring(c, Z, um, l3 + 8.35, rr_, rr_ + .55, .30, 'ashlar', mw, 22, .10, math.pi - .10, .3); [Z.box('ashlar', um + x - .16, um + x + .16, l3 + 8.6, l3 + 8.35 + math.sqrt(rr_ * rr_ - x * x), 0, .22, mw, .4, 'flr', dens=6) for x in (-1.1, 1.1)]; Z.box('ashlar', um - .28, um + .28, l3 + 8.35 + rr_ - .05, l3 + 8.35 + rr_ + .85, 0, .46, mw, .4, 'flrtu', dens=6)
    Z.box('ashlar', uL, uR, l3 + 8.2, l3 + 8.6, 0, .75, mw, .5, 'flrtu', dens=6); n = 4; w4 = (uR - uL - .8) / n
    for i in range(n): x = uL + .4 + i * w4; glaze(c, N, x + .28, l3 + 5.55, w4 - .56, 2.2, 2, 'ioff', .35, (.022, .023, .026), .22, lc=WRM, span=2, mul=.045); [N.box('trim', x + .3, x + w4 - .3, l3 + 5.55 + v, l3 + 5.59 + v, -.22, -.165, (.022, .023, .026), .1, 'ftu', dens=6, occ=False) for v in (.44, .88, 1.32, 1.76)]
    for i in (0, 1.5, 2.5, 4): x = uL + .4 + i * w4; x = x if i in (0, 4) else uL + .4 + (1 if i < 2 else 3) * w4; column(c, Z, x, l3 + 5.35, l3 + 8.2, .42, .20, mw); bracket(c, Z, x, l3 + 5.35, mw, .5, .75, .7)
    Z.box('ashlar', uL, uR, l3 + 5.12, l3 + 5.4, 0, .5, mw, .4, 'flrtu', dens=6)
    po = 2.5; Z.box('ashlar', uL - .1, uR + .1, l3 + 3.75, l3 + 4.25, 0, po + .25, mw, .5, 'flrtu', dens=6); Z.box('ashlar', uL - .2, uR + .2, l3 + 4.25, l3 + 4.45, 0, po + .45, mw, .5, 'flrtu', dens=6); baluster(c, Z, uL, uR, l3 + 4.45, po + .15, mw, .95, .28); [column(c, Z, uL + .45 + i * (uR - uL - .9) / 3, l3 + .55, l3 + 3.75, po, .26, mw) for i in range(4)]
    [Z.box('stone', uL, uR, 0, l3 + h_, 0, d_, lt(.85, WM), .6, 'flrt', dens=6) for h_, d_ in ((.55, po + .4), (.37, po + .75), (.18, po + 1.1))]; [paneldoor(c, N, uL + .9 + i * 2.05, l3 + .56, 1.35, 2.7) for i in range(3)]; N.holes.append((-.1, l3 + .2, .02, l3 + .3)); NIGHT and [W.pts.append((Z.P(um + x, l3 + 3.2, 1.3), (1, .78, .48), .8)) for x in (-1.8, 1.8)]
    [Z.box('trim', x - .03, x + .03, l3 + .1, l3 + 1.45, po + .3, po + 1.5, (.02, .021, .023), .1, 'flrt', dens=5) for x in () ]
    fin(g); gt = N.P(nm, l3 + 10.0 + 6.4 + .1, -.2); finial(c, tuple(gt), 1.7, mw, .40); N.box('ashlar', nm - .75, nm + .75, l3 + 10.0 + 5.2, l3 + 10.0 + 6.6, -.6, .22, mw, .5, 'flrtu', dens=6)
    for a0_, a1_ in ((-3.0, 3.1), (10.9, 17.0)):
        eT = 12.2; t4, _, l4 = c.box4(a0_, a1_, 12.6, 19.5, eT, 'ashlar', WM, dens=(8, 6, 4, 6), y=y); K = t4[0]; k = K.W / 2; [q.zone(0, 0, q.W, l4 + 1.0, 'ashlar', lt(.74, WM)) for q in t4]; [q.box('ashlar', -.06, q.W + .06, l4, l4 + 1.0, 0, .12, lt(.76, WM), .8, 'ft', dens=6) for q in t4 if q is not t4[2]]
        [quoinw(c, K, k + s_ * 1.35 - .38, l4 + 1.5, .76, 1.25, 'ioff', mw, 2, 3, 0, step=.42) for s_ in (-1, 1)]
        K.box('ashlar', k - 1.75, k + 1.75, l4 + 4.35, l4 + 4.6, 0, .28, mw, .5, 'flrtu', dens=6); [quoinw(c, K, k + s_ * 1.18 - .30, l4 + 4.6, .60, 1.35, 'ioff', mw, 1, 3, 1, step=9) for s_ in (-1, 1)]; archw(c, K, k - .52, l4 + 4.6, 1.04, 2.45, 'ioff', mw, 3, 6); [column(c, K, k + s_ * .74, l4 + 4.6, l4 + 6.1, .16, .10, mw) for s_ in (-1, 1)]; carve(c, K, k, l4 + 7.35, .8, .5, mw, .05, 8, 6)
        quoinw(c, K, k - .36, l4 + 8.35, .72, 1.55, 'ioff', mw, 2, 4, 1, step=.5)
        for q in t4:
            if q is t4[2]: continue
            q.box('ashlar', -.05, q.W + .05, l4 + eT - 1.95, l4 + eT - 1.72, 0, .16, mw, .4, 'flrtu', dens=6); [(q.holes.append((q.W / 2 + x - .42, l4 + eT - 1.55, q.W / 2 + x + .42, l4 + eT - .45)), q.q('glass', q.W / 2 + x - .42, l4 + eT - 1.55, q.W / 2 + x + .42, l4 + eT - .45, -.2, (0, 0, 0), 0, uv=[(SG['ioff'][0], SG['ioff'][1])] * 4, dens=6), column(c, q, q.W / 2 + x, l4 + eT - 1.72, l4 + eT - .35, .02, .09, mw)) for x in (-1.6, -.53, .53, 1.6)] if q is K else None
            [bracket(c, q, x, l4 + eT, mw, .34, 1.0, .75) for x in np.linspace(.3, q.W - .3, 5)]
        fin(t4); q0 = [t4[i].P(0, l4 + eT, 0) for i in range(4)]; ce = sum(q0) / 4; o_ = [ce + (q - ce) * (1 + 1.0 / (np.linalg.norm((q - ce)[[0, 2]]) / S) * 1.35) for q in q0]; y_ = lambda q, v: (q[0], q[1] + v * S, q[2])
        W.poly('ashlar', up([y_(q, 0) for q in o_])[::-1], mw, dirt=.5, dens=5); [W.poly('ashlar', [y_(o_[i], 0), y_(o_[(i + 1) % 4], 0), y_(o_[(i + 1) % 4], .30), y_(o_[i], .30)], mw, dirt=.5, dens=6, two=True) for i in range(4)]; r_ = [ce + (q - ce) * .10 for q in o_]; [W.poly('slate', up([y_(o_[i], .30), y_(o_[(i + 1) % 4], .30), y_(r_[(i + 1) % 4], 1.75), y_(r_[i], 1.75)]), RF, dirt=.3, dens=6) for i in range(4)]; finial(c, y_(ce, 1.7), 1.3, mw, .28); [finial(c, y_(o_[i] + (ce - o_[i]) * .12, .5), .95, mw, .22) for i in range(4)]
    # ---- the offices beyond, and the bay with the curved gable at the far end
    OF = (.385, .275, .165); mo = lt(1.08, OF); f5, _, l5 = c.box4(17.0, 28.6, 8.6, 18.7, 7.1, 'ashlar', OF, dens=(8, 5, 4, 5), y=y); H = f5[0]; [q.zone(0, 0, q.W, l5 + .7, 'ashlar', lt(.74, OF)) for q in f5]
    def sashes(F_, u, v, w, h, k, cs=4):
        for i in range(k): x = u + i * (w + .22); glaze(c, F_, x, v, w, h, 3, 'ioff', .3, (.022, .023, .026), .18, lc=WRM, span=3, mul=.045); [F_.box('trim', x + .02, x + w - .02, v + h * j / cs - .018, v + h * j / cs + .018, -.18, -.125, (.022, .023, .026), .1, 'ftu', dens=6, occ=False) for j in range(1, cs)]
        F_.box('ashlar', u - .2, u + k * (w + .22) - .02, v - .2, v, 0, .14, mo, .5, 'flrtu', dens=6)
    sashes(H, .6, l5 + 1.05, .85, 1.95, 2); sashes(H, .7, l5 + 4.55, .8, 1.35, 2); sashes(H, 3.4, l5 + 4.55, .9, 1.4, 2); sashes(H, 6.6, l5 + 4.55, 1.0, 1.45, 1); sashes(H, 8.8, l5 + 4.55, 1.05, 1.5, 2); sashes(H, 5.9, l5 + 1.0, 1.2, 2.1, 4, 3)
    slabdoor(c, H, 3.45, l5 + .15, 1.1, 2.5, (.03, .03, .032), 1, .45); [H.box('ashlar', a, a + .36, l5, l5 + 2.9, 0, .22, mo, .5, 'flr', dens=7) for a in (3.0, 4.64)]; H.box('ashlar', 2.75, 5.25, l5 + 2.95, l5 + 3.15, 0, .38, mo, .4, 'flrtu', dens=6); segped(c, H, 4.0, l5 + 3.17, 1.15, .62, mo, .02, 14, False); H.box('trim', -.05, H.W + .05, l5 + 7.0, l5 + 7.14, 0, .2, (.10, .105, .115), .3, 'flrtu', dens=5); fin(f5); pitched(c, f5, l5 + 7.1, 2.9, 'slate', (.10, .10, .105), .25, 's', fasc=False)
    f6, _, l6 = c.box4(28.6, 34.2, 8.6, 19.2, 7.6, 'ashlar', OF, dens=(8, 5, 4, 5), y=y); H = f6[0]; [q.zone(0, 0, q.W, l6 + .7, 'ashlar', lt(.74, OF)) for q in f6]; sashes(H, .75, l6 + 4.3, 1.2, 1.7, 3); paneldoor(c, H, 3.0, l6 + .3, 1.35, 2.75); H.box('ashlar', 2.6, 4.75, l6 + 3.25, l6 + 3.5, 0, .30, mo, .4, 'flrtu', dens=6); H.box('stone', 2.7, 4.65, 0, l6 + .3, 0, .5, (.16, .05, .035), .4, 'flrt', dens=6); segped(c, H, H.W / 2, l6 + 7.6, H.W / 2 - .1, 1.9, mo, 4., 15, True); [sashes(q, 1.5 + j * 3.4, l6 + v, 1.0, 1.7, 1) for q in f6[1:2] for j in range(3) for v in (1.1, 4.4)]; fin(f6); flat(c, f6, l6 + 7.5, .25)
    # ---- round the back
    for R, h, mt, cl in (((17.0, 28.6, -15.5, 8.6), 6.6, 'brick', (.36, .20, .14)), ((1.2, 17.0, -19.0, -11.0), 6.6, 'brick', (.36, .20, .14)), ((-22.6, -12.2, -16.0, -10.2), 6.2, 'ashlar', ST), ((-22.6, -3.0, -4.0, 6.0), 4.8, 'brick', (.36, .20, .14))):
        g, _, l7 = c.box4(*R, h, mt, cl, dens=(4, 4, 4, 4), y=y); [rows(c, q, l7, l7 + h, 3.3, 1.2, 1.8, 3.4, 'win2', 'kit', UP, 1.) for q in g if q.W > 3 and c.open(q, q.W / 2, l7 + 2)]; fin(g); flat(c, g, l7 + h - .1, .35)
# ================================================= round the town cross: the old library, the red church, the brick row with the bar, and Solidarity Plaza
@landm(235515084)
def l_carnegie(c):
    """Clydebank Library, 1913: grey stone, seven bays between giant columns, red-framed windows, steps up to a carved round-headed door"""
    b = c.b; W = c.w; a0, a1, t0, t1 = bbox(c); ST = (.345, .298, .222); m = tuple(min(.6, x * 1.09) for x in ST); lt = lambda k, x: tuple(min(.6, v * k) for v in x); RDF = (.36, .062, .034); H_ = 10.4; y = min(q[2] for q in b['seg']); f, y, lo = c.box4(a0, a1, t0, t1, H_, 'ashlar', ST, dens=(8, 6, 4, 6), y=y); F = f[0]; L = F.W; bw = L / 7.6; mid = L / 2
    for q in f:
        q.zone(0, 0, q.W, lo + 1.5, 'ashlar', lt(.80, ST)); q.box('ashlar', -.10, q.W + .10, lo, lo + 1.35, 0, .18, lt(.82, ST), .8, 'flrt', dens=6); q.box('ashlar', -.14, q.W + .14, lo + 1.35, lo + 1.55, 0, .24, m, .6, 'flrtu', dens=6); q.box('ashlar', -.10, q.W + .10, lo + H_ - 2.05, lo + H_ - 1.75, 0, .20, m, .4, 'flrtu', dens=6); q.box('ashlar', -.45, q.W + .45, lo + H_ - 1.0, lo + H_ - .74, 0, .62, m, .5, 'flrtu', dens=6); q.box('ashlar', -.25, q.W + .25, lo + H_ - 1.2, lo + H_ - 1.0, 0, .36, m, .5, 'flrtu', dens=6)
        n = max(2, round(q.W / .62)); [q.box('ashlar', (i + .5) * q.W / n - .13, (i + .5) * q.W / n + .13, lo + H_ - 1.42, lo + H_ - 1.2, 0, .30, m, .4, 'flru', dens=5) for i in range(n)]; q.box('ashlar', 0, q.W, lo + H_ - .05, lo + H_ + .12, -.35, .12, m, .5, 'flrtu', dens=6)
    def win(F_, x, v, w, h, n, bars, cap=True):
        glaze(c, F_, x - w / 2, v, w, h, n, 'ilib', .35, RDF, .24, lc=WRM, span=n, mul=.07); [F_.box('trim', x - w / 2 + .03, x + w / 2 - .03, v + h * j / bars - .03, v + h * j / bars + .03, -.24, -.17, RDF, .1, 'ftu', dens=6, occ=False) for j in range(1, bars)]; [F_.box('ashlar', a, e, v - .02, v + h + .02, 0, .10, m, .4, 'flr', dens=7) for a, e in ((x - w / 2 - .24, x - w / 2), (x + w / 2, x + w / 2 + .24))]; F_.box('ashlar', x - w / 2 - .28, x + w / 2 + .28, v + h, v + h + .28, 0, .14, m, .4, 'flrtu', dens=7); F_.box('ashlar', x - w / 2 - .34, x + w / 2 + .34, v - .22, v, 0, .20, m, .5, 'flrtu', dens=7); cap and F_.box('ashlar', x - .16, x + .16, v + h - .04, v + h + .42, 0, .22, m, .3, 'flrtu', dens=7)
    xs = [mid + k * bw * 1.02 + (0 if k == 0 else math.copysign(.35, k)) for k in range(-3, 4)]
    for k, x in enumerate(xs):
        win(F, x, lo + 6.05, 1.35, 1.95, 3, 4)
        if k != 3: win(F, x, lo + 2.25, 1.55, 2.65, 3, 4, False)
    F.box('ashlar', -.02, L + .02, lo + 5.3, lo + 5.55, 0, .14, m, .4, 'ftu', dens=6)
    cols = [(xs[2] + xs[3]) / 2 - .62, (xs[2] + xs[3]) / 2 + .30, (xs[3] + xs[4]) / 2 - .30, (xs[3] + xs[4]) / 2 + .62]; cols += [(xs[1] + xs[2]) / 2, (xs[4] + xs[5]) / 2, (xs[0] + xs[1]) / 2, (xs[5] + xs[6]) / 2]
    for i, x in enumerate(cols): F.box('ashlar', x - .52, x + .52, lo + 1.55, lo + 2.0, 0, .72, m, .5, 'flrt', dens=6); column(c, F, x, lo + 2.0, lo + H_ - 2.05, .30, .34, m); F.box('ashlar', x - .46, x + .46, lo + H_ - 2.05, lo + H_ - 1.2, 0, .55, m, .4, 'flrtu', dens=6); carve(c, F, x, lo + H_ - 2.25, .62, .30, m, .52, 5, i)
    [F.box('ashlar', a, a + 1.0, lo + 1.55, lo + H_ - 1.2, 0, .16, m, .5, 'flr', dens=6) for a in (0, L - 1.0)]; [F.box('ashlar', a, a + 1.9, lo + H_ + .1, lo + H_ + .75, -.9, .16, m, .5, 'flrt', dens=6) for a in (0, L - 1.9)]; F.box('ashlar', mid - 3.2, mid + 3.2, lo + H_ + .1, lo + H_ + .55, -.7, .14, m, .5, 'flrt', dens=6)
    # the door: a round head, arms carved over it, a flight of steps between walls
    fl = lo + 1.5; w = 1.75; archw(c, F, mid - w / 2, fl, w, 3.35, 'ilib', m, 2, 2, (.10, .045, .02), .5, lit=.5, sur=.34); F.box('ashlar', mid - 1.75, mid - 1.25, fl, lo + 5.0, 0, .34, m, .4, 'flrt', dens=7); F.box('ashlar', mid + 1.25, mid + 1.75, fl, lo + 5.0, 0, .34, m, .4, 'flrt', dens=7); F.box('ashlar', mid - 1.95, mid + 1.95, lo + 5.0, lo + 5.25, 0, .5, m, .4, 'flrtu', dens=6); carve(c, F, mid, lo + 5.62, 1.9, .85, m, .16, 22, 21); c.doors.append((F.P(mid, 0, 0)[[0, 2]], F.N[[0, 2]].copy(), False))
    n = 8
    for i in range(n): F.box('stone', mid - 1.5, mid + 1.5, 0, lo + 1.5 * (n - i) / n, 0, .5 + .30 * (i + 1), lt(.92, ST), .5, 'ft', dens=6)
    for s_ in (-1, 1):
        x = mid + s_ * 1.72; F.box('ashlar', x - .22, x + .22, 0, lo + 1.75, 0, 1.2, m, .6, 'flrt', dens=6); F.box('ashlar', x - .22, x + .22, 0, lo + .75, 1.2, 3.1, m, .6, 'flrt', dens=6); F.box('ashlar', x - .30, x + .30, 0, lo + 1.15, 2.8, 3.3, m, .6, 'flrt', dens=6); W.cyl('trim', F.P(x - s_ * .3, lo + 2.45, .3), F.P(x - s_ * .3, lo + .95, 3.0), .03 * S, .03 * S, (.02, .021, .023), 6, dens=5); [W.cyl('trim', F.P(x - s_ * .3, lo + a, d_), F.P(x - s_ * .3, lo + a + 1.0, d_), .025 * S, .025 * S, (.02, .021, .023), 5, dens=4) for a, d_ in ((1.42, .35), (.7, 1.6), (.0, 2.95))]
        z = F.P(mid + s_ * 2.6, 0, 3.4); lampstd(c, (z[0], z[2]))
        W.solids.append([[float(v[0]), float(v[2])] for v in (F.P(x - .25, 0, 0), F.P(x + .25, 0, 0), F.P(x + .25, 0, 3.3), F.P(x - .25, 0, 3.3))])
    for q in f[1:]:
        k = max(2, round(q.W / 4.2)); [win(q, (i + .5) * q.W / k, lo + v, 1.25, h, 3, 4, False) for i in range(k) for v, h in ((2.25, 2.4), (6.05, 1.8)) if c.open(q, (i + .5) * q.W / k, lo + 2)]
    fin(f); flat(c, f, lo + H_ - .1, .12, (.30, .27, .22))
@landm(235515079)
def l_morison(c):
    """the red sandstone church at the corner of Hall Street: a steep gable with three tall lights in a round arch, and a blue door at the top of the steps"""
    b = c.b; W = c.w; a0, a1, t0, t1 = bbox(c); RS_ = (.215, .088, .064); m = (.275, .112, .078); y = min(q[2] for q in b['seg']); f, y, lo = c.box4(a0, a1, t0, t1, 4.9, 'ashlar', RS_, dens=(5, 8, 5, 5), y=y); F = max(f, key=lambda q: dirF(q, (.65, -.76))); k = f.index(F); L = F.W; mid = L / 2; al = 't' if k in (0, 2) else 's'; rs = 8.6
    for q in f: q.box('ashlar', -.08, q.W + .08, lo, lo + .9, 0, .14, tuple(.8 * x for x in RS_), .8, 'flrt', dens=6)
    pitched(c, f, lo + 4.9, rs, 'slate', (.115, .115, .125), .12, al, vcol=m, fasc=False); sl = rs / mid
    # the raking copes, the shoulders and the cross
    for s_ in (-1, 1):
        P_ = lambda u, v, d: F.P(mid + s_ * u, v, d); pts = [(mid + .35, lo + 4.55), (mid + .35, lo + 5.35), (3.1, lo + 4.9 + (mid - 3.1) * sl + .35), (3.1, lo + 4.9 + (mid - 3.1) * sl + 1.1), (2.35, lo + 4.9 + (mid - 3.1) * sl + 1.1), (2.35, lo + 4.9 + (mid - 2.35) * sl + .32), (0, lo + 4.9 + rs + .42)]
        for (u0, v0), (u1, v1) in zip(pts, pts[1:]): W.poly('ashlar', [P_(u0, v0, .18), P_(u1, v1, .18), P_(u1, v1, -.5), P_(u0, v0, -.5)][::s_], m, dirt=.6, dens=6, two=True)
        low = lambda u: lo + 4.9 + (mid - u) * sl if u < mid else lo + 4.9 - .35
        for (u0, v0), (u1, v1) in zip(pts, pts[1:]):
            if abs(u0 - u1) > .01: W.poly('ashlar', [P_(u0, low(u0) - .1, .18), P_(u0, v0, .18), P_(u1, v1, .18), P_(u1, low(u1) - .1, .18)][::-s_], m, dirt=.5, dens=6, two=True)
    G = Frame(W, F.P(0, 0, .015)[[0, 2]], F.P(L, 0, .015)[[0, 2]], F.P(0, 0, 0)[1], .01, 'ashlar', RS_); G.lo = lo; cx = F.P(mid, lo + 4.9 + rs + .3, -.15); at = lambda v: (cx[0], cx[1] + v * S, cx[2]); W.cyl('ashlar', at(0), at(.9), .12 * S, .10 * S, m, 7, dens=5); ring(c, G, mid, lo + 4.9 + rs + 1.45, .20, .36, -.08, 'ashlar', m, 14); [G.box('ashlar', mid - a, mid + a, lo + 4.9 + rs + v0, lo + 4.9 + rs + v1, -.24, -.06, m, .4, 'flrtu', dens=6) for a, v0, v1 in ((.09, .9, 2.05), (.55, 1.36, 1.54))]
    # three lights under one arch
    v0 = lo + 5.7; R = 2.15; cy = v0 + 3.0; ring(c, G, mid, cy, R, R + .42, .16, 'ashlar', (.33, .135, .085), 22, 0, math.pi, .16); [G.box('ashlar', a, a + .42, v0 - .1, cy, 0, .16, (.33, .135, .085), .4, 'flr', dens=7) for a in (mid - R - .42, mid + R)]; ring(c, G, mid, cy, 0, R, .02, 'ashlar', (.25, .10, .066), 20, 0, math.pi); G.q('ashlar', mid - R, v0, mid + R, cy, .02, (.25, .10, .066), .4, dens=8); G.box('ashlar', mid - R - .5, mid + R + .5, v0 - .32, v0 - .02, 0, .30, m, .5, 'flrtu', dens=6)
    for x, h in ((-1.36, 3.35), (0, 4.35), (1.36, 3.35)):
        w = .98; G.q('trim', mid + x - w / 2, v0 + .1, mid + x + w / 2, v0 + h - w / 2, .035, (.030, .045, .085) if not NIGHT else (.10, .08, .05), .1, dens=6); ring(c, G, mid + x, v0 + h - w / 2, 0, w / 2, .035, 'trim', (.030, .045, .085) if not NIGHT else (.10, .08, .05), 12, 0, math.pi); [G.box('trim', mid + x - w / 2, mid + x + w / 2, v0 + v, v0 + v + .03, .035, .05, (.012, .014, .02), 0, 'f', dens=5, occ=False) for v in np.arange(.5, h - .4, .42)]; [G.box('trim', mid + x + a - .015, mid + x + a + .015, v0 + .1, v0 + h - .4, .035, .05, (.012, .014, .02), 0, 'f', dens=5, occ=False) for a in (-.17, .17)]; [G.box('ashlar', mid + x + s_ * w / 2 - .07, mid + x + s_ * w / 2 + .07, v0, v0 + h - w / 2, .02, .13, m, .3, 'flr', dens=7) for s_ in (-1, 1)]; ring(c, G, mid + x, v0 + h - w / 2, w / 2, w / 2 + .14, .13, 'ashlar', m, 12, 0, math.pi, .1)
    # door, steps, little windows and the two blue boards
    fl = lo + 1.25; dw = 1.7; F.holes.append((mid - dw / 2, fl, mid + dw / 2, fl + 2.1)); [W.poly('ashlar', q, m, dirt=.3, dens=6, two=True) for q in ([F.P(mid - dw / 2, fl, 0), F.P(mid - dw / 2, fl + 2.1, 0), F.P(mid - dw / 2, fl + 2.1, -.35), F.P(mid - dw / 2, fl, -.35)], [F.P(mid + dw / 2, fl, 0), F.P(mid + dw / 2, fl + 2.1, 0), F.P(mid + dw / 2, fl + 2.1, -.35), F.P(mid + dw / 2, fl, -.35)])]
    BLU = (.030, .070, .20); F.q('trim', mid - dw / 2, fl, mid + dw / 2, fl + 2.1, -.33, BLU, .1, dens=7); [F.box('trim', mid + a - .02, mid + a + .02, fl, fl + 2.1, -.33, -.30, tuple(.5 * x for x in BLU), 0, 'flr', dens=6, occ=False) for a in (-.42, 0, .42)]; ring(c, G, mid, fl + 2.1, 0, dw / 2, .03, 'trim', (.045, .085, .19), 14, 0, math.pi); [G.box('trim', mid + a - .015, mid + a + .015, fl + 2.1, fl + 2.1 + math.sqrt(max(.01, dw * dw / 4 - a * a)), .03, .06, (.45, .47, .5), 0, 'f', dens=6, occ=False) for a in (-.55, -.28, 0, .28, .55)]; ring(c, G, mid, fl + 2.1, dw / 2, dw / 2 + .40, .20, 'ashlar', (.33, .135, .085), 16, 0, math.pi, .2); [G.box('ashlar', a, a + .40, fl, fl + 2.1, 0, .20, (.33, .135, .085), .4, 'flr', dens=7) for a in (mid - dw / 2 - .40, mid + dw / 2)]
    c.doors.append((F.P(mid, 0, 0)[[0, 2]], F.N[[0, 2]].copy(), False)); n = 7
    for i in range(n): F.box('stone', mid - 1.35, mid + 1.35, 0, lo + 1.25 * (n - i) / n, 0, .9 + .30 * (i + 1), (.20, .19, .175), .5, 'ft', dens=6)
    for s_ in (-1, 1):
        x = mid + s_ * 1.62; F.box('ashlar', x - .27, x + .27, 0, lo + 1.35, 0, 1.0, RS_, .6, 'flrt', dens=6); F.box('ashlar', x - .27, x + .27, 0, lo + .45, 1.0, 2.7, RS_, .6, 'flrt', dens=6); F.box('ashlar', x - .36, x + .36, 0, lo + 1.35, 2.6, 3.3, RS_, .6, 'flrt', dens=6); F.box('ashlar', x - .44, x + .44, lo + 1.35, lo + 1.52, 2.52, 3.38, m, .5, 'flrt', dens=6); [W.cyl('trim', F.P(x, a0_, d0), F.P(x, a1_, d1), .026 * S, .026 * S, (.02, .021, .023), 6, dens=5) for a0_, d0, a1_, d1 in ((lo + 2.3, .1, lo + 1.4, 2.6), (lo + 1.35, .1, lo + 2.3, .1), (lo + .5, 2.5, lo + 1.45, 2.5), (lo + .9, 1.3, lo + 1.87, 1.3))]
        W.solids.append([[float(v[0]), float(v[2])] for v in (F.P(x - .3, 0, 0), F.P(x + .3, 0, 0), F.P(x + .3, 0, 3.4), F.P(x - .3, 0, 3.4))])
        F.box('trim', mid + s_ * 2.5 - .72, mid + s_ * 2.5 + .72, lo + 3.72, lo + 5.16 if 0 else lo + 4.88, 0, .07, (.012, .025, .075), .1, 'flrtu', dens=7); sign3(c, F, 'mori2', mid + s_ * 2.5 - .56, lo + 3.75, 1.12, 1.1, .075, .5)
        for d_ in (-.32, .32): x = mid + s_ * 5.0 + d_; F.holes.append((x - .2, lo + 2.4, x + .2, lo + 3.9)); F.q('trim', x - .22, lo + 2.38, x + .22, lo + 3.92, -.22, (.022, .026, .036), .1, dens=6)
        x = mid + s_ * 5.0; F.q('trim', x - .7, lo + 2.3, x + .7, lo + 4.0, -.24, (.020, .024, .032), .1, dens=5); F.box('ashlar', x - .75, x + .75, lo + 3.9, lo + 4.15, 0, .08, m, .4, 'flrtu', dens=7); F.box('ashlar', x - .75, x + .75, lo + 2.2, lo + 2.4, 0, .12, m, .4, 'flrtu', dens=7)
    for q in f:
        if q is F or abs(dirF(q, (.65, -.76))) > .7: continue
        n = max(3, round(q.W / 4.2)); w = q.W / n; [(q.box('ashlar', i * w - .28 if i else 0, i * w + .28 if i < n else q.W, 0, lo + 3.6, 0, .55, RS_, .5, 'flr', dens=6), W.poly('ashlar', [q.P(max(0, i * w - .28), lo + 3.6, .55), q.P(min(q.W, i * w + .28), lo + 3.6, .55), q.P(min(q.W, i * w + .28), lo + 4.3, 0), q.P(max(0, i * w - .28), lo + 4.3, 0)], m, dirt=.5, dens=6)) for i in range(n + 1)]
        [archw(c, q, (i + .5) * w - .42 + d_, lo + 1.6, .84, 2.6, 'inight', m, 2, 6, sur=.18, lit=.4, key=False) for i in range(n) for d_ in (-.62, .62)]
    fin(f)
@landm(235515075)
def l_dumrow(c):
    """the buff-brick row on Dumbarton Road: eight offices and shops with red-brown bands and little gables, then the club door and Sixty Ate"""
    b = c.b; W = c.w; BF, PKB, BN = (.375, .225, .138), (.345, .140, .092), (.105, .045, .026); BT = (.080, .062, .052); y = min(q[2] for q in b['seg']); A0, A1, T1 = -41.3, 36.6, 14.8; H_ = 7.0; f, y, lo = c.box4(A0, A1, 0., T1, H_, 'brick', BF, dens=(8, 6, 4, 6), y=y); F = f[0]; L = F.W; U = [('slc', 'g'), ('carers', ''), ('cars', ''), ('walters', 'g'), ('scanlon', ''), ('graham', ''), ('cpw', 'g'), ('morim', '')]; w = 6.23
    for q in f: q.zone(0, 0, q.W, lo + .62, 'brick', PKB); q.zone(0, lo + 3.18, q.W, lo + 3.52, 'brick', PKB); q.zone(0, lo + H_ - .95, q.W, lo + H_ - .55, 'brick', PKB)
    rf = pitched(c, f, lo + H_, 3.6, 'tile', BT, .55, 's', vcol=(.05, .04, .036), fasc=False); [q.box('trim', -.2, q.W + .2, lo + H_ - .52, lo + H_ - .28, .50, .64, (.04, .036, .034), .3, 'flrtu', dens=5) for q in (f[0], f[2])]; W.poly('trim', [F.P(0, lo + H_ - .32, .56), F.P(0, lo + H_ - .32, 0), F.P(L, lo + H_ - .32, 0), F.P(L, lo + H_ - .32, .56)], (.06, .05, .045), dirt=.3, dens=4, two=True); F.box('trim', -.4, L + .4, lo + H_ - .30, lo + H_ - .05, .30, .62, (.05, .042, .038), .3, 'flrtu', dens=5)
    def gablet(x, hw, rise):
        z = lo + H_ - .1; W.poly('brick', [F.P(x - hw, z, .04), F.P(x + hw, z, .04), F.P(x, z + rise, .04)], BF, dirt=.4, dens=7); bk = -(rise + .1) / 3.6 * (T1 / 2) - .5
        for s_ in (-1, 1): W.poly('tile', [F.P(x + s_ * (hw + .5), z - .22, .62), F.P(x, z + rise + .16, .62), F.P(x, z + rise + .16, bk), F.P(x + s_ * (hw + .5), z - .22, -.3)][::s_], BT, dirt=.3, dens=6, two=True); W.poly('trim', [F.P(x + s_ * (hw + .5), z - .42, .60), F.P(x, z + rise - .06, .60), F.P(x, z + rise + .16, .60), F.P(x + s_ * (hw + .5), z - .22, .60)][::-s_], (.05, .042, .038), dirt=.3, dens=6, two=True)
    def grid(x, v, ww, h, n, bars, ins='ioff', fr=BN, dep=.42, lit=.4, fill=None, door=None, lc=COOL): glaze(c, F, x, v, ww, h, n, ins, lit, fr, dep, lc=lc, span=min(n, 3), mul=.07, door=door); [F.box('trim', x + .03, x + ww - .03, v + h * j / bars - .03, v + h * j / bars + .03, -dep, -dep + .07, fr, .1, 'ftu', dens=6, occ=False) for j in range(1, bars)]; fill and F.box('trim', x + .06, x + ww - .06, v + .06, v + h - .5, -dep - .02, -dep + .015, fill, .1, 'f', dens=7)
    uw = lambda x, col=BN: [(glaze(c, F, x + d_ - .33, lo + 4.55, .66, 1.45, 1, 'ioff', .25, col, .16, mul=.06), [F.box('trim', x + d_ - .3, x + d_ + .3, lo + 4.55 + v, lo + 4.61 + v, -.16, -.10, col, .1, 'ftu', dens=6, occ=False) for v in (.47, .95)]) for d_ in (-1.15, 0, 1.15)]
    F.box('trim', L * 0 + .02, .12, 0, lo + H_, 0, .1, (.05, .045, .042), .3, 'flr', dens=5)
    for i, (n, g) in enumerate(U):
        u0 = i * w; x = u0 + w / 2; pipe(c, F, u0 + w - .06, lo, lo + H_ - .2); uw(x); g and gablet(x, 1.75, 1.05); gw = 4.1; g0 = x - gw / 2
        dr = 'l' if n in ('carers', 'scanlon', 'morim') else 'm' if n in ('slc', 'walters', 'cpw') else 'r'; fr = (.60, .60, .59) if n == 'walters' else (.12, .03, .02) if n == 'carers' else BN; dcol = dict(slc=(.03, .03, .032), carers=(.16, .03, .022), cars=(.03, .03, .032), walters=(.60, .60, .59)).get(n, (.045, .02, .014)); ds = dict(l=g0, m=x - .5, r=g0 + gw - 1.0)[dr]
        for a, e in dict(l=[(g0 + 1.0, g0 + gw)], r=[(g0, g0 + gw - 1.0)], m=[(g0, x - .5), (x + .5, g0 + gw)])[dr]: grid(a, lo + .75, e - a, 2.35, 3 if e - a > 2 else 2, 4 if n != 'walters' else 1, 'ibarber' if n == 'slc' else 'imkt' if n == 'walters' else 'ioff', fr, fill=(.60, .60, .58) if n in ('cars', 'graham', 'morim') and e - a > 2 else (.06, .14, .36) if n == 'carers' else None, lit=.6 if n in ('slc', 'walters') else .35)
        slabdoor(c, F, ds + .04, lo + .1, .92, 2.98, dcol, 1, .42, 1); F.box('brick', g0 - .02, g0 + gw + .02, 0, lo + .1, -.42, 0, PKB, .5, 't', dens=6)
        if n == 'cars': F.box('trim', x - .75, x + .75, lo + 3.62, lo + 4.12, 0, .07, (.05, .13, .42), .2, 'flrtu', dens=7); F.box('trim', x - .5, x + .5, lo + 3.80, lo + 3.94, .07, .075, (.6, .62, .64), 0, 'f', dens=7)
        elif n == 'carers': F.box('trim', g0, g0 + gw, lo + 2.62, lo + 3.12, -.3, -.22, (.035, .03, .03), .1, 'flrtu', dens=7); F.box('brick', x - 2.05, x + 2.05, lo + 3.45, lo + 4.05, 0, .06, PKB, .3, 'flrtu', dens=6)
        else: sw = dict(slc=5.0, walters=4.9, scanlon=4.3, graham=3.1, cpw=3.1, morim=3.1)[n]; sh = .92 if n in ('slc', 'walters') else .75; F.box('trim', x - sw / 2 - .05, x + sw / 2 + .05, lo + 3.40, lo + 3.45 + sh, 0, .13, tuple(SG3[n][5]), .2, 'flrtu', dens=7); sign3(c, F, n, x - sw / 2, lo + 3.42, sw, sh, .135, .5)
    # the club: a black barrel awning over its steps
    cu = 8 * w; x0, x1 = cu + .3, cu + 5.3; pts = [(1.0 * math.cos(t), math.sin(t)) for t in np.linspace(0, math.pi / 2, 7)]; BKK = (.028, .022, .020)
    for (d0, v0), (d1, v1) in zip(pts, pts[1:]): W.poly('trim', [F.P(x0, lo + 2.45 + v0 * 1.15, d0 * 3.2), F.P(x1, lo + 2.45 + v0 * 1.15, d0 * 3.2), F.P(x1, lo + 2.45 + v1 * 1.15, d1 * 3.2), F.P(x0, lo + 2.45 + v1 * 1.15, d1 * 3.2)], BKK, dirt=.3, dens=6, two=True); [W.poly('trim', [F.P(x_, lo + 2.45, 0), F.P(x_, lo + 2.45 + v0 * 1.15, d0 * 3.2), F.P(x_, lo + 2.45 + v1 * 1.15, d1 * 3.2)], BKK, dirt=.2, dens=6, two=True) for x_ in (x0, x1)]
    Q = Frame(W, F.P(x0, 0, 3.22)[[0, 2]], F.P(x1, 0, 3.22)[[0, 2]], F.P(0, 0, 0)[1], .01, 'trim', BKK); Q.box('trim', 0, x1 - x0, lo + 2.1, lo + 2.46, -.05, .02, BKK, .2, 'flrtub' if 0 else 'flrtu', dens=6); sign3(c, Q, 'tempest', 1.4, lo + 1.95 + .1, 2.2, .5, .03, .6); [W.cyl('trim', F.P(x_, 0, 3.1), F.P(x_, lo + 2.45, 3.1), .06 * S, .06 * S, BKK, 6, dens=5) for x_ in (x0 + .1, x1 - .1)]; slabdoor(c, F, cu + 2.0, lo + .1, 1.7, 2.3, (.02, .02, .022), 2, .5); [W.cyl('trim', F.P(x_, lo + v, .3), F.P(x_, lo + v, 3.1), .025 * S, .025 * S, BKK, 5, dens=5) for x_ in (x0 + .1, x1 - .1) for v in (.55, 1.0)]
    # Sixty Ate: three wide openings, a gable over the middle one, black screens round the tables outside
    b0 = cu + 5.6; bw = L - b0; xm = b0 + bw * .50; DK_ = (.028, .029, .032)
    for j, x in enumerate((b0 + bw * .17, xm, b0 + bw * .83)):
        F.zone(x - 1.95, lo + .4, x + 1.95, lo + 3.2, 'brick', PKB); grid(x - 1.8, lo + .55, 3.6, 2.55, 3, 3, 'ipub', DK_, .30, .6, lc=WRM); F.box('trim', x - 1.85, x + 1.85, lo + 2.75, lo + 3.12, -.1, .12, (.03, .031, .034), .2, 'flrtu', dens=6)
        [(glaze(c, F, x + d_ - .36, lo + 4.45, .72, 1.75, 1, 'inight', .25, (.10, .09, .08), .16, mul=.06), [F.box('trim', x + d_ - .33, x + d_ + .33, lo + 4.45 + v, lo + 4.51 + v, -.16, -.10, (.10, .09, .08), .1, 'ftu', dens=6, occ=False) for v in (.56, 1.14)]) for d_ in ((-1.05, 0, 1.05) if j == 1 else (-.58, .58))]
    gablet(xm, 2.3, 1.35); [pipe(c, F, x, lo, lo + H_ - .2) for x in (xm - 2.7, xm + 2.7, L - .15)]; F.box('trim', xm - 2.35, xm + 2.35, lo + 3.55, lo + 4.24, 0, .08, (.03, .032, .036), .2, 'flrtu', dens=7); sign3(c, F, 'sixty', xm - 2.3, lo + 3.57, 4.6, .65, .085, .6)
    for a, e, h in ((b0 + .3, b0 + bw * .36, 1.75), (b0 + bw * .66, L - .3, 1.0)):
        for p, q in (((a, 2.3), (e, 2.3)), ((a, .3), (a, 2.3)), ((e, .3), (e, 2.3))): z0, z1 = F.P(p[0], 0, p[1]), F.P(q[0], 0, q[1]); g0_ = F.P(0, lo + .02, 0)[1]; W.poly('trim', [(z0[0], g0_, z0[2]), (z1[0], g0_, z1[2]), (z1[0], g0_ + h * S, z1[2]), (z0[0], g0_ + h * S, z0[2])], DK_, dirt=.3, dens=7, two=True)
        T_ = Frame(W, F.P(a, 0, 2.32)[[0, 2]], F.P(e, 0, 2.32)[[0, 2]], F.P(0, 0, 0)[1], .01, 'trim', DK_); sign3(c, T_, 'sixty', (e - a) / 2 - 1.3, lo + h * .42, 2.6, .38, .02, .4); W.solids.append([[float(v[0]), float(v[2])] for v in (F.P(a, 0, 2.2), F.P(e, 0, 2.2), F.P(e, 0, 2.36), F.P(a, 0, 2.36))])
    nx = np.array([F.N[0], F.N[2]]); ux = np.array([F.U[0], F.U[2]]); o = np.array([F.O[0], F.O[2]]); [ptable(c, o + ux * x * S + nx * 1.35 * S, ux) for x in (xm - 1.3, xm + 1.3, b0 + bw * .78, b0 + bw * .92)]
    [window(c, q, (i + .5) * q.W / k - .6, lo + v, 1.2, 1.2, 'win2', 'kit') for q in f[1:] for k in (max(2, round(q.W / 4)),) for i in range(k) for v in (1.1, 4.4) if c.open(q, (i + .5) * q.W / k, lo + 1.5, 1.5)]; fin(f)
    g, _, l2 = c.box4(12.0, 28.0, -14.2, 0., 5.0, 'brick', BF, dens=(4, 4, 4, 4), y=y); [window(c, q, q.W * x, l2 + 1.2, 1.2, 1.1, 'win1', 'kit') for q in g[1:] for x in (.3, .65)]; fin(g); flat(c, g, l2 + 4.9, .3)
@landm(235515088)
def l_miller(c):
    """the low red-brick shops on Miller Street: brown window bands and slate-coloured roofs"""
    BR = (.30, .105, .066); a0, a1, t0, t1 = bbox(c); DB = (.07, .035, .025); f, y, lo = c.box4(a0, a1 - 9., t0 + .5, t1, 5.6, 'brick', BR); F = f[0]
    [q.box('trim', -.2, q.W + .2, lo + 5.3, lo + 5.6, 0, .35, (.06, .05, .05), .3, 'flrtu', dens=5) for q in f]
    for q in f:
        k = max(1, round(q.W / 4.6)); w = q.W / k
        for i in range(k):
            x = (i + .5) * w
            if c.open(q, x, lo + 1.2, 1.2): glaze(c, q, x - 1.4, lo + .7, 2.8, 1.9, 3, 'ioff', .4, DB, .2, lc=COOL, span=3) if i % 3 != 1 else (slabdoor(c, q, x - .5, lo + .1, 1.0, 2.4, DB, 1, .3, 1), glaze(c, q, x + .7, lo + .7, 1.2, 1.9, 1, 'ioff', .4, DB, .2)); window(c, q, x - .7, lo + 3.7, 1.4, 1.1, 'win2', 'kit', DB)
    F.box('trim', F.W * .5 - 2.6, F.W * .5 + 2.6, lo + 2.75, lo + 3.4, 0, .1, (.12, .05, .22), .2, 'flrtu', dens=6); fin(f); pitched(c, f, lo + 5.6, 2.2, 'slate', (.10, .095, .10), .3, 's')
    g, _, l2 = c.box4(a1 - 9., a1, t0 + .5, t1, 3.5, 'brick', BR, y=y); [glaze(c, q, (i + .5) * q.W / k - 1.0, l2 + .8, 2.0, 1.7, 2, 'ioff', .4, DB, .2, span=2) for q in g for k in (max(1, round(q.W / 3.6)),) for i in range(k) if c.open(q, (i + .5) * q.W / k, l2 + 1.2, 1.)]; [q.box('trim', -.2, q.W + .2, l2 + 3.2, l2 + 3.5, 0, .3, (.06, .05, .05), .3, 'flrtu', dens=5) for q in g]; fin(g); flat(c, g, l2 + 3.5, .15)

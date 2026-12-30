# ================================================= the retail parks, supermarkets and drive-throughs, from looking at them (exec'd after cbhall.py)
SG4 = _json3.load(open(TMP + 'signs4.json'))
def sign4(c, F, n, u, v, w, h, d=.06, lit=.42):
    a = SG4[n]; r = a[4]; sw = min(w, h * r); sh = sw / r; x, y = u + (w - sw) / 2, v + (h - sh) / 2; k = (lit,) * 3 if NIGHT else (0, 0, 0); F.q('sign4', x, y, x + sw, y + sh, d, k, 0, uv=[(a[0], a[1]), (a[2], a[1]), (a[2], a[3]), (a[0], a[3])], dens=8)
def panel4(c, F, n, u, v, w, h, d0, d1, lit=.55):
    """a sign box standing between d0 and d1 out from the wall"""
    F.box('trim', u, u + w, v, v + h, d0, d1, tuple(SG4[n][5]), .15, 'flrtu', dens=6); sign4(c, F, n, u, v, w, h, d1 + .015, lit)
def corrug(F, u0, u1, v0, v1, col, st=.42):
    """profiled sheeting laid level: a rib every so often"""
    F.zone(u0, v0, u1, v1, 'plain', col); n = max(2, int((v1 - v0) / st)); [F.box('trim', u0, u1, v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + .5) / n, 0, .045, tuple(x * 1.06 for x in col), .25, 'ftu', dens=4, occ=False) for i in range(n)]
def hoops(c, F, u0, u1, d=.75, st=3.4, skip=()):
    """white tube rails that keep the trolleys off the wall"""
    W = c.w; u = u0; WT_ = (.55, .55, .54); g = F.lo
    while u + st * .8 < u1:
        a, b = u, u + st * .86; u += st
        if any(a < q[1] and b > q[0] for q in skip) or not c.open(F, (a + b) / 2, g + .5, 1.): continue
        [W.cyl('trim', F.P(x, g - .15, d), F.P(x, g + .52, d), .035 * S, .035 * S, WT_, 5, dens=4) for x in (a, b)]; W.cyl('trim', F.P(a, g + .52, d), F.P(b, g + .52, d), .035 * S, .035 * S, WT_, 5, dens=4)
def gull(c, F, u, w, v, d0, d1, sag=.55, col=(.20, .21, .225)):
    """a thin roof that lifts at its two ends like a gull's wing"""
    W = c.w; n = 8; pt = [(u - w / 2 + w * i / n, v + sag * (abs(2 * i / n - 1) ** 1.5) * 0 + sag * (1 - (2 * i / n - 1) ** 2) * .55) for i in range(n + 1)]
    for (a, va), (b, vb) in zip(pt, pt[1:]):
        W.poly('trim', [F.P(a, va + .10, d1), F.P(b, vb + .10, d1), F.P(b, vb + .10, d0), F.P(a, va + .10, d0)], col, dirt=.3, dens=5); W.poly('trim', [F.P(a, va, d0), F.P(b, vb, d0), F.P(b, vb, d1), F.P(a, va, d1)], tuple(1.5 * x for x in col), dirt=.3, dens=5); [W.poly('trim', [F.P(a, va, d), F.P(b, vb, d), F.P(b, vb + .10, d), F.P(a, va + .10, d)][::s], (.42, .43, .44), dirt=.2, dens=5, two=True) for d, s in ((d1, 1), (d0, -1))]
    [W.poly('trim', [F.P(x, y_, d0), F.P(x, y_, d1), F.P(x, y_ + .1, d1), F.P(x, y_ + .1, d0)], (.42, .43, .44), dens=5, two=True) for x, y_ in (pt[0], pt[-1])]
def portal(c, F, u, sg, H, w=6.6, flatc=False, ins='imkt', gl=(.05, .053, .058), wall=(.095, .099, .107)):
    """a way in: leaning white posts carry a curved roof above the parapet, the name hangs between them, a glass canopy and a glazed front below"""
    W = c.w; lo = F.lo; WP = (.58, .59, .59); F.zone(u - w / 2 - 1.5, lo, u + w / 2 + 1.5, lo + H, 'plain', wall); [F.box('trim', x - .015, x + .015, lo + .8, lo + H, 0, .02, tuple(.6 * q for q in wall), 0, 'f', dens=4, occ=False) for x in np.arange(u - w / 2 - 1.5, u + w / 2 + 1.6, 1.6)]; [F.box('trim', u - w / 2 - 1.5, u + w / 2 + 1.5, lo + v, lo + v + .03, 0, .02, tuple(.6 * q for q in wall), 0, 'f', dens=4, occ=False) for v in np.arange(1.9, H, 1.1)]
    glaze(c, F, u - w / 2 + .3, lo + .08, w - .6, 2.75, 6, ins, .75, gl, .5, door=2, lc=COOL, span=3); top = lo + H
    for s_ in (-1, 1):
        x = u + s_ * (w / 2 + .15); W.cyl('trim', F.P(x + s_ * .45, lo - .1, 2.7), F.P(x, top + 1.55, 2.0), .13 * S, .11 * S, WP, 9, dens=6); W.solids.append([[float(v[0]), float(v[2])] for v in (F.P(x + s_ * .45 - .16, 0, 2.5), F.P(x + s_ * .45 + .16, 0, 2.5), F.P(x + s_ * .45 + .16, 0, 2.85), F.P(x + s_ * .45 - .16, 0, 2.85))])
        [W.cyl('trim', F.P(x + s_ * .2, lo + v, 2.2), F.P(x + s_ * .2, lo + v2, 0), .04 * S, .04 * S, WP, 5, dens=5) for v, v2 in ((3.25, 3.9), (H - .7, H - .7))]
    if flatc: F.box('trim', u - w / 2 - 2.0, u + w / 2 + 2.0, top + 1.35, top + 1.55, -2.2, 3.2, (.44, .45, .46), .3, 'flrtu', dens=5); W.poly('trim', [F.P(u + w / 2 + 2, top + 1.35, -2.2), F.P(u - w / 2 - 2, top + 1.35, -2.2), F.P(u - w / 2 - 2, top + 1.55, -2.2), F.P(u + w / 2 + 2, top + 1.55, -2.2)], (.44, .45, .46), dens=4)
    else: gull(c, F, u, w + 3.6, top + 1.35, -1.2, 3.1)
    panel4(c, F, sg, u - w / 2 + .1, lo + H - 3.0, w - .2, 2.5, 1.75, 2.0); F.box('trim', u - w / 2 - .7, u + w / 2 + .7, lo + 3.12, lo + 3.20, 0, 2.6, (.34, .40, .37), .1, 'flrtu', dens=6); F.box('trim', u - w / 2 - .7, u + w / 2 + .7, lo + 3.04, lo + 3.12, 2.5, 2.6, WP, .1, 'flrtu', dens=5); NIGHT and W.pts.append((F.P(u, lo + 3.0, 1.6), (.95, .97, 1.), 1.6))
def shed(c, f, H, lo, col, back=None, cope=(.36, .37, .38)):
    """what all these big boxes share: a parapet, a flat roof with some plant on it, doors and shutters at the back"""
    flat(c, f, lo + H - .42, .45, cope)
def backs(c, q, lo, H):
    k = max(1, int(q.W / 17))
    for i in range(k):
        x = (i + .5) * q.W / k
        if c.open(q, x, lo + 1.2, 2.): shutterb(c, q, x - 1.8, lo + .05, 3.6, 3.6, (.34, .35, .36)) if i % 2 == 0 else slabdoor(c, q, x - .5, lo + .05, 1.0, 2.2, (.10, .13, .15), 1, .06, enter=False)
@landm(176988853)
def l_rpark(c):
    """Clyde Retail Park: dark grey boxes with stretches of silver sheeting, each shop behind its own leaning white posts"""
    y = min(q[2] for q in c.b['seg']); DG, SV = (.078, .082, .090), (.235, .243, .252); d = c.b['d']; fr = (-d[0], -d[1])
    for (a0, a1, t0, t1), H, U in (((79.4, 114.4, -15.0, 27.5), 6.9, [('archers', 104.5), ('salvat', 88.6)]), ((53.0, 79.4, -26.0, 27.5), 8.9, [('tkmaxx', 65.5)]), ((-37.7, 53.0, -28.0, 15.0), 7.1, [('dreams', 23.5), (None, 6.5), ('sportsd', -7.5), ('foodw', -27.6), (None, 42.)]), ((-114.6, -37.7, -28.6, 20.), 8.9, [('matalan', -88.), (None, -58.)])):
        f, _, lo = c.box4(a0, a1, t0, t1, H, 'plain', DG, dens=(4, 4, 10, 4), y=y); F = nearface(f, fr); u_ = lambda a: (np.array(c.pt(a, t0)) - F.O[[0, 2]]) @ F.U[[0, 2]] / S; E = [(n, float(u_(a))) for n, a in U]; [q.zone(0, 0, q.W, lo + .75, 'brick', (.075, .072, .074)) for q in f]
        sk = [(x - 4.9, x + 4.9) for n, x in E if n]; [(portal(c, F, x, n, H) if n else corrug(F, x - 6.5, x + 6.5, lo + .8, lo + H - .1, SV)) for n, x in E]; xs = sorted([0.] + [v for q in sk for v in q] + [F.W])
        for a, b in zip(xs[::2], xs[1::2]):
            if b - a > 5.5 and not any(n is None and a - 1 < x < b + 1 for n, x in E): corrug(F, a + 1.2, b - 1.2, lo + .8, lo + H - .1, SV)
        hoops(c, F, .6, F.W - .4, skip=sk); [(corrug(q, .3, q.W - .3, lo + .8, lo + H - .1, SV), backs(c, q, lo, H)) for q in f if q is not F and q.W > 5]; fin(f); shed(c, f, H, lo, DG)
@landm(119476864)
def l_aldirow(c):
    """the row off Livingstone Street: pale brick between dark piers under silver panels, flat roofs on white legs at each way in, and Aldi's long glass canopy"""
    y = min(q[2] for q in c.b['seg']); BB, DP, SP_ = (.52, .43, .30), (.060, .060, .066), (.44, .45, .46); W = c.w
    for (a0, a1, t0, t1), H, al in (((-82.1, 36.8, -17., 17.5), 5.9, 0), ((36.8, 82.2, -8., 26.2), 7.0, 1), ((-33.5, 37.8, -26., -17.), 5.2, 2)):
        f, _, lo = c.box4(a0, a1, t0, t1, H, 'plain', SP_, dens=(6, 5, 4, 5), y=y); F = f[0]; vb = 3.35
        for q in f:
            q.zone(0, 0, q.W, lo + vb, 'brick', BB); k = max(1, round(q.W / 5.6)); w = q.W / k; [q.zone(max(0, i * w - .55), 0, min(q.W, i * w + .55), lo + vb, 'brick', DP) for i in range(k + 1)]; [q.box('trim', x - .02, x + .02, lo + vb, lo + H, 0, .03, (.28, .29, .30), .1, 'f', dens=4, occ=False) for x in np.arange(0, q.W, 5.6)]; q.box('trim', -.05, q.W + .05, lo + vb, lo + vb + .12, 0, .10, (.30, .31, .32), .2, 'flrtu', dens=5); q.box('trim', -.1, q.W + .1, lo + H - .12, lo + H + .05, 0, .12, (.50, .51, .52), .2, 'flrtu', dens=4)
        if al == 0:
            u_ = lambda a: a - a0; [portal(c, F, u_(a), n, H, 6.4, True, 'imkt' if n != 'club3k' else 'inight', wall=(.10, .105, .115)) for n, a in (('barnard', -71.), ('smyths', -36.6), ('smyths', -18.6), ('club3k', 10.7))]; [(F.box('trim', u_(a) - 2.8, u_(a) + 2.8, lo + 3.95, lo + 4.95, 0, .10, tuple(SG4['bingo'][5]), .2, 'flrtu', dens=6), sign4(c, F, 'bingo', u_(a) - 2.75, lo + 3.97, 5.5, .96, .115)) for a in (-4., 27.)]
            [slabdoor(c, F, u_(a), lo + .05, 1.6, 2.2, (.03, .06, .28), 2, .08, enter=False) for a in (19.5, 31.)]; [sign4(c, F, 'postr2' if i % 2 else 'postr1', u_(a), lo + 1.0, 1.5, .85, .03, .1) for i, a in enumerate((-30.5, -25.2, -12.0, -8.6, -54., -48.4))]
        if al == 1:
            [F.zone(0, 0, F.W, lo + vb, 'brick', DP)]; w = F.W / 8
            for i in range(8):
                if i in (3, 4): glaze(c, F, i * w + .3, lo + .08, w - .6, 3.1, 4, 'imkt', .8, (.03, .032, .036), .3, door=1, lc=COOL, span=2)
                else: glaze(c, F, i * w + .5, lo + 2.35, w - 1.0, .85, 4, 'imkt', .6, (.03, .032, .036), .15, lc=COOL, span=2); F.zone(i * w + .5, lo + .5, (i + 1) * w - .5, lo + 2.2, 'brick', BB); i % 3 == 1 and sign4(c, F, 'postr1' if i < 4 else 'postr2', i * w + .9, lo + .65, w - 1.8, 1.45, .03, .15)
            F.box('trim', 1.5, F.W - 1.0, lo + 3.35, lo + 4.05, 0, 3.0, (.085, .09, .098), .2, 'flrtu', dens=5); F.box('trim', F.W * .56, F.W * .56 + 3.3, lo + 4.05, lo + 7.7, .3, .5, tuple(SG4['aldi'][5]), .1, 'flrt', dens=6); sign4(c, F, 'aldi', F.W * .56 + .05, lo + 4.1, 3.2, 3.55, .515, .7); hoops(c, F, 2., F.W * .36, .9)
            [W.cyl('trim', F.P(x, lo, 3.9), F.P(x, lo + 1.05, 3.9), .07 * S, .07 * S, (.42, .43, .44), 7, dens=5) for x in np.arange(2, F.W, 2.6)]
        hoops(c, F, .6, F.W - .4, skip=[(a - a0 - 4.6, a - a0 + 4.6) for a in (-71., -36.6, -18.6, 10.7)]) if al == 0 else None; [backs(c, q, lo, H) for q in f if q is not F and al != 1]; fin(f); shed(c, f, H, lo, SP_)
@landm(190304121)
def l_bandm(c):
    """B&M: brown brick piers with teal panels over them and a deep pale eave, the name on a box that stands forward"""
    y = min(q[2] for q in c.b['seg']); BRN, TEA, EV = (.25, .155, .100), (.055, .125, .165), (.42, .43, .43)
    for (a0, a1, t0, t1), H, m in (((-33., 33., -22.3, 15.), 5.9, 0), ((1.9, 27.6, 15., 22.), 6.6, 1)):
        f, _, lo = c.box4(a0, a1, t0, t1, H, 'plain', TEA, dens=(6, 5, 4, 5), y=y); F = f[0]
        for q in f:
            q.zone(0, 0, q.W, lo + 2.9, 'brick', BRN); k = max(1, round(q.W / 5.4)); w = q.W / k; [q.box('brick', max(0, i * w - .4), min(q.W, i * w + .4), 0, lo + H - .7, 0, .22, BRN, .4, 'flr', dens=6) for i in range(k + 1)]; q.box('trim', -.6, q.W + .6, lo + H - .7, lo + H, 0, .8, EV, .3, 'flrtu', dens=5); q.box('trim', 0, q.W, lo + 2.9, lo + 3.05, 0, .1, (.10, .16, .19), .2, 'ftu', dens=5)
        if m: glaze(c, F, 5., lo + .08, F.W - 10., 2.8, 10, 'imkt', .75, (.05, .053, .058), .35, door=4, lc=COOL, span=3); panel4(c, F, 'bandm', F.W / 2 - 3.6, lo + 3.3, 7.2, 2.25, .1, .9); F.box('trim', 3.4, F.W - 3.4, lo + 2.95, lo + 3.15, 0, 2.2, (.09, .095, .10), .2, 'flrtu', dens=5)
        else: [sign4(c, F, 'postr2' if i % 2 else 'postr1', x, lo + .8, 3.2, 1.75, .03, .15) for i, x in enumerate((3., 14., 24.5, 63 - 1.)) if x < F.W - 4]; hoops(c, F, .8, 32, .7)
        [backs(c, q, lo, H) for q in f if q is not F and not m]; fin(f); shed(c, f, H, lo, TEA)
@landm(176989009)
def l_goout(c):
    """GO Outdoors: a long box in bright blue sheeting"""
    y = min(q[2] for q in c.b['seg']); BL_ = (.022, .085, .245); H = 6.2; a0, a1, t0, t1 = bbox(c); f, _, lo = c.box4(a0, a1, t0, t1, H, 'plain', BL_, dens=(6, 5, 4, 5), y=y); F = f[0]; L = F.W
    for q in f: q.zone(0, 0, q.W, lo + .55, 'brick', (.13, .11, .10)); corrug(q, 0, q.W, lo + .55, lo + H - .05, BL_, .5)
    e0, e1 = L * .70, L * .92; F.zone(e0, 0, e1, lo + 3.1, 'brick', (.17, .15, .135)); F.box('trim', e0, e1, lo + 3.1, lo + 3.7, 0, .7, (.03, .11, .30), .2, 'flrtu', dens=5); glaze(c, F, e0 + 4.5, lo + .08, 7., 2.8, 6, 'imkt', .7, (.03, .06, .18), .3, door=2, lc=COOL, span=3); panel4(c, F, 'goout', L * .46, lo + 2.9, 7.2, 2.6, .05, .25); [(F.box('trim', x, x + 3.0, lo + 2.35, lo + 2.5, 1., 3.2, (.02, .07, .25), .2, 'flrtu', dens=5), [c.w.cyl('trim', F.P(q, lo - .1, z), F.P(q, lo + 2.35, z), .05 * S, .05 * S, (.02, .07, .25), 6, dens=5) for q in (x + .1, x + 2.9) for z in (1.1, 3.1)]) for x in (e1 + .6,)]
    [backs(c, q, lo, H) for q in f if q is not F]; hoops(c, F, 1., L * .44, .7); fin(f); shed(c, f, H, lo, BL_)
@landm(853036243)
def l_lidl(c):
    """Lidl at Yoker: white walls, a grey band round the top, a glass corner and big posters"""
    y = min(q[2] for q in c.b['seg']); WH, GB = (.64, .64, .625), (.27, .28, .295)
    for (a0, a1, t0, t1), H, m in (((-39.4, 18.1, -17.9, 13.4), 5.5, 0), ((18.1, 39.4, -17.9, 17.9), 6.1, 1)):
        f, _, lo = c.box4(a0, a1, t0, t1, H, 'harl', WH, dens=(6, 5, 4, 5), y=y); F = f[0]
        for q in f: q.zone(0, lo + H - 2.0, q.W, lo + H, 'plain', GB); [q.box('trim', x - .02, x + .02, lo + H - 2., lo + H, 0, .03, (.18, .19, .20), .1, 'f', dens=4, occ=False) for x in np.arange(0, q.W, 6.)]; q.zone(0, 0, q.W, lo + .4, 'plain', (.22, .22, .225)); q.box('trim', -.05, q.W + .05, lo + H - .1, lo + H + .06, 0, .10, (.18, .19, .20), .2, 'flrtu', dens=4)
        if m: [glaze(c, q, .5, lo + .08, min(q.W - 1, 12.), 3.5, 7, 'imkt', .8, (.10, .105, .115), .2, door=2 if q is F else None, lc=COOL, span=3) for q in (F,)]; F.box('trim', 0, F.W, lo + 3.6, lo + 3.95, 0, 2.4, GB, .2, 'flrtu', dens=5); panel4(c, F, 'lidl', F.W * .72, lo + 3.0, 2.8, 2.8, .05, .3)
        else: [sign4(c, F, 'postr2' if i % 2 else 'postr1', x, lo + .8, 4.0, 2.2, .04, .15) for i, x in enumerate(np.arange(5, F.W - 6, 11.5))]; hoops(c, F, 2., F.W - 2, .7)
        [backs(c, q, lo, H) for q in f if q is not F and not m]; fin(f); shed(c, f, H, lo, WH)
    q = c.pt(30., 27.); z = np.array(q); y1 = hgt.h1(*z) + KH; at = lambda v: (z[0], y1 + v * S, z[1]); c.w.cyl('trim', at(-.1), at(5.2), .13 * S, .12 * S, (.30, .31, .32), 9, dens=6); [(lambda G: (G.box('trim', 0, 2.3, 5.2, 7.5, -.14, .14, tuple(SG4['lidl'][5]), .2, 'flrtu', dens=6), sign4(c, G, 'lidl', .02, 5.22, 2.26, 2.26, .155, .7)))(Frame(c.w, z - c.U * s_ * 1.15 * S, z + c.U * s_ * 1.15 * S, y1, .01, 'trim', tuple(SG4['lidl'][5]))) for s_ in (-1, 1)]
@landm(116588408)
def l_bqrow(c):
    """the park up by Great Western Road: B&Q's big orange-fronted shed and the row beside it"""
    y = min(q[2] for q in c.b['seg']); LG, DG = (.40, .41, .415), (.12, .125, .135)
    for (a0, a1, t0, t1), H, U in (((-125.8, 6.8, -34.8, 50.6), 8.4, [('bandq', -60.)]), ((6.8, 175.9, -36., 12.6), 7.4, [('currys', 27.7), ('scs', 57.), ('wren', 78.), ('bensons', 97.), ('tapi', 117.), ('bandm', 158.)]), ((-175.9, -125.8, 2.8, 22.8), 5., [])):
        f, _, lo = c.box4(a0, a1, t0, t1, H, 'plain', LG, dens=(5, 4, 4, 4), y=y); F = f[0]; [(q.zone(0, 0, q.W, lo + 1.1, 'brick', (.28, .16, .11)), corrug(q, 0, q.W, lo + 1.1, lo + H - .05, LG, .55)) for q in f]
        for n, a in U:
            x = a - a0
            if n == 'bandq': F.zone(x - 13, 0, x + 13, lo + H, 'plain', (.50, .17, .035)); glaze(c, F, x - 6, lo + .08, 12., 3.2, 10, 'imkt', .8, (.05, .053, .058), .4, door=4, lc=COOL, span=3); F.box('trim', x - 8, x + 8, lo + 3.4, lo + 3.8, 0, 3.4, (.46, .47, .47), .2, 'flrtu', dens=5); panel4(c, F, n, x - 3.4, lo + 4.4, 6.8, 3.4, .05, .3)
            else: portal(c, F, x, n, H, 6.4)
        [backs(c, q, lo, H) for q in f if q is not F and q.W > 12]; hoops(c, F, 1., F.W - 1, .7, skip=[(a - a0 - 8, a - a0 + 8) for n, a in U]) if U else None; fin(f); shed(c, f, H, lo, LG)
def drive(c, sg, wall, band_, H=4.4, mat='plain', wood=None, tower=None, sgw=4.6, sgh=.95, front=None, ins='icafe'):
    """a drive-through: a flat-roofed box with a deep coloured band, glass on the sides that face the cars, and a taller piece for the name"""
    y = min(q[2] for q in c.b['seg']); a0, a1, t0, t1 = bbox(c); f, _, lo = c.box4(a0, a1, t0, t1, H, mat, wall, dens=(7, 6, 5, 6), y=y); F = f[0]; DK_ = (.045, .047, .052)
    for i, q in enumerate(f):
        q.zone(0, 0, q.W, lo + .5, 'plain', tuple(.6 * x for x in wall)); q.box('trim', -.35, q.W + .35, lo + H - .75, lo + H, 0, .5, band_, .2, 'flrtu', dens=6)
        if wood: n = int(q.W / .30); [q.box('trim', j * .30 + .02, j * .30 + .20, lo + .5, lo + H - .75, 0, .06, V(wood, c.r, .12), .3, 'flr', dens=6, occ=False) for j in range(n) if i in (1, 3) or j * .3 > q.W * .62]
        if i in (0, 1, 3): w = q.W * (.56 if i == 0 else .4); glaze(c, q, 1., lo + .5 if i else lo + .1, w, 2.5 if i else 2.9, max(3, round(w / 1.5)), ins, .7, DK_, .15, door=1 if i == 0 else None, lc=WRM, span=3)
        else: glaze(c, q, q.W * .3, lo + 1.1, 1.6, 1.2, 2, ins, .7, DK_, .1, lc=WRM, span=2); q.box('trim', q.W * .3 - .3, q.W * .3 + 1.9, lo + 2.6, lo + 2.75, 0, 1.0, band_, .2, 'flrtu', dens=6)
    if tower: tx = F.W * .78; T_ = proj(c, F, tx - 1.9, tx + 1.9, lo + H + 1.5, .45, 'plain', tower); T_.finish(); F.box('plain', tx - 1.9, tx + 1.9, lo + H, lo + H + 1.5, -1.6, .45, tower, .2, 'lrt', dens=5); c.w.poly('plain', [F.P(tx + 1.9, lo + H, -1.6), F.P(tx - 1.9, lo + H, -1.6), F.P(tx - 1.9, lo + H + 1.5, -1.6), F.P(tx + 1.9, lo + H + 1.5, -1.6)], tower, dens=4); sw = min(3.6, sgw); sign4(c, T_, sg, 1.9 - sw / 2, lo + H - .1, sw, sgh, .03, .7)
    F.box('trim', F.W * .28 - sgw / 2, F.W * .28 + sgw / 2, lo + H - .1, lo + H - .1 + sgh, .42, .56, tuple(SG4[sg][5]), .1, 'flrtu', dens=6); sign4(c, F, sg, F.W * .28 - sgw / 2, lo + H - .1, sgw, sgh, .575, .7); fin(f); flat(c, f, lo + H - .28, .3, band_)
@landm(727464624)
def l_mcd(c): drive(c, 'mcd', (.16, .165, .165), (.085, .088, .085), 4.3, wood=(.26, .155, .075), tower=(.07, .12, .075))
@landm(206121328)
def l_starb(c): drive(c, 'starb', (.40, .33, .24), (.045, .05, .05), 4.6, 'brick', wood=(.22, .13, .07), tower=(.04, .042, .045))
@landm(598305844)
def l_starb2(c): drive(c, 'starb', (.34, .30, .25), (.045, .05, .05), 4.6, wood=(.22, .13, .07), tower=(.04, .042, .045), sgw=4.0)
@landm(598306572)
def l_kfc(c): drive(c, 'kfc', (.50, .49, .47), (.36, .02, .03), 4.4, wood=(.24, .14, .07), tower=(.36, .02, .03), sgw=2.6, sgh=1.3)
@landm(676145621)
def l_bk(c): drive(c, 'burgerk', (.32, .19, .12), (.05, .05, .05), 4.2, 'brick', tower=(.42, .10, .04), sgw=4.2)
@landm(1076537605)
def l_greggs(c): drive(c, 'greggs', (.30, .31, .32), (.02, .06, .24), 4.4, tower=(.02, .06, .24), sgw=3.8, sgh=.85)
@landm(229203293)
def l_dcoop(c):
    """the Co-op and post office at Dalmuir: buff brick, a blue board, bay windows of glass"""
    y = min(q[2] for q in c.b['seg']); BB = (.40, .275, .175); f, _, lo = c.box4(-25.6, 33.8, -12.4, 6., 5.4, 'brick', BB, dens=(7, 5, 4, 5), y=y); F = f[0]; L = F.W; [q.zone(0, 0, q.W, lo + .5, 'brick', (.22, .10, .07)) for q in f]
    g, _, _ = c.box4(-25.6, 11.0, 6., 12.8, 4.6, 'brick', BB, dens=(8, 5, 4, 5), y=y); G = g[0]; [q.zone(0, 0, q.W, lo + .5, 'brick', (.22, .10, .07)) for q in g]; w = G.W; glaze(c, G, w * .30, lo + .35, w * .62, 2.6, 9, 'imkt', .75, (.05, .055, .06), .15, door=2, lc=COOL, span=3); G.box('trim', w * .27, w * .95, lo + 3.05, lo + 4.2, 0, .25, tuple(SG4['coopfd'][5]), .2, 'flrtu', dens=6); sign4(c, G, 'coopfd', w * .45, lo + 3.1, 6.2, 1.05, .265, .6); glaze(c, G, 1.2, lo + .6, w * .2, 2.1, 3, 'ioff', .5, (.05, .055, .06), .15, lc=COOL, span=3); G.box('trim', .9, w * .24, lo + 3.05, lo + 3.95, 0, .2, tuple(SG4['postof'][5]), .2, 'flrtu', dens=6); sign4(c, G, 'postof', .95, lo + 3.08, w * .24 - .95, .84, .215, .5); hoops(c, G, w * .55, w, .7)
    fin(g); flat(c, g, lo + 4.6 - .32, .35, (.10, .105, .11)); [backs(c, q, lo, 5.4) for q in f[1:]]; [window(c, F, x, lo + 1.2, 1.4, 1.4, 'win2', 'kit') for x in np.arange(L * .66, L - 2, 4.)]; fin(f); pitched(c, f, lo + 5.4, 3.0, 'tile', (.12, .085, .065), .4, 's')
# ------------------------------------------------- more shops and corners
_sign3 = sign3; _S3K = set(SG3); SG3.update({k: v for k, v in SG4.items() if k not in _S3K})
def sign3(c, F, n, u, v, w, h, d=.06, lit=.42): _sign3(c, F, n, u, v, w, h, d, lit) if n in _S3K else sign4(c, F, n, u, v, w, h, d + .02, lit)
TNU[1312813295] = [(5.8, 'cmf', dict(ins='iclass', lit=.5, fr=(.42, .33, .03), sc=(.42, .33, .03), stall=.6, door='')), (4.6, 'usan', dict(ins='ibarber', fr=(.03, .03, .033), sc=(.03, .03, .033), door='l')), (3.4, 'soho', dict(shut='all', sh=(.045, .046, .05)))]
TNU[1312813296] = [(6.4, 'bargs', dict(ins='imkt', lit=.6, fr=(.03, .03, .033), sc=(.03, .03, .033), door='m')), (3.2, 'g14b', dict(ins='ibarber', lit=.5, fr=(.035, .036, .04))), (3.2, 'kane', dict(ins='ibarber', lit=.5, fr=(.10, .05, .09)))]
TNU[235517781] = [(8., 'rollsh', dict(ins='icafe', lit=.6, lc=WRM, fr=(.62, .62, .61), sc=(.62, .62, .61), door='m', face=('plain', (.62, .62, .61)))), (4., '=', {}), (4., '=', {}), (4., '=', {}), (4., '=', {})]
def drumc(c, p, v0, v1, r, col, cone=2.6, wins=(), nw=5, face=(1, 0)):
    """a round corner turret on a tenement: p = the corner (metres), glass set round it, a slated cone on top"""
    W = c.w; q = c.pt(*p) if len(p) == 2 else p; y = min(z[2] for z in c.b['seg']); at = lambda v, a=0, rr=0.: (q[0] + math.cos(a) * rr * S, y + v * S, q[1] + math.sin(a) * rr * S); dk = tuple(min(.6, 1.08 * x) for x in col); W.cyl('ashlar', at(v0), at(v1), r * S, r * S, col, 18, dirt=.35, dens=8); W.cyl('ashlar', at(v0 - 1.1), at(v0), r * .35 * S, r * S, tuple(.8 * x for x in col), 16, dirt=.5, dens=6); [W.cyl('ashlar', at(a), at(b), (r + .10) * S, (r + .14) * S, dk, 18, dirt=.4, dens=6) for a, b in ((v0, v0 + .22), (v1 - .3, v1 + .05))]
    W.cyl('slate', at(v1 + .04), at(v1 + cone), (r + .22) * S, .05 * S, (.085, .085, .092), 18, dirt=.3, dens=6); W.cyl('trim', at(v1 + cone - .1), at(v1 + cone + .7), .05 * S, .015 * S, (.05, .05, .055), 6, dens=4); b0 = math.atan2(face[1], face[0])
    for v, h in wins:
        for k in range(nw):
            a = b0 + (k - (nw - 1) / 2) * .62; n = np.array([math.cos(a), math.sin(a)]); u = np.array([-n[1], n[0]]); w = r * .40; o = np.array(q) + n * (r * 1.0) * S; G = Frame(c.w, o + u * w * S, o - u * w * S, y, .01, 'trim', UP); G = G if G.N[0] * n[0] + G.N[2] * n[1] > 0 else Frame(c.w, o - u * w * S, o + u * w * S, y, .01, 'trim', UP); G.box('trim', 0, 2 * w, v, v + h, -.2, .03, UP, .2, 'flrtu', dens=6); [G.box('glass' if 'glass' in MATS_ else 'plain', .07, 2 * w - .07, e, f_, 0, .045, (.05, .06, .075) if not NIGHT else (.10, .075, .04), .05, 'f', dens=6) for e, f_ in ((v + .07, v + h * .5 - .03), (v + h * .5 + .03, v + h - .07))]
_kct = k_ctene
def k_ctene(c, a0, a1, t0, t1, m):
    _kct(c, a0, a1, t0, t1, m); i = c.b['id']
    if m and i == 235517781: drumc(c, (a0 + .5, t1 - .4), 4.2, 11.9, 1.55, V((.40, .185, .11), c.r, .02), 3.0, ((4.9, 2.1), (8.2, 2.1)), 4, tuple(c.b['d'] * .75 - c.U * .75))
def lancet(c, F, u, v, w, h, cs, stone, brick, spring=.52):
    """a big pointed church window: brick, then stone, then leaded glass"""
    W = c.w; R = w * 1.02
    def pts(k):
        hw = w / 2 + k; vs = v + h * spring; r = hw * 1.9; o = r - hw; t1 = math.acos(o / r); A = [(u + hw - r + r * math.cos(t), vs + r * math.sin(t)) for t in np.linspace(0, t1, 8)]; B = [(2 * u - x, y) for x, y in A[::-1]]; return [(u - hw, v - k * .6), (u + hw, v - k * .6)] + A + B[1:]
    for k, d, col, m in ((.55, .05, brick, 'brick'), (.26, .08, stone, 'ashlar'), (0, .095, (.045, .055, .065) if not NIGHT else (.16, .11, .05), 'plain')):
        q = pts(k); [W.poly(m, [F.P(u, v + h * .3, d), F.P(*a, d), F.P(*b, d)], col, dirt=.3, dens=8) for a, b in zip(q, q[1:] + q[:1])]; k and [W.poly(m, [F.P(*a, d), F.P(*a, 0), F.P(*b, 0), F.P(*b, d)], col, dirt=.4, dens=5, two=True) for a, b in zip(q, q[1:] + q[:1])]
    top = max(y for x, y in pts(0)); vs = v + h * spring; [F.box('ashlar', u + x - .06, u + x + .06, v, vs + h * .22, .09, .17, stone, .3, 'flr', dens=7) for x in (-w / 6, w / 6)]; [F.box('ashlar', u - w / 2, u + w / 2, y, y + .14, .09, .17, stone, .3, 'ftu', dens=7) for y in (vs - .05,)]
    [F.box('trim', u - w / 2 + .03, u + w / 2 - .03, v + (vs - v) * j / 5, v + (vs - v) * j / 5 + .03, .09, .12, (.03, .03, .033), 0, 'f', dens=5, occ=False) for j in range(1, 5)]
    for s_ in (-1, 1):
        for x0, x1 in ((w / 6 * s_, -w / 6 * s_), (w / 6 * s_, w * .40 * s_)): W.cyl('ashlar', F.P(u + x0, vs + h * .02, .12), F.P(u + (x0 + x1) / 2 + s_ * .1, vs + h * .30, .12), .05 * S, .05 * S, stone, 5, dens=5)
@landm(508162220)
def l_bbqh(c):
    """the BBQ Hut on Kilbowie Road: an old church hall in blue-grey harl with a great pointed window, a square tower with the door in it, and a lower wing with a covered terrace"""
    y = min(q[2] for q in c.b['seg']); HL, NV, BB, ST, DK = (.33, .355, .395), (.050, .085, .115), (.135, .075, .055), (.40, .315, .205), (.055, .058, .064); W = c.w; SLT_ = (.085, .083, .088)
    f, _, lo = c.box4(-13.5, -.6, -11.4, 11.4, 4.3, 'harl', HL, dens=(8, 5, 4, 5), y=y); F, Rr, B, Lf = f; L = F.W; e = lo + 4.3; rs = 5.0; m = L / 2
    F.zone(0, 0, L, lo + 1.0, 'brick', BB); [F.zone(a, lo + 1.0, b, lo + 2.5, 'brick', NV) for a, b in ((m - 3.6, m - 2.1), (m + 2.1, m + 3.6))]
    for z in (F, B): W.poly('harl', [z.P(0, e, 0), z.P(z.W, e, 0), z.P(z.W / 2, e + rs, 0)], HL, dirt=.4, dens=8, off=z.off)
    lancet(c, F, m, lo + 2.2, 3.3, 5.6, 0, ST, BB); [F.box('brick', a, b, lo + v, lo + v + .30, 0, .04, BB, .3, 'flrtu', dens=7) for v in (4.3, 5.1) for a, b in ((m - 3.6, m - 2.25), (m + 2.25, m + 3.6))]
    [quoinw(c, F, x - .38, lo + 2.2, .76, 2.0, 'ihall' if 'ihall' in MATS_ else 'ioff', ST, 1, 5, 0) for x in (m - 4.7, m + 4.7)]; [F.box('harl', a, b, 0, lo + 3.7, 0, .7, HL, .4, 'flrt', dens=6) for a, b in ((-.1, .75),)]; F.box('plain', -.2, .85, lo + 3.7, lo + 3.95, 0, .85, DK, .3, 'flrtu', dens=6)
    [window(c, z, x, lo + 1.7, .9, 1.9, 'wins', 'live', (.05, .055, .06)) for z in (Lf, Rr) for x in np.arange(3, 21, 4.2) if c.open(z, x + .4, lo + 2, 1.5)]
    roof(c, Lf, L, e, rs, .12, -.18, 'slate', SLT_, vcol=DK, fasc=False)
    for z in (F, B): [W.cyl('plain', z.P(a, e + va, -.05), z.P(b, e + vb, -.05), .16 * S, .16 * S, DK, 6, dens=5) for a, va, b, vb in ((-.15, .0, m, rs + .15), (z.W + .15, .0, m, rs + .15))]
    fin(f)
    g, _, _ = c.box4(-.6, 3.4, 3.2, 8.2, 8.6, 'harl', HL, dens=(8, 6, 4, 6), y=y); G = g[0]; w = G.W; G.zone(w * .30, lo, w * .70, lo + 8.6, 'brick', BB); [q.zone(0, 0, q.W, lo + 1.0, 'brick', BB) for q in g]; G.box('ashlar', w * .5 - .75, w * .5 + .75, lo + 1.1, lo + 4.2, 0, .08, ST, .3, 'flrt', dens=7); slabdoor(c, G, w * .5 - .5, lo + 1.1, 1.0, 2.3, (.05, .055, .06), 1, -.09, enter=False); G.box('trim', w * .5 - .5, w * .5 + .5, lo + 3.5, lo + 4.0, .06, .09, (.05, .06, .07), 0, 'f', dens=6); G.box('plain', w * .16, w * .84, lo + 3.45, lo + 3.6, 0, .75, (.05, .075, .065), .2, 'flrtu', dens=6); steps(c, G, w * .5 - .8, lo + 1.1, 1.6, 6, .3)
    G.box('ashlar', w * .5 - .55, w * .5 + .55, lo + 6.0, lo + 7.7, 0, .10, ST, .3, 'flrtu', dens=7); [G.box('trim', w * .5 - .34, w * .5 + .34, lo + 6.2 + j * .16, lo + 6.30 + j * .16, .10, .15, (.10, .09, .08), .1, 'fu', dens=5) for j in range(8)]
    for q in g: [q.box('harl', a, b, lo + 8.6 if q is not G else lo + 2.0, lo + 9.5, -.9 if q is not G else 0, .16, HL, .4, 'flrtu', dens=6) for a, b in ((0, 1.0), (q.W - 1.0, q.W))]; [q.box('plain', a - .1, b + .1, lo + 9.5, lo + 9.68, -1.0, .28, DK, .3, 'flrtu', dens=5) for a, b in ((0, 1.0), (q.W - 1.0, q.W))]; q.box('plain', .9, q.W - .9, lo + 8.6, lo + 8.75, -.3, .14, DK, .3, 'flrtu', dens=5)
    fin(g); flat(c, g, lo + 8.3, .3, DK)
    h, _, _ = c.box4(3.4, 5.8, -6.9, 6.3, 3.9, 'harl', HL, dens=(8, 6, 4, 5), y=y); H = h[0]; window(c, H, .7, lo + 2.2, 1.0, 1.3, 'win1', 'live', UP); fin(h); roof(c, H, 13.2, lo + 3.9, 2.4, .2, .05, 'slate', SLT_, vcol=DK)
    k_, _, _ = c.box4(5.8, 13.5, -7., 1.9, 3.1, 'harl', HL, dens=(8, 6, 4, 5), y=y); K = k_[0]; glaze(c, K, 1.0, lo + .2, 2.2, 2.4, 2, 'icafe', .7, DK, .12, door=0, lc=WRM); glaze(c, K, 4.2, lo + 1.0, 2.4, 1.5, 2, 'icafe', .7, DK, .1, lc=WRM, span=2); door(c, k_[1], 3., lo + .1, wall=HL); window(c, k_[1], 5.8, lo + 1., 1.4, 1.2, 'win2', 'kit'); fin(k_); roof(c, K, 8.9, lo + 3.1, 2.6, .3, .1, 'slate', SLT_, vcol=DK)
    K.box('trim', -.3, 7.9, lo + 2.75, lo + 3.05, 0, 4.4, (.055, .085, .11), .2, 'flrtu', dens=6); [(K.box('brick', u - .3, u + .3, 0, lo + 1.05, 3.7, 4.3, NV, .3, 'flrtb', dens=6), K.box('trim', u - .09, u + .09, lo + 1.05, lo + 2.75, 3.9, 4.1, NV, .2, 'flrb', dens=6), W.solids.append([[float(v[0]), float(v[2])] for v in (K.P(u - .3, 0, 3.7), K.P(u + .3, 0, 3.7), K.P(u + .3, 0, 4.3), K.P(u - .3, 0, 4.3))])) for u in (.3, 3.9, 7.4)]; sign3(c, K, 'bbq', 2.2, lo + 2.55, 3.6, .75, 4.42, .6)
    [(W.cyl('trim', K.P(x, lo + .75, z), K.P(x, lo + .80, z), .42 * S, .42 * S, (.22, .13, .07), 12, dens=6, cap=True), W.cyl('trim', K.P(x, lo, z), K.P(x, lo + .75, z), .04 * S, .04 * S, DK, 5, dens=4)) for x, z in ((1.9, 2.4), (5.6, 2.4))]
    [K.box('brick', -5.6 + i * .62, -5.6 + (i + 1) * .62, 0, lo + 2.9 - i * .28, 4.4 - .1, 4.6, NV, .4, 'flrtb', dens=6) for i in range(9)]
@landm(229203385)
def l_termi(c):
    """the Terminus Store: red brick under a very shallow gable of white ribbed sheeting, red posters along the bottom of its windows"""
    y = min(q[2] for q in c.b['seg']); BR, WB, RD_ = (.33, .115, .065), (.60, .605, .60), (.42, .035, .03); f, _, lo = c.box4(-7.8, 7.8, -7.5, 7.5, 3.75, 'brick', BR, dens=(9, 5, 4, 5), y=y); F = f[0]; L = F.W; e = lo + 3.75; rs = .85; W = c.w; [W.poly('brick' if z is not F else 'vclad', [z.P(0, e, 0), z.P(z.W, e, 0), z.P(z.W / 2, e + rs, 0)], BR if z is not F else WB, dirt=.4, dens=7) for z in (F, f[2])]
    F.zone(1.35, lo + 2.45, L - 1.25, e, 'vclad' if 'vclad' in MATS_ else 'plain', WB); [F.box('trim', x, x + .10, lo + 2.45, e + rs * (1 - abs(x - L / 2) / (L / 2)) - .12, 0, .05, WB, .2, 'flr', dens=5, occ=False) for x in np.arange(1.4, L - 1.3, .26)]; F.box('trim', 1.3, L - 1.2, lo + 2.36, lo + 2.45, 0, .1, (.40, .41, .41), .2, 'flrtu', dens=6)
    F.box('trim', 3.9, 11.8, lo + 3.08, lo + 3.86, 0, .16, (.70, .69, .66), .2, 'flrtu', dens=8); sign3(c, F, 'termi', 3.95, lo + 3.1, 7.8, .74, .17, .5); [sign3(c, F, 'shopl', x, lo + 3.1, 1.9, .65, .08, .3) for x in (1.6, 12.2)]
    for a, b in ((1.45, 3.95), (8.65, 11.15), (12.0, 13.1)): glaze(c, F, a, lo + 1.45, b - a, .85, max(1, round((b - a) / .8)), 'imkt', .5, (.62, .62, .61), .1, lc=COOL, span=3); F.box('trim', a, b, lo + .65, lo + 1.45, 0, .05, RD_, .1, 'flrtu', dens=8); sign3(c, F, 'termw', a + .03, lo + .67, b - a - .06, .76, .065, .3); F.box('trim', a - .05, b + .05, lo + .58, lo + .66, 0, .10, (.60, .60, .59), .2, 'flrtu', dens=6)
    glaze(c, F, 4.75, lo + .05, 3.0, 2.3, 3, 'imkt', .7, (.62, .62, .61), .35, door=1, lc=COOL, span=3); F.box('trim', 13.15, 14.35, lo + .5, lo + 2.3, 0, .12, (.30, .36, .42), .2, 'flrtu', dens=7); F.box('trim', 13.4, 14.1, lo + 1.1, lo + 1.9, .12, .14, (.02, .05, .16), 0, 'f', dens=8)
    roof(c, f[1], L, e, rs, .15, .12, 'metal', (.36, .37, .37), vcol=(.34, .35, .35)); [slabdoor(c, f[3], x, lo + .05, 1., 2.1, (.05, .07, .06), 1, .06, enter=False) for x in (9.,)]; [backs(c, q, lo, 3.7) for q in (f[2],)]; fin(f)
# ------------------------------------------------- the cinema, St Peter the Apostle High, and the business park where Singer's stood
SVM = (.40, .41, .415)
@landm(897327719)
def l_omni(c):
    """the Omniplex: a glazed gable in red framing between long lean-to roofs of grey sheeting, red posts and glass below them"""
    RDF, BUF, GL = (.40, .035, .030), (.30, .225, .145), (.055, .065, .075); W = c.w; done = [0]
    def face(c, F, lo, top, outer, main):
        L = F.W
        if not outer: return
        F.zone(0, 0, L, lo + 1.2, 'brick', BUF)
        if L < 30 or dirF(F, c.b['d']) < .8 or done[0]: [F.box('trim', 0, L, top - v, top - v + .12, 0, .06, RDF, .2, 'ftu', dens=4) for v in (.3, 1.5)]; [slabdoor(c, F, x, lo + .05, 1.6, 2.2, (.10, .11, .12), 2, .06, enter=False) for x in np.arange(6, L - 6, 17.)]; return
        done[0] = 1; m = L / 2; g0, g1 = m - 5.6, m + 5.6; vt = min(top - .9, lo + 6.0); [F.box('trim', 0, L, v, v + .14, 0, .08, RDF, .2, 'ftu', dens=4) for v in (top - .2, vt + .25)]; [F.box('trim', x, x + .1, vt + .3, top - .1, 0, .06, RDF, .1, 'flr', dens=4) for x in np.arange(2, L, 4.)]
        for a, b in ((.4, g0), (g1, L - .4)):
            P = F.P; W.poly('metal', [P(a, lo + 3.7, 3.3), P(b, lo + 3.7, 3.3), P(b, vt + .2, .02), P(a, vt + .2, .02)], SVM, dirt=.35, dens=6); W.poly('plain', [P(b, lo + 3.68, 3.3), P(a, lo + 3.68, 3.3), P(a, vt + .15, .02), P(b, vt + .15, .02)], (.30, .30, .30), dirt=.3, dens=4); F.box('trim', a, b, lo + 3.55, lo + 3.8, 3.2, 3.42, RDF, .2, 'flrtub', dens=5)
            n = max(1, round((b - a) / 5.2)); w = (b - a) / n; [(W.cyl('trim', P(a + i * w, lo - .1, 3.1), P(a + i * w, lo + 3.6, 3.1), .10 * S, .10 * S, (.20, .21, .22), 8, dens=5), W.solids.append([[float(q[0]), float(q[2])] for q in (P(a + i * w - .12, 0, 3.0), P(a + i * w + .12, 0, 3.0), P(a + i * w + .12, 0, 3.24), P(a + i * w - .12, 0, 3.24))])) for i in range(n + 1) if 0 < i < n or (a if i == 0 else b) in (.4, L - .4)]
            for i in range(n): glaze(c, F, a + i * w + .75, lo + .08, w - 1.5, 2.9, 3, 'imkt' if i % 3 else 'icafe', .7, RDF, .15, door=1 if i % 2 else None, lc=COOL, span=3); F.zone(a + i * w - .75, 0, a + i * w + .75, lo + 3.2, 'brick', BUF)
        e, rs, dp = lo + 4.2, 4.0, 3.9; P = F.P; q = [P(g0, lo, dp), P(g1, lo, dp), P(g1, e, dp), P(m, e + rs, dp), P(g0, e, dp)]; G = Frame(W, P(g0, 0, dp)[[0, 2]], P(g1, 0, dp)[[0, 2]], P(0, 0, 0)[1], e, 'plain', GL, .3, 6); G.lo = lo; gw = G.W; glaze(c, G, .5, lo + .08, gw - 1., 2.5, 10, 'icafe', .7, RDF, .25, door=5, lc=WRM, span=5); [G.box('trim', x, x + .14, lo + 2.65, e, 0, .07, RDF, .1, 'flr', dens=5) for x in np.linspace(0, gw - .14, 9)]; G.box('trim', 0, gw, lo + 2.62, lo + 2.8, 0, .1, RDF, .1, 'flrtu', dens=5); G.finish()
        W.poly('plain', [G.P(0, e, 0), G.P(gw, e, 0), G.P(gw / 2, e + rs, 0)], GL if not NIGHT else (.20, .15, .09), dirt=.1, dens=6); [G.box('trim', x - .06, x + .06, e, e + rs * (1 - abs(x - gw / 2) / (gw / 2)), 0, .07, RDF, .1, 'flr', dens=5) for x in np.linspace(0, gw, 9)[1:-1]]; [G.box('trim', gw / 2 * z, gw - gw / 2 * z, e + rs * z - .06, e + rs * z + .06, 0, .07, RDF, .1, 'ftu', dens=5) for z in (.0, .3, .6)]
        for s_ in (0, 1): x = 0 if s_ == 0 else gw; W.poly('metal', [G.P(x + (-.5 if s_ == 0 else .5), e - .36, .7), G.P(gw / 2, e + rs, .7), G.P(gw / 2, e + rs, -dp - 9), G.P(x + (-.5 if s_ == 0 else .5), e - .36, -dp - 9)][::1 if s_ == 1 else -1], SVM, dirt=.3, dens=5, two=True); W.cyl('trim', G.P(x + (-.5 if s_ == 0 else .5), e - .36, .7), G.P(gw / 2, e + rs, .7), .13 * S, .13 * S, (.24, .25, .26), 6, dens=5); W.poly('plain', [G.P(x, lo, 0), G.P(x, lo, -dp), G.P(x, e, -dp), G.P(x, e, 0)][::1 if s_ == 1 else -1], (.26, .20, .135), dirt=.4, dens=5, two=True)
        G.box('trim', gw / 2 - 2.7, gw / 2 + 2.7, e - .5, e + .85, .07, .3, (.03, .031, .034), .1, 'flrtu', dens=8); sign4(c, G, 'omni', gw / 2 - 2.6, e - .46, 5.2, 1.26, .325, .8)
    blockwork(c, dict(mat='vclad', col=(.36, .37, .38), face=face, par=.5, cope=(.24, .25, .26), roof=lambda c, h, t, a: ('metal', (.40, .41, .42))))
@landm(180151418)
def l_stpeter(c):
    """St Peter the Apostle High School: white walls under a wide roof held on thin steel columns, a high strip of glass with coloured panes, grey boxes at the corners"""
    WH, GR = (.66, .67, .68), (.235, .24, .235); W = c.w; PNL = [(.05, .22, .20), (.45, .22, .03), (.42, .05, .035), (.03, .10, .34), (.40, .32, .04)]; nm = [0]
    def face(c, F, lo, top, outer, main):
        L = F.W
        if L < 3: return
        if L < 16: F.zone(0, 0, L, top, 'plain', GR); [F.box('trim', 0, L, v, v + .03, 0, .02, (.15, .155, .15), 0, 'f', dens=4, occ=False) for v in np.arange(lo + 1.2, top, 1.2)]; [F.box('trim', x, x + .03, lo, top, 0, .02, (.15, .155, .15), 0, 'f', dens=4, occ=False) for x in np.arange(1.8, L, 1.8)]; outer and L > 7 and glaze(c, F, L / 2 - 1.8, lo + .08, 3.6, 2.6, 4, 'iclass', .6, (.12, .13, .135), .3, door=1, lc=COOL, span=3); return
        F.zone(0, 0, L, lo + .5, 'plain', (.30, .30, .30)); h1 = top - 1.75; n = max(2, round(L / 5.5)); w = L / n
        for i in range(n):
            glaze(c, F, i * w + .06, h1, w - .12, .95, 4, 'iclass', .55, (.10, .105, .11), .08, lc=COOL, span=4); p_ = c.r.choice(PNL); k = c.r.randrange(4); c.r.random() < .55 and F.box('trim', i * w + .1 + k * (w - .2) / 4, i * w + .02 + (k + 1) * (w - .2) / 4, h1 + .05, h1 + .9, -.08, .0, p_, .1, 'f', dens=6)
            if h1 - lo > 5.0: glaze(c, F, i * w + .9, lo + 4.0, w - 1.8, 1.4, 3, 'iclass', .5, (.12, .13, .135), .1, lc=COOL, span=3)
            if outer: i % 4 == 2 and glaze(c, F, i * w + .8, lo + .5, w - 1.6, 2.2, 3, 'iclass', .6, (.12, .13, .135), .12, lc=COOL, span=3) if i % 8 != 2 else slabdoor(c, F, i * w + w / 2 - .9, lo + .05, 1.8, 2.3, (.10, .13, .15), 2, .1, enter=False); F.box('trim', i * w + w / 2 - .12, i * w + w / 2 + .12, lo + .6, h1 - .2, 0, .03, (.24, .28, .34), .1, 'f', dens=5, occ=False) if i % 4 != 2 else None
        if outer and L > 30:
            F.box('trim', -.2, L + .2, top - .1, top + .45, 0, 2.7, (.33, .32, .28), .3, 'flrtu', dens=4); [W.cyl('trim', F.P(i * w, lo - .1, 2.4), F.P(i * w, top - .1, 2.4), .09 * S, .09 * S, (.42, .43, .44), 8, dens=5) for i in range(n + 1)]; [F.box('trim', i * w - .08, i * w + .08, top - .38, top - .1, 0, 2.5, (.38, .39, .39), .2, 'flru', dens=4) for i in range(n + 1)]
            if not nm[0]: nm[0] = 1; sign4(c, F, 'stpeter', 3., top - 3.2, 7., 1., .05, .4)
    blockwork(c, dict(mat='plain', col=WH, face=face, par=.45, cope=(.26, .265, .26), roof=lambda c, h, t, a: ('metal', (.34, .345, .34))))
def l_bpark(c):
    """the business park off Kilbowie Road: dark glass between red brick piers, and silver sheeting that curls over into the roof"""
    BRK, SLV, DG = (.34, .085, .055), (.44, .45, .455), (.030, .034, .040); W = c.w
    def face(c, F, lo, top, outer, main):
        L = F.W
        if not outer or L < 4: F.zone(0, 0, L, lo + 1., 'brick', BRK) if outer else None; return
        n = max(1, round(L / 8.6)); w = L / n; vt = max(lo + 3.0, top - 1.7); two = vt - lo > 5.2
        for i in range(n):
            u = i * w; F.zone(u, 0, u + 1.5, vt, 'brick', BRK); k = (i + c.b['id']) % 4
            if k == 3 and n > 3: F.zone(u + 1.5, 0, u + w, vt, 'plain', (.07, .075, .08)); shutterb(c, F, u + 2.4, lo + .05, min(3.8, w - 3.4), min(3.8, vt - lo - .5), (.36, .37, .38))
            else:
                glaze(c, F, u + 1.55, lo + .1, w - 1.6, min(2.8, vt - lo - .5), max(3, round((w - 1.6) / 1.3)), 'ioff', .55, DG, .12, door=2 if k == 1 else None, lc=COOL, span=3); two and glaze(c, F, u + 1.55, lo + 3.4, w - 1.6, vt - lo - 3.6, max(3, round((w - 1.6) / 1.3)), 'ioff', .5, DG, .12, lc=COOL, span=3); F.zone(u + 1.5, lo + 2.9, u + w, lo + 3.4, 'plain', DG)
                k == 1 and (F.box('trim', u + 1.8, u + w - .4, lo + 2.95, lo + 3.75, 0, .9, (.52, .53, .54), .2, 'flrtu', dens=6), shop_sign(c, F, u + 2.0, lo + 3.0, w - 2.6, .7, .92))
        R = 1.55; A = [math.pi / 2 * j / 6 for j in range(7)]; pt = lambda a: (vt - .1 + R * math.sin(a), .42 - R * (1 - math.cos(a)))
        for p, q in zip(A, A[1:]): (v0, d0), (v1, d1) = pt(p), pt(q); W.poly('metal', [F.P(-.05, v0, d0), F.P(L + .05, v0, d0), F.P(L + .05, v1, d1), F.P(-.05, v1, d1)], SLV, dirt=.3, dens=5)
        F.box('trim', -.05, L + .05, vt - .25, vt - .05, 0, .5, (.50, .51, .52), .2, 'flrtu', dens=5)
        for x, s_ in ((-.05, -1), (L + .05, 1)): [W.poly('metal', [F.P(x, vt - .1, -1.1), F.P(x, *pt(p)), F.P(x, *pt(q))][::s_], SLV, dirt=.3, dens=5, two=True) for p, q in zip(A, A[1:])]
        for x in np.arange(0, L, 2.4): [F.box('trim', x, x + .06, vt + .0, vt + .4, .36, .44, (.36, .37, .38), 0, 'f', dens=4, occ=False)]
    blockwork(c, dict(mat='plain', col=(.40, .41, .415), face=face, par=.0, cope=(.40, .41, .42), roof=lambda c, h, t, a: ('metal', (.42, .43, .435))))
def shop_sign(c, F, u, v, w, h, d):
    n = c.r.choice(['white', 'navy', 'red']); col = dict(white=(.62, .63, .63), navy=(.03, .06, .18), red=(.36, .04, .035))[n]; F.box('trim', u, u + w, v, v + h, d - .02, d + .04, col, .1, 'flrtu', dens=7)
landm(95792826)(l_bpark); landm(95792813)(l_bpark)
@landm(592061615)
def l_murd(c):
    """units on Murdoch Drive: bays of dark and pale sheeting with a high strip of windows, red frames round the ways in"""
    DG, LG, RDF = (.062, .067, .075), (.40, .41, .41), (.36, .045, .035)
    def face(c, F, lo, top, outer, main):
        L = F.W
        if L < 4 or not outer: return
        n = max(1, round(L / 7.8)); w = L / n; F.zone(0, 0, L, lo + .7, 'brick', (.10, .10, .105))
        for i in range(n):
            u = i * w; col = DG if i % 3 else LG; F.zone(u, lo + .7, u + w, top, 'plain', col); [F.box('trim', u, u + w, v, v + .04, 0, .03, tuple(1.25 * x for x in col), .1, 'ftu', dens=4, occ=False) for v in np.arange(lo + 1.1, top - 1.9, .5)]; glaze(c, F, u + .5, top - 1.6, w - 1.0, .9, 4, 'ioff', .5, (.05, .053, .058), .08, lc=COOL, span=4); F.box('trim', u - .1, u + .1, lo, top - .3, 0, .16, (.14, .145, .15), .2, 'flr', dens=4)
            if dirF(F, c.b['d']) > .5: (F.box('trim', u + .9, u + w - .9, lo, lo + 3.1, 0, .35, RDF, .2, 'flrtu', dens=6), F.holes.append((u + 1.2, 0, u + w - 1.2, lo + 2.8)), glaze(c, F, u + 1.3, lo + .08, w - 2.6, 2.6, 4, 'ioff', .6, (.05, .053, .058), -.36, door=1, lc=COOL, span=3)) if i % 3 == 1 else shutterb(c, F, u + 1.6, lo + .05, min(4., w - 3.), 3.6, (.30, .31, .32)) if i % 3 == 2 else glaze(c, F, u + 1.2, lo + .9, w - 2.4, 1.6, 4, 'ioff', .5, (.05, .053, .058), .08, lc=COOL, span=4)
        F.box('trim', -.4, L + .4, top - .3, top + .05, 0, .8, (.12, .125, .13), .2, 'flrtu', dens=4)
    blockwork(c, dict(mat='plain', col=LG, face=face, par=.3, cope=(.12, .125, .13), roof=lambda c, h, t, a: ('metal', (.36, .37, .375))))
# ------------------------------------------------- three schools
@landm(189710230)
def l_chs(c):
    """Clydebank High School: buff brick below, two floors of grey panels and long windows above, sea-green panels between them, pale bands at each floor"""
    BUF, GRY, TEA, PAL, FRG = (.43, .275, .145), (.165, .17, .178), (.085, .27, .235), (.58, .59, .59), (.20, .21, .22)
    def face(c, F, lo, top, outer, main):
        L = F.W
        if L < 2.5: F.zone(0, 0, L, top, 'plain', TEA); return
        nf = max(1, round((top - lo) / 3.55)); fh = (top - lo) / nf; F.zone(0, 0, L, lo + fh, 'brick', BUF); nf > 1 and F.zone(0, lo + fh, L, top, 'plain', GRY)
        n = max(1, round(L / 3.9)); w = L / n
        for j in range(nf):
            v = lo + j * fh
            if j: F.box('trim', 0, L, v - .22, v + .18, 0, .10, PAL, .25, 'flrtu', dens=5)
            for i in range(n):
                u = i * w
                if j == 0:
                    if outer and i % 9 == 4: slabdoor(c, F, u + w / 2 - .8, v + .05, 1.6, 2.2, (.09, .10, .115), 2, .08, enter=False)
                    else: glaze(c, F, u + .7, v + 1.0, w - 1.5, 1.55, 3, 'iclass', .5, FRG, .10, lc=COOL, span=3)
                else: glaze(c, F, u + .1, v + .95, w - 1.15, 1.7, 4, 'iclass', .55, FRG, .08, lc=COOL, span=4); F.box('trim', u + w - .95, u + w - .05, v + .20, v + fh - .24, 0, .05, TEA, .15, 'flr', dens=5)
        F.box('trim', -.1, L + .1, top - .35, top + .12, 0, .45 if outer else .1, PAL, .25, 'flrtu', dens=4)
        if outer and L > 24: [pipe(c, F, x, lo, top - .4, UP) if 'pipe' in globals() else None for x in np.arange(w * 3, L - 2, w * 4)]
    blockwork(c, dict(mat='brick', col=BUF, face=face, par=.3, cope=(.30, .31, .31), roof=lambda c, h, t, a: ('metal', (.26, .265, .27))))
@landm(1334603279)
def l_goldp(c):
    """the primary school on Stewart Drive: a drum in long silver strips of three shades, and pavilions in weathered boards with a stone end"""
    SS = [(.40, .43, .445), (.29, .325, .34), (.47, .49, .50), (.34, .375, .39)]; TM = (.285, .235, .185); FRG = (.16, .17, .175)
    def face(c, F, lo, top, outer, main):
        L = F.W; k = int(F.O[0] * 7 + F.O[2] * 13)
        if L < 4.6 and top - lo > 5:                                             # a piece of the drum
            n = max(3, round((top - lo) / .52)); h = (top - lo) / n
            for j in range(n): q = SS[(k // 3 * 5 + j * 7 + (j * j) % 5) % 4]; F.zone(0, lo + j * h, L, lo + (j + 1) * h, 'plain', q); F.box('trim', 0, L, lo + (j + 1) * h - .02, lo + (j + 1) * h, 0, .015, tuple(.6 * v for v in q), 0, 'f', dens=4, occ=False)
            return
        F.zone(0, 0, L, lo + .35, 'brick', (.09, .09, .095)); r_ = c.r
        if L < 5: F.zone(0, lo, L, top, 'rubble', (.36, .30, .215)); return
        n = max(1, round(L / 6.2)); w = L / n
        for i in range(int(L / .28)):
            x = i * .28 + .135; q = int(x / w); in_ = outer and q * w + 1.1 < x < (q + 1) * w - 1.1; v0, v1 = (lo + .1, lo + 2.4) if q % 3 == 1 else (lo + .95, lo + 2.45); cl = V(TM, r_, .14)
            for a_, b_ in (((lo + .35, v0), (v1, top - .05)) if in_ else ((lo + .35, top - .05),)):
                if b_ - a_ > .06: F.box('trim', i * .28 + .015, i * .28 + .255, a_, b_, 0, .045, cl, .4, 'flrtu' if in_ else 'flr', dens=6, occ=False)
        for i in range(n):
            if outer: glaze(c, F, i * w + 1.2, lo + (.1 if i % 3 == 1 else .95), w - 2.4, 2.3 if i % 3 == 1 else 1.5, 4, 'iclass', .6, FRG, .02, door=1 if i % 3 == 1 else None, lc=WRM, span=4)
        F.box('trim', -.5, L + .5, top - .12, top + .18, 0, .9 if outer else .1, (.40, .41, .41), .25, 'flrtu', dens=4)
    blockwork(c, dict(mat='plain', col=SS[0], face=face, par=.12, cope=(.42, .43, .43), roof=lambda c, h, t, a: ('metal', (.40, .41, .42))))
@landm(116581683)
def l_whitp(c):
    """the 1960s school on Cochno Street: brown roughcast and brown brick, long blue-framed windows"""
    DSH, BRN, BLU = (.265, .225, .165), (.20, .095, .06), (.10, .24, .42)
    def face(c, F, lo, top, outer, main):
        L = F.W; nf = 2 if top - lo > 5.6 else 1; fh = (top - lo - .3) / nf; F.zone(0, 0, L, lo + .55, 'brick', BRN)
        if L < 3: return
        if L < 9 and nf == 2: F.zone(0, 0, L, top, 'brick', BRN)
        n = max(1, round(L / 3.4)); w = L / n
        for j in range(nf):
            for i in range(n):
                if L > 16 or i % 2 == 0: glaze(c, F, i * w + .2, lo + j * fh + .75, w - .4, min(2.0, fh - 1.2), 3, 'iclass', .55, BLU, .08, lc=COOL, span=3); F.zone(i * w + .2, lo + j * fh + .2, (i + 1) * w - .2, lo + j * fh + .72, 'plain', (.20, .33, .46)) if L > 16 else None
        outer and L > 12 and slabdoor(c, F, L * .5 - .8, lo + .05, 1.6, 2.2, BLU, 2, .1, enter=False) if nf == 1 else None; F.box('trim', -.1, L + .1, top - .3, top + .05, 0, .25, (.30, .28, .25), .3, 'flrtu', dens=4)
    blockwork(c, dict(mat='dash', col=DSH, face=face, par=.2, cope=(.20, .19, .17), roof=lambda c, h, t, a: ('felt', (.11, .11, .115))))

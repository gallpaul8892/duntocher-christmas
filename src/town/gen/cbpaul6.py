# ================================================= the middle of Old Kilpatrick, looked at in street pictures: the Ettrick on the south side, the Twisted Thistle, the row of shops and Napier Hall across the road (exec'd after cbpaul5.py)
from cblooks import PB
P6 = lambda h: P5(h)[0]
def tri_(c, pts, mat, col, dens=6, two=True): c.w.poly(mat, pts, col, dirt=.45, dens=dens, two=two)
def up_(pts): return pts if np.cross(np.subtract(pts[1], pts[0]), np.subtract(pts[2], pts[0]))[1] > 0 else pts[::-1]
_GLY = {}
def glyphs(text, font, size=100, bold=0, it=0):
    """the outline of some lettering as polygons, in units of the letter size, y up"""
    k = (text, font, bold, it)
    if k not in _GLY:
        import cairocffi as C; x = C.Context(C.ImageSurface(C.FORMAT_A8, 8, 8)); x.select_font_face(font, it, bold); x.set_font_size(size); x.set_tolerance(.9); x.text_path(text); R_, cur = [], []
        for t, p in x.copy_path_flat():
            if t == C.PATH_MOVE_TO: cur = [p]
            elif t == C.PATH_LINE_TO: cur.append(p)
            elif t == C.PATH_CLOSE_PATH and len(cur) > 2: R_.append(cur); cur = []
        g = Polygon()
        for r in sorted((Polygon([(a / size, -b / size) for a, b in r]).buffer(0) for r in R_), key=lambda r: -r.area): g = g.symmetric_difference(r) if g.contains(r.representative_point()) and g.intersection(r).area > .9 * r.area else g.union(r)
        _GLY[k] = g.simplify(.004)
    return _GLY[k]
def letters(c, F, text, font, u, v, size, d, col, bold=0, it=0, thick=.05, mat='trim', maxw=None):
    """raised letters standing on a wall: (u, v) is the left end of the line they sit on, size the height of the type in metres"""
    import triangle as _T; g = glyphs(text, font, 100, bold, it); x0, _, x1, _ = g.bounds; k = size if not maxw or (x1 - x0) * size <= maxw else maxw / (x1 - x0); W = c.w; side = tuple(.55 * x for x in col)
    for q in getattr(g, 'geoms', [g]):
        if q.area < 1e-5: continue
        pts, seg, holes = [], [], []
        for r in (q.exterior, *q.interiors): z = list(r.coords)[:-1]; m = len(pts); pts += z; seg += [(m + i, m + (i + 1) % len(z)) for i in range(len(z))]
        for r in q.interiors: h = Polygon(r).representative_point(); holes.append((h.x, h.y))
        t = _T.triangulate(dict(vertices=np.array(pts), segments=np.array(seg), **(dict(holes=np.array(holes)) if holes else {})), 'p'); V = t['vertices']; at = lambda i, e: F.P(u + (V[i][0] - x0) * k, v + V[i][1] * k, d + e)
        for a, b, e in t['triangles']: W.poly(mat, [at(a, thick), at(b, thick), at(e, thick)], col, dirt=.15, dens=9, occ=False)
        if thick > .03: [W.poly(mat, [at(a, 0), at(b, 0), at(b, thick), at(a, thick)], side, dirt=.2, dens=5, occ=False, two=True) for a, b in seg]
    return (x1 - x0) * k
def l_ettrick(c):
    """a big steep roof with a lopsided gable and a chimney in the middle of it, the bar door at one end and the lounge at the other"""
    a0, a1, t0, t1 = bbox(c); W = c.w; L = a1 - a0; GR, PAL, WHT, DKB, FAS, RC = P6('a3ada5'), P6('b9bdb8'), P6('e6e5df'), P6('4b545c'), P6('54657a'), P6('6f6253'); c.b = dict(c.b, rc=None); DP, E, RS = 10.0, 4.0, 5.0
    f, y, lo = c.box4(a0, a1, t1 - DP, t1, E, 'harl', GR); F, Rr, B, Lf = f; c.wall = GR; g = lo + .1; P = F.P; k = L / 20.7
    Rr.col = PAL; Lf.col = WHT
    for q in f: q.zone(0, 0, q.W, lo + .32, 'plain', DKB)
    BK = (.018, .019, .021); F.zone(.7 * k, lo, 4.0 * k, lo + 2.5, 'plain', BK); slabdoor(c, F, 2.35 * k, g, 1.35, 2.2, P6('3d434a'), 1, .25, 1); F.holes.append((.85 * k, g, 2.1 * k, lo + 2.45)); F.q('plain', .85 * k, g, 2.1 * k, lo + 2.45, -.5, BK, .3, dens=6)
    F.box('trim', .55 * k, .8 * k, lo, lo + 2.5, 0, .12, PAL, .3, 'flrt', dens=6); F.box('trim', 2.12 * k, 2.3 * k, lo, lo + 2.5, 0, .10, P6('8d8f8c'), .3, 'flrt', dens=6); F.box('trim', 3.85 * k, 4.1 * k, lo, lo + 2.5, 0, .12, PAL, .3, 'flrt', dens=6)
    F.zone(13.1 * k, lo, 18.6 * k, lo + 2.5, 'plain', BK); glaze(c, F, 13.3 * k, lo + .75, 2.9, 1.6, 2, 'ipub', .5, DKG, lc=WRM); slabdoor(c, F, 16.9 * k, g, 1.3, 2.2, BK, 2, .3, 1); F.box('trim', 18.35 * k, 18.6 * k, lo, lo + 2.5, 0, .12, PAL, .3, 'flrt', dens=6)
    for u, w, v, h in ((4.95, 1.2, 1.0, 1.15), (8.4, 1.25, 1.0, 1.25), (11.1, 1.25, .95, 1.3), (19.2, .8, .85, 1.45)): u *= k; F.box('trim', u - .1, u + w + .1, lo + v - .1, lo + v + h + .1, 0, .03, DKB, .3, 'flrtu', dens=7); window(c, F, u, lo + v, w, h, 'win2' if w > 1 else 'win1', 'kit', DKG)
    for x in (6.4, 7.8, 10.6): F.box('trim', x * k, x * k + .08, lo + 2.9, lo + 3.1, 0, .22, BK, .2, 'flrtu', dens=5)
    for u0, u1, sg, sw in ((0., 4.35 * k, 'etbar', 1.7), (12.75 * k, 18.75 * k, 'etlou', 2.7)):                            # a slatted board over each door with a strip of tiles on top
        F.box('trim', u0, u1, lo + 2.5, lo + 3.34, 0, .62, FAS, .35, 'flrtu', dens=9); [F.box('trim', u0, u1, lo + 2.5 + z, lo + 2.515 + z, .62, .632, tuple(.7 * v for v in FAS), .2, 'f', dens=4) for z in (.14, .28, .42, .56, .70)]
        [letters(c, F, ch, 'Poppins', x, lo + 2.70, .52, .64, P6('ff6238'), 1, thick=.05) for ch, x in zip('BAR' if sg == 'etbar' else 'LOUNGE', np.linspace(2.5 * k, 3.6 * k, 3) if sg == 'etbar' else np.linspace(13.3 * k, 16.0 * k, 6))]; tri_(c, [P(u0 - .05, lo + 3.34, .74), P(u1 + .05, lo + 3.34, .74), P(u1 + .05, lo + 4.12, -.05), P(u0 - .05, lo + 4.12, -.05)], 'tile', RC, 8)
    fin(f); rw = Lf.W; [gable(c, q, RS, 'harl', q.col) for q in (Rr, Lf)]
    l0 = roof(c, F, DP, lo + E, RS, .28, .06, 'tile', RC, vcol=P6('8c8a84'), fasc=False); F.box('trim', 4.4 * k, 12.7 * k, l0 - .05, l0 + .06, .18, .3, BK, .3, 'flru', dens=5); gutter(c, B, 0, L, l0, .28)
    # the gable: a long slope up from the left, a straight drop on the right with the chimney on its shoulder
    uL, uT, uR, top, ch = 7.0 * k, 11.75 * k, 12.65 * k, lo + 9.0, lo + 9.9; e0 = lo + E; z = .34; sl = RS / (DP / 2)
    G = lambda u, v, d=z: P(u, v, d); bk = -(top - e0) / sl
    W.poly('harl', [G(uL, e0 - .25), G(uR, e0 - .25), G(uR, ch), G(uT, ch), G(uT, top)], GR, dirt=.45, dens=9); W.poly('harl', [G(uL, e0 - .25, z), G(uL, e0 - .25, 0), G(uR, e0 - .25, 0), G(uR, e0 - .25, z)], tuple(.8 * v for v in GR), dens=5)
    W.poly('harl', [G(uR, e0 - .25), G(uR, e0 - .25, 0), G(uR, top, bk), G(uR, top)], GR, dirt=.5, dens=6, two=True); tri_(c, up_([G(uL - .12, e0 - .12, z + .06), G(uT, top + .10, z + .06), G(uT, top + .10, bk - .1)]), 'tile', RC, 7); tri_(c, [G(uL - .1, e0 - .28, z + .03), G(uL - .1, e0 - .08, z + .03), G(uT, top + .12, z + .03), G(uT, top - .08, z + .03)], 'trim', P6('c9cbc6'), 6)
    F.box('harl', uT - .02, uR + .02, top - .3, ch, -.62, z + .02, GR, .6, 'flrt', dens=7); F.box('harl', uT - .02, uR + .02, e0 + 2.5, ch, -.64, -.60, GR, .6, 'flrt', dens=4); F.box('plain', uT - .1, uR + .1, ch, ch + .14, -.72, z + .1, P6('8f948d'), .6, 'flrtu', dens=6); W.cyl('trim', P(uT + .45, ch + .14, -.2), P(uT + .45, ch + .62, -.2), .13 * S, .10 * S, P6('a5705a'), 8, dens=6)
    letters(c, F, 'The', 'Pacifico', 9.55 * k, lo + 6.05, .95, z + .03, P6('3a4046'), thick=.06); letters(c, F, 'Ettrick', 'Pacifico', 9.05 * k, lo + 4.85, 1.15, z + .03, P6('3a4046'), thick=.06, maxw=3.2); F.box('trim', uL + .1, uL + .2, lo + 3.2, lo + 3.9, z - .25, z - .1, PAL, .3, 'flrtu', dens=4)
    # the tall window up beside the chimney, under its own leaning roof
    u1 = 15.0 * k; v0, v1, dd = lo + 4.45, lo + 6.4, .05; D9 = Frame(W, P(uR, 0, dd)[[0, 2]], P(u1, 0, dd)[[0, 2]], P(0, 0, 0)[1], v1, 'trim', FAS, .4, 7); D9.lo = lo; D9.holes.append((-.1, -.1, D9.W + .1, v0 - .35)); keep = c.me; c.me = Polygon(); [window(c, D9, .14 + i * (D9.W - .28) / 2, v0, (D9.W - .36) / 2, 1.72, 'win2', 'live', UP) for i in range(2)]; c.me = keep; D9.finish()
    b_ = lambda v: -(v - e0) / sl; W.poly('trim', [P(u1, v0 - .35, dd), P(u1, v0 - .35, b_(v0 - .35) - .1), P(u1, v1, b_(v1)), P(u1, v1, dd)], FAS, dirt=.4, dens=6, two=True)
    ap = lo + 9.15; A_ = P(uR, ap, -2.5); tri_(c, up_([P(uR, v1 - .05, dd + .28), P(u1 + .18, v1 - .05, dd + .28), A_]), 'tile', RC, 8); tri_(c, up_([P(u1 + .18, v1 - .05, dd + .28), P(u1 + .18, v1 - .05, b_(v1) - .15), P(uR, ap, b_(ap) - .15), A_]), 'tile', RC, 7); D9.box('trim', -.02, D9.W + .2, v1 - .18, v1 - .02, 0, .26, UP, .3, 'flrtu', dens=6)
    for p0, p1 in ((A_, P(u1 + .18, v1 - .05, dd + .28)), (P(u1 + .18, v1, b_(v1)), P(uR, ap, b_(ap)))): W.cyl('trim', p0, p1, .07 * S, .07 * S, P6('c9cbc6'), 5, dens=4, occ=False)
    # low flat-roofed store behind, and the things on the walls
    g2, _, l2 = c.box4(a0 + 1.0, a1 - 5.5, max(t0, t1 - DP - 4.2), t1 - DP + .05, 2.9, 'harl', PAL, y=y); [rows(c, q, l2, l2 + 2.8, 2.7, .9, .9, 4.2, 'win1', 'kit', UP, 1.2) for q in g2[1:]]; fin(g2); flat(c, g2, l2 + 2.75, .2)
    lantern(c, Lf, Lf.W - 1.1, lo + 2.9); Lf.box('trim', Lf.W - 1.5, Lf.W - .8, lo + 2.3, lo + 2.75, .05, .09, BK, .2, 'flrtu', dens=6); W.cyl('trim', P(uT + .2, ch, .0), P(uT - .25, ch + 1.0, .0), .015 * S, .015 * S, (.3, .3, .31), 4, dens=3)
    lights(c, F, .2, L - .2, lo + 3.4, .7); c.w.solids.append([[float(x), float(z_)] for x, z_ in list(c.b['poly'].simplify(.05).exterior.coords)[:-1]]) if 0 else None; return c
LANDM[1157306767] = l_ettrick
# ---------------------------------------- the Twisted Thistle: a painted stone gable with a wreath on it, a glazed front beside it and a long low wing running back from the road
def wreath6(c, F, u, v, R):
    r = random.Random(4); cols = P5('8f9a6a', 'b8b48c', 'd8d2b4', '6f7c58', 'a89a72', '7a6a8c', 'c9b6c4')
    for i in range(150):
        a = r.uniform(0, 2 * math.pi); q = R + r.gauss(0, .17); s_ = r.uniform(.05, .13); x, y = u + q * math.cos(a), v + q * math.sin(a); d = .03 + r.uniform(0, .07); b0 = r.uniform(0, 1.6)
        c.w.poly('trim', [F.P(x + s_ * math.cos(b0 + t), y + s_ * math.sin(b0 + t), d) for t in (0, 1.257, 2.513, 3.77, 5.027)], r.choice(cols), dirt=.3, dens=7, occ=False)
def l_thistle(c):
    b = c.b; W = c.w; n = np.array([-.436, .90]); n = n / np.linalg.norm(n); o = np.array([-1845.1, -129.7]); U = np.array([n[1], -n[0]]); cen = b['cen']; c.b = b = dict(b, rc=None, d=n); c.U = U; y = min(q[2] for q in b['seg']); k0 = (o - cen) @ U / S; q0 = (o - cen) @ n / S
    BL, DKT, DK, RC = P6('a6afb9'), P6('2b3037'), (.022, .024, .027), P6('5b4f47'); bx = lambda a, e, z0, z1, h, mat='harl', col=BL: c.box4(k0 + a, k0 + e, q0 - z1, q0 - z0, h, mat, col, y=y)
    f, _, lo = bx(0, 6.9, 0, 17.3, 3.3, 'rubble'); F, Rr, B, Lf = f; P = F.P; c.wall = BL; E = lo + 3.3; RS = 2.5; g = lo + .1
    F.zone(3.95, 0, 6.9, E + 3, 'vclad', DKT); glaze(c, F, 4.25, lo + .55, 2.1, 1.95, 3, 'ipub', .6, DKG, lc=WRM, rail=1.35); F.box('felt', 4.1, 6.5, lo + 2.6, lo + 2.72, 0, .35, (.05, .052, .056), .3, 'flrtu', dens=6)
    for u, w in ((2.2, 1.3), (5.0, 1.6), (8.4, 1.3), (12.4, 1.2), (14.9, 1.2)): window(c, Lf, Lf.W - u - w, lo + 1.0, w, 1.25, 'win2', 'kit', DKG)
    fin(f); W.poly(F.mat, [P(0, F.H, 0), P(3.95, F.H, 0), P(3.95, F.H + RS * (1 - .5 / 3.45), 0), P(3.45, F.H + RS, 0)], BL, dirt=.4, dens=8, off=F.off); W.poly('vclad', [P(3.95, F.H, 0), P(6.9, F.H, 0), P(3.95, F.H + RS * (1 - .5 / 3.45), 0)], DKT, dens=7); gable(c, B, RS); roof(c, Lf, F.W, E, RS, .42, .25, 'tile', RC, vcol=DKT, fasc=False); gutter(c, Lf, 0, Lf.W, E - .3, .42); wreath6(c, F, 2.0, lo + 2.65, .88)
    # an awning and a porch on trellis posts along the side
    Lq = lambda d0, v, o_: Lf.P(Lf.W - d0, v, o_); tri_(c, up_([Lq(.6, lo + 2.45, 1.7), Lq(8.2, lo + 2.45, 1.7), Lq(8.2, lo + 2.95, .05), Lq(.6, lo + 2.95, .05)]), 'felt', DK, 5); [W.cyl('trim', Lq(d, 0, 1.6), Lq(d, lo + 2.45, 1.6), .05 * S, .05 * S, DK, 6, dens=4) for d in (.8, 3.2, 5.7, 8.0)]; Lf.box('harl', Lf.W - 8.2, Lf.W - 5.6, lo - .3, lo + .95, 1.45, 1.7, BL, .4, 'flrtu', dens=6)
    # the glazed front to the right, its roof running along the road
    h, _, l2 = bx(6.9, 12.8, .9, 7.2, 3.0); H, Hr, Hb, Hl = h; glaze(c, H, .25, lo + .12, H.W - .6, 2.5, 6, 'ipub', .6, DKG, door=2, lc=WRM, span=3, rail=1.0); [window(c, Hr, x, lo + 1.0, 1.3, 1.2, 'win2', 'kit', DKG) for x in (1.2, 3.9)]; fin(h); roof(c, H, 6.3, lo + 3.0, 2.2, .45, .2, 'tile', RC, hip=(0, 2.4), vcol=DKT, fasc=True)
    Q = H.P; tri_(c, up_([Q(-.0, lo + 2.66, 2.3), Q(H.W + .2, lo + 2.66, 2.3), Q(H.W + .2, lo + 2.98, .3), Q(0, lo + 2.98, .3)]), 'felt', DK, 5); [W.cyl('trim', Q(x, 0, 2.2), Q(x, lo + 2.66, 2.2), .06 * S, .06 * S, DK, 6, dens=4) for x in (.2, H.W / 2, H.W)]; H.box('trim', -.0, H.W + .2, lo + 2.5, lo + 2.68, 2.22, 2.3, DK, .2, 'flrtu', dens=6); sign3(c, H, 'oktwt', H.W / 2 - 1.6, lo + 2.28, 3.2, .62, 2.32, .5)
    # the two-storey house behind, then the low store
    j, _, l3 = bx(0, 9.2, 17.3, 28.5, 5.2); J = j[3]; [rows(c, q, lo, lo + 5.0, 2.6, 1.3, 1.2, 3.4, 'win2', 'bed', UP, .95) for q in j]; fin(j); pitched(c, j, lo + 5.2, 2.3, 'tile', RC, .35, 't', vcol=DKT); m, _, l4 = bx(0, 9.2, 28.5, 42.2, 2.9); [rows(c, q, lo, lo + 2.8, 2.7, 1.2, 1.0, 3.6, 'win2', 'kit', UP, 1.0) for q in m]; fin(m); pitched(c, m, lo + 2.9, 2.3, 'tile', RC, .35, 't', vcol=DKT)
    # the terrace: a low painted wall with piers and rails, tables, two folded parasols and pots along the top
    T = lambda u, v, d: P(u, v, d); th = .95
    def run(p, q, n_):
        p, q = np.array(p, float), np.array(q, float); R_ = Frame(W, P(p[0], 0, p[1])[[0, 2]], P(q[0], 0, q[1])[[0, 2]], P(0, 0, 0)[1], .01, 'harl', BL, .4, 6); l_ = R_.W; w_ = l_ / n_
        R_.box('harl', 0, l_, -.3, lo + th - .35, -.11, .11, BL, .5, 'fblrtu', dens=7); R_.box('plain', -.02, l_ + .02, lo + th - .35, lo + th - .29, -.15, .15, P6('c4c8c9'), .4, 'fblrtu', dens=5)
        for i in range(n_ + 1): R_.box('harl', i * w_ - .2, i * w_ + .2, -.3, lo + th + .12, -.2, .2, BL, .5, 'fblrt', dens=6); R_.box('plain', i * w_ - .25, i * w_ + .25, lo + th + .12, lo + th + .2, -.25, .25, P6('c4c8c9'), .4, 'fblrtu', dens=5)
        for i in range(n_):
            x0, x1 = i * w_ + .22, (i + 1) * w_ - .22; [W.cyl('trim', R_.P(x0, lo + v, 0), R_.P(x1, lo + v, 0), .018 * S, .018 * S, DK, 5, dens=3, occ=False) for v in (th + .1, th - .2)]; [W.cyl('trim', R_.P(x, lo + th - .3, 0), R_.P(x, lo + th + .1, 0), .010 * S, .010 * S, DK, 4, dens=3, occ=False) for x in np.arange(x0 + .1, x1, .14)]
        a, e = R_.P(0, 0, 0)[[0, 2]], R_.P(l_, 0, 0)[[0, 2]]; W.solids.append([list(map(float, a)), list(map(float, e))])
    run((-1.6, 4.6), (12.9, 4.6), 6); run((12.9, 4.6), (12.9, 1.0), 2); run((-1.6, 2.6), (-1.6, 4.6), 1)
    for u, d in ((1.2, 3.1), (3.9, 3.2), (6.3, 3.0)):                                # picnic tables
        F.box('trim', u - .8, u + .8, lo + .62, lo + .68, d - .34, d + .34, P6('8a6f4f'), .5, 'fblrtu', dens=6); [F.box('trim', u - .8, u + .8, lo + .36, lo + .41, d + s_ - .12, d + s_ + .12, P6('8a6f4f'), .5, 'fblrtu', dens=5) for s_ in (-.66, .66)]; [F.box('trim', u + x - .04, u + x + .04, lo - .1, lo + .62, d - .3, d + .3, P6('6d5840'), .5, 'fblr', dens=4) for x in (-.55, .55)]
    for u, d in ((8.8, 3.4), (11.6, 3.5)): W.cyl('trim', T(u, lo - .1, d), T(u, lo + 2.7, d), .03 * S, .03 * S, DK, 6, dens=4); W.cyl('trim', T(u, lo + .9, d), T(u, lo + 2.6, d), .20 * S, .05 * S, (.03, .032, .036), 8, dens=5)
    lights(c, F, .1, 6.8, lo + 3.2, .3); return c
LANDM[1093253436] = l_thistle
# ---------------------------------------- Napier Hall: cream walls under a wide hipped roof, a stone-trimmed gable over red doors up a few steps
def l_napier(c):
    b = c.b; W = c.w; n = np.array([-.444, .896]); n = n / np.linalg.norm(n); o = np.array([-1834.8, -121.6]); U = np.array([n[1], -n[0]]); cen = b['cen']; c.b = b = dict(b, rc=None, d=n); c.U = U; y = min(q[2] for q in b['seg']); k0 = (o - cen) @ U / S; q0 = (o - cen) @ n / S
    CM, ST, DST, RC, DKF = P6('e4dfd0'), P6('a8987c'), P6('6d6a62'), P6('6a574a'), P6('3a322c'); bx = lambda a, e, z0, z1, h: c.box4(k0 + a, k0 + e, q0 - z1, q0 - z0, h, 'harl', CM, y=y); D0 = 12.5
    pts = (np.array(b['poly'].exterior.coords) - o) @ np.stack([U, -n], 1) / S; wb = (pts[pts[:, 1] > D0 + 1, 0].min(), pts[pts[:, 1] > D0 + 1, 0].max(), pts[:, 1].max())
    f, _, lo = bx(0, 17.7, 0, D0, 3.35); F, Rr, B, Lf = f; P = F.P; c.wall = CM; g = lo + .1
    for q in f: q.zone(0, 0, q.W, lo + .55, 'plain', DST)
    for u in (1.2, 3.7, 12.9, 15.2): window(c, F, u, lo + 1.15, 2.0 if u != 15.2 else 1.6, 1.25, 'win2', 'kit', DKF)
    for q in (Rr, Lf, B): rows(c, q, lo, lo + 3.2, 3.1, 1.5, 1.3, 3.3, 'win2', 'kit', DKF, 1.0)
    fin(f); roof(c, F, D0, lo + 3.35, 3.5, .55, .1, 'tile', RC, hip=(D0 * .5, D0 * .5), fasc=True); gutter(c, B, 0, B.W, lo + 3.05, .5)
    m = 9.65; w = 5.0; H_ = 3.6; G = Frame(W, P(m - w / 2, 0, .75)[[0, 2]], P(m + w / 2, 0, .75)[[0, 2]], P(0, 0, 0)[1], lo + H_, 'harl', CM, .4, 9); G.lo = lo; G.zone(0, 0, w, lo + .55, 'plain', DST); slabdoor(c, G, w / 2 - .85, g + .25, 1.7, 2.3, P6('b3261f'), 2, .35, 1)
    for x in (w / 2 - 1.25, w / 2 + .87): G.box('ashlar', x, x + .38, lo, lo + 2.75, 0, .16, ST, .5, 'flrt', dens=7)
    G.box('ashlar', w / 2 - 1.35, w / 2 + 1.35, lo + 2.75, lo + 3.2, 0, .22, ST, .5, 'flrtu', dens=7); G.box('ashlar', w / 2 - .8, w / 2 + .8, lo + 3.2, lo + 3.42, 0, .14, ST, .5, 'flrt', dens=7); G.finish(); rs = 2.65
    gable(c, G, rs, 'harl', CM); g5 = Frame(W, G.P(0, 0, 0)[[0, 2]], G.P(w, 0, 0)[[0, 2]], P(0, 0, 0)[1], lo + 7, 'harl', CM, .4, 7); g5.box('ashlar', w / 2 - .3, w / 2 + .3, lo + 3.95, lo + 5.1, 0, .05, ST, .5, 'flrtu', dens=7); g5.q('plain', w / 2 - .17, lo + 4.08, w / 2 + .17, lo + 4.97, .055, (.03, .034, .04), .1, dens=7); sign3(c, G, 'oknap', w / 2 - .62, lo + 2.78, 1.24, .4, .23, .3)
    for s_, e in ((-1, 0), (1, w)): W.poly('harl', [G.P(e, 0, 0), G.P(e, 0, -.75), G.P(e, lo + H_, -.75), G.P(e, lo + H_, 0)], CM, dirt=.4, dens=6, two=True)
    bd = -.75 - 3.35 - 1.2; ap = G.P(w / 2, lo + H_ + rs + .08, .2); ab = G.P(w / 2, lo + H_ + rs + .08, bd - 2.2)
    for s_, e in ((-1, -.25), (1, w + .25)): v_ = lo + H_ - .25 * rs / (w / 2) + .08; tri_(c, up_([G.P(e, v_, .2), G.P(e, v_, -1.6), ab, ap]), 'tile', RC, 6); tri_(c, [G.P(e, v_ - .2, .2), G.P(e, v_, .2), ap, G.P(w / 2, lo + H_ + rs - .14, .2)], 'trim', P6('5a5048'), 6)
    for i in range(3): G.box('plain', w / 2 - 1.5, w / 2 + 1.5, -.4, lo + .26 - .15 * i, 0, .8 + .34 * i, P6('a9a69e'), .5, 'flrt', dens=6)
    for x in (w / 2 - 1.5, w / 2 + 1.5): W.cyl('metal', G.P(x, lo + 1.1, .2), G.P(x, lo + .75, 1.5), .022 * S, .022 * S, (.05, .05, .055), 6, dens=4); [W.cyl('metal', G.P(x, 0, d), G.P(x, lo + h, d), .022 * S, .022 * S, (.05, .05, .055), 6, dens=4) for d, h in ((.2, 1.1), (1.5, .75))]
    h, _, l2 = bx(wb[0], wb[1], D0, wb[2], 3.1)
    for q in h[1:]: q.zone(0, 0, q.W, lo + .55, 'plain', DST); rows(c, q, lo, lo + 3.0, 2.9, 1.5, 1.3, 3.2, 'win2', 'kit', DKF, 1.0)
    fin(h); pitched(c, h, lo + 3.1, min(2.9, (wb[1] - wb[0]) * .24), 'tile', RC, .4, 't', vcol=DKF); c.xm and lights(c, F, .1, F.W - .1, lo + 3.2, .5); return c
LANDM[1093253437] = l_napier
# ---------------------------------------- the row of shops: the KeyStore in blue and yellow, the takeaway, a shuttered unit, the barber and the chip shop, between rough stone ends
def l_okrow(c):
    b = c.b; W = c.w; n = np.array([-.46, .888]); n = n / np.linalg.norm(n); c.b = b = dict(b, rc=None, d=n); c.U = np.array([n[1], -n[0]]); a0, a1, t0, t1 = bbox(c); RB, BLU, MUS = P6('a39a8a'), P6('1f3f9e'), P6('c99433'); f, y, lo = c.box4(a0, a1, t0, t1, 3.45, 'rubble', RB); F, Rr, B, Lf = f; L = F.W; u = L / 7
    F.zone(0, 0, L, lo + 3.45, 'plain', P6('cfd0cc')); KS = dict(fr=BLU, sc=BLU, ins='imkt', lit=.8, stall=.55, fh=.62, h=2.5)
    for i in range(3): unit(c, F, i * u + .12, (i + 1) * u - .12, lo, 'okkey', door='r' if i == 0 else '', n=4, **KS)
    unit(c, F, 3 * u + .1, 4 * u - .1, lo, 'okdar', h=2.5, fh=.62, fr=MUS, sc=MUS, ins='icafe', lit=.6, lc=WRM, stall=1.0, door='r', dcol=MUS, face=('plain', MUS)); unit(c, F, 4 * u + .1, 5 * u - .1, lo, None, h=2.5, fh=.72, col=P6('dfe0dc'), shut='all', sh=P6('8b9399'), stall=.3)
    unit(c, F, 5 * u + .1, 6 * u - .1, lo, 'oksam', h=2.4, fh=.8, fr=(.03, .031, .036), ins='ibarber', lit=.7, stall=.5, door='r', sc=P6('e6e6e2'), face=('plain', P6('e2e2de'))); unit(c, F, 6 * u + .1, 7 * u - .1, lo, 'okfish', h=2.4, fh=.8, fr=DKG, ins='icafe', lit=.7, lc=WRM, stall=.45, door='m', sc=P6('3a4046'), face=('plain', P6('3a4046')))
    [B.holes and None for _ in (0,)]; [door(c, B, B.W * (i + .5) / 7, lo + .1, .95, 2.05, P6('5a6066'), 5, True) for i in range(7)]; [window(c, B, B.W * (i + .5) / 7 + 1.3, lo + 1.5, .9, .8, 'win1', 'kit') for i in range(7)]
    fin(f); F.box('trim', -.25, L + .25, lo + 3.3, lo + 3.62, -.2, .75, P6('d5d6d2'), .4, 'flrtu', dens=6); flat(c, f, lo + 3.35, .2, P6('8e8f8b')); g5 = F.P
    for x0 in (6 * u + .5,): letters(c, F, 'GOLDEN CHIP', 'Poppins', x0 + .1, lo + 3.78, .66, .32, P6('d9b25a'), 1, thick=.07, maxw=3.9); [W.cyl('trim', g5(x0 + e, lo + 3.5, .3), g5(x0 + e, lo + 4.2, .3), .02 * S, .02 * S, (.06, .06, .065), 5, dens=3) for e in (.3, 3.6)]
    for x in (6.35 * u, 6.7 * u): W.cyl('metal', g5(x, lo + 3.4, -3.5), g5(x, lo + 4.9, -3.5), .17 * S, .17 * S, (.42, .43, .44), 9, dens=5); W.cyl('metal', g5(x, lo + 4.9, -3.5), g5(x, lo + 5.15, -3.5), .28 * S, .24 * S, (.42, .43, .44), 9, dens=5)
    c.xm and lights(c, F, .1, L - .1, lo + 3.3, .78); return c
LANDM[1093253433] = l_okrow
# ---------------------------------------- the chemist: a low flat-roofed shop end-on to the road
def l_okphm(c):
    a0, a1, t0, t1 = bbox(c); SL, CR_ = P6('3c5258'), P6('d9d3c4'); f, y, lo = c.box4(a0, a1, t0, t1, 3.1, 'harl', CR_); F = f[0]; L = F.W; F.zone(0, 0, L, lo + 3.1, 'plain', SL); unit(c, F, .2, L - .2, lo, None, h=2.45, fh=.5, col=SL, fr=(.55, .56, .56), sc=SL, ins='iclass', lit=.7, stall=.45, door='r', n=4); letters(c, F, 'LIGHTBURN PHARMACY', 'Poppins', .45, lo + 2.62, .36, .18, P6('e6ecea'), 1, thick=.02, maxw=L - .9)
    for q in f[1:]: rows(c, q, lo, lo + 3.0, 2.9, 1.2, .9, 5.0, 'win1', 'kit', UP, 1.5)
    fin(f); flat(c, f, lo + 2.95, .25, P6('8e9290'), (.42, .43, .43)); c.xm and lights(c, F, .1, L - .1, lo + 3.1, .2); return c
LANDM[9100000021] = l_okphm
# ---------------------------------------- Kilpatrick Court: brown brick flats with a pend through them, tiled canopies over the doors and red railings in front
def canop6(c, F, u0, u1, v, rc, d=1.25):
    P = F.P; W = c.w; W.poly('tile', [P(u0, v, d), P(u1, v, d), P(u1, v + .78, 0), P(u0, v + .78, 0)], rc, dirt=.45, dens=8); F.box('trim', u0, u1, v - .16, v, d - .08, d, P6('3a2a22'), .3, 'flrtu', dens=6); W.poly('trim', [P(u0, v - .02, 0), P(u1, v - .02, 0), P(u1, v - .02, d), P(u0, v - .02, d)], P6('8a8378'), dens=5)
    for u, s_ in ((u0, -1), (u1, 1)): t = [P(u, v, 0), P(u, v, d), P(u, v + .78, 0)]; W.poly('brick', t if s_ < 0 else t[::-1], F.col, dens=6, two=True)
def l_kilct(c):
    """from the pend at the east end: two storeys over the way in, three storeys with a gable in the middle, two storeys down to the Ettrick"""
    a0, a1, t0, t1 = bbox(c); W = c.w; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); BR, RC, FR, ST, RED = PB('c98f5c')[0], P6('4b4239'), P6('2f241e'), P6('9a8f7c'), P6('8c2f2b'); D_ = 9.0; r = c.r
    q0 = (np.array([-1865.9, -119.1]) - c.b['cen']) @ c.U / S; X = lambda u: q0 + u; c.wall = BR
    def quoin(F, lo, h):                                                       # rough stone corners
        for k in range(int(h / .42)): F.box('rubble', -.02, .34 + .14 * (k % 2), lo + .42 * k, lo + .42 * k + .40, 0, .03, ST, .5, 'flrt', dens=5); F.box('rubble', F.W - .34 - .14 * (k % 2), F.W + .02, lo + .42 * k, lo + .42 * k + .40, 0, .03, ST, .5, 'flrt', dens=5)
    # over the pend: brick storey on a concrete beam, open underneath
    f, _, lo = c.box4(X(0), X(7.3), t1 - D_, t1, 5.5, 'brick', BR, y=y); F, Rr, B, Lf = f
    for G in (F, B): u0, u1 = (1.0, 5.2) if G is F else (2.1, 6.3); G.holes += [(u0, 0, u1, lo + 2.6)]; (G is F) and G.holes.append((5.75, 0, 6.95, lo + 2.5)); G.zone(0, lo + 2.45, G.W, lo + 3.0, 'plain', P6('8d8980'))
    DK_ = (.05, .043, .036); [W.poly('brick', z, tuple(.6 * v for v in BR), dens=5, two=True) for z in ([F.P(1.0, 0, 0), F.P(1.0, 0, -D_), F.P(1.0, lo + 2.6, -D_), F.P(1.0, lo + 2.6, 0)], [F.P(5.2, 0, 0), F.P(5.2, 0, -D_), F.P(5.2, lo + 2.6, -D_), F.P(5.2, lo + 2.6, 0)])]; W.poly('plain', [F.P(1.0, lo + 2.6, 0), F.P(5.2, lo + 2.6, 0), F.P(5.2, lo + 2.6, -D_), F.P(1.0, lo + 2.6, -D_)], P6('7c776c'), dens=5, two=True); F.q('plain', 5.75, 0, 6.95, lo + 2.5, -1.6, DK_, .3, dens=5)
    for G in (F, B): [window(c, G, u, lo + 3.75, w, 1.15, 'win3' if w > 1.3 else 'win2', 'live', FR) for u, w in ((1.7, 1.7), (4.4, 1.0), (6.1, .8))]
    fin(f); roof(c, F, D_, lo + 5.5, 2.3, .4, .1, 'tile', RC, hip=(D_ / 2, 0), vcol=FR, fasc=True); gutter(c, B, 0, 7.3, lo + 5.3, .4)
    # three storeys
    f, _, lo = c.box4(X(7.3), X(23.9), t1 - D_ - .2, t1 + .35, 8.3, 'brick', BR, y=y); F, Rr, B, Lf = f
    for G in (F, B):
        for s_ in range(3): [window(c, G, u, lo + 1.0 + 2.72 * s_, w, 1.25, 'win2' if w > 1.2 else 'win1', r.choice(['live', 'bed', 'kit']), FR) for u, w in ((1.0, 1.0), (6.2, 1.6), (8.8, 1.6), (14.4, 1.0))]
    for u in (3.0, 12.5): door(c, F, u, lo + .12, 1.0, 2.1, P6('33261f'), 2, True)
    quoin(F, lo, 8.2); [quoin(G, lo, 8.2) for G in (Rr, Lf)]; fin(f); canop6(c, F, 2.2, 6.0, lo + 2.45, RC); canop6(c, F, 10.3, 14.1, lo + 2.45, RC); roof(c, F, D_ + .55, lo + 8.3, 2.0, .35, .1, 'tile', RC, hip=(2.5, 2.5), vcol=FR, fasc=True, breaks=((5.7, 11.0),)); gutter(c, B, 0, B.W, lo + 8.1, .35)
    w0, w1, H3 = 5.9, 10.8, lo + 8.3; W.poly('brick', [F.P(w0, H3 - .05, .03), F.P(w1, H3 - .05, .03), F.P(w1, H3 + .35, .03), F.P((w0 + w1) / 2, H3 + 1.9, .03), F.P(w0, H3 + .35, .03)], BR, dirt=.4, dens=7); m = (w0 + w1) / 2
    for s_, e in ((-1, w0 - .15), (1, w1 + .15)): tri_(c, up_([F.P(e, H3 + .28, .2), F.P(m, H3 + 2.0, .2), F.P(m, H3 + 2.0, -4.6), F.P(e, H3 + .28, -.9)]), 'tile', RC, 6); tri_(c, [F.P(e, H3 + .10, .2), F.P(e, H3 + .28, .2), F.P(m, H3 + 2.0, .2), F.P(m, H3 + 1.82, .2)], 'trim', FR, 6)
    # two storeys down to the pub
    e1 = a1 - q0 - .05; f, _, lo = c.box4(X(23.9), X(e1), t1 - D_, t1, 5.5, 'brick', BR, y=y); F, Rr, B, Lf = f; L = F.W
    for G in (F, B): [window(c, G, u, lo + 1.0 + 2.72 * s_, w, 1.25, 'win3' if w > 1.5 else 'win1', r.choice(['live', 'bed', 'kit']), FR) for s_ in (0, 1) for u, w in ((.9, .95), (5.6, 1.7), (8.6, 1.7), (13.9, 1.0)) if u + w < G.W - .3 and not (G is F and s_ == 0 and w > 1.5 and u < 6)]
    window(c, F, 5.9, lo + 1.0, .9, 1.25, 'win1', 'kit', FR); door(c, F, 4.3, lo + .12, 1.0, 2.1, P6('33261f'), 2, True); door(c, F, 12.3, lo + .12, 1.0, 2.1, P6('8c2f2b'), 2, True); quoin(Rr, lo, 5.4); fin(f); canop6(c, F, 3.2, 7.0, lo + 2.45, RC); canop6(c, F, 10.6, 14.8 if L > 15.2 else L - .2, lo + 2.45, RC); roof(c, F, D_, lo + 5.5, 2.3, .4, .1, 'tile', RC, hip=(0, D_ / 2), vcol=FR, fasc=True); gutter(c, B, 0, L, lo + 5.3, .4)
    # red railings between brick piers along the pavement
    G0 = f[0]; base = c.pt(X(7.4), t1 + 2.1), c.pt(X(e1 - .2), t1 + 2.1); R_ = Frame(W, base[0], base[1], G0.P(0, 0, 0)[1], .01, 'brick', BR, .4, 6); n = 7; w_ = R_.W / n; gaps = (1, 2, 4, 5)
    for i in range(n + 1): R_.box('brick', i * w_ - .22, i * w_ + .22, 0, lo + 1.0, -.22, .22, BR, .5, 'fblr', dens=6); R_.box('plain', i * w_ - .27, i * w_ + .27, lo + 1.0, lo + 1.1, -.27, .27, P6('a59a86'), .5, 'fblrtu', dens=5)
    for i in range(n):
        x0, x1 = i * w_ + .22, (i + 1) * w_ - .22; k = 3
        if i in gaps: x1 = x1 - 1.15
        [W.cyl('trim', R_.P(x0, lo + v, 0), R_.P(x1, lo + v, 0), .022 * S, .022 * S, RED, 5, dens=3, occ=False) for v in (.25, .85)]; [W.cyl('trim', R_.P(x0 + (x1 - x0) * j / k, lo + .05, 0), R_.P(x0 + (x1 - x0) * j / k, lo + .9, 0), .022 * S, .022 * S, RED, 5, dens=3, occ=False) for j in range(k + 1)]
        for j in range(k): p, q = x0 + (x1 - x0) * j / k, x0 + (x1 - x0) * (j + 1) / k; [W.cyl('trim', R_.P(p, lo + a, 0), R_.P(q, lo + b, 0), .012 * S, .012 * S, RED, 4, dens=2, occ=False) for a, b in ((.25, .85), (.85, .25))]
        W.solids.append([list(map(float, R_.P(x0, 0, 0)[[0, 2]])), list(map(float, R_.P(x1, 0, 0)[[0, 2]]))])
    # the wing that runs back from the road
    for (p, q, v, w) in sorted(c.R, key=lambda z: -(z[1] - z[0]) * (z[3] - z[2])):
        w = min(w, t1 - D_ - .1)
        if w - v < 2.5 or q - p < 3: continue
        g, _, l2 = c.box4(p, q, v, w, 5.3, 'brick', BR, y=y)
        for G in g: n = max(1, round(G.W / 3.4)); [window(c, G, G.W * (i + .5) / n - .65, l2 + 1.0 + 2.7 * s_, 1.3, 1.2, 'win2', r.choice(['live', 'bed', 'kit']), FR) for i in range(n) for s_ in (0, 1)]
        fin(g); pitched(c, g, l2 + 5.3, min(2.2, min(q - p, w - v) * .28), 'tile', RC, .35, 's' if q - p > w - v else 't', vcol=FR)
    return c
LANDM[1157306768] = l_kilct
# ---------------------------------------- the brick flats at the corner of Glebe Court: a pale top storey, two bays under little gables, lower wings
def l_glebe(c):
    a0, a1, t0, t1 = bbox(c); W = c.w; y = min(q[2] for q in c.b['seg']); c.b = dict(c.b, rc=None); BR, PL, RC, FR = PB('b5846c')[0], P6('cdcac3'), P6('4a3f38'), P6('32221d'); r = c.r; L = a1 - a0; k = L / 27.6; D_ = min(t1 - t0, 9.6); c.wall = BR
    for u0, u1, H_, hp in ((0, 4.3 * k, 5.7, (D_ / 2, 0)), (19.3 * k, L, 5.7, (0, D_ / 2)), (4.3 * k, 19.3 * k, 8.7, (3., 3.))):
        f, _, lo = c.box4(a0 + u0, a0 + u1, t1 - D_ + (.5 if H_ < 6 else 0), t1 - (.5 if H_ < 6 else 0), H_, 'brick', BR, y=y); F, Rr, B, Lf = f; tall = H_ > 6; n = 3 if tall else 2; wd = F.W
        for G in f: G.zone(0, lo + 2.72, G.W, lo + 2.92, 'brick', tuple(.72 * v for v in BR)); tall and (G.zone(0, lo + 6.0, G.W, lo + 8.8, 'harl', PL), G.zone(0, lo + 5.75, G.W, lo + 6.0, 'brick', tuple(.72 * v for v in BR)))
        us = ((.9, 1.1), (2.7, 1.5)) if u0 == 0 else ((1.2, 1.9), (4.9, 1.3)) if not tall else ((4.6, 1.2), (9.0, 1.2))
        for s_ in range(n): [window(c, F, u * k, lo + 1.0 + 2.75 * s_, w, 1.35, 'win2', r.choice(['live', 'bed', 'kit']), FR) for u, w in us]
        for G in f[1:]: m = max(1, round(G.W / 3.8)); [window(c, G, G.W * (i + .5) / m - .6, lo + 1.0 + 2.75 * s_, 1.2, 1.3, 'win2', r.choice(['live', 'bed', 'kit']), FR) for i in range(m) for s_ in range(n)]
        if tall:
            for x0, w in ((.15, 2.9), (11.0 * k, 2.6)):
                P = F.P; g = Frame(W, P(x0, 0, .85)[[0, 2]], P(x0 + w, 0, .85)[[0, 2]], P(0, 0, 0)[1], lo + 8.9, 'brick', BR, .4, 8); g.lo = lo; sd = [Frame(W, P(x0, 0, 0)[[0, 2]], P(x0, 0, .85)[[0, 2]], P(0, 0, 0)[1], lo + 8.9, 'brick', BR, .4, 7), Frame(W, P(x0 + w, 0, .85)[[0, 2]], P(x0 + w, 0, 0)[[0, 2]], P(0, 0, 0)[1], lo + 8.9, 'brick', BR, .4, 7)]
                for z in (g, *sd): z.zone(0, lo + 6.05, z.W, lo + 9.5, 'harl', PL)
                keep = c.me; c.me = Polygon()
                for s_ in range(3): window(c, g, .22, lo + .95 + 2.75 * s_, w - .44, 1.45, 'win3', r.choice(['live', 'bed']), FR); g.box('trim', .05, w - .05, lo + .8 + 2.75 * s_, lo + .95 + 2.75 * s_, 0, .06, FR, .3, 'flrtu', dens=5)
                c.me = keep; [z.finish() for z in (g, *sd)]; W.poly('harl', [g.P(0, lo + 8.9, 0), g.P(w, lo + 8.9, 0), g.P(w / 2, lo + 10.5, 0)], PL, dens=6)
                for s_, e in ((-1, -.25), (1, w + .25)): tri_(c, up_([g.P(e, lo + 8.72, .3), g.P(w / 2, lo + 10.65, .3), g.P(w / 2, lo + 10.65, -4.2), g.P(e, lo + 8.72, -1.2)]), 'tile', RC, 6); tri_(c, [g.P(e, lo + 8.50, .3), g.P(e, lo + 8.72, .3), g.P(w / 2, lo + 10.65, .3), g.P(w / 2, lo + 10.42, .3)], 'trim', FR, 6)
        fin(f); roof(c, F, F is not None and Rr.W, lo + H_, 2.4, .45, .1, 'tile', RC, hip=hp, vcol=FR, fasc=True); gutter(c, B, 0, B.W, lo + H_ - .2, .45); tall and [pipe(c, F, x, lo, lo + 8.6, FR) for x in (7.2 * k, 14.3 * k)]
    return c
LANDM[1157306766] = l_glebe

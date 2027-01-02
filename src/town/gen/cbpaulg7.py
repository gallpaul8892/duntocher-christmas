# ================================================= the ground round the places reported on New Year's Day: Goldenhill Primary's yards and car park, the play park and wall on New Street, the wooded burn by Old Mill Road, St Eunan's garden wall (exec'd after cbpaulg6.py)
def airp(cx, cz, k=.1393): return lambda *q: [(cx + (a - 640) * k, cz + (b - 426.5) * k) for a, b in q]
GS = airp(469.2, 55.1); NS = airp(-5.5, 70.9); EU = airp(722.1, 847.0)
_RST = {}
def _rest(g):
    k = g.wkb
    if k not in _RST: b = sbox(*g.buffer(2).bounds); _RST[k] = g.buffer(0).difference(unary_union([P[n].intersection(b) for n in ('ROAD', 'WALK', 'BL')]))
    return _RST[k]
GYD = Polygon(GS((462, 300), (470, 262), (500, 236), (532, 215), (560, 190), (612, 168), (690, 178), (840, 160), (930, 162), (952, 205), (980, 250), (1000, 300), (985, 322), (935, 345), (905, 385), (880, 455), (945, 470), (905, 490), (850, 545), (822, 560), (812, 590), (740, 603), (640, 603), (600, 560), (600, 470), (570, 440), (520, 440), (475, 425), (450, 380), (452, 340))).buffer(1.2).buffer(-1.2)
GRD = LineString(GS((1100, 640), (1102, 560), (1100, 505), (1082, 466), (1045, 446), (995, 458), (945, 494), (895, 530), (850, 548))); GBAY = LineString(GS((1070, 458), (1045, 446), (995, 458), (945, 494), (895, 530), (862, 545))); GCP = unary_union([GRD.buffer(3.0, cap_style=2), GBAY.buffer(7.6, cap_style=2), Polygon(GS((1058, 512), (1088, 512), (1088, 612), (1058, 612)))])
GPLZ = Polygon(GS((806, 456), (945, 470), (905, 490), (850, 545), (822, 530))); GOV = [(Polygon([(925 + 42 * math.cos(t) * .94 + 24 * math.sin(t) * .34, 310 - 42 * math.cos(t) * .34 + 24 * math.sin(t) * .94) for t in np.linspace(0, 2 * math.pi, 29)[:-1]]), (.075, .330, .500)), (Polygon([(475, 395), (480, 365), (500, 358), (502, 385), (520, 405), (552, 408), (540, 425), (505, 426), (482, 415)]), (.080, .330, .480)), (Polygon([(484, 372), (496, 366), (498, 392), (512, 410), (530, 414), (515, 421), (494, 412)]), (.55, .46, .10))]; GOV = [(Polygon(GS(*list(g.exterior.coords)[:-1])), c) for g, c in GOV]
GGD = Polygon(GS((898, 405), (905, 380), (940, 360), (985, 372), (1000, 400), (985, 428), (945, 436), (908, 430))); GGN = Polygon(GS((540, 212), (565, 194), (612, 178), (690, 190), (745, 200), (720, 232), (660, 240), (600, 236), (560, 226)))
def goldpre(s):
    s.clear += [GYD, GCP, GPLZ]; s.surf.append(('tar', _rest(GYD), (.265, .215, .180), -2)); s.surf.append(('tar', _rest(GCP), (.150, .148, .146), -3)); s.surf.append(('slab', _rest(GPLZ), (.400, .385, .350), -4)); s.surf.append(('grass', _rest(GGN), (.092, .120, .042), -4)); s.surf.append(('grass', _rest(GGD), (.085, .110, .040), -4)); [s.surf.append(('mono', _rest(g), c, -5 - i)) for i, (g, c) in enumerate(GOV)]
def goldthings(s):
    rr = random.Random(5); s.trees[:] = [t for t in s.trees if not (GYD.buffer(1).contains(Point(t[1], t[2])) or GCP.buffer(1.2).contains(Point(t[1], t[2])))]
    near = lambda p: GRD.interpolate(GRD.project(Point(*p)))
    for i, p in enumerate(GS((918, 500), (932, 488), (947, 477), (967, 465), (988, 450), (1003, 441), (1021, 431), (1038, 429), (1052, 429), (1068, 431), (871, 556), (887, 561), (901, 565), (915, 566), (945, 553), (960, 546), (975, 535), (990, 524), (1005, 514), (1019, 505), (1072, 540), (1072, 570), (1072, 592))):
        q = near(p); d = np.array([q.x, q.y]) - np.array(p); d /= np.linalg.norm(d); e = np.array([q.x, q.y]) - d * 5.35; s.car(e, d * (1 if rr.random() < .35 else -1), random.Random(i * 17 + 3))
    for t in np.arange(1.5, GBAY.length, 1.78):                                 # the bays either side
        a = GBAY.interpolate(t); b = GBAY.interpolate(min(GBAY.length, t + .3)); u = np.array([b.x - a.x, b.y - a.y]); u /= np.linalg.norm(u) + 1e-9; n = np.array([-u[1], u[0]]); c = np.array([a.x, a.y])
        for sg in (1, -1): z = [c + n * sg * 3.15 - u * .05, c + n * sg * 6.9 - u * .05, c + n * sg * 6.9 + u * .05, c + n * sg * 3.15 + u * .05]; GCP.contains(Point(*(c + n * sg * 6))) and s.inside(*(c + n * sg * 5)) and paint(s, z, WHT, .35)
    o = np.array(GS((862, 372))[0]); u = np.array([.80, -.60]); v = np.array([.60, .80]); L = lambda a, b: (lambda A, B: (lambda w: s.inside(*((A + B) / 2)) and paint(s, [A - w, B - w, B + w, A + w], WHT, .3))(np.array([-(B - A)[1], (B - A)[0]]) / np.linalg.norm(B - A) * .04))(o + u * a[0] + v * a[1], o + u * b[0] + v * b[1]); R_ = [(-5.2, -3.1), (5.2, -3.1), (5.2, 3.1), (-5.2, 3.1)]; [L(p, q) for p, q in zip(R_, R_[1:] + R_[:1])]; L((0, -3.1), (0, 3.1)); cc = [(1.1 * math.cos(t), 1.1 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 17)]; [L(p, q) for p, q in zip(cc, cc[1:])]
    for g, n in ((GGD, 22), (GGN, 30)):
        x0, z0, x1, z1 = g.bounds
        for i in range(n): p = (rr.uniform(x0, x1), rr.uniform(z0, z1)); g.buffer(-.5).contains(Point(p)) and s.inside(*p) and s.bush.append((i % 2, p[0], p[1], rr.uniform(.6, 1.2)))
    for p, k, h in (((905, 540), 2, 4.5), ((1060, 495), 0, 5), ((990, 575), 6, 4.5), ((1145, 560), 2, 6), ((880, 590), 2, 4)): s.free_tree(GS(p)[0], k, h)
    s.panels('rail', [np.array(p) for p in GS((812, 592), (822, 606), (1078, 618))], 1.0, 2., (.10, .105, .11)); p = GS((950, 395))[0]; s.inside(*p) and s.thing('shed', np.array(p), np.array([.9, .4]), S, (.16, .10, .06))
NPK = Polygon(NS((450, 402), (470, 382), (540, 375), (625, 368), (632, 385), (600, 402), (520, 417), (458, 430))).buffer(.6).buffer(-.2); NWL = [np.array(p, float) for p in NS((436, 459), (500, 446), (560, 434), (625, 417))]; NOR7 = Polygon(NS((425, 345), (640, 335), (648, 425), (425, 470)))
_pan7 = Tile.panels
def _panels7(s, name, pts, *a, **k):
    if name == 'rail' and NOR7.intersects(LineString([tuple(p[:2]) for p in pts])):
        for p, q in zip(pts, pts[1:]):
            if not NOR7.contains(Point((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)): _pan7(s, name, [p, q], *a, **k)
        return
    return _pan7(s, name, pts, *a, **k)
Tile.panels = _panels7
_pg7 = playgrounds
def playgrounds(s):
    global PLAYG; k = PLAYG; PLAYG = [g for g in k if g.centroid.distance(NPK.centroid) > 14]; _pg7(s); PLAYG = k
_pk7 = playpark
def playpark(s, pg, i): return None if pg.centroid.distance(NPK.centroid) < 14 else _pk7(s, pg, i)
_BRN = unary_union([LineString([tuple(p) for p in q if 20 < p[0] < 175 and 30 < p[1] < 182]) for q, w, b, n in hgt.BURNS if 'Duntocher' in n and sum(20 < p[0] < 175 and 30 < p[1] < 182 for p in q) > 3]); BWD = _BRN.buffer(6.6).difference(_BRN.buffer(1.75)).difference(unary_union([P['ROAD'], P['WALK']]).buffer(1.0))
EWL = [np.array(p, float) for p in EU((519, 478), (522, 540), (545, 576), (592, 602), (626, 592))]; EW2 = [np.array(p, float) for p in EU((652, 585), (700, 568), (845, 520))]; EGR = Polygon(EU((521, 470), (524, 540), (547, 574), (592, 599), (628, 589), (700, 565), (845, 518), (830, 470), (700, 500), (625, 520), (560, 520), (548, 470)))
_pre71, _things71 = paulpre, paulthings
def paulpre(s):
    _pre71(s)
    if GYD.union(GCP).intersects(s.big): goldpre(s)
    if NPK.intersects(s.big): s.clear.append(NPK); s.surf.append(('tar', _rest(NPK), (.052, .054, .060), -2))
    if EGR.intersects(s.big): s.surf.append(('grass', _rest(EGR), (.088, .125, .040), -3))
def paulthings(s):
    _things71(s)
    if GYD.union(GCP).buffer(12).intersects(s.big): goldthings(s)
    if NPK.buffer(8).intersects(s.big):
        s.wall(NWL, .75, .42, 'rubble2', (.20, .165, .115), (.24, .205, .155)); u = np.array([.975, -.22]); [s.inside(*p) and s.thing(nm, np.array(p), u) for nm, p in (('swing', NS((590, 385))[0]), ('slide', NS((530, 394))[0]), ('bench', NS((485, 408))[0]))]
    thicket(s, BWD, 71, 3.0, (6, 9), (0, 2, 6, 2), .6)
    if EGR.buffer(6).intersects(s.big):
        for w in (EWL, EW2): s.wall(w, .8, .32, 'brick', (.215, .125, .082), (.17, .11, .075)); s.panels('rail', w, .85, 2., (.045, .046, .048), lift=.8 * S)
        rr = random.Random(9); z = list(EGR.buffer(-1.2).exterior.coords)
        for i in range(0, len(z), 2): p = z[i]; s.inside(*p) and rr.random() < .55 and s.bush.append((i % 2, float(p[0]), float(p[1]), rr.uniform(.7, 1.2)))
        for p, k, h in ((EU((668, 540))[0], 4 if 0 else 5, 6.5), (EU((800, 505))[0], 2, 6)): s.free_tree(p, k, h)

# the island in the middle of Kilbowie Road by the roundabout: kerbed and paved, let down where the crossing goes over, and the left-hand light stands on it
KISL = [(461.9, 493.3, 497.4), (465.9, 493.3, 497.2), (466.0, 493.3, 497.2), (468.9, 493.3, 497.05), (469.0, 493.3, 497.05), (473.0, 493.45, 496.8), (477.0, 493.65, 496.5), (482.0, 494.0, 496.0), (486.6, 494.5, 495.2)]; KISP = Polygon([(a, z) for z, a, b in KISL] + [(b, z) for z, a, b in KISL[::-1]])
sigfix = lambda q: np.array([496.35, 470.0]) if KISP.buffer(1.6).contains(Point(q)) and 463 < q[1] < 474 else q
def kisland(s):
    W = s.w; h_ = lambda z: .02 if 465.95 < z < 468.95 else .13
    for (z0, a0, b0), (z1, a1, b1) in zip(KISL, KISL[1:]):
        if z1 - z0 < .2 or not s.inside((a0 + b0) / 2, (z0 + z1) / 2): continue
        h = h_((z0 + z1) / 2); n = max(1, int((z1 - z0) / 1.3)); CT = (.30, .215, .175) if h < .1 else (.215, .21, .20); KC = (.33, .325, .31)
        for i in range(n):
            t = lambda k, e0, e1: e0 + (e1 - e0) * k / n; y = lambda x, z, d=h: (float(x), float(s.yoff(x, z)) + d, float(z)); za, zb = t(i, z0, z1), t(i + 1, z0, z1); aa, ab, ba, bb = t(i, a0, a1), t(i + 1, a0, a1), t(i, b0, b1), t(i + 1, b0, b1)
            W.poly('plain', [y(aa + .1, za), y(ab + .1, zb), y(bb - .1, zb), y(ba - .1, za)], CT, dirt=.4, dens=6)
            for p, q, r, t_ in ((aa, ab, aa + .1, ab + .1), (bb, ba, bb - .1, ba - .1)):
                zp, zq = (za, zb) if p == aa and q == ab else (zb, za); W.poly('plain', [y(p, zp), y(q, zq), y(t_, zq), y(r, zp)], KC, dirt=.35, dens=6, two=True); W.poly('plain', [y(p, zp, -.05), y(q, zq, -.05), y(q, zq), y(p, zp)], KC, dirt=.5, dens=6, two=True)
_things72 = paulthings
def paulthings(s):
    _things72(s)
    if KISP.intersects(s.box): kisland(s)

# ================================================= the ground round John Knox Street and Dunedin Terrace (exec'd after cbhelpA.py)
KNXZ = sbox(800, 2070, 1075, 2310); _KR = {r['id']: r['line'] for r in ROADS if r['id'] in (45392377, 97696451)}
JKL = (lambda a, b: LineString(a[:-2] + b[2:]))(*[(lambda c: c if c[0][0] < c[-1][0] else c[::-1])([tuple(p[:2]) for p in _KR[i].coords]) for i in (45392377, 97696451)]); JKB = float(JKL.project(Point(948, 2191)))      # ... and where North Bank Street crosses
def knp(t, o):
    """a point t units along from St Andrews Way towards North Elgin Street, o to the right (south-west) of the middle of the road"""
    p = np.array(JKL.interpolate(t).coords[0][:2]); q = np.array(JKL.interpolate(min(JKL.length, t + 1)).coords[0][:2]) - np.array(JKL.interpolate(max(0, t - 1)).coords[0][:2]); q = q / np.linalg.norm(q); return p + np.array([-q[1], q[0]]) * o, q
kna = lambda ts, o: [knp(t, o)[0] for t in ts]
# boundaries round the new flats and houses: open beds along the street, boards only where the pictures have them
_KOPEN = unary_union([Polygon([(836, 2099.0), (846.8, 2099.0), (851, 2106), (866, 2118.5), (838, 2139), (829, 2128), (829, 2099)]), Polygon([(836.5, 2068), (847, 2068), (847, 2101), (836.5, 2101)]), LineString(kna((8, 33, 60, 100), -4.9)).buffer(1.9), Polygon([(853, 2099), (858, 2095), (874, 2108), (868, 2117)])])
_KGREEN = Polygon([(952, 2192), (1024, 2257), (1001, 2280), (930, 2216.5)])
for _i in range(len(APR)):
    if APR[_i][0].intersects(_KGREEN): APR[_i] = (APR[_i][0].difference(_KGREEN), *APR[_i][1:])
_SAW = next(r for r in ROADS if r['id'] == 1150044448)
def saw(e, o):
    """on St Andrews Way: e units back from the corner of Dunedin Terrace, o out from the middle of the road, + on the side of the flats"""
    l = _SAW['line']; c = l if Point(l.coords[0]).distance(Point(866.7, 2119.3)) < 4 else LineString(list(l.coords)[::-1]); p, q = (np.array(c.interpolate(t).coords[0][:2]) for t in (e, e + .6)); u = (p - q) / .6; return p + np.array([-u[1], u[0]]) * o
_re3 = real_edge
def real_edge(b, l, sty, h, street):
    c = l.centroid
    if KNXZ.contains(c) and (_KOPEN.contains(c) or _KGREEN.contains(c)): return 'none', h
    return _re3(b, l, sty, h, street)
def plate_(s, f, pts, d, col, mat='trim'):
    from shapely.ops import triangulate; s.w.poly(mat, [f.P(x, y, d) for x, y in pts], col, None, .15, dens=6)
def rsign(s, p, v, kind, top=2.5):
    """a road sign on a grey post: 'end' no through road, 'give' give way"""
    if not s.inside(*p): return
    v = np.array(v, float) / np.linalg.norm(v); u = np.array([v[1], -v[0]]); p = np.array(p, float); y = s.gy(*p); f = Frame(s.w, p - u * .5 * S, p + u * .5 * S, y, 1, 'trim', (.3, .3, .31)); f = f if f.N[[0, 2]] @ v > 0 else Frame(s.w, p + u * .5 * S, p - u * .5 * S, y, 1, 'trim', (.3, .3, .31)); G = (.235, .24, .245); s.w.cyl('metal', f.P(.5, -.1, -.05), f.P(.5, top + .05, -.05), .038 * S, .038 * S, G, 7, dens=4); WT, BL_, RD = (.66, .66, .65), (.012, .050, .30), (.46, .02, .025)
    if kind == 'end': q = lambda m, a, b: [(.5 - a, b[0]), (.5 + a, b[0]), (.5 + a, b[1]), (.5 - a, b[1])]; b0 = top - .62; plate_(s, f, q(0, .25, (b0, top)), 0, WT); plate_(s, f, q(0, .235, (b0 + .015, top - .015)), .008, BL_); plate_(s, f, q(0, .045, (b0 + .07, top - .2)), .014, WT); plate_(s, f, q(0, .17, (top - .22, top - .10)), .014, RD); plate_(s, f, q(0, .25, (b0, top))[::-1], -.02, G)
    else: t = lambda k: [(.5, top - .56 + k * 1.15), (.5 + .33 - k, top - k * .6), (.5 - .33 + k, top - k * .6)]; plate_(s, f, t(0), 0, RD); plate_(s, f, t(.085), .008, WT); plate_(s, f, t(0)[::-1], -.02, G)
    s.w.solids.append([[float(p[0] + a), float(p[1] + b)] for a, b in ((-.05, -.05), (.05, -.05), (.05, .05), (-.05, .05))])
def tpole(s, p, h=8.2):
    """a telegraph pole with its steps and insulator ring"""
    if s.inside(*p): y = s.gy(*p); s.w.cyl('trim', (p[0], y - .1, p[1]), (p[0], y + h * S, p[1]), .135 * S, .095 * S, (.095, .075, .058), 8, dirt=.6, dens=4); s.w.cyl('metal', (p[0], y + (h - .45) * S, p[1]), (p[0], y + (h - .28) * S, p[1]), .17 * S, .17 * S, (.14, .14, .145), 8, dens=4); s.w.solids.append([[float(p[0] + a), float(p[1] + b)] for a, b in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))])
def twire(s, p, q, hp=7.9, hq=7.9, sag=.55, n=7):
    """a telephone wire hanging between two points, heights in metres above the ground at each"""
    p, q = np.array(p, float), np.array(q, float); y0, y1 = float(hgt.h1(*p)) + KH + hp * S, float(hgt.h1(*q)) + KH + hq * S; at = lambda t: (*(p + (q - p) * t), y0 + (y1 - y0) * t - 4 * sag * S * t * (1 - t))
    for i in range(n):
        a, b = at(i / n), at((i + 1) / n); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        if s.inside(*m): s.w.cyl('metal', (a[0], a[2], a[1]), (b[0], b[2], b[1]), .013 * S, .013 * S, (.05, .05, .055), 3, dens=2)
def bed(s, pts, w=1.0, sd=1, seed=3, posts=True):
    """a planting bed behind the kerb: bark, low shrubs and the odd timber post"""
    l = LineString(pts); rr = random.Random(seed); s.surf.append(('tar', l.buffer(w / 2 * S, cap_style=2), (.062, .042, .030), -1)); d = .3
    while d < l.length: p = l.interpolate(d); s.inside(p.x, p.y) and s.bush.append((rr.randrange(2), p.x + rr.uniform(-.15, .15), p.y + rr.uniform(-.15, .15), rr.uniform(.38, .72))); d += rr.uniform(.45, .85)
    if posts:
        for d in np.arange(.8, l.length, 2.6): p = l.interpolate(float(d)); s.inside(p.x, p.y) and s.pier((p.x, p.y), np.array([1., 0]), 1.05, 'trim', (.33, .24, .15), .09)
def stake(s, p, h=4.2):
    """a young street tree between two stakes"""
    s.free_tree(tuple(p), 6, h)
    for a in (-.32, .32):
        q = (p[0] + a, p[1] + .05); s.inside(*q) and s.w.cyl('trim', (q[0], s.gy(*q) - .05, q[1]), (q[0], s.gy(*q) + 1.35 * S, q[1]), .04 * S, .04 * S, (.40, .28, .16), 5, dens=4)
def heras(s, a, b):
    """mesh site fencing on concrete feet, each panel a little out of line"""
    L = np.linalg.norm(b - a); n = max(1, round(L / (3.45 * S))); u = (b - a) / L; v = np.array([-u[1], u[0]]); GV = (.30, .31, .32); rr = random.Random(9)
    for i in range(n):
        p = a + u * (i + .03) * L / n + v * rr.uniform(-.16, .16); q = a + u * (i + .97) * L / n + v * rr.uniform(-.16, .16); m = (p + q) / 2
        if not s.inside(*m): continue
        yp, yq = s.gy(*p), s.gy(*q); at = lambda t, h: (p[0] + (q[0] - p[0]) * t, yp + (yq - yp) * t + h * S, p[1] + (q[1] - p[1]) * t); cy = lambda a_, b_, r, k=5: s.w.cyl('metal', a_, b_, r * S, r * S, GV, k, dens=2)
        cy(at(0, .05), at(0, 2.0), .021); cy(at(1, .05), at(1, 2.0), .021); cy(at(0, 1.98), at(1, 1.98), .019); cy(at(0, .2), at(1, .2), .019); [cy(at(t, .2), at(t, 1.98), .006, 3) for t in np.linspace(.05, .95, 15)]; [cy(at(0, h), at(1, h), .006, 3) for h in (.65, 1.1, 1.55)]
        for t in (0, 1): f = at(t, 0); s.w.cyl('plain', (f[0], f[1] - .02, f[2]), (f[0], f[1] + .11 * S, f[2]), .2 * S, .2 * S, (.20, .195, .185), 6, dens=3)
        s.w.solids.append([list(map(float, p)), list(map(float, q))])
BARN, GREYF, BRNF = (.40, .29, .18), (.135, .150, .165), (.135, .090, .060)
def knoxpre(s):
    W = s.w; cut = lambda g: g.buffer(0).difference(unary_union([P['ROAD'], P['WALK']])).difference(P['BL'])
    s.surf += [('grass', cut(_KGREEN), (.080, .108, .036), -.5), ('tar', cut(Polygon([(951, 2192), (1023, 2256.6), (1027, 2252.8), (954.6, 2187.6)])), (.118, .113, .106), 2), ('tar', cut(Polygon([(1024.6, 2256.0), (1050, 2227.5), (1045.4, 2224.4), (1021, 2251)])), (.118, .113, .106), 2)]
    for cen, sg in (((1001.8, 2259.8), -1), ((976.7, 2237.6), -1), ((951.7, 2215.2), 1)):           # slabs to the close doors
        u, d = np.array([.756, .6545]), np.array([-.6545, .756]); q = np.array(cen) + u * sg * 2.45 * S - d * 6.3 * S; s.surf.append(('slab', LineString([tuple(q), tuple(q - d * 8.)]).buffer(.62, cap_style=2).difference(unary_union([P['ROAD'], P['WALK']])), (.20, .195, .185), -1))
    for g in (Polygon([(847, 2109.5), (851.5, 2106.5), (865.3, 2118), (861, 2121), (859.5, 2119.2)]), Polygon([(841.6, 2114.2), (846.8, 2109), (850.3, 2106.8), (846, 2107.6), (832, 2108.4), (832, 2116)]), Polygon([(852.4, 2097.6), (855.7, 2100.7), (870, 2113.4), (873, 2116), (871, 2117), (851.5, 2100)]), Polygon([(853, 2094.6), (860.4, 2095.4), (855.8, 2100.6), (851.4, 2098.4)])): s.surf.append(('grass', cut(g), (.085, .122, .036), -.5))
    # St Andrews Way: beds behind the pavement, staked trees, a clipped hedge, boards from the gable
    bw = _SAW['w'] + 1.95 * S; bed(s, [tuple(saw(e, bw + .42)) for e in np.linspace(5.2, 15.5, 8)], .8, seed=5); bed(s, [(847.0, 2108.4), (844, 2108.6), (840.6, 2108.8)], seed=6); bed(s, [tuple(saw(e, -bw - .42)) for e in np.linspace(5.5, 21.5, 11)], .8, seed=7); s.hedge([np.array(p) for p in ((839.2, 2109.3), (834.5, 2109.6), (829.8, 2109.9))], 1.55, random.Random(4)); s.hedge([np.array(p) for p in ((860.0, 2094.7), (853.5, 2094.5))], 2.0, random.Random(4)); s.panels('tim', [(837.2, 2099.9), (829.4, 2100.3), (829.4, 2090.5)], 1.75, 1.8, BARN)
    # Dunedin Terrace: boards by the grey gable, a clipped hedge before the clad flats, then a dwarf wall and rails as far as the works
    s.panels('tim', kna(np.linspace(27.5, 33.5, 3), -4.95), 1.55, 1.8, (.24, .20, .16)); s.hedge(kna(np.linspace(41, 62.5, 6), -4.95), 1.45, random.Random(4)); s.hedge(kna(np.linspace(63.5, 77, 4), -5.05), 1.9, random.Random(5)); q = kna(np.linspace(79, 88.5, 4), -5.0); s.wall(q, .85, .3, 'brick', (.15, .105, .085), (.19, .17, .15), dirt=.9); s.panels('rail', q, .8, 2., (.16, .16, .17), lift=.85 * S); q = kna(np.linspace(91.5, JKB - 5, 4), -5.0); s.wall(q, .95, .3, 'rubble', (.17, .135, .10), (.19, .17, .15), dirt=.9); s.panels('palis', kna((88.7, 91.3), -5.0), 1.7, 1.9, (.10, .10, .11))
    # North Douglas Street: grey boards on the left, brown palings before the flats at the bottom
    s.panels('tim', [(859.3, 2133.6), (852.9, 2140.9)], 1.85, 1.8, GREYF); s.panels('pal', [(833.6, 2146.6), (824.5, 2138.2), (815.3, 2129.7)], 1.35, 1.8, BRNF)
    # site fencing and a broken dwarf wall along the waste ground across North Elgin Street
    a, b = np.array([1034.1, 2260.0]), np.array([1056.0, 2234.6]); s.wall([a, a + (b - a) * .72], .8, .3, 'brick', (.15, .075, .055), (.19, .17, .15), dirt=.9); heras(s, a + np.array([-.45, -.40]), a + (b - a) * .72 + np.array([-.45, -.40])); s.surf.append(('tar', cut(Polygon([(1030.0, 2262.6), (1055.4, 2233.4), (1052, 2230), (1026, 2259)])), (.118, .113, .106), -.4))
def knoxthings(s):
    W = s.w; W.inst[:] = [i for i in W.inst if not (i[0] == 'cab' and KNXZ.contains(Point(i[1], i[3])))]; rr = random.Random(78); ht = lambda p, k, h: s.free_tree(tuple(p), k, h)
    yellows(s, 'John Knox Street', sbox(1003, 2240, 1030, 2262), True); yellows(s, 'North Elgin Street', sbox(1012, 2215, 1062, 2275), True)
    for t, o, h in ((126, 5.7, 6.2), (146, 5.6, 6.0), (154.4, 5.7, 6.6), (166.6, 5.6, 6.4), (171.0, 5.9, 7.2)): ht(knp(t, o)[0], 2 if t not in (126, 166.6) else 6, h)
    ht((1011.4, 2259.0), 6, 7.6); ht((1010.4, 2255.9), 2, 8.8)
    for p, h in ((saw(8.5, 4.15), 3.3), (saw(14.0, 4.25), 3.5), ((842.6, 2110.9), 3.6), (saw(20.2, -4.6), 3.4), (saw(10.5, -4.5), 3.2)): stake(s, p, h)
    for p, k, h in (((836.9, 2160.2), 6, 7.4), ((839.4, 2162.8), 2, 7.8), ((842.3, 2165.2), 6, 7.2), ((833.9, 2158.4), 2, 7.0), ((847.5, 2168.2), 0, 8.6), ((827.4, 2143.4), 2, 6.6), ((840.3, 2137.6), 6, 5.6), ((853.5, 2150.6), 0, 7.8)): ht(p, k, h)
    pg = Polygon([(843.6, 2137.2), (838.8, 2131.4), (832.6, 2135.8), (839.4, 2141.3)])
    for i in range(46): q = np.array([rr.uniform(832, 844), rr.uniform(2131, 2142)]); pg.contains(Point(q)) and s.inside(*q) and s.bush.append((i % 2, float(q[0]), float(q[1]), rr.uniform(2.4, 3.7)))
    for i in range(14): q = np.array([833.5, 2160.6]) * (1 - i / 13) + np.array([845.5, 2168.6]) * i / 13; s.inside(*q) and s.bush.append((i % 2, float(q[0]), float(q[1]), .75 + .1 * (i % 3)))
    # cars nose to tail on both sides
    for o, t0, t1, dens in ((2.60, 17, JKB - 8, .80), (-2.60, 36, JKB - 6, .66), (2.60, JKB + 8, 190, .52), (-2.60, JKB + 12, 197, .36)):
        t = t0
        while t < t1: p, q = knp(t, o); rr.random() < dens and s.inside(*p) and s.car(p, q * (1 if rr.random() < (.75 if o < 0 else .3) else -1), random.Random(int(t * 13) + int(o * 7))); t += 4.25 + rr.random() * 1.1
    for p, u in (((852.9, 2130.6), (.64, -.77)), ((845.2, 2137.0), (.64, -.77)), ((839.6, 2150.9), (-.62, .78)), ((840.8, 2096.0), (1, 0))): s.car(np.array(p), np.array(u), random.Random(int(p[0])))
    a, b = np.array([1035.6, 2260.9]), np.array([1061.0, 2231.6]); n = np.array([.76, .65])
    for k in range(64): t = (k + rr.random()) / 64; q = a + (b - a) * t + n * rr.uniform(.35, 6.5) ** 1.0; s.inside(*q) and s.bush.append((k % 2, float(q[0]), float(q[1]), rr.uniform(1.3, 3.0)))
    for t, o, h in ((.06, 2.6, 7.5), (.18, 1.9, 8.5), (.30, 3.2, 9.5), (.42, 1.9, 8.6), (.54, 3.0, 10), (.66, 1.8, 9.2), (.78, 3.2, 10), (.90, 2.0, 8.8), (.24, 6.4, 11), (.5, 6.8, 11.5), (.72, 6.6, 11)): q = a + (b - a) * t + n * o; ht(q, (0, 2, 1, 0, 2)[int(t * 50) % 5], h)
    # telegraph poles and the wires fanned out from them to the chimney heads
    PL = [knp(t, o)[0] for t, o in ((34.6, -4.5), (78, -4.5), (JKB + 6, -4.4), (150, 4.5), (196, 4.5))]; [tpole(s, p) for p in PL]
    for p, q in zip(PL, PL[1:]): [twire(s, p + np.array([e, -e]) * .12, q + np.array([e, -e]) * .12, sag=.5 + .12 * abs(e)) for e in (-1, 0, 1)]
    for p, ts in ((PL[0], (22, 31, 42, 52)), (PL[1], (62, 72, 86, 96))): [twire(s, p, knp(t, 5.0)[0], 7.9, 10.2, .3, 5) for t in ts]
    # signs at the corner, and the dashes up the middle of North Elgin Street
    rsign(s, knp(JKL.length - 11.5, -4.1)[0], (.75, .66), 'end'); rsign(s, knp(JKL.length - 7.2, -4.35)[0], (.75, .66), 'give'); rsign(s, knp(JKL.length - 7.4, 4.3)[0], (.75, .66), 'end')
    l = next(r['line'] for r in ROADS if r['id'] == 28842300); d = .8
    while d < l.length - 2.2: m = l.interpolate(d + 1); s.inside(m.x, m.y) and m.distance(JKL) > 5.5 and stripe(s, l, d, d + 1.45, 0., .075, (.56, .56, .54), wear=.35); d += 2.9
_pre3, _things3 = paulpre, paulthings
def paulpre(s):
    _pre3(s); KNXZ.intersects(s.big) and knoxpre(s)
    if MDZ.intersects(s.big): s.clear.append(MDK.buffer(1.2)); s.surf.append(('tar', Polygon([tuple(p) for p in kbl(1407.5, 1418.6, 4.2)] + [(549.4, 1418.4), (549.9, 1409.0)]).buffer(0), (.145, .141, .134), 0))
def paulthings(s): _things3(s); KNXZ.intersects(s.big) and knoxthings(s)
# ---------------------------------------- over from Kilbowie Road to the doors of the shopping centre
from cbdeck import mally, MALLY
MDK = Polygon([(548.55, 1409.9), (552.2, 1410.5), (556.0, 1411.0), (568.4, 1412.9), (568.0, 1415.75), (559.3, 1414.5), (559.0, 1416.8), (558.1, 1422.6), (557.75, 1424.4), (555.6, 1422.6), (551.9, 1419.7), (548.25, 1416.95), (548.4, 1413.3)]); MDZ = sbox(545, 1406, 572, 1428)
def drail(s, pts, h=1.12, name='guard', lift=.0):
    """a railing that follows the deck, not the ground below"""
    for p, q in zip(pts, pts[1:]):
        p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); n = max(1, round(L / (2. * S))); u = (q - p) / L
        for i in range(n):
            a, b = p + (q - p) * i / n, p + (q - p) * (i + 1) / n; m = (a + b) / 2; ya, yb = mally(*a), mally(*b); s.inside(*m) and s.w.put(name, (m[0], (ya + yb) / 2 + lift, m[1]), u, L / n, h * S, (1, 1, 1), s.r.random(), sh=(yb - ya) / (L / n), n=0.)
def malldeck(s):
    from shapely.ops import triangulate; W = s.w; GP = GCOL['pave']; CON, WHM = (.34, .335, .32), (.62, .63, .61)
    for i in np.arange(546, 570, 2.):
        for j in np.arange(1408, 1426, 2.):
            g = MDK.intersection(sbox(i, j, i + 2, j + 2))
            if g.is_empty or not s.inside(i + 1, j + 1): continue
            for t in triangulate(g):
                if not g.buffer(.01).contains(t): continue
                c = list(t.exterior.coords)[:3]; v = np.array([(x, mally(x, z) + .03, z) for x, z in c]); f = np.cross(v[1] - v[0], v[2] - v[0])[1] > 0; v = v if f else v[::-1]; W.poly('tar', [tuple(q) for q in v], (.150, .146, .138), None, .5, dens=4); W.poly('plain', [(x, y - .36, z) for x, y, z in v][::-1], tuple(.8 * k for k in CON), None, .5, dens=3)
    c = list(MDK.exterior.coords); c = c if MDK.exterior.is_ccw else c[::-1]
    for p, q in zip(c, c[1:]):
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        if m[0] < 548.9 or not s.inside(*m): continue
        y0, y1 = mally(*p), mally(*q); e = [(p[0], y0 - .36, p[1]), (q[0], y1 - .36, q[1]), (q[0], y1 + .06, q[1]), (p[0], y0 + .06, p[1])]; [W.poly('plain', z, CON, None, .6, dens=5) for z in (e, e[::-1])]
    for x, z in ((552.6, 1411.6), (557.2, 1412.4), (562.6, 1413.2), (566.9, 1413.9), (553.4, 1417.6), (556.4, 1421.2)):
        if s.inside(x, z): g, y = float(hgt.h1(x, z)), mally(x, z); W.cyl('plain', (x, g - .2, z), (x, y - .2, z), .22 * S, .22 * S, CON, 10, dens=4); W.solids.append([[x + a, z + b] for a, b in ((-.18, -.18), (.18, -.18), (.18, .18), (-.18, .18))])
    drail(s, [(549.0, 1410.05), (552.2, 1410.6), (556.0, 1411.12), (568.1, 1412.98)]); drail(s, [(567.8, 1415.62), (559.75, 1414.45)]); drail(s, [(548.6, 1417.05), (550.2, 1418.25)]); drail(s, [(552.9, 1420.35), (557.0, 1423.65)])
    # the brick pier at the turn
    p = np.array([551.6, 1419.2]); u = np.array([.79, .61]); n = np.array([-u[1], u[0]])
    if s.inside(*p):
        y = mally(*p); f = Frame(W, p - u * 1.25 * S - n * .7 * S, p + u * 1.25 * S - n * .7 * S, y, 1, 'brick', (.085, .040, .032)); N_ = f.N[[0, 2]]; sg = 1 if N_ @ n > 0 else -1; d0, d1 = (0, 1.4) if sg > 0 else (-1.4, 0); f.box('brick', 0, 2.5, -4.6, 1.75, d0, d1, (.085, .040, .032), .6, 'flrt', dens=7); W.poly('brick', [f.P(2.5, -4.6, d0), f.P(0, -4.6, d0), f.P(0, 1.75, d0), f.P(2.5, 1.75, d0)], (.085, .040, .032), None, .6, dens=7); f.box('plain', -.05, 2.55, 1.75, 1.86, d0 - .05, d1 + .05, (.13, .085, .07), .5, 'flrtu', dens=6); W.poly('plain', [f.P(2.55, 1.75, d0 - .05), f.P(-.05, 1.75, d0 - .05), f.P(-.05, 1.86, d0 - .05), f.P(2.55, 1.86, d0 - .05)], (.13, .085, .07), None, .5, dens=6)
    # white masts down both sides, a lamp on each
    for x, z in ((549.6, 1409.75), (553.4, 1410.35), (557.4, 1410.95), (561.6, 1411.6), (565.6, 1412.2), (549.6, 1418.3), (554.6, 1422.2), (558.6, 1425.2)):
        if s.inside(x, z): y = mally(x, z); g = min(float(hgt.h1(x, z)) + .05, y) - .2; [W.cyl('trim', (x, a, z), (x, b, z), ra * S, rb * S, WHM, 10, dens=5) for a, b, ra, rb in ((g, y + 1.0 * S, .125, .125), (y + 1.0 * S, y + 5.9 * S, .085, .075), (y + 5.9 * S, y + 6.1 * S, .12, .12))]; W.solids.append([[x + a, z + b] for a, b in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))]); NIGHT and W.pts.append((np.array([x, y + 5.7 * S, z]), COOL, .9))
_things4 = paulthings
def paulthings(s): _things4(s); MDZ.intersects(s.box) and malldeck(s)

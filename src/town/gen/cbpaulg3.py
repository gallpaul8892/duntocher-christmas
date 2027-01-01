# ================================================= the ground round John Knox Street and Dunedin Terrace (exec'd after cbhelpA.py)
KNXZ = sbox(800, 2070, 1075, 2310); _JK = {nm: unary_union([r['line'] for r in ROADS if r['name'] == nm]) for nm in ('John Knox Street', 'Dunedin Terrace', 'St Andrews Way', 'North Elgin Street', 'North Bank Street', 'North Douglas Street')}
JKL = LineString([(867, 2119), (875, 2125), (948, 2191), (1000, 2237), (1025, 2259)])
def knp(t, o):
    """a point t units along from St Andrews Way towards North Elgin Street, o to the right (south-west) of the middle of the road"""
    p = np.array(JKL.interpolate(t).coords[0]); q = np.array(JKL.interpolate(min(JKL.length, t + 1)).coords[0]) - np.array(JKL.interpolate(max(0, t - 1)).coords[0]); q = q / np.linalg.norm(q); return p + np.array([-q[1], q[0]]) * o, q
def knoxpre(s):
    W = s.w; s.surf += [('grass', Polygon([(948, 2199), (1018, 2259), (1000, 2274), (930, 2214)]).difference(unary_union([P['ROAD'], P['WALK'], P['PATH']])), (.080, .108, .036), 2), ('tar', Polygon([(951, 2192), (1023, 2256.6), (1026.5, 2252.8), (954.6, 2187.6)]), (.118, .113, .106), 2), ('tar', Polygon([(1024.6, 2256.0), (1050, 2227.5), (1045.4, 2224.4), (1021, 2251)]), (.118, .113, .106), 2)]
    # site fencing and a brick dwarf wall along the waste ground across North Elgin Street
    a, b = np.array([1032.6, 2258.6]), np.array([1056.0, 2231.8]); s.wall([a, a + (b - a) * .62], .95, .3, 'brick', (.215, .085, .055), (.20, .17, .14), dirt=.8); s.panels('guard', [a + np.array([-.5, -.45]), a + (b - a) * .62 + np.array([-.5, -.45])], 2.0, 2.6, (.9, .9, .9), (.9, .9, .9))
    # timber fences and a clipped hedge opposite the tenement
    s.hedge([knp(t, -4.9)[0] for t in np.linspace(34, 62, 6)], 1.35, random.Random(4)); s.panels('tim', [knp(t, -4.6)[0] for t in np.linspace(66, 92, 6)], 1.5, 1.8, (.30, .23, .16)); s.panels('tim', [np.array(p) for p in ((861.5, 2131.5), (858.2, 2134.8), (851.8, 2141.6))], 1.5, 1.8, (.22, .17, .13))
def knoxthings(s):
    yellows(s, 'John Knox Street', sbox(985, 2230, 1030, 2262), True); yellows(s, 'North Elgin Street', sbox(1020, 2215, 1062, 2275), True); rr = random.Random(78)
    for t, o, h in ((119, 5.4, 8.4), (128, 5.6, 8.8), (143, 5.5, 8.6), (151, 5.2, 8.9), (161, 5.6, 8.4), (168.5, 5.3, 8.0), (185, 6.4, 9.2), (191.0, 8.6, 9.4)): s.free_tree(tuple(knp(t, o)[0]), 6, h)
    for t, o, h in ((6, -6.4, 4.2), (14, -6.2, 4.6), (21, -6.4, 4.0)): s.free_tree(tuple(knp(t, o)[0]), 6, h)
    # cars nose to tail on both sides
    for o, t0, t1, dens in ((2.75, 20, 108, .72), (-2.75, 26, 104, .62), (2.5, 114, 186, .50), (-2.5, 122, 180, .30)):
        t = t0
        while t < t1:
            p, q = knp(t, o); w_ = 2.4 if t < 110 else 2.1; p, q = knp(t, math.copysign(w_ + .18, o)); rr.random() < dens and s.inside(*p) and s.car(p, q * (1 if rr.random() < .6 else -1), random.Random(int(t * 13) + int(o * 7))); t += 7.1 + rr.random()
    a, b = np.array([1034.0, 2259.4]), np.array([1060.0, 2230.6]); n = np.array([.74, .67])
    for k in range(34): t = k / 33; q = a + (b - a) * t + n * rr.uniform(.8, 7.5); s.inside(*q) and s.bush.append((k % 2, float(q[0]), float(q[1]), rr.uniform(1.0, 2.3)))
    for t, o, h in ((.15, 5, 7), (.35, 7, 8.5), (.55, 5.5, 7.5), (.75, 7, 9), (.95, 5, 7)): q = a + (b - a) * t + n * o; s.free_tree(tuple(q), (0, 2, 1, 0, 2)[int(t * 5)], h)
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

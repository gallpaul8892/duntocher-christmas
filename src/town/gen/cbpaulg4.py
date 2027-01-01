# ================================================= the ground in the middle of Old Kilpatrick: the painted island and refuge outside the Ettrick, cars at the kerb, the shops' flower bed (exec'd after cbpaulg3.py)
OKZ = sbox(-2330, -330, -1700, 260); _OK1 = next(r for r in ROADS if r['id'] == 199915286); _OK2 = next(r for r in ROADS if r['id'] == 199915288)
def okp(r, d, o):
    """a point d along a road and o metres off its mapped middle, as read off the straightened air picture"""
    p, u, n = off(r['line'], d); return p + n * o * S, u, n
def refuge(s, c, u, R=1.5, lamp=True):
    """a round kerbed island in the road with a bollard at each end and a lamp on it"""
    if not s.inside(*c): return
    W = s.w; y = s.yroad(*c); q = [(c[0] + math.cos(t) * R * S, c[1] + math.sin(t) * R * S) for t in np.linspace(0, 2 * math.pi, 25)[:-1]]; h = .11 * S; KB, TP = (.34, .335, .32), (.30, .285, .265)
    for i in range(24): a, b = q[i], q[(i + 1) % 24]; W.poly('plain', [(b[0], y - .02, b[1]), (a[0], y - .02, a[1]), (a[0], y + h, a[1]), (b[0], y + h, b[1])], KB, dirt=.4, dens=5, two=True)
    W.poly('plain', [(a, y + h, b) for a, b in q[::-1]], TP, dirt=.4, dens=6)
    for e in (-1, 1):
        p = c + u * e * (R - .5) * S; f = Frame(W, p - np.array([-u[1], u[0]]) * .17 * S, p + np.array([-u[1], u[0]]) * .17 * S, y + h, 1, 'trim', (.62, .55, .20)); f.box('trim', 0, .34, 0, .95, -.13, .13, (.60, .57, .46), .4, 'fblrtu', dens=6); f.box('trim', .03, .31, .50, .86, -.145, .145, (.03, .10, .42), .2, 'fb', dens=6)
    if lamp: W.cyl('metal', (c[0], y + h, c[1]), (c[0], y + 6.0 * S, c[1]), .07 * S, .05 * S, (.33, .34, .35), 8, dens=4); W.cyl('metal', (c[0], y + 6.0 * S, c[1]), (c[0], y + 6.35 * S, c[1]), .46 * S, .30 * S, (.40, .41, .41), 12, dens=4); W.lamps.append(np.array([c[0], y + 5.9 * S, c[1]]))
    W.solids.append([[float(a), float(b)] for a, b in q[::2]])
def island(s, r, pts, step=2.5):
    """a hatched strip up the middle: pts = (along, left edge, right edge)"""
    q = np.array(pts); el = lambda d: float(np.interp(d, q[:, 0], q[:, 1])); er = lambda d: float(np.interp(d, q[:, 0], q[:, 2])); ln = lambda a, b, w=.10: (lambda u: (lambda n: s.inside(*((a + b) / 2)) and paint(s, [a - n * w / 2, b - n * w / 2, b + n * w / 2, a + n * w / 2], WHT, .4))(np.array([-u[1], u[0]])))((b - a) / (np.linalg.norm(b - a) + 1e-9)); ds = np.arange(q[0, 0], q[-1, 0], 1.4)
    for a, b in zip(ds, ds[1:]): ln(okp(r, a, el(a))[0], okp(r, b, el(b))[0]); ln(okp(r, a, er(a))[0], okp(r, b, er(b))[0])
    for d in np.arange(q[0, 0] + 1.2, q[-1, 0] - 1.2, step):
        if er(d) - el(d) > .7: ln(okp(r, d, el(d))[0], okp(r, d + 1.3, er(d + 1.3))[0], .22)
def okgpre(s):
    bed_ = Polygon([(-1866.0, -144.1), (-1864.6, -145.5), (-1854.7, -140.9), (-1856.1, -138.6)]); s.surf.append(('grass', bed_.buffer(-.15).difference(unary_union([P['ROAD'], P['WALK']])), (.078, .105, .036), -.3))
def okgthings(s):
    rr = random.Random(61); q = [np.array(p) for p in ((-1866.0, -144.1), (-1864.6, -145.5), (-1854.7, -140.9), (-1856.1, -138.6), (-1866.0, -144.1))]
    [s.wall([a, b], .42, .22, 'brick', (.30, .24, .18), (.40, .385, .35)) for a, b in zip(q, q[1:])]
    for i in range(22): p = q[1] + (q[2] - q[1]) * (i + .5) / 22 + np.array([rr.uniform(-.1, .1), .75 + rr.uniform(-.2, .2)]); s.inside(*p) and s.bush.append((i % 2, float(p[0]), float(p[1]), rr.uniform(.45, .8)))
    island(s, _OK1, [(140, -.25, .15), (150, -1.0, 1.1), (155.5, -1.5, 1.9), (160, -1.6, 1.9), (168, -1.2, 1.1), (185, -.35, .15)]); refuge(s, okp(_OK1, 157.6, .1)[0], off(_OK1['line'], 157.6)[1])
    for r, side, ds in ((_OK1, 1, (154.8, 161.0, 168.3)), (_OK1, -1, (14, 25, 37, 43, 81, 86.5, 108.5, 114, 127.5, 132.5, 240.6, 246.2, 251.4)), (_OK2, 1, (184.5, 202, 215.4, 220, 225, 231.6, 236.5)), (_OK2, -1, (133.8, 246, 251.5, 268.5, 274, 285))):
        for d in ds: p, u, n = okp(r, d, side * (kerbo(r, d, side) / S - 1.05)); s.inside(*p) and s.car(p, u * (-side if rr.random() < .8 else side), random.Random(int(d * 10) + side))
    for p in ((-1878.4, -145.3), (-1875.9, -143.9), (-1872.9, -142.6), (-1865.0, -138.9), (-1862.6, -137.7)): s.inside(*p) and s.car(np.array(p), np.array([.46, -.888]) * (1 if rr.random() < .7 else -1), random.Random(int(-p[0] * 10)))
    for p in ((-1817.5, -113.6), (-1813.4, -111.2), (-1809.6, -109.0), (-1806.8, -107.4)): s.inside(*p) and s.car(np.array(p), np.array([.40, -.916]), random.Random(int(-p[0] * 10)))
# ---- what the straightened pictures show on the wide main roads: cars left at the kerb (side, from, to, how full), buff patches before the crossings, yellow boxes
PARK9 = {119787788: [(1, 30, 60, .6), (1, 84, 145, .7)], 198653397: [(-1, 93, 106, .9)], 219331858: [(-1, 184, 200, .9)], 198799972: [(-1, 58, 101, .9)], 199915173: [(1, 62, 82, .8), (-1, 232, 256, .5), (1, 262, 312, .4), (-1, 300, 335, .8)],
 206884932: [(-1, 8, 90, .55), (1, 8, 92, .45), (1, 96, 150, .5), (-1, 112, 126, .5), (1, 175, 196, .5), (-1, 228, 262, .5), (1, 262, 300, .5), (1, 352, 378, .6)], 412509588: [(-1, 68, 112, .7), (1, 108, 186, .75), (-1, 138, 186, .35), (1, 202, 216, .6), (-1, 284, 312, .6), (1, 300, 350, .85), (-1, 400, 416, .7), (1, 400, 424, .85)], 102332602: [(-1, 26, 62, .5), (1, 24, 128, .5), (-1, 84, 126, .4)]}
SKID9 = {119787788: [(149.5, 173.5, -5.8, -.3), (181, 197, .2, 6.0)], 198653397: [(0, 9.5, .2, 6.2)], 219331858: [(140.5, 161, -5.7, -.2)], 199915173: [(115.5, 130, -5.8, .4), (135, 156, .3, 6.2), (212, 230.5, -5.6, .3), (235.5, 254, .3, 6.0)]}
YBOX9 = {119787788: [(98.5, 108.5, -5.9, -.3)], 1222020927: [(39.5, 49.5, -6.0, .1)]}
RAIL9 = {219331858: [('e', 121, 158)]}                                      # grey guard rails along the kerb: which side by the compass, from, to
_R9 = {r['id']: r for r in ROADS if r['id'] in set(PARK9) | set(SKID9) | set(YBOX9) | set(RAIL9)}; Z9 = unary_union([r['line'].buffer(9) for r in _R9.values()])
def mainroads(s):
    from scipy.spatial import cKDTree as KT
    for i, L_ in SKID9.items():
        r = _R9[i]
        for d0, d1, o0, o1 in L_:
            n = max(1, round((d1 - d0) / 1.5)); m = max(1, round((o1 - o0) * S / 1.5))
            for a in range(n):
                for b in range(m):
                    d, o = d0 + (d1 - d0) * (a + .5) / n, o0 + (o1 - o0) * (b + .5) / m; p, u, nn = okp(r, d, o); s.inside(*p) and quad(s, p, u, nn, (d1 - d0) / n / 2 + .004, (o1 - o0) * S / m / 2 + .004, (.330, .262, .172), 'patch', .005, .35)
    for i, L_ in YBOX9.items():
        for d0, d1, o0, o1 in L_: boxhatch(s, [tuple(okp(_R9[i], d, o)[0]) for d, o in ((d0, o0), (d1, o0), (d1, o1), (d0, o1))])
    for i, L_ in RAIL9.items():
        r = _R9[i]
        for w, d0, d1 in L_:
            v = np.array(dict(e=(1, 0), w=(-1, 0), n=(0, -1), s=(0, 1))[w]); sd = 1 if off(r['line'], (d0 + d1) / 2)[2] @ v > 0 else -1; s.panels('guard', [okp(r, d, sd * (kerbo(r, d, sd) / S + .32))[0] for d in np.linspace(d0, d1, max(2, int((d1 - d0) / 6) + 1))], 1.1, 2.)
    for i, L_ in PARK9.items():
        r = _R9[i]
        if not r['line'].intersects(s.big): continue
        for sd, d0, d1, f in L_:
            rr = random.Random(i % 9973 + int(d0) * 3 + sd); d = d0
            while d < d1:
                p, u, n = okp(r, d, sd * (kerbo(r, d, sd) / S - 1.05)); q = JT.query(p)[0]
                if rr.random() < f and s.inside(*p) and XT.query(p)[0] > 6.5 and not any(x['line'].distance(Point(p)) < x['w'] + 1.6 for x in (ROADS[k] for k in _RT.query(Point(p).buffer(6.5))) if x is not r and x['name'] != r['name'] and x['hw'] != 'service') and not any(np.hypot(*(np.array(z[0]) - p)) < 6.5 for z in s.stops): s.car(p, u * (-sd if rr.random() < .85 else sd), random.Random(int(d * 7) + i % 1000))
                d += 3.75 + rr.random() * .9
_pre9, _things9 = paulpre, paulthings
def paulpre(s): _pre9(s); OKZ.intersects(s.big) and okgpre(s)
def paulthings(s): _things9(s); OKZ.intersects(s.big) and okgthings(s); Z9.intersects(s.big) and mainroads(s)

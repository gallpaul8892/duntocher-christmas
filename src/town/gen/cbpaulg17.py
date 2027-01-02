# ================================================= Glasgow Road between the town centre and Argyll Road: the paving, the square, planters, garden walls, poles (exec'd after cbpaulg16.py)
RG17 = ROADP.intersection(sbox(460, 1840, 680, 2040)).buffer(.02)
GLN = max((lambda m: getattr(m, 'geoms', [m]))(__import__('shapely.ops', fromlist=['linemerge']).linemerge([LineString(np.array(r['line'].coords)[:, :2]) for r in ROADS if r['id'] in (45886533,)])), key=lambda g: g.length)
GLD = lambda x, z: GLN.project(Point(x, z))
def gl_(d, o):
    """a point along the eastbound side of Glasgow Road, o behind its kerb"""
    p = np.array(GLN.interpolate(d).coords[0]); q = np.array(GLN.interpolate(d + 1.5).coords[0]) - np.array(GLN.interpolate(max(0, d - 1.5)).coords[0]); u = q / np.linalg.norm(q); n = np.array([-u[1], u[0]]); n = n if n[1] < 0 else -n; return p + n * (2.38 + o)
def gls(d0, d1, o, st=3.): n = max(1, int(abs(d1 - d0) / st)); return [gl_(d0 + (d1 - d0) * i / n, o) for i in range(n + 1)]
def glp(d0, d1, o0, o1): return Polygon([tuple(p) for p in gls(d0, d1, o0)] + [tuple(p) for p in gls(d1, d0, o1)]).buffer(0)
_h0, _h1 = GLD(546.5, 1923), GLD(550.8, 1926.8)                                     # Hume Street comes in between these
FLG, STT, STP = (.330, .245, .165), (.165, .160, .150), (.165, .138, .115)
NPAV = [glp(GLD(484, 1867), GLD(509, 1889), 1.3, 3.5), glp(GLD(509, 1889), _h0 - 1.2, -.0, 4.3), glp(_h1 + .2, GLD(583.5, 1957.5), 1.3, 5.7), glp(GLD(583.5, 1957.5), GLD(604, 1976.3), 1.3, 2.25), glp(GLD(604, 1976.3), GLD(622, 1993), 1.3, 5.7)]
SPAV = [Polygon([(520.5, 1909.5), (537.6, 1925.2), (535.3, 1928.0), (531.8, 1924.4), (520.1, 1911.8)]), Polygon([(542.9, 1931.9), (574.5, 1961.1), (571.6, 1964.0), (559.8, 1951.0), (557.9, 1952.6), (552.6, 1947.2), (550.9, 1948.7), (541.3, 1938.4), (538.9, 1940.6), (537.4, 1937.6)]), Polygon([(511.6, 1900.8), (506.9, 1904.6), (499.4, 1897.9), (474.1, 1875.6), (475.5, 1873.9), (500.5, 1896.0)])]
PAVG = unary_union(NPAV + SPAV).difference(P['BL'].intersection(sbox(460, 1840, 680, 2040)).buffer(.05)).difference(RG17)
PAVR = [LineString([(527.5, 1922.3), (541.5, 1906.5)]).buffer(4.6, cap_style=2).union(LineString([(537.0, 1929.8), (549.5, 1916.6)]).buffer(1.5, cap_style=2)), LineString([(502.0, 1893.5), (507.6, 1887.4)]).buffer(3.2, cap_style=2), LineString([(595.2, 1989.5), (609.5, 1974.0)]).buffer(2.4, cap_style=2)]      # setts across the carriageways
MSET = [(496.8, 1882.6), (503.5, 1888.6), (514.0, 1898.0), (524.0, 1906.9), (531.5, 1913.4)]; PAVR = unary_union(PAVR + [LineString(MSET).buffer(.55, cap_style=2)]).intersection(ROADP)
BED17 = [(d, o) for d in (GLD(511.5, 1891.6), GLD(516.5, 1896.2), GLD(525.5, 1904.4), GLD(531, 1909.4)) for o in (5.1,)]
CRT17 = Polygon([(499.3, 1928.8), (510.4, 1913.4), (512.1, 1919.0), (517.5, 1924.9), (508.4, 1933.5), (503.0, 1932.0)]).difference(P['BL']).difference(RG17)      # cars stand in the crook of the flats
def g17pre(s):
    if CRT17.intersects(s.big): s.clear.append(CRT17); s.surf.append(('mono', CRT17, (.185, .160, .135), -2))
    if PAVG.intersects(s.big): s.clear.append(PAVG); s.surf.append(('slab', PAVG.difference(PAVR), FLG, -3))
    if SQR17.intersects(s.big): g = SQR17.difference(PAVG); s.clear.append(SQR17); s.surf.append(('mono', g, STT, -2.5))
_pav17 = paving
def paving(s, cl):
    a, m, z = _pav17(s, cl); return ([('mono', cl(PAVR), STP)] if PAVR.intersects(s.big) else []) + a, m, z
MDB17 = Polygon([(526, 1905), (548, 1915), (660, 2020), (648, 2032), (536, 1930)])
class _Brn(random.Random):
    """shrubs clipped square with dark red-brown leaves"""
    def choice(s, q): return (.62, .34, .36) if len(q) == 7 else super().choice(q)
def xrail17(s, p, h, col, lift=0.):
    """a low fence of square timber: posts, a top rail and crossed braces"""
    W = s.w; z = LineString(p); n = max(1, round(z.length / (1.7 * S))); P_ = [np.array(z.interpolate(z.length * i / n).coords[0]) for i in range(n + 1)]; Y = [float(s.yoff(*v)) + lift * S for v in P_]; A = lambda v, y: np.array([v[0], y, v[1]])
    for i, (v, y) in enumerate(zip(P_, Y)):
        if not s.inside(*v): continue
        W.cyl('trim', A(v, y - .03), A(v, y + (h + .06) * S), .045 * S, .045 * S, col, 4, dens=4)
        if i < n: b, y2 = P_[i + 1], Y[i + 1]; [W.cyl('trim', A(v, y + e0 * S), A(b, y2 + e1 * S), .026 * S, .026 * S, col, 4, dens=4) for e0, e1 in ((h, h), (.1, .1), (.12, h - .04), (h - .04, .12))]
def pole17(s, p):
    """a slim column, black below and pale above"""
    if not s.inside(*p): return
    W = s.w; y = float(s.yoff(*p)); A = lambda h: np.array([p[0], y + h * S, p[1]]); W.cyl('trim', A(0), A(3.7), .085 * S, .085 * S, (.022, .023, .026), 8, dens=5); W.cyl('trim', A(3.7), A(6.6), .085 * S, .085 * S, (.44, .46, .47), 8, dens=5); W.solids.append([[p[0] - .08, p[1]], [p[0] + .08, p[1]]])
def g17things(s):
    near = lambda q, k=6: LineString([tuple(v) for v in q]).buffer(k).intersects(s.box); YB, BB = (.36, .235, .115), (.050, .042, .040); RL = (.30, .05, .04)
    # the yellow flats: brick wall with piers and red railings, then walls with a timber rail, and the blue rail at the last block
    a, b = _h1 + 3.2, GLD(579, 1953.5); w = gls(a, b - 1.2, 5.9); hs = [np.array(v) for v in ((557.8, 1913.9), (575.9, 1894.4))]
    for q in (w, hs):
        if near(q): _wal8(s, q, .5, .34, 'brick', RDB, (.18, .10, .08)); _pan8(s, 'rail', q, .75, 2., RL, lift=.5 * S); z = LineString([tuple(v) for v in q]); uq = (np.array(q[-1]) - np.array(q[0])) / np.linalg.norm(np.array(q[-1]) - np.array(q[0])); [_pie8(s, np.array(z.interpolate(min(d, z.length)).coords[0]), uq, 1.55, 'brick', RDB, .55) for d in np.arange(0, z.length + .1, 5.6)]
    for d0, d1, gt, of in ((GLD(588.5, 1962), GLD(603, 1975.4), (.5,), 2.4), (GLD(604.5, 1976.8), GLD(621, 1992), (.34, .70), 5.9)):
        cuts = [0.] + [v for g in gt for v in (g - .035, g + .035)] + [1.]
        for t0, t1 in zip(cuts[::2], cuts[1::2]):
            q = gls(d0 + (d1 - d0) * t0, d0 + (d1 - d0) * t1, of)
            if near(q): _wal8(s, q, .5, .34, 'brick', YB, BB); xrail17(s, q, .55, (.20, .215, .19), .5); _hed8(s, gls(d0 + (d1 - d0) * t0, d0 + (d1 - d0) * t1, of + .62), .95, random.Random(int(q[0][0])))
    q = [np.array(v) for v in ((622.0, 1987.6), (637.2, 2001.6))]
    if near(q): _wal8(s, q, .45, .34, 'brick', BB, (.045, .04, .04)); xrail17(s, q, .6, (.035, .060, .26), .45)
    # the square: clipped shrubs in squares, seats of grey stone, a hedge in front of the painted wall
    for d, o in BED17:
        for k in (-1, 1):
            c = np.array(gl_(d + k * 1.05, o)); u = np.array(gl_(d + 1, o)) - np.array(gl_(d, o)); u = u / np.linalg.norm(u); v = np.array([-u[1], u[0]])
            if Point(c).buffer(3).intersects(s.box): [_hed8(s, [c - u * .75 + v * t, c + u * .75 + v * t], .72, _Brn(7)) for t in (-.32, .32)]; s.w.solids.append([list(map(float, c + u * i + v * j)) for i, j in ((-.8, -.6), (.8, -.6), (.8, .6), (-.8, .6))])
    for i, (x, z) in enumerate(((524.5, 1892.0), (528.0, 1895.2), (533.0, 1899.6), (537.5, 1903.8), (543.0, 1908.6), (541.0, 1899.8), (547.5, 1905.6))):
        if s.inside(x, z): y = float(s.yoff(x, z)); W = s.w; W.cyl('plain', np.array([x, y - .02, z]), np.array([x, y + .45 * S, z]), .42 * S, .40 * S, (.30, .295, .28), 4, dens=6); W.poly('plain', [(x + .40 * S * math.cos(t), y + .45 * S, z + .40 * S * math.sin(t)) for t in (4.71, 3.14, 1.57, 0)], (.34, .335, .32), dens=6, two=True); W.solids.append([[x - .25, z - .25], [x + .25, z + .25]])
    q = [np.array(v) for v in ((535.6, 1891.2), (553.6, 1906.4))]; near(q) and _hed8(s, q, 1.0, random.Random(3)); q = gls(GLD(489, 1871.5), GLD(508, 1888), 4.1); near(q) and _hed8(s, q, 1.5, random.Random(5))
    for a, b in (((508.3, 1893.0), (504.2, 1889.3)),): near([a, b]) and s.wall([np.array(a), np.array(b)], .22, .5, 'plain', (.060, .062, .066), (.070, .072, .076))
    for k, (m, l) in enumerate(MEDIANS):
        if not MDB17.intersects(m) or not m.intersects(s.box): continue
        for g in getattr(m, 'geoms', [m]):
            if g.area < 6 or not MDB17.contains(g.centroid): continue
            x0, z0, x1, z1 = g.bounds; rr = random.Random(int(g.area)); ax = LineString([(x0, z0), (x1, z1)]); gi = g.buffer(-.38)
            for i in range(int(ax.length / .95)):
                p = np.array(ax.interpolate((i + .5) * .95).coords[0]) + np.array([rr.uniform(-.5, .5), rr.uniform(-.5, .5)]); gi.contains(Point(p)) and s.inside(*p) and s.bush.append((rr.randrange(2), float(p[0]), float(p[1]), rr.uniform(.38, .62)))
    [pole17(s, p) for p in ((507.6, 1892.4), (506.5, 1891.4), (505.4, 1890.4), (556.6, 1936.6), (557.8, 1937.7), (559.0, 1938.8))]
TRE17 = [gl_(d, 5.1) for d in (GLD(514, 1893.9), GLD(521, 1900.3), GLD(528.3, 1907))] + [gl_(d, 3.6) for d in np.arange(_h1 + 4., GLD(583, 1957), 6.4)] + [np.array(v) for v in ((524.6, 1911.6), (531.2, 1917.8), (546.5, 1937.3), (553.5, 1943.6))]
def _trees17(s):
    for i, p in enumerate(TRE17):
        if s.inside(*p): s.trees = [t for t in s.trees if math.hypot(t[1] - p[0], t[2] - p[1]) > 2.4]; s.trees.append((6, float(p[0]), float(p[1]), 5.4 + (i * 7 % 5) * .35)); s.clear.append(Point(p).buffer(.6))
_pre171 = paulpre
def paulpre(s): _pre171(s); g17pre(s); _trees17(s)
NOWL = NOWL.union(SQR17.buffer(1.0)).union(unary_union([PAVG.buffer(.6), LineString([tuple(v) for v in gls(_h1, GLD(583, 1957), 5.9)]).buffer(1.6), LineString([tuple(v) for v in gls(GLD(584, 1958), GLD(603, 1975.4), 2.4)]).buffer(1.6), LineString([tuple(v) for v in gls(GLD(604, 1976), GLD(624, 1995), 5.9)]).buffer(1.6)])); NOWP = NOWP.union(SQR17.buffer(1.5)).union(LineString([tuple(v) for v in gls(_h1, GLD(624, 1995), 5.9)]).buffer(2.4))
_o8t17 = old8things
def old8things(s): _o8t17(s); g17things(s)

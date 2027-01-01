# ================================================= what stands on the ground in the pictures of 30 December: walls, railings, lamps, signs, paving, the boat (exec'd after cberskine.py)
_BW, _BC = (.068, .052, .042), (.070, .068, .060)                              # sooty brown brick and its stone cope
SWANZ = [(534.2, 1781.0, 2), (515.2, 1768.6, 1), (507.4, 1777.3, 1), (561.8, 1805.6, 1), (577.5, 1822.5, 1), (594.0, 1840.5, 1), (548.0, 1808.5, 2), (567.0, 1828.6, 1), (583.5, 1846.0, 1), (541.0, 1762.0, 1), (545.0, 1744.0, 1), (527.5, 1784.5, 1)]
LAMPX = unary_union([LineString([(497, 1764), (516, 1770), (535, 1788), (553, 1807), (596, 1849)]).buffer(6.5), LineString([(535, 1788), (532, 1815)]).buffer(5)])      # Chalmers Street has black swan-neck lamps of its own
def swanlamp(s, p, dirs, h=7.4):
    """a black column with a swan neck (or two) and a bell-shaped lantern"""
    if not s.inside(*p): return
    W = s.w; y = s.gy(*p); BK_ = (.018, .019, .021); at = lambda v, o=(0, 0): (p[0] + o[0] * S, y + v * S, p[1] + o[1] * S)
    [W.cyl('trim', at(a), at(b), ra * S, rb * S, BK_, 9, dens=5) for a, b, ra, rb in ((-.1, .25, .16, .16), (.25, 1.3, .115, .105), (1.3, 1.42, .14, .14), (1.42, h - .2, .075, .055), (h - .2, h + .15, .07, .02))]
    for u in dirs:
        u = np.array(u, float) / np.linalg.norm(u); R = .42; q = [(R - R * math.cos(t), h - .35 + R * 1.25 * math.sin(t)) for t in np.linspace(0, math.pi * .98, 9)]
        for (a, b), (c_, d) in zip(q, q[1:]): W.cyl('trim', at(b, u * a), at(d, u * c_), .030 * S, .030 * S, BK_, 6, dens=4)
        e = u * R * 2; [W.cyl('trim', at(h - .35 - a, e), at(h - .35 - b, e), ra * S, rb * S, BK_, 10, dens=5) for a, b, ra, rb in ((0, .12, .05, .09), (.12, .26, .09, .27), (.26, .30, .28, .28))]; W.cyl('plain', at(h - .65, e), at(h - .80, e), .20 * S, .10 * S, (.62, .60, .52) if not NIGHT else (.95, .76, .45), 9, dens=5); W.lamps.append(np.array(at(h - .72, e)))
    W.solids.append([[float(p[0] + a), float(p[1] + b)] for a, b in ((-.1, -.1), (.1, -.1), (.1, .1), (-.1, .1))])
def signon(s, p, v, n, w, h, base, col=(.20, .21, .22), posts=1, back=(.30, .31, .32), lit=.3):
    """a board from the fourth sheet on its own post or posts, facing v"""
    if not s.inside(*p): return
    v = np.array(v, float) / np.linalg.norm(v); u = np.array([v[1], -v[0]]); y = s.gy(*p); p = np.array(p, float); f = Frame(s.w, p - u * w / 2 * S, p + u * w / 2 * S, y, 1, 'trim', col); X = [w / 2] if posts == 1 else [w * .18, w * .82]
    [s.w.cyl('metal', f.P(x, -.1, -.07), f.P(x, base + h * .9, -.07), .038 * S, .038 * S, col, 7, dens=4) for x in X]; f.box('trim', 0, w, base, base + h, -.03, .0, back, .1, 'flrtu', dens=6); s.w.poly('trim', [f.P(w, base, -.035), f.P(0, base, -.035), f.P(0, base + h, -.035), f.P(w, base + h, -.035)], back, dens=5); sign3(None, f, n, 0, base, w, h, .012, lit)
    [s.w.solids.append([[float(q[0] + a), float(q[2] + b)] for a, b in ((-.05, -.05), (.05, -.05), (.05, .05), (-.05, .05))]) for x in X for q in (f.P(x, 0, -.07),)]
def cylp(s, a, b, r, col, mat='trim', seg=7, r2=None): s.w.cyl(mat, a, b, r * S, (r2 if r2 is not None else r) * S, col, seg, dens=5)
def yellows(s, name, box, one=False):
    """double yellow lines along the kerbs of a road, wherever there's a pavement beside them"""
    YC = (.50, .33, .06)
    for i in _RT.query(s.big):
        r = ROADS[i]
        if r['name'] != name or not r['line'].intersects(box) or r['tun'] or r['br']: continue
        l, w = r['line'], r['w']; d = .6
        while d < l.length - .6:
            p, u, n = off(l, d + .6)
            if box.contains(Point(p)):
                for sg in (1, -1):
                    k = p + n * sg * (w + .28)
                    if s.pp.contains(Point(k)) and all(s.pp.contains(Point(k + u * e)) for e in (-1.4, 1.4)): stripe(s, l, d, d + 1.2, sg * (w - .20), .055, YC, wear=.45); one or stripe(s, l, d, d + 1.2, sg * (w - .36), .055, YC, wear=.45)
            d += 1.2
_SURF = [('tar', [(552, 1810.5), (562, 1822.4), (572, 1833.6), (586, 1847.6), (598, 1856.6), (599.5, 1851), (584, 1836), (566, 1819), (556, 1808.5)], (.125, .121, .114), 1), ('tar', [(478, 1711.5), (499.2, 1711.5), (497.6, 1722), (494.9, 1739.5), (477, 1739.5)], (.118, .114, .108), 1), ('grass', [(510.35, 1641), (512.25, 1641), (512.25, 1662), (513.55, 1682), (514.15, 1696), (512.2, 1701), (509.9, 1700.5), (510.55, 1682), (510.05, 1662)], (.105, .110, .044), 1), ('tar', [(497, 1766), (503, 1768.8), (512, 1772.6), (519.5, 1777.5), (531, 1789), (530, 1792), (519, 1784), (499, 1779)], (.085, .080, .076), 1), ('tar', [(503.0, 1700), (516.8, 1700), (521, 1712), (531, 1716), (531, 1772), (517, 1768.6), (503.8, 1761), (503.5, 1752), (508, 1727)], (.120, .117, .112), 3), ('tar', [(517.4, 1640), (536, 1668), (529.5, 1712), (517, 1712), (517.6, 1690)], (.100, .097, .093), 3)]
YARDW = [(510.6, 1701.0), (510.2, 1710), (508.2, 1722), (505.9, 1737), (504.0, 1749), (503.0, 1756.6), (503.7, 1760.4), (506.2, 1763.1), (511.0, 1765.1), (516.6, 1767.9)]
def _shipkerb():
    """the railing outside the Shipyard: along the top of the kerb, never on the road"""
    r = next(r for r in ROADS if r['id'] == 511990752); l = r['line']; o = []
    for x in (504.6, 508.5, 512.6, 516.6, 520.2, 523.7, 526.6):
        t = l.project(Point(x, np.interp(x, [504, 510.6, 520, 527], [1767.5, 1770.2, 1775, 1780.3]))); p = np.array(l.interpolate(t).coords[0][:2]); q = np.array(l.interpolate(min(l.length, t + .5)).coords[0][:2]) - np.array(l.interpolate(max(0, t - .5)).coords[0][:2]); q = q / np.linalg.norm(q); n = np.array([-q[1], q[0]]); n = n if n[1] > 0 else -n
        d = next((d for d in np.arange(1.2, 6., .05) if not P['ROAD'].contains(Point(p + n * d))), r['w']); o.append(p + n * (d + .30))
    return o
def paulpre(s):
    """before the street furniture: surfaces, walls and the lamps that replace the ordinary ones"""
    W = s.w
    for m, q, c, o in _SURF:
        g = Polygon(q).buffer(0)
        if g.intersects(s.big): s.surf.append((m, g, c, o))
    if sbox(480, 1630, 620, 1880).intersects(s.big):
        s.wall(YARDW, 1.32, .36, 'brick', _BW, _BC, dirt=.9); s.pier(np.array(YARDW[0]) + [0, -.2], np.array([1., 0.]), 1.52, 'brick', _BW, .55); s.pier(YARDW[-1], np.array([.9, .4]), 1.25, 'brick', _BW, .5)
        s.panels('guard', [(510.75, 1700.4), (511.05, 1682), (510.45, 1662), (510.5, 1641.5)], 1.15, 2.)
        s.panels('guard', _shipkerb(), 1.1, 2.)
        for x, z, k in SWANZ:
            if not s.inside(x, z): continue
            z_ = side_of((x, z)); v = -z_[4] if z_ else np.array([0., 1.]); u = np.array([-v[1], v[0]]); swanlamp(s, (x, z), [v] if k == 1 else [v * .3 + u, v * .3 - u])
        s.wall([(563.4, 1807.6), (568.2, 1812.9)], 2.0, .34, 'brick', (.085, .060, .046), (.08, .075, .07), dirt=.8); s.wall([(574.6, 1819.6), (591.0, 1838.6)], .95, .30, 'brick', (.115, .075, .055), (.30, .28, .25), dirt=.6)      # the co-op's car park
        # the station: a dark stone wall under the ramps, brown brick below the ticket hall
        s.wall([(546.6, 1806.2), (556.0, 1816.6), (561.8, 1823.0)], .55, .4, 'brick', (.095, .070, .054), (.10, .09, .08), dirt=.9); s.wall([(561.8, 1823.0), (572.0, 1834.0), (586.0, 1848.0), (598.0, 1857.0)], 1.95, .42, 'brick', (.150, .100, .068), (.11, .10, .09), dirt=.9)
        for q in ([(541.8, 1799.0), (540.6, 1801.6), (545.2, 1809.4), (552.5, 1818.0)], [(546.0, 1806.0), (556.6, 1816.8), (561.0, 1822.6)], [(543.6, 1803.0), (550.8, 1812.6), (557.6, 1820.2)]): s.panels('guard', q, 1.1, 2., (.80, .84, .92))
        s.wall([(543.0, 1807.0), (548.0, 1812.4), (556.6, 1821.8)], 1.75, .45, 'rubble2', (.105, .088, .064), (.10, .092, .075), dirt=.9); s.panels('guard', [(544.6, 1806.6), (550.4, 1812.8), (557.8, 1820.8)], 1.1, 2., (.80, .84, .92))
        flight(s, (540.7, 1804.8), (541.8, 1812.6), 2.0); [ramplamp(s, q, h) for q, h in (((546.2, 1812.2), 5.4), ((551.8, 1818.6), 5.4), ((548.6, 1807.8), 4.6), ((543.4, 1815.4), 6.0))]
        for a, b, h in (((488.3, 1782.4), (489.4, 1776.0), 3.1), ((489.4, 1776.0), (490.0, 1771.0), 2.5), ((490.0, 1771.0), (484.0, 1770.2), 1.9), ((484.0, 1770.2), (479.0, 1769.5), 1.3)): s.wall([a, b], h, .5, 'rubble2', _AST, (.12, .105, .082), dirt=.9)
        mound(s, [(488.0, 1783.0, 3.0), (489.1, 1776.2, 2.5), (489.7, 1771.3, 2.0), (484.0, 1770.5, 1.6), (479.2, 1769.8, 1.4), (476.4, 1771.6, 2.7), (476.2, 1777.0, 5.0)])
    if POLZ.intersects(s.big): polground(s)
    if MCMZ.intersects(s.big): mcmground(s)
def flight(s, a, b, w, col=(.23, .22, .20)):
    """a flight of concrete steps up a bank, with a rail on each side and one down the middle"""
    a, b = np.array(a), np.array(b); u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0]]); L = np.linalg.norm(b - a); y0, y1 = s.gy(*a), s.gy(*b); k = max(4, int(abs(y1 - y0) / (.168 * S)))
    if not s.inside(*((a + b) / 2)): return
    for i in range(k):
        p, q = a + u * L * i / k, a + u * L * (i + 1.02) / k; h = y0 + (y1 - y0) * (i + 1) / k + .02; F = Frame(s.w, p - n * w / 2 * S, p + n * w / 2 * S, h, 1, 'plain', col); F = F if F.N[[0, 2]] @ u < 0 else Frame(s.w, p + n * w / 2 * S, p - n * w / 2 * S, h, 1, 'plain', col); d = -np.linalg.norm(q - p) / S; F.box('plain', 0, F.W, -.17, 0, d, 0, col, .5, 'ftu', dens=5); [s.w.poly('plain', [F.P(x, -.8, 0 if x else d), F.P(x, -.8, d if x else 0), F.P(x, 0, d if x else 0), F.P(x, 0, 0 if x else d)], col, dirt=.6, dens=4) for x in (0, F.W)]
    for e in (-w / 2 - .08, 0, w / 2 + .08):                                    # rails that climb with the steps
        m = max(2, round(L / 1.1)); P = [(lambda q, h: (q[0], h, q[1]))(a + u * L * j / m + n * e * S, y0 + (y1 - y0) * j / m) for j in range(m + 1)]
        for p in P: s.w.cyl('metal', (p[0], p[1] - .1, p[2]), (p[0], p[1] + 1.02 * S, p[2]), .026 * S, .026 * S, (.055, .085, .20), 6, dens=4)
        for p, q in zip(P, P[1:]): [s.w.cyl('metal', (p[0], p[1] + h * S, p[2]), (q[0], q[1] + h * S, q[2]), .024 * S, .024 * S, (.42, .45, .50), 6, dens=4) for h in (.55, 1.02)]
    for e in (-w / 2 - .22, w / 2 + .22): s.w.solids.append([list(map(float, a + u * t + n * (e + o) * S)) for t, o in ((0, -.05), (L, -.05), (L, .05), (0, .05))])
def ramplamp(s, p, h):
    if not s.inside(*p): return
    y = s.gy(*p); at = lambda v, a=0, b=0: (p[0] + a * S, y + v * S, p[1] + b * S); G_ = (.40, .41, .42); s.w.cyl('metal', at(-.1), at(1.1), .075 * S, .075 * S, (.05, .07, .16), 8, dens=4); s.w.cyl('metal', at(1.1), at(h), .055 * S, .04 * S, G_, 7, dens=4)
    for sg in (1, -1): s.w.cyl('metal', at(h - .05), at(h + .22, sg * .62, sg * .5), .025 * S, .025 * S, G_, 5, dens=4); s.w.cyl('trim', at(h + .22, sg * .55, sg * .44), at(h + .26, sg * 1.05, sg * .85), .10 * S, .13 * S, (.05, .052, .055), 8, dens=4)
    s.w.lamps.append(np.array(at(h + .05))); s.w.solids.append([[p[0] + a, p[1] + b] for a, b in ((-.06, -.06), (.06, -.06), (.06, .06), (-.06, .06))])
def mound(s, V_):
    """raised ground behind a retaining wall, thick with bushes and ivy"""
    pg = Polygon([(a, b) for a, b, _ in V_]); c = np.array(pg.representative_point().coords[0]); s.clear.append(pg.buffer(.3))
    if not s.inside(*c): return
    Y_ = [(x, s.gy(x, z) + h * S, z) for x, z, h in V_]; hc = np.mean([y for _, y, _ in Y_]) + .25; v = np.array([(c[0], hc, c[1])] + Y_); m = len(Y_); I = [[0, i, i % m + 1] for i in range(1, m + 1)]; f = np.cross(v[I[0][1]] - v[0], v[I[0][2]] - v[0]); I = I if f[1] > 0 else [[a, d, b] for a, b, d in I]; s.w.mesh('grass').add(v, Y, np.stack([v[:, 0], -v[:, 2]], 1), (.060, .075, .028), .5, 'g', I); s.w.solids.append([[float(a), float(b)] for a, b, _ in V_])
    from scipy.interpolate import LinearNDInterpolator as LN_; H_ = LN_(v[:, [0, 2]], v[:, 1]); r = random.Random(int(pg.area * 9)); x0, z0, x1, z1 = pg.bounds
    for k in range(int(pg.area * 1.5)):
        x, z = r.uniform(x0, x1), r.uniform(z0, z1); h = float(H_(x, z))
        if h == h: s.bush.append((r.randrange(2), x, z, r.uniform(.6, 1.5), h - .1 - s.yoff(x, z)))
    e = [np.array(p[:2]) for p in V_[:3]]
    for a, b, ya, yb in zip(e, e[1:], [q[1] for q in Y_], [q[1] for q in Y_][1:]):                                   # ivy hanging over the wall by the pavement
        for k in range(int(np.linalg.norm(b - a) / .42)): t = r.random(); q = a + (b - a) * t + [.42, .05]; s.bush.append((r.randrange(2), float(q[0]), float(q[1]), r.uniform(.4, .8), ya + (yb - ya) * t - r.uniform(-.1, .9) - s.yoff(*q)))
def paulthings(s):
    """after the street furniture"""
    W = s.w; r = random.Random(s.I * 7 + s.J)
    if sbox(480, 1330, 640, 1880).intersects(s.big): yellows(s, 'Kilbowie Road', sbox(480, 1340, 640, 1800)); yellows(s, 'Chalmers Street', sbox(490, 1755, 620, 1880)); yellows(s, 'Alexander Street', sbox(515, 1790, 545, 1850))
    if sbox(480, 1630, 620, 1880).intersects(s.big):
        signon(s, (503.0, 1766.2), (.2, -1), 'lowb', 1.1, 1.75, 2.2, (.30, .31, .32)); signon(s, (513.4, 1767.6), (-.5, .9), 'lowb', 1.1, 1.75, 2.2, (.02, .021, .023)); signon(s, (545.2, 1801.4), (-.5, -.9), 'natr', 1.25, 1.3, 3.0, (.25, .26, .27)); signon(s, (570.6, 1812.4), (-.72, .69), 'tcoop', 3.2, 1.8, 2.0, posts=2); signon(s, (490.2, 1777.6), (.2, -1), 'bathsh', 1.15, 1.4, 2.1)
        # the crossing by the co-op: red-brown surfacing, studs and zigzags
        for i in _RT.query(s.big):
            q = ROADS[i]
            if q['name'] != 'Chalmers Street': continue
            l, w = q['line'], q['w']; d0 = l.project(Point(544.6, 1798.4)); p, u, n = off(l, min(max(d0, .1), l.length - .1))
            if np.hypot(*(p - np.array([544.6, 1798.4]))) > 3: continue
            for k in range(8): a = -2.6 + k * .65; paint(s, [p + u * a - n * (w - .06), p + u * (a + .65) - n * (w - .06), p + u * (a + .65) + n * (w - .06), p + u * a + n * (w - .06)], (.150, .078, .064), .5, .009)
            for o in (-2.6, 2.6): m = 12; [paint(s, [p + u * (o + j) + n * (-w + 2 * w * (t + z) / m) for j, z in ((-.05, .3), (.05, .3), (.05, .62), (-.05, .62))], WHT, .35, .014) for t in range(m)]
            for t in (-w + .55, 0., w - .55):
                for e in (1, -1):
                    c = [p + u * e * (3.2 + 1.45 * j) + n * (t + .26 * (1 if j % 2 else -1)) for j in range(6)]; [paint(s, [a + (lambda z: np.array([-z[1], z[0]]))((b - a) / np.linalg.norm(b - a)) * .05, b + (lambda z: np.array([-z[1], z[0]]))((b - a) / np.linalg.norm(b - a)) * .05, b - (lambda z: np.array([-z[1], z[0]]))((b - a) / np.linalg.norm(b - a)) * .05, a - (lambda z: np.array([-z[1], z[0]]))((b - a) / np.linalg.norm(b - a)) * .05], WHT, .35, .014) for a, b in zip(c, c[1:])]
            for e, sgn in ((1, 1), (1, -1), (-1, 1), (-1, -1)): a = p + u * e * 2.9 + n * sgn * (w + .32); s.panels('guard', [a, a + u * e * 4.4], 1.1, 2.); 
        [stand(s, 'litter', q, (0, 1), .22) for q in ((541.4, 1792.6), (549.6, 1801.4), (508.6, 1773.0), (531.6, 1799.4))]
        [s.free_tree(q, k, h) for q, k, h in (((531.6, 1778.9), 6, 6.6), ((547.6, 1793.6), 6, 6.8), ((490.4, 1731.2), 0, 13.5))]; [s.inside(490.4 + a, 1731.2 + b) and s.bush.append((k_ % 2, 490.4 + a, 1727.0 + b, h_)) for k_, (a, b, h_) in enumerate(((-1.4, -2.2, .7), (-.2, -2.6, .8), (.9, -2.4, .65), (-.7, -1.4, .75), (.5, -1.2, .8), (1.4, -1.6, .6)))]
        TR_ = random.Random(77)
        for i_, (x, z) in enumerate(((565.4, 1829.6), (569.6, 1834.6), (573.4, 1838.4), (577.6, 1842.8), (581.8, 1846.8), (586.4, 1851.0), (591.2, 1854.6), (596.0, 1858.6))): s.free_tree((x, z), (0, 1, 0, 2, 0, 1, 0, 0)[i_], 8.5 + 3.2 * TR_.random())
        for i_ in range(46): t = i_ / 45 * 41.5; A_, B_ = np.array([562.4, 1823.6]), np.array([597.6, 1856.8]); q = A_ + (B_ - A_) * i_ / 45 + np.array([-.72, .70]) * TR_.uniform(.9, 2.6); s.inside(*q) and s.bush.append((TR_.randrange(2), float(q[0]), float(q[1]), TR_.uniform(1.0, 2.1), 1.0))
        sylvania(s, r)
        # cars in the yard and along the back wall, and the store's vans
        for k in range(12):
            if k in (3, 7, 10): continue
            t = k / 11; p = np.array([534.2, 1674.5]) * (1 - t) + np.array([528.6, 1706.0]) * t; s.car(p, np.array([.985, .172]) * (1 if r.random() < .7 else -1), random.Random(k * 7 + 3))
        for p, u in (((519.6, 1746.5), (.985, .17)), ((519.2, 1748.6), (.985, .17)), ((518.4, 1752.8), (.985, .17)), ((518.0, 1754.9), (-.985, -.17)), ((516.9, 1760.6), (.985, .17)), ((514.6, 1733.2), (.2, -.98)), ((522.6, 1719.4), (-.2, .98))): s.car(np.array(p), np.array(u), random.Random(int(p[1] * 10)))
        for (x, z, u, col) in ((524.6, 1744.6, (.17, -.98), (.03, .10, .05)), (526.0, 1744.9, (.17, -.98), (.04, .045, .05)), (518.6, 1741.2, (.98, .17), (.04, .045, .05))):
            if s.inside(x, z): y = s.gy(x, z); f = bframe(s, (x, z), u, y, 'trim', col, 1.3); obox(s, f, 0, 1.3, .12, 1.25, -.5, .5, 'trim', col); obox(s, f, -.04, 1.34, 1.25, 1.36, -.55, .55, 'trim', tuple(.8 * v for v in col)); solid(s, f, 0, 1.3, -.5, .5)
    if POLZ.intersects(s.big): polthings(s)
    if MCMZ.intersects(s.big): mcmthings(s)
def _free_tree(s, p, k, h):
    if s.inside(*p): s.trees = [t for t in s.trees if math.hypot(t[1] - p[0], t[2] - p[1]) > 2.4]; s.trees.append((k, p[0], p[1], h)); s.clear.append(Point(p).buffer(2.2))
Tile.free_tree = _free_tree
def ringbed(s, c, rad, h=.55, col=(.215, .072, .048)):
    """a round raised bed with a red-painted wall, grass in the middle and shrubs"""
    c = np.array(c, float)
    if not s.big.contains(Point(c)): return
    pts = [tuple(c + rad * np.array([math.cos(a), math.sin(a)])) for a in np.linspace(0, 2 * math.pi, 25)]; s.wall(pts, h, .34, 'plain', col, (.27, .10, .07), dirt=.6)
    if s.inside(*c):
        y = s.yoff(*c) + (h - .12) * S; v = [(c[0], y + .10, c[1])] + [(x, y, z) for x, z in pts[:-1]]; q = np.array(v); I = [[0, i + 1 if i < 24 else 1, i] for i in range(1, 25)]; f = np.cross(q[I[0][1]] - q[0], q[I[0][2]] - q[0]); I = I if f[1] > 0 else [[a, d, b] for a, b, d in I]; s.w.mesh('grass').add(q, Y, np.stack([q[:, 0], -q[:, 2]], 1), GCOL['grass'], .3, 'g', I)
        [s.bush.append((i % 2, c[0] + rad * .5 * math.cos(i * 1.9), c[1] + rad * .5 * math.sin(i * 1.9), .85 + .2 * (i % 3), y - s.yoff(*c))) for i in range(6)]; s.trees.append((6, c[0], c[1], 5.2)); s.clear.append(Point(c).buffer(rad + .4))
def sylvania(s, r):
    ringbed(s, (542.9, 1767.2), 1.95); ringbed(s, (545.4, 1752.6), 1.8)
    p = np.array([538.9, 1779.2])
    if s.inside(*p):
        v = np.array([-.25, .97]); u = np.array([v[1], -v[0]]); y = s.gy(*p); f = Frame(s.w, p - u * .55 * S, p + u * .55 * S, y, 1, 'trim', (.02, .05, .20)); obox(s, f, 0, 1.1, 0, 2.35, -.14, .14, 'trim', (.02, .05, .20)); sign3(None, f, 'clydt', .05, .16, 1.0, 2.1, .15, .5); g = Frame(s.w, p + u * .55 * S, p - u * .55 * S, y, 1, 'trim', (.02, .05, .20)); sign3(None, g, 'clydt', .05, .16, 1.0, 2.1, .15, .5); solid(s, f, 0, 1.1, -.14, .14)
    [stand(s, 'bench', q, (1, .18), .5) for q in ((541.2, 1758.6), (543.6, 1758.9))]
    for q in ((536.6, 1781.6), (537.6, 1782.8)): s.inside(*q) and (cylp(s, (q[0], s.gy(*q) - .05, q[1]), (q[0], s.gy(*q) + 1.0 * S, q[1]), .075, (.20, .06, .04)), s.w.solids.append([[q[0] + a, q[1] + b] for a, b in ((-.06, -.06), (.06, -.06), (.06, .06), (-.06, .06))]))
SYLP = [(Polygon([(538.6, 1776.6), (546.9, 1733.4), (552.0, 1733.7), (547.7, 1758), (543.0, 1782.6), (542.7, 1785.2), (553.2, 1796.6), (562.8, 1807.6), (560.6, 1809.2), (548.4, 1796.4), (537.2, 1784.6), (529.6, 1777.4), (529.2, 1774.7)]).buffer(0), (.255, .245, .228))]
# ---------------------------------------- the police office and Montrose Street
POLZ = sbox(738, 1236, 830, 1345)
def polground(s):
    P0, P1 = np.array([741.1, 1261.25]), np.array([810.3, 1272.35]); u = (P1 - P0) / np.linalg.norm(P1 - P0); o = np.array([-u[1], u[0]]); w = np.linalg.norm(P1 - P0) / 9; s.surf += [('tar', Polygon([P0 + o * 3.2 - u, P1 + o * 3.2 + u, P1 + o * 7.5 + u, P0 + o * 7.5 - u]), (.150, .145, .135), 2)] + [('slab', Polygon([P0 + u * (w * (k + .5) + a) + o * b for a, b in ((-.85, 0), (.85, 0), (.85, 3.25), (-.85, 3.25))]), (.21, .20, .185), 1) for k in range(9)]; s.clear.append(Polygon([P0 - u, P1 + u, P1 + o * 5 + u, P0 + o * 5 - u]))
    ML = LineString([(757.8, 1273), (777.6, 1277.3), (789.5, 1281.3), (798, 1286.5), (807.2, 1294.3), (816.3, 1305.8), (827.7, 1324.4), (833, 1333)]); side = Polygon([(785.5, 1290.2), (794, 1280), (840, 1330), (812, 1330), (806.5, 1319.5), (784, 1318.6)])
    s.surf += [('grass', side.intersection(ML.buffer(6.3).difference(ML.buffer(3.7))).difference(LineString([(780, 1285.8), (789.7, 1292.9)]).buffer(1.9)), (.085, .110, .038), 1), ('tar', Polygon([(784.6, 1303), (787, 1291.5), (790, 1287), (800, 1288), (820, 1312), (812, 1318.4), (783.4, 1317.6)]).difference(ML.buffer(6.3)), (.112, .106, .100), 2)]; s.surf.append(('tar', Polygon([(809.0, 1288.4), (811.4, 1284.2), (816.8, 1280.8), (818.6, 1285.2), (814.4, 1286.8), (811.2, 1289.8)]), (.17, .16, .145), 1)); s.clear.append(Polygon([(777.5, 1289.6), (787.0, 1291.9), (784.7, 1303.0), (776.5, 1301.4)]).buffer(1.))
def polthings(s):
    for k in range(7): p = np.array([789.6, 1311.8]) * (1 - k / 6) + np.array([794.6, 1297.4]) * k / 6; s.car(p, np.array([.93, .36]) * (1 if k % 3 else -1), random.Random(k * 11 + 2))
    [s.free_tree(q, 2, h) for q, h in (((800.4, 1319.6), 11.), ((802.6, 1320.6), 12.), ((801.2, 1322.2), 10.5), ((803.6, 1322.6), 9.5))]; s.panels('rail', [(780.5, 1322.9), (795.7, 1317.5), (799.4, 1326.4), (818.8, 1320.9)], 1.05, 2.); s.panels('rail', [(756.5, 1318.6), (772.2, 1313.4)], 1.05, 2.)
    # the old stone gateway at the bend: tall piers, black iron gates and a little one beside
    ST = (.150, .125, .090); GP = [(826.3, 1285.4), (825.2, 1289.6), (824.5, 1291.7)]
    for p in GP: s.pier(np.array(p), np.array([.25, -.97]), 2.7, 'rubble2', ST, .68); s.pier(np.array(p), np.array([.25, -.97]), 2.95, 'plain', (.13, .11, .085), .5)
    for a, b in ((GP[1], GP[2]),): s.panels('rail', [a, b], 1.8, 1.6)
    q0, q1 = np.array(GP[0]), np.array(GP[1]); s.panels('rail', [q0, q0 + [1.9, .9]], 1.8, 1.4); s.panels('rail', [q1, q1 + [1.7, 1.2]], 1.8, 1.4)
    s.panels('rail', [(812.2, 1283.6), (815.6, 1281.0), (817.4, 1277.4)], .9, 2.)
    for q, u_, k in (((811.6, 1286.8), (.72, -.69), 3), ((814.4, 1284.2), (.80, -.60), 12)): s.car(np.array(q), np.array(u_), random.Random(k))
    # front gardens of the terrace: low walls with a cope, clipped hedges, a pair of paths to the shared doors
    P0, P1 = np.array([741.1, 1261.25]), np.array([810.3, 1272.35]); u = (P1 - P0) / np.linalg.norm(P1 - P0); o = np.array([-u[1], u[0]]); w = np.linalg.norm(P1 - P0) / 9; r = random.Random(41); dg = 3.1
    for k in range(9):
        a = P0 + u * w * k
        for t0, t1 in ((.05, w / 2 - .95), (w / 2 + .95, w - .05)):
            p, q = a + u * t0 + o * dg, a + u * t1 + o * dg; col = r.choice([(.55, .52, .45), (.33, .30, .26), (.27, .070, .055), (.50, .48, .43), (.24, .11, .07)]); s.wall([p, q], .55 + .15 * r.random(), .24, 'plain', col, tuple(min(.6, 1.15 * x) for x in col), dirt=.6)
            if r.random() < .72: s.hedge([p - o * .42 + u * .1, q - o * .42 - u * .1], 1.25 + .4 * r.random(), random.Random(k * 3))
            else: [s.bush.append((j % 2, *(p + (q - p) * (j + .5) / 5 - o * (.6 + .8 * r.random())), .5 + .6 * r.random())) for j in range(5) if s.inside(*(p + (q - p) * (j + .5) / 5))]
        s.wall([a + o * .6, a + o * (dg - .1)], .7, .18, 'plain', (.36, .31, .25), (.40, .36, .30), dirt=.6)
        if k % 2 == 0 or r.random() < .6: p = a + u * r.uniform(1.8, w - 1.8) + o * (dg + 1.35); s.car(p, u * (1 if r.random() < .5 else -1), random.Random(k * 13 + 5))
# ---------------------------------------- McMonagles: the ship on the canal
_MA, _MB = np.array([696.3, 1685.3]), np.array([720.3, 1692.6]); _MU = (_MB - _MA) / np.linalg.norm(_MB - _MA); _MN = np.array([-_MU[1], _MU[0]]); _MC = (_MA + _MB) / 2; MP = lambda a, o: _MC + (_MU * a + _MN * o) * S      # a metres towards the bow, o metres to starboard (south)
MCMZ = sbox(676, 1655, 748, 1722); _BAS = Polygon([MP(*q) for q in ((-18.6, -4.1), (18.8, -4.1), (18.8, 3.8), (-18.6, 3.8))])
for _i, (_g, _y, _k) in enumerate(_WB):
    if _k != 'river' and _g.distance(Point(_MC)) < 6 and _g.area > 200: _WB[_i] = (_g.union(_BAS).buffer(.05).buffer(-.05), _y, _k)
_WT = STRtree([q for q, _, _ in _WB])
def mcmground(s):
    s.clear.append(_BAS.buffer(1.0)); s.clear.append(LineString([(694, 1668), (727, 1677.6)]).buffer(1.2)); HG = [(697.6, 1668.2), (706, 1670.8), (716, 1673.9), (726.6, 1677.2)]; s.hedge([np.array(p, float) for p in HG], 1.35, random.Random(5)); s.panels('rail', [(690, 1691.0), (700.2, 1694.2), (714, 1698.6), (727.6, 1702.6), (736.6, 1704.7)], 1.15, 2.); s.panels('guard', [(739.6, 1690.6), (737.55, 1699.0)], 1.1, 2.)
def mcmthings(s):
    W = s.w; g = next(((yy) for g, yy, kd in s.water if kd != 'river' and g.distance(Point(_MC)) < 3), None)
    if s.inside(735.6, 1698.2):                                                 # blue tanks on the quay
        y = s.gy(740.4, 1698.2) - .10; f = bframe(s, (736.6, 1699.4), (-.217, .976), y, 'trim', (.012, .030, .11), 2.2); obox(s, f, 0, 2.2, -1.2, 1.15, -.5, .5, 'trim', (.012, .030, .11)); solid(s, f, 0, 2.2, -.5, .5)
    if s.inside(738.0, 1697.4):                                                 # the concrete block with a panel in relief where the canal meets the road
        CB = (.145, .134, .118)
        for q_, w_ in (((738.35, 1698.3), 1.9), ((736.75, 1704.6), 1.5)):
            p = np.array(q_); v = np.array([.976, .217]); u = np.array([v[1], -v[0]]); y = s.gy(740.6, p[1]); f = Frame(W, p - u * w_ / 2 * S, p + u * w_ / 2 * S, y, 1, 'plain', CB); obox(s, f, 0, w_, -2.6, 1.42, -1.3, 0, 'plain', CB, .9); f.box('plain', -.07, w_ + .07, 1.42, 1.60, -1.37, .07, tuple(1.15 * t for t in CB), .9, 'flrtu', dens=5); [f.box('plain', .42 + (i % 2) * .1, w_ - .42 - (i % 3) * .1, .28 + i * .125, .35 + i * .125, 0, .045, (.075, .062, .052), .8, 'flrtu', dens=6) for i in range(7)]; solid(s, f, 0, w_, -1.3, 0)
    if g is None or not s.inside(*_MC): return
    ship(s, g)
    for q in ((701.6, 1675.4), (705.6, 1676.0), (709.6, 1677.6), (713.2, 1678.4), (717.4, 1680.2), (703.6, 1678.8)):
        if s.inside(*q): c_ = type('C', (), {})(); c_.w = W; ptable(c_, np.array(q), np.array([.957, .29]))
    for q in ((702.2, 1672.4), (711.4, 1675.4), (720.8, 1678.4)):               # white flagpoles and lollipop lamps
        if s.inside(*q): y = s.gy(*q); cylp(s, (q[0], y - .1, q[1]), (q[0], y + 9.5 * S, q[1]), .07, (.60, .61, .61), 'metal', 7, .04); W.solids.append([[q[0] + a, q[1] + b] for a, b in ((-.06, -.06), (.06, -.06), (.06, .06), (-.06, .06))])
    for q in ((698.4, 1677.6), (707.6, 1680.6), (716.6, 1683.4), (725.4, 1686.0)):
        if s.inside(*q): y = s.gy(*q); at = lambda v: (q[0], y + v * S, q[1]); cylp(s, at(-.1), at(3.9), .055, (.34, .35, .36), 'metal'); cylp(s, at(3.9), at(4.1), .10, (.55, .54, .48), 'trim', 9, .34); cylp(s, at(4.1), at(4.18), .42, (.30, .31, .31), 'metal', 12, .40); W.lamps.append(np.array(at(3.85))); W.solids.append([[q[0] + a, q[1] + b] for a, b in ((-.06, -.06), (.06, -.06), (.06, .06), (-.06, .06))])
def ship(s, y0):
    """a white two-decked ship with a navy brow and funnels: restaurant below, takeaway window, bridge looking out over Argyll Road"""
    W = s.w; WH, NV, GL = (.66, .665, .665), (.026, .046, .125), (.020, .026, .036); P = lambda a, h, o: (lambda q: (q[0], y0 + h * S, q[1]))(MP(a, o)); ctx = type('C', (), {})(); ctx.w = W; ctx.r = random.Random(3); ctx.rn = ctx.r; ctx.doors = []; ctx.open = lambda *a: True
    H1 = lambda a: 3.35 + max(0, a - 6) ** 2 * .008; hull = [(-17, 2.9), (8, 3.15), (11.4, 2.95), (14.0, 2.25), (15.9, 1.15), (16.7, 0)]; ring_ = hull + [(a, -o) for a, o in hull[::-1][1:]]
    def side(sg):                                                              # one side as frames, seen from outside: sg +1 = south
        o = []
        for (a, b), (c_, d) in zip(hull, hull[1:]):
            p, q = MP(a, sg * b), MP(c_, sg * d); p, q = (p, q) if sg > 0 else (q, p); F = Frame(W, p, q, y0 - .5 * S, 1, 'trim', WH, .35, 7); o.append((F, a, c_))
        return o
    for sg in (1, -1):
        for i, (F, a, c_) in enumerate(side(sg)):
            L = F.W; ha, hc = H1(a) + .5, H1(c_) + .5; (h0, h1) = (ha, hc) if sg > 0 else (hc, ha); W.poly('trim', [F.P(0, 0, 0), F.P(L, 0, 0), F.P(L, h1, 0), F.P(0, h0, 0)], WH, dirt=.35, dens=8); F.box('trim', 0, L, 0, .82, 0, .012, NV, .4, 'f', dens=6)
            t = .55 if i else .10; W.poly('trim', [F.P(0, h0 - .1, .05), F.P(L, h1 - .1, .05), F.P(L, h1 + t, .05), F.P(0, h0 + t, .05)], WH, dirt=.3, dens=6); W.poly('trim', [F.P(0, h0 - .12, .06), F.P(L, h1 - .12, .06), F.P(L, h1 + .08, .06), F.P(0, h0 + .08, .06)], NV, dirt=.3, dens=6); W.poly('trim', [F.P(0, h0 + t, .05), F.P(L, h1 + t, .05), F.P(L, h1 + t, -.12), F.P(0, h0 + t, -.12)], NV, dirt=.3, dens=5)
            i and W.poly('trim', [F.P(L, h1 - .1, -.12), F.P(0, h0 - .1, -.12), F.P(0, h0 + t, -.12), F.P(L, h1 + t, -.12)], WH, dirt=.3, dens=5)
            U = lambda q: (q + 17) if sg > 0 else L - (q + 17)                     # a metres along the ship -> along this side
            def port(u, v): W.cyl('trim', F.P(u, v, .0), F.P(u, v, .05), .27 * S, .27 * S, (.55, .56, .57), 14, dens=6); A_ = [2 * math.pi * k / 14 for k in range(14)]; W.poly('trim', [F.P(u + .27 * math.cos(t_), v + .27 * math.sin(t_), .052) for t_ in A_], (.55, .56, .57), dens=6); W.poly('glass', [F.P(u + .20 * math.cos(t_), v + .20 * math.sin(t_), .06) for t_ in A_], (.3, .24, .14) if NIGHT else (0, 0, 0), uv=[(SG['inight'][0] + .01, SG['inight'][1] + .01)] * 14, dens=6)
            def pane(u, w, v, h, fr=NV, n=1, lit=.6, ins='icafe'): F.box('trim', u - .06, u + w + .06, v - .06, v + h + .06, 0, .03, fr, .2, 'flrtu', dens=6); A = SG[ins]; col = tuple(lit * x for x in WRM) if NIGHT else (0, 0, 0); [F.q('glass', u + w * k / n + .02, v, u + w * (k + 1) / n - .02, v + h, .035, col, 0, uv=[(A[0], A[1]), (A[2], A[1]), (A[2], A[3]), (A[0], A[3])], dens=8) for k in range(n)]; NIGHT and W.emit.append((np.array([F.P(u, v, .05), F.P(u + w, v, .05), F.P(u + w, v + h, .05), F.P(u, v + h, .05)]), F.N, tuple(.6 * x for x in col)))
            if i == 0 and sg > 0:
                pane(U(-10.6), .62, 1.35, 1.25); pane(U(-9.7), .62, 1.35, 1.25); pane(U(.6), 1.0, 1.2, 1.3, (.55, .56, .57)); [port(U(q), 1.75) for q in (4.2, 5.9, 7.5)]; F.box('metal', U(.8), U(4.4), .35, .72, .02, .10, (.12, .13, .14), .5, 'flrtu', dens=5)
                q0, q1 = U(-8.2), U(-5.4); obox_ = lambda a_, b_, v0, v1, d1, col: F.box('trim', a_, b_, v0, v1, 0, d1, col, .3, 'flrtu', dens=7); obox_(q0, q1, .35, 3.0, 1.5, (.60, .605, .60)); c0 = (q0 + q1) / 2; F.box('trim', c0 - .42, c0 + .42, .9, 2.6, 1.5, 1.52, (.10, .12, .16), .1, 'f', dens=7); F.box('trim', q0 - .02, q0, 1.5, 2.5, .4, 1.1, GL, .1, 'l', dens=6)
                T_ = [F.P(q0 - .25, 3.0, 1.75), F.P(q1 + .25, 3.0, 1.75), F.P(q1 + .25, 3.0, -.0), F.P(q0 - .25, 3.0, -.0)]; pk = F.P(c0, 3.95, .75); [W.poly('tile', [T_[k], T_[(k + 1) % 4], pk], (.15, .050, .030), dirt=.5, dens=6, two=True) for k in range(4)]
            if i == 0 and sg < 0:
                pane(U(4.6) - .5, 1.1, .75, 2.1, (.55, .56, .57), 1, .1, 'inight'); pane(U(-1.0) - 1.4, 2.8, .7, 2.2, (.08, .10, .12), 2, .7); pane(U(-4.6) - 1.0, 2.0, .7, 2.2, (.55, .56, .57), 2, .7); pane(U(-9.4) - 2.8, 5.6, 1.25, 1.6, (.60, .61, .61), 4, .75); pane(U(-13.4) - .5, 1.0, .65, 2.15, (.55, .56, .57), 1, .5); F.box('trim', U(-15.2) - 1.1, U(-15.2) + 1.1, 1.2, 2.7, 0, .06, (.60, .59, .56), .2, 'flrtu', dens=6); sign3(None, F, 'mcmenu', U(-15.2) - 1.0, 1.26, 2.0, 1.36, .07, .4); [port(U(q), 1.85) for q in (6.6, 7.6)]
            if i == 1: port(L * .5, 1.9); sg > 0 and sign3(None, F, 'debra', .4, 2.75, min(2.2, L - .5), .42, .02, .1)
            if i == 2 and sg < 0: port(L * .5, 1.95); sign3(None, F, 'debra', .3, 2.8, min(2.2, L - .4), .42, .02, .1)
    # decks and the upper storey
    dk = [P(a, H1(a) - .02, o) for a, o in ring_]; W.poly('plain', dk if np.cross(np.subtract(dk[1], dk[0]), np.subtract(dk[2], dk[0]))[1] > 0 else dk[::-1], (.30, .30, .29), dirt=.5, dens=4); st_ = [P(-17, -.5, 2.9), P(-17, -.5, -2.9), P(-17, 6.3, -2.9), P(-17, 6.3, 2.9)]; nv = np.cross(np.subtract(st_[1], st_[0]), np.subtract(st_[2], st_[0])); W.poly('trim', st_ if nv @ np.array([-_MU[0], 0, -_MU[1]]) > 0 else st_[::-1], WH, dirt=.4, dens=6)
    U0, UT = 3.3, 6.25; up = [(-17, 2.9), (6.6, 3.1), (9.9, 2.35), (10.9, 1.05)]; tp = [(-17, 2.9), (6.6, 3.1), (8.9, 2.35), (9.6, 1.05)]      # the bridge front leans back
    U3 = [(a, o) for a, o in up] + [(a, -o) for a, o in up[::-1]]; T3 = [(a, o) for a, o in tp] + [(a, -o) for a, o in tp[::-1]]
    for k in range(len(U3) - 1):
        (a, o), (b, q), (a2, o2), (b2, q2) = U3[k], U3[k + 1], T3[k], T3[k + 1]; z = [P(a, U0, o), P(b, U0, q), P(b2, UT, q2), P(a2, UT, o2)]; nv = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0])); mid = np.mean(z, 0) - np.array(P(-2, 4.8, 0)); fl = nv @ mid < 0; z = z[::-1] if fl else z; W.poly('trim', z, WH, dirt=.35, dens=7); n_ = nv / np.linalg.norm(nv) * (-1 if fl else 1); A, B_, C_, D_ = [np.array(v) for v in ([P(a, U0, o), P(b, U0, q), P(b2, UT, q2), P(a2, UT, o2)] if not fl else [P(b, U0, q), P(a, U0, o), P(a2, UT, o2), P(b2, UT, q2)])]; L = np.linalg.norm(B_ - A) / S; pt = lambda u, v, d=.03: (A * (1 - u) + B_ * u) * (1 - v) + (D_ * (1 - u) + C_ * u) * v + n_ * d * S
        def win(u0, u1, v0, v1, fr=NV, lit=.55): W.poly('trim', [pt(u0 - .06 / L, v0 - .02), pt(u1 + .06 / L, v0 - .02), pt(u1 + .06 / L, v1 + .02), pt(u0 - .06 / L, v1 + .02)], fr, dens=7); A_ = SG['ipub']; col = tuple(lit * x for x in WRM) if NIGHT else (0, 0, 0); W.poly('glass', [pt(u0, v0, .045), pt(u1, v0, .045), pt(u1, v1, .045), pt(u0, v1, .045)], col, uv=[(A_[0], A_[1]), (A_[2], A_[1]), (A_[2], A_[3]), (A_[0], A_[3])], dens=8); NIGHT and W.emit.append((np.array([pt(u0, v0, .06), pt(u1, v0, .06), pt(u1, v1, .06), pt(u0, v1, .06)]), n_, tuple(.5 * x for x in col)))
        if k in (1, 2, 3, 4, 5) and L > 1.2 and k not in (0, 6): win(.10, .90, .30, .86, (.03, .035, .04), .35)
        if k == 0 or k == 6:                                                    # the long sides
            sth = k == 0; f_ = (lambda q: ((q + 17) / L) if (not fl) == sth else 1 - (q + 17) / L); wn = lambda q0, q1, v0=.32, v1=.80: win(*sorted((f_(q0), f_(q1))), v0, v1)
            if sth: wn(-15.6, -15.0); [wn(-11.4 + j * 1.08, -10.6 + j * 1.08) for j in range(11)]; wn(3.2, 5.9, .26, .88)
            else: [wn(q, q + .95) for q in (-15.6, -14.5, -13.4, -10.0, -8.9, -5.2, -4.1, -3.0, -1.9, -.8, .3, 1.4)]; [W.poly('trim', [pt(u - .3 / L, .46), pt(u + .3 / L, .46), pt(u + .3 / L, .66), pt(u - .3 / L, .66)], GL, dens=6) for u in (f_(4.2), f_(5.4))]
    rf = [P(a, UT, o) for a, o in T3]; W.poly('felt', rf if np.cross(np.subtract(rf[1], rf[0]), np.subtract(rf[2], rf[0]))[1] > 0 else rf[::-1], (.20, .205, .21), dirt=.5, dens=4)
    bw = [(-6.5, 3.55), (6.9, 3.65), (10.4, 2.9), (11.6, 1.2)]; B3 = bw + [(a, -o) for a, o in bw[::-1]]; bi = [(-6.5, 2.6), (6.0, 2.7), (8.4, 2.0), (9.2, .8)]; I3 = bi + [(a, -o) for a, o in bi[::-1]]      # the navy brow over the forward half
    for k in range(len(B3)):
        j = (k + 1) % len(B3)
        for z in ([P(B3[k][0], UT - .18, B3[k][1]), P(B3[j][0], UT - .18, B3[j][1]), P(B3[j][0], UT + .12, B3[j][1]), P(B3[k][0], UT + .12, B3[k][1])], [P(B3[k][0], UT + .12, B3[k][1]), P(B3[j][0], UT + .12, B3[j][1]), P(I3[j][0], UT + .62, I3[j][1]), P(I3[k][0], UT + .62, I3[k][1])]): nv = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0])); W.poly('trim', z if nv @ (np.mean(z, 0) - np.array(P(1, UT - 1.5, 0))) > 0 else z[::-1], NV, dirt=.3, dens=6)
    for z, col in (([P(a, UT - .18, o) for a, o in B3], (.40, .41, .42)), ([P(a, UT + .62, o) for a, o in I3], (.10, .12, .17))): up_ = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0; W.poly('trim', z if up_ == (col[0] < .2) else z[::-1], col, dirt=.4, dens=4)
    def funnel(a, o, h, w=1.0, ln=2.0):
        base = UT + .55 if a > -6 else UT; Q = lambda t, v, e: P(a + t - v * .30, base + v, o + e); sec = [(0, ln, w), (h * .82, ln * .52, w * .8), (h, ln * .50, w * .8)]
        for (v0, l0, w0), (v1, l1, w1), col in ((sec[0], sec[1], NV), (sec[1], sec[2], WH)):
            c0 = [(-l0 / 2, -w0 / 2), (l0 / 2, -w0 / 2), (l0 / 2, w0 / 2), (-l0 / 2, w0 / 2)]; c1 = [(-l1 / 2 - (.55 if col is WH else 0), -w1 / 2), (l1 / 2, -w1 / 2), (l1 / 2, w1 / 2), (-l1 / 2 - (.55 if col is WH else 0), w1 / 2)]; c0 = c1 if col is WH and 0 else c0
            for k in range(4): j = (k + 1) % 4; z = [Q(c0[k][0], v0, c0[k][1]), Q(c0[j][0], v0, c0[j][1]), Q(c1[j][0], v1, c1[j][1]), Q(c1[k][0], v1, c1[k][1])]; nv = np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0])); W.poly('trim', z if nv @ (np.mean(z, 0) - np.array(Q(0, (v0 + v1) / 2, 0))) > 0 else z[::-1], col, dirt=.3, dens=7)
            z = [Q(t, v1, e) for t, e in c1]; W.poly('trim', z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1], col, dirt=.3, dens=5)
    for sg in (1, -1): funnel(4.6, sg * 2.15, 3.3); funnel(-2.4, sg * 2.15, 3.3)
    funnel(-10.6, .6, 2.1, .8, 1.3)
    for sg in (1, -1):                                                          # the name between the funnels, on both sides
        p, q = MP(-1.6, sg * 2.75), MP(3.4, sg * 2.75); p, q = (p, q) if sg > 0 else (q, p); F = Frame(W, p, q, y0, 1, 'trim', WH, .2, 7); F.box('trim', 0, F.W, UT + .62, UT + 1.98, -.10, 0, WH, .3, 'flrtu', dens=6); W.poly('trim', [F.P(F.W, UT + .62, -.10), F.P(0, UT + .62, -.10), F.P(0, UT + 1.98, -.10), F.P(F.W, UT + 1.98, -.10)], WH, dens=5); sign3(None, F, 'mcmon', 0, UT + .66, F.W, 1.3, .015, .7)
        if sg < 0: p, q = MP(-9.6, -2.6), MP(-4.4, -2.6); F = Frame(W, q, p, y0, 1, 'trim', WH, .2, 7); F.box('trim', 0, F.W, UT + .1, UT + 1.05, -.10, 0, WH, .3, 'flrtu', dens=6); W.poly('trim', [F.P(F.W, UT + .1, -.10), F.P(0, UT + .1, -.10), F.P(0, UT + 1.05, -.10), F.P(F.W, UT + 1.05, -.10)], WH, dens=5); sign3(None, F, 'fishp', 0, UT + .12, F.W, .9, .015, .7)
    for a, o, w, h in ((-7.4, -.6, 1.6, 1.0), (-13.5, 1.2, 1.4, .9), (.8, .2, 2.2, 1.2)): F = Frame(W, MP(a - w / 2, o + .6), MP(a + w / 2, o + .6), y0, 1, 'metal', (.36, .37, .38)); b_ = UT + (.6 if a > -6 else 0); F.box('metal', 0, w, b_, b_ + h, -1.2, 0, (.36, .37, .38), .4, 'flrtu', dens=5); W.poly('metal', [F.P(w, b_, -1.2), F.P(0, b_, -1.2), F.P(0, b_ + h, -1.2), F.P(w, b_ + h, -1.2)], (.36, .37, .38), dens=4)
    for k in range(3): W.cyl('metal', P(.4 + k * .5, UT + 1.9 + .2 * k, .3), P(1.0 + k * .5, UT + 2.3, .8), .28 * S, .28 * S, (.42, .43, .44), 10, dens=5)
    # gangways: a blue-railed ramp to the door on the north side, a grated step on the south
    for a0, a1, o, sg in ((-3.0, 1.2, -4.2, -1), (-8.0, -5.6, 4.0, 1)):
        z = [P(a0, .62, sg * 3.0), P(a1, .62, sg * 3.0), P(a1, .62, sg * 5.2), P(a0, .62, sg * 5.2)]; W.poly('plain', z if np.cross(np.subtract(z[1], z[0]), np.subtract(z[2], z[0]))[1] > 0 else z[::-1], (.30, .29, .27), dirt=.5, dens=5)
        for a in (a0, a1): [W.cyl('trim', P(a, .62, sg * o_), P(a, 1.65, sg * o_), .03 * S, .03 * S, (.02, .06, .20), 6, dens=4) for o_ in (3.2, 4.2, 5.1)]; [W.cyl('trim', P(a, h, sg * 3.2), P(a, h, sg * 5.1), .025 * S, .025 * S, (.02, .06, .20), 6, dens=4) for h in (1.15, 1.65)]
    [W.cyl('trim', P(-6 + k * 3.4, UT + 3.1 - .25 * abs(1.5 - k), 2.1), P(-2.6 + k * 3.4, UT + 3.1 - .25 * abs(.5 - k), 2.1), .008 * S, .008 * S, (.03, .03, .03), 3, dens=3, occ=False) for k in range(3)]
    W.solids.append([list(map(float, MP(a, o))) for a, o in ring_]); NIGHT and [W.pts.append((np.array(P(a, 3.4, o)), (1, .80, .52), 1.5)) for a, o in ((-12, -4.6), (-3, -4.8), (4, -4.6), (-8, 4.8), (2, 4.6))]
    if NIGHT:
        for sg in (1, -1): [W.bulbs.append((*P(a, UT + .2, sg * 3.7), 0, .8, random.random(), 1.) if 0 else (P(a, UT + .15, sg * (3.7 if a > -6 else 3.0))[0], P(a, UT + .15, 0)[1], P(a, 0, sg * (3.7 if a > -6 else 3.0))[2], 0, .8, (a * 7.13) % 1)) for a in np.arange(-16.5, 7, .32)]
# ---------------------------------------- the red plate girders that carry the railway over the streets
GIRD = {97696464: (292287927, 'rail'), 118930116: (292287923, 'stone'), 118930114: (292287924, 'rail'), 97696431: (292287916, 'stone')}; _GTW = {v[0]: k for k, v in GIRD.items()}
_AST, _ASD = (.215, .165, .112), (.11, .09, .068)
def _hit(p, u, q, v):
    """how far along p+u the line q+v is met"""
    d = u[0] * v[1] - u[1] * v[0]; return ((q[0] - p[0]) * v[1] - (q[1] - p[1]) * v[0]) / d
def girder(s, b):
    b2 = next(x for x in SP.BRIDGES if x['id'] == GIRD[b['id']][0]); kind = GIRD[b['id']][1]; W = s.w; A = [np.array(x['l'].coords)[:, :2] for x in (b, b2)]; A[1] = A[1][::-1]; e0, e1 = (A[0][0] + A[1][0]) / 2, (A[0][-1] + A[1][-1]) / 2; c = (e0 + e1) / 2
    if not s.inside(*c): return
    u = (e1 - e0) / np.linalg.norm(e1 - e0); n = np.array([-u[1], u[0]]); LL = np.linalg.norm(e1 - e0); hs = [abs((x - c) @ n) for a in A for x in a]; H = max(hs) + 1.55 + .35; z = side_of(tuple(c), 14)
    ye = [float(np.interp(0, *zip(*deck_of(b)))), float(np.interp(b['l'].length, *zip(*deck_of(b))))]; Yd = lambda t: ye[0] + (ye[1] - ye[0]) * (t / LL); rd = z[3] if abs(z[3] @ n) > .3 else z[4]; rn = np.array([-rd[1], rd[0]]); rn = rn if rn @ u > 0 else -rn; a = z[2]; w = z[0]['w']; r = random.Random(b['id'])
    PV = unary_union([s.pp.context if hasattr(s.pp, 'context') else Polygon()])
    def edge(sg):
        """the outer edge of the pavement"""
        t = w + .4
        while t < w + 3.4 and any(PV.contains(Point(a + rn * sg * t + rd * o)) for o in (-1.5, 0, 1.5)): t += .15
        return max(t, w + 1.15)
    ow, oe = edge(-1), edge(1); D0 = lambda v, sg: _hit(e0 + n * v, u, a + rn * sg * (oe if sg > 0 else ow), rd)      # where the wall of an abutment stands, at offset v across the deck
    print('girder', b['id'], 'road', z[0]['name'], 'width', round(float(w), 2), 'edges', round(float(ow), 2), round(float(oe), 2), 'span N/S', [(round(float(D0(v, -1)), 1), round(float(D0(v, 1)), 1)) for v in (-H, H)], 'LL', round(float(LL), 1), 'H', round(float(H), 2))
    at = lambda t, v: e0 + u * t + n * v; gnd = lambda p: float(hgt.h1(*p)); TH = 1.62; RED = (.43, .035, .030); BK_ = (.026, .027, .029); PAR = .95 if kind == 'stone' else .30
    # stone abutments, back to where the ground is up at the level of the line
    for sg in (-1, 1):
        T = -3.4 if sg < 0 else LL + 3.4; P4 = [at(D0(-H, sg), -H), at(D0(H, sg), H), at(T, H), at(T, -H)]
        if sg < 0: P4 = [P4[1], P4[0], P4[3], P4[2]]
        ym = min(gnd(P4[0]), gnd(P4[1])) - .3
        # the face beside the road
        F = Frame(W, P4[1], P4[0], ym, 1, 'rubble2', _AST, .85, 6); F = F if F.N[[0, 2]] @ (-rn * sg) > 0 else Frame(W, P4[0], P4[1], ym, 1, 'rubble2', _AST, .85, 6); yt = (Yd(D0(0, sg)) - TH * S - ym) / S; W.poly('rubble2', [F.P(0, 0, 0), F.P(F.W, 0, 0), F.P(F.W, yt, 0), F.P(0, yt, 0)], _AST, dirt=.9, dens=6); F.box('plain', -.12, F.W + .12, yt - .02, yt + .30, -.7, .14, (.12, .10, .078), .9, 'flrtu', dens=5)
        hd = 'hoard' if (b['id'], sg) == (97696464, 1) else None; hd and (F.box('trim', F.W * .5 - 3.2, F.W * .5 + 3.2, .95, 3.55, 0, .10, (.045, .045, .048), .3, 'flrtu', dens=6), sign3(None, F, 'hoard', F.W * .5 - 3.08, 1.05, 6.16, 2.4, .11, .5))
        # the two wings under the parapets
        for v in (-H, H):
            p, q = at(D0(v, sg), v), at(T, v); G = Frame(W, p, q, ym, 1, 'rubble2', _AST, .85, 6); G = G if G.N[[0, 2]] @ (n * np.sign(v)) > 0 else Frame(W, q, p, ym, 1, 'rubble2', _AST, .85, 6); fl = np.linalg.norm(G.P(0, 0, 0)[[0, 2]] - p) > .1; m = max(2, round(G.W / 2.2)); y_ = lambda x: (Yd((D0(v, sg) + (T - D0(v, sg)) * (1 - x / G.W if fl else x / G.W))) - ym) / S; top = PAR if kind == 'stone' else .55
            for k in range(m):
                a0, a1 = G.W * k / m, G.W * (k + 1) / m; h0, h1 = y_(a0) + top, y_(a1) + top; W.poly('rubble2', [G.P(a0, 0, 0), G.P(a1, 0, 0), G.P(a1, h1, 0), G.P(a0, h0, 0)], _AST, dirt=.8, dens=6); W.poly('rubble2', [G.P(a1, y_(a1) - .1, -.45), G.P(a0, y_(a0) - .1, -.45), G.P(a0, h0, -.45), G.P(a1, h1, -.45)], _ASD, dirt=.8, dens=5)
                for v0, v1, d0, d1 in (((h0, h1), (h0, h1), .07, -.52),): W.poly('plain', [G.P(a0, h0 + .13, .07), G.P(a1, h1 + .13, .07), G.P(a1, h1 + .13, -.52), G.P(a0, h0 + .13, -.52)], (.115, .10, .08), dirt=.8, dens=4); W.poly('plain', [G.P(a0, h0 - .04, .07), G.P(a1, h1 - .04, .07), G.P(a1, h1 + .13, .07), G.P(a0, h0 + .13, .07)], (.115, .10, .08), dirt=.8, dens=5); W.poly('plain', [G.P(a1, h1 - .04, -.52), G.P(a0, h0 - .04, -.52), G.P(a0, h0 + .13, -.52), G.P(a1, h1 + .13, -.52)], (.115, .10, .08), dirt=.8, dens=4)
            ce = G.W - .55 if fl else .55; pt_ = y_(ce) + top + .55; G.box('rubble2', ce - .55, ce + .55, 0, pt_, -.75, .10, _AST, .8, 'flrt', dens=6); W.poly('rubble2', [G.P(ce + .55, 0, -.75), G.P(ce - .55, 0, -.75), G.P(ce - .55, pt_, -.75), G.P(ce + .55, pt_, -.75)], _AST, dirt=.8, dens=5); G.box('plain', ce - .64, ce + .64, pt_, pt_ + .22, -.84, .19, (.125, .108, .085), .8, 'flrtu', dens=5)      # the pier at the corner
            W.solids.append([list(map(float, G.P(x, 0, d)[[0, 2]])) for x, d in ((0, .05), (G.W, .05), (G.W, -.5), (0, -.5))])
            for k in range(int(G.W / .8)):                                      # ivy and buddleia along the cope
                if r.random() < .5: x = r.uniform(.5, G.W - .3); q_ = G.P(x, 0, r.uniform(-.5, .25)); s.bush.append((r.randrange(2), float(q_[0]), float(q_[2]), r.uniform(.45, 1.1), float(ym + (y_(x) + top - r.uniform(.2, 1.0)) * S - s.yoff(float(q_[0]), float(q_[2])))))
        W.solids.append([list(map(float, x)) for x in P4]) if 0 else W.solids.append([list(map(float, F.P(x, 0, d)[[0, 2]])) for x, d in ((0, .02), (F.W, .02), (F.W, -.6), (0, -.6))])
        # the made ground on top
        yq = lambda p: Yd((p - e0) @ u) - .04; v = [(x[0], yq(x), x[1]) for x in P4]; f = np.cross(np.subtract(v[1], v[0]), np.subtract(v[2], v[0])); W.poly('chips', v if f[1] > 0 else v[::-1], (.13, .12, .105), dirt=.6, dens=3)
    # the span: deck, cross-girders below and a plate girder on each side
    A0, A1 = [D0(v, -1) - .25 for v in (-H, H)], [D0(v, 1) + .25 for v in (-H, H)]; q = [at(A0[0], -H), at(A1[0], -H), at(A1[1], H), at(A0[1], H)]
    for dy, up, col in ((-.03, 1, (.13, .12, .11)), (-TH * S + .30, 0, (.042, .046, .043))): v = [(x[0], Yd((x - e0) @ u) + dy, x[1]) for x in q]; f = np.cross(np.subtract(v[1], v[0]), np.subtract(v[2], v[0]))[1] > 0; W.poly('chips' if up else 'trim', v if f == bool(up) else v[::-1], col, dirt=.6, dens=3)
    m = int(max(A1) - min(A0)) + 1
    for k in range(m):                                                          # beams running across under the deck
        t = min(A0) + (k + .5) * (max(A1) - min(A0)) / m; v0, v1 = -H + .1, H - .1
        if not (D0(0, -1) < t < D0(0, 1)): continue
        G = Frame(W, at(t, v0), at(t, v1), Yd(t) - TH * S + .02, 1, 'trim', BK_); G.box('trim', 0, G.W, .0, .42, -.10, .10, (.040, .044, .042), .6, 'fu', dens=3); W.poly('trim', [G.P(G.W, 0, -.10), G.P(0, 0, -.10), G.P(0, .42, -.10), G.P(G.W, .42, -.10)], (.040, .044, .042), dens=3)
    for i, v in enumerate((-H, H)):
        p, q = at(A0[i], v), at(A1[i], v); yb = (Yd(A0[i]) + Yd(A1[i])) / 2; G = Frame(W, p, q, yb, 1, 'trim', RED, .5, 7); G = G if G.N[[0, 2]] @ (n * np.sign(v)) > 0 else Frame(W, q, p, yb, 1, 'trim', RED, .5, 7); L = G.W; k_ = max(6, round((L - .5) / 1.35)); x0 = .25; sw = (L - .5) / k_
        G.box('trim', 0, L, -TH, -.02, -.12, -.06, RED, .5, 'f', dens=7); W.poly('trim', [G.P(L, -TH, -.12), G.P(0, -TH, -.12), G.P(0, -.02, -.12), G.P(L, -.02, -.12)], (.05, .05, .05), dens=4); G.box('trim', 0, L, -.12, .02, -.30, .14, BK_, .5, 'ftu', dens=6); G.box('trim', 0, L, -TH, -TH + .09, -.30, .14, BK_, .5, 'ftu', dens=6)
        for j in range(k_ + 1): x = x0 + j * sw; G.box('trim', x - .055, x + .055, -TH + .09, -.12, -.06, .10, BK_, .5, 'flr', dens=6)
        for j in range(1, k_ - 1):                                              # slanting yellow and black along the bottom
            a_, b_ = x0 + j * sw + .06, x0 + (j + 1) * sw - .06; W.poly('trim', [G.P(a_, -TH + .10, -.05), G.P(b_, -TH + .10, -.05), G.P(b_, -TH + .36, -.05), G.P(a_, -TH + .36, -.05)], (.018, .018, .02), dens=6); m_ = 6; g_ = (b_ - a_) / m_
            for e in range(m_ - 1 + 1):
                l_ = a_ + e * g_; W.poly('trim', [G.P(l_, -TH + .10, -.045), G.P(l_ + g_ * .5, -TH + .10, -.045), G.P(min(b_, l_ + g_ * .5 + .13), -TH + .36, -.045), G.P(min(b_, l_ + .13), -TH + .36, -.045)], (.60, .40, .03), dirt=.25, dens=7)
        o = [G.P(L / 2 + .55 * math.cos(z_), -.80 + .55 * math.sin(z_), .125) for z_ in [2 * math.pi * e / 24 for e in range(24)]]; a_ = SG4['rnd41']; mu, mv, ru, rv = (a_[0] + a_[2]) / 2, (a_[1] + a_[3]) / 2, (a_[2] - a_[0]) / 2, (a_[3] - a_[1]) / 2; W.cyl('trim', G.P(L / 2, -.80, 0), G.P(L / 2, -.80, .12), .56 * S, .56 * S, (.4, .4, .4), 24, dens=5); W.poly('sign4', o, (.25,) * 3 if NIGHT else (0, 0, 0), uv=[(mu + ru * .97 * math.cos(2 * math.pi * e / 24), mv + rv * .97 * math.sin(2 * math.pi * e / 24)) for e in range(24)], dens=12)
        if kind == 'stone': [G.box('rubble2', 0, L, .02, .98, -.42, -.02, (.105, .088, .064), .9, 'flrt', dens=6), W.poly('rubble2', [G.P(L, .02, -.42), G.P(0, .02, -.42), G.P(0, .98, -.42), G.P(L, .98, -.42)], _ASD, dens=4), G.box('plain', 0, L, .98, 1.10, -.50, .06, (.10, .088, .068), .8, 'flrtu', dens=5)]
        else:
            TM = (.075, .070, .055); G.box('wood' if 0 else 'trim', 0, L, .10, .36, -.16, -.08, (.040, .042, .034), .7, 'ft', dens=6); W.poly('trim', [G.P(L, .10, -.16), G.P(0, .10, -.16), G.P(0, .36, -.16), G.P(L, .36, -.16)], (.040, .042, .034), dens=4)
            for j in range(k_ + 1): x = x0 + j * sw; G.box('trim', x - .06, x + .06, .02, 1.22, -.08, .04, TM, .6, 'flrt', dens=6); W.poly('trim', [G.P(x + .06, .02, -.08), G.P(x - .06, .02, -.08), G.P(x - .06, 1.22, -.08), G.P(x + .06, 1.22, -.08)], TM, dens=4)
            for h in (.62, 1.14): G.box('trim', 0, L, h, h + .09, -.13, -.08, TM, .6, 'ftu', dens=6); W.poly('trim', [G.P(L, h, -.13), G.P(0, h, -.13), G.P(0, h + .09, -.13), G.P(L, h + .09, -.13)], TM, dens=4)
_bridge = bridge
def bridge(s, b):
    if b['id'] in GIRD: return girder(s, b)
    if b['id'] in _GTW: return None
    return _bridge(s, b)

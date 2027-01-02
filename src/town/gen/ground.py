# ================================================= streets, open ground, trees, snow
def parts(g, t='LineString'):
    if g.is_empty: return []
    return [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == t]
def off(l, d, a=.5):
    p, q, e = l.interpolate(max(0, d - a)), l.interpolate(min(l.length, d + a)), l.interpolate(d); u = np.array([q.x - p.x, q.y - p.y]); u /= np.linalg.norm(u) + 1e-9; return np.array([e.x, e.y]), u, np.array([-u[1], u[0]])
_RT = STRtree([r['line'] for r in ROADS])
_f60 = prep(FULL0.buffer(60))
WOODX = [(Polygon([(-699.4, 287.9), (-689., 349.2), (-686.3, 388.2), (-675.1, 430.), (-666.8, 477.4), (-661.2, 513.6), (-639.5, 513.6), (-642.2, 496.9), (-657.6, 443.9), (-664.5, 402.1), (-676., 366.), (-681., 340.), (-688.2, 293.5)]), 6.5, 12.)]      # grown up since the survey was flown: the belt along Mountblow Road
def _oldtrees():
    """the first town's trees: where the photographs from the air show one, as tall as the laser survey found it; and the ones only the survey saw"""
    import cbveg, lid; from scipy.spatial import cKDTree; M = [t for t in gmap.TREES if _f60.contains(Point(t[0], t[1])) and not (newside(t[0], t[1]) or t[1] > 42)]; Q = np.array([t[:2] for t in M], float); o = [(a, b) for a in (-2.2, -1.1, 0, 1.1, 2.2) for b in (-2.2, -1.1, 0, 1.1, 2.2) if math.hypot(a, b) < 2.7]; H_ = np.stack([np.nan_to_num(lid.nd_at(Q[:, 0] + a, Q[:, 1] + b)) for a, b in o]); H_ = np.sort(H_, 0)[-3]; BT = STRtree([b for b in P['BL'].geoms]); out = []
    for t, h in zip(M, H_):
        q = Point(t[0], t[1]); roof_ = len(BT.query(q.buffer(3.2), predicate='intersects')) > 0; out.append((t[0], t[1], t[2], float(h) if 3.6 < h < 27 and not roof_ else None))
    K = cKDTree(Q); out += [t for t in cbveg.TREES if not (newside(t[0], t[1]) or t[1] > 42) and t[3] >= 4 and K.query(t[:2])[0] > 4.5]; return out
TREES_ = cached('oldtrees', _oldtrees) + [t for t in __import__('cbveg').TREES if newside(t[0], t[1]) or t[1] > 42]; TT_ = STRtree([Point(t[0], t[1]) for t in TREES_])
def _junctions():
    """where a street ends against another that carries on past it"""
    out = {}; rank = {'primary': 4, 'secondary': 3.5, 'tertiary': 3, 'residential': 2, 'unclassified': 2}
    for i, r in enumerate(ROADS):
        J = []
        for e, d0 in ((r['line'].coords[0], 0), (r['line'].coords[-1], 1)):
            p = Point(e); arms = {}; on = False
            for k in _RT.query(p.buffer(1.2)):
                q = ROADS[k]
                if k == i or q['line'].distance(p) > .8: continue
                if q['name'] and q['name'] == r['name'] and not q['loop']: on = True; continue
                along = q['line'].project(p); mid = 1 < along < q['line'].length - 1 or q['loop']; key_ = q['name'] or ('id', q['id']); a = arms.setdefault(key_, [0, q]); a[0] += 2 if mid else 1
                if rank.get(q['hw'], 1) > rank.get(r['hw'], 1): a[0] += 2
                if q['w'] > a[1]['w']: a[1] = q
            c = [q for n, q in arms.values() if n >= 2]
            if c and not on: q = max(c, key=lambda q: q['w']); J.append((d0, q['w'], q['hw'], q['loop']))
        out[i] = J
    return out
NEWR = FULL.difference(FULL0); JN = cached('junctions', _junctions); JPTS = np.array([list(r['line'].coords[0 if d == 0 else -1]) for i, r in enumerate(ROADS) for d, *_ in JN[i]])
from scipy.spatial import cKDTree
JT = cKDTree(JPTS)
def mouth(r, d0, qw):
    """how far back from the end of a side street the kerb of the road it meets is, where that has been measured"""
    l = r['line']; p = Point(l.coords[0 if d0 == 0 else -1]); i = l.interpolate(min(6., l.length) if d0 == 0 else max(0, l.length - 6.)); v = np.array([i.x - p.x, i.y - p.y]); v = v / (np.linalg.norm(v) + 1e-9)
    for k in _RT.query(p.buffer(1.2)):
        q = ROADS[k]
        if q['id'] in KERB and q['id'] != r['id'] and q['line'].distance(p) < .8: a, u, n = off(q['line'], q['line'].project(p)); c = float(v @ n); return kerbo(q, q['line'].project(p), 1 if c > 0 else -1) / max(.5, abs(c))
    return qw
def _crossings():
    """where one street meets or runs straight across another, whether or not either of them ends there"""
    out = []; D = [r for r in ROADS if r['side'] or r['hw'] not in ('footway', 'path', 'cycleway', 'steps')]; T = STRtree([r['line'] for r in D])
    for i, r in enumerate(D):
        for k in T.query(r['line'].buffer(.8)):
            if k <= i: continue
            g = r['line'].intersection(D[k]['line'].buffer(.8))
            if not g.is_empty and g.length < 12: c = g.centroid; out.append((c.x, c.y))
    return np.array(out or [(1e6, 1e6)])
XT = cKDTree(cached('crossings', _crossings))
def paint(s, pts, col, wear=.4, y=.012, mat='paint'):
    P_ = np.array([(x, s.gy(x, z) + y, z) for x, z in pts])
    if len(P_) < 3 or not s.inside(P_[:, 0].mean(), P_[:, 2].mean()): return
    n = np.cross(P_[1] - P_[0], P_[2] - P_[0]); P_ = P_ if n[1] > 0 else P_[::-1]; s.w.mesh(mat).add(P_, Y, np.stack([P_[:, 0], -P_[:, 2]], 1), col, wear, 'g', [[0, i, i + 1] for i in range(1, len(P_) - 1)])
def stripe(s, l, d0, d1, t, w, col, dash=None, wear=.4):
    d = d0
    while d < d1 - .05:
        e = min(d1, d + (dash[0] if dash else 1.4)); a, ua, na = off(l, d); b, ub, nb = off(l, e)
        if s.big.contains(Point(a)): paint(s, [a + na * (t - w / 2), b + nb * (t - w / 2), b + nb * (t + w / 2), a + na * (t + w / 2)], col, wear)
        d = e + (dash[1] if dash else 0)
_DK = None
def ondeck(q):
    """is this spot on or under a bridge? A lamp would stand on the ground below and poke up through the deck"""
    global _DK
    if _DK is None:
        import cbspan; from shapely.prepared import prep as _pr; _DK = _pr(unary_union([b['l'].buffer(b['half'] + .35, cap_style=2) for b in cbspan.BRIDGES if b['k'] in ('road', 'foot', 'rail')] or [Polygon()]))
    return _DK.contains(Point(q))
def streets(s):
    W = s.w; Z = ZONE.buffer(1.5); CL = Clash(s)
    for i in _RT.query(s.big):
        r = ROADS[i]; l = r['line']; w = r['w']; L = l.length; rr = random.Random(r['id']); J = JN[i]; free = lambda p, k=5.5: JT.query(p)[0] > k
        if L < 4: continue
        # lamps
        if r['side'] or r['hw'] in ('primary', 'tertiary', 'unclassified') and r['name']:
            step = 21. if r['hw'] in ('residential',) else 19.; d = 7. + rr.random() * 6; d_ = d; sd = rr.choice([1, -1])
            while d < L - 3:
                p, u, n = off(l, d); sd = -sd; q = p + n * sd * (kerbo(r, d, sd) + .27); o = s.inside(*q) and not Z.contains(Point(q)) and FULL.contains(Point(q)) and not LAMPX.contains(Point(q)) and not (r['id'] == 60184445 and -214 < q[0] < -178)
                if o and any(np.hypot(*(np.array(z) - q)) < 1.4 for z in s.drv): d += 2.2; sd = -sd; continue
                if o and CL.hit(Point(q).buffer(.12)) is not None and d - d_ < 9: d += 1.1; sd = -sd; continue
                d_ = d
                if o and not ondeck(q) and not s.rp.contains(Point(q)) and not P['BL'].contains(Point(q)) and free(p, 3) and CL.hit(Point(q).buffer(.12)) is None:
                    k = 'lamp8' if r['hw'] in ('primary', 'tertiary') else 'lamp6'; v = -n * sd; U_ = np.array([v[1], -v[0]]); y = s.yoff(*q); W.put(k, (q[0], y, q[1]), U_, S, S, n=0.); h, arm = KL[k]; r['name'] in MAIN and int(d) % 2 == 0 and motif(s, q, y, v, int(d // 2) % 3); W.lamps.append(np.array([q[0] + v[0] * (arm + .28) * S, y + (h + .16) * S - .10, q[1] + v[1] * (arm + .28) * S])); W.solids.append([[float(q[0] + a), float(q[1] + b)] for a, b in ((-.08, -.08), (.08, -.08), (.08, .08), (-.08, .08))])
                d += step
        big = r['hw'] in ('primary', 'tertiary', 'secondary') or r['name'] in ('Second Avenue', 'Parkhall Road', 'Livingstone Street', 'Boquhanran Road', 'Radnor Street', 'North Douglas Street'); inz = lambda d: Z.contains(l.interpolate(d))
        if big and not r['loop'] and (w > 3.4 * S or r['hw'] not in ('primary', 'tertiary', 'secondary') and w > 2.0):                          # centre line, and the lines between lanes
            d = 2.; n_ = max(1, round(2 * w / S / 3.25)); LT_ = [w * (2 * k_ / n_ - 1) for k_ in range(1, n_)] if r.get('oneway') else [0, w * .5, -w * .5] if w > 6 * S else [0]
            while d < L - 3:
                m = l.interpolate(d + 1.4)
                if not Z.contains(m) and free((m.x, m.y), 6.5) and not any(a_ < d + 2.8 and d < b_ for a_, b_ in HATCH.get(r['id'], ())): [stripe(s, l, d, d + 2.8, t_, .075, WHT, wear=.5) for t_ in LT_]
                d += 4.3
        for d0, qw, qh, lp in J:                                           # give way, or stop short of the bigger road
            if r['hw'] == 'service' and qh != 'primary': continue
            d = mouth(r, d0, qw) + .32
            if d > L - 1: continue
            a = d if d0 == 0 else L - d; p, u, n = off(l, a); inward = u if d0 == 0 else -u; left = np.array([inward[1], -inward[0]]) * -1      # drivers come towards the junction on their left
            if Z.contains(Point(p)) or r['new'] and r['oneway'] and d0 == 0: continue
            left = np.array([-inward[1], inward[0]]) * (1 if np.cross(np.append(-inward, 0), np.append(np.array([-inward[1], inward[0]]), 0))[2] < 0 else -1)
            for row in (0, .24):
                t = .1 if not (r['new'] and r['oneway']) else -w + .25
                while t < w - .3: c = p + left * t + inward * row; paint(s, [c, c + left * .42, c + left * .42 + inward * .14, c + inward * .14], WHT, .35); t += .64
            if big or r['hw'] == 'residential': stripe(s, l, min(a, a + (2.6 if d0 == 0 else -2.6)), max(a, a + (2.6 if d0 == 0 else -2.6)), 0, .075, WHT, wear=.4)
        if r['hw'] == 'residential' and r['side'] and L > 34 and rr.random() < .7:    # a painted 20
            a = rr.uniform(.2, .8) * L; p, u, n = off(l, a); p = p + n * (-w * .5) * 0
            if s.inside(*p) and free(p, 7) and not Z.contains(Point(p)): roundel(s, p, u, n)
            if s.inside(*p) and rr.random() < .5: q = p + n * (w + .3); not s.rp.contains(Point(q)) and W.put('sign20', (q[0], s.yoff(*q), q[1]), n * -1 if 0 else u, S, S, n=0.)
        # cars left at the kerb
        if r['side'] and not r['loop'] and r['name'] not in ('Dumbarton Road', 'Glasgow Road', 'Kilbowie Road'):
            fl = r['name'] in ('Bryson Street', 'Langside Street', 'Schaw Drive', 'Whitehill Crescent', 'Lawmuir Crescent', 'Watchmeal Crescent', 'Craigielea Road', 'Hillend Crescent', 'Swallow Road', 'Field Road', 'Burnbrae Street', 'Craigpark Street'); pr = .42 if fl else .20; d = 5.; sd = rr.choice([1, -1])
            if r['name'] == 'Faifley Road': pr = .10
            while d < L - 5:
                p, u, n = off(l, d); sd = sd if rr.random() < .8 else -sd; q = p + n * sd * (w - .66)
                if s.big.contains(Point(q)) and FULL.contains(Point(q)) and rr.random() < pr and free(p, 8) and XT.query(p)[0] > 7.5 and not ondeck(q) and not Z.contains(Point(q)) and not any(np.hypot(*(np.array(z) - q)) < 3.0 for z in s.drv): s.car(q, u * (-sd if rr.random() < .85 else sd), random.Random(int(d * 7) + r['id']))
                d += 3.9 + rr.random() * 1.6
        # iron covers, gullies at the kerb, and where the gas board has been
        d = 6. + rr.random() * 9; free2 = lambda c: s.inside(*c) and s.rp.contains(Point(c).buffer(.3)) and not Z.contains(Point(c)) and not r['loop']
        while d < L - 2:
            p, u, n = off(l, d); c = p + n * rr.uniform(-.55, .55) * w; k = rr.choice([.21, .21, .16]); sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
            if free2(c): quad(s, c, u, n, k * 1.28, k * 1.28, (.082, .079, .074), 'patch', .004, .15); quad(s, c, u, n, k, k, (.085, .080, .074), 'iron', .007, .5, uv=sq)
            d += 19 + rr.random() * 16
        if w > 1.8 and r['hw'] != 'service':
            d = 5. + rr.random() * 6
            while d < L - 3:
                for sd in (-1, 1):
                    p, u, n = off(l, d + sd * .8); c = p + n * sd * (kerbo(r, d + sd * .8, sd) - .19)
                    if free2(c) and free(p, 4): quad(s, c, u, n, .20, .155, (.070, .066, .061), 'grate', .006, .5, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
                d += 22 + rr.random() * 5
            d = rr.random() * 22
            while d < L - 5:
                p, u, n = off(l, d); z = rr.random(); v = rr.choice([rr.uniform(.50, .74), rr.uniform(.62, .85), rr.uniform(1.18, 1.32)]); col = (.110 * v, .107 * v, .103 * v)
                if z < .42: a, b, t = rr.uniform(1.2, 4.2), rr.uniform(.26, .42), rr.choice([-1, 1]) * rr.uniform(.25, .8) * w      # a trench along the road
                elif z < .72: a, b, t = rr.uniform(.24, .36), w * .5 - .12, rr.choice([-1, 1]) * w * .5                               # one across to a house
                else: a, b, t = rr.uniform(.4, .9), rr.uniform(.35, .7), rr.uniform(-.7, .7) * w
                c = p + n * t
                if all(free2(c + u * i_ * a + n * j_ * b) for i_ in (-1, 1) for j_ in (-1, 1)):
                    m_ = max(1, round(a / 1.0)); [quad(s, c + u * a * ((2 * z_ + 1) / m_ - 1), u, n, a / m_, b, col, 'patch', .003, .35 if z < .72 else .2) for z_ in range(m_)]; tc = (.028, .027, .026); [quad(s, c + u * a * ((2 * z_ + 1) / m_ - 1) + n * q_ * b, u, n, a / m_, .017, tc, 'patch', .004, .2) for z_ in range(m_) for q_ in (-1, 1)]; [quad(s, c + u * q_ * a, u, n, .017, b, tc, 'patch', .004, .2) for q_ in (-1, 1)]
                d += 14 + rr.random() * 30
import kitconst; KL = kitconst.LAMPH
def roundel(s, p, u, n):
    f = lambda a, b: p + u * a * 1.5 + n * b * .95
    for i in range(28): a, b = i / 28 * 6.283, (i + 1) / 28 * 6.283; paint(s, [f(math.cos(a), math.sin(a)), f(math.cos(b), math.sin(b)), f(.86 * math.cos(b), .86 * math.sin(b)), f(.86 * math.cos(a), .86 * math.sin(a))], WHT, .4)
    seg = {'2': [(0, 1, 1, 1), (1, 1, 1, .5), (1, .5, 0, .5), (0, .5, 0, 0), (0, 0, 1, 0)], '0': [(0, 0, 0, 1), (0, 1, 1, 1), (1, 1, 1, 0), (1, 0, 0, 0)]}
    for ch, x0 in (('2', -.56), ('0', .10)):
        for a, b, c, d in seg[ch]:
            A, B = np.array([x0 + a * .46, b * 1.1 - .55]), np.array([x0 + c * .46, d * 1.1 - .55]); D_ = B - A; L = np.linalg.norm(D_); D_ /= L; o = np.array([-D_[1], D_[0]]) * (.075 if abs(D_[0]) > .5 else .055); A = A - D_ * .05; B = B + D_ * .05; q = [A - o, B - o, B + o, A + o]; paint(s, [f(y, x) for x, y in q], WHT, .4)
def _along(l, L, step=1.95, near=.30):
    """where to break a kerb line: at its own corners, and never further apart than a stone or two"""
    c = np.array(l.coords); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]); k = [0.]
    for v in d[1:-1]:
        if v - k[-1] > near and L - v > near: k.append(float(v))
    k.append(L); o = [0.]
    for a, b in zip(k, k[1:]): m = max(1, math.ceil((b - a) / step - .1)); o += [a + (b - a) * (i + 1) / m for i in range(m)]
    return o
def quad(s, c, u, n, a, b, col, mat, y, wear=.5, uv=None):
    """a flat piece lying on the road"""
    q = [(c + u * i * a + n * j * b) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; v = np.array([(p[0], s.yroad(*p) + y, p[1]) for p in q]); T_ = uv or [(p[0], -p[1]) for p in q]; f = np.cross(v[1] - v[0], v[2] - v[0])
    if f[1] < 0: v, T_ = v[::-1], T_[::-1]
    s.w.mesh(mat).add(v, Y, T_, col, wear, 'g', [[0, 1, 2], [0, 2, 3]])
def kerbs(s):
    """concrete kerbs, .9 m stones drawn by the shader; lowered at drives"""
    W = s.w; m = W.mesh('kerb2'); E = s.redge.intersection(s.box.buffer(.02))
    if s.zone: E = E.difference(ZONE.buffer(.05))
    E = E.difference(P['BL']).difference(NOKERB); pk_ = [PARKS[i].buffer(.35) for i in _PT.query(s.big)] if 'PARKS' in globals() else []; E = E.difference(unary_union(pk_)) if pk_ else E; E = E.difference(unary_union([g for g, _ in PLAZA])) if 'PLAZA' in globals() and s.big.intersects(PLAZA[0][0].union(PLAZA[1][0])) else E; drv = cKDTree(np.array(s.drv)) if s.drv else None
    from shapely.ops import linemerge
    fl_ = unary_union(pk_ + ([g for g, _ in PLAZA] if 'PLAZA' in globals() and s.big.intersects(PLAZA[0][0].union(PLAZA[1][0])) else [])) if 'PARKS' in globals() else None
    if fl_ is not None and not fl_.is_empty:                                   # where there is no kerb the small step still has a face
        F_ = s.redge.intersection(s.box.buffer(.02)).difference(P['BL']).difference(NOKERB); F_ = F_.difference(ZONE.buffer(.05)) if s.zone else F_
        for l in parts(F_.intersection(fl_)):
            c = np.array(l.segmentize(1.5).coords)[:, :2]
            for a, b in zip(c, c[1:]):
                d = np.linalg.norm(b - a)
                if d < .03 or not s.inside(*((a + b) / 2)): continue
                ya, yb = float(hgt.h1(*a)), float(hgt.h1(*b)); q = np.array([(a[0], ya - .07, a[1]), (b[0], yb - .07, b[1]), (b[0], yb + KH + .003, b[1]), (a[0], ya + KH + .003, a[1])]); T_ = np.array([[0, 0], [d, 0], [d, .15], [0, .15]])
                for z in (q, q[::-1]): W.mesh('tar').add(z, Y, T_, GCOL['tar'], .5, 'g', [[0, 1, 2], [0, 2, 3]])
    for l in parts(linemerge(E) if E.geom_type == 'MultiLineString' else E):
        L = l.length
        if L < .2: continue
        ds = _along(l, L); n = len(ds) - 1; pts = [np.array(l.interpolate(d).coords[0]) for d in ds]; o = s.r.random() * 9
        c0 = np.array(l.interpolate(L / 2).coords[0]); c1 = np.array(l.interpolate(min(L, L / 2 + .02)).coords[0]); u = c1 - c0; nn = np.array([-u[1], u[0]]) / (np.linalg.norm(u) + 1e-9); sg = -1 if s.rp.contains(Point(c0 + nn * .12)) else 1
        up = []; k_ = _RT.nearest(Point(c0)); big_ = ROADS[k_]['hw'] in ('primary', 'tertiary', 'secondary')
        for i, p in enumerate(pts):
            a, b = pts[max(0, i - 1)], pts[min(n, i + 1)]; u = (b - a) / (np.linalg.norm(b - a) + 1e-9); v = np.array([-u[1], u[0]]) * sg; h = KH + .004; ot = 0. if not NIGHT or big_ else .13 + .16 * vnoise(p[0] * .23 + p[1] * .29, 5) + .08 * vnoise(p[0] * 1.1 - p[1] * .9, 8)
            if NIGHT and not big_: ot *= min(1, max(.12, (math.hypot(p[0] + 190, p[1] - 6) - 26) / 18))      # kept clear round the corner shop
            # snow swept up against the kerb hides most of it
            if drv is not None:
                q = drv.query(p)[0]; ot = max(ot, (.16 if not NIGHT else .34) * (1 - min(1, max(0, (q - 1.5) / (.75 if not NIGHT else 2.4))))); h -= 0 if NIGHT else .030 * (1 - min(1, max(0, (q - 1.5) / .75)))
            up.append((p, v, h, ot))
        for i in range(n):
            (a, va, ha, oa), (b, vb, hb, ob) = up[i], up[i + 1]
            if np.linalg.norm(b - a) < .05: continue
            ya, yb = hgt.h1(*a), hgt.h1(*b); d = np.linalg.norm(b - a); wd = .105; mid = (a + b) / 2
            if not s.inside(*mid): continue
            pv = s.pp.contains(Point(mid + (va + vb) * .3)); col = (.225, .22, .21) if pv else (.19, .185, .17); T = (a[0], ya + ha, a[1]), (b[0], yb + hb, b[1]); q = [(a[0] - va[0] * oa, ya - (.06 if oa < .02 else -.004), a[1] - va[1] * oa), (b[0] - vb[0] * ob, yb - (.06 if ob < .02 else -.004), b[1] - vb[1] * ob), T[1], T[0]]; top = [T[0], T[1], (b[0] + vb[0] * wd, yb + hb - .014, b[1] + vb[1] * wd), (a[0] + va[0] * wd, ya + ha - .014, a[1] + va[1] * wd)]; bk = [top[3], top[2], (b[0] + vb[0] * (wd + .02), yb - .03, b[1] + vb[1] * (wd + .02)), (a[0] + va[0] * (wd + .02), ya - .03, a[1] + va[1] * (wd + .02))]
            for z, up_ in ((q, 0), (top, 1), (bk, 2)):
                v = np.array(z); nv = np.cross(v[1] - v[0], v[2] - v[0]); w3 = np.array([-va[0], 0, -va[1]]) * (1 if up_ == 0 else -1); ok = nv[1] > 0 if up_ == 1 else nv @ w3 > 0; T_ = [[o, 0], [o + d, 0], [o + d, .12], [o, .12]]
                if not ok: v, T_ = v[::-1], T_[::-1]
                nf = nrm(np.cross(v[1] - v[0], v[2] - v[0])); m.add(v, nf, T_, col, .5, 'g', [[0, 1, 2], [0, 2, 3]])
            o += d
def nature(s):
    W = s.w; r = s.r; hard = unary_union([s.roadb, s.pavb, PATHP.intersection(s.big), TRAILP.intersection(s.big).buffer(.9)] + ([DECKF['H'].intersection(s.big)] if DECKF else [])).buffer(.8); bl = P['BL'].intersection(s.big.buffer(6)); plots = unary_union([p['poly'] for b, p, q in s.plots if p['poly'] is not None]) if s.plots else Polygon(); no = prep(unary_union([hard, bl.buffer(2.0), PITCH.intersection(s.big)] + s.clear)); wood = WOOD.intersection(s.big); wp = prep(wood); bw = unary_union([LineString(q).buffer(b * .75 + .5) for q, w, b, n in hgt.BURNS if LineString(q).intersects(s.big)]) if hgt.BURNS else Polygon(); bp = prep(bw); fp = FULL.contains(s.box) or FULL.intersects(s.box)
    g = 4.7; keep = []
    for i in range(int(TS / g) + 1):
        for j in range(int(TS / g) + 1):
            x, z = s.x0 + (i + r.random()) * g, s.z0 + (j + r.random()) * g; p = Point(x, z)
            if not s.inside(x, z): continue
            if wp.contains(p) and not no.contains(p) and not bp.contains(p) and not plots.contains(p): keep.append((x, z)); k = r.choice([0, 0, 1, 1, 2, 3, 0, 2]) if r.random() > .15 else 5; AIR.contains(p) or s.trees.append((k, x, z, r.uniform(8, 14.5) * (1 if k != 5 else 1.05)))
    eg = wood.boundary if not wood.is_empty else None
    if eg is not None:
        for l in parts(eg.difference(s.box.boundary.buffer(.05)) if 1 else eg):
            d = 0
            while d < l.length:
                p = l.interpolate(d); q = (p.x + r.uniform(-1.6, 1.6), p.y + r.uniform(-1.6, 1.6)); d += 1.9
                if s.inside(*q) and r.random() < .6 and not no.contains(Point(q)) and not bp.contains(Point(q)) and not plots.contains(Point(q)): s.bush.append((r.randrange(2), *q, r.uniform(.6, 1.5)))
    for q, w, b, nm in hgt.BURNS:
        l = LineString(q)
        if not l.intersects(s.big): continue
        d = 0
        while d < l.length:
            p, u, n = off(l, d); d += 1.5
            if not s.big.contains(Point(p)): continue
            for sg in (1, -1):
                e = p + n * sg * (b * .75 + r.uniform(.7, 3.0))
                if s.inside(*e) and not no.contains(Point(e)) and not plots.contains(Point(e)):
                    z = r.random()
                    if z < .34: s.bush.append((r.randrange(2), *e, r.uniform(.45, 1.15)))
                    elif z < .42: AIR.contains(Point(e)) or s.trees.append((r.choice([2, 3, 6]), *e, r.uniform(5, 10)))
                e = p + n * sg * b * r.uniform(.25, .95)
                if s.inside(*e) and r.random() < .8 and not s.rp.contains(Point(e)) and not s.pp.contains(Point(e)): k = r.uniform(.10, .30) * (1.8 if r.random() < .12 else 1); W.put('rock', (e[0], hgt.h1(*e) + .02, e[1]), (math.cos(d), math.sin(d)), k, k, V((.14, .13, .115), r, .2), r.random(), n=0.)
    # every tree the photographs from the air show: where it stands and how wide its crown is
    done = cKDTree(np.array([(t[1], t[2]) for t in s.trees if t[0] != 8] or [(1e6, 1e6)])); hd = prep(unary_union([(q if hasattr(q, 'buffer') else unary_union(list(q))).buffer(0) for m_, q, c, o in s.surf if m_ in ('tar', 'mono', 'slab', 'chips', 'bed')] + [hard]) if s.surf else hard); b1 = prep(bl.buffer(.75)); pit = prep(PITCH.intersection(s.big)); old_ = ZONE.buffer(9); pv = PRIV.intersection(s.big)
    for x, z, w, h_ in (TREES_[i] for i in TT_.query(s.box)):
        p = Point(x, z)
        if not s.inside(x, z) or hd.contains(p) or b1.contains(p) or pit.contains(p) or bp.contains(p) or old_.contains(p) or pv.contains(p) or any(c_.contains(p) for c_ in s.clear) or done.query((x, z))[0] < 3: continue
        rr = random.Random(int(x * 10) * 7919 + int(z * 10)); h = min(15.5, max(3.4, w / S / .34)) * rr.uniform(.86, 1.12); wd_ = wp.contains(p)
        if wd_: h = max(h, rr.uniform(7.5, 13))
        
        if h_ is not None:
            if h_ < 3.4: s.bush.append((rr.randrange(2), x, z, h_ * .42)); continue
            h = min(21., h_ * .97)
        k = rr.choice([3, 3, 7, 6, 2]) if h < 5.6 else 5 if w < 3.2 and rr.random() < (.13 if wd_ else .06) else rr.choice([0, 0, 1, 1, 2, 2, 3, 6]) if h < 9.5 or wd_ else rr.choice([0, 0, 0, 1, 1, 6, 2]); s.trees.append((k, x, z, h))
    # woods, filled in: wherever the survey found a canopy and no tree has been set yet; shrubs beneath them
    import lid as _lid; gr = random.Random(int(s.x0) * 31 + int(s.z0) * 17); n0 = len(s.trees); st = 3.3; gx, gz = np.meshgrid(np.arange(s.x0 + st / 2, s.x0 + TS, st), np.arange(s.z0 + st / 2, s.z0 + TS, st)); gx = gx.ravel() + np.array([gr.uniform(-.9, .9) for _ in range(gx.size)]); gz = gz.ravel() + np.array([gr.uniform(-.9, .9) for _ in range(gz.size)])
    nv = np.stack([np.nan_to_num(_lid.nd_at(gx + a, gz + b)) for a, b in ((0, 0), (1.1, 0), (-1.1, 0), (0, 1.1), (0, -1.1))]); lo_, hi_ = np.sort(nv, 0)[1], nv.max(0)
    for g_, h0_, h1_ in WOODX:
        if g_.intersects(s.box): k_ = contains_xy(g_, gx, gz) & (lo_ < 5); lo_ = np.where(k_, 6., lo_); hi_ = np.where(k_, [gr.uniform(h0_, h1_) for _ in range(gx.size)], hi_)
    pick = np.nonzero((lo_ > 4.2) & (hi_ < 27))[0]; got = [(t[1], t[2]) for t in s.trees if t[0] != 8]; add = []
    if len(pick):
        K_ = cKDTree(np.array(got or [(1e6, 1e6)])); b2_ = prep(bl.buffer(1.3)); gr.shuffle(pick := [int(i) for i in pick])
        for i in pick:
            x, z = float(gx[i]), float(gz[i]); p = Point(x, z)
            if len(add) >= 230: break
            if K_.query((x, z))[0] < 2.7 or any(abs(x - q[0]) < 2.7 and abs(z - q[1]) < 2.7 and math.hypot(x - q[0], z - q[1]) < 2.7 for q in add): continue
            if not s.inside(x, z) or hd.contains(p) or b2_.contains(p) or pit.contains(p) or bp.contains(p) or old_.contains(p) or pv.contains(p) or any(c_.contains(p) for c_ in s.clear): continue
            h = float(min(20., max(4.5, hi_[i] * gr.uniform(.78, .97)))); add.append((x, z, h)); s.trees.append((gr.choice([3, 7, 6, 2]) if h < 6 else gr.choice([0, 0, 1, 1, 2, 2, 3, 6, 5 if gr.random() < .3 else 1]), x, z, h))
    tall = [(t[1], t[2]) for t in s.trees if t[0] != 8 and t[3] > 6.5]
    if len(tall) > 5:
        KT_ = cKDTree(np.array(tall))
        for x, z in tall:
            if len(KT_.query_ball_point((x, z), 6.5)) < 4 or gr.random() > .62: continue
            a = gr.uniform(0, 6.28); d = gr.uniform(.9, 2.3); q = (x + math.cos(a) * d, z + math.sin(a) * d); p = Point(q)
            if s.inside(*q) and not hd.contains(p) and not b1.contains(p) and not pit.contains(p) and not bp.contains(p) and not pv.contains(p) and not old_.contains(p) and not any(c_.contains(p) for c_ in s.clear): s.bush.append((gr.randrange(2), q[0], q[1], gr.uniform(.8, 1.55)))
    # standard trees on greens and verges
    green = NAT['green'].intersection(s.big); gp = prep(green)
    for i in range(int(TS / 9) + 1):
        for j in range(int(TS / 9) + 1):
            x, z = s.x0 + (i + r.random()) * 9, s.z0 + (j + r.random()) * 9; p = Point(x, z)
            if s.inside(x, z) and r.random() < (.30 if gp.contains(p) else .07) and not AIR.contains(p) and FULL.contains(p) and not wp.contains(p) and not no.contains(p) and not plots.contains(p) and not bp.contains(p) and not hard.buffer(.6).contains(p): s.trees.append((r.choice([0, 1, 2, 2, 3, 6, 5]), x, z, r.uniform(5.5, 11)))
    for i in _RT.query(s.big):
        rd = ROADS[i]
        if rd['name'] not in ('Faifley Road', 'Langfaulds Crescent', 'Beeches Avenue', 'Watchmeal Crescent', 'Glasgow Road', 'Craigpark Street', 'Abbeylands Road'): continue
        l = rd['line']; d = 5; rr = random.Random(rd['id'])
        while d < l.length - 4:
            p, u, n = off(l, d); d += 9.5 + rr.random() * 5
            for sg in (1, -1):
                q = p + n * sg * (rd['w'] + 1.95 * S + rr.uniform(1.4, 2.4))
                if rr.random() < .5 and s.inside(*q) and not AIR.contains(Point(q)) and not no.contains(Point(q)) and not plots.contains(Point(q)) and not wp.contains(Point(q)) and not ZONE.buffer(3).contains(Point(q)): s.trees.append((rr.choice([0, 1, 2]), *q, rr.uniform(6, 9.5)))
# the paths that are surfaced: those marked so on the map, and whatever runs along a main road
TARP = unary_union([r['line'].buffer(r['w'] + 13, quad_segs=3) for r in ROADS if r['hw'] in ('primary', 'secondary', 'tertiary', 'trunk') and not r['tun']] + [l.buffer(1.2) for h, l, sf in P['paths'] if h in ('path', 'track') and sf in ('asphalt', 'paved', 'concrete', 'paving_stones', 'tarmac')])
def surface(s):
    """the ground itself: one triangulation of the tile, sorted into road, pavement, garden, grass"""
    W = s.w; B = s.box; B2 = B.buffer(.06, join_style=2); cl = lambda g: g.intersection(B2); pz_, pm_, pa_ = paving(s, cl); C = pz_ + [('road', cl(s.roadb), GCOL['road'])] + pm_ + [('pave', cl(s.pavb), GCOL['pave']), ('pave', cl(PATHP), GCOL['pave'])] + pa_; it = sorted([(o, i, m, q, c) for i, (m, q, c, o) in enumerate(s.surf)], key=lambda z: z[:2]); C += [(m, cl(q), c) for o, i, m, q, c in it]
    C = [('skip', cl(g), (0, 0, 0)) for g, _, _ in s.water] + C + ([('chips', cl(RAILP), (.155, .135, .115))] if not RAILP.is_empty and RAILP.intersects(B2) else []); C += [('pitch', cl(PITCH), GCOL['pitch']), ('pave', cl(TRAILP.intersection(TARP)), GCOL['pave']), ('mud', cl(TRAILP), (.13, .11, .085))]; bed = unary_union([LineString(q).buffer(b * .75 + .55, cap_style=2) for q, w, b, n in hgt.BURNS if LineString(q).intersects(B)] or [Polygon()]); C += [('mud', cl(bed), (.075, .062, .048)), ('mud', cl(WOOD), GCOL['mud']), ('grass', B2, GCOL['grass'])]; C = [(m, g, c) for m, g, c in C if not g.is_empty]
    ex = [cl(LineString(q)) for q, w, b, n in hgt.BURNS if LineString(q).intersects(B)] + [cl(LineString(q).buffer(b * .75 + 3.0).boundary) for q, w, b, n in hgt.BURNS if LineString(q).intersects(B)]
    pads = cl(unary_union([b['poly'].buffer(.55, join_style=2) for b in _near(B, 2)] or [Polygon()])).simplify(.1); ex += [pads.boundary] if not pads.is_empty else []
    import shapely; ln = shapely.union_all([g.boundary if g.geom_type.endswith('Polygon') else shapely.union_all([z.boundary for z in g.geoms if z.geom_type.endswith('Polygon')]) if g.geom_type == 'GeometryCollection' else g for m, g, c in C] + [e for e in ex if not e.is_empty], grid_size=.03); ln = segmentize(ln, 2.6); ids = {}; V_, E_ = [], []
    def vid(p):
        k = (round(p[0], 5), round(p[1], 5))
        if k not in ids: ids[k] = len(V_); V_.append(k)
        return ids[k]
    for l in parts(ln):
        c = [vid(p) for p in l.coords]; E_ += [(a, b) for a, b in zip(c, c[1:]) if a != b]
    E_ = np.unique(np.sort(np.array(E_), 1), axis=0); T = triangle.triangulate(dict(vertices=np.array(V_, float), segments=E_), 'pq18a4.2'); vx, tr = T['vertices'], T['triangles']; cen = vx[tr].mean(1); cls = np.full(len(tr), -1)
    for i, (m, g, c) in enumerate(C):
        z = np.nonzero(cls < 0)[0]
        if len(z): cls[z[contains_xy(g, cen[z, 0], cen[z, 1])]] = i
    e = .5; hx = (hgt.hh(vx + [e, 0]) - hgt.hh(vx - [e, 0])) / (2 * e); hz = (hgt.hh(vx + [0, e]) - hgt.hh(vx - [0, e])) / (2 * e); hx, hz = np.clip(hx, -.7, .7), np.clip(hz, -.7, .7); N = np.stack([-hx, np.ones(len(vx)), -hz], 1); N /= np.linalg.norm(N, axis=1)[:, None]; yo = np.array([s.yoff(*p) for p in vx]); rdv = np.unique(tr[np.array([C[c][0] == 'road' for c in cls])]) if len(tr) else []; yr = yo.copy(); 
    if len(rdv): yr[rdv] = [s.yroad(*vx[i]) for i in rdv]
    s.gtri = []; tri3 = {}
    for i, (m, g, c) in enumerate(C):
        t = tr[cls == i]
        if not len(t) or m == 'skip': continue
        q, inv = np.unique(t, return_inverse=True); I = inv.reshape(-1, 3); y = (yr if m == 'road' else yo)[q]; P3 = np.stack([vx[q, 0], y, vx[q, 1]], 1); f = np.cross(P3[I[:, 1]] - P3[I[:, 0]], P3[I[:, 2]] - P3[I[:, 0]]); fl = f[:, 1] < 0; I = np.where(fl[:, None], I[:, ::-1], I); W.mesh('pave2' if m == 'pave' else m).add(P3, N[q], np.stack([P3[:, 0], -P3[:, 2]], 1), c, .6 if m in ('road', 'pave') else .4, 'g', I); s.gtri.append((P3[I], N[q][I[:, 0]], c, m))
    # skirts so no daylight shows between tiles at different detail
    ed = np.nonzero((np.abs(vx[:, 0] - s.x0 + .06) < .02) | (np.abs(vx[:, 0] - s.x0 - TS - .06) < .02) | (np.abs(vx[:, 1] - s.z0 + .06) < .02) | (np.abs(vx[:, 1] - s.z0 - TS - .06) < .02))[0]
    for ax, v in ((0, s.x0 - .06), (0, s.x0 + TS + .06), (1, s.z0 - .06), (1, s.z0 + TS + .06)):
        k = [i for i in ed if abs(vx[i, ax] - v) < .02]; k.sort(key=lambda i: vx[i, 1 - ax])
        for a, b in zip(k, k[1:]): q = np.array([(vx[a, 0], yo[a] - .9, vx[a, 1]), (vx[b, 0], yo[b] - .9, vx[b, 1]), (vx[b, 0], min(yo[b], yr[b]), vx[b, 1]), (vx[a, 0], min(yo[a], yr[a]), vx[a, 1])]); [W.mesh('grass').add(z, (0, 1, 0), np.stack([z[:, 0], z[:, 1]], 1), GCOL['grass'], .4, 'g', [[0, 1, 2], [0, 2, 3]]) for z in (q, q[::-1])]
    for q, w, b, nm in hgt.BURNS:                                           # the water
        l = LineString(q); L = 0; row = []
        for i, p in enumerate(q):
            if i: L += np.linalg.norm(q[i] - q[i - 1])
            u = q[min(i + 1, len(q) - 1)] - q[max(i - 1, 0)]; u /= np.linalg.norm(u) + 1e-9; n = np.array([-u[1], u[0]]); row.append([(p[0] + n[0] * t * b, w[i], p[1] + n[1] * t * b) for t in (-1.35, -.5, .5, 1.35)] + [L])
        for a, c in zip(row, row[1:]):
            m = (np.array(a[1]) + np.array(c[2])) / 2
            if not s.inside(m[0], m[2]): continue
            for k in range(3): v = np.array([a[k], c[k], c[k + 1], a[k + 1]]); T_ = [(k * .8, a[4]), (k * .8, c[4]), (k * .8 + .8, c[4]), (k * .8 + .8, a[4])]; f = np.cross(v[1] - v[0], v[2] - v[0]); v, T_ = (v, T_) if f[1] > 0 else (v[::-1], T_[::-1]); W.mesh('water').add(v, Y, T_, (.03, .028, .022), 0, 'g', [[0, 1, 2], [0, 2, 3]])
def vnoise2(x, z):
    i, j = math.floor(x), math.floor(z); f, g = x - i, z - j; f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g); h = lambda a, b: ((math.sin(a * 127.1 + b * 311.7) * 43758.5453) % 1.); return (h(i, j) * (1 - f) + h(i + 1, j) * f) * (1 - g) + (h(i, j + 1) * (1 - f) + h(i + 1, j + 1) * f) * g
def tufts(s):
    s.tuft = []; return                                                     # tried and dropped: single clumps looked like litter
    r = np.random.default_rng(s.I * 77 + s.J); n = 2600; x, z = s.x0 + r.random(n) * TS, s.z0 + r.random(n) * TS; ok = np.ones(n, bool)
    for g in (s.roadb, s.pavb, PATHP.intersection(s.big), PITCH.intersection(s.big), P['BL'].intersection(s.big).buffer(.1), TRAILP.intersection(s.big)): ok &= ~contains_xy(g, x, z) if not g.is_empty else True
    for m, q, c, o in s.surf: ok &= ~contains_xy(q, x, z)
    
    q = np.array([vnoise2(a * .09, b * .09) for a, b in zip(x, z)]); ok &= (q > .55) & (r.random(n) < (q - .5) * 4)
    lawn = unary_union([p['poly'] for b, p, q in s.plots if p['poly'] is not None]) if s.plots else Polygon(); ok &= ~(contains_xy(lawn, x, z) & np.ones(n, bool)) if not lawn.is_empty else True; x, z = x[ok], z[ok]; s.tuft = [(float(a), float(hgt.h1(a, b) + KH - .02), float(b), float(c)) for a, b, c in zip(x, z, r.uniform(.12, .26, len(x)))]
def old_street(s):
    """the part of the first street that lies in this tile"""
    q = pickle.load(open(TMP + ('strip_n.pkl' if NIGHT else 'strip_d.pkl'), 'rb')); W = s.w; seen = {}
    for k, m in q['m'].items():
        o = 0
        for i, (pt, n) in enumerate(m['pt']):
            P3 = m['P'][i]; c = P3.mean(0) if isinstance(pt, str) or pt is None else pt.O + pt.U / 2 + pt.V / 2
            if isinstance(pt, str) or pt is None:                            # long runs lie across tiles: each takes its own share
                I_ = np.asarray(m['I'][i]).reshape(-1, 3) - o; cen = P3[I_].mean(1); I_ = I_[[s.inside(q_[0], q_[2]) for q_ in cen]]
                if len(I_):
                    v_, inv = np.unique(I_, return_inverse=True); T_ = np.asarray(m['T'][i])[v_]
                    if k in ('sign', 'glass'): T_ = np.stack([T_[:, 0], 1 - (1 - T_[:, 1]) * .5], 1)
                    d = W.mesh(k); d.P.append(P3[v_]); d.N.append(np.asarray(m['N'][i])[v_]); d.T.append(T_); d.K.append(np.asarray(m['K'][i])[v_]); d.A.append(np.asarray(m['A'][i])[v_]); d.pt.append((pt, len(v_))); d.I.append(inv.reshape(-1, 3) + d.n); d.n += len(v_)
            elif s.inside(c[0], c[2]):
                if not isinstance(pt, str) and id(pt) not in seen: seen[id(pt)] = 1; W.patches.append(pt)
                T_ = m['T'][i]
                if k in ('sign', 'glass'): T_ = np.stack([np.asarray(T_)[:, 0], 1 - (1 - np.asarray(T_)[:, 1]) * .5], 1)
                d = W.mesh(k); d.P.append(P3); d.N.append(m['N'][i]); d.T.append(T_); d.K.append(m['K'][i]); d.A.append(m['A'][i]); d.pt.append((pt, n)); d.I.append(np.asarray(m['I'][i]) - o + d.n); d.n += n
            o += n
    W.occ += [z for z in q['occ'] if s.inside(z[0][:, 0].mean(), z[0][:, 2].mean())]; W.emit += [z for z in q['emit'] if s.inside(z[0][:, 0].mean(), z[0][:, 2].mean())]; W.lamps += [np.asarray(l) for l in q['lamps'] if s.inside(l[0], l[2])]
    for z, h in q['boxes']:
        c = np.mean(z, 0)
        if s.inside(*c): W.solids.append([list(map(float, v)) for v in z])
    W.far += [(z[0], np.asarray(z[1]), tuple(z[2])) for z in W.occ if len(z[0]) < 7 and np.linalg.norm(np.cross(z[0][1] - z[0][0], z[0][2] - z[0][0])) > 1.3]; s.old_n = len(W.occ); near = ZONE.buffer(9)
    s.trees += [(k, x, z, h / S) for k, x, y, z, h, v in q['trees'] if s.inside(x, z) and near.contains(Point(x, z)) and not P['BL'].contains(Point(x, z))]; s.bush += [(k, x, z, r_) for k, x, y, z, r_, a in q['bush'] if s.inside(x, z) and near.contains(Point(x, z))]
_WB9 = STRtree([q.boundary for q, _, _ in CWATER])
def generate(I, J, save=True):
    t = time.time(); localize(I, J); s = Tile(I, J); W = s.w; s.old_n = 0; s.stops, s.sig, s.water = [], [], []; s.build(); special_ground(s); cbnew = s.box.intersects(NEWR) or ERB.intersects(s.box); cbstuff(s) if cbnew else old8pre(s); streets(s); (furniture(s), pathlamps(s), paulthings(s)) if cbnew else old8things(s); kerbs(s); nature(s); settle(s); surface(s); tufts(s); n0 = 0
    if s.zone: k = len(W.occ); old = W.occ; W.occ = []; old_street(s); so = W.occ; W.occ = old + so; 
    if NIGHT: caps(s, k if s.zone else len(W.occ))
    import ghost; dr_, ad_ = ghost.clean(W.solids, W.inst, {k: v.__dict__ for k, v in W.m.items()}, [(k, x, 0., z, h) for k, x, z, h in s.trees], I, J, lambda x, z: float(hgt.H[min(hgt.HH - 1, max(0, int(z - hgt.HZ))), min(hgt.HW - 1, max(0, int(x - hgt.HX)))]), lambda x, z: len(_WB9.query(Point(x, z).buffer(.45), predicate='intersects')) > 0); dr_ = set(dr_); W.solids = [q for i, q in enumerate(W.solids) if i not in dr_] + ad_      # nothing in the way that can't be seen
    if save:
        d = dict(I=I, J=J, m={k: v.__dict__ for k, v in W.m.items()}, patches=W.patches, occ=W.occ, inst=W.inst, bulbs=W.bulbs, pts=W.pts, emit=W.emit, solids=W.solids, decks=W.decks, lamps=W.lamps, far=W.far, trees=[(k, x, s.gy(x, z), z, h * S) for k, x, z, h in s.trees], bush=[(k, x, s.gy(x, z) + (q[0] if q else 0), z, h) for k, x, z, h, *q in s.bush], tuft=s.tuft, gtri=s.gtri, trod=W.trod, tracks=W.tracks, stops=[(float(p[0]), float(p[1]), g.get('name', '')) for p, g in s.stops if s.inside(*p)], sig=s.sig); pickle.dump(d, open(TMP + f"g_{I}_{J}_{'n' if NIGHT else 'd'}.pkl", 'wb'), 4)
    print(f'tile {I} {J}: {time.time() - t:.1f}s houses {len(s.houses)} tris {sum(sum(len(i) for i in m.I) for m in W.m.values())} inst {len(W.inst)} trees {len(s.trees)} bush {len(s.bush)} bulbs {len(W.bulbs)} lamps {len(W.lamps)} texels {sum((p.w + 2) * (p.h + 2) for p in W.patches) // 1000}k', flush=True); return s
exec(open(HERE + '/spground.py').read())
def vnoise(x, k=0):
    i = math.floor(x); f = x - i; f = f * f * (3 - 2 * f); h = lambda n: random.Random(n * 7919 + k * 104729).random(); return h(i) * (1 - f) + h(i + 1) * f
def caps(s, upto):
    """snow on every ledge, wall top and roof that can see the sky"""
    from embreex import rtcore_scene as rt; from embreex.mesh_construction import TriangleMesh
    W = s.w; r = random.Random(24); snow = W.mesh('snow'); C = (.80, .82, .86); T = np.array([P_[[0, i, i + 1]] for P_, n, c in W.occ for i in range(1, len(P_) - 1)], np.float32)
    if not len(T): return
    sc = rt.EmbreeScene(); _ = TriangleMesh(sc, T); cand = []
    for i in range(min(upto, len(W.occ))):
        P_, n, c = W.occ[i]
        if n[1] < .45 or len(P_) < 3 or len(P_) > 8: continue
        T_ = np.array([1., 0, 0]) if abs(n[1]) > .98 else nrm(np.cross(Y, n)); e = P_[1] - P_[0]
        if abs(n[1]) > .98: e = np.array([e[0], 0, e[2]]); T_ = nrm(e) if np.linalg.norm(e) > 1e-4 else T_
        B = np.cross(n, T_); d = min(np.ptp(P_ @ T_), np.ptp(P_ @ B)); L = max(np.ptp(P_ @ T_), np.ptp(P_ @ B))
        if d < .03 or d * L < .006: continue
        cand.append((i, T_, B, d, L))
    if not cand: return
    O, D_ = [], []
    for i, T_, B, d, L in cand:
        P_, n, c = W.occ[i]
        for k in range(4): O.append(P_.mean(0) + n * .02 + Y * .01); D_.append(nrm(np.array([-.32 + r.gauss(0, .16), 1, .38 + r.gauss(0, .16)])))
    hit = sc.run(np.array(O, np.float32), np.array(D_, np.float32), query='OCCLUDED').reshape(-1, 4) < 0; o = hit.mean(1)
    for (i, T_, B, d, L), q in zip(cand, o):
        if q < .35: continue
        P_, n, c = W.occ[i]; rf = n[1] < .93; t = (.085 if d > .5 else .03) if rf else min(.085, max(.018, d * .42)); cap(W, snow, P_, n, T_, B, t * (.6 + .4 * q), 2.5 if L > 1.2 else 6, C); W.occ[i] = (P_, n, (.72, .74, .78))
def cap(W, snow, P_, n, T_, B, t, dens, C):
    up = nrm(n + Y); a, b = P_ @ T_, P_ @ B; ca, cb = (a.max() + a.min()) / 2, (b.max() + b.min()) / 2; ha, hb = (a.max() - a.min()) / 2, (b.max() - b.min()) / 2; c0 = P_[0] + T_ * (ca - a[0]) + B * (cb - b[0]); k = len(P_); R, NN = [], []
    for out, h, oN, uN in ((.30, -.012 / max(t, .012), 1, .1), (.38, .45, 1, .45), (-.1, .88, .55, 1), (-.75, 1, .12, 1)):
        o = out * t; fa, fb = max(.15, (ha + o) / max(ha, 1e-4)), max(.15, (hb + o) / max(hb, 1e-4))
        for i in range(k): da, db = a[i] - ca, b[i] - cb; R.append(c0 + T_ * da * fa + B * db * fb + up * h * t); d = T_ * np.sign(da) * (abs(da) / max(ha, 1e-4) > .5) + B * np.sign(db) * (abs(db) / max(hb, 1e-4) > .5); NN.append(nrm(nrm(d + n * 1e-3) * oN + n * uN))
    I = []
    for q in range(3):
        for i in range(k): j = (i + 1) % k; z = q * k; I += [[z + i, z + j, z + k + j], [z + i, z + k + j, z + k + i]]
    I += [[3 * k, 3 * k + i, 3 * k + i + 1] for i in range(1, k - 1)]; R = np.array(R); pt = W.patch(c0 - T_ * ha - B * hb + n * (t + .004), T_ * 2 * ha, B * 2 * hb, dens); snow.add(R, np.array(NN), np.stack([R[:, 0] + R[:, 1] * .3, -R[:, 2] + R[:, 1] * .3], 1), C, 0, pt, I)
if __name__ == '__main__':
    for a in sys.argv[1:]: I, J = map(int, a.split(',')); generate(I, J)

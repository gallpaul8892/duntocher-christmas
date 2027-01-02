"""One tile of the town: python3 tile.py I J [day|night via MODE]. Geometry first; light comes afterwards (bake2.py)."""
from plots import *; from plots import _near; import triangle, time, cv2
from shapely import get_coordinates
from shapely.ops import substring
NID = {id(b): i for i, b in enumerate(bld.BLD)}
WHT, YEL, REDP = (.52, .52, .5), (.55, .36, .075), (.26, .075, .055)
GCOL = dict(road=(.115, .112, .107), pave=(.150, .145, .137), grass=(.074, .092, .034), mud=(.070, .060, .042), mono=(.26, .15, .11), chips=(.33, .30, .26), slab=(.20, .193, .18), tar=(.10, .097, .093), pitch=(.078, .102, .036), bed=(.055, .042, .030))
ZP = prep(ZONE); ZD = ZONE
_strip = {}
def stripfn():
    """heights inside the old street, as it had them"""
    if _strip: return _strip
    KS = None; DU = None
    def yroad(x, z): s, t = st(x, z); return hgt.h1(x, z) + (.055 * (1 - min(1, abs(t) / 3.1) ** 2) if abs(t) < 4.1 else 0)
    sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (v - a) / (b - a))))
    def drop(x, z):
        s, t = st(x, z); k = 1
        for q in (sx(11.5), sx(-78), sx(64)): k = min(k, sm(1.6, 3, abs(s - q)))
        return .12 + .88 * k
    ypave = lambda x, z: hgt.h1(x, z) + KH * drop(x, z) + .008 * max(0, min(3, abs(st(x, z)[1]) - 3.1))
    def ytav(x, z): s, t = st(x, z); return ypave(x, z) + (.13 * sm(3.55, 3.6, t) if sx(80.5) < s < sx(97) else 0)
    _strip.update(yroad=yroad, ypave=ypave, ytav=ytav, sm=sm); return _strip
REDGE = ROADP.boundary; AIR = prep(unary_union([sbox(-686, -711, 1566, 42), sbox(-3000, 42, 2000, 3100), sbox(-3000, -900, 2000, 3100).difference(FULL0)]))
def _bigb():
    o = {}
    for b in bld.BLD:
        if not b.get('new'): continue
        x, z = b['cen']; x0, z0 = X0 + math.floor((x - X0) / TS) * TS, Z0 + math.floor((z - Z0) / TS) * TS; a = b['poly'].bounds
        if a[0] < x0 - 28 or a[1] < z0 - 28 or a[2] > x0 + 124 or a[3] > z0 + 124: o[b['id']] = b['poly'].buffer(6)
    return o
BIGB = _bigb()
def roadchk(s, name, pts):
    """ROADCHK=1: say so when a railing, a fence or a wall stands out on the road"""
    l = LineString([tuple(map(float, p[:2])) for p in pts]).intersection(s.box) if len(pts) > 1 else None
    if l is None or l.is_empty: return
    g = l.intersection(P['ROAD'].buffer(-.25)); g.length > .6 and print('ONROAD', name, round(g.length, 1), [(round(x, 1), round(z, 1)) for x, z in (getattr(g, 'geoms', [g])[0]).coords][:4])
class Tile:
    def __init__(s, I, J):
        s.I, s.J = I, J; s.x0, s.z0 = X0 + I * TS, Z0 + J * TS; s.box = sbox(s.x0, s.z0, s.x0 + TS, s.z0 + TS); s.big = s.box.buffer(8); s.w = TW(I * 100 + J + 7); s.r = random.Random(I * 991 + J * 37 + 5); s.trees, s.bush, s.tuft = [], [], []; s.houses = []; s.plots = []; s.surf = []; s.gaps = []; s.clear = []; s.carrec = []; s.zone = s.box.intersects(ZONE); s.redge = REDGE.intersection(s.big); s.roadb = ROADP.intersection(s.big); s.pavb = PAVEP.intersection(s.big); s.rp, s.pp = prep(s.roadb), prep(s.pavb); s.cars = []; s.runs = []
    # ---- heights
    def yoff(s, x, z):
        k = 1.
        if s.zone:
            p = Point(x, z); dd = ZD.distance(p)
            if dd < 6: k = dd / 6 if not s.pp.contains(p) else (1 if dd > 0 else -1)
            if k == -1: return stripfn()['ytav'](x, z)
        return hgt.h1(x, z) + KH * k
    def yroad(s, x, z):
        if s.zone and ZP.contains(Point(x, z)): return stripfn()['yroad'](x, z)
        d = s.redge.distance(Point(x, z)) if not s.redge.is_empty else 3; q = 1 - min(d, 2.8) / 2.8; return hgt.h1(x, z) + .055 * (1 - q * q)
    def gy(s, x, z): return s.yroad(x, z) if s.rp.contains(Point(x, z)) else s.yoff(x, z)
    def inside(s, x, z): return s.x0 <= x < s.x0 + TS and s.z0 <= z < s.z0 + TS
    # ---- kit pieces laid along a line on the ground
    def panels(s, name, pts, h, bay, A=(1, 1, 1), B=(1, 1, 1), lift=0, end=None):
        if os.environ.get('ROADCHK'): roadchk(s, name, pts)
        dh = None
        if DECKF and name in ('palis', 'tim', 'pal'):                                # no fence across the way on to a bridge
            dh = s.__dict__.get('_dh'); dh = dh if dh is not None else DECKF['H'].intersection(s.big.buffer(8)); s._dh = dh
        seg = list(zip(pts, pts[1:]))
        if dh is not None and not dh.is_empty: seg = [(z.coords[0], z.coords[-1]) for p, q in seg for z in (lambda g: getattr(g, 'geoms', [g]))(LineString([p, q]).difference(dh)) if z.geom_type == 'LineString' and z.length > .25] if any(LineString([p, q]).intersects(dh) for p, q in seg) else seg
        for p, q in seg:
            p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p)
            if L < .25: continue
            n = max(1, round(L / (bay * S))); u = (q - p) / L
            for i in range(n):
                a, b = p + (q - p) * i / n, p + (q - p) * (i + 1) / n; ya, yb = s.yoff(*a), s.yoff(*b); m = (a + b) / 2
                if s.inside(*m): s.w.put(name, (m[0], (ya + yb) / 2 + lift, m[1]), u, L / n, h * S, A, s.r.random(), B, s.r.random(), sh=(yb - ya) / (L / n), n=0.)
            s.w.solids.append([list(map(float, p)), list(map(float, q))])
    def wall(s, pts, h, wd, mat, col, cope=(.30, .29, .27), dens=6, dirt=.7):
        if os.environ.get('ROADCHK'): roadchk(s, 'wall ' + mat, pts)
        W = s.w
        for p, q in zip(pts, pts[1:]):
            p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p)
            if L < .2: continue
            u = (q - p) / L; n = np.array([-u[1], u[0]]) * wd / 2 * S; k = max(1, round(L / 2.6)); o = s.r.random() * 20
            for i in range(k):
                a, b = p + (q - p) * i / k, p + (q - p) * (i + 1) / k; m = (a + b) / 2
                if not s.inside(*m): continue
                ya, yb = s.yoff(*a), s.yoff(*b); H_ = h * S; lo = .22; j = o + L * i / k
                for sg in (1, -1):
                    c, d, e, f = (a, b, ya, yb) if sg > 0 else (b, a, yb, ya); v = n * sg; W.poly(mat, [(c[0]+v[0], e-lo, c[1]+v[1]), (d[0]+v[0], f-lo, d[1]+v[1]), (d[0]+v[0], f+H_, d[1]+v[1]), (c[0]+v[0], e+H_, c[1]+v[1])], col, None, dirt, dens=dens, off=(j, 0))
                    v = v * 1.28; W.poly('plain', [(c[0]+v[0], e+H_, c[1]+v[1]), (d[0]+v[0], f+H_, d[1]+v[1]), (d[0]+v[0], f+H_+.045, d[1]+v[1]), (c[0]+v[0], e+H_+.045, c[1]+v[1])], cope, None, dirt, dens=5)
                v = n * 1.28; W.poly('plain', [(a[0]+v[0], ya+H_+.045, a[1]+v[1]), (b[0]+v[0], yb+H_+.045, b[1]+v[1]), (b[0]-v[0], yb+H_+.045, b[1]-v[1]), (a[0]-v[0], ya+H_+.045, a[1]-v[1])], cope, None, dirt, dens=5)
                for e, y, sg, t in ((a, ya, -1, i == 0), (b, yb, 1, i == k - 1)):
                    if t: z = [(e[0]+n[0], y-lo, e[1]+n[1]), (e[0]-n[0], y-lo, e[1]-n[1]), (e[0]-n[0], y+H_+.045, e[1]-n[1]), (e[0]+n[0], y+H_+.045, e[1]+n[1])]; W.poly(mat, z if sg > 0 else z[::-1], col, None, dirt, dens=5)
            W.solids.append([list(map(float, x)) for x in (p + n, q + n, q - n, p - n)])
    def pier(s, p, u, h, mat, col, wd=.36):
        if not s.inside(*p): return
        y = s.yoff(*p); f = Frame(s.w, np.array(p) - u * wd / 2 * S + np.array([-u[1], u[0]]) * wd / 2 * S, np.array(p) + u * wd / 2 * S + np.array([-u[1], u[0]]) * wd / 2 * S, y - .15, 1, mat, col); f.box(mat, 0, wd, 0, h + .2, -wd, 0, col, .6, 'flr', dens=5); P = f.P; s.w.poly(mat, [P(wd, 0, -wd), P(0, 0, -wd), P(0, h + .2, -wd), P(wd, h + .2, -wd)], col, dens=5); f.box('plain', -.05, wd + .05, h + .2, h + .29, -wd - .05, .05, (.32, .31, .29), .5, 'flrt', dens=5)
    # ---- houses and gardens
    def build(s):
        for b in bld.BLD:
            c = b['cen']
            if not FULL.contains(Point(*c)): continue
            if b['id'] in BIGB:                                                      # too long for one tile: each tile it crosses makes its own share
                if s.box.intersects(BIGB[b['id']]): h = s.w.share(s.box.bounds, lambda: dwelling(s.w, b)); s.inside(*c) and s.houses.append((b, h))
                continue
            own = s.inside(max(c[0], X0 + .5) if not b.get('new') else c[0], c[1])                       # the back row of Fynloch Place straddles the edge of the first tile
            if own: s.houses.append((b, dwelling(s.w, b)))
        todo = [(b, h) for b, h in s.houses if b['kind'] in HOUSEK + FLAT]
        # gardens that reach in from next door still have to surface this tile's ground
        for b in _near(s.box, 26):
            if s.inside(*b['cen']) or b['kind'] not in HOUSEK + FLAT or not FULL.contains(Point(*b['cen'])): continue
            w = TW(0); todo.append((b, dwelling(w, b)))
        s.drv = []
        for b, h in todo: s.garden(b, h, s.inside(*b['cen']))
        s.trees = [t for t in s.trees if t[0] == 8 or not AIR.contains(Point(t[1], t[2]))]      # garden trees stand where the photographs from the air show them (nature)
    def garden(s, b, h, own):
        pl = plot_of(b); r = random.Random(b['id'] * 3 + 1); rn = random.Random(b['id'] * 5 + 2); k = b['kind']
        if pl['poly'] is None: return
        g = pl['poly']; (s0, s1), (t0, t1) = pl['s'], pl['t']; P_ = pl['P']; W = s.w; cov = lambda q: q.intersection(g)
        front = cov(strip_(pl, s0 - 9, s1 + 9, t1, t1 + 30)); doors = []
        for p, n, step in h.doors:
            q = np.array([p[0], p[1]]) - b['cen']; doors.append((q @ pl['U'], q @ pl['d'], n @ pl['d'], n @ pl['U'], step))
        if (b.get('tn') or {}).get('shops'):                                        # shops open straight on to the pavement
            if own: s.surf.append(('pave', cov(strip_(pl, s0 - .5, s1 + .5, t1 - .2, t1 + 6)).difference(HARD), (.30, .27, .235), 3)); s.surf.append(('tar', cov(strip_(pl, s0 - 1, s1 + 1, t0 - 8, t0 + .2)).difference(HARD), (.10, .10, .102), 3))
            return
        fdoors = [q for q in doors if q[2] > .7 and q[4]]; sdoors = [q for q in doors if abs(q[3]) > .7 and q[4]]; paths = []; hard = []
        # how far out is the pavement here?
        def reach(a, t=None):
            l = LineString([P_(a, (t1 if t is None else t) + .02), P_(a, t1 + 13)]); i = l.intersection(HARD)
            if i.is_empty: return None
            return i.distance(Point(P_(a, t1))) if t is None else i.distance(Point(P_(a, t)))
        if k in FLAT:
            for q in fdoors:
                e = reach(q[0], q[1])
                if e and e < 12: paths.append(strip_(pl, q[0] - .75, q[0] + .75, q[1] - .2, q[1] + e + .05)); s.way(P_(q[0], q[1] + .5), P_(q[0], q[1] + e + .6), .9)
            back = cov(strip_(pl, s0, s1, t0 - 2.0, t0)); hard.append(('slab', back, (.215, .208, .195)))
            if own:
                for a, c in h.splits:
                    x = (a + c) / 2 * S; n = r.randrange(3, 7)
                    for i in range(n): p = P_(x + 1.4 + i * .50, t0 - .55); g.contains(Point(p)) and s.put_bin(p, pl['U'], r)
                    if r.random() < .5: p = P_(x, t0 - 5); g.contains(Point(p)) and s.thing('dryer', p, pl['U'])
            m = [reach(a) for a in np.linspace(s0, s1, 5)]; m = [q for q in m if q]
            if m and np.median(m) > 1.2 and np.median(m) < 11: s.edge(b, pl, g, 'rail' if k in ('bryson', 'old4', 'turn') else r.choice(['none', 'rail', 'hedge']), 'none', paths, r, own, fronts=True)
        else:
            sp = [(a * S, c * S) for a, c in h.splits] or [(s0, s1)]; sp = sorted(sp); st_ = pick(b, ['a', 'b', 'c']); drives = []
            for i, (a, c) in enumerate(sp):
                fd = [q for q in fdoors if a - .1 <= q[0] <= c + .1]; dep = reach((a + c) / 2); left, right = i == 0, i == len(sp) - 1; sl = (s0 - g.bounds[0]) if 0 else None; dr = None
                for sd, ok in ((-1, left), (1, right)):                          # room for a drive at the side of the house
                    if not ok or dr: continue
                    e = s0 if sd < 0 else s1; tst = strip_(pl, *sorted((e + sd * .15, e + sd * 2.05)), t1 - 1.5, t1 + 1)
                    if g.contains(tst.buffer(-.1)) and k != 'c30' and b['id'] not in cbtown.NODRV and reach(e + sd * 1.1) and reach(e + sd * 1.1) < 11 and (not b.get('new') or hardfrac(tst) > .35 or b['kind'] in ('cnewb', 'cbuff') and r.random() < .6): dr = (*sorted((e + sd * .10, e + sd * 2.10)), t1 - 3.4)
                if not dr and b['id'] not in cbtown.NODRV and dep and 3.45 < dep < 9 and c - a > 3.6 and (r.random() < (.42 if k != 'c30' else .22) if not b.get('new') else hardfrac(strip_(pl, a + .2, c - .2, t1 + .3, t1 + dep - .3)) > .5):
                    x = fd[0][0] if fd else a; dr = (c - 2.15, c - .12, t1 + .1) if x < (a + c) / 2 else (a + .12, a + 2.15, t1 + .1)
                if dr:
                    e = reach((dr[0] + dr[1]) / 2, dr[2] if dr[2] > t1 else t1); far = (dr[2] if dr[2] > t1 else t1) + (e or 3); mt = r.choice(['tar', 'mono', 'mono', 'chips', 'slab']); col = V({'mono': r.choice([(.25, .14, .105), (.21, .20, .19), (.30, .21, .15)]), 'chips': (.33, .30, .26), 'slab': GCOL['slab'], 'tar': GCOL['tar']}[mt], r); q = strip_(pl, dr[0], dr[1], dr[2], far + .05); hard.append((mt, q, col)); drives.append((dr, far)); s.drv.append(P_((dr[0] + dr[1]) / 2, far)); L = far - max(dr[2], t1 - 2.8 if dr[2] < t1 else dr[2])
                    if own and L > 3.3 and r.random() < .62: s.car(P_((dr[0] + dr[1]) / 2, far - 1.75 - r.random() * max(0, L - 3.6)), pl['d'] * (1 if r.random() < .3 else -1), r, small=L < 3.6)
                    else: s.tracks_(P_((dr[0] + dr[1]) / 2, far), P_((dr[0] + dr[1]) / 2, max(dr[2], t1 - 2) + .6))
                for q in fd:
                    e = reach(q[0], q[1])
                    if e and e < 13: paths.append(strip_(pl, q[0] - .38, q[0] + .38, q[1] - .1, q[1] + e + .05)); s.way(P_(q[0], q[1] + .45), P_(q[0], q[1] + e + .5), .55)
                f = cov(strip_(pl, a if not left else a - 4, c if not right else c + 4, t1, t1 + 14)); z = r.random()
                if z < .16 and k != 'c30': hard.append(('chips', f, V((.36, .33, .29), r, .15)))
                elif z < .26: hard.append(('slab', f, V((.205, .198, .185), r)))
                if own and dep and dep > 1.6:                                      # something growing at the front
                    for _ in range(r.randrange(0, 4)):
                        p = P_(r.uniform(a + .4, c - .4), t1 + r.uniform(.5, max(.6, min(dep - .4, 1.3)))); s.free(p, .4, paths, drives, pl) and g.contains(Point(p)) and s.bush.append((r.randrange(2), p[0], p[1], r.uniform(.35, .8)))
                    if dep > 3.4 and r.random() < .13: p = P_(r.uniform(a + .8, c - .8), t1 + dep * .55); s.free(p, .7, paths, drives, pl) and s.trees.append((r.choice([2, 3, 6, 7]), p[0], p[1], r.uniform(3.2, 5.6)))
                    if h.xm and rn.random() < .35 and dep > 2.4: p = P_(rn.uniform(a + .7, c - .7), t1 + min(dep - .6, 1.8)); s.free(p, .5, paths, drives, pl) and s.xtree(p, rn.uniform(1.2, 2.3), rn)
                    if NIGHT and dep > 2.6 and rn.random() < .045: p = P_(rn.uniform(a + .7, c - .7), t1 + min(dep - .7, rn.uniform(1.6, 3.0))); e = pl['d'] + pl['U'] * rn.uniform(-.7, .7); e /= np.linalg.norm(e); s.free(p, .55, paths, drives, pl) and g.contains(Point(p).buffer(.4)) and (s.thing('snowman', p, np.array([-e[1], e[0]]) if np.cross([-e[1], 0, e[0]], [0, 1, 0]) @ np.array([e[0], 0, e[1]]) > 0 else np.array([e[1], -e[0]]), S * rn.uniform(.8, 1.05), rn.choice([(.40, .02, .03), (.03, .12, .32), (.03, .20, .08), (.45, .28, .02)])), W.solids.append([[float(p[0] + x), float(p[1] + z)] for x, z in ((-.25, -.25), (.25, -.25), (.25, .25), (-.25, .25))]))
                    if h.xm and dep > 2.6 and rn.random() < .14: p = P_(rn.uniform(a + .8, c - .8), t1 + min(dep - .7, rn.uniform(1.2, 2.4))); s.free(p, .5, paths, drives, pl) and g.contains(Point(p).buffer(.4)) and s.deer(p, pl['U'] * rn.choice([1, -1]), rn)
                if own:                                                          # round the back
                    x = r.uniform(a + 1, c - 1) if c - a > 2 else (a + c) / 2; bd = t0 - r.uniform(6, 9); p = P_(x, bd)
                    if g.contains(Point(p).buffer(1.1)) and r.random() < .5: s.thing('shed', p, pl['U'], S, r.choice([(.20, .11, .06), (.12, .075, .045), (.10, .14, .10), (.20, .19, .17)])); q = strip_(pl, x - .85, x + .85, bd - .7, bd + .7); W.solids.append([list(map(float, z)) for z in q.exterior.coords[:-1]])
                    if r.random() < .35: p = P_(r.uniform(a + .8, c - .8), t0 - 4); g.contains(Point(p)) and s.thing('dryer', p, pl['U'])
                    if r.random() < .22: p = P_(r.uniform(a + .8, c - .8), t0 - r.uniform(5, 9)); g.contains(Point(p).buffer(.5)) and s.trees.append((r.choice([2, 3, 6, 7, 6]), p[0], p[1], r.uniform(3.5, 7.5)))
                    q = [z for z in fd] or [z for z in doors if z[2] < -.7 and a <= z[0] <= c]
                    if q and r.random() < .8:
                        n = r.randrange(1, 4); e = q[0]
                        for i in range(n): x = e[0] + (1.05 + i * .46) * (1 if e[0] < (a + c) / 2 else -1); p = P_(x, e[1] + (.42 if e[2] > 0 else -.42)); g.contains(Point(p)) and a - .3 < x < c + .3 and s.free(p, .2, [], drives, pl) and s.put_bin(p, pl['U'] * (1 if e[2] > 0 else -1), r)
            back = cov(strip_(pl, s0 - .2, s1 + .2, t0 - r.uniform(1.2, 2.6), t0)); hard.append(('slab', back, V((.20, .194, .182), r)))
            fs = {'c30': ['hedge', 'hedge', 'rail', 'lowwall', 'hedge'], 'terr60': ['hedge', 'hedge', 'rail', 'pal', 'hedge', 'lowwall'], 'semi70': ['lowwall', 'lowwall', 'none', 'hedge', 'lowwall'], 'brick90': ['none', 'none', 'none', 'hedge', 'lowwall'], 'bung60': ['lowwall', 'hedge', 'lowwall', 'none'], 'villa': ['lowwall', 'stone', 'hedge', 'wallhedge'], 'old': ['stone', 'rail', 'lowwall', 'none'], 'agrow': ['brickrail'] if b['cen'][1] > 34 else ['none'], 'lowrow': ['none'], 'mrow': ['lowwall', 'none', 'hedge', 'none'], 'dterr': ['hedge', 'hedge', 'rail'], **NEWF}[k]
            s.edge(b, pl, g, r.choice(fs), r.choice(['tim', 'tim', 'tim', 'hedge', 'wirehedge' if k == 'c30' else 'tim']), paths, r, own, drives=drives)
            if len(sp) > 1 and own:                                                # between neighbours in the same block
                for (a, c), (a2, c2) in zip(sp, sp[1:]):
                    if r.random() < .75: z = LineString([P_(c, t0 - .1), P_(c, t0 - 10.4)]).intersection(g); (sty, hh_) = ('tim' if r.random() < .8 else 'hedge', 1.55); (sty, hh_) = real_edge(b, z, sty, hh_, False) if b.get('new') else (sty, hh_); s.lay(b, z, sty, r, hh_)
                    f = LineString([P_(c, t1 + .1), P_(c, t1 + 13)]).intersection(g); r.random() < .7 and (lambda z: s.lay(b, f, z[0], r, z[1]))((lambda y: real_edge(b, f, y, .8, True) if b.get('new') else (y, .8))(r.choice(['hedge', 'pal', 'rail', 'lowwall']) if k != 'brick90' else 'hedge'))
        for mt, q, col in hard:
            q = q.intersection(g.union(PAVEP.intersection(s.big)) if 0 else g).buffer(0)
            if not q.is_empty and q.intersects(s.box): s.surf.append((mt, q, col, 1))
        for q in paths:
            q = q.intersection(g).buffer(0)
            if not q.is_empty and q.intersects(s.box): s.surf.append(('slab', q, V((.205, .198, .185), r), 0))
        s.plots.append((b, pl, paths))
    def free(s, p, rad, paths, drives, pl):
        q = Point(p).buffer(rad)
        if any(z.intersects(q) for z in paths): return False
        a = (np.array(p) - s_cen(pl)) @ pl['U'] if 0 else None
        for (d0, d1, t), far in drives:
            if strip_(pl, d0, d1, min(t, pl['t'][1] - 3), far).intersects(q): return False
        return True
    def edge(s, b, pl, g, fst, bst, paths, r, own, drives=(), fronts=False):
        """walk round the garden and put something along each side"""
        t1 = pl['t'][1]; t0 = pl['t'][0]; cut = unary_union([q.buffer(.10) for q in paths] + [strip_(pl, d0 - .05, d1 + .05, t - .1, far + 1.5) for (d0, d1, t), far in drives]) if (paths or drives) else Polygon(); me = NID[id(b)]; bp = b['poly'].buffer(.32)
        for gg in (g.geoms if hasattr(g, 'geoms') else [g]):
            c = list(gg.simplify(.12).exterior.coords)
            for p, q in zip(c, c[1:]):
                p, q = np.array(p), np.array(q); L = np.linalg.norm(q - p)
                if L < .5: continue
                m = (p + q) / 2; u = (q - p) / L; n = np.array([u[1], -u[0]]); 
                if gg.contains(Point(m + n * .1)): n = -n
                if b['poly'].distance(Point(m)) < .15: continue
                t = (m - b['cen']) @ pl['d']; street = HP.intersects(Point(m + n * .35)); l = LineString([p, q])
                if street:
                    if not own: continue
                    f = l.parallel_offset(.14, 'left' if gg.contains(Point(m + np.array([-u[1], u[0]]) * .2)) else 'right') if 1 else l; sty = fst if (t > t0 - 1 or fronts) else ('tim' if bst != 'none' else fst); hh_ = 1.6 if sty == 'tim' else None; (sty, hh_) = real_edge(b, l, sty, hh_, True) if b.get('new') else (sty, hh_); s.lay(b, f.difference(cut).difference(bp), sty, r, hh_, ends=True, gate=paths, u=pl['d'])
                else:
                    o = [z for z in _near(Point(m + n * .5), 14) if z is not b and z['kind'] != 'shed']; o = min(o, key=lambda z: z['poly'].distance(Point(m + n * .5))) if o else None; other = o is not None and o['poly'].distance(Point(m)) < 13 and o['kind'] in HOUSEK
                    if other and NID[id(o)] < me: continue
                    if fronts or not own: continue
                    if t > t1 - .3: sty = fst if fst != 'none' else r.choice(['none', 'hedge']); (sty, hh_) = real_edge(b, l, sty, .8, True) if b.get('new') else (sty, .8); s.lay(b, l.difference(cut).difference(bp), sty, r, hh_)
                    else: (sty, hh_) = real_edge(b, l, bst, 1.6, False) if b.get('new') else (bst, 1.6); s.lay(b, l.difference(cut).difference(bp), sty, r, hh_)
    def tidy(s, l, b):
        """a garden boundary stops at a house wall, and at any boundary it would otherwise cut across"""
        hs = [q['poly'].buffer(.05) for q in _near(l, .5)]; l = l.difference(unary_union(hs)) if hs else l; out = []; s.laid = getattr(s, 'laid', [])
        for g in (l.geoms if hasattr(l, 'geoms') else [l]):
            if g.geom_type != 'LineString' or g.length < .45: continue
            for o in s.laid:
                if not g.intersects(o): continue
                x = g.intersection(o)
                for p in (x.geoms if hasattr(x, 'geoms') else [x]):
                    if p.geom_type != 'Point': continue
                    d, e = g.project(p), o.project(p)
                    if min(d, g.length - d) > .3 and min(e, o.length - e) > .3: g = substring(g, 0, d) if d > g.length / 2 else substring(g, d, g.length)
            if g.length > .45: out.append(g); s.laid.append(g)
        return MultiLineString(out)
    def lay(s, b, l, sty, r, h=None, ends=False, gate=(), u=None):
        if l.is_empty or sty == 'none': return
        l = s.tidy(l, b)
        for g in (l.geoms if hasattr(l, 'geoms') else [l]):
            if g.geom_type != 'LineString' or g.length < .45: continue
            p = [np.array(q) for q in g.coords]
            if not s.box.buffer(1).intersects(g): continue
            rr = random.Random(b['id'] + int(p[0][0])); 
            if sty in ('hedge', 'wirehedge', 'wallhedge'): s.hedge(p, (h or rr.uniform(.85, 1.35)) * (1.25 if sty == 'wallhedge' else 1), rr, lit=h is None and rr.random() < .20)
            if sty in ('lowwall', 'wallhedge'): c = pick(b, [(.33, .175, .115), (.40, .25, .16), (.50, .47, .42)]); mt = 'brick' if c[0] < .45 else 'dash'; s.wall(p, rr.choice([.45, .6, .75]) if sty == 'lowwall' else .5, .20, mt, V(c, rr)); ends and [s.pier(e, (p[-1] - p[0]) / (np.linalg.norm(p[-1] - p[0]) + 1e-6), .95, mt, V(c, rr)) for e in (p[0], p[-1])]
            if sty == 'hwhite': s.wall(p, h or 1.0, .24, 'harl', V((.60, .595, .57), rr, .04), (.50, .495, .47))
            if sty == 'stone': s.wall(p, rr.uniform(.7, 1.1), .42, 'rubble2', V((.17, .14, .10), rr), (.20, .17, .13))
            if sty == 'brickrail': s.wall(p, .62, .26, 'brick', (.33, .125, .065), (.27, .10, .055)); s.panels('rail', p, .90, 2., n_(p), lift=.66 * S)
            if sty == 'rail': s.panels('rail', p, .95, 2., n_(p))
            if sty in ('redhedge', 'redrail', 'bufrail'):                       # a low sandstone wall with a hedge or a railing standing on it
                k_ = (.235, .108, .075) if sty[:3] == 'red' else (.30, .225, .145); s.wall(p, .48, .34, 'rubble2', V(k_, rr), tuple(.9 * x for x in k_)); s.hedge(p, h or 1.5, rr) if sty == 'redhedge' else s.panels('rail', p, .85, 2., n_(p), lift=.5 * S)
            if sty == 'pal': s.panels('pal', p, .85, 1.8, rr.choice([(.72, .72, .70), (.20, .11, .06), (.12, .09, .07)]))
            if sty == 'tim': s.panels('tim', p, h or 1.6, 1.8, rr.choice([(.22, .13, .075), (.15, .10, .065), (.27, .19, .12), (.12, .10, .085)]))
    def hedge(s, p, h, r, lit=False):
        c = r.choice([(.80, .80, .80), (.72, .80, .60), (1., .84, .52), (.98, .92, .60), (.60, .68, .58), (.92, .66, .44), (.66, .72, .70)])
        for a, b in zip(p, p[1:]):
            L = np.linalg.norm(b - a); n = max(1, round(L / 1.35)); u = (b - a) / (L + 1e-9)
            for i in range(n):
                q = a + (b - a) * (i + .5) / n; e = L / n
                if s.inside(*q): ya, yb = s.yoff(*(q - u * e / 2)), s.yoff(*(q + u * e / 2)); fl = 1 if r.random() < .5 else -1; s.w.put('hedge', (q[0], (ya + yb) / 2 - .02, q[1]), u * fl, e * 1.04, h * S * r.uniform(.96, 1.04), c, r.random(), (1, 1, 1), r.random(), sh=(yb - ya) / e * fl, n=0.)
        [s.w.solids.append([list(map(float, a)), list(map(float, b))]) for a, b in zip(p, p[1:])]           # one stretch at a time: a run of corners would be taken for a building
        if NIGHT and lit:
            st_ = r.choice([0, 0, 1, 2]); d = 0.
            for a, b in zip(p, p[1:]):
                L = np.linalg.norm(b - a); u = (b - a) / (L + 1e-9); n = np.array([-u[1], u[0]]); k = int(L / .16)
                for i in range(k): q = a + u * (i + .5) * L / k; z = math.sin(i * .55) * .20; q = q + n * z; s.inside(*q) and s.w.bulbs.append((q[0], s.yoff(*q) + h * S * .97 + .17 - .16 * abs(z) / .2, q[1], st_ if st_ < 2 else 2 + i % 4, .85, r.random()))
                m = (a + b) / 2; s.inside(*m) and s.w.pts.append((np.array([m[0], s.yoff(*m) + h * S + .55, m[1]]), [(1, .68, .34), (.70, .82, 1), (.95, .6, .45)][st_], .10 * L))
    def put_bin(s, p, u, r): s.inside(*p) and s.w.put('bin', (p[0], s.gy(*p), p[1]), u, S, S, V(r.choice([(.018, .042, .115), (.05, .055, .06), (.05, .055, .06), (.075, .045, .03), (.02, .09, .05)]), r), r.random(), n=0.)
    def thing(s, name, p, u, k=S, A=(1, 1, 1)): s.inside(*p) and s.w.put(name, (p[0], s.gy(*p), p[1]), u, k, k, A, s.r.random(), n=0.)
    def deer(s, p, u, r):
        """a reindeer drawn in little lights"""
        if not NIGHT or not s.inside(*p): return
        y = s.yoff(*p) + .02; L = [[(-.42, .62), (-.30, .72), (.22, .70), (.34, .84), (.40, 1.02), (.60, 1.0), (.62, .93), (.48, .88), (.42, .72), (.34, .55), (-.34, .52), (-.42, .62)], [(-.38, .56), (-.34, .30), (-.40, .0)], [(-.28, .53), (-.22, .28), (-.26, .0)], [(.24, .55), (.22, .28), (.26, .0)], [(.33, .56), (.36, .28), (.34, .0)], [(.42, 1.03), (.36, 1.22), (.44, 1.38)], [(.36, 1.22), (.24, 1.32)], [(.47, 1.03), (.50, 1.20), (.62, 1.34)], [(.50, 1.20), (.40, 1.34)], [(-.42, .64), (-.50, .70)]]; k = S * 1.05
        for l in L:
            for (a, b), (c, d) in zip(l, l[1:]): n = max(1, int(math.hypot(c - a, d - b) / .055)); [s.w.bulbs.append((p[0] + u[0] * (a + (c - a) * i / n) * k, y + (b + (d - b) * i / n) * k, p[1] + u[1] * (a + (c - a) * i / n) * k, 0, .8, r.random())) for i in range(n)]
        s.w.pts.append((np.array([p[0], y + .5, p[1]]), (1, .74, .42), .5))
    def xtree(s, p, h, r):
        if not NIGHT or not s.inside(*p): return
        y = s.yoff(*p); s.trees.append((8, p[0], p[1], h)); H_ = h * S; st_ = r.choice([0, 0, 1, 2])
        for i in range(int(46 * h)): t = r.random() ** .75; a = r.random() * 6.28 + 0; rad = (1 - t) * H_ * .30 + .02; s.w.bulbs.append((p[0] + math.cos(a) * rad, y + (.10 + t * .88) * H_, p[1] + math.sin(a) * rad, st_ if st_ < 2 else 2 + i % 4, .9, r.random()))
        s.w.pts.append((np.array([p[0], y + H_ * .5, p[1]]), [(1, .68, .34), (.70, .82, 1), (.95, .6, .45)][st_], .5 * h / 2))
    CARC = [(.62, .63, .64), (.62, .63, .64), (.045, .046, .05), (.045, .046, .05), (.22, .225, .235), (.33, .34, .35), (.33, .34, .35), (.03, .07, .20), (.05, .13, .32), (.36, .02, .025), (.26, .02, .03), (.10, .105, .115), (.46, .44, .40), (.03, .10, .085)]
    def car(s, p, d, r, small=False, road=False):
        p = np.array(p, float)
        if not s.inside(*p): return
        k = r.choice(['hatch', 'hatch', 'hatch', 'suv', 'suv', 'saloon'] if small else ['hatch', 'hatch', 'hatch', 'suv', 'suv', 'suv', 'saloon', 'saloon', 'van']); L, Wd = kit_size(k); L *= S; Wd *= S; u = np.array(d) / np.linalg.norm(d); u = u + np.array([-u[1], u[0]]) * r.gauss(0, .022); u /= np.linalg.norm(u); n = np.array([-u[1], u[0]]); q = [p + u * a * L / 2 + n * c * Wd / 2 for a, c in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
        for o in s.cars:
            if Polygon(q).buffer(.18).intersects(o): return
        s.carrec.append([None, None, p, u, k]); s.cars.append(Polygon(q)); ya, yb = s.gy(*(p - u * .28 * L)), s.gy(*(p + u * .28 * L)); s.w.put('car_' + k, (p[0], (ya + yb) / 2, p[1]), u, S, S, V(r.choice(s.CARC) if k != 'van' or r.random() < .3 else (.62, .63, .64), r, .1), r.random(), n=.0, sh=(yb - ya) / (.56 * L)); s.w.solids.append([list(map(float, z)) for z in q]); s.carrec[-1][:2] = s.w.inst[-1], s.w.solids[-1]
    def way(s, a, b, wd): s.w.trod.append((tuple(map(float, a)), tuple(map(float, b)), wd))
    def tracks_(s, a, b): s.w.tracks.append((tuple(map(float, a)), tuple(map(float, b))))
def n_(p): return (1, 1, 1)
# ---- nothing may stand in anything else
_sol = {}
def shape(s): return LineString(s).buffer(.035) if len(s) == 2 else Polygon(s).buffer(0)
def over_edge(s, m=7.):
    """walls, fences and the like belonging to the tiles next door"""
    if not _sol and os.path.exists(TMP + 'solids_all.pkl'): _sol.update(pickle.load(open(TMP + 'solids_all.pkl', 'rb')))
    b = s.box.buffer(m); out = []
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            if (i or j): out += [g for g in map(shape, _sol.get((s.I + i, s.J + j), ())) if g.intersects(b)]
    return out
class Clash:
    """what is already standing here"""
    def __init__(s, t, cars=True):
        own = {id(c[1]) for c in t.carrec}; t.nbs = getattr(t, 'nbs', None) or over_edge(t); s.g = [shape(q) for q in t.w.solids if cars or id(q) not in own] + t.nbs + [b['poly'] for b in _near(t.box, 8)]; s.t = STRtree(s.g)
    def hit(s, g, skip=None):
        for i in s.t.query(g, predicate='intersects'):
            if skip is None or s.g[i].centroid.distance(skip) > .05: return s.g[i]
def settle(s):
    """once everything is in place: shift what overlaps, or take it away"""
    W = s.w; C = Clash(s, False); gone = set(); dead = set(); done = []; HL = unary_union([s.roadb, s.pavb]); prep(HL)
    for k, (inst, sol, p, u, kind) in enumerate(s.carrec):
        L, Wd = kit_size(kind); L *= S; Wd *= S; v = np.array([-u[1], u[0]]); box = lambda c, e=.05: Polygon([c + u * a * (L / 2 + e) + v * b * (Wd / 2 + e * .6) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))]); base = box(p).intersection(HL).area; best = None
        for d in sorted(((a, b) for a in np.arange(-2.4, 2.41, .2) for b in (0, .15, -.15, .3, -.3, .5, -.5)), key=lambda q: abs(q[0]) + abs(q[1]) * 1.6):
            c = p + u * d[0] + v * d[1]; q = box(c)
            if C.hit(q) is None and not any(q.intersects(o) for o in done) and q.intersection(HL).area <= base + .12: best = c, q, d; break
        if best is None: gone.add(id(inst)); dead.add(id(sol)); continue
        done.append(best[1]); m = best[0] - p
        if abs(m).max() > .001: i = W.inst.index(inst); y0, y1 = s.gy(*(best[0] - u * .28 * L)), s.gy(*(best[0] + u * .28 * L)); n = list(inst); n[1], n[2], n[3], n[4] = float(best[0][0]), (y0 + y1) / 2, float(best[0][1]), (y1 - y0) / (.56 * L); W.inst[i] = tuple(n); [z.__setitem__(slice(None), [z[0] + float(m[0]), z[1] + float(m[1])]) for z in sol]
    CT = STRtree(done) if done else None; car_ = lambda g: CT is not None and len(CT.query(g, predicate='intersects')) > 0; seen = []; HS = unary_union([b['poly'] for b in _near(s.box, 4)] or [Polygon()]).buffer(.45); hs = prep(HS); R_ = dict(shed=1.0, dryer=.35, snowman=.34, bin=.17, cab=.2, sign20=.05, bollard=.06)
    for i in sorted(W.inst, key=lambda i: list(R_).index(i[0]) if i[0] in R_ else 99):
        r = R_.get(i[0])
        if r is None or id(i) in gone: continue
        c = Point(i[1], i[3]); g = c.buffer(r); own = [q for q in W.solids if len(q) > 2 and Point(np.mean(q, 0)).distance(c) < (.6 if i[0] == 'shed' else .06)]
        if C.hit(g, c) is not None or car_(g) or any(g.intersects(o) for o in seen): gone.add(id(i)); dead.update(id(q) for q in own); continue
        seen.append(g)
    W.inst = [i for i in W.inst if id(i) not in gone]; W.solids = [q for q in W.solids if id(q) not in dead]; ST = STRtree(seen) if seen else None
    ok = lambda x, z, r: not hs.contains(Point(x, z)) and C.hit(Point(x, z).buffer(r)) is None and not car_(Point(x, z).buffer(r + .1)) and (ST is None or not len(ST.query(Point(x, z).buffer(r), predicate='intersects')))
    n = len(s.trees); rl_ = unary_union([t['line'].intersection(s.big) for t in RAIL if not t['tun'] and t['line'].intersects(s.big)] or [Polygon()]); s.trees = [t for t in s.trees if (t[0] == 8 or ok(t[1], t[2], .20)) and (rl_.is_empty or rl_.distance(Point(t[1], t[2])) > 2.6)]; s.bush = [b for b in s.bush if (rl_.is_empty or rl_.distance(Point(b[1], b[2])) > 1.7) and not car_(Point(b[1], b[2]).buffer(.25)) and not (ST and len(ST.query(Point(b[1], b[2]), predicate='intersects')))]; s.moved = (len(gone), n - len(s.trees))
_ks = {}
def kit_size(k):
    if not _ks: import carshape as CS; _ks.update({q: (c['L'], c['W']) for q, c in CS.CARS.items()})
    return _ks[k]
_rwu = []
def RWU():
    if not _rwu: _rwu.append(cached('rwu', lambda: unary_union([P['ROAD'], P['WALK']])))
    return _rwu[0]
exec(open(HERE + '/ground.py').read())
exec(open(HERE + '/cbground.py').read())
exec(open(HERE + '/cbbridge.py').read())
exec(open(HERE + '/cberskine.py').read())
exec(open(HERE + '/cbpaulg.py').read())
exec(open(HERE + '/cbpaulg2.py').read())
exec(open(HERE + '/cbhelpA.py').read())
exec(open(HERE + '/cbpaulg3.py').read())
exec(open(HERE + '/cbpaulg4.py').read())
exec(open(HERE + '/cbpaulg5.py').read())
exec(open(HERE + '/cbpaulg6.py').read())
exec(open(HERE + '/cbpaulg7.py').read())
exec(open(HERE + '/cbpaulg8.py').read())
exec(open(HERE + '/cbpaulg9.py').read())
exec(open(HERE + '/cbpaulg10.py').read())
exec(open(HERE + '/cbpaulg11.py').read())
exec(open(HERE + '/cbpaulg12.py').read())
exec(open(HERE + '/cbpaulg13.py').read())
exec(open(HERE + '/cbpaulg14.py').read())
exec(open(HERE + '/cbpaulg15.py').read())
exec(open(HERE + '/cbpaulg16.py').read())
exec(open(HERE + '/cbpaulg17.py').read())
exec(open(HERE + '/cbpaulg18.py').read())

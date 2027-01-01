"""The houses. Each footprint becomes walls, roofs, chimneys and openings in the style of its street."""
from base import *; import hgt, bld, random
from geo import World, Frame, Mesh, nrm, Y, lin
NIGHT = os.environ.get('MODE') == 'night'; KH = .082
class Share:
    """a mesh that only takes in what lies inside one tile"""
    def __init__(s, m, box): s.m, s.box = m, box
    def add(s, P, n, uv, col, dirt, patch, idx):
        P = np.asarray(P, float); x0, z0, x1, z1 = s.box; lo, hi = P.min(0), P.max(0)
        if lo[0] >= x0 and hi[0] <= x1 and lo[2] >= z0 and hi[2] <= z1: s.m.add(P, n, uv, col, dirt, patch, idx); return
        if lo[0] >= x1 or hi[0] < x0 or lo[2] >= z1 or hi[2] < z0: return
        N = np.tile(n, (len(P), 1)) if np.ndim(n) == 1 else np.asarray(n, float); A = np.hstack([P, N, np.asarray(uv, float)])
        for t in np.asarray(idx):
            Q = A[t]
            for i, lim, sg in ((0, x0, 1), (0, x1, -1), (2, z0, 1), (2, z1, -1)):
                o = []; d = (Q[:, i] - lim) * sg
                for j in range(len(Q)):
                    e = (j + 1) % len(Q)
                    if d[j] >= 0: o.append(Q[j])
                    if (d[j] >= 0) != (d[e] >= 0): o.append(Q[j] + (Q[e] - Q[j]) * d[j] / (d[j] - d[e]))
                Q = np.array(o)
                if len(Q) < 3: break
            if len(Q) >= 3: s.m.add(Q[:, :3], Q[:, 3:6], Q[:, 6:8], col, dirt, patch, [[0, i, i + 1] for i in range(1, len(Q) - 1)])
    def __getattr__(s, k): return getattr(s.m, k)
class TW(World):
    def __init__(s, seed): World.__init__(s); s.rng = random.Random(seed); s.decks = []; s.inst, s.bulbs, s.pts, s.emit, s.solids, s.lamps, s.prints, s.trod, s.tracks, s.far = ([] for _ in range(10))
    clip = None
    def mesh(s, k): m = World.mesh(s, k); return m if s.clip is None else Share(m, s.clip)
    def share(s, box, f):
        """run f, keeping only what falls inside the box: x0, z0, x1, z1"""
        s.clip = box; L = {k: len(getattr(s, k)) for k in ('inst', 'bulbs', 'pts', 'emit', 'solids', 'lamps', 'prints', 'trod', 'tracks', 'far', 'patches', 'occ', 'decks')}; n0 = {k: len(m.pt) for k, m in s.m.items()}; h = f(); s.clip = None; x0, z0, x1, z1 = box
        has = lambda x, z: x0 <= x < x1 and z0 <= z < z1; mid = lambda P: has(*np.asarray(P, float).reshape(-1, 3).mean(0)[[0, 2]])
        s.inst[L['inst']:] = [q for q in s.inst[L['inst']:] if has(q[1], q[3])]
        for k in ('bulbs', 'pts', 'lamps'): v = getattr(s, k); v[L[k]:] = [q for q in v[L[k]:] if (lambda p: has(p[0], p[2]))(q[0] if np.ndim(q[0]) else q)]
        s.emit[L['emit']:] = [q for q in s.emit[L['emit']:] if mid(q[0])]; bx = sbox(*box); s.solids[L['solids']:] = [q for q in s.solids[L['solids']:] if (Polygon(q).buffer(0) if len(q) > 3 else LineString(q)).intersects(bx)]
        s.occ[L['occ']:] = [q for q in s.occ[L['occ']:] if mid(q[0])]
        used = {id(p) for k, m in s.m.items() for p, _ in m.pt[n0.get(k, 0):] if not isinstance(p, str)}; s.patches[L['patches']:] = [p for p in s.patches[L['patches']:] if id(p) in used]; return h
    def poly(s, mat, pts, col, patch=None, *a, **k):
        if s.clip is not None:
            P = np.asarray(pts, float); x0, z0, x1, z1 = s.clip
            if P[:, 0].min() >= x1 or P[:, 0].max() < x0 or P[:, 2].min() >= z1 or P[:, 2].max() < z0: return
            if P[:, 0].min() < x0 or P[:, 0].max() > x1 or P[:, 2].min() < z0 or P[:, 2].max() > z1:
                uv = a[1] if len(a) > 1 else k.get('uv'); Q = P if uv is None else np.hstack([P, np.asarray(uv, float)])
                for i, lim, sg in ((0, x0, 1), (0, x1, -1), (2, z0, 1), (2, z1, -1)):
                    o = []; d = (Q[:, i] - lim) * sg
                    for j in range(len(Q)):
                        e = (j + 1) % len(Q)
                        if d[j] >= 0: o.append(Q[j])
                        if (d[j] >= 0) != (d[e] >= 0): o.append(Q[j] + (Q[e] - Q[j]) * d[j] / (d[j] - d[e]))
                    if len(o) < 3: return
                    Q = np.array(o)
                keep = [j for j in range(len(Q)) if np.linalg.norm(Q[j, :3] - Q[j - 1, :3]) > 1e-4]; Q = Q[keep]
                if len(Q) < 3: return
                if np.linalg.norm(np.cross(Q[1, :3] - Q[0, :3], Q[2, :3] - Q[0, :3])) < 1e-7: Q = np.roll(Q, 1, 0)
                pts = Q[:, :3]
                if uv is not None:
                    if len(a) > 1: a = (a[0], Q[:, 3:]) + tuple(a[2:])
                    else: k['uv'] = Q[:, 3:]
        World.poly(s, mat, pts, col, patch, *a, **k)
        if patch is None:
            P_ = np.asarray(pts, float); n = np.cross(P_[1] - P_[0], P_[2] - P_[0]); A = np.linalg.norm(n)
            if A > 1.3 and len(P_) < 7: s.far.append((P_, n / A, NIGHT and n[1] / A > .45 and (.74, .76, .80) or tuple(col)))
    def put(s, name, p, d, w=1., h=1., A=(1, 1, 1), a=0, B=(1, 1, 1), b=0, sh=0., n=.12): s.inst.append((name, float(p[0]), float(p[1]), float(p[2]), sh, float(d[0]), float(d[1]), w, h, *A, a, *B, b, n))
WARM = [(1, .60, .26), (1, .68, .34), (1, .52, .20), (1, .76, .46), (.95, .84, .66), (.75, .82, 1), (1, .45, .30), (1, .70, .42)]
def V(c, r, k=.06): f = 1 + r.uniform(-k, k); return tuple(min(1, max(.004, v * f * (1 + r.uniform(-.015, .015)))) for v in c)
CR1, CR2, CR3, WHT_, GRYD, GRYB, BUFF, PINK, BRND = (.60, .555, .44), (.66, .64, .565), (.55, .49, .375), (.70, .70, .67), (.30, .295, .28), (.33, .295, .25), (.47, .40, .29), (.56, .47, .41), (.215, .165, .125)
SLT, TBR, TRD, TGR = (.115, .117, .125), (.125, .085, .068), (.165, .078, .055), (.12, .12, .125)
UP, BKF, BRF = (.78, .78, .77), (.035, .035, .038), (.10, .055, .035)
DOORC = [(.80, .80, .78), (.80, .80, .78), (.80, .80, .78), (.055, .075, .13), (.20, .025, .03), (.045, .10, .065), (.03, .03, .033), (.17, .175, .185), (.17, .08, .035), (.10, .22, .24), (.80, .80, .78)]
LIVE = [0, 1, 0, 8, 2, 9, 4, 0, 8, 14, 1]; BED = [0, 4, 8, 3, 14, 5, 13, 1]; BATH = [10]; KIT_ = [11, 3, 5, 0]
XM = [6, 7, 12, 15, 7, 6]
def lum(p): return p
_fin = Frame.finish
HANG = []
def _finish(s, *a):
    _fin(s, *a); lo = getattr(s, 'lo', 0)
    if lo and s.W > .25:                                                        # where the ground falls away below a wall, carry it down
        n = max(2, int(s.W / 1.2)); g = [hgt.h1(*s.P(s.W * i / n, 0, .06)[[0, 2]]) + KH for i in range(n + 1)]; d = (s.P(0, 0)[1] - min(g)) / S
        if d > -.04: z = next((q for q in s.zones if q[1] <= .01 and q[3] > .02), None); HANG.append((s.P(s.W / 2, 0)[[0, 2]].tolist(), round(d, 2))); s.q(z[4] if z else s.mat, 0, -d - .35, s.W, .01, 0, z[5] if z else s.col, .8, dens=4)
    if isinstance(s.w, TW) and s.W * s.H > 6:
        u0, u1 = 0., s.W
        if s.w.clip is not None:                                               # only the stretch of wall that this tile holds
            a, b = s.P(0, 0), s.P(s.W, 0)
            for i, lo_, hi_ in ((0, s.w.clip[0], s.w.clip[2]), (2, s.w.clip[1], s.w.clip[3])):
                d = b[i] - a[i]
                if abs(d) < 1e-6: u1 = u1 if lo_ <= a[i] < hi_ else -1; continue
                t0, t1 = sorted(((lo_ - a[i]) / d * s.W, (hi_ - a[i]) / d * s.W)); u0, u1 = max(u0, t0), min(u1, t1)
        if u1 - u0 > .3: s.w.far.append((np.array([s.P(u0, 0), s.P(u1, 0), s.P(u1, s.H), s.P(u0, s.H)]), s.N, tuple(s.col)))
Frame.finish = _finish
class Ctx:
    def __init__(s, w, b): s.w, s.b, s.r = w, b, random.Random(b['id']); s.wall = None; s.splits = []; s.rn = random.Random(b['id'] * 7 + 11); s.xm = NIGHT and s.rn.random() < .62      # rn: choices only the night makes, so both looks get the same house
def window(c, F, u, v, w, h, kind='win2', use='live', frame=UP, wall=None):
    """u is the left edge, v above the frame's foot; metres"""
    if u < .12 or u + w > F.W - .12: return
    if not c.open(F, u + w / 2, v + h / 2): return
    if any(u < q[2] + .06 and u + w > q[0] - .06 and v < q[3] + .06 and v + h > q[1] - .06 for q in F.holes): return
    F.holes.append((u, v, u + w, v + h)); r = c.r; cell = r.choice({'live': LIVE, 'bed': BED, 'bath': BATH, 'kit': KIT_, 'stair': [10, 13]}[use]); lv = 0; pal = r.randrange(5)
    if NIGHT and use == 'live' and c.rn.random() < (.34 if c.xm else .12): cell = c.rn.choice(XM)
    if NIGHT:
        r = c.rn; on = r.random() < {'live': .72, 'bed': .30, 'bath': .22, 'kit': .5, 'stair': .9}[use]
        if on: lv = r.randrange(6, 15); pal = r.choice([0, 0, 1, 1, 2, 3, 3, 4, 4, 5, 6, 7])
        if cell in XM: lv = max(lv, 5)
    p = F.P(u + w / 2, v, 0); c.w.put(kind, p, F.U[[0, 2]], w * S, h * S, frame, cell / 255, wall or F.col, (pal * 16 + lv) / 255, n=.10)
    if lv: k = lv / 15 * .55 * (.35 if use in ('bath', 'stair') else .55 if cell in (4, 14) else 1); q = [F.P(u, v, -.08), F.P(u + w, v, -.08), F.P(u + w, v + h, -.08), F.P(u, v + h, -.08)]; c.w.emit.append((np.array(q), F.N, tuple(k * x for x in WARM[pal])))
def door(c, F, u, v, w=.95, h=2.08, col=None, cell=None, step=True, wall=None, light=True):
    if not c.open(F, u + w / 2, v + 1): return False
    F.holes.append((u, v, u + w, v + h)); r = c.r; col = col or r.choice(DOORC); cell = r.randrange(6) if cell is None else cell; p = F.P(u + w / 2, v, 0); c.w.put('door' if step else 'gar', p, F.U[[0, 2]], w * S, h * S, col, cell / 255, wall or F.col, 0, n=.12); c.doors.append((F.P(u + w / 2, 0, 0)[[0, 2]], F.N[[0, 2]].copy(), step))
    if step and light and NIGHT and c.rn.random() < .55: q = F.P(u - .22 if u > .5 else u + w + .22, v + 1.75, 0); c.w.put('light', q, F.U[[0, 2]], S, S); c.w.pts.append((q + F.N * .13 * S, (1, .72, .40), .30))
    if step and NIGHT and c.xm and c.rn.random() < .6: c.w.put('wreath', F.P(u + w / 2, v + 1.52, -.05), F.U[[0, 2]], S, S)
    return True
def canopy(c, F, u, v, w, d=.75, col=TBR, posts=False, mat='tile'):
    P, W = F.P, c.w; a, b = u - w / 2, u + w / 2; W.poly(mat, [P(a, v, d), P(b, v, d), P(b, v + .38, 0), P(a, v + .38, 0)], col, dirt=.4, dens=8); W.poly('trim', [P(a, v - .12, d), P(b, v - .12, d), P(b, v, d), P(a, v, d)], UP, dens=8); W.poly('trim', [P(a, v - .12, 0), P(b, v - .12, 0), P(b, v - .12, d), P(a, v - .12, d)], (.6, .6, .59), dens=6)
    for x, s in ((a, -1), (b, 1)): t = [P(x, v - .12, 0), P(x, v - .12, d), P(x, v, d), P(x, v + .38, 0)]; W.poly('trim', t if s < 0 else t[::-1], UP, dens=6)
    if posts: [W.cyl('trim', P(x, -.1, d - .1), P(x, v - .1, d - .1), .05 * S, .05 * S, UP, 6) for x in (a + .1, b - .1)]
def porch(c, F, u, v, w=1.9, d=1.35, mat='brick', col=BRND, roofc=TBR, flat=False):
    """a small built-out porch with its own door"""
    if not c.open(F, u, v + 1, d + .3) or u - w / 2 < .05 or u + w / 2 > F.W - .05: return False
    a, b = u - w / 2, u + w / 2; h = 2.35; W = c.w; base = F.P(0, 0, 0)[1]; f = Frame(W, F.P(a, 0, d)[[0, 2]], F.P(b, 0, d)[[0, 2]], base, v + h, mat, col, .4, 9); l = Frame(W, F.P(a, 0, 0)[[0, 2]], F.P(a, 0, d)[[0, 2]], base, v + h, mat, col, .4, 8); q = Frame(W, F.P(b, 0, d)[[0, 2]], F.P(b, 0, 0)[[0, 2]], base, v + h, mat, col, .4, 8)
    door(c, f, w / 2 - .48, v); [window(c, z, .3, v + .9, d - .6, 1.05, 'winp', 'bath') for z in (l, q)]; [z.finish() for z in (f, l, q)]
    P = f.P
    if flat: W.poly('trim', [P(-.12, v + h, .12), P(w + .12, v + h, .12), P(w + .12, v + h + .16, .12), P(-.12, v + h + .16, .12)], UP); [W.poly('trim', t, UP) for t in ([P(-.12, v + h, -d), P(-.12, v + h, .12), P(-.12, v + h + .16, .12), P(-.12, v + h + .16, -d)], [P(w + .12, v + h, .12), P(w + .12, v + h, -d), P(w + .12, v + h + .16, -d), P(w + .12, v + h + .16, .12)])]; W.poly('felt', [P(-.12, v + h + .16, .12), P(w + .12, v + h + .16, .12), P(w + .12, v + h + .16, -d), P(-.12, v + h + .16, -d)], (.08, .08, .08), dens=5)
    else:
        rise = w * .36; W.poly(mat, [P(0, v + h, 0), P(w, v + h, 0), P(w / 2, v + h + rise, 0)], col, dens=9, off=f.off)
        for s in (0, 1): t = [P(-.15 if not s else w / 2, v + h - .1 if not s else v + h + rise, .15), P(w / 2 if not s else w + .15, v + h + rise if not s else v + h - .1, .15), P(w / 2 if not s else w + .15, v + h + rise if not s else v + h - .1, -d), P(-.15 if not s else w / 2, v + h - .1 if not s else v + h + rise, -d)]; W.poly('tile', t, roofc, dirt=.4, dens=8); W.poly('trim', [t[0] - Y * .13 * S, t[1] - Y * .13 * S, t[1] + Y * .02 * S, t[0] + Y * .02 * S], UP, dens=6)
    c.w.solids.append([list(map(float, P(x, 0, z)[[0, 2]])) for x, z in ((0, 0), (w, 0), (w, -d), (0, -d))]); return True
def pipe(c, F, u, v0, v1, col=(.03, .03, .033)):
    if c.open(F, u, 1.5): c.w.cyl('trim', F.P(u, v0 - .6, .075), F.P(u, v1, .075), .038 * S, .038 * S, col, 5, dirt=.3)
def gutter(c, F, u0, u1, v, d, col=(.03, .03, .033)): F.box('trim', u0, u1, v - .02, v + .085, d - .02, d + .10, col, .3, 'flru', dens=6); F.box('trim', u0, u1, v - .17, v + .02, d - .05, d - .02, UP, .4, 'f', dens=6); F.box('trim', u0, u1, v - .17, v - .15, 0, d - .05, UP, .4, 'u', dens=5)
def chimney(c, F, u, m, y0, h, l=1.15, w=.62, mat='harl', col=CR1, pots=2, cap_=True, along=True):
    """F gives directions; u along it, m metres behind its face; y0..y0+h above the frame's foot"""
    k = dict(dirt=.8, dens=6); a, b = (l / 2, w / 2) if along else (w / 2, l / 2); F.box(mat, u - a, u + a, y0, y0 + h, m - b, m + b, col, .8, 'flr', dens=6); P = F.P; c.w.poly(mat, [P(u + a, y0, m - b), P(u - a, y0, m - b), P(u - a, y0 + h, m - b), P(u + a, y0 + h, m - b)], col, **k); q = tuple(x * .72 for x in col); F.box('plain', u - a - .06, u + a + .06, y0 + h, y0 + h + .13, m - b - .06, m + b + .06, q, .8, 'flrt', dens=6); c.w.poly('plain', [P(u + a + .06, y0 + h, m - b - .06), P(u - a - .06, y0 + h, m - b - .06), P(u - a - .06, y0 + h + .13, m - b - .06), P(u + a + .06, y0 + h + .13, m - b - .06)], q, **k)
    for i in range(pots): t = (i + .5) / pots - .5; p = P(u + (t * l * .86 if along else 0), y0 + h + .12, m + (0 if along else t * l * .86)); c.w.put('pot' if c.r.random() < .72 else 'cowl', p, F.U[[0, 2]], S, S)
def roof(c, F, dep, e, rise, over=.32, end=.12, mat='tile', col=TBR, hip=(0, 0), top=None, fasc=True, vcol=UP, breaks=()):
    """pitched roof over frame F, ridge along it. hip = how far the ridge stops short at each end (0 = gable)"""
    if mat in ('tile', 'slate') and c.b.get('rc') and isinstance(col, tuple) and not c.b['kind'].startswith('sp_'): col = tuple(c.b['rc'])      # its own colour, as seen from the air
    W, P = c.w, F.P; a, b = -end if not hip[0] else -over, F.W + (end if not hip[1] else over); m = -dep / 2; sl = rise / (dep / 2); lo = e - over * sl; k0, k1 = hip; k = dict(dirt=.5, dens=6); r0 = a if not k0 else k0; r1 = b if not k1 else F.W - k1; hy = e + rise
    if breaks:
        dn = .35; q = (over + dn) / (over - m); ye = e + dn * sl; xa, xb = a + (r0 - a) * q, b + (r1 - b) * q; W.poly(mat, [P(xa, ye, -dn), P(xb, ye, -dn), P(r1, hy, m), P(r0, hy, m)], col, **k); g = [None] + sorted(breaks) + [None]
        for z0, z1 in zip(g, g[1:]): u0, u1, v0, v1 = (a if z0 is None else z0[1]), (b if z1 is None else z1[0]), (xa if z0 is None else z0[1]), (xb if z1 is None else z1[0]); W.poly(mat, [P(u0, lo, over), P(u1, lo, over), P(v1, ye, -dn), P(v0, ye, -dn)], col, **k)
    else: W.poly(mat, [P(a, lo, over), P(b, lo, over), P(r1, hy, m), P(r0, hy, m)], col, **k)
    W.poly(mat, [P(b, lo, -dep - over), P(a, lo, -dep - over), P(r0, hy, m), P(r1, hy, m)], col, **k)
    if k1: W.poly(mat, [P(b, lo, over), P(b, lo, -dep - over), P(r1, hy, m)], col, **k)
    if k0: W.poly(mat, [P(a, lo, -dep - over), P(a, lo, over), P(r0, hy, m)], col, **k)
    F.box('plain', r0, r1, hy - .06, hy + .07, m - .10, m + .10, tuple(x * .85 for x in col), .5, 'flrt', dens=4); c.w.poly('plain', [P(r1, hy - .06, m - .10), P(r0, hy - .06, m - .10), P(r0, hy + .07, m - .10), P(r1, hy + .07, m - .10)], tuple(x * .85 for x in col), dens=4)
    for x, kk, s in ((a, k0, -1), (b, k1, 1)):
        if kk: continue
        for z0, z1 in ((over, m), (m, -dep - over)):
            v0, v1 = (lo, hy) if z0 == over else (hy, lo); t = [P(x, v0 - .17, z0), P(x, v1 - .17, z1), P(x, v1 + .03, z1), P(x, v0 + .03, z0)]; W.poly('trim', t if s > 0 else t[::-1], vcol, dirt=.3, dens=5, two=True); wx = x - s * (end + .01); t = [P(wx, v0 - .15, z0), P(x, v0 - .15, z0), P(x, v1 - .15, z1), P(wx, v1 - .15, z1)]; n_ = np.cross(t[1] - t[0], t[2] - t[0]); W.poly('trim', t if n_[1] < 0 else t[::-1], vcol, dirt=.4, dens=4)
    if fasc:
        g = [None] + sorted(breaks) + [None]; [gutter(c, F, a if z0 is None else z0[1], b if z1 is None else z1[0], lo + .0, over) for z0, z1 in zip(g, g[1:])] 
    return lo
def back_gutter(c, B, u0, u1, v, over): gutter(c, B, u0, u1, v, over)
def gable(c, F, rise, mat=None, col=None): c.w.poly(mat or F.mat, [F.P(0, F.H, 0), F.P(F.W, F.H, 0), F.P(F.W / 2, F.H + rise, 0)], col or F.col, dirt=F.dirt, dens=7, off=F.off)
def pieces(b):
    """the footprint as a few rectangles in its own axes: s runs left to right seen from the street, t out towards it"""
    d = b['d']; U = np.array([d[1], -d[0]]); q = (np.array(b['poly'].exterior.coords)[:-1] - b['cen']); s, t = q @ U / S, q @ d / S
    def snap(v):
        o = []; 
        for x in sorted(v):
            if not o or x - o[-1][-1] > .45: o.append([x])
            else: o[-1].append(x)
        return [float(np.mean(g)) for g in o]
    if b['fill'] > .93 or len(q) == 4: R = [(s.min(), s.max(), t.min(), t.max())] if b['fill'] > .97 else [(np.percentile(s, 8), np.percentile(s, 92), np.percentile(t, 8), np.percentile(t, 92))]; R = [(s.min(), s.max(), t.min(), t.max())]; return U, R
    pg = Polygon(np.stack([s, t], 1)).buffer(0); A, B = snap(s), snap(t); g = np.array([[pg.contains(Point((a + c) / 2, (e + f) / 2)) for a, c in zip(A, A[1:])] for e, f in zip(B, B[1:])]) if len(A) > 1 and len(B) > 1 else np.zeros((0, 0), bool); R = []
    for _ in range(6):
        best = None
        for i in range(g.shape[0]):
            for j in range(g.shape[1]):
                if not g[i, j]: continue
                w = g.shape[1]
                for i2 in range(i, g.shape[0]):
                    k = j
                    while k < w and g[i2, k]: k += 1
                    w = k
                    if w <= j: break
                    a = (A[w] - A[j]) * (B[i2 + 1] - B[i])
                    if best is None or a > best[0]: best = (a, i, i2 + 1, j, w)
        if best is None or best[0] < 5: break
        _, i, i2, j, j2 = best; R.append((A[j], A[j2], B[i], B[i2])); g[i:i2, j:j2] = False
    return U, R or [(s.min(), s.max(), t.min(), t.max())]
BT = STRtree([b['poly'] for b in bld.BLD])
class House(Ctx):
    def __init__(s, w, b):
        Ctx.__init__(s, w, b); s.doors = []; s.U, s.R = pieces(b); s.me = b['poly'].buffer(-.06); near = [bld.BLD[i] for i in BT.query(b['poly'].buffer(2.2))]; s.nb = unary_union([q['poly'] for q in near if q is not b]) if len(near) > 1 else Polygon(); s.yb = min(q[2] for q in b['seg'])
    def pt(s, a, t): return s.b['cen'] + s.U * a * S + s.b['d'] * t * S
    def open(s, F, u, v, d=.45): p = Point(*F.P(u, 0, d)[[0, 2]]); return not s.me.contains(p) and not s.nb.contains(p)
    def level(s, a, t):
        if len(s.b['seg']) == 1: return s.b['seg'][0][2]
        k = (s.pt(a, t) - s.b['cen']) @ s.b['u']; return min(s.b['seg'], key=lambda q: 0 if q[0] <= k <= q[1] else min(abs(k - q[0]), abs(k - q[1])))[2]
    def cuts(s, a0, a1, t0, t1):
        """split a rectangle where the ground pad steps"""
        if len(s.b['seg']) == 1: return [(a0, a1, t0, t1)]
        k = s.b['u'] @ s.U
        if abs(k) < .7: return [(a0, a1, t0, t1)]
        e = sorted([a0, a1] + [q[1] / S * np.sign(k) for q in s.b['seg'][:-1] if a0 + 1 < q[1] / S * np.sign(k) < a1 - 1]); return [(x, y, t0, t1) for x, y in zip(e, e[1:])]
    def box4(s, a0, a1, t0, t1, h, mat, col, dirt=.45, dens=(9, 6, 6, 6), y=None):
        lo = 1.1; y = s.level((a0 + a1) / 2, (t0 + t1) / 2) if y is None else y; p = [s.pt(a0, t1), s.pt(a1, t1), s.pt(a1, t0), s.pt(a0, t0)]; f = []
        for i in range(4): F = Frame(s.w, p[i], p[(i + 1) % 4], y + KH - lo * S, h + lo, mat, col, dirt, dens[i]); F.lo = lo; f.append(F)
        return f, y, lo
SPEC = {}
def split(n0, w): return max(1, int(round(n0 / w)))
def dwelling(w, b):
    c = House(w, b); r = c.r; k = b['kind']; fn = k_est if b.get('dl') else globals().get('k_' + k) or globals().get('k_villa'); main = True
    for i, R in enumerate(c.R):
        a0, a1, t0, t1 = R
        if i and (a1 - a0) * (t1 - t0) < 14 and k != 'point4': lean(c, *R); continue
        for q in c.cuts(*R): fn(c, *q, main and i == 0)
    getattr(c, 'nosolid', 0) or w.solids.append([[float(x), float(z)] for x, z in list(b['poly'].simplify(.05).exterior.coords)[:-1]]); return c
def lean(c, a0, a1, t0, t1):
    """a small flat-roofed or single-storey outshot"""
    f, y, lo = c.box4(a0, a1, t0, t1, 2.5, 'dash', c.wall or WHT_); F = f[0] if t1 > 0 else f[2]
    if F.W > 1.6: window(c, F, F.W / 2 - .5, lo + 1.05, 1.0, 1.05, 'win1', 'kit') if c.r.random() < .6 else door(c, F, F.W / 2 - .45, lo + .12)
    for q in f:                                                             # no sealed boxes: a window in every long side that shows
        if q is not F and q.W > 2.6 and c.open(q, q.W / 2, 1.5): [window(c, q, q.W * x - .55, lo + 1.0, 1.1, 1.1, 'win2', 'kit') for x in ((.5,) if q.W < 5.5 else (.27, .73))]
        elif q is F and q.W > 5: window(c, q, q.W * .82 - .5, lo + 1.05, 1.0, 1.05, 'win1', 'kit')
    for q in f: q.finish()
    P = f[0].P; d = -(t1 - t0); W_ = f[0].W; v = lo + 2.5; c.w.poly('felt', [P(-.1, v + .02, .1), P(W_ + .1, v + .02, .1), P(W_ + .1, v + .02, d - .1), P(-.1, v + .02, d - .1)], (.07, .07, .07), dens=5)
    for q in f: q.box('trim', -.1, q.W + .1, v - .12, v + .06, 0, .1, UP, .3, 'fu', dens=5)
def bands(F, lo, h, mat, col): F.zone(0, 0, F.W, lo + h, mat, col)
def dish(c, q, v0):
    for _ in range(8):
        x, v = q.W * c.r.uniform(.10, .90), v0 + c.r.uniform(-.25, .25)
        if c.open(q, x, v) and not any(h[0] - .55 < x < h[2] + .55 and h[1] - .5 < v < h[3] + .5 for h in q.holes): c.w.put('dish', q.P(x, v, 0), q.U[[0, 2]], S, S); return
def eaves_lights(c, F, u0, u1, v, d, rake=None):
    """a string of bulbs along an edge"""
    r = c.rn; style = r.choice(['warm', 'warm', 'ice', 'multi', 'cool']); n = int((u1 - u0) / (.16 if style == 'ice' else .24)); W = c.w
    for i in range(n):
        u = u0 + (u1 - u0) * (i + .5) / n; dv = -.05 - .05 * abs(math.sin(i * .9))
        if style == 'ice':
            for j in range([2, 4, 1, 5, 3, 2, 4][i % 7]): W.bulbs.append((*F.P(u, v - .08 - j * .11, d + .10), 1, .8, r.random()))
        else: W.bulbs.append((*F.P(u, v + dv, d + .12), {'warm': 0, 'cool': 1}.get(style, 2 + i % 4), 1., r.random()))
    col = {'warm': (1, .68, .34), 'cool': (.70, .82, 1), 'ice': (.55, .72, 1), 'multi': (.95, .55, .45)}[style]; m = max(1, int((u1 - u0) / 2.2)); [W.pts.append((F.P(u0 + (u1 - u0) * (i + .5) / m, v - .15, d + .22), col, .20 * (u1 - u0) / m / 2.2 * (1.5 if style == 'ice' else 1))) for i in range(m)]
def two_storey(c, a0, a1, t0, t1, first, *, mat, col, unit, eaves=5.15, rise=None, pitch=.62, roofmat='tile', roofc=TBR, hip=False, front='std', low=None, frame=UP, chim='party', chmat='brick', chcol=BRND, dens=(9, 6, 6, 6), over=.32, base=(.22, .21, .20), gab=None, panels=None, porchp=.35, sidegable=True, wfront=2.1, wtype=('win4', 'win2'), canopyp=.4, fgab=()):
    W = c.w; r = c.r; L, D_ = a1 - a0, t1 - t0; f, y, lo = c.box4(a0, a1, t0, t1, eaves, mat, col, dens=dens); F, Rr, B, Lf = f; n = split(L, unit); w = L / n; c.wall = col; ridge_t = (D_ > L * 1.12 and n == 1 and not c.party(a0, a1, t0, t1)) if gab is None else gab
    if low:
        for q in f: q.zone(0, 0, q.W, lo + low[2], low[0], low[1])
    for i in range(n if panels is not None else 0): z = w * .40; F.zone(i * w + (w - z if i % 2 == 0 and n > 1 or n == 1 else 0), 0, i * w + (w if i % 2 == 0 and n > 1 or n == 1 else z), lo + (eaves if ridge_t else 2.62), 'brick', panels)
    for q in f: q.zone(0, 0, q.W, lo + .16, 'plain', base)
    g, up = lo + .12, lo + 2.62; c.splits += [(a0 + i * w, a0 + (i + 1) * w) for i in range(n)]
    for i in range(n):
        u = i * w; flip = (i % 2 == 1) if n > 1 else r.random() < .5; X = lambda x, ww: u + (w - x - ww if flip else x); wl = min(wfront, w * .40); lw = low[1] if low else col
        if front != 'side':
            du = X(.55, .95); used = False
            if first and r.random() < porchp and w > 5: used = porch(c, F, du + .48, g, 1.9, 1.3, *((('brick', chcol if chmat == 'brick' else BRND)) if r.random() < .6 else (mat, col)), roofc, r.random() < .35)
            if not used and door(c, F, du, g, col=None, wall=lw) and r.random() < canopyp: canopy(c, F, du + .48, g + 2.32, 1.5, .7, roofc)
            window(c, F, X(w - wl - .7, wl), g + .75, wl, 1.32, wtype[0], 'live', frame, lw)
            if w > 7.4: window(c, F, X(2.3, 1.15), g + .85, 1.15, 1.2, wtype[1], 'live', frame, lw)
        else: [window(c, F, X(x, ww), g + .75, ww, 1.32, wtype[0], 'live', frame, lw) for x, ww in ((w * .5 - wl / 2, wl),)]
        ub = [(.75, 1.2), (w - 1.75 - .35, 1.6)] if w > 5 else [(w / 2 - .8, 1.6)]
        for x, ww in ub: window(c, F, X(x, ww), up + .72, ww, 1.22, wtype[1], 'bed', frame)
        v = lambda x, ww: L - (u + x + ww)                                  # the back, seen from behind
        door(c, B, v(.6, .9), g, .9, light=False, wall=lw); window(c, B, v(1.9, 1.3), g + .95, 1.3, 1.1, 'win2', 'kit', frame, lw); window(c, B, v(w - 2.2, 1.5), g + .75, 1.5, 1.3, 'win2', 'live', frame, lw); window(c, B, v(.8, .65), up + .95, .65, .95, 'win1', 'bath', frame); window(c, B, v(w - 2.2, 1.5), up + .72, 1.5, 1.2, 'win2', 'bed', frame)
        if i and not first: pass
    for q in (Rr, Lf):
        if front == 'side': door(c, q, q.W * .42, g, col=None, wall=low[1] if low else col); window(c, q, q.W * .16, up + .9, .7, 1.0, 'win1', 'bath', frame)
        elif r.random() < .58: window(c, q, q.W * (.5 if r.random() < .5 else .3), up + .8, .7, 1.05, 'win1', 'bath', frame)
        elif r.random() < .6: window(c, q, q.W * .4, g + .95, .8, 1.05, 'win1', 'kit', frame, low[1] if low else col)
        if front != 'side' and q.W > 6 and r.random() < .5: window(c, q, q.W * r.choice([.24, .70]), g + .95, .75, 1.05, 'win1', 'kit', frame, low[1] if low else col)
        if front != 'side' and q.W > 4 and c.open(q, q.W / 2, 2): r.random() < .7 and c.w.put('metre', q.P(q.W * r.choice([.12, .85]), lo + .55, 0), q.U[[0, 2]], S, S); r.random() < .5 and pipe(c, q, q.W * r.choice([.62, .74]), lo, e_ := lo + eaves + .9 * r.random())
    for q in f: q.finish()
    e = lo + eaves; vc = r.choice([UP, UP, BKF, BRF]) if not hip else UP
    if ridge_t: rs = (L / 2) * pitch; [gable(c, q, rs) for q in (F, B)]; l0 = roof(c, Lf, L, e, rs, over, .25, roofmat, roofc, vcol=vc); gutter(c, Rr, -.25, Rr.W + .25, l0, over); chimney(c, Lf, D_ * .5, -L / 2, e + rs - .5, 1.3, mat=chmat, col=chcol, along=True) if chim and r.random() < .7 else None; EL = [(F, None)]
    else:
        rs = rise or (D_ / 2) * pitch; ends = [bool(hip) and c.open(q, q.W / 2, 3) for q in (Lf, Rr)]; hp = tuple(D_ / 2 * .92 if z else 0 for z in ends); hp = hp if sum(hp) < L - .8 else tuple(z * (L - 1) / max(sum(hp), .1) for z in hp); [gable(c, q, rs) for q, z in ((Lf, ends[0]), (Rr, ends[1])) if not z]; l0 = roof(c, F, D_, e, rs, over, .14 if n < 2 or 1 else .05, roofmat, roofc, hp, vcol=vc, breaks=[(u - g_ / 2 - .12, u + g_ / 2 + .12) for u, g_ in fgab]); gutter(c, B, -.1 if not ends[1] else -over, L + (.1 if not ends[0] else over), l0, over)
        if ends[0]: gutter(c, Lf, -over, Lf.W + over, l0, over)
        if ends[1]: gutter(c, Rr, -over, Rr.W + over, l0, over)
        if chim:
            xs = [i * w for i in range(1, n)] if chim == 'party' and n > 1 else [w * .5] if chim != 'ends' else [max(hp[0], .7), L - max(hp[1], .7)]
            for x in xs: chimney(c, F, x, -D_ / 2, e + rs - .55, 1.55 if hip else 1.25, 1.5 if n > 1 else 1.0, .65, chmat, chcol, 4 if n > 1 else 2, along=False)
        if r.random() < .5 and not hip: c.w.put('aerial', F.P(r.uniform(.3, .7) * L, e + rs, -D_ / 2), F.U[[0, 2]], S, S)
    pipe(c, F, .22, lo, e - .25); pipe(c, B, .3, lo, e - .25)
    if r.random() < .45: dish(c, r.choice([F, Rr, Lf]), lo + eaves - .9)
    if c.xm and c.rn.random() < .72 and c.open(F, L / 2, 4): eaves_lights(c, F, .1, L - .1 if not fgab else fgab[0][0] - fgab[0][1] / 2 - .2, l0 if not ridge_t else lo + 2.5, over if not ridge_t else .02)
    return f, lo, e, rs
def party(c, a0, a1, t0, t1):
    m = (t0 + t1) / 2; return any(c.nb.contains(Point(*c.pt(x, m))) for x in (a0 - .5, a1 + .5))
House.party = party
SPL = Ctx
def pick(b, l): return random.Random(b['street'] + str(int(b['cen'][0]) // 90)).choice(l)
def k_c30(c, a0, a1, t0, t1, m):
    b = c.b; r = c.r; base = pick(b, [CR1, CR2, CR2, CR3]); col = b.get('v7') or V(base, r, .05); L = a1 - a0; fg = [(u, 3.9) for u in ((2.7, L - 2.7) if L > 15 else (L / 2,))] if L > 13 and r.random() < .55 else []; f, lo, e, rs = two_storey(c, a0, a1, t0, t1, m, mat='dash', col=col, unit=7.4 if L > 13 else 6.6, eaves=5.3, pitch=.78, roofmat='slate', roofc=V(SLT, r, .1), hip=True, chmat='harl', chcol=V((.40, .36, .30), r), wfront=1.75, wtype=('win3', 'win2'), porchp=.10, canopyp=.55, base=(.28, .27, .25), fgab=fg)
    F = f[0]; W = c.w; P = F.P; sl = rs / ((t1 - t0) / 2)
    for u, w in fg:                                                         # the wall carries on up into a front gable
        h = w / 2 * .86; o_ = w / 2 + .12; fr = .24; ap = e + h + .10; ev = ap - o_ * .86; W.poly('dash', [P(u - w / 2, e, .0), P(u + w / 2, e, .0), P(u, e + h, .0)], col, dirt=.4, dens=9, off=F.off)
        for s in (-1, 1):
            zb, zt = min(-.02, -(ev - e) / sl - .12), -(ap - e) / sl - .15; t = [P(u + s * o_, ev, fr), P(u + s * o_, ev, zb), P(u, ap, zt), P(u, ap, fr)]; W.poly('slate', t if s > 0 else t[::-1], SLT, dirt=.4, dens=7)
            q = [P(u + s * o_, ev - .15, fr + .01), P(u, ap - .15, fr + .01), P(u, ap + .03, fr + .01), P(u + s * o_, ev + .03, fr + .01)]; W.poly('trim', q if s < 0 else q[::-1], UP, dens=6)
            q = [P(u + s * o_, ev - .14, fr), P(u + s * o_, ev - .14, 0), P(u, ap - .14, 0), P(u, ap - .14, fr)]; n_ = np.cross(q[1] - q[0], q[2] - q[0]); W.poly('trim', q if n_[1] < 0 else q[::-1], UP, dirt=.3, dens=5)
            x0, x1 = sorted((u + s * o_, u + s * (o_ - .20))); F.box('trim', x0, x1, ev - .17, ev + .01, 0, fr + .01, UP, .3, 'flru', dens=5)
def k_terr60(c, a0, a1, t0, t1, m):
    b = c.b; r = c.r; f = b['cen'][0] > 540; base = pick(b, [PINK, BUFF, (.40, .37, .33), (.56, .52, .45), GRYD, (.62, .55, .50)] if f else [GRYD, GRYB, (.36, .34, .31)]); rc = pick(b, [TBR, TBR, TRD, (.17, .10, .075)]); L = a1 - a0
    if b['street'] == 'Langfaulds Crescent': base = r.choice([(.66, .58, .54), (.68, .65, .58)])
    two_storey(c, a0, a1, t0, t1, m, mat='dash', col=V(base, r, .04), unit=6.2 if L > 8 else max(5, L), eaves=5.05, pitch=.60, roofc=V(rc, r, .08), chmat=pick(b, ['brick', 'harl', 'brick']), chcol=V(pick(b, [BRND, (.30, .15, .10)]), r), wfront=2.0, porchp=.22, canopyp=.5, wtype=('win4', 'win3'), low=('brick', (.33, .16, .10), .55) if pick(b, [0, 0, 1]) else None)
def k_semi70(c, a0, a1, t0, t1, m):
    b = c.b; r = c.r; base = pick(b, [WHT_, (.50, .46, .40), (.42, .37, .31), (.60, .58, .53)]); L, D_ = a1 - a0, t1 - t0; rc = V(pick(b, [TBR, TBR, TGR, (.15, .10, .08)]), r, .1); col = V(base if r.random() < .75 else WHT_, r, .05); bk = V(r.choice([(.30, .15, .10), (.36, .20, .13), (.25, .16, .12)]), r)
    fg = L < 10.5 and r.random() < .62 and not c.party(a0, a1, t0, t1)
    two_storey(c, a0, a1, t0, t1, m, mat='dash', col=col, unit=6.3 if L > 10.5 else L, eaves=4.95, pitch=.50 if not fg else .56, roofc=rc, chmat='brick', chcol=bk, chim='party' if L > 10.5 else 'one' if r.random() < .55 else None, wfront=2.5, wtype=('win4', 'win2'), low=('brick', bk, 2.35) if r.random() < .30 else ('brick', bk, .6) if r.random() < .4 else None, porchp=.30, canopyp=.35, gab=fg or None, frame=UP if r.random() < .85 else BRF)
def k_brick90(c, a0, a1, t0, t1, m):
    b = c.b; r = c.r; bk = V(pick(b, [(.42, .23, .13), (.45, .30, .185), (.36, .17, .105), (.48, .345, .22)]), r, .04); L = a1 - a0; hv = pick(b, [0, 0, 1]); two_storey(c, a0, a1, t0, t1, m, mat='brick', col=bk, unit=5.4 if L > 10 else L, eaves=4.9, pitch=.66, roofc=V(pick(b, [TBR, (.14, .10, .085), TGR]), r, .06), chim=None, wfront=1.9, wtype=('win3', 'win2'), porchp=.45, canopyp=.75, gab=(True if L < 8.5 and r.random() < .5 and not c.party(a0, a1, t0, t1) else None), frame=UP if r.random() < .7 else BRF)
def one_storey(c, a0, a1, t0, t1, m, *, mat, col, roofmat, roofc, hip, pitch, bay=0, dorm=0, frame=UP, low=None, chmat='brick', chcol=BRND, unit=11):
    W = c.w; r = c.r; L, D_ = a1 - a0, t1 - t0; f, y, lo = c.box4(a0, a1, t0, t1, 2.75, mat, col); F, Rr, B, Lf = f; c.wall = col; g = lo + .18; n = split(L, unit); w = L / n; c.splits += [(a0 + i * w, a0 + (i + 1) * w) for i in range(n)]
    if low: [q.zone(0, 0, q.W, lo + low[2], low[0], low[1]) for q in f]
    for q in f: q.zone(0, 0, q.W, lo + .2, 'plain', (.2, .19, .18))
    lc = low[1] if low else col
    for i in range(n):
        u = i * w; fl = i % 2; X = lambda x, ww: u + (w - x - ww if fl else x); mid = w * .5 if n == 1 else .6; ok = False
        if m and r.random() < .30: ok = porch(c, F, X(mid - .48, .95) + .48, g, 1.9, 1.2, *(('brick', chcol or BRND) if low else (mat, col)), roofc)
        if not ok: door(c, F, X(mid - .48, .95), g, wall=lc) and r.random() < .5 and canopy(c, F, X(mid - .48, .95) + .48, g + 2.3, 1.5, .7, roofc)
        for x in ([w * .22, w * .79] if n == 1 else [w * .62]):
            ww = min(2.3, w * .26 if n == 1 else w * .4)
            if bay and c.open(F, X(x - .5, 1) + .5, 1, 1.4): bayw(c, F, X(x - 1.15, 2.3), g + .02, 2.3, .75, mat, col, roofmat, roofc, low)
            else: window(c, F, X(x - ww / 2, ww), g + .72, ww, 1.35, 'win4' if ww > 1.7 else 'win2', 'live', frame, lc)
        v = lambda x, ww: L - (u + x + ww); door(c, B, v(w * .6, .9), g, .9, light=False, wall=lc); [window(c, B, v(w * q - .7, 1.4), g + .85, 1.4, 1.2, 'win2', z, frame, lc) for q, z in ((.2, 'bed'), (.42, 'kit'), (.84, 'live'))]
    for q in (Rr, Lf): [window(c, q, q.W * x - .5, g + .85, 1.0, 1.15, 'win1', z, frame, lc) for x, z in ((.3, 'bed'), (.7, 'bath')) if r.random() < .6]
    e = lo + 2.75; rs = D_ / 2 * pitch; ends = [bool(hip) and c.open(q, q.W / 2, 2) for q in (Lf, Rr)]; hp = tuple(D_ / 2 if z else 0 for z in ends)
    if sum(hp) > L - .4: hp = tuple(z * (L - .5) / sum(hp) for z in hp)
    if not hip and dorm and rs > 2.0:
        for q in (Lf, Rr): c.open(q, q.W / 2, 3) and gwin(c, q, q.W / 2, e + .25, frame)
    for q in f: q.finish()
    [gable(c, q, rs) for q, z in ((Lf, ends[0]), (Rr, ends[1])) if not z]; over = .38; l0 = roof(c, F, D_, e, rs, over, .18, roofmat, roofc, hp); gutter(c, B, -.2, L + .2, l0, over); [gutter(c, q, -over, q.W + over, l0, over) for q, z in ((Lf, ends[0]), (Rr, ends[1])) if z]
    if dorm and rs > 2.0:
        for x in ([L * .27, L * .73] if L > 9 else [L / 2]): r.random() < .8 and dormer(c, F, x, e, rs, D_, roofc, 2.2 if r.random() < .5 else 1.6)
    if chcol: chimney(c, F, max(hp[0], .6) if r.random() < .5 else L - max(hp[1], .6), -D_ / 2, e + rs - .6, 1.35, 1.0, .6, chmat, chcol, 2, along=False)
    if r.random() < .5: c.w.put('aerial', F.P(L * .5, e + rs, -D_ / 2), F.U[[0, 2]], S, S)
    pipe(c, F, .2, lo, e - .25)
    if c.xm and c.rn.random() < .72: eaves_lights(c, F, .1, L - .1, l0, over)
    return f, lo, e, rs
def gwin(c, F, u, v, frame): p = F.P(u, v, .015); c.w.put('winf', p, F.U[[0, 2]], 1.1 * S, 1.2 * S, frame, c.r.choice(BED) / 255, F.col, ((c.rn.randrange(4) * 16 + c.rn.randrange(7, 14)) / 255) if NIGHT and c.rn.random() < .4 else 0)
def dormer(c, F, x, e, rs, D_, roofc, w=1.7):
    W, r = c.w, c.r; sl = rs / (D_ / 2); v0 = e + .45; h = 1.35; z = lambda v: -(v - e) / sl; P = F.P; zf = z(v0) + .0; f = Frame(W, P(x - w / 2, 0, zf)[[0, 2]], P(x + w / 2, 0, zf)[[0, 2]], P(0, v0, 0)[1], h, 'clad', (.60, .60, .58), .3, 8); f.lo = 0; f.holes.append((.12, .16, w - .12, h - .08)); cell = r.choice(BED); lv = (c.rn.randrange(4) * 16 + c.rn.randrange(7, 14)) / 255 if NIGHT and c.rn.random() < .4 else 0; W.put('win2' if w > 1.65 else 'win1', f.P(w / 2, .16, 0), F.U[[0, 2]], (w - .24) * S, (h - .24) * S, UP, cell / 255, (.6, .6, .58), lv); f.finish()
    for s in (-1, 1): a = x + s * w / 2; t = [P(a, v0, zf), P(a, v0 + h, z(v0 + h)), P(a, v0 + h, zf)]; W.poly('slate', t if s > 0 else t[::-1], SLT, dirt=.4, dens=6)
    v1 = v0 + h; o = .15; W.poly('felt', [P(x - w / 2 - o, v1 + .02, zf + .2), P(x + w / 2 + o, v1 + .02, zf + .2), P(x + w / 2 + o, v1 + .12, z(v1 + .12)), P(x - w / 2 - o, v1 + .12, z(v1 + .12))], (.08, .08, .085), dens=6); W.poly('trim', [P(x - w / 2 - o, v1 - .14, zf + .2), P(x + w / 2 + o, v1 - .14, zf + .2), P(x + w / 2 + o, v1 + .02, zf + .2), P(x - w / 2 - o, v1 + .02, zf + .2)], UP, dens=6)
    for s in (-1, 1): a = x + s * (w / 2 + o); t = [P(a, v1 - .14, zf + .2), P(a, v1 - .14, z(v1)), P(a, v1 + .10, z(v1 + .1)), P(a, v1 + .02, zf + .2)]; W.poly('trim', t if s > 0 else t[::-1], UP, dens=6)
def bayw(c, F, u, v, w, d, mat, col, roofmat, roofc, low=None):
    """a canted bay window"""
    W = c.w; P = F.P; k = .55; pts = [P(u, 0, 0), P(u + k, 0, d), P(u + w - k, 0, d), P(u + w, 0, 0)]; base = P(0, 0, 0)[1]; h = 2.75
    for i in range(3):
        f = Frame(W, pts[i][[0, 2]], pts[i + 1][[0, 2]], base, F.H, low[0] if low else mat, low[1] if low else col, .4, 8); f.lo = F.lo; f.zone(0, 0, f.W, F.lo + .2, 'plain', (.2, .19, .18)); ww = f.W - .22; f.holes.append((.11, v + .72, .11 + ww, v + 2.12)); r = c.r; cell = c.r.choice(LIVE); cell = c.rn.choice(XM + LIVE) if c.xm and i == 1 else cell; lv = c.baylv if i else (c.rn.randrange(4) * 16 + c.rn.randrange(7, 15)) / 255 if NIGHT and c.rn.random() < .7 else 0; c.baylv = lv; W.put('win2' if i == 1 else 'win1', f.P(f.W / 2, v + .72, 0), f.U[[0, 2]], ww * S, 1.4 * S, UP, cell / 255, low[1] if low else col, lv); f.finish()
        if lv: q = [f.P(.11, v + .72, -.08), f.P(.11 + ww, v + .72, -.08), f.P(.11 + ww, v + 2.1, -.08), f.P(.11, v + 2.1, -.08)]; W.emit.append((np.array(q), f.N, tuple(.45 * x for x in WARM[int(lv * 255) // 16])))
    e = F.H; hi = e + .55; top = [P(u + .3, hi, 0), P(u + w - .3, hi, 0)]; o = lambda q, z: np.array([q[0], P(0, e - .05, 0)[1], q[2]]) + F.N * z * S; q = [o(pts[0], 0) - F.U * .15 * S, o(pts[1], .15), o(pts[2], .15), o(pts[3], 0) + F.U * .15 * S]
    W.poly(roofmat, [q[1], q[2], top[1], top[0]], roofc, dirt=.4, dens=7); W.poly(roofmat, [q[0], q[1], top[0]], roofc, dirt=.4, dens=7); W.poly(roofmat, [q[2], q[3], top[1]], roofc, dirt=.4, dens=7)
    for a, b_ in zip(q, q[1:]): W.poly('trim', [a - Y * .14 * S, b_ - Y * .14 * S, b_, a], UP, dens=6)
def k_bung60(c, a0, a1, t0, t1, m):
    b = c.b; r = c.r; col = V(r.choice([WHT_, WHT_, (.60, .57, .50), (.52, .47, .40)]), r); bk = V((.33, .18, .12), r); D_ = t1 - t0; dm = r.random() < .55; one_storey(c, a0, a1, t0, t1, m, mat='dash', col=col, roofmat='tile', roofc=V(pick(b, [TBR, TGR, (.14, .10, .08)]), r, .1), hip=not dm and r.random() < .35, pitch=.80 if dm else .52, dorm=dm, low=('brick', bk, .72) if r.random() < .5 else None, chcol=bk if r.random() < .6 else None)
def k_villa(c, a0, a1, t0, t1, m):
    b = c.b; r = c.r; L = a1 - a0; q = r.random()
    if b['street'] == 'Cochno Road' and q < .32 and L > 9: return k_old(c, a0, a1, t0, t1, m)
    col = V(r.choice([WHT_, CR2, (.62, .56, .46), WHT_]), r); bk = V((.32, .16, .105), r)
    if q < .72: one_storey(c, a0, a1, t0, t1, m, mat='harl', col=col, roofmat=r.choice(['tile', 'slate', 'tile']), roofc=V(r.choice([TRD, SLT, TBR]), r, .1), hip=r.random() < .7, pitch=.82, bay=r.random() < .65, dorm=r.random() < .4, low=('brick', bk, .75) if r.random() < .55 else None, chcol=bk)
    else: two_storey(c, a0, a1, t0, t1, m, mat='harl', col=col, unit=L if L < 13 else 8, eaves=5.2, pitch=.70, roofc=V(r.choice([TRD, TBR, SLT]), r, .1), hip=r.random() < .5, chcol=bk, low=('brick', bk, 2.4) if r.random() < .5 else None, wfront=2.4)
def k_old(c, a0, a1, t0, t1, m):
    b = c.b; r = c.r; L = a1 - a0; st_ = r.random() < .5; col = V((.27, .215, .15) if st_ else r.choice([CR1, (.50, .43, .33), WHT_]), r)
    two_storey(c, a0, a1, t0, t1, m, mat='rubble' if st_ else 'harl', col=col, unit=7.5, eaves=5.5, pitch=.80, roofmat='slate', roofc=V(SLT, r, .1), chim='ends', chmat='rubble' if st_ else 'harl', chcol=V((.33, .28, .21), r), wfront=1.15, wtype=('wins', 'wins'), porchp=.05, canopyp=.1, base=(.2, .18, .15))
exec(open(HERE + '/duntkinds.py').read())
def k_shed(c, a0, a1, t0, t1, m):
    r = c.r; L, D_ = a1 - a0, t1 - t0; mat, col = r.choice([('brick', (.33, .17, .11)), ('dash', WHT_), ('dash', (.48, .44, .38)), ('dash', WHT_)]); f, y, lo = c.box4(a0, a1, t0, t1, 2.3, mat, V(col, r), dens=(7, 4, 4, 4)); F = f[0]
    if F.W > 2.2: door(c, F, F.W / 2 - 1.1, lo + .02, 2.2, 1.98, r.choice([UP, UP, (.16, .17, .18), (.06, .10, .07), (.17, .08, .04)]), 6 + (r.random() < .3), False)
    elif F.W > 1.3: door(c, F, F.W / 2 - .4, lo + .1, .8, 1.95, r.choice([(.10, .06, .035), UP]), 5, light=False)
    pit = r.random() < .35 and D_ > 3
    if pit: rs = L / 2 * .5; [gable(c, q, rs) for q in (f[0], f[2])]; l0 = roof(c, f[3], L, lo + 2.3, rs, .2, .15, 'tile', V(TBR, r)); gutter(c, f[1], -.1, f[1].W + .1, l0, .2)
    else:
        P = F.P; v = lo + 2.3; c.w.poly('felt', [P(-.12, v + .05, .12), P(L + .12, v + .05, .12), P(L + .12, v + .05, -D_ - .12), P(-.12, v + .05, -D_ - .12)], (.07, .07, .07), dens=4); [q.box('trim', -.12, q.W + .12, v - .16, v + .08, 0, .12, r.choice([UP, (.05, .05, .05)]) if i == 0 else UP, .3, 'fu', dens=4) for i, q in enumerate(f)]
    for q in f: q.finish()
exec(open(HERE + '/flats.py').read())
def k_flatroof(c, a0, a1, t0, t1, m, mat='brick', col=(.40, .30, .21), n=1, fh=3.4, frame=UP):
    f, y, lo = c.box4(a0, a1, t0, t1, n * fh, mat, col); H_ = lo + n * fh
    for q in f:
        k = max(1, int(q.W / 3.2)); [window(c, q, q.W * (i + .5) / k - 1.1, lo + .9 + j * fh, 2.2, 1.7, 'win3', 'kit', frame) for i in range(k) for j in range(n)]; q.finish(); q.box('trim', -.1, q.W + .1, H_ - .35, H_ + .1, 0, .12, UP, .4, 'ftu', dens=5)
    P, L, D_ = f[0].P, a1 - a0, t1 - t0; c.w.poly('felt', [P(-.1, H_ + .05, .1), P(L + .1, H_ + .05, .1), P(L + .1, H_ + .05, -D_ - .1), P(-.1, H_ + .05, -D_ - .1)], (.09, .09, .09), dens=4); return f, lo
exec(open(HERE + '/special.py').read())
if __name__ == '__main__':
    import time; t = time.time(); w = TW(1); n = 0
    for b in bld.BLD:
        if not FULL.contains(Point(*b['cen'])): continue
        try: dwelling(w, b); n += 1
        except Exception as e: import traceback; print(b['kind'], b['id']); traceback.print_exc(); break
    print(n, 'built in', round(time.time() - t), 's', {k: m.n for k, m in w.m.items()}, 'inst', len(w.inst), 'bulbs', len(w.bulbs), 'patches', len(w.patches), 'texels M', sum((p.w + 2) * (p.h + 2) for p in w.patches) / 1e6)
    from collections import Counter; C = Counter(); 
    for m_ in ('x',):
        for p in w.patches: C[round(p.lu, 0), round(p.lv, 0)] += (p.w + 2) * (p.h + 2)
    print(C.most_common(12))

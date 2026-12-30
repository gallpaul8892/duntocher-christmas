"""The whole area in low detail. land_{n,d}.bin: the lie of the land, always loaded, with a small picture on it (ground_{n,d}.webp). f_{a}_{b}_{n,d}.bin: one district block of 4 by 4 tiles, with its own
sharper picture, every house and every tree. Tiles that have been built supply their own baked light; the rest are plain lit boxes at the survey's heights. MODE=night|day python3 farsec.py [a,b ...]"""
import os, sys, gzip, json
from stage import TILES, PLAYN, NOW
from base import *; import hgt, cv2, bake as BK, bld, lid, cbveg as VG
from shapely import clip_by_rect
import random
NIGHT = os.environ.get('MODE') == 'night'; M_ = 'n' if NIGHT else 'd'; KH = .082; ONLY = {tuple(map(int, a.split(','))) for a in sys.argv[1:] if ',' in a}; GCOL = dict(road=(.115, .112, .107), pave=(.150, .145, .137), tar=(.10, .097, .093))
FX, FZ, FW, FH = hgt.HX, hgt.HZ, hgt.HW, hgt.HH; G = ground_polys(); ST_ = {t for t in TILES if os.path.exists(TMP + f'far_{t[0]}_{t[1]}_{M_}.pkl')}; SC = .9 if NIGHT else 1.6; SEC = 4 * TS; RYL = (WLV - 57.5) * S
def raster(polys, k, x0, z0, w, h, b=None):
    im = np.zeros((h, w, 3), np.float32); bx = (x0 - 4, z0 - 4, x0 + w / k + 4, z0 + h / k + 4)
    for g, c in polys:
        m = np.zeros((h, w), np.uint8); g = clip_by_rect(g, *bx)
        for q in (g.geoms if hasattr(g, 'geoms') else [g]):
            if q.geom_type != 'Polygon' or q.is_empty: continue
            f = lambda r: np.round((np.array(r.coords)[:, :2] - [x0, z0]) * k * 16).astype(np.int32); cv2.fillPoly(m, [f(q.exterior)] + [f(r) for r in q.interiors], 255, cv2.LINE_AA, 4)
        a = m[..., None].astype(np.float32) / 255; im = im * (1 - a) + np.float32(c) * a
    return im
def _all(k, f): return unary_union([Polygon(W2(p)).buffer(0) for t, i, g, p in cbmap.RAW if t == 'w' and len(p) > 3 and f(g)])
WOODA = cached('far_wood', lambda: _all('w', lambda g: g.get('natural') in ('wood', 'scrub') or g.get('landuse') == 'forest').union(NAT['wood'].buffer(0))); GREENA = cached('far_green', lambda: _all('g', lambda g: g.get('landuse') in ('grass', 'recreation_ground', 'cemetery') or g.get('leisure') in ('park', 'golf_course', 'pitch')).union(NAT['green'].buffer(0)))
HARDA = cached('far_hard', lambda: unary_union([q.buffer(0) for q in VG.HARDX])); WATER = unary_union([RIVER] + [q for q, l, kd in CWATER]); WCOL = (.016, .022, .034) if NIGHT else (.150, .190, .222)
OTHER = cached('far_roads', lambda: unary_union([LineString(W2(p)).buffer(2.4) for t, i, g, p in cbmap.RAW if t == 'w' and g.get('highway') in ('motorway', 'trunk', 'primary', 'secondary', 'tertiary', 'residential', 'unclassified') and len(p) > 1 and not FULL.contains(Point(W2(p)[0]))]))
rg0 = np.random.default_rng(2)
def noise(x0, z0, k, w, h):
    """the same everywhere: read off one fixed random sheet"""
    o = np.zeros((h, w), np.float32)
    for s, a in ((60., .5), (20., .3), (6., .2)):
        u = ((x0 + 3000 + (np.arange(w) + .5) / k) / s).astype(np.float32); v = ((z0 + 1000 + (np.arange(h) + .5) / k) / s).astype(np.float32); mx, my = np.meshgrid(u % 255, v % 255); o += a * cv2.remap(_sheet, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return o[..., None]
_sheet = rg0.random((256, 256)).astype(np.float32)
_g = np.gradient(hgt.H); 
def light(x0, z0, k, w, h):
    u = (x0 - FX + (np.arange(w) + .5) / k).astype(np.float32); v = (z0 - FZ + (np.arange(h) + .5) / k).astype(np.float32); mx, my = np.meshgrid(u, v); gx, gy = cv2.remap(_g[1], mx, my, cv2.INTER_LINEAR), cv2.remap(_g[0], mx, my, cv2.INTER_LINEAR); N = np.stack([-gx, np.ones_like(gx), -gy], -1); N /= np.linalg.norm(N, axis=2)[..., None]; return (BK.HOR * .85 + np.maximum(0, N @ BK.SUN)[..., None] * BK.SUNC).astype(np.float32)
LAMPS = [(wx(p[0][1]), wz(p[0][0])) for t, i, g, p in cbmap.RAW if t == 'n' and g.get('highway') == 'street_lamp']; LAMPS = [p for p in LAMPS if not FULL.contains(Point(p))]
FL = {}                                                                      # lamps along the streets of the tiles still to come, tile by tile
for r in ROADS:
    if not r['new'] or not (r['side'] or r['hw'] == 'trunk'): continue
    l = r['line']; d = 9.
    while d < l.length:
        p = l.interpolate(d); q = l.interpolate(min(l.length, d + .5)); sg = 1 if int(d / 21) % 2 else -1; u = np.array([q.x - p.x, q.y - p.y]); u = u / (np.linalg.norm(u) + 1e-9); a = np.array([p.x, p.y]) + np.array([-u[1], u[0]]) * sg * (r['w'] - .8); t = (int((a[0] - X0) // TS), int((a[1] - Z0) // TS)); t in ST_ or FL.setdefault(t, []).append((float(a[0]), float(hgt.h1(*a) + (5.9 if r['hw'] == 'residential' else 8.) * S), float(a[1]))); d += 22.
def picture(x0, z0, w, h, k, tiles):
    alb = raster([(sbox(x0 - 9, z0 - 9, x0 + w / k + 9, z0 + h / k + 9), (.075, .110, .033)), (GREENA, (.07, .112, .030)), (WOODA, (.055, .062, .030)), (HARDA.difference(sbox(-672, -768, 1632, 42)) if 0 else HARDA, GCOL['tar']), (unary_union([p for p, s in NAT['pitch']] or [Polygon()]), (.075, .125, .03)), (OTHER, GCOL['road']), (G['PATH'], GCOL['pave']), (G['TRAIL'], (.13, .11, .085)), (G['PAVE'], GCOL['pave']), (G['ROAD'], GCOL['road'])], k, x0, z0, w, h); E = light(x0, z0, k, w, h); wood = raster([(WOODA, (1, 1, 1))], k, x0, z0, w, h)[..., :1]; road = raster([(G['ROAD'].union(OTHER) if k < 1 else G['ROAD'], (1, 1, 1))], k, x0, z0, w, h)[..., :1]; wat = raster([(WATER, (1, 1, 1))], k, x0, z0, w, h)[..., :1]; cov = 1 - .55 * road; nz_ = noise(x0, z0, k, w, h)
    if NIGHT:                                                                # pools of lamplight on the streets not built yet
        g = np.zeros((h, w), np.float32); P_ = [(a, c) for t in FL if (sbox(X0 + t[0] * TS, Z0 + t[1] * TS, X0 + t[0] * TS + TS, Z0 + t[1] * TS + TS)).intersects(sbox(x0, z0, x0 + w / k, z0 + h / k)) for a, b, c in FL[t]] + LAMPS
        for a, c in P_:
            i, j = int((a - x0) * k), int((c - z0) * k)
            if 0 <= i < w and 0 <= j < h: g[j, i] += 1
        s_ = 3.4 * k; g = cv2.GaussianBlur(g, (0, 0), max(.8, s_)) * (2 * math.pi * max(.8, s_) ** 2); E = E + np.minimum(g, 1.8)[..., None] * np.float32([1., .74, .45]) * (.62 if k > 1 else .8)
    for i, j in tiles:
        d = pickle.load(open(TMP + f'far_{i}_{j}_{M_}.pkl', 'rb')); n = 144 * 102 // 96; o = int(round(4.5 * 1)); src = d['ge'][o:o + 144, o:o + 144]; a0, b0 = (X0 + i * TS - x0) * k, (Z0 + j * TS - z0) * k; a1, b1 = a0 + TS * k, b0 + TS * k; i0, i1, j0, j1 = max(0, math.ceil(a0 - .5)), min(w, math.ceil(a1 - .5)), max(0, math.ceil(b0 - .5)), min(h, math.ceil(b1 - .5))
        if i0 >= i1 or j0 >= j1: continue
        sc_ = 144 / (TS * k); mx, my = np.meshgrid(((np.arange(i0, i1) + .5 - a0) * sc_ + 4 - .5).astype(np.float32), ((np.arange(j0, j1) + .5 - b0) * sc_ + 4 - .5).astype(np.float32)); f = (lambda q: cv2.remap(cv2.GaussianBlur(q, (0, 0), sc_ * .4) if sc_ > 1.3 else q, mx, my, cv2.INTER_LINEAR)); E[j0:j1, i0:i1] = f(d['ge'])
        if d['mk'] is not None: cov[j0:j1, i0:i1] = np.clip((f(d['mk'])[..., :1] if d['mk'].ndim == 3 else f(d['mk'])[..., None]) * 1. - .16, 0, .5) / .5
    alb = alb * (.82 + .36 * nz_)
    if NIGHT: snow = np.array([.76, .78, .82]) * (.93 + .14 * nz_) * (1 - .30 * wood); alb = alb * .5 * (1 - cov) + snow * cov
    c = np.clip(alb * E, 0, None); c = c * (1 - wat) + np.float32(WCOL) * wat; return np.clip(np.sqrt(c / SC) * 255 + rg0.random(c.shape) - .5, 0, 255).astype(np.uint8)
def webp(im, q): return cv2.imencode('.webp', im[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, q])[1].tobytes()
class Buf:
    def __init__(s): s.b = bytearray()
    def put(s, a):
        while len(s.b) % 4: s.b.append(0)
        o = len(s.b); s.b.extend(a if isinstance(a, (bytes, bytearray)) else np.ascontiguousarray(a).tobytes()); return o
    def write(s, p, H): head = json.dumps(H, separators=(',', ':')).encode(); head += b' ' * (-(len(head) + 4) % 4); z = gzip.compress(np.uint32([len(head)]).tobytes() + head + bytes(s.b), 9); open(p, 'wb').write(z); return len(z)
# ------------------------------------------------ plain houses for the tiles still to come
EAMB = np.float32(BK.HOR) * (.42 if not NIGHT else .55); ESKY = np.float32(BK.HOR) * .9
def lit(n, c):
    n = np.asarray(n, float); e = EAMB * (1 + .6 * max(0, n[1])) + np.float32(BK.SUNC) * max(0., float(n @ BK.SUN)) * (.8 if not NIGHT else 1.); return np.float32(c) * e
class Far:
    def __init__(s): s.V, s.C, s.I, s.T, s.n = [], [], [], [], 0
    def poly(s, p, c, t):
        p = np.asarray(p, float); m = len(p); s.V.append(p); s.C.append(np.tile(c, (m, 1)) if np.ndim(c) == 1 else np.asarray(c)); s.I += [[s.n, s.n + i, s.n + i + 1] for i in range(1, m - 1)]; s.T += [t] * m; s.n += m
    def bar(s, a, b, w, c, t, h=None):
        """a square timber from a to b"""
        a, b = np.array(a, float), np.array(b, float); d = b - a; d /= np.linalg.norm(d); u = np.cross(d, [0, 1, 0]); u = u / np.linalg.norm(u) if np.linalg.norm(u) > .05 else np.array([1., 0, 0]); v = np.cross(u, d); h = h or w
        for n, m, k1, k2 in ((u, v, w, h), (-u, -v, w, h), (v, -u, h, w), (-v, u, h, w)): o = n * k1 / 2; e = m * k2 / 2; s.poly([a + o - e, b + o - e, b + o + e, a + o + e], lit(n, c), t)
def house(F, b, t):
    q = b.get('cb') or {}; r = random.Random(b['id']); e = q.get('e', 5.2); rs = max(.4, q.get('rise', 2.)); fl = q.get('flat', False); y = float(np.median([z[2] for z in b['seg']])) if b.get('seg') else hgt.h1(*b['cen']); L, W_ = b['L'], b['W']; u = b['u']; v = np.array([-u[1], u[0]]); c = b['cen']; wall = {'cbrown': (.36, .28, .19), 'cbuff': (.45, .32, .23), 'cred': (.34, .14, .085), 'ctene': (.36, .19, .12), 'cwork': (.42, .44, .45), 'cretail': (.40, .36, .31), 'csteel': (.50, .56, .50)}.get(b['kind'], (.55, .53, .49)); rc = b.get('rc') or (.11, .10, .095); rc = (.74, .76, .80) if NIGHT else rc; y0, y1 = y - .6, y + e * S; P_ = lambda a, d, h: (c[0] + u[0] * a + v[0] * d, h, c[1] + u[1] * a + v[1] * d)
    if fl or b['fill'] < .72 or max(L, W_) > 70:
        g = b['poly'].simplify(.5); g = g if g.geom_type == 'Polygon' else max(g.geoms, key=lambda z: z.area); p = list(g.exterior.coords)[:-1]
        if g.exterior.is_ccw: p = p[::-1]
        for a, d in zip(p, p[1:] + p[:1]): n = np.array([-(d[1] - a[1]), d[0] - a[0]]); n = n / (np.linalg.norm(n) + 1e-9); F.poly([(a[0], y0, a[1]), (d[0], y0, d[1]), (d[0], y1, d[1]), (a[0], y1, a[1])], lit((n[0], 0, n[1]), wall), t)
        import triangle as TR; V_ = np.array(p); T_ = TR.triangulate(dict(vertices=V_, segments=[[i, (i + 1) % len(V_)] for i in range(len(V_))]), 'p'); col = lit((0, 1, 0), rc)
        for tr in T_['triangles']: F.poly([(T_['vertices'][i][0], y1, T_['vertices'][i][1]) for i in tr], col, t)
    else:
        w = W_ / 2; l = L / 2; h = y1 + rs * S; hp = min(l * .8, w * .8) if q.get('hip', 0) > .3 else 0
        if not q.get('al', True): u, v = v, -u; w, l = l, w; hp = 0
        for sg in (1, -1): n = (v[0] * sg, 0, v[1] * sg); F.poly([P_(-l, w * sg, y0), P_(l, w * sg, y0), P_(l, w * sg, y1), P_(-l, w * sg, y1)], lit(n, wall), t); k = rs * S / w; n = np.array([v[0] * sg * k, 1, v[1] * sg * k]); n /= np.linalg.norm(n); F.poly([P_(-l - .1, w * sg * 1.06, y1 - .06), P_(l + .1, w * sg * 1.06, y1 - .06), P_(l - hp, 0, h), P_(-l + hp, 0, h)], lit(n, rc), t)
        for sg in (1, -1):
            n = (u[0] * sg, 0, u[1] * sg); F.poly([P_(l * sg, -w, y0), P_(l * sg, w, y0), P_(l * sg, w, y1), P_(l * sg, -w, y1)], lit(n, wall), t); m = np.array([u[0] * sg, .8, u[1] * sg]) if hp else np.array(n); F.poly([P_(l * sg, -w, y1), P_(l * sg, w, y1), P_((l - hp) * sg, 0, h)], lit(m / np.linalg.norm(m), rc if hp else wall), t)
    if NIGHT:                                                                # lit windows
        st = max(1, q.get('st', 2)); WA = [(1, .60, .26), (1, .68, .34), (1, .76, .46), (.95, .84, .66), (.8, .85, 1)]
        for sg in (1, -1):
            for f in range(min(st, 16)):
                n = max(1, int(L / S / 3.4))
                for i in range(n):
                    if r.random() < .30: x = -L / 2 + (i + .5) * L / n; yy = y + (f * 2.75 + 1.0) * S; o = (W_ / 2 + .06) * sg; k = r.uniform(.12, .42); uu, vv = b['u'], np.array([-b['u'][1], b['u'][0]]); Q_ = lambda a, h: (c[0] + uu[0] * a + vv[0] * o, h, c[1] + uu[1] * a + vv[1] * o); yy + 1.2 * S < y1 and F.poly([Q_(x - .55, yy), Q_(x + .55, yy), Q_(x + .55, yy + .9), Q_(x - .55, yy + .9)], np.float32(r.choice(WA)) * k, t)
def titan(F, t):
    """Clydebank's giant cantilever crane, 1907: 46 m to the jib, which reaches 46 m one way and 27 the other"""
    c = np.array([360., 2096.]); y = hgt.h1(*c); m = S; g = (.20, .23, .25) if not NIGHT else (.10, .12, .15); B = lambda a, b, w=.8: F.bar(a, b, w * m, g, t); a0 = math.radians(-32); d = np.array([math.cos(a0), math.sin(a0)]); n = np.array([-d[1], d[0]]); P_ = lambda x, h, z=0: (c[0] + (d[0] * x + n[0] * z) * m, y + h * m, c[1] + (d[1] * x + n[1] * z) * m)
    for i in range(4):
        for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1)):
            f = lambda k: 6.1 - k * .0; h0, h1 = i * 9.4, (i + 1) * 9.4; B(P_(sx * 6.1, h0, sz * 6.1), P_(sx * 6.1, h1, sz * 6.1), 1.1); nx, nz = (sx, -sz) if sx == sz else (-sx, sz); B(P_(sx * 6.1, h0, sz * 6.1), P_(nx * 6.1, h1, nz * 6.1), .45); B(P_(sx * 6.1, h1, sz * 6.1), P_(nx * 6.1, h1, nz * 6.1), .7)
    for sz in (-3.2, 3.2):
        N = 14; X_ = [-27 + 73 * i / N for i in range(N + 1)]; top = lambda x: 46 + 5.5 * max(0, 1 - abs(x) / (47 if x > 0 else 29))
        for i in range(N): B(P_(X_[i], 40, sz), P_(X_[i + 1], 40, sz), .9); B(P_(X_[i], top(X_[i]), sz), P_(X_[i + 1], top(X_[i + 1]), sz), .8); B(P_(X_[i], 40, sz), P_(X_[i], top(X_[i]), sz), .45); B(P_(X_[i], 40 if i % 2 else top(X_[i]), sz), P_(X_[i + 1], top(X_[i + 1]) if i % 2 else 40, sz), .45)
    for h in (40, 46): [B(P_(x, h, -3.2), P_(x, h, 3.2), .5) for x in X_[::2]]
    q = [P_(-27, 40.5, -4), P_(-16, 40.5, -4), P_(-16, 40.5, 4), P_(-27, 40.5, 4)]; top_ = [(a, b + 7 * m, e) for a, b, e in q]; [F.poly([q[i], q[(i + 1) % 4], top_[(i + 1) % 4], top_[i]], lit((0, 0, 1), (.30, .32, .33)), t) for i in range(4)]; F.poly(top_, lit((0, 1, 0), (.75, .77, .8) if NIGHT else (.2, .2, .2)), t)
_src = open(HERE + '/cberskine.py').read(); exec(_src[:_src.index('\ndef erskine(s):')])
def erskine(F, sec):
    """the Erskine Bridge from a distance, on the very line of the near one"""
    M = S; col = (.40, .42, .42); tl = lambda p: (int((p[0] - X0) // TS), int((p[1] - Z0) // TS)); me = lambda t: (t[0] // 4, t[1] // 4) == sec; n_ = 70
    for i in range(n_):
        t0, t1 = EL * i / n_, EL * (i + 1) / n_; p0, u0, n0 = _ef(t0); p1, u1, n1 = _ef(t1); t = tl((p0 + p1) / 2)
        if not me(t): continue
        P = lambda k, o, h: ((p1 if k else p0)[0] + (n1 if k else n0)[0] * o * M, ey(t1 if k else t0) + h * M, (p1 if k else p0)[1] + (n1 if k else n0)[1] * o * M)
        for sg in (1, -1): F.poly([P(0, 15.6 * sg, -.55), P(1, 15.6 * sg, -.55), P(1, 15.6 * sg, .7), P(0, 15.6 * sg, .7)], lit((n0[0] * sg, 0, n0[1] * sg), col), t); F.poly([P(0, 15.6 * sg, -.55), P(1, 15.6 * sg, -.55), P(1, 6.6 * sg, -3.35), P(0, 6.6 * sg, -3.35)], lit((n0[0] * sg * .5, -.8, n0[1] * sg * .5), col), t)
        F.poly([P(0, -15.6, 0), P(1, -15.6, 0), P(1, 15.6, 0), P(0, 15.6, 0)], lit((0, 1, 0), (.13, .13, .13) if not NIGHT else (.42, .42, .45)), t); F.poly([P(0, -6.6, -3.35), P(1, -6.6, -3.35), P(1, 6.6, -3.35), P(0, 6.6, -3.35)], lit((0, -1, 0), col), t)
        if NIGHT and i % 3 == 1: q = P(0, 0, 11.5); FL.setdefault(t, []).append(q); F.bar(P(0, 0, 0), q, .25 * M, (.2, .2, .2), t)
    for k in _EP:
        p, u, n = _ef(k); t = tl(p)
        if not me(t): continue
        g = max(float(hgt.h1(*p)), RYL) - 1; y = ey(k) - 3.35 * M
        if y - g > 1: F.bar((p[0], g, p[1]), (p[0], y, p[1]), (5.6 if k in (482, 698) else 4.4) * M, (.37, .36, .335), t)
    for k in (482., 698.):
        p, u, n = _ef(k); t = tl(p); top = ey(k) + 38 * M
        if me(t): F.bar((p[0], ey(k) - 1, p[1]), (p[0], top, p[1]), 2.4 * M, col, t)
        for e in (k - 78., k + 78.):
            q = _ef(e)[0]; a, b = np.array([p[0], top - 1.4 * M, p[1]]), np.array([q[0], ey(e) + .4 * M, q[1]])
            for i in range(4):
                c0, c1 = a + (b - a) * i / 4, a + (b - a) * (i + 1) / 4; t = tl(((c0 + c1) / 2)[[0, 2]])
                if me(t): F.bar(tuple(c0), tuple(c1), .8 * M, (.36, .375, .38), t)
def renfrew(F, sec):
    """and the Renfrew Bridge: a low deck and four leaning white masts"""
    import cbspan as SP; b = next((b for b in SP.BRIDGES if b['id'] == 1201366131), None)
    if b is None: return
    M = S; l = b['l']; L = l.length; WH = (.66, .67, .68); tl = lambda p: (int((p[0] - X0) // TS), int((p[1] - Z0) // TS)); me = lambda t: (t[0] // 4, t[1] // 4) == sec; p_ = lambda t: np.array(l.interpolate(t).coords[0][:2]); u = p_(L * .6) - p_(L * .4); u /= np.linalg.norm(u); n = np.array([-u[1], u[0]]); n = n if n[0] < 0 else -n; y_ = lambda t: float(SP.deckh(b, *p_(t))); P = lambda t, o, h: (p_(t)[0] + n[0] * o * M, y_(t) + h * M, p_(t)[1] + n[1] * o * M)
    for i in range(12):
        t0, t1 = L * i / 12, L * (i + 1) / 12; t = tl(p_((t0 + t1) / 2))
        if not me(t): continue
        for sg in (1, -1): F.poly([P(t0, 7.2 * sg, -2.3), P(t1, 7.2 * sg, -2.3), P(t1, 7.2 * sg, .3), P(t0, 7.2 * sg, .3)], lit((n[0] * sg, 0, n[1] * sg), WH), t)
        F.poly([P(t0, -7, .1), P(t1, -7, .1), P(t1, 7, .1), P(t0, 7, .1)], lit((0, 1, 0), (.14, .13, .12) if not NIGHT else (.42, .42, .45)), t)
    for sg in (-1, 1):
        k = L / 2 + sg * 65 * M; t = tl(p_(k))
        if not me(t): continue
        c = P(k, 0, -2.3); F.bar((c[0], RYL - 1, c[2]), c, 9 * M, (.40, .39, .365), t)
        for g in (1, -1):
            top = P(k + sg * 5.5 * M, 7.9 * g, 28.5); F.bar(P(k, 7.6 * g, -1.6), top, 1.6 * M, WH, t)
            for bk in (23.5, -57): F.bar(top, P(min(max(k + sg * bk * M, 0), L), 7.4 * g, 1.), .35 * M, WH, t)
def trees_of(t):
    x0, z0 = X0 + t[0] * TS, Z0 + t[1] * TS; o = []
    for k in _TT.query(sbox(x0, z0, x0 + TS, z0 + TS)):
        x, z, w, h = VG.TREES[k]
        if h < 3.4: continue
        r = random.Random(int(x * 10) * 7919 + int(z * 10)); o.append((r.choice([0, 0, 1, 1, 2, 3, 6]) if h > 5.6 else r.choice([3, 7, 6, 2]), x, float(hgt.h1(x, z)) + KH, z, min(21, h * .97) * S, *(ESKY * .95), *(ESKY * .5), .7))
    return o
_TT = STRtree([Point(t[0], t[1]) for t in VG.TREES]); _bt = {}
for b, sg in zip(bld.BLD, [q['seg'] for q in bld.BLD]): b['seg'] = sg; _bt.setdefault((int((b['cen'][0] - X0) // TS), int((b['cen'][1] - Z0) // TS)), []).append(b)
ALLT = set(TILE0) | set(TILE1) | set(TILES); SECS = sorted({(i // 4, j // 4) for i, j in ALLT} | {(-6, 3), (-6, 4), (-5, 4), (-5, 5)})
enc = lambda v: np.clip(np.round(np.sqrt(np.clip(v, 0, None) / 1.6) * 255), 0, 255).astype(np.uint8)
def sector(a, b):
    x0, z0 = X0 + a * SEC, Z0 + b * SEC; B = Buf(); F = Far(); V, C, I, TI, TR, LL, n0 = [], [], [], [], [], [], 0; done = []
    for i in range(a * 4, a * 4 + 4):
        for j in range(b * 4, b * 4 + 4):
            if (i, j) in ST_:
                d = pickle.load(open(TMP + f'far_{i}_{j}_{M_}.pkl', 'rb')); done.append((i, j)); V.append(d['V']); C.append(d['C']); I.append(d['I'] + n0); n0 += len(d['V']); TI += [(i, j)] * len(d['V']); TR += [(*t, i, j) for t in d['tree']]; q = TMP + f'g_{i}_{j}_{M_}.pkl'
                if os.path.exists(q): LL += [[round(float(v), 2) for v in l] for l in pickle.load(open(q, 'rb'))['lamps']]
            elif FULL0.intersection(sbox(X0 + i * TS, Z0 + j * TS, X0 + i * TS + TS, Z0 + j * TS + TS)).area < 60:
                for q in _bt.get((i, j), []): q.get('new') and q['kind'] != 'shed' and not q['tag'].get('name') == 'Titan Crane' and house(F, q, (i, j))
                TR += [(*t, i, j) for t in trees_of((i, j))]
    if (int((360 - X0) // TS) // 4, int((2096 - Z0) // TS) // 4) == (a, b): titan(F, (int((360 - X0) // TS), int((2096 - Z0) // TS)))
    erskine(F, (a, b)); renfrew(F, (a, b)); [LL.append([round(v, 2) for v in l]) for t in FL if (t[0] // 4, t[1] // 4) == (a, b) for l in FL[t]]
    if F.n: V.append(np.concatenate(F.V)); C.append(np.concatenate(F.C)); I.append(np.array(F.I) + n0); TI += F.T; n0 += F.n
    H = dict(a=a, b=b); lo = np.array([x0 - 40., -70., z0 - 40.]); H['lo'] = lo.tolist()
    if n0: V, C, I, TI = np.concatenate(V), np.concatenate(C), np.concatenate(I), np.array(TI); R = np.zeros(n0, dtype=[('p', '<u2', 4)]); R['p'][:, :3] = np.clip(np.round((V - lo) / 480 * 65535), 0, 65535); R['p'][:, 3] = (np.clip(TI[:, 0] + 64, 0, 255)) * 256 + np.clip(TI[:, 1], 0, 255); c8 = np.zeros((n0, 4), np.uint8); c8[:, :3] = np.clip(np.sqrt(np.clip(C, 0, None) / SC) * 255 + .5, 0, 255); H['h'] = [B.put(R), B.put(c8), n0, B.put(I.astype(np.uint32)), int(I.size)]
    if TR:
        T = np.array([(t[1], t[2], t[3], t[4]) for t in TR], np.float32); A = np.zeros((len(TR), 12), np.uint8)
        for q, t in enumerate(TR): A[q, 0] = t[0]; A[q, 1:4] = enc(np.array(t[5:8])); A[q, 4:7] = enc(np.array(t[8:11])); A[q, 7] = int(t[11] * 255); A[q, 8] = t[12] + 64; A[q, 9] = t[13]
        H['tree'] = [B.put(T), B.put(A), len(TR)]
    im = webp(picture(x0 - 1, z0 - 1, 579, 579, 1.5, [t for t in ST_ if sbox(x0 - 2, z0 - 2, x0 + SEC + 2, z0 + SEC + 2).intersects(sbox(X0 + t[0] * TS, Z0 + t[1] * TS, X0 + t[0] * TS + TS, Z0 + t[1] * TS + TS))]), 82); H['img'] = [B.put(im), len(im)]; H['lamp'] = LL; k = B.write(OUT + f'f_{a}_{b}_{M_}.bin', H); return k, n0, len(TR), len(LL)
if __name__ == '__main__':
    tot = 0
    for a, b in SECS:
        if ONLY and (a, b) not in ONLY: continue
        r = sector(a, b); tot += r[0]; print('sector', a, b, r[0] // 1024, 'KB verts', r[1], 'trees', r[2], 'lamps', r[3], flush=True)
    B = Buf(); H = dict(sc=SC, rect=[FX, FZ, FW, FH]); st_ = 8; xs, zs = np.arange(FX, FX + FW + 1, st_), np.arange(FZ, FZ + FH + 1, st_); gx, gz = np.meshgrid(xs, zs); y = hgt.hh(np.stack([gx.ravel(), gz.ravel()], 1)); from shapely import contains_xy; iw = contains_xy(RIVER, gx.ravel(), gz.ravel()); y = np.where(iw, RYL + .05, y); y = np.clip(np.round((y + 60) * 300), 0, 65535).astype(np.uint16).reshape(len(zs), len(xs)); y = np.diff(np.pad(y, ((0, 0), (1, 0))).astype(np.int64), axis=1).astype(np.uint16) if 0 else y; H['land'] = [len(xs), len(zs), st_, B.put(y)]; k = 2048 / FW; w, h = 2048, int(FH * k); open(OUT + f'ground_{M_}.webp', 'wb').write(webp(picture(FX, FZ, w, h, k, sorted(ST_)), 84)); H['secs'] = [list(s) for s in SECS if os.path.exists(OUT + f'f_{s[0]}_{s[1]}_{M_}.bin')]; H['tiles'] = [[i, j] for i, j in TILES if os.path.exists(OUT + f't_{i}_{j}_{M_}.bin')]; H.update(sun=BK.SUN.tolist(), am=2.4 if NIGHT else 1.6, lampI=BK.LAMPI, lampC=BK.LAMPC.tolist()); names = {}
    for r in ROADS:
        if r['name'] and r['name'] != 'Great Western Road' and r['line'].intersects(PLAYN): names.setdefault(r['name'], []).append([[round(a), round(b)] for a, b in r['line'].simplify(1.5).coords])
    H['roads'] = names; print('land', B.write(OUT + f'land_{M_}.bin', H) // 1024, 'KB picture', os.path.getsize(OUT + f'ground_{M_}.webp') // 1024, 'KB all sectors', tot // 1024, 'KB', len(H['tiles']), 'tiles')

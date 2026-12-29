"""The lie of the land on a 1-unit grid: survey heights, flattened under roads and houses, running smoothly between."""
from base import *; import bld, cv2, ctypes
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree
HX, HZ, HW, HH = -704, -864, 2368, 1088
def fill(im, poly, v, sh=4):
    for g in (poly.geoms if hasattr(poly, 'geoms') else [poly]):
        if g.is_empty or g.geom_type != 'Polygon': continue
        f = lambda r: np.round((np.array(r.coords)[:, :2] - [HX, HZ]) * (1 << sh)).astype(np.int32); cv2.fillPoly(im, [f(g.exterior)] + [f(r) for r in g.interiors], v, cv2.LINE_8, sh)
def _survey():
    g = dem.grid(); xs, zs = -720 + 30 * np.arange(78), -880 + 30 * np.arange(36); f = RectBivariateSpline(zs, xs, g, kx=3, ky=3, s=len(xs) * len(zs) * .5)
    E = f(HZ + np.arange(HH), HX + np.arange(HW)); E = gaussian_filter((E - 57.5) * S, 10).astype(np.float32); gz, gx = np.mgrid[0:HH, 0:HW]
    return E - (.95 * np.exp(-((gx + HX + 179) ** 2 + (gz + HZ - 14) ** 2) / 13. ** 2)).astype(np.float32)      # the survey is too coarse for the dip where Dalgleish Avenue meets Auchentoshan Avenue: taken off the photographs
def _build():
    E = _survey(); sam = lambda F, p: map_coordinates(F, [np.asarray(p)[:, 1] - HZ, np.asarray(p)[:, 0] - HX], order=1, mode='nearest'); G = ground_polys()
    fix, val = np.zeros((HH, HW), np.uint8), np.zeros((HH, HW), np.float32)
    pads = []
    # houses: level pads, stepped along long blocks on a slope
    for b in bld.BLD:
        L, Wd, u, c = b['L'], b['W'], b['u'], b['cen']; ends = sam(E, [c - u * L / 2, c + u * L / 2]); drop = abs(ends[1] - ends[0]); k = b['kind']; n = 1
        if not k.startswith('sp_') and k not in ('longhall', 'lockup', 'barn', 'pavil', 'flathall', 'point4', 'shed') and b['fill'] > .8 and L / S > 13: per = {'flats3': 17., 'bryson': 16., 'turq': 15., 'old4': 16., 'craigpark': 17., 'turn': 15., 'white90': 15., 'agflat': 24.}.get(k, 7.); n = max(1, min(int(round(L / S / per)), int(round(drop / (.42 if per > 10 else .3)))))
        b['seg'] = []; v = np.array([-u[1], u[0]]); cut = [-L / 2 + L * i / n for i in range(n + 1)]
        if k == 'sp_stmaryps': g = np.sign(u @ np.array([b['d'][1], -b['d'][0]])); cut = [-L / 2] + sorted(g * q * S for q in (-13.5, 8.9)) + [L / 2]; n = 3        # three wings, each on its own step of the hill
        if k == 'sp_dalshop': SPY = SHY
        elif k == 'sp_agcorner': SPY = 2.50
        else: SPY = None
        for i in range(n):
            a, e = cut[i], cut[i + 1]; q = [c + u * t + v * w for t in np.linspace(a, e, 5) for w in (-Wd / 2, 0, Wd / 2)]; y = float(sam(E, q).mean()) + (.62 if k == 'sp_hghall' else 0) if SPY is None else SPY; f = c + b['d'] * (b['ext'] + 4) ; b['seg'].append((a, e, y))
            m = np.zeros((HH, HW), np.uint8); q = [tuple(c + u * t + v * w) for t, w in ((a, -Wd / 2 - .5), (e, -Wd / 2 - .5), (e, Wd / 2 + .5), (a, Wd / 2 + .5))]; pg = Polygon(q).intersection(b['poly'].buffer(.6)); x0, z0, x1, z1 = map(int, pg.bounds); sl = (slice(max(0, z0 - HZ - 2), z1 - HZ + 3), slice(max(0, x0 - HX - 2), x1 - HX + 3)); fill(m, pg, 1); s = m[sl] > 0; fix[sl][s] = 1; val[sl][s] = y - .02; pads.append((b, i, sl, s))
            if k == 'sp_agcorner': jj, ii = np.nonzero(s); tt = np.clip(((np.stack([ii + sl[1].start + HX, jj + sl[0].start + HZ], 1) - c) @ -b['d'] / S - 1) / 7.5, 0, 1); val[sl][s] -= (.62 * tt * tt * (3 - 2 * tt)).astype(np.float32)      # the ground falls away to the car park and shows the brick base
    for pg, sp in NAT['pitch']:                                                   # a football pitch is level, with banks up and down to it
        if pg.contains(Point(39, -150)): m = np.zeros((HH, HW), np.uint8); fill(m, pg.buffer(1.6), 1); s = (m > 0) & (fix == 0); fix[s] = 1; val[s] = 4.6
    muga = Polygon([(-92.4, -76.4), (-75.7, -82.2), (-67.8, -57.3), (-83.6, -53.4)]); m = np.zeros((HH, HW), np.uint8); fill(m, muga.buffer(1.), 1); s = (m > 0) & (fix == 0); fix[s] = 1; val[s] = .75      # and the school's
    for pg, y in ((TERR, SHY), (CARP.buffer(-.3), None)): m = np.zeros((HH, HW), np.uint8); fill(m, pg, 1); s = (m > 0) & (fix == 0); fix[s] = 1; val[s] = E[s] if y is None else y - .02      # the shop's forecourt; the car park at Antonine Gate
    # roads: level across, the survey's fall along
    pts = []; 
    for r in ROADS + [dict(line=l, w=.6) for h, l, s in P['paths']]:
        n = max(2, int(r['line'].length)); pts += [r['line'].interpolate(i / n, normalized=True).coords[0][:2] for i in range(n + 1)]
    pts = np.array(pts); T = cKDTree(pts); pv = sam(E, pts); m = np.zeros((HH, HW), np.uint8)
    for q in ('PATH', 'PAVE', 'ROAD'): fill(m, G[q].buffer(.35), 1)
    j, i = np.nonzero(m); _, k = T.query(np.stack([i + HX, j + HZ], 1)); R = np.zeros((HH, HW), np.float32); R[j, i] = pv[k]; mf = m.astype(np.float32); R = gaussian_filter(R, 2.2) / np.maximum(gaussian_filter(mf, 2.2), 1e-4); s = m > 0; fix[s] = 1; val[s] = R[s]
    # the old street keeps its own levels
    os.chdir(GAME + '/real/src'); from scipy.interpolate import PchipInterpolator
    HK = [(-215, -.2), (-123, .05), (-82, .3), (-42, .16), (-10, .18), (28, .22), (47, .3), (62, .5), (81, .92), (98, 1.05), (117, .7), (143, .4), (212, .6)]; bs = PchipInterpolator([sx(a) for a, _ in HK], [b for _, b in HK]); sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (v - a) / (b - a)))); DU = LineString([(61.7, -25.4), (57.2, -34.3), (47.5, -57), (35.8, -83.4), (10, -150)])
    def land(x, z):
        s, t = st(x, z); y = float(bs(s))
        if t > 6.0: k = sm(sx(19), sx(27), s) * (sm(3.4, 8.5, DU.distance(Point(x, z))) if x < 62 and s < sx(66) else 0); y += k * 3.0 * sm(6.3, 14.5, t); y += (1 - k) * .012 * (t - 6) * (1 if s > sx(-5) else .3)
        if t < -5: y -= sm(5.4, 11, -t) * (.75 if sx(-15) < s < sx(112) else .25)
        return y
    z = np.zeros((HH, HW), np.uint8); fill(z, ribbon(SA, SB, -13, 16).buffer(0), 1); blk = pickle.load(open(TMP + 'strip_d.pkl', 'rb'))['boxes']; near = np.zeros((HH, HW), np.uint8)
    for q, h in blk:
        if h == 9: fill(z, Polygon(q).buffer(1.2), 1)
    j, i = np.nonzero(z); fix[j, i] = 1; val[j, i] = [land(a + HX, c + HZ) for c, a in zip(j, i)]
    # feather the joins where the old street meets the map's roads
    e = cv2.dilate(z, np.ones((3, 3), np.uint8)); far = (fix > 0) & (z == 0); d = cv2.distanceTransform((z == 0).astype(np.uint8), cv2.DIST_L2, 5); near = far & (d < 34); jn, in_ = np.nonzero(near); zt = cKDTree(np.stack([i, j], 1)); _, kk = zt.query(np.stack([in_, jn], 1)); w = d[jn, in_] / 34; w = w * w * (3 - 2 * w); val[jn, in_] = val[jn, in_] * w + (val[j[kk], i[kk]]) * (1 - w)
    for b, i, sl, s in pads:                                                      # a floor stays level: the house moves with its ground instead of hanging over it
        q = s & (z[sl] == 0) & (d[sl] < 36)
        if q.any() and np.ptp(val[sl][q]) > .001: y = float(val[sl][q].mean()); val[sl][q] = y; b['seg'][i] = (*b['seg'][i][:2], y + .02)
    D_ = np.where(fix > 0, val - E, 0).astype(np.float32); d = np.zeros_like(D_); L = ctypes.CDLL(TMP + 'librelax.so'); L.relax.argtypes = [ctypes.c_void_p] * 3 + [ctypes.c_int] * 2 + [ctypes.c_float, ctypes.c_int]; L.relax(d.ctypes, D_.ctypes, np.ascontiguousarray(fix).ctypes, HW, HH, .004, 160); H = E + d
    # burns: a channel cut below the banks, water at a steady fall
    burns = []; solid = np.zeros((HH, HW), np.uint8); fill(solid, unary_union([G['ROAD'], G['PAVE']]).buffer(1.1), 1); dist = cv2.distanceTransform(1 - solid, cv2.DIST_L2, 5); lx, lz = np.meshgrid(np.arange(HW) + HX, np.arange(HH) + HZ)
    for l, tun, nm in NAT['burns']:
        if tun or l.length < 6: continue
        q = np.array(chaikin(list(l.coords), 3)); l = LineString(q); n = max(4, int(l.length / 1.5)); q = np.array([l.interpolate(i / n, normalized=True).coords[0][:2] for i in range(n + 1)]); h = sam(H, q)
        if h[:5].mean() < h[-5:].mean(): q, h = q[::-1], h[::-1]
        w = np.minimum.accumulate(gaussian_filter(h, 6)) - 1.15; w = gaussian_filter(w, 4); big = 1.5 if 'Duntocher' in nm or 'Humphrey' in nm else 1.25; T = cKDTree(q); x0, z0 = q.min(0) - 14; x1, z1 = q.max(0) + 14; sl = (slice(max(0, int(z0 - HZ)), int(z1 - HZ)), slice(max(0, int(x0 - HX)), int(x1 - HX)))
        if sl[0].start >= sl[0].stop or sl[1].start >= sl[1].stop: continue
        P_ = np.stack([lx[sl].ravel(), lz[sl].ravel()], 1); dd, kk = T.query(P_, distance_upper_bound=12); ok = np.isfinite(dd); hh = H[sl].ravel().copy(); t = np.clip((dd[ok] - big * .75) / 5.2, 0, 1); t = t * t * (3 - 2 * t); bed = w[kk[ok]] - .22; new = np.minimum(hh[ok], bed + (hh[ok] - bed) * t); keep = np.clip(dist[sl].ravel()[ok] / 1.5, 0, 1); hh[ok] = hh[ok] * (1 - keep) + new * keep; H[sl] = hh.reshape(H[sl].shape); burns.append((q, w, big, nm))
    gz, gx = np.mgrid[0:HH, 0:HW]; gx = gx + HX; gz = gz + HZ; bx = (slice(-112 - HZ, -45 - HZ), slice(418 - HX, 504 - HX)); from shapely import contains_xy as _cx; ins = _cx(SHELF['ter'], gx[bx], gz[bx]); Hs = H[bx]; up_ = shelf_y(gx[bx], gz[bx]); Hs[ins] = np.maximum(Hs, up_)[ins]; H[bx] = Hs
    for b, i, sl, s in pads:                                                      # the flats up there stand a step above it
        c = b['cen']
        if SHELF['ter'].contains(Point(c)): y = max(b['seg'][i][2], float(shelf_y(*c)) + .05); H[sl][s] = y - .02; b['seg'][i] = (*b['seg'][i][:2], y)
    return dict(H=H.astype(np.float32), burns=burns, blds=[b['seg'] for b in bld.BLD])
R_ = cached('height', _build); H = R_['H']; BURNS = R_['burns']
for b, s in zip(bld.BLD, R_['blds']): b['seg'] = s
_SW, _ST = SHELF['wall'], SHELF['ter']; from shapely import prepare as _prep; _prep(_ST); _SB = (418, -112, 504, -62)
def _side(x, z):
    """beside the retaining wall the ground is read on the spot's own side of it, so the step is a clean one"""
    if not (_SB[0] < x < _SB[2] and _SB[1] < z < _SB[3]): return x, z
    p = Point(x, z); d = _SW.distance(p)
    if d >= 1.5: return x, z
    q = _SW.interpolate(_SW.project(p)); ins = _ST.contains(p); vx, vz = x - q.x, z - q.y; L = math.hypot(vx, vz)
    if L < .02: return x, z
    return q.x + vx / L * 1.5, q.y + vz / L * 1.5
def hh(p):
    p = np.array(p, float); k = np.nonzero((p[:, 0] > _SB[0]) & (p[:, 0] < _SB[2]) & (p[:, 1] > _SB[1]) & (p[:, 1] < _SB[3]))[0]
    for i in k: p[i] = _side(*p[i])
    return map_coordinates(H, [p[:, 1] - HZ, p[:, 0] - HX], order=1, mode='nearest')
def h1(x, z):
    x, z = _side(x, z); i, j = x - HX, z - HZ; a, b = int(i), int(j); a = min(max(a, 0), HW - 2); b = min(max(b, 0), HH - 2); i -= a; j -= b; return float((H[b, a] * (1 - i) + H[b, a + 1] * i) * (1 - j) + (H[b + 1, a] * (1 - i) + H[b + 1, a + 1] * i) * j)
if __name__ == '__main__':
    g = np.gradient(gaussian_filter(H, .7)); sl = np.hypot(*g); print(H.min(), H.max(), 'steep', [round(float(v), 2) for v in np.percentile(sl, [50, 90, 99, 99.9])]); sh = np.clip(.55 - g[1] * .9 - g[0] * .9, 0, 1); im = np.dstack([sh * 230 + 20] * 3).astype(np.uint8)
    for q, w, b, n in BURNS: cv2.polylines(im, [np.round((q - [HX, HZ]) * 16).astype(np.int32)], False, (220, 120, 30), 2, cv2.LINE_AA, 4)
    cv2.imwrite('/tmp/h.png', im); print('segs', sum(len(b['seg']) > 1 for b in bld.BLD))

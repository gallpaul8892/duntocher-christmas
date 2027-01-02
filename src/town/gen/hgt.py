"""The lie of the land on a 1-unit grid: survey heights, flattened under roads and houses, running smoothly between."""
from base import *; import bld, cv2, ctypes
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree
HX, HZ, HW, HH = -2784, -864, 4896, 3864
def fill(im, poly, v, sh=4):
    for g in (poly.geoms if hasattr(poly, 'geoms') else [poly]):
        if g.is_empty or g.geom_type != 'Polygon': continue
        f = lambda r: np.round((np.array(r.coords)[:, :2] - [HX, HZ]) * (1 << sh)).astype(np.int32); cv2.fillPoly(im, [f(g.exterior)] + [f(r) for r in g.interiors], v, cv2.LINE_8, sh)
# retaining walls seen in the street pictures: the line of each (just behind the pavement), the ground it holds up, its name, how far behind the survey is read, the least it stands up
def _tw(pts, side, name, back=3.2, lift=.35):
    l = LineString(pts); n = l.parallel_offset(7., side); c = list(n.coords); c = c if np.hypot(*(np.array(c[0]) - pts[0])) < np.hypot(*(np.array(c[-1]) - pts[0])) else c[::-1]; return l, Polygon(list(pts) + c[::-1]).buffer(0), name, back, lift
TWALL = [_tw([(-2.75, -236.), (-4.4, -226.), (-5.7, -214.), (-6.3, -202.), (-6.6, -197.)], 'right', 'farm'),
         _tw([(168.6, -90.4), (174., -92.7), (180., -95.), (186., -97.1), (192., -99.2), (196., -100.6)], 'right', 'fal', 2.6, .85), _tw([(149., -81.3), (153., -83.2), (156.6, -85.0)], 'right', 'fal', 2.6, .6),
         _tw([(230., -109.7), (246., -113.7), (262., -117.5), (278., -121.4), (294., -125.1), (310., -128.6), (326., -131.4)], 'right', 'low', 1.6, .34)]
OLDB = os.path.join(ROOT, 'tmp_old/'); OX, OZ = -704, -864                      # the first town's levels, kept as they were built
def _survey():
    """the laser survey on a 1-unit grid, run into the first town's own levels along the join. Returns ground, weight of the old levels, the old levels"""
    import lid; from shapely import contains_xy; u = (np.arange(HW) + HX - lid.LX) / 2 - .5; v = (np.arange(HH) + HZ - lid.LZ) / 2 - .5; g = lid.GD; ok = np.isfinite(g); f = np.where(ok, g, 0).astype(np.float32); mx, my = np.meshgrid(u.astype(np.float32), v.astype(np.float32)); E = cv2.remap(f, mx, my, cv2.INTER_LINEAR, borderValue=0.); K = cv2.remap(ok.astype(np.float32), mx, my, cv2.INTER_LINEAR, borderValue=0.); E = np.where(K > .99, E / np.maximum(K, .01), np.nan)
    h = lid.HI.astype(np.float32).copy(); h[h < -900] = .4; hu = (np.arange(HW) + HX + 3600) / 24 - .5; hv = (np.arange(HH) + HZ + 3000) / 24 - .5; mx, my = np.meshgrid(hu.astype(np.float32), hv.astype(np.float32)); C = cv2.remap(h, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); C = gaussian_filter(C, 11); m = np.isfinite(E); d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5); w = np.clip(d / 20, 0, 1); E = np.where(m, np.nan_to_num(E) * w + C * (1 - w), C); E = gaussian_filter((E - 57.5) * S, .8).astype(np.float32)
    H0 = pickle.load(open(OLDB + 'height.pkl', 'rb'))['H']; Ho = E.copy(); Ho[OZ - HZ:OZ - HZ + H0.shape[0], OX - HX:OX - HX + H0.shape[1]] = H0
    # the first street was modelled at a level of its own, some 2 units above the survey. It stays as it is, and the land about it comes up to meet it and then eases back to the survey
    from scipy.ndimage import distance_transform_edt as edt; sm = lambda t: (lambda t: t * t * (3 - 2 * t))(np.clip(t, 0, 1)); z = np.zeros((HH, HW), np.uint8); fill(z, unary_union([ribbon(SA, SB, -13, 16).buffer(0)] + [b['poly'].buffer(1.5) for b in bld.BLD if b['kind'] == 'old']), 1)
    sl = (slice(-HZ - 400, -HZ + 400), slice(-HX - 420, -HX + 440)); zs = z[sl] > 0; df = np.where(zs, Ho[sl] - E[sl], 0).astype(np.float32); f0 = gaussian_filter(df, 12) / np.maximum(gaussian_filter(zs.astype(np.float32), 12), 1e-4); d, ix = edt(~zs, return_indices=True); up = gaussian_filter(f0[ix[0], ix[1]], 10) * (1 - sm(d / 170)); E = E.copy(); E[sl] += up
    w = np.zeros((HH, HW), np.float32); w[sl] = 1 - sm(d / 11); w[w > .9995] = 1; return (E * (1 - w) + Ho * w).astype(np.float32), w, Ho
def _relax(E, fix, val, it=160):
    D_ = np.ascontiguousarray(np.where(fix > 0, val - E, 0).astype(np.float32)); d = np.zeros_like(D_); L = ctypes.CDLL(TMP + 'librelax.so'); L.relax.argtypes = [ctypes.c_void_p] * 3 + [ctypes.c_int] * 2 + [ctypes.c_float, ctypes.c_int]; L.relax(d.ctypes, D_.ctypes, np.ascontiguousarray(fix).ctypes, HW, HH, .004, it); return E + d
def _build():
    import time, cbspan as SP; t0 = time.time(); say = lambda *a: print(f'{time.time() - t0:.0f}s', *a, flush=True); E, w, Ho = _survey(); say('survey'); sam = lambda F, p: map_coordinates(F, [np.asarray(p)[:, 1] - HZ, np.asarray(p)[:, 0] - HX], order=1, mode='nearest'); G = ground_polys(); fix, val = np.zeros((HH, HW), np.uint8), np.zeros((HH, HW), np.float32); fix[w >= 1] = 1; val[w >= 1] = Ho[w >= 1]
    ob = {b['id']: b for b in []}; OB = pickle.load(open(OLDB + 'bld.pkl', 'rb')); OS = pickle.load(open(OLDB + 'height.pkl', 'rb'))['blds']; oseg = {(b['id'], round(b['cen'][0], 1)): s for b, s in zip(OB, OS)}; pads = []; wat = lambda x, z: float(w[int(np.clip(z - HZ, 0, HH - 1)), int(np.clip(x - HX, 0, HW - 1))])
    for b in bld.BLD:
        L, Wd, u, c = b['L'], b['W'], b['u'], b['cen']; k = b['kind']; s = oseg.get((b['id'], round(c[0], 1)))
        if s is not None and wat(*c) >= .999: b['seg'] = s; continue
        ends = sam(E, [c - u * L / 2, c + u * L / 2]); drop = abs(ends[1] - ends[0]); n = 1
        if not k.startswith('sp_') and k not in ('longhall', 'lockup', 'barn', 'pavil', 'flathall', 'point4', 'shed', 'cblock', 'cwork', 'cretail', 'ctower', 'cchurch', 'ctank', 'croof', 'clock') and b['fill'] > .8 and L / S > 13: per = {'flats3': 17., 'bryson': 16., 'turq': 15., 'old4': 16., 'craigpark': 17., 'turn': 15., 'white90': 15., 'agflat': 24., 'ctene': 15.5, 'cflat': 16., 'cmod': 16.}.get(k, 7.); n = max(1, min(int(round(L / S / per)), int(round(drop / (.30 if per < 10 else .5))) + 1))
        b['seg'] = []; v = np.array([-u[1], u[0]]); cut = [-L / 2 + L * i / n for i in range(n + 1)]
        for i in range(n):
            a, e = cut[i], cut[i + 1]; q = [c + u * t + v * o for t in np.linspace(a, e, 5) for o in (-Wd / 2, 0, Wd / 2)]; y = float(np.median(sam(E, q))); b['seg'].append((a, e, y)); m = np.zeros((HH, HW), np.uint8) if 0 else None; q = [tuple(c + u * t + v * o) for t, o in ((a, -Wd / 2 - .5), (e, -Wd / 2 - .5), (e, Wd / 2 + .5), (a, Wd / 2 + .5))]; pg = Polygon(q).intersection(b['poly'].buffer(.6)); x0, z0, x1, z1 = map(int, pg.bounds); X0_, Z0_ = max(0, x0 - HX - 2), max(0, z0 - HZ - 2); X1_, Z1_ = min(HW, x1 - HX + 3), min(HH, z1 - HZ + 3); m = np.zeros((Z1_ - Z0_, X1_ - X0_), np.uint8)
            if m.size == 0: continue
            for g in (pg.geoms if hasattr(pg, 'geoms') else [pg]):
                if g.geom_type == 'Polygon' and not g.is_empty: cv2.fillPoly(m, [np.round((np.array(g.exterior.coords)[:, :2] - [HX + X0_, HZ + Z0_]) * 16).astype(np.int32)], 1, cv2.LINE_8, 4)
            sl = (slice(Z0_, Z1_), slice(X0_, X1_)); s_ = (m > 0) & (fix[sl] == 0); fix[sl][s_] = 1; val[sl][s_] = y; pads.append((b, i, sl, s_))
    say('pads', len(pads))
    # streets and paths: level across, the survey's fall along, evened out; railway the same
    pts, pv = [], []; LV = [(r['line'], 7) for r in ROADS if not r['br'] and not r['tun']] + [(l, 4) for h, l, s in P['paths']] + [(r['line'], 9) for r in RAIL if not r['br'] and not r['tun']]
    for l, sg in LV:
        n = max(2, int(l.length)); q = np.array([l.interpolate(i / n, normalized=True).coords[0][:2] for i in range(n + 1)]); h = sam(E, q); k = h.copy()
        if n > 6: k = gaussian_filter(h, min(sg, n / 6), mode='nearest'); k[0], k[-1] = h[0] * .5 + k[0] * .5, h[-1] * .5 + k[-1] * .5
        pts.append(q); pv.append(k)
    for g, l, d0, d1, a, e, kd, i in SP.CORR:                                  # under a bridge the lower way keeps its own level
        n = max(3, int((d1 - d0) / .7)); q = np.array([l.interpolate(np.clip(d0 + (d1 - d0) * j / n, 0, l.length)).coords[0][:2] for j in range(n + 1)]); hh_ = SP.Y_(np.linspace(a, e, n + 1)); in_ = [g.buffer(1.).contains(Point(p)) for p in q]; pts.append(q[in_]); pv.append(hh_[in_])
    pts, pv = np.concatenate(pts), np.concatenate(pv); under = unary_union([g for g, *_ in SP.CORR]); m = np.zeros((HH, HW), np.uint8)
    for q in (G['PATH'], G['PAVE'], G['ROAD'], RAILP, under): fill(m, q.buffer(.35), 1)
    mu = np.zeros((HH, HW), np.uint8); fill(mu, under.buffer(.3), 1); m[w >= 1] = 0; T = cKDTree(pts); j, i = np.nonzero(m); _, k = T.query(np.stack([i + HX, j + HZ], 1)); R = np.zeros((HH, HW), np.float32); R[j, i] = pv[k]; mf = m.astype(np.float32)
    a_ = (m > 0) & (mu == 0); mf = a_.astype(np.float32); R1 = gaussian_filter(np.where(a_, R, 0), 2.2) / np.maximum(gaussian_filter(mf, 2.2), 1e-4); fix[a_] = 1; val[a_] = R1[a_]
    if mu.any(): c_ = [(g, l, d0, d1, a, e, kd) for g, l, d0, d1, a, e, kd, i in SP.CORR]; U_ = np.concatenate([np.array([[*l.interpolate(np.clip(d0 + (d1 - d0) * j / 40, 0, l.length)).coords[0][:2], SP.Y_(a + (e - a) * j / 40)] for j in range(41)]) for g, l, d0, d1, a, e, kd in c_]); TU = cKDTree(U_[:, :2]); j, i = np.nonzero(mu); _, k = TU.query(np.stack([i + HX, j + HZ], 1)); fix[j, i] = 1; val[j, i] = U_[k, 2]
    say('streets'); H = _relax(E, fix, val); H[w >= 1] = Ho[w >= 1]; say('relaxed')
    for l, ter, n_, back, lift in TWALL:                                     # where a wall holds the gardens up above the pavement
        n = max(4, int(l.length)); q = np.array([l.interpolate(i / n, normalized=True).coords[0][:2] for i in range(n + 1)]); t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; nn = np.stack([-t[:, 1], t[:, 0]], 1); nn = nn if ter.contains(Point(q[n // 2] + nn[n // 2] * 1.5)) else -nn
        lo_ = sam(H, q - nn * 1.2); lv = gaussian_filter(np.minimum(np.maximum(np.max([sam(E, q + nn * o) for o in (back, back + 1)], 0), lo_ + lift), lo_ + dict(farm=1.42, fal=.98, low=.5).get(n_, 1.2)), 3, mode='nearest'); x0, z0, x1, z1 = ter.bounds; sl_ = (slice(int(z0 - HZ) - 1, int(z1 - HZ) + 2), slice(int(x0 - HX) - 1, int(x1 - HX) + 2)); gz_, gx_ = np.mgrid[sl_[0], sl_[1]]; P_ = np.stack([gx_.ravel() + HX, gz_.ravel() + HZ], 1).astype(float); dd, kk = cKDTree(q).query(P_); from shapely import contains_xy; ins = contains_xy(ter, P_[:, 0], P_[:, 1]) & (dd < back + .8); k_ = 1 - np.clip((dd - back + 1.) / 1.8, 0, 1); h_ = H[sl_].ravel().copy(); h_ = np.where(ins & (fix[sl_].ravel() == 0), h_ * (1 - k_) + np.maximum(h_, lv[kk]) * k_, h_); H[sl_] = h_.reshape(H[sl_].shape)
    # quays: the land runs level right up to the wall. Then the land's own level is carried a little way out over the water, so the wall has something to stand against (the bed itself is drawn separately)
    from scipy.ndimage import distance_transform_edt as _edt
    ry_ = (WLV - 57.5) * S; m = np.zeros((HH, HW), np.uint8); fill(m, RIVER, 1); do = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5); near_ = (m > 0) | (do < 5.); ix_ = _edt(near_, return_distances=False, return_indices=True); src = H[ix_[0], ix_[1]]; lift_ = (m == 0) & (do < 5.) & (src > ry_ + 1.5 * S) & (fix == 0); H = np.where(lift_, np.maximum(H, src), H); del ix_, src
    # standing water: the bed under it, the bank just above it
    for q, lv, kd in CWATER:
        x0, z0, x1, z1 = q.bounds; sl = (slice(max(0, int(z0 - HZ) - 6), int(z1 - HZ) + 7), slice(max(0, int(x0 - HX) - 6), int(x1 - HX) + 7)); m = np.zeros((HH, HW), np.uint8) if 0 else np.zeros(H[sl].shape, np.uint8); off_ = [HX + sl[1].start, HZ + sl[0].start]; cv2.fillPoly(m, [np.round((np.array(r.coords)[:, :2] - off_) * 16).astype(np.int32) for r in [q.exterior, *q.interiors]], 1, cv2.LINE_8, 4); y = (lv - 57.5) * S; di = cv2.distanceTransform(m, cv2.DIST_L2, 5); do = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5); h = H[sl]; h = np.where(m > 0, np.minimum(h, y - .1 - np.minimum(1.1, di * .55)), h); fr = (m == 0) & (do < 3.2) & (fix[sl] == 0); h = np.where(fr, np.maximum(h, y + .16), h); ed = (m > 0) & (di < 2.6); ii = _edt(m > 0, return_distances=False, return_indices=True); h = np.where(ed, h[ii[0], ii[1]], h); H[sl] = h
    ry = (WLV - 57.5) * S; m = np.zeros((HH, HW), np.uint8); fill(m, RIVER, 1); di = cv2.distanceTransform(m, cv2.DIST_L2, 5); do = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5); H = np.where((m > 0) & (w < .5), np.minimum(H, ry + .25 - np.minimum(3., di * .22)), H); H = np.where((m == 0) & (do < 6) & (fix == 0), np.maximum(H, ry + .3), H).astype(np.float32); ix_ = _edt(m > 0, return_distances=False, return_indices=True); H = np.where((m > 0) & (di < 2.6), H[ix_[0], ix_[1]], H); del ix_; say('water')
    # the burns
    burns = list(pickle.load(open(OLDB + 'height.pkl', 'rb'))['burns']); burns = [b for b in burns if wat(*b[0].mean(0)) > .5]; solid = np.zeros((HH, HW), np.uint8); fill(solid, unary_union([G['ROAD'], G['PAVE'], RAILP]).buffer(1.1), 1); dist = cv2.distanceTransform(1 - solid, cv2.DIST_L2, 5); from scipy.ndimage import minimum_filter1d
    for l, tun, nm in NAT['burns']:
        if tun or l.length < 6 or 'Canal' in nm or 'River Clyde' in nm or not FULL.intersects(l): continue
        q = np.array(chaikin(list(l.coords), 2)); l = LineString(q); n = max(4, int(l.length / 1.5)); q = np.array([l.interpolate(i / n, normalized=True).coords[0][:2] for i in range(n + 1)]); ok = np.array([wat(*p) < .5 and FULL.contains(Point(p)) for p in q])
        if ok.mean() < .5: continue
        q = q[ok]; h = sam(H, q); 
        if len(q) < 5: continue
        if h[:5].mean() < h[-5:].mean(): q, h = q[::-1], h[::-1]
        ws = np.minimum.accumulate(gaussian_filter(h, 4)) - .28; ws = gaussian_filter(ws, 3); big = 1.5 if any(z in nm for z in ('Duntocher', 'Yoker')) else 1.05; T = cKDTree(q); x0, z0 = q.min(0) - 14; x1, z1 = q.max(0) + 14; sl = (slice(max(0, int(z0 - HZ)), int(z1 - HZ)), slice(max(0, int(x0 - HX)), int(x1 - HX)))
        if sl[0].start >= sl[0].stop or sl[1].start >= sl[1].stop: continue
        gz_, gx_ = np.mgrid[sl[0], sl[1]]; P_ = np.stack([gx_.ravel() + HX, gz_.ravel() + HZ], 1); dd, kk = T.query(P_, distance_upper_bound=9); ok = np.isfinite(dd); hh = H[sl].ravel().copy(); t = np.clip((dd[ok] - big * .75) / 4., 0, 1); t = t * t * (3 - 2 * t); bed = ws[kk[ok]] - .22; new = np.minimum(hh[ok], bed + (hh[ok] - bed) * t); keep = np.clip(dist[sl].ravel()[ok] / 2.2, 0, 1); hh[ok] = hh[ok] * (1 - keep) + new * keep; H[sl] = hh.reshape(H[sl].shape); burns.append((q, ws, big, nm))
    say('burns', len(burns)); return dict(H=H.astype(np.float32), burns=burns, blds=[b['seg'] for b in bld.BLD])
R_ = cached('height', _build); H = R_['H']; BURNS = R_['burns']
def _lower(B):
    """keeps each burn in the bottom of its own channel: where the surveyed line of the water stands above the bed, or off to one side of it, it is brought down and across"""
    from scipy.ndimage import gaussian_filter1d as gs; o = []
    for q, w, b, n in B:
        q = np.array(q, float); w = np.array(w, float)
        if len(q) < 8: o.append((q, w, b, n)); continue
        t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9; v = np.stack([-t[:, 1], t[:, 0]], 1); D = np.arange(-4., 4.01, .5); Z = np.array([[float(h1(*(q[i] + v[i] * d))) for d in D] for i in range(len(q))]); Z = gs(Z, 2, axis=0); k = (Z + .05 * np.abs(D)).argmin(1); low = Z.min(1); up = w - low > .55
        if up.any(): m = gs(up.astype(float), 3) ; sh = gs(np.where(up, D[k], 0.), 4) * np.clip(m * 1.6, 0, 1); q = q + v * sh[:, None]; w = w * (1 - np.clip(m * 1.8, 0, 1)) + np.minimum(w, low + .24) * np.clip(m * 1.8, 0, 1); w = gs(w, 1.5); w = np.minimum(w, low + .5)
        o.append((q, w, b, n))
    return o
for b, s in zip(bld.BLD, R_['blds']): b['seg'] = s
for b in bld.BLD:                                                               # one added since the survey was levelled stands on the ground in front of it
    if 'seg' not in b: q = b['cen'] + b['d'] * (b['ext'] + 2.5); b['seg'] = [(-b['L'] / 2, b['L'] / 2, float(H[int(q[1] - HZ), int(q[0] - HX)]))]
def _repad(ids, x0, z0, x1, z1):
    """a few buildings put at a level of their own after the survey was levelled: every one stands at the street in front of it, and the ground between is run smoothly again"""
    G = ground_polys(); bx = sbox(x0, z0, x1, z1); sl = (slice(z0 - HZ, z1 - HZ), slice(x0 - HX, x1 - HX)); h = H[sl].astype(float).copy(); gx, gz = np.meshgrid(np.arange(x0, x1, 1.), np.arange(z0, z1, 1.)); from shapely import contains_xy as cxy; hard = unary_union([G['ROAD'].intersection(bx), G['PAVE'].intersection(bx)]).buffer(.4); fix = cxy(hard, gx, gz); fix[0], fix[-1], fix[:, 0], fix[:, -1] = True, True, True, True; B_ = [b for b in bld.BLD if b['id'] in ids]
    for b in bld.BLD:
        if b['id'] not in ids and b['poly'].intersects(bx): fix |= cxy(b['poly'].buffer(.6), gx, gz)
    T = cKDTree(np.stack([gx[fix], gz[fix]], 1)); vf = h[fix]
    for b in B_: q = b['cen'] + b['d'] * (b['ext'] + 2.5); k = T.query(q)[1]; y = float(vf[k]) + .06; b['seg'] = [(-b['L'] / 2, b['L'] / 2, y)]
    for b in sorted(B_, key=lambda b: -b['seg'][0][2]): m = cxy(b['poly'].buffer(.9), gx, gz) & ~cxy(hard, gx, gz); h[m] = b['seg'][0][2]; fix |= m
    for _ in range(900): n = h.copy(); n[1:-1, 1:-1] = (h[:-2, 1:-1] + h[2:, 1:-1] + h[1:-1, :-2] + h[1:-1, 2:]) / 4; h = np.where(fix, h, n)
    H[sl] = h.astype(H.dtype)
_repad((1389917115, 1389917116, 9100000101, 9100000102, 9100000103, 9100000104, 9100000105, 9100000106), -1722, 222, -1632, 292)
_SW, _ST = SHELF['wall'], SHELF['ter']; from shapely import prepare as _prep; _prep(_ST); _SB = (418, -112, 504, -62)
_WL = [(_SW, _ST, _SB)] + [(l, t, (l.bounds[0] - 1.6, l.bounds[1] - 1.6, l.bounds[2] + 1.6, l.bounds[3] + 1.6)) for l, t, *_ in TWALL]; [_prep(t) for _, t, _ in _WL]
def _side(x, z):
    """beside a retaining wall the ground is read on the spot's own side of it, so the step is a clean one"""
    for W_, T_, B_ in _WL:
        if not (B_[0] < x < B_[2] and B_[1] < z < B_[3]): continue
        p = Point(x, z); d = _W_d(W_, p)
        if d >= 1.5: continue
        q = W_.interpolate(W_.project(p)); ins = T_.contains(p); vx, vz = x - q.x, z - q.y; L = math.hypot(vx, vz)
        if L < .02: return x, z
        return q.x + vx / L * 1.5, q.y + vz / L * 1.5
    return x, z
_W_d = lambda l, p: l.distance(p)
def hh(p):
    p = np.array(p, float); k = np.nonzero(np.any([(p[:, 0] > b[0]) & (p[:, 0] < b[2]) & (p[:, 1] > b[1]) & (p[:, 1] < b[3]) for _, _, b in _WL], 0))[0]
    for i in k: p[i] = _side(*p[i])
    return map_coordinates(H, [p[:, 1] - HZ, p[:, 0] - HX], order=1, mode='nearest')
def h1(x, z):
    x, z = _side(x, z); i, j = x - HX, z - HZ; a, b = int(i), int(j); a = min(max(a, 0), HW - 2); b = min(max(b, 0), HH - 2); i -= a; j -= b; return float((H[b, a] * (1 - i) + H[b, a + 1] * i) * (1 - j) + (H[b + 1, a] * (1 - i) + H[b + 1, a + 1] * i) * j)
if __name__ == '__main__':
    g = np.gradient(gaussian_filter(H, .7)); sl = np.hypot(*g); print(H.min(), H.max(), 'steep', [round(float(v), 2) for v in np.percentile(sl, [50, 90, 99, 99.9])]); sh = np.clip(.55 - g[1] * .9 - g[0] * .9, 0, 1); im = np.dstack([sh * 230 + 20] * 3).astype(np.uint8)
    for q, w, b, n in BURNS: cv2.polylines(im, [np.round((q - [HX, HZ]) * 16).astype(np.int32)], False, (220, 120, 30), 2, cv2.LINE_AA, 4)
    cv2.imwrite('/tmp/h.png', im); print('segs', sum(len(b['seg']) > 1 for b in bld.BLD))
BURNS = _lower(BURNS)

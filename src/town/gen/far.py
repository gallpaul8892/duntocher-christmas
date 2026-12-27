"""The whole town in low detail, always loaded: plain lit houses, the lie of the land with a picture on it, every tree, and the hills behind."""
import os, sys, gzip, json
from genall import TILES
from base import *; import hgt, cv2, bake as BK
from tile import GCOL
from shapely import contains_xy
NIGHT = os.environ.get('MODE') == 'night'; M_ = 'n' if NIGHT else 'd'; KH = .082
def raster(polys, k, x0, z0, w, h):
    im = np.zeros((h, w, 3), np.float32)
    for g, c in polys:
        m = np.zeros((h, w), np.uint8)
        for q in (g.geoms if hasattr(g, 'geoms') else [g]):
            if q.geom_type != 'Polygon' or q.is_empty: continue
            f = lambda r: np.round((np.array(r.coords)[:, :2] - [x0, z0]) * k * 16).astype(np.int32); cv2.fillPoly(m, [f(q.exterior)] + [f(r) for r in q.interiors], 255, cv2.LINE_AA, 4)
        a = m[..., None].astype(np.float32) / 255; im = im * (1 - a) + np.float32(c) * a
    return im
K = 1.5; FX, FZ, FW, FH = hgt.HX, hgt.HZ, hgt.HW, hgt.HH; w, h = int(FW * K), int(FH * K); G = ground_polys()
alb = raster([(sbox(FX, FZ, FX + FW, FZ + FH), (.075, .110, .033)), (NAT['green'], (.07, .112, .030)), (NAT['wood'], (.055, .062, .030)), (unary_union([p for p, s in NAT['pitch']] or [Polygon()]), (.075, .125, .03)), (G['PATH'], GCOL['pave']), (G['TRAIL'], (.13, .11, .085)), (G['PAVE'], GCOL['pave']), (G['ROAD'], GCOL['road'])], K, FX, FZ, w, h)
rg = np.random.default_rng(2); nz = sum(a * cv2.resize(rg.random((max(2, h // s), max(2, w // s))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) for s, a in ((90, .5), (30, .3), (9, .2)))[..., None]
gy, gx = np.gradient(hgt.H); N = np.stack([-gx, np.ones_like(gx), -gy], -1); N /= np.linalg.norm(N, axis=2)[..., None]; N = cv2.resize(N, (w, h), interpolation=cv2.INTER_LINEAR); wood = raster([(NAT['wood'], (1, 1, 1))], K, FX, FZ, w, h)[..., :1]; road = raster([(G['ROAD'], (1, 1, 1))], K, FX, FZ, w, h)[..., :1]
E = (BK.HOR * .85 + np.maximum(0, N @ BK.SUN)[..., None] * BK.SUNC).astype(np.float32); cov = 1 - .55 * road; tile_ok = np.zeros((h, w), np.float32); V, C, I, TR = [], [], [], []; n0 = 0; TI = []
for (i, j) in TILES:
    p = TMP + f'far_{i}_{j}_{M_}.pkl'
    if not os.path.exists(p): continue
    d = pickle.load(open(p, 'rb')); s = int(TS * K); m = (153 - 144) // 2; ge = cv2.resize(d['ge'], (int(round(102 * K)),) * 2, interpolation=cv2.INTER_AREA); o = int(round(3 * K)); x, z = int(round((X0 + i * TS - FX) * K)), int(round((Z0 + j * TS - FZ) * K)); sl = (slice(z, z + s), slice(x, x + s)); E[sl] = ge[o:o + s, o:o + s]
    if d['mk'] is not None: mk = cv2.resize(d['mk'], (int(round(102 * K)),) * 2, interpolation=cv2.INTER_AREA)[o:o + s, o:o + s]; cov[sl] = np.clip((mk[..., :1] - .16) / .5, 0, 1)
    V.append(d['V']); C.append(d['C']); I.append(d['I'] + n0); n0 += len(d['V']); TI += [(i, j)] * len(d['V']); TR += [(*t, i, j) for t in d['tree']]
alb = alb * (.82 + .36 * nz)
if NIGHT: snow = np.array([.76, .78, .82]) * (.93 + .14 * nz) * (1 - .30 * wood); alb = alb * .5 * (1 - cov) + snow * cov
col = np.clip(alb * E, 0, None); SC = .9 if NIGHT else 1.6; im = np.clip(np.sqrt(col / SC) * 255 + rg.random(col.shape) - .5, 0, 255).astype(np.uint8); cv2.imwrite(OUT + f'ground_{M_}.webp', im[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 86]); print('ground', im.shape, os.path.getsize(OUT + f'ground_{M_}.webp') // 1024, 'KB')
buf = bytearray(); H = dict(sc=SC, rect=[FX, FZ, FW, FH])
def put(a):
    while len(buf) % 4: buf.append(0)
    o = len(buf); buf.extend(np.ascontiguousarray(a).tobytes()); return o
V, C, I, TI = np.concatenate(V), np.concatenate(C), np.concatenate(I), np.array(TI); LO = np.array([-720., -20., -880.]); R = np.zeros(len(V), dtype=[('p', '<u2', 4)]); R['p'][:, :3] = np.clip(np.round((V - LO) / 2400 * 65535), 0, 65535); R['p'][:, 3] = TI[:, 0] * 256 + TI[:, 1]; c8 = np.zeros((len(V), 4), np.uint8); c8[:, :3] = np.clip(np.sqrt(np.clip(C, 0, None) / SC) * 255 + .5, 0, 255); H['b'] = [put(R), put(c8), len(V), put(I.astype(np.uint32)), I.size]; print('faces', len(I))
# the land: finer where people live
st_ = 8; xs, zs = np.arange(FX, FX + FW + 1, st_), np.arange(FZ, FZ + FH + 1, st_); gx, gz = np.meshgrid(xs, zs); y = hgt.hh(np.stack([gx.ravel(), gz.ravel()], 1)); H['land'] = [len(xs), len(zs), st_, put(np.clip(np.round((y + 20) * 500), 0, 65535).astype(np.uint16))]
T = np.array([(t[1], t[2], t[3], t[4]) for t in TR], np.float32); enc = lambda v: np.clip(np.round(np.sqrt(np.clip(v, 0, None) / 1.6) * 255), 0, 255).astype(np.uint8); A = np.zeros((len(TR), 12), np.uint8); 
for q, t in enumerate(TR): A[q, 0] = t[0]; A[q, 1:4] = enc(np.array(t[5:8])); A[q, 4:7] = enc(np.array(t[8:11])); A[q, 7] = int(t[11] * 255); A[q, 8] = t[12]; A[q, 9] = t[13]
H['tree'] = [put(T), put(A), len(TR)]; print('trees', len(TR))
# a list of streets for the name banners, and the edge of the playable ground
H['tiles'] = [[i, j] for i, j in TILES if os.path.exists(OUT + f't_{i}_{j}_{M_}.bin')]; LL = []
for i, j in TILES:
    q = TMP + f'g_{i}_{j}_{M_}.pkl'
    if os.path.exists(q): LL += [[round(float(v), 2) for v in l] for l in pickle.load(open(q, 'rb'))['lamps']]
H.update(lamp=LL, sun=BK.SUN.tolist(), am=2.4 if NIGHT else 1.6, lampI=BK.LAMPI, lampC=BK.LAMPC.tolist()); H['play'] = [[round(a, 1), round(b, 1)] for a, b in PLAY.exterior.coords[:-1]]; names = {}
for r in ROADS:
    if r['name'] and r['name'] != 'Great Western Road' and r['line'].intersects(PLAY): names.setdefault(r['name'], []).append([[round(a), round(b)] for a, b in r['line'].simplify(1.5).coords])
H['roads'] = names; head = json.dumps(H, separators=(',', ':')).encode(); head += b' ' * (-(len(head) + 4) % 4); z = gzip.compress(np.uint32([len(head)]).tobytes() + head + bytes(buf), 9); open(OUT + f'far_{M_}.bin', 'wb').write(z); print('far', len(z) // 1024, 'KB')

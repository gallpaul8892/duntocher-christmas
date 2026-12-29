"""Trees, hedges and hard ground in Clydebank, found in the laser survey and the photographs from the air (looked at, never used as pictures)."""
from base import *; import lid, cv2
from scipy.ndimage import gaussian_filter, maximum_filter, label, median_filter
def _trees():
    import bld
    nd = lid.nd_at; st = .75; x0, z0, x1, z1 = -2690., -768., 1826., 2690.; nx, nz = int((x1 - x0) / st), int((z1 - z0) / st); out = []; BM = np.zeros((nz, nx), np.uint8); f = lambda c: np.round((np.array(c)[:, :2] - [x0, z0]) / st * 16).astype(np.int32)
    for b in bld.BLD: cv2.fillPoly(BM, [f(b['poly'].buffer(.8).exterior.coords)], 1, cv2.LINE_8, 4)
    for b in P['BL'].geoms if hasattr(P['BL'], 'geoms') else [P['BL']]: cv2.fillPoly(BM, [f(b.buffer(.5).exterior.coords)], 1, cv2.LINE_8, 4)
    H = np.zeros((nz, nx), np.float32); X = x0 + (np.arange(nx) + .5) * st
    for a in range(0, nz, 400): Z = z0 + (np.arange(a, min(nz, a + 400)) + .5) * st; gx, gz = np.meshgrid(X, Z); H[a:a + 400] = np.nan_to_num(nd(gx.ravel(), gz.ravel())).reshape(gx.shape)
    H[BM > 0] = 0; H[H > 34] = 0; Hs = gaussian_filter(H, 1.15); m5, m9, m15 = (maximum_filter(Hs, footprint=cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)) > 0) for k in (5, 9, 13)); pk = (Hs > 1.7) & np.where(H < 5, Hs >= m5 - 1e-6, np.where(H < 11, Hs >= m9 - 1e-6, Hs >= m15 - 1e-6)); jj, ii = np.nonzero(pk); veg = (H > 1.5).astype(np.float32); cov = cv2.boxFilter(veg, -1, (5, 5)); area = cv2.boxFilter(veg, -1, (9, 9)) * 81 * (st / S) ** 2
    for j, i in zip(jj, ii):
        h = float(H[max(0, j - 1):j + 2, max(0, i - 1):i + 2].max())
        if h < 2.6 or cov[j, i] < .42: continue
        c = Hs[j, i]; r = 1
        while r < 14:                                                           # how far out the crown keeps above half its height
            q = [Hs[min(nz - 1, max(0, j + int(round(r * math.sin(a))))), min(nx - 1, max(0, i + int(round(r * math.cos(a)))))] for a in np.linspace(0, 6.283, 9)[:-1]]
            if np.median(q) < .55 * c: break
            r += 1
        out.append((x0 + (i + .5) * st, z0 + (j + .5) * st, r * st, h))
    return out
TREES = cached('cbtrees', _trees)
def along(p, q, w=.5, n=None):
    """median height of what stands along a line, metres"""
    p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); n = n or max(3, int(L / .6)); t = np.linspace(.08, .92, n)[:, None]; v = np.array([-(q - p)[1], (q - p)[0]]) / (L + 1e-9); P_ = np.concatenate([p + (q - p) * t + v * o for o in (-w, 0, w)]); h = np.nan_to_num(lid.nd_at(P_[:, 0], P_[:, 1])).reshape(3, -1).max(0); return h
AOX, AOZ = -672 - 21 * 96, -768
def _hard():
    """yards, car parks, paved courts: grey in the photographs, low in the survey, and not already a street, a path or a house"""
    from shapely import affinity; A = cv2.imread(GAME + '/cb/air.webp').astype(np.float32); A = cv2.GaussianBlur(A, (0, 0), .7); b, g, r = A[..., 0], A[..., 1], A[..., 2]; h_, w_ = g.shape; m = (r + g + b) / 3; ex = (2 * g - r - b) / (m + 12); bs = (b - r) / (m + 12)
    X, Z = np.meshgrid(AOX + np.arange(w_) + .5, AOZ + np.arange(h_) + .5); nd = np.nan_to_num(lid.nd_at(X.ravel(), Z.ravel())).reshape(h_, w_); hard = (ex < .055) & (m > 62); dark = m <= 62; tall = nd > 2.6; k = hard.astype(np.float32); w = (~(dark | tall)).astype(np.float32); K = cv2.GaussianBlur(k * w, (0, 0), 1.6) / np.maximum(cv2.GaussianBlur(w, (0, 0), 1.6), .02); M = np.where(dark | tall, K > .6, hard)
    G = ground_polys(); known = np.zeros((h_, w_), np.uint8); f = lambda c: np.round((np.array(c)[:, :2] - [AOX, AOZ]) * 16).astype(np.int32)
    def fill(im, q, v):
        for z in (q.geoms if hasattr(q, 'geoms') else [q]):
            if z.geom_type == 'Polygon' and not z.is_empty: cv2.fillPoly(im, [f(z.exterior.coords)] + [f(e.coords) for e in z.interiors], v, cv2.LINE_8, 4)
    for q in (G['ROAD'], G['PAVE'], G['PATH'], P['BL']): fill(known, q, 1)
    N = (M | (known > 0)).astype(np.uint8); N = cv2.morphologyEx(N, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))); N = cv2.morphologyEx(N, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))); up = cv2.resize(N.astype(np.float32), None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR); up = (cv2.GaussianBlur(up, (0, 0), 1.7) > .5).astype(np.uint8); cs, hr = cv2.findContours(up, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); out = []
    for q, (nx, pv, ch, pa) in zip(cs, hr[0]):
        if pa >= 0 or len(q) < 8: continue
        cc = lambda q: [((x + .5) / 2 + AOX, (z + .5) / 2 + AOZ) for x, z in q[:, 0]]; hs = []; j = ch
        while j >= 0:
            if len(cs[j]) >= 12: hs.append(cc(cs[j]))
            j = hr[0][j][0]
        z = Polygon(cc(q), hs).buffer(0).simplify(.45)
        if z.area > 14: out += [y for y in (z.geoms if hasattr(z, 'geoms') else [z]) if y.area > 14]
    return out
HARDX = cached('cbhard', _hard); HXT = STRtree(HARDX)
if __name__ == '__main__':
    t = np.array(TREES); print(len(t), np.percentile(t[:, 3], [5, 25, 50, 75, 95]), np.percentile(t[:, 2], [5, 50, 95]))
    A = cv2.imread(GAME + '/cb/air.webp'); print(A.shape); x0, z0, x1, z1 = -300, 180, 300, 580; ox, oz = -672 - 21 * 96, -768; a = A[z0 - oz:z1 - oz, x0 - ox:x1 - ox]; a = cv2.resize(a, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC); b = a.copy()
    for x, z, r, h in t:
        if x0 < x < x1 and z0 < z < z1: cv2.circle(b, (int((x - x0) * 3), int((z - z0) * 3)), int(r * 3), (0, 255, 255) if h > 5 else (255, 200, 0), 1)
    cv2.imwrite('/tmp/w/veg.png', b); cv2.imwrite('/tmp/w/air.png', a)
    c = b.copy(); f = lambda q: np.round((np.array(q)[:, :2] - [x0, z0]) * 3).astype(np.int32); bx = sbox(x0, z0, x1, z1); G = ground_polys(); kn = unary_union([G['ROAD'].intersection(bx), G['PAVE'].intersection(bx), G['PATH'].intersection(bx), P['BL'].intersection(bx)])
    for i in HXT.query(bx):
        q = HARDX[i].intersection(bx).difference(kn)
        for z in (q.geoms if hasattr(q, 'geoms') else [q]):
            if z.geom_type == 'Polygon' and not z.is_empty: cv2.polylines(a, [f(z.exterior.coords)], True, (0, 0, 255), 1, cv2.LINE_AA)
    cv2.imwrite('/tmp/w/hard.png', a)

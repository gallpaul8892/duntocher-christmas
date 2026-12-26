# ================================================= Christmas Eve: snow on everything that faces the sky, and what melts or treads it away
from embreex import rtcore_scene as _rt; from embreex.mesh_construction import TriangleMesh as _TM
import cv2
WR = random.Random(24); SNOWC = (.80, .82, .86); snow = W.mesh('snow')
def vnoise(x, k=0):
    i = math.floor(x); f = x - i; f = f * f * (3 - 2 * f); h = lambda n: random.Random(n * 7919 + k * 104729).random(); return h(i) * (1 - f) + h(i + 1) * f
_T = np.array([P[[0, i, i + 1]] for P, n, c in W.occ for i in range(1, len(P) - 1)], np.float32); _S = _rt.EmbreeScene(); _m = _TM(_S, _T)
WIND = nrm(np.array([-.32, 1, .38]))                                       # where the snow has been coming from
def open_sky(p, n):
    o = np.array([p + n * .02 + Y * .01 + np.array([WR.gauss(0, .03), 0, WR.gauss(0, .03)]) for _ in range(5)], np.float32); d = np.array([nrm(WIND + np.array([WR.gauss(0, .16), 0, WR.gauss(0, .16)])) for _ in range(5)], np.float32); return (_S.run(o, d, query='OCCLUDED') < 0).mean()
def cap(P, n, t, dens=6):
    """a soft-edged slab of snow lying on a flat or sloping face"""
    P = np.asarray(P); T = np.array([1., 0, 0]) if abs(n[1]) > .98 else nrm(np.cross(Y, n))
    if abs(n[1]) > .98 and len(P) > 2: e = P[1] - P[0]; e[1] = 0; T = nrm(e) if np.linalg.norm(e) > 1e-4 else T
    B = np.cross(n, T); up = nrm(n + Y); a, b = P @ T, P @ B; ca, cb = (a.max() + a.min()) / 2, (b.max() + b.min()) / 2; ha, hb = (a.max() - a.min()) / 2, (b.max() - b.min()) / 2; c0 = P[0] + T * (ca - a[0]) + B * (cb - b[0]); k = len(P); rings, norms = [], []
    for out, h, oN, uN in ((.30, -.012 / max(t, .012), 1, .1), (.38, .45, 1, .45), (-.1, .88, .55, 1), (-.75, 1, .12, 1)):
        o = out * t; fa, fb = max(.15, (ha + o) / max(ha, 1e-4)), max(.15, (hb + o) / max(hb, 1e-4))
        for i in range(k): da, db = a[i] - ca, b[i] - cb; rings.append(c0 + T * da * fa + B * db * fb + up * h * t); d = T * np.sign(da) * (abs(da) / max(ha, 1e-4) > .5) + B * np.sign(db) * (abs(db) / max(hb, 1e-4) > .5); norms.append(nrm(nrm(d + n * 1e-3) * oN + n * uN))
    I = [];
    for r in range(3):
        for i in range(k): j = (i + 1) % k; q = r * k; I += [[q + i, q + j, q + k + j], [q + i, q + k + j, q + k + i]]
    I += [[3 * k, 3 * k + i, 3 * k + i + 1] for i in range(1, k - 1)]; R_ = np.array(rings); pt = W.patch(c0 - T * ha - B * hb + n * (t + .004), T * 2 * ha, B * 2 * hb, dens); snow.add(R_, np.array(norms), np.stack([R_[:, 0] + R_[:, 1] * .3, -R_[:, 2] + R_[:, 1] * .3], 1), SNOWC, 0, pt, I)
_n = 0
for i in range(GOCC, len(W.occ)):
    P, n, c = W.occ[i]
    if n[1] < .45 or len(P) < 3 or len(P) > 8: continue
    T = np.array([1., 0, 0]) if abs(n[1]) > .98 else nrm(np.cross(Y, n)); e = P[1] - P[0]
    if abs(n[1]) > .98: e = np.array([e[0], 0, e[2]]); T = nrm(e) if np.linalg.norm(e) > 1e-4 else T
    B = np.cross(n, T); d = min(np.ptp(P @ T), np.ptp(P @ B)); L = max(np.ptp(P @ T), np.ptp(P @ B))
    if d < .016 or d * L < .002: continue
    o = open_sky(P.mean(0), n)
    if o < .35: continue
    roof_ = n[1] < .93; t = (.075 if d > .5 else .03) if roof_ else min(.085, max(.014, d * .42)); far = abs(st(P[:, 0].mean(), P[:, 2].mean())[1]) > 22; cap(P, n, t * (.6 + .4 * o), (3 if far else 5) if L > 1 else 7); W.occ[i] = (P, n, (.72, .74, .78)); _n += 1
for i in range(GOCC):                                                     # snowy ground throws light back up
    P, n, c = W.occ[i]; s, t = st(P[:, 0].mean(), P[:, 2].mean()); k = .34 if abs(t) < RW else .52 if abs(t) < 6 else .72; W.occ[i] = (P, n, (k, k * 1.02, k * 1.06))
def ridge(p, q, w, h, seg=5, brk=.0):                                     # a line of snow balanced along a rail
    p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); n = max(1, round(L / .55)); ax = nrm(q - p); sd = nrm(np.cross(ax, Y)); up = np.cross(sd, ax)
    for i in range(n):
        if WR.random() < brk: continue
        a, b = p + (q - p) * (i / n), p + (q - p) * ((i + 1) / n); P, N = [], []; h0 = h * WR.uniform(.7, 1.2)
        for e, k in ((a, .8), (b, .8)):
            for j in range(seg): t = math.pi * j / (seg - 1); P.append(e + sd * math.cos(t) * w + up * math.sin(t) * h0 * k); N.append(nrm(sd * math.cos(t) + up * math.sin(t) * 1.3))
        I = []
        for j in range(seg - 1): I += [[j, j + 1, seg + j + 1], [j, seg + j + 1, seg + j]]
        P = np.array(P); f = np.cross(P[I[0][1]] - P[I[0][0]], P[I[0][2]] - P[I[0][0]]); I = I if f @ N[1] > 0 else [x[::-1] for x in I]; snow.add(P, np.array(N), np.stack([P[:, 0], -P[:, 2]], 1), SNOWC, 0, 'v', I)
for p, q, w, h, b in W.rails: ridge(p, q, w, h, brk=b)
def berm(s0, s1, tc, w, h, k, yf, skip=lambda s: False, prof=((-1, 0), (-.62, .55), (-.2, .95), (.25, 1), (.65, .55), (1, 0))):
    n = int((s1 - s0) / .38); row = []
    for i in range(n + 1):
        s = s0 + (s1 - s0) * i / n; hh = h * (.35 + .65 * vnoise(s * .55, k) + .5 * (vnoise(s * 2.3, k + 1) - .5)); hh *= sm(0, 1.1, min([abs(s - s0), abs(s1 - s)])) * (0 if skip(s) else 1); ww = w * (.75 + .5 * vnoise(s * .8, k + 2)); off = (vnoise(s * .9, k + 3) - .5) * .12; r = []
        for a, b in prof: x, z = at(s, tc + off + a * ww / 2); r.append((x, yf(x, z) + max(0, hh * b * (.8 + .4 * vnoise(s * 3.1 + a * 5, k + 4))) - (.012 if b == 0 else 0), z))
        row.append((r, hh))
    m = len(prof); P = np.array([p for r, _ in row for p in r]); I = []
    for i in range(n):
        if row[i][1] < .012 and row[i + 1][1] < .012: continue
        for j in range(m - 1): q = i * m + j; I += [[q, q + 1, q + m + 1], [q, q + m + 1, q + m]]
    I = np.array(I); f = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); fl = f[:, 1] < 0; I = np.where(fl[:, None], I[:, ::-1], I); f = np.where(fl[:, None], -f, f); N = np.zeros_like(P) + [0, 1e-4, 0]
    for j in range(3): np.add.at(N, I[:, j], f)
    N /= np.linalg.norm(N, axis=1)[:, None]; snow.add(P, N, np.stack([P[:, 0], -P[:, 2]], 1), SNOWC, 0, 'g', I)
for sg, d, k in ((1, jn, 10), (-1, js, 30)): berm(sx(-128), sx(134), sg * (RW - .26), .74, .125, k, yroad, lambda s, d=d, sg=sg: any(a - 1 < s < b + 1 for a, b in d.values()) or abs(s - XC) < 2.4 or (sg > 0 and B0 < s < B1 and (s * 3 % 7) < 5))
for a, b in ((-52, -13), (-11.8, 6), (14.5, 43), (53, 66), (76, 112)): berm(sx(a), sx(b), -4.55, .62, .10, 50, ypave)
berm(sx(24), sx(52), 5.9, .9, .10, 60, lambda x, z: max(ypave(x, z) if abs(st(x, z)[1]) < 5.75 else 0, land(x, z)))
# footprints: pairs of soles along the pavements and in and out of doors
def trail(pts, seed, g=.27, wd=.085):
    r = random.Random(seed); L = LineString(pts); d = 0; k = 0
    while d < L.length:
        p, q = L.interpolate(d), L.interpolate(min(L.length, d + .05)); u = np.array([q.x - p.x, q.y - p.y]); l = np.linalg.norm(u)
        if l > 1e-4:
            u /= l; n = np.array([-u[1], u[0]]); c = np.array([p.x, p.y]) + n * wd * (1 if k % 2 else -1) + np.array([r.gauss(0, .018), r.gauss(0, .018)]); a = r.gauss(0, .12) + (.14 if k % 2 else -.14); v = u * math.cos(a) + n * math.sin(a); w = np.array([-v[1], v[0]]); s_ = r.uniform(.92, 1.08); hl, hw = .118 * s_, .052 * s_
            if abs(st(*c)[1]) > RW + .12 and not any(True for _ in ()):
                P = np.array([(c[0] + v[0] * a_ * hl + w[0] * b_ * hw, 0, c[1] + v[1] * a_ * hl + w[1] * b_ * hw) for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); P[:, 1] = [ytav(x, z) + .012 for x, _, z in P]; T_ = np.array([(0, 0), (0, 1), (1, 1), (1, 0)], float); f = np.cross(P[1] - P[0], P[2] - P[0]); I = [[0, 1, 2], [0, 2, 3]] if f[1] > 0 else [[0, 2, 1], [0, 3, 2]]; W.mesh('print').add(P, Y, T_, (r.random(), 0, 0), 0, 'g', I)
        d += g * r.uniform(.92, 1.1); k += 1
def way(s0, s1, t, k, amp=.5): return [tuple(at(s, t + amp * (vnoise(s * .13, k) - .5) * 2)) for s in np.arange(s0, s1, .6)]
for i in range(5): trail(way(sx(-92 + i * 3), sx(104 - i * 2), 4.45 + .16 * (i - 2), 70 + i, .42), 100 + i)
for i in range(2): trail(way(sx(-92), sx(104), -3.95 - .12 * i, 90 + i, .22), 120 + i)
DOORS = [p for p in W.doors if 3 < st(*p)[1] < 9]
for i, p in enumerate(DOORS): s, t = st(*p); q = at(s + WR.uniform(-1.5, 1.5), 4.4); trail([tuple(p), tuple(at(s, t - .5)), tuple(q)], 200 + i); trail([tuple(q + .15), tuple(at(s + .1, t - .4)), tuple(p + .06)], 300 + i)
def paintmask(w, h, u0, v0, ku, kv, e, f):
    """red: how much snow lies, green: how trodden, blue: how wet. One picture for the whole strip of ground"""
    X = lambda p: (int(round(((p[0] * e[0] + p[1] * e[1] - u0) * ku * w) * 16)), int(round(((p[0] * f[0] + p[1] * f[1] - v0) * kv * h) * 16))); px = ku * w; clear, trod = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32)
    def stroke(im, pts, wd, a, bl=0):
        m = np.zeros((h, w), np.uint8); cv2.polylines(m, [np.array([X(p) for p in pts], np.int32)], False, 255, max(1, int(round(wd * px))), cv2.LINE_AA, 4); m = m.astype(np.float32) / 255; m = cv2.GaussianBlur(m, (0, 0), bl) if bl else m; im[:] = im + (1 - im) * m * a
    for c in (1.52, -1.52):
        for p_ in range(6):
            o = WR.gauss(0, .13)
            for wh in (-.53, .53): stroke(clear, [tuple(at(s, c + wh + o + .10 * (vnoise(s * .07, 400 + p_) - .5) * 2)) for s in np.arange(S0, S1, 1.0)], WR.uniform(.13, .22), .42, .8)
        stroke(clear, [tuple(at(s, c)) for s in np.arange(S0, S1, 1.0)], 2.1, .22, 5)
    for i, (n_, (p, wd)) in enumerate(side.items()):                       # cars turning in and out of the side roads
        q = [np.array(a, float) for a in chaikin(p, 3)]; s_, _t = st(*q[0]); sg = 1 if st(*q[-1])[1] > 0 else -1
        for dr in (1, -1):
            for lane in (1, -1):
                for wh in (-.5, .5):
                    pts = []
                    for a, b in zip(q, q[1:]): d = nrm(b - a); n = np.array([-d[1], d[0]]); pts.append(tuple(a + n * (lane * 1.0 * (1 if wd > 2.2 else .85) + wh)))
                    turn = [tuple(at(s_ + dr * k, (1.52 * (1 if dr > 0 else -1) + wh))) for k in (13, 10, 7.5)]; pts = [p_ for p_ in pts if abs(st(*p_)[1]) > RW + .8]; full = chaikin(turn + pts[:2], 2) + pts[2:]; stroke(clear, full, .2, .30, .9)
    for i in range(5): stroke(trod, way(sx(-126), sx(132), 4.45 + .16 * (i - 2), 70 + i, .42), .34, .42, 1.6)
    stroke(trod, way(sx(-126), sx(132), 4.45, 70, .35), 1.5, .35, 5)
    for i in range(2): stroke(trod, way(sx(-126), sx(132), -3.95 - .12 * i, 90 + i, .22), .34, .5, 1.6)
    for p in DOORS: s, t = st(*p); stroke(trod, [tuple(p), tuple(at(s, 4.4))], .7, .7, 3); stroke(clear, [tuple(p), tuple(at(s, t - .35))], .8, .55, 3)
    for t0, t1 in ((RW, 5.4), (-RW, -4.4)): stroke(trod, [tuple(at(XC, t0)), tuple(at(XC, t1))], 1.5, .7, 4)
    stroke(clear, [tuple(at(XC, -RW)), tuple(at(XC, RW))], 1.3, .25, 4); rg = np.random.default_rng(6); cl = lambda k, s_: cv2.resize(rg.random((max(2, h // k), max(2, w // k))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); nz = cl(40, 0) * .5 + cl(14, 0) * .3 + cl(5, 0) * .2
    cov = np.clip(1 - clear * (1.05 + .5 * (nz - .5)) - trod * (.26 + .5 * (nz - .5)), 0, 1); wet = np.clip(cv2.GaussianBlur(clear, (0, 0), 5) * 1.3, 0, 1); return np.dstack([cov, np.clip(trod, 0, 1), wet])
print('snow caps', _n, 'rails', len(W.rails), 'doors', len(DOORS), 'prints', len(W.mesh('print').P))

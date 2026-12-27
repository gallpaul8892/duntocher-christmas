"""Trees, conifers, shrubs and hedges as kit models: bare and snowed for the night look, in leaf for the day. python3 treekit.py (MODE=night)"""
import os, sys, math, random, numpy as np, cv2, json, gzip
os.environ.setdefault('RAW', '/tmp/tex/raw/')
from base import S, TMP, OUT, GAME
sys.path.insert(0, GAME + '/real/src'); import trees as T0, bake
NIGHT = os.environ.get('MODE') == 'night'; LEAF, BARK = 8, 9; P = 512
def needles(seed, kind, snow):
    """a conifer spray"""
    r = random.Random(seed); K = 2; Q = P * K; img, al = np.zeros((Q, Q, 3), np.float32), np.zeros((Q, Q), np.uint8); im = np.zeros((Q, Q, 3), np.uint8); base = {'spruce': (52, 78, 46), 'pine': (58, 92, 66), 'cyp': (56, 92, 62)}[kind]
    def tw(x, y, a, L, d):
        n = int(L / (Q * .010)); 
        for i in range(n):
            t = i / n; px, py = x + math.sin(a) * L * t, y - math.cos(a) * L * t; ln = Q * (.040 if kind == 'spruce' else .075 if kind == 'pine' else .026) * (1 - .45 * t) * r.uniform(.8, 1.2)
            for sd in (-1, 1): b = a + sd * r.uniform(.5, 1.15); v = r.uniform(.55, 1.3); c = tuple(int(min(255, q * v)) for q in base); q = (int(px + math.sin(b) * ln), int(py - math.cos(b) * ln)); cv2.line(im, (int(px), int(py)), q, c, 3 if kind != 'cyp' else 5, cv2.LINE_AA); cv2.line(al, (int(px), int(py)), q, 255, 3 if kind != 'cyp' else 5, cv2.LINE_AA)
            if d < 2 and i % max(3, int(n / (9 if d == 0 else 5))) == 2: s = 1 if (i // 2) % 2 else -1; tw(px, py, a + s * r.uniform(.55, .95) * (1 if kind != 'cyp' else .7), L * (.52 if d == 0 else .4) * (1 - .55 * t), d + 1)
        cv2.line(im, (int(x), int(y)), (int(x + math.sin(a) * L), int(y - math.cos(a) * L)), (30, 40, 52), max(2, int(5 - d * 1.5)), cv2.LINE_AA); cv2.line(al, (int(x), int(y)), (int(x + math.sin(a) * L), int(y - math.cos(a) * L)), 255, max(2, int(5 - d * 1.5)), cv2.LINE_AA)
    tw(Q * .5, Q * .98, 0, Q * .88, 0); o = np.dstack([cv2.resize(im, (P, P), interpolation=cv2.INTER_AREA), cv2.resize(al, (P, P), interpolation=cv2.INTER_AREA)]); a = o[..., 3:].astype(np.float32) / 255; bl = cv2.GaussianBlur(o[..., :3].astype(np.float32), (0, 0), 6) / np.maximum(cv2.GaussianBlur(a[..., 0], (0, 0), 6), .02)[..., None]; c = np.where(a > .35, o[..., :3] / np.maximum(a, .35), bl); o = np.dstack([np.clip(c, 0, 255), np.clip(a * 1.35 * 255, 0, 255)]).astype(np.uint8); return T0.snowed(o, seed, .85) if snow else o
SHAPE = {                                                                  # clear trunk, widest height, top, half width, how the crown narrows, lean of the twigs, trunk radius
 0: dict(y0=.17, y1=.97, r=.36, pk=.42, a=.55, b=.62, up=.10, tr=.0215, n=620),                      # sycamore: a full dome
 1: dict(y0=.16, y1=.98, r=.27, pk=.38, a=.50, b=.75, up=.22, tr=.0185, n=560),                      # lime: tall oval
 2: dict(y0=.15, y1=.98, r=.215, pk=.30, a=.45, b=.95, up=-.10, tr=.0135, n=560),                    # birch: narrow and weeping
 3: dict(y0=.24, y1=.96, r=.40, pk=.45, a=.50, b=.50, up=.08, tr=.0190, n=560),                      # cherry, rowan: low and round
 6: dict(y0=.20, y1=.96, r=.43, pk=.48, a=.45, b=.52, up=.02, tr=.0235, n=680)}                      # oak: broad
def crown(kind, seed, cells, ncard=1000):
    """a tree one unit tall whose limbs grow out to fill its crown; same return as trees.grow"""
    from scipy.spatial import cKDTree
    g = SHAPE[kind]; r = np.random.default_rng(seed); st = .032; lob = [(r.uniform(0, 6.283), r.uniform(.2, .95), r.uniform(.10, .22)) for _ in range(9)]
    def R(t, a):                                                           # half width at height t (0..1 through the crown) and bearing a, with a few bulges and bites
        k = np.where(t < g['pk'], np.clip(t / g['pk'], 0, 1) ** g['a'], np.clip((1 - t) / (1 - g['pk']), 0, 1) ** g['b']); w = np.zeros_like(t)
        for b, h, m in lob: d = np.abs((a - b + np.pi) % (2 * np.pi) - np.pi); w = w + (m if b > 1.8 else -m) * np.exp(-(d / .55) ** 2 - ((t - h) / .20) ** 2)
        return g['r'] * k * (1 + w)
    t = r.random(6000); a = r.random(6000) * 6.283; u = np.sqrt(r.random(6000)) ** .72; keep = r.random(6000) < R(t, a) / g['r']; t, a, u = t[keep][:g['n']], a[keep][:g['n']], u[keep][:g['n']]; q = R(t, a) * u; A = np.stack([np.cos(a) * q, g['y0'] + t * (g['y1'] - g['y0']), np.sin(a) * q], 1)
    N, par = [np.zeros(3)], [-1]; w = r.normal(0, .05, 2)
    while N[-1][1] < g['y0'] + .06: w = w * .8 + r.normal(0, .05, 2); N.append(N[-1] + np.array([w[0] * st, st, w[1] * st])); par.append(len(N) - 2)
    for it in range(90):
        P_ = np.array(N); d, i = cKDTree(P_).query(A); ok = d < .5; 
        if not len(A) or not ok.any(): break
        D = {}; 
        for q, k in zip(np.nonzero(ok)[0], i[ok]): D.setdefault(int(k), []).append((A[q] - P_[k]) / d[q])
        for k, v in D.items():
            v = np.sum(v, 0); v /= np.linalg.norm(v) + 1e-9; old = P_[k] - P_[par[k]] if par[k] >= 0 else np.array([0, st, 0]); v = v + old / st * .55 + np.array([0, g['up'], 0]) + r.normal(0, .10, 3); v /= np.linalg.norm(v); e = P_[k] + v * st
            if np.linalg.norm(P_ - e, axis=1).min() > st * .35: N.append(e); par.append(k)
        d, _ = cKDTree(np.array(N)).query(A); A = A[d > .050]
    P_ = np.array(N); n = len(P_); ch = [[] for _ in N]; [ch[q].append(k) for k, q in enumerate(par) if q >= 0]; rad = np.zeros(n); ex = 2.15
    for k in range(n - 1, -1, -1): rad[k] = max(.0011, sum(rad[c] ** ex for c in ch[k]) ** (1 / ex))
    f = math.log(g['tr'] / .0011) / math.log(rad[0] / .0011); rad = .0011 * (rad / .0011) ** f
    Q = P_.copy()                                                          # iron out the kinks
    for _ in range(2): Q = np.array([(Q[k] * 2 + Q[par[k]] + Q[max(ch[k], key=lambda c: rad[c])]) / 4 if par[k] >= 0 and ch[k] else Q[k] for k in range(n)])
    P_ = Q; tw = []; lev = lambda x: 0 if x > .0085 else 1 if x > .0040 else 2 if x > .0019 else 3
    for k in range(n):                                                     # runs of two or three steps become one limb
        starts = [k] if k == 0 else []
        if k == 0 or len(ch[k]) != 1:
            for c in ch[k]:
                a0 = k; run = [c]
                while len(ch[run[-1]]) == 1: run.append(ch[run[-1]][0])
                m = 3 if rad[c] < .003 else 2; stops = list(range(m - 1, len(run), m)); stops = stops if stops and stops[-1] == len(run) - 1 else stops + [len(run) - 1]
                for z in stops: b0 = run[z]; ra = rad[a0] if a0 != k else min(rad[k], rad[c] * 1.15); tw.append((P_[a0], P_[b0], ra, rad[b0], lev(ra))); a0 = b0
    thin = np.nonzero((rad < .0030) & (P_[:, 1] > g['y0'] * .9))[0]; tip = np.array([len(ch[k]) == 0 for k in thin]); w = np.where(tip, 3., 1.); w /= w.sum(); cen = P_[thin].mean(0); ext = np.abs(P_[thin] - cen).max(0); C = []
    for k in r.choice(thin, ncard, p=w):
        o = (P_[k] - cen) / ext; d = P_[k] - P_[par[k]]; d /= np.linalg.norm(d) + 1e-9; p = P_[k] + r.normal(0, .016, 3); up = d * .9 + o * .45 + np.array([r.normal(0, .40), (-.55 if kind == 2 else .10) + r.normal(0, .3), r.normal(0, .40)]); up /= np.linalg.norm(up); sd = np.cross(up, r.normal(0, 1, 3)); sd /= np.linalg.norm(sd); C.append((p, up, sd, r.uniform(.074, .110) * (.9 if kind == 2 else 1), cells[r.integers(len(cells))]))
    print('tree', kind, 'nodes', n, 'limbs', len(tw), 'trunk', round(rad[0], 4)); return tw, C, cen, ext
def sprays():
    """the day leaves: small ones, many to a twig, a card or two for each sort of tree"""
    A, B, C = T0.leaves('LeafSet025', 3), T0.leaves('LeafSet014', 3), T0.leaves('LeafSet010', 2)
    return [T0.spray(A, P, 1, 170, .098, .42, .02, (.84, .80, .66)), T0.spray(A, P, 2, 200, .088, .45, .03, (.92, .84, .62)), T0.spray(B, P, 3, 270, .078, .42, 0, (.78, .76, .78)), T0.spray(B, P, 4, 330, .062, .45, .05, (.90, .86, .66)), T0.spray(C, P, 5, 260, .074, .42, .02, (.86, .78, .50)), T0.spray(B, P, 6, 300, .060, .46, 0, (.70, .70, .70))]
def hedgeface(seed, snow):
    """a dense wall of small leaves, square, repeating left to right"""
    LV = T0.leaves('LeafSet014', 3); r = random.Random(seed); img = np.full((P, P * 2, 3), (14, 22, 16), np.float32); n = 5200
    for i in range(n):
        lf = r.choice(LV); s = P * r.uniform(.026, .046); x, y = r.random() * P, r.random() * P; an = r.uniform(0, 6.28); k = s / lf.shape[0]; c, d = math.cos(an), math.sin(an); A = np.array([[c * r.uniform(.5, 1), -d], [d, c]]) * k; C = np.array([lf.shape[1] / 2, lf.shape[0] / 2]); v = (.32 + .75 * (i / n) ** 1.3) * r.uniform(.8, 1.15)
        for ox in (0, P) if x < P / 2 else (0, -P):
            R = int(s * .8) + 3; ix, iy = int(x + ox), int(y); X0_, X1_, Y0_, Y1_ = max(0, ix - R), min(P * 2, ix + R), max(0, iy - R), min(P, iy + R)
            if X1_ <= X0_ or Y1_ <= Y0_: continue
            M = np.hstack([A, (np.array([x + ox - X0_, y - Y0_]) - A @ C)[:, None]]); w = cv2.warpAffine(lf, M, (X1_ - X0_, Y1_ - Y0_), flags=cv2.INTER_AREA); a = w[..., 3:].astype(np.float32) / 255; img[Y0_:Y1_, X0_:X1_] = img[Y0_:Y1_, X0_:X1_] * (1 - a) + (w[..., :3].astype(np.float32) if not snow else w[..., :3].astype(np.float32).mean(2, keepdims=True) * np.array([[.58, 1.0, .82], [.62, .98, .80], [.52, .84, .98], [.66, 1.02, .86]][i * 7 % 4 if i % 6 else 2]) * 1.15) * (np.array([.60, .66, .60]) if not snow else 1.) * v * a
    if snow:                                                                # snow caught among the leaves
        m = np.zeros((P, P * 2), np.float32); sh_ = np.zeros((P, P * 2), np.float32)
        for i in range(200):
            x, y = r.random() * P, P * r.random() ** 1.15; k = r.uniform(2.2, 7.5); q = [(x + r.uniform(-1.6, 1.6) * k, y + r.uniform(-.35, .5) * k, k * r.uniform(.45, 1.)) for _ in range(r.randrange(3, 7))]
            for ox in (0, P):
                for a, b, e in q: cv2.ellipse(m, (int((a + ox) * 16), int(b * 16)), (int(e * 16), int(e * 9)), r.uniform(-25, 25), 0, 360, 1., -1, cv2.LINE_AA, 4); cv2.ellipse(sh_, (int((a + ox) * 16), int((b + e * .5) * 16)), (int(e * 16), int(e * 9)), 0, 0, 360, 1., -1, cv2.LINE_AA, 4)
        m = cv2.GaussianBlur(m, (0, 0), .8)[..., None]; sh_ = cv2.GaussianBlur(sh_, (0, 0), 2.2)[..., None]; lum = cv2.GaussianBlur(m[..., 0], (0, 0), 2.5)[..., None]; img = img * (1 - .55 * sh_); img = img * (1 - m) + np.array([236, 230, 222]) * (.72 + .28 * lum) * m
    o = img[:, :P].copy(); f = np.concatenate([img[:, P:P * 2]], 1); o = np.dstack([np.clip(o, 0, 255), np.full((P, P), 255)]).astype(np.uint8); return o
def atlas():
    from PIL import Image; src = np.array(Image.open(GAME + '/real/out/' + ('nleaf.webp' if NIGHT else 'leaf.webp')).convert('RGBA'))[..., [2, 1, 0, 3]]; im = np.zeros((P * 3, P * 4, 4), np.uint8); im[:P * 2] = src
    if NIGHT: im[P:P * 2, P:P * 2] = T0.snowed(T0.spray(T0.leaves('LeafSet014', 3), P, 6, 430, .062, .47, 0, (.34, .42, .42)), 3, .85)
    if not NIGHT:
        for i, c in enumerate(sprays()): im[i // 4 * P:i // 4 * P + P, i % 4 * P:i % 4 * P + P] = c
    for i, c in enumerate([needles(3, 'spruce', NIGHT), needles(5, 'pine', NIGHT), needles(8, 'cyp', NIGHT), hedgeface(4, NIGHT)]): im[P * 2:P * 3, i * P:(i + 1) * P] = c
    from PIL import Image; f = OUT + ('leaf_n.webp' if NIGHT else 'leaf_d.webp'); Image.fromarray(im[..., [2, 1, 0, 3]]).save(f, 'WEBP', quality=82, exact=True, method=6); print(f, os.path.getsize(f) // 1024, 'KB'); a = im[..., 3:] / 255.; cv2.imwrite('/tmp/leaf.jpg', cv2.resize((im[..., :3] * a + 190 * (1 - a)).astype(np.uint8), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
def conifer(seed, kind):
    """whorls of drooping boughs; one unit tall"""
    r = random.Random(seed); C, tw = [], [(np.zeros(3), np.array([0, .97, 0]), .016 if kind != 'cyp' else .012, .002, 0)]; cell = {'spruce': 8, 'pine': 9, 'cyp': 10}[kind]; y0 = {'spruce': .06, 'pine': .42, 'cyp': .02}[kind]; n = {'spruce': 34, 'pine': 15, 'cyp': 26}[kind]
    for i in range(n):
        t = i / n; y = y0 + (.95 - y0) * t; R = {'spruce': .24 * (1 - t) ** .85 + .015, 'pine': .23 * math.sin(math.pi * min(1, .35 + t * .7)) + .02, 'cyp': .115 * math.sin(math.pi * min(1, .25 + .80 * t)) ** .8 + .012}[kind]; k = {'spruce': 8, 'pine': 6, 'cyp': 9}[kind]
        for j in range(k):
            a = j / k * 6.283 + i * 2.4 + r.uniform(-.25, .25); d = np.array([math.cos(a), {'spruce': -.18 - .3 * (1 - t), 'pine': .25, 'cyp': 1.6}[kind], math.sin(a)]); d /= np.linalg.norm(d); L = R * r.uniform(.85, 1.15); p = np.array([0, y, 0]) + (d * L * .06 if kind != 'cyp' else np.array([d[0], 0, d[2]]) * L * .75); s = L * 1.08 if kind != 'cyp' else R * 1.5 + .02
            if kind == 'pine': b = np.array([0, y, 0]); tw.append((b, b + d * L * .8, .005, .002, 2)); p = b + d * L * r.uniform(.45, .7); s = r.uniform(.10, .15)
            up = d; sd = np.cross(up, [0, 1, 0]); sd /= np.linalg.norm(sd) + 1e-9; sd = sd + np.cross(up, sd) * r.uniform(-.35, .35); sd /= np.linalg.norm(sd); C.append((p, up, sd, s, cell))
            if kind == 'spruce': u2 = np.cross(up, sd); C.append((p, up, u2, s * .9, cell)) if j % 2 else None
            if kind == 'pine':
                for _ in range(3): q = p + np.random.default_rng(r.randrange(1 << 30)).normal(0, .035, 3); u = d * .5 + np.array([r.gauss(0, .5), r.uniform(.2, .9), r.gauss(0, .5)]); u /= np.linalg.norm(u); z = np.cross(u, [r.gauss(0, 1), .2, r.gauss(0, 1)]); z /= np.linalg.norm(z); C.append((q, u, z, r.uniform(.09, .13), cell))
    return tw, C, np.array([0, .5, 0]), np.array([.25, .5, .25])
def tubes(tw, seg, minr, maxlev):
    Pp, N, T, I = [], [], [], []; n = 0
    for p, q, a, b, l in tw:
        if a < minr or l > maxlev: continue
        ax = (q - p); L = np.linalg.norm(ax); ax = ax / L; u = np.cross(ax, [0, 0, 1.] if abs(ax[2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); v = np.cross(ax, u); s = seg[l]
        for i in range(s + 1): t = i / s * 2 * math.pi; d = u * math.cos(t) + v * math.sin(t); fl = 1.0 + (.55 * max(0, 1 - p[1] / .03) if l == 0 else 0); Pp += [p + d * a * fl, q + d * b]; N += [d, d]; T += [[i / s * 1.0, p[1] * 5], [i / s * 1.0, (p[1] + L) * 5]]
        for i in range(s): k = n + i * 2; I += [[k, k + 1, k + 3], [k, k + 3, k + 2]]
        n += (s + 1) * 2
    if not Pp: return None
    Pp, N, I = np.array(Pp), np.array(N), np.array(I); f = np.cross(Pp[I[:, 1]] - Pp[I[:, 0]], Pp[I[:, 2]] - Pp[I[:, 0]]); fl = (f * N[I[:, 0]]).sum(1) < 0; I[fl] = I[fl][:, ::-1]; return Pp, N, np.array(T), I
def cards(C, cen, ext, rows=3, grow=1.):
    Pp, N, T, I = [], [], [], []
    for p, up, sd, s, cell in C:
        s = s * grow; o = len(Pp); cx, cy = cell % 4 / 4, 1 - (cell // 4 + 1) / rows; e = .003; h = 1 / rows; con = cell in (8, 9, 10); lo, hi = (0, 1) if con else (-.35, .65)
        for a, b in ((-.5, lo), (.5, lo), (.5, hi), (-.5, hi)): q = p + sd * s * a * (.9 if con else 1) + up * s * b; m = (q - cen) / ext + up * .35 + np.array([0, .25, 0]); Pp.append(q); N.append(m / np.linalg.norm(m)); T.append((cx + (e if a < 0 else .25 - e), cy + (e if b == lo else h - e)))
        I += [[o, o + 1, o + 2], [o, o + 2, o + 3]]
    return tuple(map(np.array, (Pp, N, T, I)))
M = {}; OCC = {}
def bakeown(C, tw, seed):
    rr = np.random.default_rng(seed); Tq = []
    for p, up, sd, s, cell in C:
        for _ in range(1 if NIGHT and cell < 5 else 3): c = p + up * s * rr.uniform(-.1, .6) + sd * s * rr.uniform(-.35, .35); a, b = rr.normal(0, 1, 3), rr.normal(0, 1, 3); a /= np.linalg.norm(a); b /= np.linalg.norm(b); e = s * .30; Tq.append([c - a * e * .5, c + a * e * .5, c + b * e * .8])
    Tq = np.array(Tq); w = tubes(tw, (5, 4, 3, 3), .0085 if NIGHT else .0035, 0 if NIGHT else 2); B = w[0][w[3]] if w else np.zeros((0, 3, 3)); return Tq, B
def add(name, tw, C, cen, ext, scale, wood=((8, 5, 3, 3), .0012, 3), keep=1., grow=1., occ=True, seed=1):
    """scale: world units for one model unit when the placing size is 1"""
    V = []; I = []; n = 0; own = bakeown(C, tw, seed); tri = np.concatenate(own); nn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9; b2 = bake.Baker(tri * 8, nn, np.tile((.09, .15, .035), (len(tri), 1))); rr = np.random.default_rng(seed + 9); idx = np.arange(len(C)); rr.shuffle(idx); C = [C[i] for i in idx[:max(1, int(len(C) * keep))]]
    out = []
    if C: Pp, N, T, II = cards(C, cen, ext, grow=grow); ss = sum(b2.sun(Pp * 8 + rr.normal(0, .16, Pp.shape), np.tile(bake.SUN, (len(Pp), 1)), 1) for _ in range(8)) / 8; aa = b2.amb(Pp * 8 + N * .1, N, 24).mean(1) / (bake.HOR + bake.ZEN).mean() * 2; out.append((Pp, N, T, II, np.clip(.12 + .88 * ss, 0, 1), np.clip(aa * .8, 0, 1), LEAF))
    w = tubes(tw, *wood) if tw and wood else None
    if w: Pp, N, T, II = w; ss = b2.sun(Pp * 8 + N * .02, N, 4); a = b2.amb(Pp * 8 + N * .02, N, 24).mean(1); out.append((Pp, N, np.stack([T[:, 0], T[:, 1] / 8], 1), II, ss, np.clip(a / bake.HOR.mean(), 0, 1), BARK))
    b2.close(); M[name] = [(p * scale, *q) for p, *q in out]
    if occ: OCC[name] = (own[0] * scale, own[1] * scale)
def hedge(name, nc, lod=False):
    """1 wide, 1 high when placed; .30 deep each side in world units"""
    r = random.Random(4); rr = np.random.default_rng(4); d = .245; gx, gy = (3, 2) if lod else (7, 4); V, N, T, I, L, SL = [], [], [], [], [], []; cell = 11; cx, cy = 3 / 4, 0.; e = .004; uv = lambda a, b: (cx + e + (.25 - 2 * e) * a, cy + e + (1 / 3 - 2 * e) * b); wob = lambda x, y, z: .035 * math.sin(x * 6.283 * 2 + y * 9 + z * 5) + .02 * math.sin(x * 6.283 * 5 + y * 17)
    faces = []
    for sg in (1, -1):
        o = len(V)
        for j in range(gy + 1):
            for i in range(gx + 1): x, y = i / gx, j / gy; w = wob(x, y, sg); z = sg * (d * (1 - .22 * y ** 3) + w); V.append((0, 0, z)); SL.append((x - .5, y - .03 + (0 if j < gy else .4 * w))); N.append((0, .15 + .5 * y ** 3, sg)); T.append(uv(x if sg > 0 else 1 - x, min(1, y))); L.append((.9, .35 + .65 * y ** .6))
        for j in range(gy):
            for i in range(gx): a = o + j * (gx + 1) + i; q = [[a, a + 1, a + gx + 2], [a, a + gx + 2, a + gx + 1]]; I += q if sg > 0 else [t[::-1] for t in q]
    o = len(V)
    for k in range(3):
        for i in range(gx + 1): x = i / gx; z = (k - 1) * d * .80; V.append((0, .02 if k == 1 else 0, z + (0 if k == 1 else (k - 1) * wob(x, 1, k - 1)))); SL.append((x - .5, .97 + .4 * wob(x, 1, 1))); N.append((0, 1, (k - 1) * .5)); T.append(uv(x, k / 2)); L.append((1, 1))
    for k in range(2):
        for i in range(gx): a = o + k * (gx + 1) + i; I += [[a, a + gx + 1, a + gx + 2], [a, a + gx + 2, a + 1]]
    for sg in (-1, 1):                                                        # the cut ends
        o = len(V)
        for y in (0, .5, 1.):
            for z in (-1, 0, 1): V.append((0 if z else sg * .05, 0, z * d * (1 - .22 * y ** 3) + z * wob(.5 + .5 * sg, y, z))); SL.append((sg * .5, y - .03 + (0 if y < 1 else .4 * wob(.5 + .5 * sg, 1, z)))); N.append((sg, .3, z * .5)); T.append(uv(.15 + .35 * (z + 1) / 2, y)); L.append((.9, .35 + .65 * y ** .6))
        for j in range(2):
            for i in range(2): a = o + j * 3 + i; q = [[a, a + 1, a + 4], [a, a + 4, a + 3]]; I += q if sg < 0 else [t[::-1] for t in q]
    for i in range(nc):                                                       # sprigs that break the outline
        f = r.random(); x = r.random() - .5; s = r.uniform(.16, .27) * (1.5 if lod else 1); sg = r.choice([1, -1])
        if f < .52: y = 1.0; z = r.uniform(-d, d) * .8; up = np.array([r.gauss(0, .5), 1, r.gauss(0, .5)])
        else: y = r.uniform(.05, .98); z = sg * d * .97; up = np.array([r.gauss(0, .6), r.uniform(.1, 1), sg * r.uniform(.5, 1)])
        up /= np.linalg.norm(up); sd = np.cross(up, [r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1)]); sd /= np.linalg.norm(sd); o = len(V); c0, c1 = 1 / 4, 1 / 3
        for a, b in ((-.5, -.3), (.5, -.3), (.5, .7), (-.5, .7)): q = sd * s * a + up * s * b; V.append((q[0], q[1], z + q[2])); SL.append((x, y)); N.append(tuple(up * .6 + np.array([0, .5, sg * .5 if f >= .52 else 0]))); T.append((c0 + (.004 if a < 0 else .246), c1 + (.004 if b < 0 else 1 / 3 - .004))); L.append((.95, .55 + .45 * y))
        I += [[o, o + 1, o + 2], [o, o + 2, o + 3]]
    V, N, L = np.array(V, float), np.array(N, float), np.array(L); N /= np.linalg.norm(N, axis=1)[:, None]; M[name] = [(V, N, np.array(T), np.array(I), L[:, 0], L[:, 1], LEAF, np.array(SL))]
    if NIGHT:                                                              # the snow it carries
        V, N, T, I, L, SL = [], [], [], [], [], []; nz = 5
        for i in range(gx * 1 + 1):
            for k in range(nz): x = i / gx; t = k / (nz - 1) * 2 - 1; V.append((0, .10 * (1 - abs(t) ** 2.6) * (1 + .45 * math.sin(x * 12.566 + 1) * math.cos(t * 2)) - .015 * (abs(t) > .9), t * d * (.93 + .10 * math.sin(x * 18.85 + t)))); SL.append((x - .5, .985)); N.append((.25 * math.cos(x * 12.566), 1, t * 1.1)); T.append((x * .1 + .4, t * .05 + .5)); L.append((1, 1))
        for i in range(gx):
            for k in range(nz - 1): a = i * nz + k; I += [[a, a + 1, a + nz + 1], [a, a + nz + 1, a + nz]]
        V, N, L = np.array(V), np.array(N, float), np.array(L); N /= np.linalg.norm(N, axis=1)[:, None]; I = np.array(I); f = 1; M[name].append((V, N, np.array(T), I, L[:, 0], L[:, 1], 5, np.array(SL)))
    OCC[name] = None
def rock(name):
    r = np.random.default_rng(3); t = (1 + 5 ** .5) / 2; V = np.array([(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)], float); I = [(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]; V = list(V / np.linalg.norm(V[0])); mid = {}; J = []
    def m(a, b):
        k = tuple(sorted((a, b)))
        if k not in mid: q = V[a] + V[b]; V.append(q / np.linalg.norm(q)); mid[k] = len(V) - 1
        return mid[k]
    for a, b, c in I: x, y, z = m(a, b), m(b, c), m(c, a); J += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
    for _ in range(2): I, J = J, []; [J.extend([(a, x, z), (b, y, x), (c, z, y), (x, y, z)]) for a, b, c in I for x, y, z in [(m(a, b), m(b, c), m(c, a))]]
    V = np.array(V); h = 1 + .16 * np.sin(V @ [3.1, 1.7, 2.3] + 1) + .10 * np.sin(V @ [-5.1, 4.2, 3.3]) + .06 * np.sin(V @ [9.1, -7.3, 6.2] + 2) + .035 * np.sin(V @ [-15., 11., 17.]) + .008 * r.normal(0, 1, len(V)); Q = V * h[:, None] * [1.15, .62, .9]; J = np.array(J); f = np.cross(Q[J[:, 1]] - Q[J[:, 0]], Q[J[:, 2]] - Q[J[:, 0]]); J = np.where((np.einsum('ij,ij->i', f, Q[J].mean(1)) < 0)[:, None], J[:, ::-1], J); N = np.zeros_like(Q); f = np.cross(Q[J[:, 1]] - Q[J[:, 0]], Q[J[:, 2]] - Q[J[:, 0]]); [np.add.at(N, J[:, k], f) for k in range(3)]; N /= np.linalg.norm(N, axis=1)[:, None]; M[name] = [(Q, N, np.stack([V[:, 0] * .25 + .5, V[:, 2] * .25 + .5], 1), J, np.ones(len(Q)), .4 + .6 * np.clip(N[:, 1] * .5 + .5, 0, 1), 10)]; OCC[name] = (Q[J], np.zeros((0, 3, 3)))
def main():
    np.random.seed(1)
    for n, sd, c, cn in ((0, 3, (0, 1), (0, 1)), (1, 8, (2, 5), (2, 3)), (2, 15, (3,), (0, 4)), (3, 21, (4, 2), (4, 3)), (6, 33, (1, 0), (2, 4))):
        t = crown(n, sd, cn if NIGHT else c, 1050 if n != 6 else 1200); k = .50 if NIGHT else 1.; add(f't{n}', *t, 1., wood=((8, 5, 3, 3), .0012, 3), keep=k, seed=sd); add(f't{n}_l', *t, 1., wood=((5, 3, 3, 3), .0036, 1), keep=k * .30, grow=1.65, occ=False, seed=sd)
    for n, kd, sd in ((5, 'spruce', 2), (7, 'cyp', 4), (8, 'spruce', 7), (9, 'pine', 5)): t = conifer(sd, kd); add(f't{n}', *t, 1., wood=((7, 5, 4, 3), .001, 3), seed=sd); add(f't{n}_l', *t, 1., wood=((5, 3, 3, 3), .008, 0), keep=.42, grow=1.45, occ=False, seed=sd)
    for i, (sd, c) in enumerate(((5, (5, 3)), (9, (0, 5)))): t = T0.bushy(sd, c if not NIGHT else ((5,), (5, 5, 5, 4))[i]); add(f'b{i}', *t, 1., keep=.9, seed=sd); add(f'b{i}_l', *t, 1., keep=.32, grow=1.6, occ=False, seed=sd)
    hedge('hedge', 80); hedge('hedge_l', 14, True); rock('rock'); buf = bytearray(); H = {}
    for n, L in M.items():
        V, I = [], []; k = 0
        for q in L:
            p, nr, t, idx, a, b, part = q[:7]; v = np.zeros(len(p), dtype=[('p', '<f4', 3), ('n', 'i1', 4), ('t', '<u2', 2), ('c', 'u1', 4), ('q', 'u1', 4), ('l', '<f4', 2)]); v['p'] = p; v['n'][:, :3] = np.round(np.clip(nr, -1, 1) * 127); v['t'] = np.round(np.clip(t, 0, 1) * 65535) if part != BARK else np.round(np.clip(t, 0, 1) * 65535); v['c'][:, 0] = np.round(np.clip(a, 0, 1) * 255); v['c'][:, 1] = np.round(np.clip(b, 0, 1) * 255); v['c'][:, 2] = 255; v['c'][:, 3] = 128; v['q'] = (200, 10, part, 255)
            if part in (5, 10): v['c'] = (round(.9 * 255), round(.91 * 255), round(.93 * 255), 0) if part == 5 else (255, 255, 255, 128)
            if part in (5, 10): v['q'][:, 3] = np.round(np.clip(b, 0, 1) * 255)
            if len(q) > 7: v['l'] = q[7]
            V.append(v); I.append(idx + k); k += len(p)
        V, I = np.concatenate(V), np.concatenate(I)
        while len(buf) % 4: buf.append(0)
        a = len(buf); buf += V.tobytes(); b = len(buf); buf += I.astype('<u2').tobytes(); H[n] = [a, len(V), b, int(I.size), int(n.startswith('hedge'))]; print(n, len(V), len(I))
    h = json.dumps(dict(m=H), separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); z = gzip.compress(np.uint32([len(h)]).tobytes() + h + bytes(buf), 9); f = OUT + ('trees_n.bin' if NIGHT else 'trees_d.bin'); open(f, 'wb').write(z); print(f, len(z) // 1024, 'KB'); import pickle; pickle.dump(OCC, open(TMP + ('tocc_n.pkl' if NIGHT else 'tocc_d.pkl'), 'wb'))
if __name__ == '__main__': 'noart' in sys.argv or atlas(); main()

"""Leaf sprays built from scanned leaves, and four trees plus two bushes made of them."""
import os
import numpy as np, cv2, math, random
RAW = os.environ.get('RAW', os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/raw/')
def leaves(n, grid, size=300):
    c = cv2.imread(f'{RAW}{n}/{n}_2K-JPG_Color.jpg'); a = cv2.imread(f'{RAW}{n}/{n}_2K-JPG_Opacity.jpg', 0); H = c.shape[0]; out = []
    cnt, _ = cv2.findContours((a > 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for k in cnt:
        x, y, w, h = cv2.boundingRect(k)
        if w * h < 20000: continue
        m = max(w, h); s = np.zeros((m, m, 4), np.uint8); oy, ox = (m - h) // 2, (m - w) // 2; mk = np.zeros_like(a); cv2.drawContours(mk, [k], -1, 255, -1); s[oy:oy+h, ox:ox+w, :3] = c[y:y+h, x:x+w]; s[oy:oy+h, ox:ox+w, 3] = np.minimum(a, mk)[y:y+h, x:x+w]; out.append(cv2.resize(s, (size, size), interpolation=cv2.INTER_AREA))
    return out
def spray(LV, P, seed, n, lsize, spread, droop=0, tint=(1, 1, 1), stem=(38, 56, 70)):
    """one card: a twig with leaves, later leaves shade earlier ones"""
    r = random.Random(seed); img = np.zeros((P, P, 3), np.float32); al = np.zeros((P, P), np.float32); base = (P * .5, P * .97)
    tw = [(base, (P * (.5 + r.uniform(-.06, .06)), P * .12))]
    for i in range(8): t = .10 + .10 * i; sd = -1 if i % 2 else 1; b = (base[0] + (tw[0][1][0] - base[0]) * t, base[1] + (tw[0][1][1] - base[1]) * t); L = P * spread * 1.12 * (1 - .5 * t) * r.uniform(.75, 1.05); a = r.uniform(.6, 1.15); tw.append((b, (b[0] + sd * L * math.sin(a), b[1] - L * math.cos(a) + droop * P)))
    m = np.zeros((P, P), np.uint8)
    for i, (p, q) in enumerate(tw): cv2.line(m, tuple(int(v) for v in p), tuple(int(v) for v in q), 255, max(1, int(P * (.014 if i == 0 else .008))), cv2.LINE_AA)
    k = m.astype(np.float32) / 255; img += k[..., None] * np.array(stem, np.float32); al = np.maximum(al, k)
    pts = []
    for i in range(n): p, q = tw[0] if r.random() < .3 else r.choice(tw[1:]); t = r.random() ** .7 * .95 + .08; pts.append((min(P * .95, max(P * .05, p[0] + (q[0] - p[0]) * t + r.gauss(0, P * .022))), min(P * .94, max(P * .06, p[1] + (q[1] - p[1]) * t + r.gauss(0, P * .022)))))
    r.shuffle(pts)
    for i, (x, y) in enumerate(pts):
        lf = r.choice(LV); s = lsize * P * r.uniform(.72, 1.15); an = r.uniform(-180, 180) if r.random() < .25 else r.gauss(0, 48); sq = r.uniform(.45, 1); sk = r.uniform(-.25, .25); c, d = math.cos(math.radians(an)), math.sin(math.radians(an)); k = s / lf.shape[0]; A = np.array([[c * sq, -d], [d * sq, c]]) @ np.array([[1, sk], [0, 1]]) * k; C = np.array([lf.shape[1] / 2, lf.shape[0] / 2]); M = np.hstack([A, (np.array([x, y]) - A @ C)[:, None]])
        w = cv2.warpAffine(lf, M, (P, P), flags=cv2.INTER_AREA); a = w[..., 3].astype(np.float32) / 255; dep = i / n; v = (.50 + .55 * dep) * r.uniform(.82, 1.14); hue = r.uniform(-.07, .07)
        sh = cv2.warpAffine(a, np.float32([[1, 0, P * .012], [0, 1, P * .016]]), (P, P)); sh = cv2.GaussianBlur(sh, (0, 0), P * .010); img *= (1 - .42 * sh[..., None])
        col = w[..., :3].astype(np.float32) * v * np.array([tint[2], tint[1], tint[0]]) * np.array([1, 1 + hue * .5, 1 + hue]); img = img * (1 - a[..., None]) + col * a[..., None]; al = np.maximum(al, a)
    f = img.copy(); g = al.copy()                                            # bleed colour outwards so edges stay green when small
    for s in (2, 5, 12, 30): b = cv2.GaussianBlur(img * al[..., None], (0, 0), s); w = cv2.GaussianBlur(al, (0, 0), s); mm = (g < .02) & (w > .002); f[mm] = (b / np.maximum(w, 1e-4)[..., None])[mm]; g[mm] = 1
    f[g < .02] = (40, 90, 60); f = np.where(al[..., None] > .5, img / np.maximum(al, .5)[..., None] if False else img, f)
    return np.dstack([np.clip(f, 0, 255), al * 255]).astype(np.uint8)
def tufts(P, seed):
    r = random.Random(seed); img = np.zeros((P, P, 3), np.float32); al = np.zeros((P, P), np.float32); n = 120
    for i in range(n):
        x0 = P * r.uniform(.12, .88); h = P * r.uniform(.35, .95) * (1 - abs(x0 / P - .5) * .7); bend = P * r.uniform(-.28, .28); w = P * r.uniform(.006, .013); L = [];  Rr = []
        for t in np.linspace(0, 1, 9): x = x0 + bend * t * t; y = P - h * t * (1 - .12 * t * abs(bend) / P); ww = w * (1 - t ** 1.6) + .3; L.append((x - ww, y)); Rr.append((x + ww, y))
        m = np.zeros((P, P), np.uint8); cv2.fillPoly(m, [np.array(L + Rr[::-1], np.float32).round().astype(np.int32)], 255, cv2.LINE_AA); a = m.astype(np.float32) / 255; g = np.linspace(1.25, .45, P)[:, None, None]; c = np.array(r.choice([(38, 104, 84), (30, 92, 70), (52, 120, 112), (60, 128, 140), (26, 80, 58)]), np.float32) * r.uniform(.8, 1.2); img = img * (1 - a[..., None]) + c * g * a[..., None]; al = np.maximum(al, a)
    f = np.where(al[..., None] > .4, img, np.array((34, 92, 72), np.float32)); return np.dstack([np.clip(f, 0, 255), al * 255]).astype(np.uint8)
def atlas(out, P=512):
    A, B, C = leaves('LeafSet025', 3), leaves('LeafSet014', 3), leaves('LeafSet010', 2); print('leaves', len(A), len(B), len(C))
    T1, T2 = (.86, .80, .7), (.78, .76, .85); cards = [spray(A, P, 1, 78, .15, .42, .02, T1), spray(A, P, 2, 88, .14, .45, .03, T1), spray(B, P, 3, 130, .12, .42, 0, T2), spray(B, P, 4, 150, .11, .45, .02, T2), spray(C, P, 5, 105, .13, .42, .02, (.62, .82, .8)), spray(B, P, 6, 210, .08, .46, 0, (.72, .72, .75)), tufts(P, 7), tufts(P, 8)]
    im = np.zeros((P * 2, P * 4, 4), np.uint8)
    for i, c in enumerate(cards): im[i // 4 * P:i // 4 * P + P, i % 4 * P:i % 4 * P + P] = c
    im[-1] = im[-2]; cv2.imwrite(out, im); return im
def twig(P, seed, n=9, snow=.62):
    """a bare winter spray: forking twigs with snow lying along them"""
    r = random.Random(seed); K = 3; Q = P * K; wood, sn = np.zeros((Q, Q), np.uint8), np.zeros((Q, Q), np.uint8)
    def go(x, y, a, L, w, d):
        for i in range(4):
            a += r.gauss(0, .10); nx, ny = x + math.sin(a) * L / 4, y - math.cos(a) * L / 4; cv2.line(wood, (int(x), int(y)), (int(nx), int(ny)), 255, max(2, int(w)), cv2.LINE_AA)
            if r.random() < snow: o = w * .42 + 1; cv2.line(sn, (int(x + o * .5), int(y - o)), (int(nx + o * .5), int(ny - o)), 255, max(2, int(w * r.uniform(.6, 1.15))), cv2.LINE_AA)
            x, y = nx, ny; w *= .90
            if d < 4 and (i > 0 or d): go(x, y, a + (1 if (i + d) % 2 else -1) * r.uniform(.45, .95), L * r.uniform(.42, .66), w * .62, d + 1)
        if d < 4: go(x, y, a + r.gauss(0, .2), L * .55, w * .8, d + 1)
    go(Q * .5, Q * .99, r.gauss(0, .05), Q * .45, Q * .0125, 0); a = cv2.resize(wood, (P, P), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; b = cv2.resize(sn, (P, P), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; al = np.maximum(a, b); al = np.clip(al * 1.5, 0, 1); c = np.array((40, 50, 60), np.float32); w = np.array((236, 226, 218), np.float32); img = c + (w - c) * np.clip(b / np.maximum(a * .55 + b, .02), 0, 1)[..., None]; bl = cv2.GaussianBlur(img * al[..., None], (0, 0), 9) / np.maximum(cv2.GaussianBlur(al, (0, 0), 9), 1e-3)[..., None]; img = np.where(al[..., None] > .02, img, bl); return np.dstack([np.clip(img, 0, 255), al * 255]).astype(np.uint8)
def snowed(im, seed, k=.55, drop=2):
    """settle snow on the upper edges of a spray"""
    a = im[..., 3].astype(np.float32) / 255; P = im.shape[0]; up = cv2.warpAffine(a, np.float32([[1, 0, 0], [0, 1, P * .016]]), (P, P)); e = np.clip(a - up * .9, 0, 1); rg = np.random.default_rng(seed); nz = cv2.resize(rng := rg.random((P // 14, P // 14)).astype(np.float32), (P, P), interpolation=cv2.INTER_CUBIC); hi = cv2.GaussianBlur(im[..., 1].astype(np.float32), (0, 0), 2); hi = np.clip((hi - 60) / 90, 0, 1); m = np.clip(cv2.GaussianBlur(e, (0, 0), 1.6) * 2.2 + np.clip(nz * 1.6 - .75, 0, 1) * hi * 1.4, 0, 1) * k * 1.6; m = np.clip(m, 0, 1)[..., None] * (a[..., None] > .1); o = im.astype(np.float32); o[..., :3] = o[..., :3] * (1 - m) * (1 - .25 * (1 - m)) + np.array((238, 228, 220), np.float32) * m; return np.clip(o, 0, 255).astype(np.uint8)
def winter_atlas(out, P=512):
    B = leaves('LeafSet014', 3); T = tufts(P, 7), tufts(P, 8); ev = snowed(spray(B, P, 6, 230, .075, .46, 0, (.34, .42, .42)), 3, .75)
    def frost(t, s): f = t.astype(np.float32); g = np.linspace(.75, .25, P)[:, None, None]; f[..., :3] = f[..., :3] * (1 - g) * .8 + np.array((225, 218, 208), np.float32) * g; return f.astype(np.uint8)
    cards = [twig(P, 1), twig(P, 2), twig(P, 3), twig(P, 4), twig(P, 5), ev, frost(T[0], 1), frost(T[1], 2)]; im = np.zeros((P * 2, P * 4, 4), np.uint8)
    for i, c in enumerate(cards): im[i // 4 * P:i // 4 * P + P, i % 4 * P:i % 4 * P + P] = c
    cv2.imwrite(out, im); return im
def grow(seed, cards, kind='tree', dens=1.0):
    """returns twigs [(p, q, r0, r1)] and leaf cards [(centre, up, side, size, atlas cell)], for a tree one unit tall"""
    r = random.Random(seed); np.random.seed(seed); twigs, ends = [], []
    def br(p, d, L, rad, lev):
        n = 3 if lev < 2 else 2; q = p
        for i in range(n):
            d = d + np.array([r.gauss(0, .12), r.gauss(.02 if lev else 0, .06) + (.05 if lev > 1 else 0), r.gauss(0, .12)]) * (1 if lev else .5); d /= np.linalg.norm(d); e = q + d * L / n; r1 = rad * (1 - .22 * (1 if lev else .8)); twigs.append((q, e, rad, r1, lev)); q, rad = e, r1
            if lev >= 1 and lev < 3:
                for _ in range(1 if lev == 1 else 1): s = d + np.array([r.gauss(0, .8), r.uniform(-.1, .5), r.gauss(0, .8)]); s /= np.linalg.norm(s); br(q, s, L * r.uniform(.45, .7), rad * .55, lev + 1)
            if lev >= 2: ends.append((q, d))
        if lev < 3:
            k = {0: 6, 1: 3, 2: 2}[lev]
            for i in range(k):
                a = i / k * 2 * math.pi + r.uniform(-.5, .5); tilt = r.uniform(.35, 1.0) if lev == 0 else r.uniform(.4, .9); u = np.cross(d, [1, 0, .3]); u /= np.linalg.norm(u); v = np.cross(d, u); s = d * math.cos(tilt) + (u * math.cos(a) + v * math.sin(a)) * math.sin(tilt); br(q, s, L * (r.uniform(.85, 1.15) if lev == 0 else r.uniform(.5, .75)), rad * (.52 if lev == 0 else .6), lev + 1)
        else: ends.append((q, d))
    br(np.zeros(3), np.array([0, 1., 0]), .27, .021, 0); P = np.array([e[0] for e in ends]); top = P[:, 1].max(); sc = .95 / top; C = []
    twigs = [(p * sc, q * sc, a * sc, b * sc, l) for p, q, a, b, l in twigs]; cen = P.mean(0) * sc; ext = np.abs(P * sc - cen).max(0)
    want = int(1050 * dens)
    while len(C) < want:
        p, d = r.choice(ends); p = p * sc + np.random.normal(0, .042, 3); o = (p - cen) / ext
        if p[1] < .22: continue
        up = o * .7 + np.array([r.gauss(0, .5), r.uniform(-.25, .7), r.gauss(0, .5)]); up /= np.linalg.norm(up); sd = np.cross(up, [r.gauss(0, 1), r.gauss(0, .5), r.gauss(0, 1)]); sd /= np.linalg.norm(sd); C.append((p, up, sd, r.uniform(.085, .125), r.choice(cards)))
    return twigs, C, cen, ext
def bushy(seed, cards, n=95):
    r = random.Random(seed); C = []
    for i in range(n):
        a, e = r.uniform(0, 6.283), math.asin(r.random()); d = np.array([math.cos(a) * math.cos(e), math.sin(e) * .9, math.sin(a) * math.cos(e)]); p = d * r.uniform(.45, .85) + np.array([0, .12, 0]); up = d + np.array([r.gauss(0, .4), r.uniform(-.1, .6), r.gauss(0, .4)]); up /= np.linalg.norm(up); sd = np.cross(up, [r.gauss(0, 1), r.gauss(0, .5), r.gauss(0, 1)]); sd /= np.linalg.norm(sd); C.append((p, up, sd, r.uniform(.34, .5), r.choice(cards)))
    return [], C, np.array([0, .3, 0]), np.array([.9, .8, .9])
if __name__ == '__main__':
    im = (winter_atlas if 'winter' in __import__('sys').argv else atlas)(os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/tmp/leaf.png'); bgc = np.full((*im.shape[:2], 3), (200, 170, 140), np.float32); a = im[..., 3:].astype(np.float32) / 255; cv2.imwrite('/tmp/leaf.jpg', cv2.resize((bgc * (1 - a) + im[..., :3] * a).astype(np.uint8), None, fx=.7, fy=.7, interpolation=cv2.INTER_AREA))

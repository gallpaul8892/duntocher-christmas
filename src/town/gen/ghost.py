"""Nothing should stop you that you can't see. Goes over everything solid in a tile and takes out what has nothing drawn along it: the far side of a hedge taken for a house, a shed that was moved away, a fence whose panels were left out."""
import math, numpy as np
G = .25; PAN = {'hedge', 'tim', 'rail', 'palis', 'guard', 'pal', 'armco', 'hoop', 'gate'}
def q9(a, b, w=.1):
    """one stretch too tall to jump, in the shape the game reads that way"""
    a, b = np.array(a[:2], float), np.array(b[:2], float); l = np.linalg.norm(b - a) + 1e-9; u = (b - a) / l; n = np.array([-u[1], u[0]]) * w; return [[float(v) for v in p] for p in (a, b, b + n + u * w * .5, a + n)]
def grids(m, inst, trees, box, gy):
    """two pictures of the tile from above: everything standing, and hedges and fence panels alone"""
    import cv2
    x0, z0, x1, z1 = box; W, H = int((x1 - x0) / G), int((z1 - z0) / G); A = [np.zeros((H, W), np.uint8) for _ in range(2)]
    def put(x, z, k): ix = np.floor((np.asarray(x) - x0) / G).astype(int); iz = np.floor((np.asarray(z) - z0) / G).astype(int); ok = (ix >= 0) & (iz >= 0) & (ix < W) & (iz < H); A[k][iz[ok], ix[ok]] = 1
    def line(a, b, k=0): n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / .2)); t = np.linspace(0, 1, n + 1); put(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, k)
    for M in m.values():
        for P in M['P']:
            P = np.asarray(P)
            if P.ndim != 2 or len(P) < 3: continue
            g = gy(P[:, 0].mean(), P[:, 2].mean())
            if len(P) <= 8:
                if P[:, 1].max() < g + .12 or P[:, 1].min() > g + 2.4: continue
                for i in range(len(P)): line(P[i][[0, 2]], P[(i + 1) % len(P)][[0, 2]])
            else: q = P[(P[:, 1] > g + .1) & (P[:, 1] < g + 2.6)]; put(q[:, 0], q[:, 2], 0)
    for i in inst:
        nm, x, z, ux, uz, sx = i[0], i[1], i[3], i[5], i[6], i[7]
        if nm.startswith('win') or nm in ('light', 'dish', 'aerial', 'pot', 'cowl'): continue
        big = nm in PAN; r = sx * .5 if big else 1.0 if nm in ('shed', 'gar', 'busshel') or nm.startswith('car') else .5
        for o in ((0,) if big else (-r * .7, 0, r * .7)): a, b = (x - ux * r - uz * o, z - uz * r + ux * o), (x + ux * r - uz * o, z + uz * r + ux * o); line(a, b); big and line(a, b, 1)
    for t in trees: line((t[1] - .2, t[3]), (t[1] + .2, t[3]))
    k = np.ones((3, 3), np.uint8); return cv2.dilate(A[0], np.ones((5, 5), np.uint8)), cv2.dilate(A[1], k), cv2.dilate(A[0], np.ones((9, 9), np.uint8))
def clean(sol, inst, m, trees, I, J, gy, wet=None):
    """-> which to drop, and what goes in instead"""
    X0, Z0 = I * 96 - 672, J * 96 - 768; PAD = 24; box = (X0 - PAD, Z0 - PAD, X0 + 96 + PAD, Z0 + 96 + PAD); A, P, B = grids(m, inst, trees, box, gy); W, H = A.shape[1], A.shape[0]
    def run(a, b, g=A):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(2, int(L / .25)); o = []
        for j in range(n): x, z = a[0] + (b[0] - a[0]) * (j + .5) / n, a[1] + (b[1] - a[1]) * (j + .5) / n; ix, iz = int((x - box[0]) / G), int((z - box[1]) / G); o.append(0 <= ix < W and 0 <= iz < H and g[iz, ix] > 0)
        return np.array(o)
    edge = lambda p: min(abs(p[0] - X0), abs(p[0] - X0 - 96), abs(p[1] - Z0), abs(p[1] - Z0 - 96)) < .06; drop, add = [], []
    water = lambda a, b: wet is not None and wet((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    def lines(c):
        for a, b in zip(c, c[1:]):
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L < .05: continue
            if water(a, b): add.append(q9(a, b)); continue
            r = run(a, b)
            if r.all(): add.append([[float(a[0]), float(a[1])], [float(b[0]), float(b[1])]]); continue
            n = len(r); i = 0
            while i < n:
                if not r[i]: i += 1; continue
                j = i
                while j < n and (r[j] or (j + 1 < n and r[j + 1]) or (j + 2 < n and r[j + 2])): j += 1
                j = min(j, n)
                if (j - i) * L / n > .3: add.append([[float(a[k] + (b[k] - a[k]) * t) for k in (0, 1)] for t in (i / n, j / n)])
                i = j + 1
    for q, s in enumerate(sol):
        n = len(s)
        if n < 2: continue
        if n == 2:
            if water(*s): drop.append(q); add.append(q9(*s))
            elif not run(*s).all(): k = len(add); lines(s); (len(add) == k + 1 and np.allclose(add[k], s)) and add.pop() or drop.append(q)
            continue
        area = abs(sum(s[i][0] * s[(i + 1) % n][1] - s[(i + 1) % n][0] * s[i][1] for i in range(n)) / 2); E = [(s[i], s[(i + 1) % n]) for i in range(n)]; Lc = math.dist(E[-1][0][:2], E[-1][1][:2])
        if n == 3 or (Lc > .8 and edge(s[0]) and edge(s[-1]) and run(*E[-1]).mean() < .7): drop.append(q); lines(s); continue
        if Lc > .8 and run(*E[-1], P).mean() < .5 and np.concatenate([run(a, b, P) for a, b in E[:-1]]).mean() > .55: drop.append(q); lines(s); continue
        if area < 5:
            if n == 4:
                x, z = np.mean(s, 0)[:2]; ix, iz = int((x - box[0]) / G), int((z - box[1]) / G)
                if 0 <= ix < W and 0 <= iz < H and not A[iz, ix] and np.concatenate([run(a, b) for a, b in E]).mean() < .25: drop.append(q)
            continue
        if any(water(a, b) for a, b in E) or not (X0 - 12 < np.mean(s, 0)[0] < X0 + 108 and Z0 - 12 < np.mean(s, 0)[1] < Z0 + 108): continue
        R = [(math.dist(a[:2], b[:2]), run(a, b, B).mean()) for a, b in E]
        if any(L > 1.6 and f < .15 for L, f in R) and sum(L * f for L, f in R) > 0: drop.append(q); add += [q9(a, b) for (a, b), (L, f) in zip(E, R) if not (L > 1.6 and f < .15)]
    return drop, add

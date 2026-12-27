"""Mesh builder for the photo-real street. World units: 0.7114 per metre, x east, z south, y up."""
import numpy as np, math, random
S = .7114
Y = np.array([0, 1., 0])
_c3 = np.cross
def cross(a, b):
    if np.ndim(a) == 1 and np.ndim(b) == 1: a0, a1, a2 = a; b0, b1, b2 = b; return np.array([a1 * b2 - a2 * b1, a2 * b0 - a0 * b2, a0 * b1 - a1 * b0], float)
    return _c3(a, b)
def nrm(v): v = np.asarray(v, float); return v / (np.linalg.norm(v) or 1)
def lin(c):
    c = c.lstrip('#'); return tuple(((int(c[i:i+2], 16) / 255 + .055) / 1.055) ** 2.4 if int(c[i:i+2], 16) > 10 else int(c[i:i+2], 16) / 255 / 12.92 for i in (0, 2, 4))

class Patch:
    """a flat rectangle that owns a piece of the light map"""
    def __init__(s, O, U, V, dens):
        s.O, s.U, s.V = map(lambda a: np.asarray(a, float), (O, U, V)); s.lu, s.lv = np.linalg.norm(s.U), np.linalg.norm(s.V)
        s.n = nrm(cross(s.U, s.V)); s.w = max(2, int(math.ceil(s.lu * dens)) + 1); s.h = max(2, int(math.ceil(s.lv * dens)) + 1); s.x = s.y = 0
    def ab(s, P):
        q = np.asarray(P) - s.O; return np.clip((q @ s.U) / s.lu ** 2, 0, 1), np.clip((q @ s.V) / s.lv ** 2, 0, 1)

class Mesh:
    def __init__(s): s.P, s.N, s.T, s.K, s.A, s.I, s.pt, s.n = [], [], [], [], [], [], [], 0
    def add(s, P, n, uv, col, dirt, patch, idx):
        m = len(P); s.P.append(np.asarray(P, float)); s.N.append(np.tile(n, (m, 1)) if np.ndim(n) == 1 else np.asarray(n)); s.T.append(np.asarray(uv, float))
        s.K.append(np.tile([*col, dirt], (m, 1)))
        a = np.zeros((m, 2)) if patch is None or isinstance(patch, str) else np.stack(patch.ab(P), 1); s.A.append(a); s.pt.append((patch, m)); s.I.append(np.asarray(idx) + s.n); s.n += m

class World:
    def __init__(s): s.m = {}; s.patches = []; s.occ = []; s.boxes = []; s.rng = random.Random(7)
    def mesh(s, k): return s.m.setdefault(k, Mesh())
    def patch(s, O, U, V, dens=10): p = Patch(O, U, V, dens); s.patches.append(p); return p
    def poly(s, mat, pts, col, patch=None, dirt=0, uv=None, off=(0, 0), dens=8, occ=True, two=False):
        """convex polygon, points anticlockwise seen from outside"""
        P = np.asarray(pts, float); n = nrm(cross(P[1] - P[0], P[2] - P[0]))
        if np.isnan(n).any() or np.linalg.norm(cross(P[1] - P[0], P[2] - P[0])) < 1e-9: return
        if abs(n[1]) > .98: T = np.array([1., 0, 0])
        else: T = nrm(cross(Y, n))
        B = cross(n, T)
        if uv is None: uv = np.stack([P @ T + off[0], P @ B + off[1]], 1)
        if patch is None:
            a, b = P @ T, P @ B; lo = np.array([a.min(), b.min()]); hi = np.array([a.max(), b.max()])
            if min(hi - lo) < 1e-6: return
            O = P[0] + T * (lo[0] - a[0]) + B * (lo[1] - b[0]); patch = s.patch(O, T * (hi[0] - lo[0]), B * (hi[1] - lo[1]), dens)
        s.mesh(mat).add(P, n, uv, col, dirt, patch, [[0, i, i + 1] for i in range(1, len(P) - 1)])
        if two: s.mesh(mat).add(P[::-1], -n, np.asarray(uv)[::-1], col, dirt, patch, [[0, i, i + 1] for i in range(1, len(P) - 1)])
        if occ: s.occ.append((P, n, col))
    def cyl(s, mat, p, q, r0, r1, col, seg=8, cap=False, dirt=0, dens=6, occ=True):
        p, q = np.asarray(p, float), np.asarray(q, float); ax = nrm(q - p); a = nrm(cross(ax, Y if abs(ax[1]) < .9 else [1., 0, 0])); b = cross(ax, a); L = np.linalg.norm(q - p)
        A = [i / seg * 2 * math.pi for i in range(seg + 1)]; P, N, T = [], [], []
        for t in A:
            d = a * math.cos(t) + b * math.sin(t); P += [p + d * r0, q + d * r1]; N += [d, d]; T += [[t * r0, 0], [t * r0, L]]
        idx = []
        for i in range(seg): k = i * 2; idx += [[k, k + 3, k + 1], [k, k + 2, k + 3]]
        P = np.array(P); n0 = cross(P[idx[0][1]] - P[idx[0][0]], P[idx[0][2]] - P[idx[0][0]])
        if n0 @ N[0] < 0: idx = [[i, k, j] for i, j, k in idx]
        s.mesh(mat).add(P, np.array(N), T, col, dirt, 'v', idx)            # 'v' = lit per vertex
        if occ:
            for i in range(0, seg, 1): s.occ.append((np.array([P[2*i], P[2*i+2], P[2*i+3], P[2*i+1]]), np.array(N[2*i]), col))
        if cap:
            C = [q + (a * math.cos(t) + b * math.sin(t)) * r1 for t in A[:-1]]; n = nrm(cross(C[1] - C[0], C[2] - C[0])); C = C if n @ ax > 0 else C[::-1]
            s.mesh(mat).add(C, ax, [[0, 0]] * seg, col, dirt, 'v', [[0, i, i + 1] for i in range(1, seg - 1)])

class Frame:
    """a wall seen from outside: u runs right, v up, d out. All sizes in metres."""
    def __init__(s, w, p0, p1, y, h, mat, col, dirt=.5, dens=20, off=None):
        s.w = w; p0, p1 = np.array([p0[0], y, p0[1]], float), np.array([p1[0], y, p1[1]], float); s.O = p0; s.U = nrm(p1 - p0); s.N = cross(s.U, Y); s.W = np.linalg.norm(p1 - p0) / S; s.H = h
        s.mat, s.col, s.dirt = mat, col, dirt; s.holes = []; s.dens = dens; s.off = off or (w.rng.random() * 40, w.rng.random() * 40)
        s.pat = w.patch(s.P(0, 0), s.U * s.W * S, Y * h * S, dens); s.zones = []
    def P(s, u, v, d=0): return s.O + s.U * u * S + Y * v * S + s.N * d * S
    def sub(s, u, v, d=0): return s.P(u, v, d)
    def q(s, mat, u0, v0, u1, v1, d, col, dirt=0, uv=None, dens=None, patch=None, occ=True):
        s.w.poly(mat, [s.P(u0, v0, d), s.P(u1, v0, d), s.P(u1, v1, d), s.P(u0, v1, d)], col, patch, dirt, uv, s.off, dens or s.dens, occ)
    def box(s, mat, u0, u1, v0, v1, d0, d1, col, dirt=0, faces='flrtu', dens=None, par=None, uv=None, occ=True):
        w, P, o = s.w, s.P, s.off; k = dict(dirt=dirt, off=o, dens=dens or s.dens, patch=par, occ=occ)
        if 'f' in faces: w.poly(mat, [P(u0, v0, d1), P(u1, v0, d1), P(u1, v1, d1), P(u0, v1, d1)], col, uv=uv, **k)
        if 'l' in faces: w.poly(mat, [P(u0, v0, d0), P(u0, v0, d1), P(u0, v1, d1), P(u0, v1, d0)], col, **k)
        if 'r' in faces: w.poly(mat, [P(u1, v0, d1), P(u1, v0, d0), P(u1, v1, d0), P(u1, v1, d1)], col, **k)
        if 't' in faces: w.poly(mat, [P(u0, v1, d1), P(u1, v1, d1), P(u1, v1, d0), P(u0, v1, d0)], col, **k)
        if 'u' in faces: w.poly(mat, [P(u0, v0, d0), P(u1, v0, d0), P(u1, v0, d1), P(u0, v0, d1)], col, **k)
    def hole(s, u0, v0, u1, v1, dep=.14, col=None, mat=None):
        s.holes.append((u0, v0, u1, v1)); c = col or s.col; m = mat or s.mat; P, w = s.P, s.w; k = dict(dirt=.2, off=s.off, dens=10)
        w.poly(m, [P(u0, v0, -dep), P(u0, v1, -dep), P(u0, v1, 0), P(u0, v0, 0)], c, **k)
        w.poly(m, [P(u1, v0, 0), P(u1, v1, 0), P(u1, v1, -dep), P(u1, v0, -dep)], c, **k)
        w.poly(m, [P(u0, v1, 0), P(u0, v1, -dep), P(u1, v1, -dep), P(u1, v1, 0)], c, **k)
        w.poly(m, [P(u0, v0, 0), P(u1, v0, 0), P(u1, v0, -dep), P(u0, v0, -dep)], c, **k)
    def zone(s, u0, v0, u1, v1, mat, col, dirt=None): s.zones.append((u0, v0, u1, v1, mat, col, s.dirt if dirt is None else dirt))
    def finish(s, top=None):
        """emit the wall around its openings; top(u) optionally gives a gable outline"""
        us = sorted({0, s.W, *[c for h in s.holes for c in (h[0], h[2])], *[c for z in s.zones for c in (z[0], z[2])]}); vs = sorted({0, s.H, *[c for h in s.holes for c in (h[1], h[3])], *[c for z in s.zones for c in (z[1], z[3])]})
        us = [u for u in us if -1e-6 <= u <= s.W + 1e-6]; vs = [v for v in vs if -1e-6 <= v <= s.H + 1e-6]
        for a, b in zip(vs, vs[1:]):
            if b - a < 1e-5: continue
            run = None; m = (a + b) / 2
            def flush():
                if run: s.q(run[2][0], run[0], a, run[1], b, 0, run[2][1], run[2][2], patch=s.pat)
            for c, d in zip(us, us[1:]):
                if d - c < 1e-5: continue
                k = (c + d) / 2
                if any(h[0] < k < h[2] and h[1] < m < h[3] for h in s.holes): flush(); run = None; continue
                st = (s.mat, s.col, s.dirt)
                for z in s.zones:
                    if z[0] < k < z[2] and z[1] < m < z[3]: st = z[4:]
                if run and run[2] == st and abs(run[1] - c) < 1e-6: run[1] = d
                else: flush(); run = [c, d, st]
            flush()

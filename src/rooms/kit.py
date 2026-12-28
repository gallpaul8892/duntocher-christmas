"""Building blocks for the rooms: everything that is not a ready-made model. Metres, y up, z towards the door, back wall at -z."""
import numpy as np, math, random
A = lambda *v: np.array(v, float)
nrm = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
def rotY(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rotX(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def rotZ(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
class G:
    """a bag of triangles with one material"""
    def __init__(s): s.P, s.N, s.U, s.I, s.n = [], [], [], [], 0
    def add(s, P, N, U, I): P = np.asarray(P, float).reshape(-1, 3); s.P.append(P); s.N.append(np.broadcast_to(np.asarray(N, float), P.shape).copy()); s.U.append(np.asarray(U, float).reshape(-1, 2)); s.I.append(np.asarray(I, int).reshape(-1, 3) + s.n); s.n += len(P); return s
    def arr(s): return np.concatenate(s.P), nrm(np.concatenate(s.N)), np.concatenate(s.U), np.concatenate(s.I)
    def poly(s, pts, uv=None, n=None, k=1.):
        P = np.asarray(pts, float); n = nrm(np.cross(P[1] - P[0], P[2] - P[0])) if n is None else np.asarray(n, float)
        if uv is None:
            t = nrm(np.cross([0, 1, 0], n)) if abs(n[1]) < .9 else A(1, 0, 0); b = np.cross(n, t); uv = np.stack([P @ t, P @ b], 1) * k
        return s.add(P, n, uv, [[0, i, i + 1] for i in range(1, len(P) - 1)])
    def box(s, x0, x1, y0, y1, z0, z1, b=.004, faces='fblrtu', k=1., grain='x'):
        """a box with its edges eased, so they catch the light; grain = the axis the wood runs along"""
        lo, hi = A(min(x0, x1), min(y0, y1), min(z0, z1)), A(max(x0, x1), max(y0, y1), max(z0, z1)); b = min(b, *(hi - lo) / 2.05); L, H = lo + b, hi - b; g = 'xyz'.index(grain); off = (lo[0] * 1.37 + lo[1] * 2.11 + lo[2] * .77) % 7
        def uv(P, ax): o = [a for a in range(3) if a != ax]; u = g if g != ax else o[0]; v = [a for a in o if a != u][0]; return np.stack([P[:, u] + off, P[:, v] + off * .37], 1) * k
        F = dict(r=(0, 1), l=(0, -1), t=(1, 1), u=(1, -1), f=(2, 1), b=(2, -1)); C = {}
        for q in faces:
            ax, sg = F[q]; a1, a2 = [(1, 2), (2, 0), (0, 1)][ax]; P = np.zeros((4, 3)); P[:, ax] = (hi if sg > 0 else lo)[ax]; c = [(0, 0), (1, 0), (1, 1), (0, 1)]; c = c if sg > 0 else c[::-1]
            for i, (e, f) in enumerate(c): P[i, a1] = (H if e else L)[a1]; P[i, a2] = (H if f else L)[a2]
            n = np.zeros(3); n[ax] = sg; s.add(P, n, uv(P, ax), [[0, 1, 2], [0, 2, 3]]); C[q] = 1
        if b > 1e-5:                                                        # the eased edges, shaded round the corner
            for ax in range(3):
                a1, a2 = (ax + 1) % 3, (ax + 2) % 3; nm = {(0, 1): 'r', (0, -1): 'l', (1, 1): 't', (1, -1): 'u', (2, 1): 'f', (2, -1): 'b'}
                for e in (-1, 1):
                    for f in (-1, 1):
                        if nm[(a1, e)] not in C or nm[(a2, f)] not in C: continue
                        P = np.zeros((4, 3)); N = np.zeros((4, 3)); X = lambda sg, a: (hi if sg > 0 else lo)[a]; Y = lambda sg, a: (H if sg > 0 else L)[a]
                        for i, (t, w) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): P[i, ax] = (H if t else L)[ax]; P[i, a1] = Y(e, a1) if w else X(e, a1); P[i, a2] = X(f, a2) if w else Y(f, a2); N[i, a1 if not w else a2] = e if not w else f
                        I = [[0, 1, 2], [0, 2, 3]]; n = np.cross(P[1] - P[0], P[2] - P[0]); I = I if n @ N.mean(0) > 0 else [i[::-1] for i in I]; s.add(P, N, uv(P, a2 if f else a1), I)
            for e in (-1, 1):
                for f in (-1, 1):
                    for g_ in (-1, 1):
                        if ('r' if e > 0 else 'l') not in C or ('t' if f > 0 else 'u') not in C or ('f' if g_ > 0 else 'b') not in C: continue
                        o = A(hi[0] if e > 0 else lo[0], hi[1] if f > 0 else lo[1], hi[2] if g_ > 0 else lo[2]); d = A(-e, -f, -g_) * b; P = [o + d * [0, 1, 1], o + d * [1, 0, 1], o + d * [1, 1, 0]]; N = [(e, 0, 0), (0, f, 0), (0, 0, g_)]; I = [0, 1, 2] if np.cross(P[1] - P[0], P[2] - P[0]) @ A(e, f, g_) > 0 else [0, 2, 1]; s.add(P, N, uv(np.array(P), 2), [I])
        return s
    def lathe(s, prof, seg=20, c=(0, 0, 0), k=1., cap=True, smooth=True, a0=0, a1=2 * math.pi):
        """spin a list of (radius, height) round the upright"""
        p = np.asarray(prof, float); c = np.asarray(c, float); th = np.linspace(a0, a1, seg + 1); d = np.diff(p, axis=0); L = np.r_[0, np.cumsum(np.linalg.norm(d, axis=1))]
        if smooth: e = np.stack([d[:, 1], -d[:, 0]], 1); e /= np.linalg.norm(e, axis=1)[:, None] + 1e-12; n = np.r_[e[:1], nrm(e[:-1] + e[1:]), e[-1:]]; rows = [(p[i], n[i], L[i]) for i in range(len(p))]; prs = [(i, i + 1) for i in range(len(p) - 1)]
        else: e = np.stack([d[:, 1], -d[:, 0]], 1); e /= np.linalg.norm(e, axis=1)[:, None] + 1e-12; rows = [q for i in range(len(p) - 1) for q in ((p[i], e[i], L[i]), (p[i + 1], e[i], L[i + 1]))]; prs = [(2 * i, 2 * i + 1) for i in range(len(p) - 1)]
        P, N, U = [], [], []
        for (r, y), (nr, ny), l in rows: P += [(c[0] + r * math.sin(t), c[1] + y, c[2] + r * math.cos(t)) for t in th]; N += [(nr * math.sin(t), ny, nr * math.cos(t)) for t in th]; U += [(t * max(p[:, 0].max(), .02) * k, l * k) for t in th]
        W = seg + 1; I = [q for a, b in prs for i in range(seg) for q in ((a * W + i, a * W + i + 1, b * W + i + 1), (a * W + i, b * W + i + 1, b * W + i))]; return s.add(P, N, U, I)
    def tube(s, path, r, seg=8, k=1., cap=True, flat=1.):
        """a rod along a path; r is one radius or one per point; flat squashes it into a strap"""
        q = np.asarray(path, float); R = np.broadcast_to(r, (len(q),)).astype(float); d = np.gradient(q, axis=0) if len(q) > 2 else np.repeat(q[1:] - q[:1], 2, 0); d = nrm(d); u = np.cross(d[0], [0, 1, 0] if abs(d[0][1]) < .9 else [1, 0, 0]); u = nrm(u); P, N, U = [], [], []; L = 0
        for i in range(len(q)):
            u = nrm(u - d[i] * (u @ d[i])); v = np.cross(d[i], u); L += np.linalg.norm(q[i] - q[i - 1]) if i else 0
            for j in range(seg + 1): t = j / seg * 2 * math.pi; o = u * math.cos(t) + v * math.sin(t) * flat; P.append(q[i] + o * R[i]); N.append(nrm(u * math.cos(t) + v * math.sin(t) / max(flat, .05))); U.append((t * R[i] * k, L * k))
        W = seg + 1; I = [z for i in range(len(q) - 1) for j in range(seg) for z in ((i * W + j, i * W + j + 1, (i + 1) * W + j + 1), (i * W + j, (i + 1) * W + j + 1, (i + 1) * W + j))]; s.add(P, N, U, I)
        if cap:
            for i, sg in ((0, -1), (len(q) - 1, 1)): c = [P[i * W + j] for j in range(seg)]; c = c if sg > 0 else c[::-1]; s.poly(c, n=d[i] * sg, k=k)
        return s
    def sweep(s, prof, path, up=(0, 1, 0), closed=False, k=1., flip=False):
        """run a moulding along a line of corners, mitred. prof = (out, up) points; out is to the right of the way you walk"""
        q = np.asarray(path, float); n = len(q); up = np.asarray(up, float); pr = np.asarray(prof, float); seg = np.array([nrm(q[(i + 1) % n] - q[i]) for i in range(n if closed else n - 1)]); rt = np.cross(seg, up); O = []
        for i in range(n):
            a = rt[i - 1] if (closed or i > 0) else rt[i]; b = rt[i % len(rt)] if (closed or i < n - 1) else rt[i - 1]; m = nrm(a + b); O.append(m / max(.3, m @ a))
        d = np.diff(pr, axis=0); en = np.stack([d[:, 1], -d[:, 0]], 1); en /= np.linalg.norm(en, axis=1)[:, None] + 1e-12; en = -en if flip else en; Lp = np.r_[0, np.cumsum(np.linalg.norm(d, axis=1))]
        for i in range(len(seg)):
            j = (i + 1) % n; L = np.linalg.norm(q[j] - q[i])
            for a in range(len(pr) - 1):
                P = [q[i] + O[i] * pr[a][0] + up * pr[a][1], q[j] + O[j] * pr[a][0] + up * pr[a][1], q[j] + O[j] * pr[a + 1][0] + up * pr[a + 1][1], q[i] + O[i] * pr[a + 1][0] + up * pr[a + 1][1]]; nn = rt[i] * en[a][0] + up * en[a][1]; I = [[0, 1, 2], [0, 2, 3]]; f = np.cross(np.subtract(P[1], P[0]), np.subtract(P[2], P[0])); I = I if f @ nn > 0 else [t[::-1] for t in I]; s.add(P, nn, [(0, Lp[a] * k), (L * k, Lp[a] * k), (L * k, Lp[a + 1] * k), (0, Lp[a + 1] * k)], I)
        return s
    def grid(s, f, nu, nv, k=(1., 1.), two=False, flip=False):
        """a surface from a function of u, v in 0..1; normals worked out from the shape"""
        u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)); P = np.array([f(a, b) for a, b in zip(u.ravel(), v.ravel())], float); Q = P.reshape(nv + 1, nu + 1, 3); du, dv = np.gradient(Q, axis=1), np.gradient(Q, axis=0); N = nrm(np.cross(du, dv)).reshape(-1, 3); N = -N if flip else N; W = nu + 1; I = np.array([z for j in range(nv) for i in range(nu) for z in ((j * W + i, j * W + i + 1, (j + 1) * W + i + 1), (j * W + i, (j + 1) * W + i + 1, (j + 1) * W + i))]); I = I[:, ::-1] if flip else I; U = np.stack([u.ravel() * k[0], v.ravel() * k[1]], 1); s.add(P, N, U, I)
        if two: s.add(P, -N, U, I[:, ::-1])
        return s
    def ball(s, c, r, seg=16, k=1., sq=(1, 1, 1)):
        n = max(5, seg // 2); c = np.asarray(c, float); sq = np.asarray(sq, float); P, N, U = [], [], []
        for i in range(n + 1):
            for j in range(seg + 1): a, b = i / n * math.pi, j / seg * 2 * math.pi; d = A(math.sin(a) * math.sin(b), math.cos(a), math.sin(a) * math.cos(b)); P.append(c + d * r * sq); N.append(d / sq); U.append((b * r * k, a * r * k))
        W = seg + 1; I = [z for i in range(n) for j in range(seg) for z in ((i * W + j, (i + 1) * W + j, (i + 1) * W + j + 1), (i * W + j, (i + 1) * W + j + 1, i * W + j + 1))]; return s.add(P, N, U, I)
    def move(s, p=(0, 0, 0), R=None, i0=0, scale=1.):
        """shift everything added since part number i0"""
        R = np.eye(3) if R is None else R
        for i in range(i0, len(s.P)): s.P[i] = s.P[i] * scale @ R.T + np.asarray(p, float); s.N[i] = s.N[i] @ R.T
        return s
LONG = dict(pewoak=.5, pewdark=.5, mahog=.28, stagefl=.35, panel2=.35, china=.3, eggshell=.35, gloss=.42, velvet=.3, card=.5, brass=.4, iron=.4, gilt=.4, zinc=.4, satin=.3)
def tess(P, N, U, I, mx, C=None):
    """cut long edges in half until none is longer than mx, so light can be stored at the corners"""
    for _ in range(9):
        E = np.sort(np.concatenate([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]), 1); L = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1); long_ = L > mx
        if not long_.any(): break
        ue, inv = np.unique(E[long_], axis=0, return_inverse=True); mid = np.full(len(E), -1); mid[np.nonzero(long_)[0]] = len(P) + inv.ravel(); a, b = ue[:, 0], ue[:, 1]; P = np.r_[P, (P[a] + P[b]) / 2]; N = np.r_[N, nrm(N[a] + N[b])]; U = np.r_[U, (U[a] + U[b]) / 2]
        if C is not None: C = np.r_[C, (C[a] + C[b]) / 2]
        m = mid.reshape(3, -1).T; k = (m >= 0).sum(1); out = [I[k == 0]]
        t, q = I[k == 3], m[k == 3]; out += [np.stack([t[:, 0], q[:, 0], q[:, 2]], 1), np.stack([q[:, 0], t[:, 1], q[:, 1]], 1), np.stack([q[:, 2], q[:, 1], t[:, 2]], 1), q]
        for r in range(3):
            o = [(r + i) % 3 for i in range(3)]; t, q = I[:, o], m[:, o]; one = (k == 1) & (q[:, 0] >= 0); two = (k == 2) & (q[:, 2] < 0)
            out += [np.stack([t[one, 0], q[one, 0], t[one, 2]], 1), np.stack([q[one, 0], t[one, 1], t[one, 2]], 1), np.stack([t[two, 0], q[two, 0], t[two, 2]], 1), np.stack([q[two, 0], q[two, 1], t[two, 2]], 1), np.stack([q[two, 0], t[two, 1], q[two, 1]], 1)]
        I = np.concatenate(out)
    return (P, N, U, I) if C is None else (P, N, U, I, C)
class Room:
    def __init__(s, id, name, w, d, h, seed=1, **k):
        s.id, s.name, s.w, s.d, s.h = id, name, w, d, h; s.g, s.tint, s.flat, s.inst, s.lights, s.pts, s.flames, s.solids, s.meta = {}, {}, [], [], [], [], [], [], dict(k); s.r = random.Random(seed); s.T = []; s.tag = ''    # T = stack of placements; tag = part of a thing that moves by itself
    # ---- placing things
    def at(s, x=0, y=0, z=0, a=0, k=1.): return _At(s, A(x, y, z), rotY(a), k)
    def _m(s): return s.T[-1] if s.T else (np.zeros(3), np.eye(3), 1.)
    def w2(s, p): t, R, k = s._m(); return np.asarray(p, float) * k @ R.T + t
    def m(s, mat, tint=(1, 1, 1)):
        """the bag for this paint; anything added is placed by the current stack when the with-block ends"""
        key = (s.tag, mat, tuple(round(float(c), 4) for c in tint)); return s.g.setdefault(key, G())
    def prop(s, name, x=0, z=0, a=0, y=0, k=1., tint=(1, 1, 1), R=None, solid=True, h=None, **o):
        t, Q, q = s._m(); s.inst.append(dict(tag=s.tag, n=name, p=s.w2((x, y, z)), R=Q @ rotY(a) @ (np.eye(3) if R is None else R), k=np.broadcast_to(np.asarray(k, float) * q, (3,)).copy(), tint=tint, solid=solid, h=h, **o))
    def light(s, g, x, y, z, col, watt, r=.05, **o): s.lights.append(dict(g=g, p=s.w2((x, y, z)), c=col, w=watt, r=r, **o))
    def pt(s, x, y, z, c=0, size=1., ph=None, em=1.): s.pts.append((*s.w2((x, y, z)), c, size, s.r.random() if ph is None else ph, em))
    def solid(s, x0, x1, z0, z1, y1=1., y0=0): c = [s.w2((x, 0, z)) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]; y = s.w2((0, y0, 0))[1]; s.solids.append(([[q[0], q[2]] for q in c], y, y + (y1 - y0)))
    # ---- big flat things that carry a picture of the light on them
    def face(s, mat, pts, chart=None, k=1., tint=(1, 1, 1), dens=1., uv=None, rot=0, off=(0, 0)):
        P = np.array([s.w2(p) for p in pts]); n = nrm(np.cross(P[1] - P[0], P[2] - P[0])); t = nrm(np.cross([0, 1, 0], n)) if abs(n[1]) < .9 else A(1, 0, 0) * (1 if n[1] > 0 else -1); b = np.cross(n, t); q = np.stack([P @ t, P @ b], 1); U = q if uv is None else np.asarray(uv, float)
        if rot: U = np.stack([U[:, 1], -U[:, 0]], 1)
        s.flat.append(dict(mat=mat, P=P, n=n, q=q, uv=(U + off) * k, chart=chart or ('f', len(s.flat)), tint=tint, dens=dens))
class _At:
    def __init__(s, r, p, R, k): s.r, s.a = r, (p, R, k)
    def __enter__(s): t, Q, q = s.r._m(); p, R, k = s.a; s.r.T.append((p * q @ Q.T + t, Q @ R, q * k)); s.n = {m: len(g.P) for m, g in s.r.g.items()}; return s.r
    def __exit__(s, *_):
        p, R, k = s.a                                                       # geometry is moved one level at a time, on the way out
        for m, g in s.r.g.items():
            if len(g.P) > s.n.get(m, 0): g.move(p, R, s.n.get(m, 0), k)
        s.r.T.pop()

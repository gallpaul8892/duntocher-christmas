"""Light one tile and write the file the game loads. python3 bake2.py I,J ... (MODE=night) [fast]"""
from base import *; import hgt, cv2, gzip, time, functools
from scipy.spatial import cKDTree
import bake as BK, kit, kitconst
from embreex import rtcore_scene as rt; from embreex.mesh_construction import TriangleMesh
from winterfn import vnoise
NIGHT = BK.NIGHT; M_ = 'n' if NIGHT else 'd'; FAST = 'fast' in sys.argv; SUN, SUNC, HOR, ZEN, GND, LAMPC, LAMPI = BK.SUN, BK.SUNC, BK.HOR, BK.ZEN, BK.GND, BK.LAMPC, BK.LAMPI * .72; PAT = lambda c: (.40 + 1.9 * np.clip(1 - c * c, 0, 1)) * np.clip((c - .16) / .20, 0, 1) * (.55 + .45 * c); LUM = np.array([.3, .59, .11]); AM = 2.4 if NIGHT else 1.6; GM = 3.; KH = .082; GPX = 1024
WARM_ = [(1, .60, .26), (1, .68, .34), (1, .52, .20), (1, .76, .46), (.95, .84, .66), (.75, .82, 1), (1, .45, .30), (1, .70, .42)] * 2
TOCC = pickle.load(open(TMP + f'tocc_{M_}.pkl', 'rb'))
@functools.lru_cache(12)
def load(I, J):
    p = TMP + f'g_{I}_{J}_{M_}.pkl'; return pickle.load(open(p, 'rb')) if os.path.exists(p) else None
@functools.lru_cache(200)
def kocc(n): T, L, C = kit.occluder(n); return T * S, L, C
def inst_occ(it):
    """triangles standing in for placed models"""
    T, A = [], []; by = {}
    for q in it: by.setdefault(q[0], []).append(q[1:])
    for n, l in by.items():
        if n in ('wreath', 'light', 'aerial', 'dish', 'metre') or n.startswith('win') or n in ('door', 'gar', 'pot', 'cowl'): continue
        q = np.array(l, float)
        if n in ('hedge', 'rock'):
            if n == 'hedge': b = np.array([(-.5, 0, -.24), (.5, 0, -.24), (.5, 0, .24), (-.5, 0, .24), (-.5, 1, -.20), (.5, 1, -.20), (.5, 1, .20), (-.5, 1, .20)]); I = np.array([(0,1,5),(0,5,4),(3,7,6),(3,6,2),(4,5,6),(4,6,7),(0,4,7),(0,7,3),(1,2,6),(1,6,5)]); V = b[I]; Vx = V[..., 0][None] * q[:, 6, None, None]; Vy = V[..., 1][None] * q[:, 7, None, None]; Vz = np.broadcast_to(V[..., 2][None], Vx.shape); C = np.tile((.035, .06, .02), (len(I), 1))
            else: V = TOCC['rock'][0]; Vx, Vy, Vz = (V[..., k][None] * q[:, 6, None, None] for k in range(3)); C = np.tile((.12, .11, .1), (len(V), 1))
        else:
            V, L, C = kocc(n)
            if len(V) > 400: V, L, C = V[::2], L[::2], C[::2]
            st = kit.KIT[n].st; k = q[:, 6, None, None] / (1 if st else S); Vx = V[..., 0][None] * (1 if st else k) + L[..., 0][None] * (q[:, 6, None, None] if st else 0); Vy = V[..., 1][None] * (1 if st else k) + L[..., 1][None] * (q[:, 7, None, None] if st else 0); Vz = np.broadcast_to(V[..., 2][None] * (1 if st else k), Vx.shape)
        sh = q[:, 3, None, None]; ux, uz = q[:, 4, None, None], q[:, 5, None, None]; X = np.stack([q[:, 0, None, None] + Vx * ux - Vz * uz, q[:, 1, None, None] + Vy + sh * Vx, q[:, 2, None, None] + Vx * uz + Vz * ux], -1); T.append(X.reshape(-1, 3, 3)); A.append(np.tile(C, (len(q), 1)) * (np.repeat(q[:, 8:11], len(C), 0) if n in ('bin', 'tim', 'shed') or n.startswith('car') else 1))
    return T, A
def tree_occ(d, box):
    T, A = [], []
    for k, x, y, z, h in d['trees'] + [(('b', k), x, y - .05, z, h) for k, x, y, z, h in d['bush']]:
        if not (box[0] < x < box[2] and box[1] < z < box[3]): continue
        a, b = TOCC[f'b{k[1]}' if isinstance(k, tuple) else f't{k}']
        if NIGHT and not isinstance(k, tuple) and k in (0, 1, 2, 3, 6): a = a[:0]    # bare twigs hardly stop lamplight
        for q, c in ((a, (.09, .15, .035) if not NIGHT else (.25, .27, .28)), (b, (.12, .1, .07))):
            if len(q): T.append(q * h + [x, y - .02, z]); A.append(np.tile(c, (len(q), 1)))
    return T, A
class Scene:
    def __init__(s, I, J):
        x0, z0 = X0 + I * TS, Z0 + J * TS; m = 30.; box = (x0 - m, z0 - m, x0 + TS + m, z0 + TS + m); T, A = [], []; s.lamps, s.pts, s.emit = [], [], []; s.nb = []; G = []
        for a in range(-1, 2):
            for b in range(-1, 2):
                d = load(I + a, J + b)
                if d is None: continue
                own = a == 0 == b; s.nb.append(d); inb = lambda p, k=0: box[0] - k < p[0] < box[2] + k and box[1] - k < p[2] < box[3] + k; Q, C = [], []
                for P_, n, c in d['occ']:
                    if own or inb(P_[0]):
                        for i in range(1, len(P_) - 1): Q.append(P_[[0, i, i + 1]]); C.append(c)
                if Q: T.append(np.array(Q)); A.append(np.array(C))
                q, c = inst_occ([z for z in d['inst'] if own or inb((z[1], 0, z[3]))]); T += q; A += c; q, c = tree_occ(d, box); T += q; A += c
                for t, n, c, k in d['gtri']:
                    if not own: g = (t[:, 0, 0] > box[0]) & (t[:, 0, 0] < box[2]) & (t[:, 0, 2] > box[1]) & (t[:, 0, 2] < box[3]); t, n = t[g], n[g]
                    if not len(t): continue
                    al = c if not NIGHT else ((.34, .35, .37) if k == 'road' else (.52, .53, .55) if k == 'pave' else (.70, .72, .75)); G.append((t, n, k)); T.append(t); A.append(np.tile(al, (len(t), 1)))
                s.lamps += [l for l in d['lamps'] if inb(l, 6)]; s.pts += [p for p in d['pts'] if inb(p[0], -16)]; s.emit += [e for e in d['emit'] if inb(e[0][0], -18)]
        T, A = np.concatenate(T), np.concatenate(A).astype(np.float32); n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); l = np.linalg.norm(n, axis=1); ok = l > 1e-9; T, A, n = T[ok], A[ok], n[ok] / l[ok, None]; s.tri, s.n, s.a = T, n.astype(np.float32), A; s.sc = rt.EmbreeScene(); s.m = TriangleMesh(s.sc, T.astype(np.float32)); s.L = np.array(s.lamps) if s.lamps else np.zeros((0, 3)); s.G = G
        s.gs = rt.EmbreeScene(); s.gt = np.concatenate([g[0] for g in G]); s.gn = np.concatenate([g[1] for g in G]); s.gm = TriangleMesh(s.gs, s.gt.astype(np.float32)); s.rg = np.random.default_rng(abs(I * 31 + J) + (7000 if I < 0 else 0))
    def hit(s, o, d): r = s.sc.run(o.astype(np.float32), d.astype(np.float32), dists=np.full(len(o), 300, np.float32), output=1); return r['primID'], r['tfar']
    def clear(s, o, d, L=None): return ~(s.sc.run(o.astype(np.float32), d.astype(np.float32), dists=(np.full(len(o), 300, np.float32) if L is None else L.astype(np.float32)), query='OCCLUDED') >= 0)
    # ---- one-off lights: for every light the points it can touch
    def direct(s, P, N, k, out=None, sh=False, so=None, jit=None):
        """P,N points; returns E and the summed direction (sh: spherical first order instead)"""
        og = (lambda m, l: o[m]) if so is None else (lambda m, l: so(m, l)); n = len(P); E, D = np.zeros((n, 3), np.float32), np.zeros((n, 3), np.float32); F = np.zeros((n, 3, 4), np.float32) if sh else None; T = cKDTree(P[:, [0, 2]]) if n else None; o = P + N * .014 if not sh else P
        if jit is not None: og_ = og; og = lambda m, l: og_(m, l) + jit[0][m] * (s.rg.random((len(l), 1)) - .5) + jit[1][m] * (s.rg.random((len(l), 1)) - .5)   # every sample from a different spot inside its texel: soft edges, no stairs
        def give(m, l, v, c):
            """v is what a surface facing the light would get"""
            if sh: w = v[:, None, None] * np.asarray(c)[None, :, None]; F[m, :, :3] += (w * .60 * l[:, None, :]).astype(np.float32); F[m, :, 3] += (w[..., 0] * .30).astype(np.float32); return
            e = v * np.maximum(0, (l * N[m]).sum(1)); E[m] += (e[:, None] * c).astype(np.float32); D[m] += (l * (e * (np.asarray(c) @ LUM))[:, None]).astype(np.float32)
        if NIGHT and n:
            for L in s.lamps:
                m = np.array(T.query_ball_point([L[0], L[2]], 30.), int)
                if not len(m): continue
                r = L - o[m]; d2 = (r * r).sum(1); d = np.sqrt(d2); l = r / d[:, None]; c = l[:, 1]; pat = np.maximum(PAT(c), .012 if sh else 0); v = LAMPI * pat / (d2 + .3); w = v * (1 if sh else np.maximum(0, (l * N[m]).sum(1))) > .0035; m, v, l = m[w], v[w], l[w]
                if not len(m): continue
                a = np.zeros(len(m))
                for _ in range(k): O_ = og(m, l); t = L + s.rg.normal(0, .055, (len(m), 3)) - O_; q = np.linalg.norm(t, axis=1); a += s.clear(O_, t / q[:, None], q * .985)
                give(m, l, v * a / k, LAMPC)
            for p, c, I in s.pts:
                m = np.array(T.query_ball_point([p[0], p[2]], 9.), int)
                if not len(m): continue
                r = p - o[m]; d2 = (r * r).sum(1); d = np.sqrt(d2); l = r / d[:, None]; v = I * 1.3 / (d2 + .06); w = v * (1 if sh else np.maximum(0, (l * N[m]).sum(1))) > .004; m, v, l, d = m[w], v[w], l[w], d[w]
                if not len(m): continue
                a = np.zeros(len(m)); kk = max(1, k // 2)
                for _ in range(kk): O_ = og(m, l); t = p + s.rg.normal(0, .09, (len(m), 3)) - O_; q = np.linalg.norm(t, axis=1); a += s.clear(O_, t / q[:, None], np.maximum(q - .10, .01))
                give(m, l, v * a / kk, c)
            for Q, nn, c in s.emit:
                c = np.array(c) * 1.1; cen = Q.mean(0); m = np.array(T.query_ball_point([cen[0], cen[2]], 12.), int)
                if not len(m): continue
                r = cen - o[m]; w = ((r @ nn) < -.02) & ((r * r).sum(1) < 150)
                if not sh: w &= (r * N[m]).sum(1) > -1.
                m = m[w]
                if not len(m): continue
                A = np.linalg.norm(np.cross(Q[1] - Q[0], Q[3] - Q[0])); kk = max(1, k // 2 + 1)
                for _ in range(kk):
                    u, v_ = s.rg.random((len(m), 1)), s.rg.random((len(m), 1)); r = Q[0] + (Q[1] - Q[0]) * u + (Q[3] - Q[0]) * v_ - o[m]; L = np.linalg.norm(r, axis=1); r = r / L[:, None]; v = np.minimum(np.maximum(0, -(r @ nn)) * A / (3.1416 * np.maximum(L * L, .06)), 1.2); w = v * (1 if sh else np.maximum(0, (r * N[m]).sum(1))) > .002
                    if w.any(): O_ = og(m[w], r[w]); vis = s.clear(O_, r[w], np.maximum(L[w] * .97 - np.linalg.norm(O_ - o[m[w]], axis=1), .01)); give(m[w], r[w], v[w] * vis / kk * 3., c)
            v = np.zeros(n); f = np.ones(n) if sh else np.maximum(0, N @ SUN); m = np.nonzero(f > .01)[0]
            if len(m):
                T_ = np.tile(SUN, (len(m), 1))
                for _ in range(k): O_ = og(m, T_); v[m] += s.clear(O_, SUN + s.rg.normal(0, .02, (len(m), 3)))
                give(m, np.tile(SUN, (len(m), 1)), v[m] / k, SUNC)
        return F if sh else (E, D)
    def sun(s, P, N, k, jit=None):
        v = np.zeros(len(P), np.float32); m = np.nonzero((N @ SUN) > .002)[0]; o = P[m] + N[m] * .012; u, w = BK.frame(SUN[None])
        for i in range(k): r, t = .0085 * np.sqrt((i + s.rg.random(len(m))) / k), s.rg.random(len(m)) * 6.283; v[m] += s.clear(o if jit is None else o + jit[0][m] * (s.rg.random((len(m), 1)) - .5) + jit[1][m] * (s.rg.random((len(m), 1)) - .5), SUN + u * (r * np.cos(t))[:, None] + w * (r * np.sin(t))[:, None])
        return v / k
    def radiance(s, o, d):
        """what is seen along each ray: sky, or a lit surface"""
        p, tf = s.hit(o, d); L = BK.sky(d).astype(np.float32); h = np.nonzero(p >= 0)[0]
        if not len(h): return L
        q = o[h] + d[h] * (tf[h] - .015)[:, None]; n = s.n[p[h]]; n = n * np.where((n * d[h]).sum(1) > 0, -1., 1.)[:, None]; amb = (HOR + ZEN) * (.32 + .22 * n[:, 1:2])
        if NIGHT:
            e = np.zeros(len(h)); 
            if len(s.L):
                kk = min(3, len(s.L)); dd, ii = s.LT.query(q, kk); dd, ii = dd.reshape(-1, kk), ii.reshape(-1, kk); best = np.zeros(len(h)); bi = np.zeros(len(h), int)
                for j in range(kk): r = s.L[ii[:, j]] - q; d2 = (r * r).sum(1); l = r / np.sqrt(d2)[:, None]; c = l[:, 1]; v = LAMPI * PAT(c) * np.maximum(0, (l * n).sum(1)) / (d2 + .3); e += v; w = v > best; best[w] = v[w]; bi[w] = ii[w, j]
                w = best > .004
                if w.any(): r = s.L[bi[w]] - q[w]; dl = np.linalg.norm(r, axis=1); vis = np.zeros(len(h)); vis[w] = s.clear(q[w] + n[w] * .02, r / dl[:, None], dl * .98); e *= vis
                else: e *= 0
            L[h] = s.a[p[h]] * (e[:, None] * LAMPC + SUNC * np.maximum(0, n @ SUN)[:, None] * .7 + amb)
        else:
            c = np.maximum(0, n @ SUN); vis = np.zeros(len(h)); w = c > .02
            if w.any(): vis[w] = s.clear(q[w] + n[w] * .02, np.tile(SUN, (w.sum(), 1)))
            L[h] = s.a[p[h]] * (SUNC * (c * vis)[:, None] + amb)
        return L
    def amb(s, P, N, k):
        s.LT = cKDTree(s.L) if len(s.L) else None; out = np.zeros((len(P), 3), np.float32)
        for a in range(0, len(P), 120000):
            p, n = P[a:a + 120000], N[a:a + 120000]; u, v = BK.frame(n); E = np.zeros((len(p), 3), np.float32); o = p + n * .02; rot = s.rg.random(len(p)) * 6.283; j = s.rg.random(len(p))
            for i in range(k): r2 = ((i + j) % k) / k; t = i * 2.39996 + rot; r = np.sqrt(r2); E += s.radiance(o, u * (r * np.cos(t))[:, None] + v * (r * np.sin(t))[:, None] + n * np.sqrt(1 - r2)[:, None])
            out[a:a + 120000] = E / k
        return out
    def ambsh(s, P, k, so=None):
        s.LT = cKDTree(s.L) if len(s.L) else None; F = np.zeros((len(P), 3, 4), np.float32); rot = s.rg.random(len(P)) * 6.283; j = s.rg.random(len(P))
        for i in range(k): y = 1 - 2 * ((i + j) % k) / k; t = i * 2.39996 + rot; r = np.sqrt(np.maximum(0, 1 - y * y)); d = np.stack([r * np.cos(t), y, r * np.sin(t)], 1); L = s.radiance(P if so is None else so(slice(None), d), d); F[:, :, 3] += L / k; F[:, :, :3] += 2 * L[:, :, None] * d[:, None, :] / k
        return F
def dz(a):
    """numbers as differences, sorted byte by byte: gzip then packs them about half as small. The game undoes it in un()"""
    a = np.ascontiguousarray(a); a = a.view({1: np.uint8, 2: np.uint16, 4: np.uint32}[a.dtype.itemsize]).reshape(len(a), -1); d = a.copy(); d[1:] -= a[:-1]; return np.frombuffer(d.tobytes(), np.uint8).reshape(len(a), -1).T.tobytes()
webp = lambda im, q: cv2.imencode('.webp', im, [cv2.IMWRITE_WEBP_QUALITY, q])[1].tobytes()
enc = lambda a: np.clip(np.sqrt(np.maximum(a, 0) / AM) * 255 + .5, 0, 255).astype(np.uint8); u8 = lambda a: np.clip(a * 255 + .5, 0, 255).astype(np.uint8); d8 = lambda v: np.clip((v / np.maximum(1, np.linalg.norm(v, axis=2))[..., None] * .5 + .5) * 255 + .5, 0, 255).astype(np.uint8)
def blur(a, k): return cv2.GaussianBlur(a.astype(np.float32), (0, 0), k, borderType=cv2.BORDER_REPLICATE)
def tile(I, J):
    t0 = time.time(); g = load(I, J); s = Scene(I, J); x0, z0 = X0 + I * TS, Z0 + J * TS; buf = bytearray(); imgs = {}; ks, ka = (3, 8) if FAST else (9, 40)
    def put(a):
        while len(buf) % 4: buf.append(0)
        o = len(buf); buf.extend(a if isinstance(a, bytes) else np.ascontiguousarray(a).tobytes()); return [o, len(buf) - o]
    H = dict(o=[x0, z0], mesh={}, am=AM, img={})
    # ---- walls
    ps = sorted(g['patches'], key=lambda p: -p.h); AT = 1024; x = y = 1; rh = 0; tot = sum((p.w + 2) * (p.h + 2) for p in ps)
    if tot > 1.9e6: AT = 2048
    ps = [p for p in ps]
    for p in ps:
        if p.w > AT - 4: p.w = AT - 4
        if x + p.w + 2 > AT: x = 1; y += rh + 2; rh = 0
        p.x, p.y = x, y; x += p.w + 2; rh = max(rh, p.h)
    AH = (y + rh + 1 + 15) // 16 * 16; H['at'] = [AT, AH]
    if ps:
        Pp, Nn, Ju, Jv = [], [], [], []
        for p in ps: a = np.arange(p.w) / (p.w - 1); b = np.arange(p.h) / (p.h - 1); a = np.clip(a, .02 / p.lu if p.lu > .1 else .2, 1 - (.02 / p.lu if p.lu > .1 else .2)); b = np.clip(b, .02 / p.lv if p.lv > .1 else .2, 1 - (.02 / p.lv if p.lv > .1 else .2)); Pp.append((p.O + a[None, :, None] * p.U + b[:, None, None] * p.V).reshape(-1, 3)); Nn.append(np.tile(p.n, (p.w * p.h, 1))); wa = np.minimum(np.arange(p.w), np.arange(p.w)[::-1]).clip(0, 1); wb = np.minimum(np.arange(p.h), np.arange(p.h)[::-1]).clip(0, 1); g_ = (wb[:, None] * wa[None])[..., None] * 1.5; Ju.append((g_ * p.U / (p.w - 1)).reshape(-1, 3)); Jv.append((g_ * p.V / (p.h - 1)).reshape(-1, 3))
        P_, N = np.concatenate(Pp), np.concatenate(Nn); am = s.amb(P_, N, ka); lit = np.zeros((AH, AT, 3), np.float32); drr = np.zeros((AH, AT, 3), np.float32); su = np.zeros((AH, AT), np.float32); o = 0
        jt = (np.concatenate(Ju).astype(np.float32), np.concatenate(Jv).astype(np.float32))
        if NIGHT: dE, dD = s.direct(P_, N, max(1, ks * 2 // 3), jit=jt)
        else: sv = s.sun(P_, N, ks, jt)
        for p in ps:
            n = p.w * p.h; b = am[o:o + n].reshape(p.h, p.w, 3); big = min(p.w, p.h) > 3; b = blur(b, .9) if big else b; sl = (slice(p.y - 1, p.y + p.h + 1), slice(p.x - 1, p.x + p.w + 1)); pd = lambda q: np.pad(q, ((1, 1), (1, 1), (0, 0)), 'edge')
            if NIGHT: q = dE[o:o + n].reshape(p.h, p.w, 3); b = b + (blur(q, .55) if big else q); v = dD[o:o + n].reshape(p.h, p.w, 3) / np.maximum(b @ LUM, 1e-5)[..., None]; drr[sl] = pd(v)
            else: su[sl] = np.pad(sv[o:o + n].reshape(p.h, p.w), 1, 'edge')
            lit[sl] = pd(b); o += n
        F_ = lambda a: a
        if NIGHT: imgs['la'] = webp(F_(enc(lit))[..., ::-1], 90); imgs['ls'] = webp(F_(d8(cv2.resize(drr, (AT // 2, AH // 2), interpolation=cv2.INTER_AREA)))[..., ::-1], 80)
        else: imgs['ls'] = webp(F_(u8(su)), 80); imgs['la'] = webp(F_(enc(cv2.resize(lit, (AT // 2, AH // 2), interpolation=cv2.INTER_AREA)))[..., ::-1], 82)
    t1 = time.time()
    # ---- ground
    GL = TS + 2 * GM; H['g'] = [x0 - GM, z0 - GM, 1 / GL]
    def ground(n):
        u = (np.arange(n) + .5) / n * GL; X = np.stack(np.meshgrid(x0 - GM + u, z0 - GM + u), -1).reshape(-1, 2); O = np.stack([X[:, 0], np.full(len(X), 200.), X[:, 1]], 1).astype(np.float32); r = s.gs.run(O, np.tile(np.array([0, -1, 0], np.float32), (len(X), 1)), dists=np.full(len(X), 400, np.float32), output=1); ok = r['primID'] >= 0; y = np.where(ok, 200 - r['tfar'], 0); n_ = np.tile([0., 1, 0], (len(X), 1)); n_[ok] = s.gn[r['primID'][ok]]; return np.stack([X[:, 0], y, X[:, 1]], 1), n_, ok
    n = GPX // 2 if FAST else GPX; P_, N, ok = ground(n); P0 = P_ + [0, .012, 0]; px_ = 1.5 * GL / n; No_ = N[ok]; ny_ = np.maximum(No_[:, 1], .3); z_ = np.zeros(len(No_)); o_ = np.full(len(No_), px_); jt = (np.stack([o_, -No_[:, 0] / ny_ * px_, z_], 1).astype(np.float32), np.stack([z_, -No_[:, 2] / ny_ * px_, o_], 1).astype(np.float32))      # stay on the slope
    if NIGHT: e, d = np.zeros((len(P_), 3), np.float32), np.zeros((len(P_), 3), np.float32); e[ok], d[ok] = s.direct(P0[ok], N[ok], max(1, ks * 2 // 3), jit=jt); 
    else: sg = np.ones(len(P_), np.float32); sg[ok] = s.sun(P0[ok], N[ok], ks, jt)
    P4, N4, ok4 = ground(n // 4); a4 = np.tile((HOR * .9).astype(np.float32), (len(P4), 1)); a4[ok4] = s.amb(P4[ok4] + [0, .004, 0], N4[ok4], ka); a4 = blur(a4.reshape(n // 4, n // 4, 3), .8); Fl = lambda a: a
    if NIGHT:
        e = blur(e.reshape(n, n, 3), .5) + cv2.resize(a4, (n, n), interpolation=cv2.INTER_CUBIC); d = d.reshape(n, n, 3) / np.maximum(e @ LUM, 1e-5)[..., None]; imgs['ga'] = webp(Fl(enc(e))[..., ::-1], 91); imgs['gs'] = webp(Fl(d8(cv2.resize(d, (n // 2, n // 2), interpolation=cv2.INTER_AREA)))[..., ::-1], 80); m_far = mask(s, g, x0 - GM, z0 - GM, GL, n).astype(np.float32); imgs['mk'] = webp(Fl(u8(m_far))[..., ::-1], 76); e_far = e
    else: imgs['gs'] = webp(Fl(u8(sg.reshape(n, n))), 78); imgs['ga'] = webp(Fl(enc(a4))[..., ::-1], 84); e_far = cv2.resize(a4, (n, n)) + sg.reshape(n, n, 1) * np.maximum(0, N @ SUN).reshape(n, n, 1) * SUNC
    hm, _, hok = ground(257 - 1); hok = np.asarray(hok).ravel().astype(bool)
    if not hok.all(): hm[~hok, 1] = hgt.hh(hm[~hok][:, [0, 2]])                    # over water and past the edge there is no ground to stand on, but a height all the same
    for dp, dy in g.get('decks', ()):                                            # steps and terraces people can climb
        import shapely; c_ = np.array(dp).mean(0); w_ = np.hypot(hm[:, 0] - c_[0], hm[:, 2] - c_[1]) < 9; w_[w_] = shapely.contains_xy(Polygon(dp).buffer(.02), hm[w_, 0], hm[w_, 2]); hm[w_, 1] = np.maximum(hm[w_, 1], dy)
    _hb = -20 if hm[:, 1].min() > -19.8 else int(math.floor(hm[:, 1].min())) - 2; H['hb'] = _hb; H['hm'] = [256, put(dz(np.clip(np.round((hm[:, 1] - _hb) * 500), 0, 65535).astype(np.uint16).reshape(-1, 1)))[0]]; t2 = time.time()
    # ---- things lit at their corners
    ME = g['m']; vl = [(k, i) for k in sorted(ME) for i, (p, n_) in enumerate(ME[k]['pt']) if isinstance(p, str) and p == 'v']; VL = {}
    if vl:
        P_ = np.concatenate([ME[k]['P'][i] for k, i in vl]); N = np.concatenate([ME[k]['N'][i] for k, i in vl]).astype(float); q = P_ + N * .01; a = s.amb(q, N, ka // 3 + 2); o = 0
        if NIGHT: a = a + s.direct(q, N, 1)[0]; b = np.zeros(len(P_))
        else: b = s.sun(q, N, 3)
        for k, i in vl: c = ME[k]['pt'][i][1]; VL[k, i] = (b[o:o + c], a[o:o + c]); o += c
    SCL = 160.; LO = np.array([x0 - 32, min([0] + [float(np.concatenate(m['P'])[:, 1].min()) for m in ME.values() if m['P']]) - .5, z0 - 32]); LO[1] = min(float(np.concatenate(m['P'])[:, 1].min()) for m in ME.values() if m['P']) - .5; H['lo'] = LO.round(3).tolist(); LO = np.array(H['lo'])
    for k in sorted(ME):
        q = ME[k]
        if not q['P']: continue
        P_, N, T, K, I_ = (np.concatenate(q[z]) for z in 'PNTKI'); A = np.zeros((len(P_), 4), np.uint16); o = 0
        for i, (p, n_) in enumerate(q['pt']):
            sl = slice(o, o + n_)
            if isinstance(p, str) and p == 'v':
                b, a = VL[k, i]
                if NIGHT: A[o:o + n_, 0], A[o:o + n_, 1], A[o:o + n_, 3] = (np.round(np.sqrt(np.clip(a[:, z] / AM, 0, 1)) * 65535) for z in range(3))
                else: A[sl, 0] = np.round(np.clip(b, 0, 1) * 65535); A[sl, 1] = np.round(np.clip(a.mean(1) / AM, 0, 1) * 65535)
                A[sl, 2] = 2
            elif isinstance(p, str) or p is None: A[sl, 2] = 1
            else: ab = q['A'][i]; A[sl, 0] = np.round((p.x + .5 + ab[:, 0] * (p.w - 1)) / AT * 65535); A[sl, 1] = np.round((p.y + .5 + ab[:, 1] * (p.h - 1)) / AH * 65535)
            o += n_
        n8 = np.zeros((len(P_), 4), np.int8); n8[:, :3] = np.round(N * 127); c = np.clip(np.sqrt(np.clip(K, 0, 1)) * 255 + .5, 0, 255).astype(np.uint8); c[:, 3] = np.clip(K[:, 3] * 200, 0, 255); wide = len(P_) > 65535; P4_ = np.zeros((len(P_), 4), np.uint16); P4_[:, :3] = np.clip(np.round((P_ - LO) / SCL * 65535), 0, 65535); H['mesh'][k] = [len(P_), put(dz(P4_))[0], put(dz(n8))[0], put(dz((np.round(T * 2048) / 2048).astype(np.float32)))[0], put(dz(c))[0], put(dz(A))[0], put(dz(I_.astype(np.uint32 if wide else np.uint16).reshape(-1, 1)))[0], len(I_) * 3, int(wide)]
    # ---- placed models
    it = [list(q) for q in g['inst']]; rr = np.random.default_rng(abs(I * 7 + J) + (9000 if I < 0 else 0))
    for k, x, y, z, h in g['trees']: a = 0 if not NIGHT else rr.random() * 6.283; v = .5 + .5 * rr.random(); it.append([f't{k}', x, y - .03, z, 0, math.cos(a), math.sin(a), h, h, v, v, v, rr.random(), 1, 1, 1, 0, 0])
    for k, x, y, z, h in g['bush']: a = rr.random() * 6.283; it.append([f'b{k}', x, y - .05, z, 0, math.cos(a), math.sin(a), h, h, .8, .8, .8, rr.random(), 1, 1, 1, 0, 0])
    if it:
        nm = np.array([q[0] for q in it]); Q = np.array([q[1:] for q in it], float); o = np.argsort(nm, kind='stable'); nm, Q = nm[o], Q[o]; hgtp = np.array([.55 * q[7] if n[0] in 'tb' and n[1].isdigit() else .5 * q[7] if n.startswith('win') or n in ('door', 'gar') else .75 * S if n.startswith('car') else .6 * q[7] if n in ('hedge', 'tim', 'rail', 'pal', 'gate', 'guard') else 2.2 if n.startswith('lamp') else .35 * S for n, q in zip(nm, Q)]); nz = np.stack([-Q[:, 5], Q[:, 4]], 1); fr = np.array([.16 if n.startswith('win') or n in ('door', 'gar', 'wreath', 'metre', 'light', 'dish') else 0. for n in nm]); pr = np.stack([Q[:, 0] + nz[:, 0] * fr, Q[:, 1] + hgtp, Q[:, 2] + nz[:, 1] * fr], 1)
        own = np.array([n[0] in 'tb' and n[1].isdigit() for n in nm]); EX = np.zeros((len(nm), 3)); EC = np.zeros((len(nm), 3))
        for n_ in np.unique(nm):                                            # solid things are lit from their own outside, not from their middle
            if n_ in ('t5', 't7', 't8', 't9'): w = nm == n_; EX[w] = Q[w][:, 6:7] * np.array([.15, .40, .15]); EC[w] = Q[w][:, 6:7] * np.array([0, .5, 0]); own[w] = False; continue
            if n_[0] in 'tb' and n_[1].isdigit() or n_.startswith('win') or n_ in ('door', 'gar', 'wreath', 'metre', 'light', 'dish', 'aerial', 'pot', 'cowl') or n_.startswith('lamp'): continue
            w = nm == n_; q = Q[w]
            if n_ in ('hedge', 'rock'): lo_, hi_ = (np.array([-.0, 0, -.27]), np.array([.0, 1, .27])) if n_ == 'hedge' else (np.array([-.5, 0, -.5]), np.array([.5, .7, .5])); kx = np.zeros(w.sum()) if n_ == 'hedge' else q[:, 6]; ky = q[:, 7]; kz = np.ones(w.sum()) if n_ == 'hedge' else q[:, 6]
            else:
                V = kit.KIT[n_].arr()[0] * S; lo_, hi_ = V.min(0), V.max(0); st = kit.KIT[n_].st; kx = np.zeros(w.sum()) if st else q[:, 6] / S; ky = np.ones(w.sum()) if st else q[:, 6] / S; kz = ky
                if st: lo_, hi_ = lo_ * [1, 0, 1], np.array([0, 1, hi_[2]]); ky = q[:, 7]
            EX[w] = np.stack([(hi_[0] - lo_[0]) / 2 * kx, (hi_[1] - lo_[1]) / 2 * ky, (hi_[2] - lo_[2]) / 2 * kz], 1); EC[w] = np.stack([(hi_[0] + lo_[0]) / 2 * kx, (hi_[1] + lo_[1]) / 2 * ky, (hi_[2] + lo_[2]) / 2 * kz], 1)
        sol = EX[:, 2] > 0; Ux = np.stack([Q[:, 4], np.zeros(len(Q)), Q[:, 5]], 1); Nz = np.stack([-Q[:, 5], np.zeros(len(Q)), Q[:, 4]], 1); pr = np.where(sol[:, None], Q[:, :3] + Ux * EC[:, :1] + Nz * EC[:, 2:] + np.array([0, 1, 0]) * EC[:, 1:2], pr); EX = EX * 1.08 + .015 * sol[:, None]
        def so(m, l):                                                        # where a ray leaves the box round the thing
            e = EX[m]; c = np.stack([np.abs((l * Ux[m]).sum(1)), np.where(l[:, 1] > 0, 1., 1.35) * np.abs(l[:, 1]), np.abs((l * Nz[m]).sum(1))], 1); t = np.where(e > .02, e / np.maximum(c, 1e-3), 9.).min(1); return pr[m] + l * np.where(sol[m], np.minimum(t, 2.5), 0)[:, None]
        F = s.ambsh(pr, 16 if FAST else 48, so)
        if NIGHT: F = F + s.direct(pr, np.zeros_like(pr), 2, sh=True, so=so)
        F[own] *= 1.35                                                       # a crown's stand-in blocks its own light: open it up a little
        R = np.zeros(len(it), dtype=[('f', '<f4', 8), ('a', 'u1', 4), ('b', 'u1', 4), ('s', '<i2', 12)]); R['f'] = Q[:, [0, 1, 2, 3, 4, 5, 6, 7]]; sq = lambda v: np.round(np.sqrt(np.clip(v, 0, 1)) * 255); R['a'][:, :3] = sq(Q[:, 8:11]); R['a'][:, 3] = np.round(np.clip(Q[:, 11], 0, 1) * 255); R['b'][:, :3] = sq(Q[:, 12:15]); R['b'][:, 3] = np.round(np.clip(Q[:, 15], 0, 1) * 255)
        if not NIGHT: v = np.zeros(len(it)); SN = np.tile(SUN, (len(pr), 1)); p1 = so(np.arange(len(pr)), SN); [np.add(v, s.clear(p1 + s.rg.normal(0, 1, pr.shape) * np.where(own, .5, np.where(sol, .10, .12))[:, None] * [1, .3, 1] * np.where(sol, 1, 1)[:, None] + SN * np.where(sol, .06, 0)[:, None], SN), out=v) for _ in range(5)]; v[own] = np.maximum(v[own], 3.4); R['b'][:, 3] = np.round(v / 5 * 255)
        R['s'] = np.round(np.clip(F.reshape(-1, 12) / 3, -1, 1) * 32767); H['inst'] = {}; n0 = 0
        for n_ in np.unique(nm): c = int((nm == n_).sum()); H['inst'][str(n_)] = [put(R[n0:n0 + c].tobytes())[0], c]; n0 += c
    # ---- the same tile for the far view: plain faces with their light already on them
    fq = [(P_, n, c) for P_, n, c in g['far'] if len(P_) >= 3]; FV, FC, FI = [], [], []; o = 0
    if fq:
        V_ = np.concatenate([P_ * .94 + P_.mean(0) * .06 for P_, n, c in fq]); N_ = np.concatenate([np.tile(n, (len(P_), 1)) for P_, n, c in fq]).astype(float); C_ = np.concatenate([np.tile(c, (len(P_), 1)) for P_, n, c in fq]); a = s.amb(V_ + N_ * .03, N_, 16)
        if NIGHT: a = a + s.direct(V_ + N_ * .03, N_, 1)[0]
        else: a = a + (s.sun(V_ + N_ * .03, N_, 2) * np.maximum(0, N_ @ SUN))[:, None] * SUNC
        FC.append(C_ * a); FV.append(np.concatenate([P_ for P_, n, c in fq])); 
        for P_, n, c in fq: FI += [(o, o + i, o + i + 1) for i in range(1, len(P_) - 1)]; o += len(P_)
    if it:
        for i in np.nonzero(np.char.startswith(nm, 'win'))[0]:
            q = Q[i]; U_ = np.array([q[4], 0, q[5]]) * q[6] / 2 * .9; nn = np.array([-q[5], 0, q[4]]) * .035; p = q[:3] + nn; hh_ = np.array([0, q[7], 0]); FV.append(np.array([p - U_ + hh_ * .05, p + U_ + hh_ * .05, p + U_ + hh_ * .95, p - U_ + hh_ * .95])); b = int(round(q[15] * 255)); lv = b & 15; e = np.maximum(F[i, :, 3], 0); c = e * .10 + np.array([.004, .006, .010]) if NIGHT else np.array([.040, .051, .063]) + e * .055
            if NIGHT and lv: c = c + np.array(WARM_[b >> 4]) * lv / 15 * [.62, .55, .45, .6, .30, .55, .5, .45, .55, .75, .5, .55, .4, .2, .28, .5][int(round(q[11] * 255)) % 16]
            FC.append(np.tile(c, (4, 1))); FI += [(o, o + 1, o + 2), (o, o + 2, o + 3)]; o += 4
    tr = [(int(n[1:]), *Q[i, :3], Q[i, 6], *np.maximum(F[i, :, 3] + F[i, :, 1] * .25, 0), *np.maximum(F[i, :, 3] - F[i, :, 1] * .35, 0), (R['b'][i, 3] / 255 if not NIGHT else 0)) for i, n in enumerate(nm) if n[0] == 't' and n[1:].isdigit() and Q[i, 6] > 2.2] if it else []
    lo = lambda k: cv2.resize(k, (144 * 102 // 96, 144 * 102 // 96), interpolation=cv2.INTER_AREA); pickle.dump(dict(V=np.concatenate(FV) if FV else np.zeros((0, 3)), C=np.concatenate(FC) if FC else np.zeros((0, 3)), I=np.array(FI, int).reshape(-1, 3), tree=tr, ge=lo(e_far).astype(np.float32), mk=lo(m_far) if NIGHT else None), open(TMP + f'far_{I}_{J}_{M_}.pkl', 'wb'))
    if g['bulbs']: b = np.array(g['bulbs'], float); R = np.zeros(len(b), dtype=[('p', '<f4', 3), ('c', 'u1', 4)]); R['p'] = b[:, :3]; R['c'][:, 0] = b[:, 3]; R['c'][:, 1] = np.clip(b[:, 4] * 200, 0, 255); R['c'][:, 2] = np.round(b[:, 5] * 255); H['bulb'] = [put(R.tobytes())[0], len(b)]
    if g['tuft'] and NIGHT:                                                  # how lit each clump of grass is rides along with its size
        t = np.array(g['tuft'], float); q = np.clip(((t[:, [0, 2]] - np.array([X0 + I * TS - GM, Z0 + J * TS - GM])) / GL * e_far.shape[0]).astype(int), 0, e_far.shape[0] - 1); t[:, 3] = np.minimum(t[:, 3], .9) + np.round(np.clip((e_far[q[:, 1], q[:, 0]] @ LUM) * 40, 0, 200)); g['tuft'] = t
    if g['tuft'] is not None and len(g['tuft']): H['tuft'] = [put(np.array(g['tuft'], np.float32))[0], len(g['tuft'])]
    H['lamp'] = [[round(float(v), 2) for v in l] for l in g['lamps']]; H['box'] = [[[round(float(a), 2), round(float(b), 2)] for a, b in q] for q in g['solids']]
    for k, v in imgs.items(): H['img'][k] = put(v)
    head = json.dumps(H, separators=(',', ':')).encode(); head += b' ' * (-(len(head) + 4) % 4); raw = np.uint32([len(head)]).tobytes() + head + bytes(buf); z = gzip.compress(raw, 7); f = OUT + f't_{I}_{J}_{M_}.bin'; open(f, 'wb').write(z)
    print(f"{M_} {I},{J}: {time.time() - t0:.0f}s (walls {t1 - t0:.0f} ground {t2 - t1:.0f}) {len(z) // 1024} KB atlas {AT}x{AH} blockers {len(s.tri) // 1000}k lamps {len(s.lamps)} imgs", {k: len(v) // 1024 for k, v in imgs.items()}, 'inst', len(it), flush=True)
def mask(s, g, x0, z0, L, n):
    """red: how much snow lies, green: how trodden, blue: how wet"""
    X = lambda p: (int(round((p[0] - x0) / L * n * 16)), int(round((p[1] - z0) / L * n * 16))); px = n / L; clr, trod = np.zeros((n, n), np.float32), np.zeros((n, n), np.float32); B = sbox(x0 - 4, z0 - 4, x0 + L + 4, z0 + L + 4)
    def stroke(im, pts, wd, a, bl=0):
        if len(pts) < 2: return
        q = (np.array(pts, float) - [x0, z0]) / L * n; pad = wd * px + 3 * bl + 4; lo_ = np.clip(np.floor(q.min(0) - pad), 0, n).astype(int); hi_ = np.clip(np.ceil(q.max(0) + pad), 0, n).astype(int); w_, h_ = hi_ - lo_
        if w_ < 1 or h_ < 1: return
        m = np.zeros((h_ * 3, w_ * 3), np.uint8); cv2.polylines(m, [np.round((q - lo_) * 48).astype(np.int32)], False, 255, max(1, int(round(wd * px * 3))), cv2.LINE_AA, 4); m = cv2.resize(m, (w_, h_), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; m = cv2.GaussianBlur(m, (0, 0), bl) if bl else m; v = im[lo_[1]:hi_[1], lo_[0]:hi_[0]]; v += (1 - v) * m * a
    def side(l, off, wob, amp, seed, step=1.):
        out = []; run = []; m = max(2, int(l.length / step))
        for i in range(m + 1):
            d = l.length * i / m; e = l.interpolate(d); a, b = l.interpolate(max(0, d - .5)), l.interpolate(min(l.length, d + .5)); u = np.array([b.x - a.x, b.y - a.y]); u /= np.linalg.norm(u) + 1e-9; q = off + amp * (vnoise(d * wob, seed) - .5) * 2; p = (e.x - u[1] * q, e.y + u[0] * q)
            if B.contains(Point(p)): run.append(p)
            elif run: out.append(run); run = []
        return out + ([run] if run else [])
    for r in ROADS:
        l = r['line']
        if not l.intersects(B): continue
        w = r['w']; big = r['hw'] in ('primary', 'primary_link', 'secondary', 'tertiary'); sv = r['hw'] in ('service', 'construction', 'pedestrian'); rg = np.random.default_rng(r['id'] % 99991); lanes = (w * .49, -w * .49) if not sv and not r['oneway'] else (0,); np_ = 7 if big else 4 if not sv else 2; lanes = (0,) if not big else lanes
        for c in lanes:
            for k in range(np_):                                            # one car after another: long, nearly straight, a little apart
                o = rg.normal(0, .15) if big else (0 if k == 0 else rg.normal(0, .085)); a = .56 if big else (.84 if k == 0 else rg.uniform(.36, .6)) if not sv else .52
                for wh in (-.53, .53):
                    for run in side(l, c + wh + o, .045, .13, 400 + k + r['id'] % 17): stroke(clr, run, rg.uniform(.125, .175), a, .55)
            for run in side(l, c, .07, 0, 1, 2.): stroke(clr, run, 2.0, .26 if big else .15 if not sv else .06, 5)
        if r['side']:
            for sd in (1, -1):
                t = w + 1.0 * S; k = 5 if big else 3
                for i in range(k):
                    for run in side(l, sd * (t + .16 * (i - k / 2)), .13, .26, 70 + i + sd * 3 + r['id'] % 23): stroke(trod, run, .30, .36, 1.6)
                for run in side(l, sd * t, .13, .2, 9, 2.): stroke(trod, run, 1.1, .28, 5)
    for h, l, sf in P['paths']:
        if l.intersects(B):
            for i in range(3): [stroke(trod, run, .28, .4, 1.6) for run in side(l, .14 * (i - 1), .13, .15, 30 + i)]
            [stroke(trod, run, .9, .25, 4) for run in side(l, 0, .1, .05, 3, 2.)]
    for d in s.nb:
        for a, b, wd in d['trod']: stroke(trod, [a, b], wd * .8, .55, 2.5); stroke(clr, [a, b], wd * .5, .30, 3)
        for a, b in d['tracks']:
            u = np.array(b) - np.array(a); u /= np.linalg.norm(u) + 1e-9; v = np.array([-u[1], u[0]]) * .53; [stroke(clr, [tuple(np.array(a) + v * q), tuple(np.array(b) + v * q)], .17, .72, .8) for q in (-1, 1)]
    ix, iz = int(x0 * 3), int(z0 * 3); rg = np.random.default_rng(6); nz = np.zeros((n, n), np.float32)
    for sc, a in ((1.0, .5), (.35, .3), (.12, .2)):                          # the same noise either side of every edge
        gx = (x0 + (np.arange(n) + .5) / n * L) / sc; gz = (z0 + (np.arange(n) + .5) / n * L) / sc; T = _N; fx, fz = np.floor(gx).astype(int), np.floor(gz).astype(int); tx, tz = gx - fx, gz - fz; tx = tx * tx * (3 - 2 * tx); tz = tz * tz * (3 - 2 * tz); A = T[fz[:, None] % 512, fx[None] % 512]; B_ = T[fz[:, None] % 512, (fx[None] + 1) % 512]; C = T[(fz[:, None] + 1) % 512, fx[None] % 512]; D = T[(fz[:, None] + 1) % 512, (fx[None] + 1) % 512]; nz += a * ((A * (1 - tx) + B_ * tx) * (1 - tz)[:, None] + (C * (1 - tx) + D * tx) * tz[:, None]).astype(np.float32)
    cov = np.clip(1 - clr * (1.05 + .5 * (nz - .5)) - trod * (.22 + .4 * (nz - .5)), 0, 1); wet = np.clip(cv2.GaussianBlur(clr, (0, 0), 5) * 1.3, 0, 1); return np.dstack([cov, np.clip(trod, 0, 1), wet])
_N = np.random.default_rng(6).random((512, 512)).astype(np.float32)
if __name__ == '__main__':
    for a in sys.argv[1:]:
        if ',' in a:
            try: tile(*map(int, a.split(',')))
            except Exception: import traceback; print('FAIL', a); traceback.print_exc()

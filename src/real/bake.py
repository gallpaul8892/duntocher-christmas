"""Light for the street: how much sun and how much sky (plus one bounce) reaches each point."""
import numpy as np, math, os, multiprocessing as mp
NIGHT = os.environ.get("MODE") == "night"
AZ, EL = math.radians(212), math.radians(46); SUN = np.array([math.sin(AZ) * math.cos(EL), math.sin(EL), -math.cos(AZ) * math.cos(EL)])
SUNC = np.array([3.1, 2.9, 2.55]); ZEN, HOR, GND = np.array([.27, .42, .72]), np.array([.72, .82, .98]), np.array([.2, .2, .17])
LAMPC, LAMPI = np.array([1., .74, .45]), 52.                                # warm white street lamps
if NIGHT:                                                                 # a moon in the south-west and a deep blue sky
    AZ, EL = math.radians(232), math.radians(60.8); SUN = np.array([math.sin(AZ) * math.cos(EL), math.sin(EL), -math.cos(AZ) * math.cos(EL)]); SUNC = np.array([.085, .118, .19]); ZEN, HOR, GND = np.array([.026, .044, .092]), np.array([.058, .072, .105]), np.array([.03, .03, .035])
def sky(d): t = np.clip(d[:, 1:2], 0, 1) ** .5; return np.where(d[:, 1:2] > 0, HOR * (1 - t) + ZEN * t, GND * .6)
G = {}
def init(tri, nor, alb, lamps=None, emit=()):
    G['l'] = None if lamps is None else np.array(lamps); G['w'] = emit
    from embreex import rtcore_scene as rt; from embreex.mesh_construction import TriangleMesh
    G['s'] = rt.EmbreeScene(); G['m'] = TriangleMesh(G['s'], tri.astype(np.float32)); G['n'], G['a'] = nor, alb
def hit(o, d):
    r = G['s'].run(o.astype(np.float32), d.astype(np.float32), dists=np.full(len(o), 400, np.float32), output=1); return r['primID'], r['tfar']
def blocked(o, d): return G['s'].run(o.astype(np.float32), d.astype(np.float32), dists=np.full(len(o), 400, np.float32), query='OCCLUDED') >= 0
def frame(n): a = np.where(np.abs(n[:, 1:2]) < .9, np.array([[0, 1., 0]]), np.array([[1., 0, 0]])); u = np.cross(a, n); u /= np.linalg.norm(u, axis=1)[:, None]; return u, np.cross(n, u)
def sunpart(a):
    P, N, k, seed = a; rg = np.random.default_rng(seed); u, v = frame(np.tile(SUN, (1, 1))); acc = np.zeros(len(P), np.float32); f = (N @ SUN) > .002; o = P[f] + N[f] * .012; 
    for i in range(k): r, t = .0085 * np.sqrt((i + rg.random(len(o))) / k), rg.random(len(o)) * 6.283; d = SUN + u * (r * np.cos(t))[:, None] + v * (r * np.sin(t))[:, None]; acc[f] += ~blocked(o, d)
    return acc / k
def ambpart(a):
    P, N, k, seed = a; rg = np.random.default_rng(seed); u, v = frame(N); E = np.zeros((len(P), 3), np.float32); o = P + N * .02; rot = rg.random(len(P)) * 6.283; j = rg.random(len(P))
    for i in range(k):
        r2 = ((i + j) % k) / k; t = i * 2.39996 + rot; r = np.sqrt(r2); d = u * (r * np.cos(t))[:, None] + v * (r * np.sin(t))[:, None] + N * np.sqrt(1 - r2)[:, None]; p, tf = hit(o, d); m = p < 0; L = np.zeros_like(E); L[m] = sky(d[m]); h = ~m
        if h.any():
            q = o[h] + d[h] * (tf[h] - .01)[:, None]; n = G['n'][p[h]]; s = np.where((n * d[h]).sum(1) > 0, -1., 1.)[:, None]; n = n * s; c = np.maximum(0, n @ SUN); vis = np.zeros(len(q)); w = c > .02
            if w.any(): vis[w] = ~blocked(q[w] + n[w] * .02, np.tile(SUN, (w.sum(), 1)))
            L[h] = G['a'][p[h]] * (SUNC * (c * vis)[:, None] + (HOR + ZEN) * (.32 + .22 * n[:, 1:2])) / 1.0
        E += L
    return E / k
def lampat(q, n, k=None):
    """light from every street lamp before shadows: (points, lamps)"""
    l = G['l'][None] - q[:, None]; d2 = (l * l).sum(2); d = np.sqrt(d2); l = l / d[..., None]; c = l[..., 1]; pat = np.where(c > .10, (.40 + 1.9 * np.clip(1 - c * c, 0, 1)) * np.clip((c - .10) / .14, 0, 1) * (.55 + .45 * c), 0); return LAMPI * pat * np.maximum(0, (l * n[:, None]).sum(2)) / (d2 + .3), l, d
def reach(o, d, L): return ~(G['s'].run(o.astype(np.float32), d.astype(np.float32), dists=L.astype(np.float32), query='OCCLUDED') >= 0)
def nightdirect(a):
    P, N, k, seed = a; rg = np.random.default_rng(seed); E = np.zeros((len(P), 3), np.float32); D = np.zeros((len(P), 3), np.float32); o = P + N * .014; e, l, d = lampat(o, N); lum = np.array([.3, .59, .11])
    for i in range(e.shape[1]):
        m = np.nonzero(e[:, i] > .0035)[0]
        if not len(m): continue
        v = np.zeros(len(m))
        for j in range(k): t = G['l'][i] + rg.normal(0, .055, (len(m), 3)); r = t - o[m]; L = np.linalg.norm(r, axis=1); v += reach(o[m], r / L[:, None], L * .985)
        v = v / k * e[m, i]; E[m] += v[:, None] * LAMPC; D[m] += l[m, i] * (v * (LAMPC @ lum))[:, None]
    for Q, n, c in G['w']:                                                  # light spilling out of windows
        c = np.array(c) * .62; cen = Q.mean(0); r = cen - o; d2 = (r * r).sum(1); m = np.nonzero((d2 < 150) & ((r @ n) < -.02) & ((r * N).sum(1) > -1.0))[0]
        if not len(m): continue
        A = np.linalg.norm(np.cross(Q[1] - Q[0], Q[3] - Q[0])); kk = max(2, k // 2)
        for j in range(kk):
            u, v_ = rg.random((len(m), 1)), rg.random((len(m), 1)); t = Q[0] + (Q[1] - Q[0]) * u + (Q[3] - Q[0]) * v_; r = t - o[m]; L = np.linalg.norm(r, axis=1); r /= L[:, None]; g = np.maximum(0, (r * N[m]).sum(1)) * np.maximum(0, -(r @ n)) * A / (3.1416 * np.maximum(L * L, .06)); w = g > .002
            if w.any(): vis = np.zeros(len(m)); vis[w] = reach(o[m][w], r[w], L[w] * .97); g = np.minimum(g * vis, 1.2) / kk; E[m] += g[:, None] * c * 3.0; D[m] += r * (g * 3.0 * (c @ lum))[:, None]
    f = np.maximum(0, N @ SUN); m = f > .01; v = np.zeros(len(P))           # the moon
    if m.any():
        for j in range(k): v[m] += ~blocked(o[m], SUN + rg.normal(0, .02, (m.sum(), 3)))
    v = v / k * f; E += (v[:, None] * SUNC).astype(np.float32); D += (v * (SUNC @ lum))[:, None] * SUN; return E, D
def nightamb(a):
    P, N, k, seed = a; rg = np.random.default_rng(seed); u, v = frame(N); E = np.zeros((len(P), 3), np.float32); o = P + N * .02; rot = rg.random(len(P)) * 6.283; j = rg.random(len(P))
    for i in range(k):
        r2 = ((i + j) % k) / k; t = i * 2.39996 + rot; r = np.sqrt(r2); d = u * (r * np.cos(t))[:, None] + v * (r * np.sin(t))[:, None] + N * np.sqrt(1 - r2)[:, None]; p, tf = hit(o, d); m = p < 0; L = np.zeros_like(E); L[m] = sky(d[m]); h = ~m
        if h.any():
            q = o[h] + d[h] * (tf[h] - .015)[:, None]; n = G['n'][p[h]]; n = n * np.where((n * d[h]).sum(1) > 0, -1., 1.)[:, None]; e, l, dd = lampat(q, n); b = e.argmax(1); ar = np.arange(len(q)); eb = e[ar, b]; w = eb > .004; vis = np.zeros(len(q))
            if w.any(): vis[w] = reach(q[w] + n[w] * .02, l[ar[w], b[w]], dd[ar[w], b[w]] * .98)
            L[h] = G['a'][p[h]] * ((eb * vis + (e.sum(1) - eb) * .6 * vis)[:, None] * LAMPC + SUNC * np.maximum(0, n @ SUN)[:, None] * .7 + (HOR + ZEN) * (.32 + .22 * n[:, 1:2]))
        E += L
    return E / k
class Baker:
    def __init__(s, tri, nor, alb, lamps=None, emit=()): s.pool = mp.get_context('spawn').Pool(2, init, (tri, nor, alb, lamps, emit))
    def _go(s, f, P, N, k, n=60000): return np.concatenate(s.pool.map(f, [(P[i:i+n], N[i:i+n], k, i) for i in range(0, len(P), n)]))
    def sun(s, P, N, k=8): return s._go(sunpart, P, N, k)
    def amb(s, P, N, k=64): return s._go(ambpart, P, N, k, 30000)
    def direct(s, P, N, k=6, n=40000): r = s.pool.map(nightdirect, [(P[i:i+n], N[i:i+n], k, i) for i in range(0, len(P), n)], 1); return np.concatenate([a for a, _ in r]), np.concatenate([b for _, b in r])
    def namb(s, P, N, k=64): return s._go(nightamb, P, N, k, 30000)
    def close(s): s.pool.close()

"""Light for the street: how much sun and how much sky (plus one bounce) reaches each point."""
import numpy as np, math, multiprocessing as mp
AZ, EL = math.radians(212), math.radians(46); SUN = np.array([math.sin(AZ) * math.cos(EL), math.sin(EL), -math.cos(AZ) * math.cos(EL)])
SUNC = np.array([3.1, 2.9, 2.55]); ZEN, HOR, GND = np.array([.27, .42, .72]), np.array([.72, .82, .98]), np.array([.2, .2, .17])
def sky(d): t = np.clip(d[:, 1:2], 0, 1) ** .5; return np.where(d[:, 1:2] > 0, HOR * (1 - t) + ZEN * t, GND * .6)
G = {}
def init(tri, nor, alb):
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
class Baker:
    def __init__(s, tri, nor, alb): s.pool = mp.get_context('spawn').Pool(2, init, (tri, nor, alb))
    def _go(s, f, P, N, k, n=60000): return np.concatenate(s.pool.map(f, [(P[i:i+n], N[i:i+n], k, i) for i in range(0, len(P), n)]))
    def sun(s, P, N, k=8): return s._go(sunpart, P, N, k)
    def amb(s, P, N, k=64): return s._go(ambpart, P, N, k, 30000)
    def close(s): s.pool.close()
